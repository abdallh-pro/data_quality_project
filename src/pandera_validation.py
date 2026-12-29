from pathlib import Path
import pandas as pd
import pandera.pandas as pa

PROCESSED = Path(__file__).resolve().parent.parent / "data" / "processed"
df = pd.read_csv(PROCESSED / "orders_standardized.csv", dtype=str)

# Convert types first: invalid values become empty
typed = df.copy()
for column in ["customer_id", "quantity", "unit_price", "amount"]:
    typed[column] = pd.to_numeric(typed[column], errors="coerce")
typed["order_date"] = pd.to_datetime(typed["order_date"], format="%Y-%m-%d", errors="coerce")

schema = pa.DataFrameSchema(
    {
        "order_id": pa.Column(str, unique=True, report_duplicates="exclude_first"),
        "customer_id": pa.Column(float),
        "order_date": pa.Column("datetime64[ns]", coerce=True),
        "quantity": pa.Column(float, [pa.Check.gt(0), pa.Check(lambda s: s % 1 == 0)]),
        "unit_price": pa.Column(float, pa.Check.gt(0)),
        "amount": pa.Column(float, pa.Check.gt(0)),
        "status": pa.Column(str, pa.Check.isin(["pending", "completed", "cancelled"])),
    },
    checks=pa.Check(
        lambda d: ~((d["quantity"] * d["unit_price"] - d["amount"]).abs() > 0.01),
        name="amount_mismatch",
    ),
)

try:
    schema.validate(typed, lazy=True)  # lazy=True collects all the errors
    print("All rows are valid")
except pa.errors.SchemaErrors as error:
    failures = error.failure_cases
    failures.to_csv(PROCESSED / "pandera_failures.csv", index=False)
    print("Rejected rows:", failures["index"].nunique())