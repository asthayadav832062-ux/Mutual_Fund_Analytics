
import pandas as pd

scheme_performance = pd.read_csv(
    "data/processed/scheme_performance_cleaned.csv"
)

fund_scorecard = pd.read_csv(
    "data/processed/fund_scorecard.csv"
)

recommender_data = scheme_performance.merge(
    fund_scorecard[["amfi_code", "Sharpe_Ratio", "Fund_Score"]],
    on="amfi_code",
    how="inner"
)

def recommend_funds(user_risk):
    filtered = recommender_data[
        recommender_data["risk_grade"].str.strip().str.lower()
        == user_risk.strip().lower()
    ].copy()

    filtered = filtered.sort_values(
        "Sharpe_Ratio", ascending=False
    )

    return filtered.head(3)[
        ["scheme_name", "risk_grade", "Sharpe_Ratio", "Fund_Score"]
    ]

if __name__ == "__main__":
    print(recommend_funds("Moderate"))
