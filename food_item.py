"""FoodItem data class and shared utilities."""

from __future__ import annotations

from dataclasses import dataclass
from typing import List, Tuple

# ── Type aliases ──────────────────────────────────────────
Recommendation = Tuple["FoodItem", int, List[str]]


@dataclass
class FoodItem:
    """One food record from the USDA dataset with project metadata."""

    fdc_id: str
    name: str
    usda_description: str
    data_type: str
    category: str
    calories: float
    protein: float
    carbs: float
    fat: float
    tags: List[str]
    diet: str
    source_url: str

    @property
    def nutrition_line(self) -> str:
        """Single-line nutrition summary for display."""
        return (
            f"{_fmt(self.calories)} kcal | "
            f"Protein: {_fmt(self.protein)} g | "
            f"Carbs: {_fmt(self.carbs)} g | "
            f"Fat: {_fmt(self.fat)} g"
        )


def _fmt(value: float) -> str:
    """Format a nutrition value — integer if whole, else one decimal."""
    return str(int(value)) if value.is_integer() else f"{value:.1f}"


# Re-export so other modules can use it without importing food_item
format_number = _fmt
