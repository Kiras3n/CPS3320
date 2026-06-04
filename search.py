"""Search foods by keyword."""

from __future__ import annotations

from food_item import FoodItem


def search_foods(foods: list[FoodItem]) -> None:
    """Interactive food search by name, category, diet, or tag."""
    keyword = (
        input("\nEnter a food name, category, diet, or tag to search: ")
        .strip()
        .lower()
    )
    if not keyword:
        print("Search keyword cannot be empty.")
        return

    matches = [
        f for f in foods
        if keyword in f.name.lower()
        or keyword in f.usda_description.lower()
        or keyword in f.category.lower()
        or keyword in f.diet.lower()
        or keyword in " ".join(f.tags).lower()
    ]

    if not matches:
        print("No food matched your search.")
        return

    print("\nSearch Results")
    print("-" * 60)
    for food in matches:
        print(
            f"{food.name:34} {food.category:6} "
            f"{food.nutrition_line} | FDC {food.fdc_id}"
        )
