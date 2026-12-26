
import requests
import pandas as pd
import os

# Project raw data folder
raw_path = "data/raw"
os.makedirs(raw_path, exist_ok=True)

# Scheme codes from the original project requirements
scheme_codes = [
    125497,
    119551,
    120503,
    118632,
    119092,
    120841
]

for code in scheme_codes:

    print("\\nFetching NAV for scheme code:", code)

    url = f"https://api.mfapi.in/mf/{code}"

    try:
        response = requests.get(url, timeout=30)
        response.raise_for_status()

        result = response.json()

        metadata = result.get("meta", {})
        nav_data = result.get("data", [])

        if not metadata or not nav_data:
            print("WARNING: No valid metadata or NAV data for", code)
            continue

        df = pd.DataFrame(nav_data)

        df["scheme_code"] = metadata.get("scheme_code")
        df["scheme_name"] = metadata.get("scheme_name")
        df["fund_house"] = metadata.get("fund_house")
        df["scheme_category"] = metadata.get("scheme_category")

        filename = f"mfapi_nav_{code}.csv"
        filepath = os.path.join(raw_path, filename)

        df.to_csv(filepath, index=False)

        print("Saved:", filepath)
        print("Actual scheme:", metadata.get("scheme_name"))
        print("Fund house:", metadata.get("fund_house"))
        print("NAV records:", len(df))

    except Exception as error:
        print("ERROR for scheme", code, ":", error)
