"""
Student Performance Analysis using Python
A beginner-friendly practice project using Pandas and Matplotlib.

Run:
    pip install -r requirements.txt
    python main.py

The dataset is illustrative sample data created for this project.
"""

from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

PROJECT_DIR = Path(__file__).resolve().parent
DATA_FILE = PROJECT_DIR / "student_scores.csv"
OUTPUT_DIR = PROJECT_DIR / "output"
OUTPUT_DIR.mkdir(exist_ok=True)


def load_data():
    """Load the sample student marks dataset."""
    return pd.read_csv(DATA_FILE)


def analyse_data(df):
    """Calculate basic performance statistics."""
    subjects = ["Maths", "Science", "English"]
    df["Average"] = df[subjects].mean(axis=1).round(2)
    df["Result"] = df["Average"].apply(
        lambda score: "Pass" if score >= 40 else "Needs Improvement"
    )

    print("\n--- STUDENT PERFORMANCE SUMMARY ---")
    print(f"Number of students: {len(df)}")
    print(f"Class average: {df['Average'].mean():.2f}")
    print(f"Highest average: {df['Average'].max():.2f}")
    print(f"Lowest average: {df['Average'].min():.2f}")
    print(f"Students passing: {(df['Result'] == 'Pass').sum()}")
    print(f"Students needing improvement: {(df['Result'] != 'Pass').sum()}")

    print("\n--- SUBJECT-WISE AVERAGES ---")
    print(df[subjects].mean().round(2).to_string())

    print("\n--- STUDENT RESULTS ---")
    print(df[["Student", "Average", "Result"]].to_string(index=False))

    df.to_csv(OUTPUT_DIR / "student_results.csv", index=False)
    return df


def create_chart(df):
    """Save a chart showing average marks by subject."""
    subjects = ["Maths", "Science", "English"]
    averages = df[subjects].mean()

    plt.figure(figsize=(7, 5))
    averages.plot(kind="bar")
    plt.title("Average Marks by Subject")
    plt.xlabel("Subject")
    plt.ylabel("Average Marks")
    plt.ylim(0, 100)
    plt.xticks(rotation=0)
    plt.tight_layout()
    chart_path = OUTPUT_DIR / "subject_averages.png"
    plt.savefig(chart_path)
    plt.close()
    print(f"\nChart saved to: {chart_path}")


def main():
    df = load_data()
    results = analyse_data(df)
    create_chart(results)


if __name__ == "__main__":
    main()
