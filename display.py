"""Screen output helpers — display analysis results and recommendations."""

from __future__ import annotations

from fitness_calc import bmi_category, estimate_daily_targets
from food_item import Recommendation
from user_profile import Profile


def show_profile_analysis(profile: Profile) -> None:
    """Print BMI, BMR, maintenance, calorie target, and protein target."""
    t = estimate_daily_targets(profile)

    print("\nPersonal Fitness Analysis")
    print("-" * 60)
    print(f"BMI: {t['bmi']:.1f} ({bmi_category(t['bmi'])})")
    print(f"Estimated BMR: {t['bmr']:.0f} kcal/day")
    print(f"Estimated maintenance calories: {t['maintenance']:.0f} kcal/day")
    print(f"Goal calorie target: {t['calorie_target']:.0f} kcal/day")
    print(f"Suggested protein target: {t['protein_target']:.0f} g/day")


def show_recommendations(recommendations: list[Recommendation]) -> None:
    """Print ranked recommendations with scores, nutrition, and reasons."""
    if not recommendations:
        print(
            "\nNo matching food was found. "
            "Try a different diet preference or craving."
        )
        return

    print("\nTop Recommendations")
    print("-" * 60)
    for i, (food, score, reasons) in enumerate(recommendations, 1):
        print(f"{i}. {food.name} ({food.category})")
        print(f"   {food.nutrition_line}")
        print(f"   USDA FDC ID: {food.fdc_id}")
        print(f"   Score: {score}")
        print(f"   Why: {', '.join(reasons)}")


def show_summary() -> None:
    """Print a short project description."""
    print("\nProject Summary")
    print("-" * 60)
    print("This project is a rule-based AI-style food recommendation system.")
    print("It includes BMI, BMR/TDEE, calorie target, and protein target estimates.")
    print("Nutrition values come from USDA FoodData Central Foundation Foods.")
    print("Values are listed per 100 g of food in the project dataset.")
    print("It demonstrates input/output, variables, if/elif/else, loops,")
    print("functions, classes, lists, dictionaries, strings, CSV files,")
    print("exception handling, and optional Matplotlib visualization.")
