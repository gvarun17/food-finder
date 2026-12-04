"""Read photos of a menu with a Claude vision model and write rows for ``items.csv``.

The output uses the same columns and rules as ``ingest/templates/items.csv``. The model only
transcribes what is printed. Anything it cannot read or is unsure about is marked
``REVIEW:`` in ``notes`` so a person checks it before the row is used. Nothing here makes a
row trustworthy on its own: every price must be checked against the real menu.

Usage:
    ANTHROPIC_API_KEY=... uv run python -m ingest.menu_reader \
        --restaurant-key madhapur-spice-tiffins --images photos/menu1.jpg photos/menu2.jpg \
        --out data/items.csv
"""

from __future__ import annotations

import argparse
import base64
import csv
import io
import sys
from collections.abc import Sequence
from pathlib import Path
from typing import Any

import anthropic
from anthropic.types import ImageBlockParam, MessageParam, TextBlockParam, ToolParam
from PIL import Image, ImageOps

DEFAULT_MODEL = "claude-sonnet-5-5"
MAX_EDGE = 2000  # long edge in pixels; keeps small print readable and files under API limits
JPEG_QUALITY = 90

ITEM_COLUMNS = [
    "restaurant_key",
    "item_key",
    "name",
    "name_te",
    "description",
    "price_inr",
    "diet",
    "spice_level",
    "course",
    "is_available",
    "tags",
    "notes",
]
DIETS = {"veg", "non-veg", "egg", "unknown"}
SPICE_LEVELS = {"mild", "medium", "hot", "unknown"}
COURSES = {
    "starter",
    "main",
    "rice",
    "bread",
    "dessert",
    "beverage",
    "snack",
    "combo",
    "other",
}
REVIEW = "REVIEW:"

SYSTEM_PROMPT = """You transcribe restaurant menu photos for a Hyderabad food-search database.

Rules:
- Copy only what is printed. Never invent a dish, a price or a description.
- One entry per dish and portion. If a dish has Half and Full prices, make two entries and put the
  portion in the name, for example "Chicken Biryani (Half)" and "Chicken Biryani (Full)".
- price_inr is the whole-rupee dine-in price printed on the menu, as a number. If the price is
  missing, cut off, blurred or you are not sure of a digit, use null and say why in review_note.
- diet is "veg" or "non-veg" only when the menu shows it (a green or red dot, a V or NV mark, or
  a section heading such as Vegetarian). "egg" only if the menu says egg. Otherwise "unknown".
  Never infer diet from the dish name.
- spice_level is "mild", "medium" or "hot" only if the menu says so (chilli symbols, a word).
  Otherwise "unknown".
- course is your best fit from the allowed list, taken from the menu section where possible.
- name_te is the Telugu text if the menu prints it next to the dish, else an empty string.
- description is the printed description, else an empty string.
- is_available is false only if the menu marks the dish as unavailable or sold out.
- Ignore taxes, delivery charges, offers, phone numbers and logos.
- If a photo is not a menu or is unreadable, return no items and explain in photo_notes.
- Use review_note for anything a human should double check (blurry, glare, unclear mark, price
  that looks odd). Leave it empty when you are confident."""

TOOL: ToolParam = {
    "name": "record_menu_items",
    "description": "Record every dish transcribed from the menu photo.",
    "input_schema": {
        "type": "object",
        "properties": {
            "items": {
                "type": "array",
                "items": {
                    "type": "object",
                    "properties": {
                        "name": {"type": "string"},
                        "name_te": {"type": "string"},
                        "description": {"type": "string"},
                        "price_inr": {"type": ["integer", "null"]},
                        "diet": {"type": "string", "enum": sorted(DIETS)},
                        "spice_level": {"type": "string", "enum": sorted(SPICE_LEVELS)},
                        "course": {"type": "string", "enum": sorted(COURSES)},
                        "is_available": {"type": "boolean"},
                        "tags": {"type": "array", "items": {"type": "string"}},
                        "review_note": {"type": "string"},
                    },
                    "required": ["name", "price_inr", "diet", "spice_level", "course"],
                },
            },
            "photo_notes": {"type": "string"},
        },
        "required": ["items"],
    },
}


def prepare_image(path: Path) -> str:
    """Return the photo as base64 JPEG data, upright and downscaled."""
    with Image.open(path) as opened:
        img = ImageOps.exif_transpose(opened).convert("RGB")
    img.thumbnail((MAX_EDGE, MAX_EDGE))
    buf = io.BytesIO()
    img.save(buf, format="JPEG", quality=JPEG_QUALITY)
    return base64.standard_b64encode(buf.getvalue()).decode("ascii")


def extract_from_photo(
    client: anthropic.Anthropic, path: Path, model: str = DEFAULT_MODEL
) -> tuple[list[dict[str, Any]], str]:
    """Send one photo to the model and return ``(raw items, photo notes)``."""
    data = prepare_image(path)
    image: ImageBlockParam = {
        "type": "image",
        "source": {"type": "base64", "media_type": "image/jpeg", "data": data},
    }
    text: TextBlockParam = {"type": "text", "text": "Transcribe every dish on this menu photo."}
    message: MessageParam = {"role": "user", "content": [image, text]}
    response = client.messages.create(
        model=model,
        max_tokens=16000,
        system=SYSTEM_PROMPT,
        tools=[TOOL],
        tool_choice={"type": "tool", "name": TOOL["name"]},
        messages=[message],
    )
    for block in response.content:
        if block.type == "tool_use":
            payload: dict[str, Any] = dict(block.input)
            items = payload.get("items", [])
            return (items if isinstance(items, list) else []), str(payload.get("photo_notes", ""))
    return [], "model returned no result"


def make_item_key(restaurant_key: str, name: str) -> str:
    """Same rule as the spreadsheet formula in the capture README."""
    return f"{restaurant_key}/{name.strip().lower().replace(' ', '-')}"


def _clean(value: object) -> str:
    return " ".join(str(value or "").replace(";", ",").split())


def _choice(value: object, allowed: set[str], default: str) -> tuple[str, bool]:
    text = str(value or "").strip().lower()
    return (text, False) if text in allowed else (default, True)


def normalise_item(restaurant_key: str, raw: dict[str, Any], source: str) -> dict[str, str] | None:
    """Turn one model item into a template row, flagging anything doubtful. None if no name."""
    name = _clean(raw.get("name"))
    if not name:
        return None

    flags: list[str] = []
    note = _clean(raw.get("review_note"))
    if note:
        flags.append(note)

    price = raw.get("price_inr")
    price_text = ""
    if isinstance(price, bool) or not isinstance(price, int | float):
        flags.append("price missing or unreadable")
    elif price <= 0 or price != int(price):
        flags.append(f"price looks wrong ({price})")
    else:
        price_text = str(int(price))

    diet, bad = _choice(raw.get("diet"), DIETS, "unknown")
    if bad:
        flags.append("diet unclear")
    spice, bad = _choice(raw.get("spice_level"), SPICE_LEVELS, "unknown")
    if bad:
        flags.append("spice level unclear")
    course, bad = _choice(raw.get("course"), COURSES, "other")
    if bad:
        flags.append("course unclear")

    raw_tags = raw.get("tags")
    tags = [_clean(t).lower() for t in raw_tags] if isinstance(raw_tags, list) else []
    available = "no" if raw.get("is_available") is False else "yes"

    notes = f"{REVIEW} {'; '.join(flags)} " if flags else ""
    notes += f"[source: {source}]"
    return {
        "restaurant_key": restaurant_key,
        "item_key": make_item_key(restaurant_key, name),
        "name": name,
        "name_te": _clean(raw.get("name_te")),
        "description": _clean(raw.get("description")),
        "price_inr": price_text,
        "diet": diet,
        "spice_level": spice,
        "course": course,
        "is_available": available,
        "tags": ";".join(t for t in tags if t),
        "notes": notes.strip(),
    }


def merge_duplicates(rows: Sequence[dict[str, str]]) -> list[dict[str, str]]:
    """Keep the first row per item_key. A repeat with a different price is flagged for review."""
    seen: dict[str, dict[str, str]] = {}
    for row in rows:
        key = row["item_key"]
        if key not in seen:
            seen[key] = dict(row)
        elif row["price_inr"] != seen[key]["price_inr"]:
            first = seen[key]
            if not first["notes"].startswith(REVIEW):
                first["notes"] = f"{REVIEW} {first['notes']}"
            first["notes"] += f" duplicate with another price ({row['price_inr'] or 'none'})"
    return list(seen.values())


def build_rows(
    client: anthropic.Anthropic,
    restaurant_key: str,
    images: Sequence[Path],
    model: str = DEFAULT_MODEL,
) -> tuple[list[dict[str, str]], list[str]]:
    """Read every photo. Returns ``(rows, messages for the user)``."""
    rows: list[dict[str, str]] = []
    messages: list[str] = []
    for path in images:
        raw_items, photo_notes = extract_from_photo(client, path, model)
        count = 0
        for raw in raw_items:
            row = normalise_item(restaurant_key, raw, path.name)
            if row:
                rows.append(row)
                count += 1
        messages.append(
            f"{path.name}: {count} items" + (f" ({photo_notes})" if photo_notes else "")
        )
    return merge_duplicates(rows), messages


def write_csv(rows: Sequence[dict[str, str]], out: Path) -> None:
    out.parent.mkdir(parents=True, exist_ok=True)
    with out.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=ITEM_COLUMNS)
        writer.writeheader()
        writer.writerows(rows)


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Menu photos to items.csv rows")
    parser.add_argument("--restaurant-key", required=True, help="must match restaurants.csv")
    parser.add_argument("--images", required=True, nargs="+", type=Path, help="menu photos")
    parser.add_argument("--out", type=Path, default=Path("data/items.csv"))
    parser.add_argument("--model", default=DEFAULT_MODEL)
    args = parser.parse_args(argv)

    missing = [p for p in args.images if not p.is_file()]
    if missing:
        print(f"Not found: {', '.join(str(p) for p in missing)}", file=sys.stderr)
        return 2

    client = anthropic.Anthropic()  # reads ANTHROPIC_API_KEY from the environment
    rows, messages = build_rows(client, args.restaurant_key, args.images, args.model)
    write_csv(rows, args.out)

    flagged = sum(1 for r in rows if REVIEW in r["notes"])
    print("\n".join(messages))
    print(f"Wrote {len(rows)} rows to {args.out}; {flagged} need review (search notes for REVIEW:)")
    print("Check every price against the real menu before using these rows.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
