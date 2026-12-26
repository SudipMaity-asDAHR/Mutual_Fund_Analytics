
import pandas as pd
import os

raw_path = "data/raw"

csv_files = [
    "01_fund_master.csv",
    "02_nav_history (1).csv",
    "03_aum_by_fund_house.csv",
    "04_monthly_sip_inflows.csv",
    "05_category_inflows.csv",
    "06_industry_folio_count.csv",
    "07_scheme_performance.csv",
    "08_investor_transactions.csv",
    "09_portfolio_holdings.csv",
    "10_benchmark_indices.csv"
]

for filename in csv_files:
    file_path = os.path.join(raw_path, filename)

    df = pd.read_csv(file_path)

    print("\\n" + "=" * 60)
    print("DATASET:", filename)
    print("=" * 60)

    print("\\nShape:", df.shape)

    print("\\nData Types:")
    print(df.dtypes)

    print("\\nFirst Five Rows:")
    print(df.head())

    print("\\nMissing Values:")
    print(df.isnull().sum())

    print("\\nDuplicate Rows:", df.duplicated().sum())
