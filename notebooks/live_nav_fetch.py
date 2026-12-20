import requests
import pandas as pd
import os

url = "https://api.mfapi.in/mf/125497"

response = requests.get(url, timeout=30)
response.raise_for_status()

data = response.json()

nav_df = pd.DataFrame(data["data"])

nav_df["scheme_code"] = data["meta"]["scheme_code"]

os.makedirs("data/raw", exist_ok=True)

nav_df.to_csv("data/raw/live_nav_125497.csv", index=False)

print("NAV data fetched successfully!")
print(nav_df.head())
print("Total records:", len(nav_df))

scheme_codes = {
    "SBI_Bluechip": 119551,
    "ICICI_Bluechip": 120503,
    "Nippon_Large_Cap": 118632,
    "Axis_Bluechip": 119092,
    "Kotak_Bluechip": 120841
}

for fund_name, code in scheme_codes.items():

    url = f"https://api.mfapi.in/mf/{code}"

    response = requests.get(url, timeout=30)
    response.raise_for_status()

    data = response.json()

    df = pd.DataFrame(data["data"])
    df["scheme_code"] = code
    df["fund_name"] = fund_name

    file_name = f"data/raw/{fund_name}_NAV.csv"
    df.to_csv(file_name, index=False)

    print(f"{fund_name}: {len(df)} records saved")