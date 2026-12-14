"""
Student Performance Analyzer  (PS No. 88)
Reads student marks from a CSV file, calculates total / percentage / grade,
shows statistics and plots charts.

Run:  python student_performance_analyzer.py
Needs: pip install pandas numpy matplotlib
"""

import os
import sys

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

SUBJECTS = ["Maths", "Physics", "Chemistry"]
MAX_MARKS = 100
TOTAL_MARKS = MAX_MARKS * len(SUBJECTS)  # 300


def get_grade(percentage):
    """Return grade for a percentage."""
    if percentage >= 90:
        return "A"
    if percentage >= 75:
        return "B"
    if percentage >= 60:
        return "C"
    if percentage >= 40:
        return "D"
    return "F"


def load_data(filename):
    """Load CSV, validate marks, skip invalid rows, add Total/Percentage/Grade."""
    try:
        # Read everything as text so invalid values like 'abc' are not lost
        raw = pd.read_csv(filename, dtype=str)
    except FileNotFoundError:
        print(f"Error: file '{filename}' not found.")
        return None
    except Exception as e:
        print(f"Error reading file: {e}")
        return None

    raw.columns = [c.strip() for c in raw.columns]
    missing = [c for c in ["Name"] + SUBJECTS if c not in raw.columns]
    if missing:
        print(f"Error: missing column(s) in CSV: {', '.join(missing)}")
        return None

    valid_rows = []
    for _, row in raw.iterrows():
        name = str(row["Name"]).strip()
        marks = {}
        row_ok = True
        for subject in SUBJECTS:
            value = row[subject]
            number = pd.to_numeric(value, errors="coerce")
            if pd.isna(number) or not (0 <= number <= MAX_MARKS):
                print(f"Invalid marks for {name} in {subject}: '{value}'. Row skipped.")
                row_ok = False
                break
            marks[subject] = float(number)
        if row_ok:
            valid_rows.append({"Name": name, **marks})

    df = pd.DataFrame(valid_rows, columns=["Name"] + SUBJECTS)
    if df.empty:
        return df

    df["Total"] = df[SUBJECTS].sum(axis=1)
    df["Percentage"] = df["Total"] / TOTAL_MARKS * 100
    df["Grade"] = df["Percentage"].apply(get_grade)
    return df


def show_results(df):
    """Menu option 1: print each student's result."""
    print("\n--- Result ---")
    for _, r in df.iterrows():
        print(f"{r['Name']} | {r['Total']:g} | {r['Percentage']:.2f}% | {r['Grade']}")


def show_statistics(df):
    """Menu option 2: statistics, topper, subject averages and charts."""
    pct = df["Percentage"].to_numpy()

    mean = np.mean(pct)
    median = np.median(pct)
    std = np.std(pct)  # population std (ddof=0) -> matches expected 15.77

    print("\n--- Statistics ---")
    print(f"Mean %: {mean:.2f} | Median %: {median:.2f} | Std Dev: {std:.2f}")

    topper = df.loc[df["Percentage"].idxmax()]
    print(f"Topper: {topper['Name']} ({topper['Percentage']:.2f}%)")

    averages = df[SUBJECTS].mean()
    avg_text = ", ".join(f"{s} {averages[s]:.2f}" for s in SUBJECTS)
    print(f"Subject averages: {avg_text}")

    # Bar chart - subject averages
    plt.figure("Subject Averages", figsize=(7, 5))
    bars = plt.bar(SUBJECTS, averages.values, color=["#4C72B0", "#55A868", "#C44E52"])
    plt.bar_label(bars, fmt="%.2f")
    plt.title("Subject-wise Average Marks")
    plt.xlabel("Subjects")
    plt.ylabel("Average Marks (out of 100)")
    plt.ylim(0, 100)
    plt.grid(axis="y", linestyle="--", alpha=0.5)
    plt.tight_layout()

    # Histogram - percentage distribution
    plt.figure("Percentage Distribution", figsize=(7, 5))
    plt.hist(pct, bins=range(0, 101, 10), color="#8172B2", edgecolor="black")
    plt.title("Distribution of Student Percentages")
    plt.xlabel("Percentage")
    plt.ylabel("Number of Students")
    plt.xticks(range(0, 101, 10))
    plt.grid(axis="y", linestyle="--", alpha=0.5)
    plt.tight_layout()

    print("Bar chart displayed")
    plt.show()


def main():
    # Look for the CSV next to this script (works when run from VS Code)
    base_dir = os.path.dirname(os.path.abspath(__file__))
    default_file = os.path.join(base_dir, "students.csv")

    filename = input("Enter CSV file name (press Enter for students.csv): ").strip()
    if not filename:
        filename = default_file
    elif not os.path.isabs(filename) and not os.path.exists(filename):
        filename = os.path.join(base_dir, filename)

    df = load_data(filename)
    if df is None:
        sys.exit(1)

    while True:
        print("\n===== Student Performance Analyzer =====")
        print("1. Result")
        print("2. Statistics")
        print("3. Exit")
        choice = input("Enter your choice (1-3): ").strip()

        if choice == "1":
            if df.empty:
                print("No valid student data available.")
            else:
                show_results(df)
        elif choice == "2":
            if df.empty:
                print("No valid student data available.")
            else:
                show_statistics(df)
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1, 2 or 3.")


if __name__ == "__main__":
    main()
