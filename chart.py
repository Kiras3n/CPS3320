"""Optional Matplotlib nutrition comparison chart."""

from __future__ import annotations

import os
from pathlib import Path

from food_item import Recommendation

# ── Path configuration ────────────────────────────────────
BASE_DIR = Path(__file__).resolve().parent
RESULTS_DIR = BASE_DIR / "results"


def create_chart(recommendations: list[Recommendation]) -> None:
    """Generate a calories/protein bar chart PNG if Matplotlib is installed."""
    if not recommendations:
        return

    RESULTS_DIR.mkdir(exist_ok=True)
    _setup_matplotlib_env()

    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
    except ImportError:
        print("Matplotlib is not installed, so the chart was skipped.")
        print("Install it with: pip install matplotlib")
        return

    names = [r[0].name for r in recommendations]
    calories = [r[0].calories for r in recommendations]
    protein = [r[0].protein for r in recommendations]
    chart_file = RESULTS_DIR / "recommendation_chart.png"

    try:
        positions = list(range(len(names)))
        fig, ax = plt.subplots(figsize=(10, 5.5))
        ax.bar(
            [p - 0.18 for p in positions], calories,
            width=0.36, label="Calories", color="#2F7D59",
        )
        ax.bar(
            [p + 0.18 for p in positions], protein,
            width=0.36, label="Protein (g)", color="#2D5B8A",
        )
        ax.set_xticks(positions)
        ax.set_xticklabels(names, rotation=15, ha="right")
        ax.set_title("Recommendation Nutrition Comparison")
        ax.set_ylabel("Amount per 100 g")
        ax.legend()
        ax.grid(axis="y", alpha=0.25)
        fig.tight_layout()
        fig.savefig(chart_file, dpi=160)
        plt.close(fig)
        print(f"Chart image saved to: {chart_file}")
        print("Open this PNG file to view the chart.")
    except Exception as error:
        print(f"Chart could not be created: {error}")


def _setup_matplotlib_env() -> None:
    """Point Matplotlib config to results/ so it works without ~/.matplotlib."""
    mpl_dir = RESULTS_DIR / ".matplotlib"
    mpl_dir.mkdir(exist_ok=True)
    os.environ.setdefault("MPLCONFIGDIR", str(mpl_dir))
