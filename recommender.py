"""Score and rank foods against a user profile."""

from __future__ import annotations

from typing import List

from food_item import FoodItem, Recommendation
from user_profile import Profile


def score_food(food: FoodItem, profile: Profile) -> tuple[int, list[str]]:
    """Evaluate one food against the user profile.

    Returns:
        (score, reasons) — score is negative when food doesn't match diet.
    """
    score = 0
    reasons: list[str] = []
    goal = str(profile["goal"])
    training = str(profile["training"])
    craving = str(profile["craving"])
    diet = str(profile["diet"])

    # ── Diet filter ───────────────────────────────────────
    if not _diet_matches(food, diet):
        return -100, ["does not match diet preference"]

    score += 10
    reasons.append(
        f"fits {diet} diet" if diet != "any" else "fits flexible diet choice"
    )

    # ── Goal-based scoring ────────────────────────────────
    if goal == "lose fat":
        score += _score_lose_fat(food, reasons)
    elif goal == "gain muscle":
        score += _score_gain_muscle(food, reasons)
    else:
        score += _score_maintain(food, reasons)

    # ── Training-based bonus ──────────────────────────────
    score += _score_training(food, training, reasons)

    # ── Craving match ─────────────────────────────────────
    if craving != "any" and craving in food.tags:
        score += 8
        reasons.append(f"matches {craving} craving")

    return score, reasons


def recommend_foods(
    foods: list[FoodItem], profile: Profile, limit: int = 3
) -> list[Recommendation]:
    """Rank all foods by score and return the top matches."""
    ranked: list[Recommendation] = []
    for food in foods:
        sc, reasons = score_food(food, profile)
        if sc > 0:
            ranked.append((food, sc, reasons))
    ranked.sort(key=lambda item: (item[1], item[0].protein), reverse=True)
    return ranked[:limit]


# ── Private helpers ───────────────────────────────────────

def _diet_matches(food: FoodItem, selected_diet: str) -> bool:
    """Check whether a food fits the user's diet preference."""
    if selected_diet == "any":
        return True
    if selected_diet == "omnivore":
        return True
    if selected_diet == "vegetarian":
        return food.diet in {"vegetarian", "vegan"}
    if selected_diet == "vegan":
        return food.diet == "vegan"
    return False


def _score_lose_fat(food: FoodItem, reasons: list[str]) -> int:
    bonus = 0
    if food.calories <= 300:
        bonus += 18
        reasons.append("lower calories")
    if food.protein >= 18:
        bonus += 15
        reasons.append("high protein helps fullness")
    if food.fat <= 10:
        bonus += 5
        reasons.append("moderate fat")
    return bonus


def _score_gain_muscle(food: FoodItem, reasons: list[str]) -> int:
    bonus = 0
    if food.protein >= 25:
        bonus += 20
        reasons.append("strong protein for muscle gain")
    if food.calories >= 350:
        bonus += 10
        reasons.append("enough energy")
    if "post_workout" in food.tags:
        bonus += 8
        reasons.append("good post-workout option")
    return bonus


def _score_maintain(food: FoodItem, reasons: list[str]) -> int:
    bonus = 0
    if 220 <= food.calories <= 480:
        bonus += 12
        reasons.append("balanced calorie range")
    if food.protein >= 12:
        bonus += 10
        reasons.append("useful protein level")
    if "balanced" in food.tags:
        bonus += 8
        reasons.append("balanced nutrition tag")
    return bonus


def _score_training(food: FoodItem, training: str, reasons: list[str]) -> int:
    if training == "strength" and food.protein >= 20:
        reasons.append("supports strength training")
        return 10
    if training == "cardio" and food.carbs >= 28:
        reasons.append("carbs support cardio energy")
        return 10
    if training == "mixed" and food.protein >= 15 and food.carbs >= 20:
        reasons.append("balanced for mixed training")
        return 10
    if training == "rest day" and food.calories <= 330:
        reasons.append("light option for rest day")
        return 8
    return 0
