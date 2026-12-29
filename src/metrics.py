from datetime import datetime
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
PROCESSED = ROOT / "data" / "processed"
REPORTS = ROOT / "reports"
REPORTS.mkdir(exist_ok=True)

total = len(pd.read_csv(PROCESSED / "orders_standardized.csv", dtype=str))
valid = len(pd.read_csv(PROCESSED / "orders_valid.csv", dtype=str))
quarantine = pd.read_csv(PROCESSED / "orders_quarantine.csv", dtype=str)

run = {
    "run_date": datetime.now().isoformat(timespec="seconds"),
    "total_rows": total,
    "valid_rows": valid,
    "rejected_rows": len(quarantine),
    "quality_score": round(valid / total * 100, 2),
}

# One row may have several reasons: split them and count each one
reasons = quarantine["reasons"].str.split(";").explode().str.strip()
reason_counts = reasons[reasons != ""].value_counts()

for key, value in run.items():
    print(f"{key}: {value}")
print("\n", reason_counts)

# Append to the history file, writing the header only the first time
history = REPORTS / "quality_history.csv"
pd.DataFrame([run]).to_csv(history, mode="a", header=not history.exists(), index=False)
reason_counts.to_csv(REPORTS / "rejection_reasons.csv")

if run["quality_score"] < 95:
    print("\nALERT: quality score is below 95%")