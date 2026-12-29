from pathlib import Path
import pandas as pd

CSV_PATH = Path(__file__).resolve().parent.parent / "data" / "raw" / "orders_data_quality_dirty.csv"
df = pd.read_csv(CSV_PATH)

print("--- Missing values (%) ---")
print((df.isna().mean() * 100).round(2))

print("\n--- Outliers (IQR method) ---")
for column in ["quantity", "unit_price", "amount"]:
    values = pd.to_numeric(df[column], errors="coerce")
    q1 = values.quantile(0.25)
    q3 = values.quantile(0.75)
    iqr = q3 - q1
    low = q1 - 1.5 * iqr
    high = q3 + 1.5 * iqr

    outliers = df[(values < low) | (values > high)]
    print(f"\n{column}: normal range [{low:.2f}, {high:.2f}], outliers = {len(outliers)}")
    print(outliers[["order_id", "quantity", "unit_price", "amount"]].head())