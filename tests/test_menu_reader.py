import base64
import csv
from pathlib import Path
from types import SimpleNamespace
from typing import Any

import pytest
from PIL import Image

from ingest.menu_reader import (
    ITEM_COLUMNS,
    REVIEW,
    build_rows,
    main,
    make_item_key,
    merge_duplicates,
    normalise_item,
    prepare_image,
    write_csv,
)

TEMPLATE = Path(__file__).resolve().parent.parent / "ingest" / "templates" / "items.csv"
KEY = "madhapur-spice-tiffins"


class FakeClient:
    """Stands in for anthropic.Anthropic; returns one canned tool result per call."""

    def __init__(self, payloads: list[dict[str, Any]]) -> None:
        self.payloads = list(payloads)
        self.calls: list[dict[str, Any]] = []
        self.messages = SimpleNamespace(create=self._create)

    def _create(self, **kwargs: Any) -> Any:
        self.calls.append(kwargs)
        block = SimpleNamespace(type="tool_use", input=self.payloads.pop(0))
        return SimpleNamespace(content=[block])


def photo(tmp_path: Path, name: str = "menu.jpg", size: tuple[int, int] = (3000, 4000)) -> Path:
    path = tmp_path / name
    Image.new("RGB", size, "white").save(path)
    return path


def good(**over: Any) -> dict[str, Any]:
    item: dict[str, Any] = {
        "name": "Veg Biryani",
        "price_inr": 220,
        "diet": "veg",
        "spice_level": "unknown",
        "course": "rice",
    }
    item.update(over)
    return item


def test_columns_match_template() -> None:
    assert TEMPLATE.read_text(encoding="utf-8").strip() == ",".join(ITEM_COLUMNS)


def test_item_key_matches_spreadsheet_rule() -> None:
    assert make_item_key(KEY, " Chicken Biryani (Half) ") == f"{KEY}/chicken-biryani-(half)"


def test_clean_item_has_no_review_flag() -> None:
    row = normalise_item(KEY, good(tags=["Biryani", "Veg"]), "m.jpg")
    assert row is not None
    assert row["price_inr"] == "220"
    assert row["tags"] == "biryani;veg"
    assert row["is_available"] == "yes"
    assert REVIEW not in row["notes"]
    assert row["notes"] == "[source: m.jpg]"


@pytest.mark.parametrize("price", [None, 0, -5, 12.5, "220", True])
def test_bad_price_is_blank_and_flagged(price: Any) -> None:
    row = normalise_item(KEY, good(price_inr=price), "m.jpg")
    assert row is not None
    assert row["price_inr"] == ""
    assert row["notes"].startswith(REVIEW)


def test_invalid_enums_fall_back_and_flag() -> None:
    row = normalise_item(KEY, good(diet="vegan", spice_level="fiery", course="soup"), "m.jpg")
    assert row is not None
    assert (row["diet"], row["spice_level"], row["course"]) == ("unknown", "unknown", "other")
    for text in ("diet unclear", "spice level unclear", "course unclear"):
        assert text in row["notes"]


def test_semicolons_in_text_do_not_break_multi_value_cells() -> None:
    row = normalise_item(KEY, good(description="rice; chicken", tags=["a;b"]), "m.jpg")
    assert row is not None
    assert row["description"] == "rice, chicken"
    assert row["tags"] == "a,b"


def test_nameless_item_is_dropped() -> None:
    assert normalise_item(KEY, good(name="  "), "m.jpg") is None


def test_unavailable_dish() -> None:
    row = normalise_item(KEY, good(is_available=False), "m.jpg")
    assert row is not None
    assert row["is_available"] == "no"


def test_duplicate_same_price_is_merged_quietly() -> None:
    a = normalise_item(KEY, good(), "1.jpg")
    b = normalise_item(KEY, good(), "2.jpg")
    assert a and b
    merged = merge_duplicates([a, b])
    assert len(merged) == 1
    assert REVIEW not in merged[0]["notes"]


def test_duplicate_different_price_is_flagged() -> None:
    a = normalise_item(KEY, good(), "1.jpg")
    b = normalise_item(KEY, good(price_inr=240), "2.jpg")
    assert a and b
    merged = merge_duplicates([a, b])
    assert len(merged) == 1
    assert merged[0]["notes"].startswith(REVIEW)
    assert "240" in merged[0]["notes"]


def test_prepare_image_downscales_and_returns_jpeg(tmp_path: Path) -> None:
    data = prepare_image(photo(tmp_path))
    assert base64.b64decode(data)[:2] == b"\xff\xd8"  # JPEG magic bytes


def test_build_rows_sends_image_and_forces_tool(tmp_path: Path) -> None:
    client = FakeClient([{"items": [good()], "photo_notes": "glare top left"}])
    rows, messages = build_rows(client, KEY, [photo(tmp_path)])  # type: ignore[arg-type]
    assert len(rows) == 1
    assert messages == ["menu.jpg: 1 items (glare top left)"]
    call = client.calls[0]
    assert call["tool_choice"] == {"type": "tool", "name": "record_menu_items"}
    assert call["messages"][0]["content"][0]["type"] == "image"


def test_unreadable_photo_yields_no_rows(tmp_path: Path) -> None:
    client = FakeClient([{"items": [], "photo_notes": "not a menu"}])
    rows, messages = build_rows(client, KEY, [photo(tmp_path)])  # type: ignore[arg-type]
    assert rows == []
    assert "not a menu" in messages[0]


def test_main_writes_csv_with_template_header(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    client = FakeClient([{"items": [good(), good(name="Mystery", price_inr=None)]}])
    monkeypatch.setattr("ingest.menu_reader.anthropic.Anthropic", lambda: client)
    out = tmp_path / "out" / "items.csv"
    code = main(["--restaurant-key", KEY, "--images", str(photo(tmp_path)), "--out", str(out)])
    assert code == 0
    with out.open(newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        rows = list(reader)
        assert reader.fieldnames == ITEM_COLUMNS
    assert len(rows) == 2
    assert "1 need review" in capsys.readouterr().out


def test_main_rejects_missing_image(tmp_path: Path) -> None:
    assert main(["--restaurant-key", KEY, "--images", str(tmp_path / "nope.jpg")]) == 2


def test_write_csv_round_trips_telugu(tmp_path: Path) -> None:
    row = normalise_item(KEY, good(name_te="వెజ్ బిర్యానీ"), "m.jpg")
    assert row
    out = tmp_path / "items.csv"
    write_csv([row], out)
    assert "వెజ్ బిర్యానీ" in out.read_text(encoding="utf-8")
