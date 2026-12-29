from pathlib import Path
import pandas as pd

CSV_PATH = Path(__file__).resolve().parent.parent / "data" / "raw" / "orders_data_quality_dirty.csv"
df = pd.read_csv(CSV_PATH)

quantity = pd.to_numeric(df["quantity"], errors="coerce")
unit_price = pd.to_numeric(df["unit_price"], errors="coerce")
amount = pd.to_numeric(df["amount"], errors="coerce")
order_date = pd.to_datetime(df["order_date"], format="%Y-%m-%d", errors="coerce")

print("--- Duplicates ---")
print("Identical rows:", df.duplicated().sum())
print("Repeated order_id:", df["order_id"].duplicated().sum())

print("\n--- Business rules ---")
print("quantity <= 0:", (quantity <= 0).sum())
print("unit_price <= 0:", (unit_price <= 0).sum())
print("amount <= 0:", (amount <= 0).sum())

# Allow a difference of one cent because of decimal rounding
difference = (quantity * unit_price - amount).abs()
print("amount != quantity * unit_price:", (difference > 0.01).sum())

print("Dates in the future:", (order_date > pd.Timestamp.today()).sum())

email = df["customer_email"].dropna().astype(str)
valid_email = email.str.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+")
print("Badly formatted emails:", (~valid_email).sum())

print("\n--- Categories ---")
for column in ["status", "city", "payment_method"]:
    print(f"\n{df[column].value_counts(dropna=False)}")