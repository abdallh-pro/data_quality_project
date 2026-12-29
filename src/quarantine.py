from pathlib import Path
import pandas as pd

PROCESSED = Path(__file__).resolve().parent.parent / "data" / "processed"
INPUT_PATH = PROCESSED / "orders_standardized.csv"

try:
    df = pd.read_csv(INPUT_PATH, dtype=str)
except FileNotFoundError:
    raise SystemExit("File not found: run cleaning.py first.")

quantity = pd.to_numeric(df["quantity"], errors="coerce")
price = pd.to_numeric(df["unit_price"], errors="coerce")
amount = pd.to_numeric(df["amount"], errors="coerce")
date = pd.to_datetime(df["order_date"], format="%Y-%m-%d", errors="coerce")

rules = {
    "missing_customer_id": df["customer_id"].isna(),
    "invalid_quantity": ~((quantity > 0) & (quantity % 1 == 0)),
    "invalid_unit_price": ~(price > 0),
    "invalid_amount": ~(amount > 0),
    "amount_mismatch": (quantity * price - amount).abs() > 0.01,
    "invalid_date": date.isna(),
    "invalid_status": ~df["status"].isin(["pending", "completed", "cancelled"]),
    "duplicate_order_id": df["order_id"].duplicated(),
}

reasons =pd.Series("", index=df.index)
for name,broken in rules.items():
    reasons[broken] += name + "; "
    print(f"{name}: {broken.sum()}")

rejected = reasons != ""

df[~rejected].to_csv(PROCESSED / "orders_valid.csv", index=False)
df[rejected].assign(reasons=reasons[rejected]).to_csv(PROCESSED / "orders_quarantine.csv", index=False)

print("Files saved in:", PROCESSED)