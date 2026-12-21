import sqlite3

conn = sqlite3.connect("bluestock_mf.db")
cursor = conn.cursor()

tables = [
    "dim_fund",
    "dim_date",
    "fact_nav",
    "fact_transactions",
    "fact_performance",
    "fact_aum"
]

for table in tables:
    cursor.execute(f"SELECT COUNT(*) FROM {table}")
    count = cursor.fetchone()[0]
    print(f"{table}: {count} rows")

conn.close()

import pandas as pd

files = {
    "fact_nav": "data/processed/nav_history_cleaned.csv",
    "fact_transactions": "data/processed/investor_transactions_cleaned.csv",
    "fact_performance": "data/processed/scheme_performance_cleaned.csv"
}

for table, file in files.items():
    df = pd.read_csv(file)
    print(table, "CSV rows:", len(df))