from pathlib import Path
import pandas as pd

PROCESSED = Path(__file__).resolve().parent.parent / "data" / "processed"
valid = pd.read_csv(PROCESSED / "orders_valid.csv")
quarantine = pd.read_csv(PROCESSED / "orders_quarantine.csv")


def test_no_row_is_lost():
    assert len(valid) + len(quarantine) == 5000

def test_order_id_is_unique():
    assert valid["order_id"].is_unique

def test_required_values_present():
    columns = ["order_id", "customer_id", "order_date", "quantity", "amount", "status"]
    assert valid[columns].notna().all().all()

def test_numbers_are_positive():
    assert (valid[["quantity", "unit_price", "amount"]] > 0).all().all()

def test_amount_is_consistent():
    difference = (valid["quantity"] * valid["unit_price"] - valid["amount"]).abs()
    assert (difference <= 0.01).all()

def test_every_rejection_has_a_reason():
    assert quarantine["reasons"].notna().all()