"""Load food records from CSV."""

from __future__ import annotations

import csv
from pathlib import Path
from typing import List

from food_item import FoodItem

# ── Path configuration ────────────────────────────────────
BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "data" / "foods.csv"


def load_foods(filename: Path | None = None) -> List[FoodItem]:
    """Read food records from a CSV file and return FoodItem objects.

    Args:
        filename: Path to the CSV. Defaults to data/foods.csv.

    Returns:
        List of FoodItem objects (empty if file missing or malformed).
    """
    path = filename or DATA_FILE
    foods: List[FoodItem] = []

    try:
        with path.open("r", encoding="utf-8", newline="") as csv_file:
            reader = csv.DictReader(csv_file)
            for row in reader:
                foods.append(_row_to_food(row))
    except FileNotFoundError:
        print(f"Error: food database was not found at {path}")
    except (KeyError, ValueError) as error:
        print(f"Error: food database has invalid data: {error}")

    return foods


def _row_to_food(row: dict[str, str]) -> FoodItem:
    """Convert one CSV row dict into a FoodItem."""
    return FoodItem(
        fdc_id=row["fdc_id"],
        name=row["name"],
        usda_description=row["usda_description"],
        data_type=row["data_type"],
        category=row["category"],
        calories=float(row["calories"]),
        protein=float(row["protein"]),
        carbs=float(row["carbs"]),
        fat=float(row["fat"]),
        tags=row["tags"].split(),
        diet=row["diet"],
        source_url=row["source_url"],
    )
