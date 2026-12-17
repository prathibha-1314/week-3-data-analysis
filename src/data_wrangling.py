"""Week 3: Python & Data Wrangling.
Run from the repository root: python src/data_wrangling.py
"""
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "data.csv"
OUT = ROOT / "outputs"
OUT.mkdir(exist_ok=True)

def load_data(path=DATA):
    """Load the supplied CSV into a DataFrame."""
    return pd.read_csv(path)

def clean_data(data):
    """Clean missing values/duplicates and add useful analytical columns."""
    df = data.copy()
    df["Date"] = (df["Date"].astype("string").str.strip()
                  .str.strip("'").str.strip('"'))
    df["Date"] = pd.to_datetime(df["Date"], errors="coerce").ffill()
    df["Calories"] = pd.to_numeric(df["Calories"], errors="coerce")
    df["Calories"] = df["Calories"].fillna(df["Calories"].median())
    df = df.drop_duplicates().copy()
    df["Pulse_Range"] = df["Maxpulse"] - df["Pulse"]
    df["Duration_Category"] = pd.cut(
        df["Duration"], bins=[0, 30, 60, float("inf")],
        labels=["Short", "Medium", "Long"], include_lowest=True
    )
    df["Calories_Per_Minute"] = df["Calories"] / df["Duration"]
    return df

def main():
    raw = load_data()
    print("RAW SHAPE:", raw.shape)
    print("\nMISSING VALUES BEFORE CLEANING:\n", raw.isna().sum())
    print("DUPLICATE ROWS BEFORE CLEANING:", raw.duplicated().sum())

    cleaned = clean_data(raw)
    print("\nCLEANED SHAPE:", cleaned.shape)
    print("MISSING VALUES AFTER CLEANING:", cleaned.isna().sum().sum())
    print(cleaned.head())

    cleaned.to_csv(OUT / "cleaned_data.csv", index=False)
    filtered = cleaned[cleaned["Duration"] >= 45].copy()
    filtered.to_csv(OUT / "filtered_workouts_45min_plus.csv", index=False)
    cleaned.describe().to_csv(OUT / "descriptive_statistics.csv")

    summary = cleaned.groupby("Duration_Category", observed=True).agg(
        Workout_Count=("Duration", "count"),
        Avg_Calories=("Calories", "mean"),
        Avg_Pulse=("Pulse", "mean")
    ).reset_index()
    summary.to_csv(OUT / "summary_by_duration_category.csv", index=False)

    plt.figure(figsize=(8, 5))
    plt.hist(cleaned["Calories"], bins=8, edgecolor="black")
    plt.title("Distribution of Calories Burned")
    plt.xlabel("Calories"); plt.ylabel("Workout Count")
    plt.tight_layout(); plt.savefig(OUT / "calories_distribution.png", dpi=160)
    plt.close()

    plt.figure(figsize=(8, 5))
    sns.scatterplot(data=cleaned, x="Duration", y="Calories",
                    hue="Duration_Category", s=75)
    plt.title("Workout Duration vs Calories Burned")
    plt.tight_layout(); plt.savefig(OUT / "duration_vs_calories.png", dpi=160)
    plt.close()

    numeric = cleaned.select_dtypes(include="number")
    plt.figure(figsize=(8, 6))
    sns.heatmap(numeric.corr(), annot=True, fmt=".2f", center=0)
    plt.title("Workout Metrics Correlation")
    plt.tight_layout(); plt.savefig(OUT / "correlation_heatmap.png", dpi=160)
    plt.close()
    print("\nAnalysis complete. Outputs saved in outputs/.")

if __name__ == "__main__":
    main()
