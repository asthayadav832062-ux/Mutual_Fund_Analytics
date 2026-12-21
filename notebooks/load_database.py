import pandas as pd
import os
from sqlalchemy import create_engine

folder = "data/processed"

for file in os.listdir(folder):
    if file.endswith(".csv"):
        df = pd.read_csv(os.path.join(folder, file))

        print("\nDataset:", file)
        print("Columns:", df.columns.tolist())

df = pd.read_csv("data/raw/01_fund_master.csv")

print("\nFund Master Columns:")
print(df.columns.tolist())        

# Connect to SQLite database
engine = create_engine("sqlite:///bluestock_mf.db")

# # Load Fund Master
# fund = pd.read_csv("data/raw/01_fund_master.csv")

# # Select required columns
# fund = fund[
#     ["amfi_code", "fund_house", "scheme_name",
#      "category", "sub_category", "plan"]
# ]

# # Load into dim_fund table
# fund.to_sql(
#     "dim_fund",
#     engine,
#     if_exists="append",
#     index=False
# )

print("Fund data loaded successfully!")


# # Load dates from NAV History
# nav = pd.read_csv("data/processed/nav_history_cleaned.csv")

# # Load dates from Transactions
# transactions = pd.read_csv(
#     "data/processed/investor_transactions_cleaned.csv"
# )

# # Combine dates
# dates = pd.concat([
#     pd.to_datetime(nav["date"], errors="coerce"),
#     pd.to_datetime(transactions["transaction_date"], errors="coerce")
# ]).dropna().drop_duplicates()

# # Create Date Table
# dim_date = pd.DataFrame()
# dim_date["full_date"] = dates.dt.strftime("%Y-%m-%d")
# dim_date["date_id"] = dates.dt.strftime("%Y%m%d").astype(int)
# dim_date["year"] = dates.dt.year
# dim_date["month"] = dates.dt.month
# dim_date["quarter"] = dates.dt.quarter
# dim_date["day"] = dates.dt.day

# dim_date = dim_date.sort_values("date_id")

# # Load into database
# dim_date.to_sql(
#     "dim_date",
#     engine,
#     if_exists="append",
#     index=False
# )

# print("Date data loaded successfully!")
# print("Total dates:", len(dim_date))



# Load NAV History
# nav = pd.read_csv("data/processed/nav_history_cleaned.csv")

# nav["date"] = pd.to_datetime(nav["date"])

# # Create date_id
# nav["date_id"] = nav["date"].dt.strftime("%Y%m%d").astype(int)

# # Select required columns
# fact_nav = nav[["amfi_code", "date_id", "nav"]]

# # Load into database
# fact_nav.to_sql(
#     "fact_nav",
#     engine,
#     if_exists="append",
#     index=False
# )

# print("NAV data loaded successfully!")
# print("Total NAV records:", len(fact_nav))

import pandas as pd
import os
from sqlalchemy import create_engine

folder = "data/processed"

for file in os.listdir(folder):
    if file.endswith(".csv"):
        df = pd.read_csv(os.path.join(folder, file))

        print("\nDataset:", file)
        print("Columns:", df.columns.tolist())

df = pd.read_csv("data/raw/01_fund_master.csv")

print("\nFund Master Columns:")
print(df.columns.tolist())        

# Connect to SQLite database
engine = create_engine("sqlite:///bluestock_mf.db")

# # Load Fund Master
# fund = pd.read_csv("data/raw/01_fund_master.csv")

# # Select required columns
# fund = fund[
#     ["amfi_code", "fund_house", "scheme_name",
#      "category", "sub_category", "plan"]
# ]

# # Load into dim_fund table
# fund.to_sql(
#     "dim_fund",
#     engine,
#     if_exists="append",
#     index=False
# )

print("Fund data loaded successfully!")


# # Load dates from NAV History
# nav = pd.read_csv("data/processed/nav_history_cleaned.csv")

# # Load dates from Transactions
# transactions = pd.read_csv(
#     "data/processed/investor_transactions_cleaned.csv"
# )

# # Combine dates
# dates = pd.concat([
#     pd.to_datetime(nav["date"], errors="coerce"),
#     pd.to_datetime(transactions["transaction_date"], errors="coerce")
# ]).dropna().drop_duplicates()

# # Create Date Table
# dim_date = pd.DataFrame()
# dim_date["full_date"] = dates.dt.strftime("%Y-%m-%d")
# dim_date["date_id"] = dates.dt.strftime("%Y%m%d").astype(int)
# dim_date["year"] = dates.dt.year
# dim_date["month"] = dates.dt.month
# dim_date["quarter"] = dates.dt.quarter
# dim_date["day"] = dates.dt.day

# dim_date = dim_date.sort_values("date_id")

# # Load into database
# dim_date.to_sql(
#     "dim_date",
#     engine,
#     if_exists="append",
#     index=False
# )

# print("Date data loaded successfully!")
# print("Total dates:", len(dim_date))



# Load NAV History
# nav = pd.read_csv("data/processed/nav_history_cleaned.csv")

# nav["date"] = pd.to_datetime(nav["date"])

# # Create date_id
# nav["date_id"] = nav["date"].dt.strftime("%Y%m%d").astype(int)

# # Select required columns
# fact_nav = nav[["amfi_code", "date_id", "nav"]]

# # Load into database
# fact_nav.to_sql(
#     "fact_nav",
#     engine,
#     if_exists="append",
#     index=False
# )

# print("NAV data loaded successfully!")
# print("Total NAV records:", len(fact_nav))

# Load Investor Transactions
# transactions = pd.read_csv(
#     "data/processed/investor_transactions_cleaned.csv"
# )

# # Select required columns
# fact_transactions = transactions[
#     ["amfi_code", "transaction_date",
#      "transaction_type", "amount_inr", "kyc_status"]
# ].copy()

# # Generate unique transaction IDs
# fact_transactions.insert(
#     0,
#     "transaction_id",
#     range(1, len(fact_transactions) + 1)
# )

# # Load into database
# fact_transactions.to_sql(
#     "fact_transactions",
#     engine,
#     if_exists="append",
#     index=False
# )

# print("Transaction data loaded successfully!")
# print("Total transactions:", len(fact_transactions))

# # Load Scheme Performance
# performance = pd.read_csv(
#     "data/processed/scheme_performance_cleaned.csv"
# )

# # Select required columns
# fact_performance = performance[
#     [
#         "amfi_code",
#         "return_1yr_pct",
#         "return_3yr_pct",
#         "return_5yr_pct",
#         "benchmark_3yr_pct",
#         "alpha",
#         "beta",
#         "sharpe_ratio",
#         "sortino_ratio",
#         "std_dev_ann_pct",
#         "max_drawdown_pct",
#         "expense_ratio_pct",
#         "morningstar_rating",
#         "risk_grade"
#     ]
# ]

# # Load into database
# fact_performance.to_sql(
#     "fact_performance",
#     engine,
#     if_exists="append",
#     index=False
# )

# print("Performance data loaded successfully!")
# print("Total performance records:", len(fact_performance))


# Load Scheme Performance for AUM
performance = pd.read_csv(
    "data/processed/scheme_performance_cleaned.csv"
)

# Select required columns
fact_aum = performance[
    ["amfi_code", "aum_crore"]
].copy()

# Load into database
fact_aum.to_sql(
    "fact_aum",
    engine,
    if_exists="append",
    index=False
)

print("AUM data loaded successfully!")
print("Total AUM records:", len(fact_aum))