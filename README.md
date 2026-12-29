# Data Quality Project

A Python project that inspects, cleans and validates order data, separates invalid rows, and loads the valid ones into PostgreSQL.

## Project structure

```
data_quality_project/
├── data/
│   ├── raw/                        # Original data (do not edit)
│   ├── other/
│   └── processed/                  # Files produced by the scripts
│       ├── orders_standardized.csv
│       ├── orders_cleaned.csv
│       ├── orders_valid.csv
│       ├── orders_rejected.csv
│       └── pandera_failures.csv
├── src/
│   ├── inspection.py               # Explore the data
│   ├── cleaning.py                 # Clean the data
│   ├── quality_checks.py           # Check data quality rules
│   ├── outliers.py                 # Detect unusual values
│   ├── schema_validation.py        # Check columns and types
│   ├── pandera_validation.py       # Validate with Pandera
│   ├── quarantine.py               # Separate rejected rows
│   └── load_postgres.py            # Load valid rows into PostgreSQL
└── README.md
```

## Requirements

- Python 3.13
- PostgreSQL, with a database named `data_quality`

## Installation

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install pandas pandera sqlalchemy psycopg2-binary
```

## Usage

Run the scripts from the project folder, in this order:

```powershell
python src/inspection.py
python src/cleaning.py
python src/quality_checks.py
python src/outliers.py
python src/schema_validation.py
python src/pandera_validation.py
python src/quarantine.py
python src/load_postgres.py
```

The last script asks for your PostgreSQL password. It connects as `postgres` on `localhost:5432`.

**Warning:** `load_postgres.py` replaces the existing `orders` table.
