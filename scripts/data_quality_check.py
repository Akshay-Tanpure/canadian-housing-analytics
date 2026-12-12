import pandas as pd
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parents[1] / "data"

datasets = [
    "housing_price_index.csv",
    "housing_starts.csv"
]

for dataset in datasets:
    df = pd.read_csv(DATA_DIR / dataset, low_memory=False)

    print("\n" + "=" * 50)
    print(f"Dataset: {dataset}")
    print("=" * 50)

    print("Total records:", len(df))
    print("Total columns:", len(df.columns))
    print("Duplicate records:", df.duplicated().sum())

    print("\nMissing values:")
    print(df.isnull().sum())

    numeric = pd.to_numeric(df["VALUE"], errors="coerce")
    invalid = df["VALUE"].notna() & numeric.isna()

    print("\nInvalid numeric values:", invalid.sum())
    print("Missing housing values:", df["VALUE"].isna().sum())

print("\nData quality validation completed.")
