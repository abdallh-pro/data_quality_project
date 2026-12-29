from getpass import getpass
from pathlib import Path
import pandas as pd
from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL


PROCESSED = Path(__file__).resolve().parent.parent / "data" / "processed"
df = pd.read_csv(PROCESSED / "orders_valid.csv", dtype=str)

for column in ["customer_id", "quantity"]:
    df[column] = pd.to_numeric(df[column]).astype("int64")
for column in ["unit_price", "amount"]:
    df[column] = pd.to_numeric(df[column])
df["order_date"] = pd.to_datetime(df["order_date"]).dt.date

url = URL.create(
    "postgresql+psycopg2",
    username="postgres",
    password=getpass("Mot de passe PostgreSQL : "),
    host="localhost",
    port=5432,
    database="data_quality",
)
engine = create_engine(url)

df.to_sql("orders", engine, if_exists="replace", index=False)

with engine.connect() as connection:
    print("Lignes chargées :", connection.execute(text("SELECT COUNT(*) FROM orders")).scalar())