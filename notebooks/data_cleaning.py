import pandas as pd
import os

# Load NAV history dataset
df = pd.read_csv("data/raw/02_nav_history.csv")

print("Original Shape:", df.shape)

print("\nFirst 5 Rows:")
print(df.head())

print("\nData Types:")
print(df.dtypes)

print("\nMissing Values:")
print(df.isnull().sum())

# Convert date column to datetime
df["date"] = pd.to_datetime(
    df["date"],
    format="mixed",
    dayfirst=True,
    errors="coerce"
    )

print("\nDate Data Type:")
print(df["date"].dtype)

print("\nFirst 5 Dates:")
print(df["date"].head())

# Check duplicates
print("Duplicates before cleaning:", df.duplicated().sum())

# Remove duplicates
df = df.drop_duplicates()

print("Duplicates after cleaning:", df.duplicated().sum())
print("Cleaned Shape:", df.shape)

# Check invalid NAV values
print("Invalid NAV values:", (df["nav"] <= 0).sum())

# Keep only valid NAV values
df = df[df["nav"] > 0]

print("Shape after NAV validation:", df.shape)

# Check missing NAV before filling
print("Missing NAV before:", df["nav"].isnull().sum())

# Forward fill NAV within each scheme
df["nav"] = df.groupby("amfi_code")["nav"].ffill()

# Check missing NAV after filling
print("Missing NAV after:", df["nav"].isnull().sum())

# Create processed folder if not exists
os.makedirs("data/processed", exist_ok=True)

# Save cleaned NAV history
df.to_csv(
    "data/processed/nav_history_cleaned.csv",
    index=False
)

print("Cleaned NAV History saved successfully!")
print("Final Shape:", df.shape)

# Load Investor Transactions
transactions = pd.read_csv(
    "data/raw/08_investor_transactions.csv"
)

print("\nInvestor Transactions Shape:")
print(transactions.shape)

print("\nFirst 5 Rows:")
print(transactions.head())

print("\nData Types:")
print(transactions.dtypes)

print("\nMissing Values:")
print(transactions.isnull().sum())

print("\nUnique Transaction Types:")
print(transactions["transaction_type"].unique())

transactions["transaction_date"] = pd.to_datetime(
    transactions["transaction_date"],
    format="mixed",
    errors="coerce"
)

print("Transaction Date Type:")
print(transactions["transaction_date"].dtype)

print("Invalid Dates:")
print(transactions["transaction_date"].isnull().sum())

print("Invalid Amounts:", (transactions["amount_inr"] <= 0).sum())

transactions = transactions[transactions["amount_inr"] > 0]

print("Shape after Amount Validation:", transactions.shape)


print("\nUnique KYC Status:")
print(transactions["kyc_status"].unique())

print("KYC Status Counts:")
print(transactions["kyc_status"].value_counts())

print("\nMissing KYC Status:")
print(transactions["kyc_status"].isnull().sum())


print("Duplicates before:", transactions.duplicated().sum())

transactions = transactions.drop_duplicates()

print("Duplicates after:", transactions.duplicated().sum())
print("Final Shape:", transactions.shape)

os.makedirs("data/processed", exist_ok=True)

transactions.to_csv(
    "data/processed/investor_transactions_cleaned.csv",
    index=False
)

print("Investor Transactions cleaned and saved successfully!")

# Load Scheme Performance dataset
performance = pd.read_csv(
    "data/raw/07_scheme_performance.csv"
)

print("\nScheme Performance Shape:")
print(performance.shape)

print("\nFirst 5 Rows:")
print(performance.head())

print("\nData Types:")
print(performance.dtypes)

print("\nMissing Values:")
print(performance.isnull().sum())


return_columns = [
    "return_1yr_pct",
    "return_3yr_pct",
    "return_5yr_pct"
]

print("\nReturn Columns Data Types:")
print(performance[return_columns].dtypes)

print("\nReturn Values Summary:")
print(performance[return_columns].describe())

print("\nInvalid Expense Ratios:")
print(
    ((performance["expense_ratio_pct"] < 0.1) |
     (performance["expense_ratio_pct"] > 2.5)).sum()
)

print("\nUnique Risk Grades:")
print(performance["risk_grade"].unique())

print("\nRisk Grade Counts:")
print(performance["risk_grade"].value_counts())

print("Duplicates before:", performance.duplicated().sum())

performance = performance.drop_duplicates()

print("Duplicates after:", performance.duplicated().sum())
print("Final Shape:", performance.shape)

os.makedirs("data/processed", exist_ok=True)

performance.to_csv(
    "data/processed/scheme_performance_cleaned.csv",
    index=False
)

print("Scheme Performance cleaned and saved successfully!")
print("Final Shape:", performance.shape)