
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

# Automatically locate the downloaded file
possible_files = [
    BASE_DIR / "karnataka_market_prices.csv",
    BASE_DIR / "karnataka_market_prices.xlsx.csv",
    BASE_DIR / "market_prices.csv"
]

INPUT_FILE = next(
    (file for file in possible_files if file.exists()),
    None
)

def main():

    print("\nAGRIWISE - MARKET CSV IMPORT")
    print("--------------------------------")

    if INPUT_FILE is None:
        print("ERROR: Market data file not found.")
        print("Files currently available:")
        for file in BASE_DIR.iterdir():
            if file.is_file():
                print(" -", file.name)
        return

    print("Reading:", INPUT_FILE.name)

    df = pd.read_csv(INPUT_FILE)

    print("Original records:", len(df))

    # Rename columns
    df = df.rename(columns={
        "State": "state",
        "District": "district",
        "Market": "market",
        "Commodity": "commodity",
        "Variety": "variety",
        "Grade": "grade",
        "Arrival_Date": "arrival_date",
        "Min_x0020_Price": "min_price",
        "Max_x0020_Price": "max_price",
        "Modal_x0020_Price": "modal_price"
    })

    required = [
        "state", "district", "market", "commodity",
        "variety", "grade", "arrival_date",
        "min_price", "max_price", "modal_price"
    ]

    missing = [col for col in required if col not in df.columns]

    if missing:
        print("Missing columns:", missing)
        print("Please check the downloaded dataset.")
        return

    # Clean text fields
    for col in ["state", "district", "market",
                "commodity", "variety", "grade"]:
        df[col] = df[col].fillna("").astype(str).str.strip()

    # Convert prices
    for col in ["min_price", "max_price", "modal_price"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    # Convert dates
    df["arrival_date"] = pd.to_datetime(
        df["arrival_date"],
        format="%d/%m/%Y",
        errors="coerce"
    ).dt.strftime("%Y-%m-%d")

    # Remove invalid records
    df = df.dropna(subset=[
        "arrival_date", "min_price",
        "max_price", "modal_price"
    ])

    # Save all states
    df.to_csv(BASE_DIR / "clean_market_prices.csv", index=False)

    # Filter Karnataka
    karnataka = df[
        df["state"].str.casefold() == "karnataka"
    ].copy()

    karnataka.to_csv(
        BASE_DIR / "karnataka_cleaned_prices.csv",
        index=False
    )

    print("\nIMPORT SUCCESS!")
    print("--------------------------------")
    print("Total clean records:", len(df))
    print("Karnataka records:", len(karnataka))
    print("All states saved: clean_market_prices.csv")
    print("Karnataka saved: karnataka_cleaned_prices.csv")

    print("\nVegetable/commodity summary:")
    print(karnataka["commodity"].value_counts().head(15))

if __name__ == "__main__":
    main()
