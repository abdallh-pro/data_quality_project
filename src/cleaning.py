from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
CSV_PATH = ROOT / "data" / "raw" / "orders_data_quality_dirty.csv"
OUTPUT_PATH = ROOT / "data" / "processed" / "orders_standardized.csv"

# dtype=str keeps the original values exactly as they are
df = pd.read_csv(CSV_PATH, dtype=str)

df["city"] = (df["city"].str.title().str.strip().replace("None","Unknown").fillna("Unknown"))

for column in ["status", "payment_method", "customer_email"]:
    df[column] = df[column].str.strip().str.lower()

OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
df.to_csv(OUTPUT_PATH, index=False)

print(df["city"].value_counts())
print("Saved to:", OUTPUT_PATH)