from pathlib import Path
import pandas as pd

# Chemin construit à partir de l'emplacement du script
CSV_PATH = Path(__file__).resolve().parent.parent / "data" / "raw" / "orders_data_quality_dirty.csv"

df = pd.read_csv(CSV_PATH)

pd.set_option("display.max_columns", None)  # afficher toutes les colonnes
pd.set_option("display.width", 200)

##print(df.head())

print("\n--- Shape ---")
rows, columns = df.shape
print(f"Rows: {rows}")
print(f"Columns: {columns}")

print("\n--- Data types ---")
print(df.dtypes)

print("\n--- Info ---")
df.info()   # prints by itself, no print() needed

print("\n--- Describe (numeric columns) ---")
print(df.describe())

print("\n--- Describe (all columns) ---")
print(df.describe(include="all"))

print("\n--- Missing values ---")
missing = df.isna().sum()
missing_percent = (missing / len(df) * 100).round(2)

report = pd.DataFrame({"missing": missing, "percent": missing_percent})
print(report[report["missing"] > 0].sort_values("missing", ascending=False))

print("\n--- Rows with at least one missing value ---")
print(df.isna().any(axis=1).sum())