"""BMI, BMR, TDEE, and daily target calculations."""

from __future__ import annotations

from typing import Dict

from user_profile import Profile


def calculate_bmi(height_cm: float, weight_kg: float) -> float:
    """BMI = weight(kg) / height(m)²"""
    return weight_kg / (height_cm / 100) ** 2


def bmi_category(bmi: float) -> str:
    """Return a simple BMI category string."""
    if bmi < 18.5:
        return "underweight"
    if bmi < 25:
        return "healthy range"
    if bmi < 30:
        return "overweight"
    return "obesity range"


def estimate_bmr(profile: Profile) -> float:
    """Mifflin-St Jeor equation for Basal Metabolic Rate."""
    w = float(profile["weight"])
    h = float(profile["height"])
    a = float(profile["age"])
    if str(profile["sex"]) == "male":
        return 10 * w + 6.25 * h - 5 * a + 5
    return 10 * w + 6.25 * h - 5 * a - 161


def _activity_multiplier(activity: str) -> float:
    """Map activity level to a TDEE multiplier."""
    return {
        "sedentary": 1.2,
        "light": 1.375,
        "moderate": 1.55,
        "active": 1.725,
    }.get(activity, 1.2)


def estimate_daily_targets(profile: Profile) -> Dict[str, float]:
    """Calculate BMI, BMR, maintenance, calorie target, and protein target.

    Returns dict with keys: bmi, bmr, maintenance, calorie_target, protein_target.
    """
    weight = float(profile["weight"])
    bmi = calculate_bmi(float(profile["height"]), weight)
    bmr = estimate_bmr(profile)
    maintenance = bmr * _activity_multiplier(str(profile["activity"]))
    goal = str(profile["goal"])

    if goal == "lose fat":
        calorie_target = maintenance - 500
        protein_mult = 1.6
    elif goal == "gain muscle":
        calorie_target = maintenance + 300
        protein_mult = 1.8
    else:  # maintain
        calorie_target = maintenance
        protein_mult = 1.2

    return {
        "bmi": bmi,
        "bmr": bmr,
        "maintenance": maintenance,
        "calorie_target": max(calorie_target, 1200),
        "protein_target": weight * protein_mult,
    }
