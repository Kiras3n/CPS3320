"""Collect and validate user profile input."""

from __future__ import annotations

from typing import Dict, Union

# ── Type alias ────────────────────────────────────────────
Profile = Dict[str, Union[str, float]]


def collect_user_profile() -> Profile:
    """Prompt the user for all information needed by the recommendation rules.

    Returns:
        Dict with keys: height, weight, age, sex, activity, goal, training,
        diet, craving.
    """
    print("\nUser Profile")
    height = _get_positive_float("Height in cm: ")
    weight = _get_positive_float("Weight in kg: ")
    age = _get_positive_int("Age in years: ")
    sex = _choose("Sex for BMR formula", ["male", "female"])
    activity = _choose(
        "Activity level", ["sedentary", "light", "moderate", "active"]
    )
    goal = _choose(
        "Fitness goal", ["lose fat", "gain muscle", "maintain"]
    )
    training = _choose(
        "Training type", ["strength", "cardio", "mixed", "rest day"]
    )
    diet = _choose(
        "Diet preference", ["omnivore", "vegetarian", "vegan", "any"]
    )
    craving = _choose(
        "Craving", ["savory", "sweet", "crunchy", "simple", "any"]
    )

    return {
        "height": height,
        "weight": weight,
        "age": float(age),
        "sex": sex,
        "activity": activity,
        "goal": goal,
        "training": training,
        "diet": diet,
        "craving": craving,
    }


# ── Input helpers ─────────────────────────────────────────

def _get_positive_float(prompt: str) -> float:
    """Keep asking until the user enters a positive number."""
    while True:
        value = input(prompt).strip()
        try:
            number = float(value)
            if number > 0:
                return number
        except ValueError:
            pass
        print("Please enter a positive number.")


def _get_positive_int(prompt: str) -> int:
    """Keep asking until the user enters a positive integer."""
    while True:
        value = input(prompt).strip()
        try:
            number = int(value)
            if number > 0:
                return number
        except ValueError:
            pass
        print("Please enter a positive whole number.")


def _choose(title: str, options: list[str]) -> str:
    """Display a numbered menu and return the user's choice."""
    while True:
        print(f"\n{title}")
        for i, opt in enumerate(options, 1):
            print(f"{i}. {opt}")
        choice = input("Enter your choice: ").strip()
        try:
            idx = int(choice) - 1
            if 0 <= idx < len(options):
                return options[idx]
        except ValueError:
            pass
        print("Invalid choice. Please enter one of the listed numbers.")


def ask_yes_no(prompt: str) -> bool:
    """Return True when the user answers 'y' or 'yes'."""
    return input(prompt).strip().lower() in {"y", "yes"}
