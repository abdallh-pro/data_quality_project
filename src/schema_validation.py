from pathlib import Path
import pandas as pd

CSV_PATH = Path(__file__).resolve().parent.parent / "data" / "raw" / "orders_data_quality_dirty.csv"

# column: (expected type, required)
SCHEMA = {
    "order_id": ("int", True),
    "customer_id": ("int", True),
    "order_date": ("date", True),
    "product_id": ("int", True),
    "quantity": ("int", True),
    "unit_price": ("float", True),
    "amount": ("float", True),
    "status": ("str", True),
    "customer_email": ("str", False),
    "city": ("str", False),
    "payment_method": ("str", False),
}

# Read everything as text so Pandas doesn't guess the types
df = pd.read_csv(CSV_PATH, dtype=str)

print("Missing columns:", set(SCHEMA) - set(df.columns))
print("Unexpected columns:", set(df.columns) - set(SCHEMA))

for column, (kind, required) in SCHEMA.items():
    if column not in df.columns:
        continue

    values = df[column]
    missing = values.isna()
    invalid = pd.Series(False, index=df.index)

    if kind in ("int", "float"):
        numbers = pd.to_numeric(values, errors="coerce")
        invalid = ~missing & numbers.isna()
        if kind == "int":
            invalid |= numbers.notna() & (numbers % 1 != 0)
    elif kind == "date":
        dates = pd.to_datetime(values, format="%Y-%m-%d", errors="coerce")
        invalid = ~missing & dates.isna()

    required_missing = missing.sum() if required else 0
    print(f"{column}: invalid type = {invalid.sum()}, required but missing = {required_missing}")