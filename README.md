# AI Fitness Diet & Snack Optimizer

This is a Python programming group project for CPS 3320. The program recommends snacks and simple meals based on a user's fitness goal, training type, diet preference, and craving.

## Features

- Menu-driven command line interface
- Food database loaded from `data/foods.csv`
- Rule-based recommendation scoring
- BMI, BMR, maintenance calories, goal calorie target, and protein target estimates
- Nutrition totals and explanation for each recommendation
- Food search by name, category, tag, or diet
- Recommendation history saved to `results/history.csv`
- Optional nutrition comparison chart saved to `results/recommendation_chart.png` when Matplotlib is installed
- Input validation and exception handling

## Project Structure

```text
ai_fitness/
  main.py
  data/
    foods.csv
  docs/
    AI_Fitness_Report.pdf
  slides/
    AI_Fitness_Presentation.pptx
  results/
    sample_output.txt
  README.md
  requirements.txt
```

## How to Run

Open a terminal in the `ai_fitness` folder and run:

```bash
python3 main.py
```

No external library is required for the main recommendation program. Matplotlib is optional and only used for chart generation. If you enter `y` when the program asks `Create an optional nutrition chart?`, the chart is saved as `results/recommendation_chart.png`.

## Dataset

The dataset is `data/foods.csv`. It is a project-sized subset extracted from the official USDA FoodData Central Foundation Foods CSV release.

Source:

- USDA FoodData Central Downloadable Data
- Release used: Foundation Foods, April 2026 CSV
- Download page: https://fdc.nal.usda.gov/download-datasets/
- Food details can be checked with each row's `source_url`

Nutrition values are official USDA values per 100 g of food. The recommendation columns `category`, `tags`, and `diet` were added by the project team so the Python program can apply rule-based recommendation logic.

## Main Menu

1. Get recommendations
2. Search foods
3. View saved history
4. Show project summary
5. Exit

## Example User Scenario

A user selects:

- Goal: lose fat
- Training type: strength
- Diet: omnivore
- Craving: savory

The system first estimates BMI, maintenance calories, goal calorie target, and protein target. Then it prioritizes lower-calorie, higher-protein foods with savory tags and explains why each food was recommended.
