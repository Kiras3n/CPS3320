"""Save and view recommendation history (CSV)."""

from __future__ import annotations

import csv
from datetime import datetime
from pathlib import Path

from fitness_calc import estimate_daily_targets
from food_item import Recommendation
from user_profile import Profile

# ── Path configuration ────────────────────────────────────
BASE_DIR = Path(__file__).resolve().parent
RESULTS_DIR = BASE_DIR / "results"
HISTORY_FILE = RESULTS_DIR / "history.csv"


def save_history(profile: Profile, recommendations: list[Recommendation]) -> None:
    """Append recommendation results to history.csv."""
    RESULTS_DIR.mkdir(exist_ok=True)
    targets = estimate_daily_targets(profile)

    with HISTORY_FILE.open("a", encoding="utf-8", newline="") as f:
        fieldnames = [
            "timestamp", "goal", "training", "diet", "craving",
            "bmi", "calorie_target", "protein_target",
            "food", "fdc_id", "calories", "protein", "score",
        ]
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        if f.tell() == 0:
            writer.writeheader()

        for food, score, _ in recommendations:
            writer.writerow({
                "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "goal": profile["goal"],
                "training": profile["training"],
                "diet": profile["diet"],
                "craving": profile["craving"],
                "bmi": f"{targets['bmi']:.1f}",
                "calorie_target": f"{targets['calorie_target']:.0f}",
                "protein_target": f"{targets['protein_target']:.0f}",
                "food": food.name,
                "fdc_id": food.fdc_id,
                "calories": food.calories,
                "protein": food.protein,
                "score": score,
            })

    print(f"\nHistory saved to {HISTORY_FILE}")


def view_history() -> None:
    """Print all previously saved recommendations."""
    if not HISTORY_FILE.exists():
        print("\nNo saved history yet.")
        return

    print("\nSaved History")
    print("-" * 60)
    with HISTORY_FILE.open("r", encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            print(
                f"{row['timestamp']} | {row['goal']} | {row['training']} | "
                f"{row['food']} | target {row.get('calorie_target', 'N/A')} "
                f"kcal/day | score {row['score']}"
            )
