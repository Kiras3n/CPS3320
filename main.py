"""AI Fitness Diet & Snack Optimizer — main entry point.

A menu-driven CPS 3320 Python project that recommends snacks and simple meals
using rule-based scoring on official USDA nutrition data.

Usage:
    python3 main.py
"""

from __future__ import annotations

# ── Application modules ───────────────────────────────────
from data_loader import load_foods
from user_profile import collect_user_profile, ask_yes_no
from display import show_profile_analysis, show_recommendations, show_summary
from recommender import recommend_foods
from history import save_history, view_history
from search import search_foods
from chart import create_chart


# ── Menu ──────────────────────────────────────────────────

def _print_menu() -> None:
    """Print the main menu."""
    print("\nAI Fitness Diet & Snack Optimizer")
    print("=" * 38)
    print("1. Get recommendations")
    print("2. Search foods")
    print("3. View saved history")
    print("4. Show project summary")
    print("5. Exit")


def _run_recommendation_flow(foods: list) -> None:
    """Full recommendation pipeline: profile → targets → ranking → save."""
    profile = collect_user_profile()
    show_profile_analysis(profile)

    recommendations = recommend_foods(foods, profile)
    show_recommendations(recommendations)

    if recommendations:
        save_history(profile, recommendations)
        if ask_yes_no("Create an optional nutrition chart? (y/n): "):
            create_chart(recommendations)


# ── Main ──────────────────────────────────────────────────

def main() -> None:
    """Load data and run the menu loop."""
    foods = load_foods()
    if not foods:
        print("Program cannot continue without food data.")
        return

    while True:
        _print_menu()
        choice = input("Choose an option: ").strip()

        if choice == "1":
            _run_recommendation_flow(foods)
        elif choice == "2":
            search_foods(foods)
        elif choice == "3":
            view_history()
        elif choice == "4":
            show_summary()
        elif choice == "5":
            print("Thank you for using the optimizer.")
            break
        else:
            print("Invalid option. Please choose 1-5.")


if __name__ == "__main__":
    main()
