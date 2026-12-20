import pandas as pd
import os 
folder="data/raw"

for file in os.listdir(folder):
 if file.endswith(".csv"):
  path= os.path.join(folder,file)
df = pd.read_csv(path)

print("\ndataset:",file)
print("shape:",df.shape)
print("\nData Types:")
print(df.dtypes)
print("\nFirst 5 Rows:")
print(df.head())
print("\nMissing Values:")
print(df.isnull().sum())

# Fund Master Analysis

df = pd.read_csv("data/raw/01_fund_master.csv")

print("\nTotal Funds:", len(df))

print("\nUnique Fund Houses:")
print(df["fund_house"].unique())

print("\nUnique Categories:")
print(df["category"].unique())

print("\nUnique Sub-Categories:")
print(df["sub_category"].unique())

print("\nAvailable Columns:")
print(df.columns.tolist())

if "risk_grade" in df.columns:
    print("\nRisk Grades:")
    print(df["risk_grade"].unique())

fund_master = pd.read_csv("data/raw/01_fund_master.csv")
nav_history = pd.read_csv("data/raw/02_nav_history.csv")

print("Total schemes:", len(fund_master))

print("Valid AMFI codes:",
      fund_master["amfi_code"].isin(nav_history["amfi_code"]).sum())

print("Missing AMFI codes:",
      (~fund_master["amfi_code"].isin(nav_history["amfi_code"])).sum())

print("Duplicate AMFI codes:",
      fund_master["amfi_code"].duplicated().sum())

print("Missing NAV values:",
      nav_history["nav"].isnull().sum())