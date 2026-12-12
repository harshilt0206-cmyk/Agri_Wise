"""Import clearly-labelled synthetic AgriWise market demo rows into market_prices.

These rows are generated from historical Karnataka CSV price ranges.
They are NOT observed market prices and must not be used for trading/farm decisions.
"""
import csv
import os
from pathlib import Path
import mysql.connector
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env")
CSV_PATH = BASE_DIR / "market_demo_prices.csv"

def main():
    required = ["MYSQL_HOST", "MYSQL_USER", "MYSQL_PASSWORD", "MYSQL_DATABASE"]
    missing = [key for key in required if not os.getenv(key)]
    if missing:
        raise SystemExit("Missing database settings in ai-services/.env: " + ", ".join(missing))

    connection = mysql.connector.connect(
        host=os.getenv("MYSQL_HOST"),
        user=os.getenv("MYSQL_USER"),
        password=os.getenv("MYSQL_PASSWORD"),
        database=os.getenv("MYSQL_DATABASE"),
    )
    cursor = connection.cursor()
    inserted = 0
    try:
        with CSV_PATH.open("r", encoding="utf-8-sig", newline="") as file:
            for row in csv.DictReader(file):
                identity = (
                    row["state"], row["district"], row["market"], row["commodity"],
                    row["variety"], row["grade"], row["arrival_date"], row["source"]
                )
                cursor.execute(
                    """SELECT id FROM market_prices
                       WHERE state=%s AND district=%s AND market=%s AND commodity=%s
                       AND variety=%s AND grade=%s AND arrival_date=%s AND source=%s
                       LIMIT 1""",
                    identity,
                )
                if cursor.fetchone():
                    continue
                cursor.execute(
                    """INSERT INTO market_prices
                       (state,district,market,commodity,variety,grade,arrival_date,
                        min_price,max_price,modal_price,source)
                       VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)""",
                    (
                        row["state"], row["district"], row["market"], row["commodity"],
                        row["variety"], row["grade"], row["arrival_date"],
                        float(row["min_price"]), float(row["max_price"]),
                        float(row["modal_price"]), row["source"],
                    ),
                )
                inserted += 1
        connection.commit()
        print(f"Inserted {inserted} simulated demo rows.")
        print("IMPORTANT: Filter source='SIMULATED_DEMO_NOT_LIVE' in the UI.")
    finally:
        cursor.close()
        connection.close()

if __name__ == "__main__":
    main()
