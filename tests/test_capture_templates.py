import csv
import re
from pathlib import Path

import pytest

TEMPLATES = Path(__file__).resolve().parent.parent / "ingest" / "templates"

RESTAURANT_COLUMNS = [
    "restaurant_key",
    "name",
    "name_te",
    "area",
    "address",
    "lat",
    "lng",
    "phone",
    "cuisines",
    "price_band",
    "hours",
    "status",
    "source",
    "licence",
    "permission_given_by",
    "permission_date",
    "permission_method",
    "captured_by",
    "captured_at",
    "verified_at",
    "notes",
]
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

RESTAURANT_REQUIRED = [
    "restaurant_key",
    "name",
    "area",
    "address",
    "cuisines",
    "price_band",
    "hours",
    "status",
    "source",
    "licence",
    "permission_given_by",
    "permission_date",
    "permission_method",
    "captured_by",
    "captured_at",
    "verified_at",
]
ITEM_REQUIRED = [
    "restaurant_key",
    "item_key",
    "name",
    "price_inr",
    "diet",
    "spice_level",
    "course",
    "is_available",
]

CUISINES = {
    "hyderabadi",
    "biryani",
    "south-indian",
    "north-indian",
    "chinese",
    "street-food",
    "bakery-dessert",
    "cafe",
    "fast-food",
    "other",
}
ALLOWED = {
    "price_band": {"budget", "mid", "premium"},
    "status": {"draft"},
    "source": {"field_survey", "owner_submission"},
    "licence": {"own_survey_with_permission", "owner_granted"},
    "permission_method": {"verbal", "written", "whatsapp"},
    "diet": {"veg", "non-veg", "egg", "unknown"},
    "spice_level": {"mild", "medium", "hot", "unknown"},
    "course": {
        "starter",
        "main",
        "rice",
        "bread",
        "dessert",
        "beverage",
        "snack",
        "combo",
        "other",
    },
    "is_available": {"yes", "no"},
}
DAY = r"(?:Mon|Tue|Wed|Thu|Fri|Sat|Sun)"
TIME = r"\d{2}:\d{2}-\d{2}:\d{2}"
HOURS_GROUP = re.compile(rf"^{DAY}(?:-{DAY})?(?: closed| {TIME}(?:,{TIME})*)$")
DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")


def read_rows(path: Path) -> tuple[list[str], list[dict[str, str]]]:
    with path.open(newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        return list(reader.fieldnames or []), list(reader)


def item_key(restaurant_key: str, name: str) -> str:
    return f"{restaurant_key}/{name.strip().lower().replace(' ', '-')}"


def valid_hours(value: str) -> bool:
    return all(HOURS_GROUP.match(group.strip()) for group in value.split(";"))


def test_templates_contain_only_the_header_row() -> None:
    for name, columns in (("restaurants.csv", RESTAURANT_COLUMNS), ("items.csv", ITEM_COLUMNS)):
        lines = (TEMPLATES / name).read_text(encoding="utf-8").splitlines()
        assert lines == [",".join(columns)], name


def test_example_headers_match_templates() -> None:
    r_cols, _ = read_rows(TEMPLATES / "examples" / "restaurants.example.csv")
    i_cols, _ = read_rows(TEMPLATES / "examples" / "items.example.csv")
    assert r_cols == RESTAURANT_COLUMNS
    assert i_cols == ITEM_COLUMNS


def test_example_restaurant_rows_follow_the_rules() -> None:
    _, rows = read_rows(TEMPLATES / "examples" / "restaurants.example.csv")
    assert rows
    for row in rows:
        for col in RESTAURANT_REQUIRED:
            assert row[col].strip(), f"{col} is required"
        assert re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", row["restaurant_key"])
        assert set(row["cuisines"].split(";")) <= CUISINES
        for col in ("price_band", "status", "source", "licence", "permission_method"):
            assert row[col] in ALLOWED[col], col
        assert valid_hours(row["hours"]), row["hours"]
        for col in ("permission_date", "captured_at", "verified_at"):
            assert DATE.match(row[col]), col


def test_example_item_rows_follow_the_rules() -> None:
    _, restaurants = read_rows(TEMPLATES / "examples" / "restaurants.example.csv")
    keys = {r["restaurant_key"] for r in restaurants}
    _, rows = read_rows(TEMPLATES / "examples" / "items.example.csv")
    assert rows
    seen: set[str] = set()
    for row in rows:
        for col in ITEM_REQUIRED:
            assert row[col].strip(), f"{col} is required"
        assert row["restaurant_key"] in keys
        assert row["item_key"] == item_key(row["restaurant_key"], row["name"])
        assert row["item_key"] not in seen
        seen.add(row["item_key"])
        assert row["price_inr"].isdigit()
        for col in ("diet", "spice_level", "course", "is_available"):
            assert row[col] in ALLOWED[col], col


def test_example_includes_an_unknown_diet_row() -> None:
    _, rows = read_rows(TEMPLATES / "examples" / "items.example.csv")
    assert any(r["diet"] == "unknown" for r in rows)


@pytest.mark.parametrize(
    "value",
    [
        "Mon-Sun 11:00-23:00",
        "Mon-Fri 11:00-15:00,18:00-23:00; Sat-Sun 11:00-23:00",
        "Tue closed",
        "Fri 18:00-02:00",
    ],
)
def test_valid_hours_formats(value: str) -> None:
    assert valid_hours(value)


@pytest.mark.parametrize("value", ["11am-11pm", "Monday 11:00-23:00", "Mon-Sun 11-23", ""])
def test_invalid_hours_formats(value: str) -> None:
    assert not valid_hours(value)


def test_data_folder_is_git_ignored() -> None:
    gitignore = (TEMPLATES.parent.parent / ".gitignore").read_text(encoding="utf-8")
    assert "data/" in gitignore.splitlines()
