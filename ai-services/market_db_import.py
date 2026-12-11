
import pandas as pd
import mysql.connector
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
CSV_FILE = BASE_DIR / "karnataka_cleaned_prices.csv"

DB_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "appu@123",
    "database": "agriwise_db"
}

def main():
    print("AGRIWISE - MYSQL MARKET IMPORT")
    print("--------------------------------")

    if not CSV_FILE.exists():
        print("ERROR: Karnataka CSV file not found.")
        return

    df = pd.read_csv(CSV_FILE)

    if df.empty:
        print("ERROR: CSV contains no records.")
        return

    df = df.where(pd.notna(df), None)

    try:
        connection = mysql.connector.connect(**DB_CONFIG)
        cursor = connection.cursor()

        sql = """
        INSERT INTO market_prices
        (state, district, market, commodity, variety, grade,
         arrival_date, min_price, max_price, modal_price, source)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        """

        records = []
        for _, row in df.iterrows():
            records.append((
                row["state"],
                row["district"],
                row["market"],
                row["commodity"],
                row["variety"],
                row["grade"],
                row["arrival_date"],
                row["min_price"],
                row["max_price"],
                row["modal_price"],
                "data.gov.in"
            ))

        cursor.executemany(sql, records)
        connection.commit()

        print("Import successful!")
        print("CSV records:", len(records))
        print("Inserted rows:", cursor.rowcount)

        cursor.execute("SELECT COUNT(*) FROM market_prices")
        print("Total database rows:", cursor.fetchone()[0])

    except mysql.connector.Error as error:
        print("MYSQL ERROR:", error)

    finally:
        if "cursor" in locals():
            cursor.close()
        if "connection" in locals() and connection.is_connected():
            connection.close()

if __name__ == "__main__":
    main()
