import os
import time
import requests
import mysql.connector

from pathlib import Path
from datetime import datetime, date
from dotenv import load_dotenv

# ============================================================
# CONFIGURATION
# ============================================================

BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env")

API_KEY = os.getenv("DATA_GOV_API_KEY")
API_URL = (
    "https://api.data.gov.in/resource/"
    "9ef84268-d588-465a-a308-a864a43d0070"
)

DB_CONFIG = {
    "host": os.getenv("MYSQL_HOST", "localhost"),
    "user": os.getenv("MYSQL_USER", "root"),
    "password": os.getenv("MYSQL_PASSWORD"),
    "database": os.getenv("MYSQL_DATABASE", "agriwise_db")
}

REQUEST_TIMEOUT = (10, 30)


# ============================================================
# GENERAL HELPERS
# ============================================================

def clean_text(value):
    return str(value).strip() if value is not None else ""


def convert_date(value):
    if isinstance(value, datetime):
        return value.date()
    if isinstance(value, date):
        return value
    if value is None:
        return None

    for fmt in ("%d/%m/%Y", "%Y-%m-%d", "%d-%m-%Y"):
        try:
            return datetime.strptime(str(value).strip(), fmt).date()
        except ValueError:
            continue
    return None


def get_db_connection():
    if not DB_CONFIG["password"]:
        raise ValueError("MYSQL_PASSWORD is missing in ai-services/.env")
    return mysql.connector.connect(**DB_CONFIG)


def get_commodity_aliases(commodity):
    """
    Farmer-friendly names mapped to commodity spellings in the
    imported AGMARKNET/data.gov.in dataset. Unknown names are still
    searched as entered.
    """
    aliases = {
        "cucumber": ["Cucumbar(Kheera)", "Cucumber", "Kheera"],
        "cucumbar": ["Cucumbar(Kheera)", "Cucumber", "Kheera"],
        "kheera": ["Cucumbar(Kheera)", "Cucumber", "Kheera"],
        "tomato": ["Tomato"],
        "onion": ["Onion"],
        "maize": ["Maize"],
        "ragi": ["Ragi(Finger Millet)", "Ragi"],
        "finger millet": ["Ragi(Finger Millet)", "Ragi"],
        "banana": ["Banana", "Banana - Green"],
        "green banana": ["Banana - Green", "Banana"],
        "brinjal": ["Brinjal"],
        "eggplant": ["Brinjal", "Eggplant"],
        "ladies finger": ["Ladies Finger", "Bhindi", "Okra"],
        "okra": ["Ladies Finger", "Bhindi", "Okra"],
        "bhindi": ["Ladies Finger", "Bhindi", "Okra"],
        "bitter gourd": ["Bitter gourd"],
        "ridge gourd": ["Ridgeguard(Tori)", "Ridge Gourd"],
        "ridgeguard": ["Ridgeguard(Tori)", "Ridge Gourd"],
        "snake gourd": ["Snakeguard", "Snake Gourd"],
        "bottle gourd": ["Bottle gourd"],
        "ash gourd": ["Ashgourd"],
        "cabbage": ["Cabbage"],
        "cauliflower": ["Cauliflower"],
        "carrot": ["Carrot"],
        "potato": ["Potato"],
        "beans": ["Beans", "Bunch Beans"],
        "green chilli": ["Green Chilli"],
        "chilli": ["Green Chilli", "Dry Chillies"],
        "capsicum": ["Capsicum", "Chilly Capsicum"],
        "groundnut": ["Groundnut", "Ground Nut Seed"],
        "peanut": ["Groundnut", "Ground Nut Seed"],
        "paddy": ["Paddy(Common)", "Paddy"],
        "rice": ["Rice"],
        "jowar": ["Jowar(Sorghum)", "Jowar"],
        "sorghum": ["Jowar(Sorghum)", "Jowar"],
        "bajra": ["Bajra(Pearl Millet/Cumbu)", "Bajra"],
        "pearl millet": ["Bajra(Pearl Millet/Cumbu)", "Bajra"],
        "arecanut": ["Arecanut(Betelnut/Supari)", "Arecanut"],
        "supari": ["Arecanut(Betelnut/Supari)", "Arecanut"],
        "musk melon": ["Karbuja(Musk Melon)", "Musk Melon"],
        "muskmelon": ["Karbuja(Musk Melon)", "Musk Melon"],
        "watermelon": ["Water Melon", "Watermelon"],
        "sweet potato": ["Sweet Potato"],
        "papaya": ["Papaya"],
        "guava": ["Guava"],
        "grapes": ["Grapes"],
        "pomegranate": ["Pomegranate"],
        "coconut": ["Coconut"],
        "tender coconut": ["Tender Coconut"],
        "garlic": ["Garlic"],
        "ginger": ["Ginger(Green)", "Ginger(Dry)", "Ginger"],
        "green peas": ["Green Peas", "Peas Wet"],
        "peas": ["Green Peas", "Peas Wet"],
        "wheat": ["Wheat"],
        "cotton": ["Cotton"],
        "soybean": ["Soyabean", "Soybean"],
        "soya bean": ["Soyabean", "Soybean"]
    }
    requested = clean_text(commodity)
    if not requested:
        return []
    return aliases.get(requested.casefold(), [requested])


def prepare_record(row, requested_date):
    actual_date = convert_date(row.get("arrival_date"))
    if actual_date:
        row["arrival_date"] = actual_date.isoformat()

    for field in ("min_price", "max_price", "modal_price"):
        if row.get(field) is not None:
            try:
                row[field] = float(row[field])
            except (TypeError, ValueError):
                row[field] = None

    row["status"] = (
        "exact_date_price"
        if actual_date == requested_date
        else "historical_fallback"
    )
    return row


# ============================================================
# DATA.GOV.IN API
# ============================================================

def fetch_karnataka_prices(limit=1000, offset=0):
    if not API_KEY:
        print("DATA_GOV_API_KEY missing in .env")
        return None

    params = {
        "api-key": API_KEY,
        "format": "json",
        "limit": limit,
        "offset": offset,
        "filters[state.keyword]": "Karnataka"
    }

    for attempt in range(1, 3):
        try:
            print(f"Connecting to data.gov.in ({attempt}/2)...")
            response = requests.get(
                API_URL,
                params=params,
                headers={"Accept": "application/json"},
                timeout=REQUEST_TIMEOUT
            )
            response.raise_for_status()
            payload = response.json()
            records = payload.get("records", [])

            if not isinstance(records, list):
                print("Unexpected API response: records is not a list.")
                return None

            print("API records received:", len(records))
            return records

        except requests.exceptions.RequestException as error:
            print("API request failed:", error)
        except ValueError as error:
            print("Invalid API JSON response:", error)
            return None

        if attempt == 1:
            time.sleep(2)

    return None


# ============================================================
# SAVE API RECORDS INTO MYSQL
# ============================================================

def save_market_records(records):
    if not records:
        print("No API records to save.")
        return 0

    connection = None
    cursor = None
    inserted = 0

    try:
        connection = get_db_connection()
        cursor = connection.cursor()

        for record in records:
            arrival_date = convert_date(record.get("arrival_date"))
            if not arrival_date:
                continue

            state = clean_text(record.get("state"))
            district = clean_text(record.get("district"))
            market = clean_text(record.get("market"))
            commodity = clean_text(record.get("commodity"))
            variety = clean_text(record.get("variety"))
            grade = clean_text(record.get("grade"))

            if not state or not commodity:
                continue

            identity = (
                state, district, market, commodity,
                variety, grade, arrival_date
            )

            cursor.execute(
                """
                SELECT id
                FROM market_prices
                WHERE state = %s
                  AND district = %s
                  AND market = %s
                  AND commodity = %s
                  AND variety = %s
                  AND grade = %s
                  AND arrival_date = %s
                LIMIT 1
                """,
                identity
            )

            if cursor.fetchone():
                continue

            cursor.execute(
                """
                INSERT INTO market_prices
                (
                    state, district, market, commodity,
                    variety, grade, arrival_date,
                    min_price, max_price, modal_price, source
                )
                VALUES (%s, %s, %s, %s, %s, %s, %s,
                        %s, %s, %s, %s)
                """,
                (
                    state, district, market, commodity,
                    variety, grade, arrival_date,
                    record.get("min_price") or None,
                    record.get("max_price") or None,
                    record.get("modal_price") or None,
                    "data.gov.in"
                )
            )
            inserted += 1

        connection.commit()
        print("New records inserted:", inserted)
        return inserted

    except (mysql.connector.Error, ValueError) as error:
        if connection and connection.is_connected():
            connection.rollback()
        print("DATABASE ERROR while saving API records:", error)
        return 0

    finally:
        if cursor:
            cursor.close()
        if connection and connection.is_connected():
            connection.close()


# ============================================================
# GET LATEST RECORD FOR EACH MARKET
# ============================================================

def get_market_prices(
    commodity,
    requested_date=None,
    district=None,
    market=None
):
    """
    Return the latest available record per district/market for the
    requested crop, on or before requested_date.
    """
    commodity = clean_text(commodity)
    if not commodity:
        return []

    requested_date = convert_date(requested_date or date.today())
    if not requested_date:
        return []

    aliases = get_commodity_aliases(commodity)
    if not aliases:
        return []

    connection = None
    cursor = None

    try:
        connection = get_db_connection()
        cursor = connection.cursor(dictionary=True)

        # One SQL placeholder for every alias.
        commodity_conditions = " OR ".join(
            ["LOWER(commodity) LIKE LOWER(%s)"] * len(aliases)
        )

        query = f"""
            SELECT
                state,
                district,
                market,
                commodity,
                variety,
                grade,
                arrival_date,
                min_price,
                max_price,
                modal_price,
                source
            FROM market_prices
            WHERE ({commodity_conditions})
              AND LOWER(state) = LOWER(%s)
              AND arrival_date <= %s
        """

        # IMPORTANT: Do not reassign/overwrite this list later.
        # Parameter order exactly matches SQL placeholder order.
        params = [f"%{alias}%" for alias in aliases]
        params.extend(["Karnataka", requested_date])

        if district:
            query += " AND LOWER(district) LIKE LOWER(%s)"
            params.append(f"%{clean_text(district)}%")

        if market:
            query += " AND LOWER(market) LIKE LOWER(%s)"
            params.append(f"%{clean_text(market)}%")

        query += " ORDER BY arrival_date DESC, modal_price DESC"

        cursor.execute(query, tuple(params))
        rows = cursor.fetchall()

        latest_markets = {}
        for row in rows:
            key = (
                clean_text(row.get("district")).casefold(),
                clean_text(row.get("market")).casefold()
            )
            if key not in latest_markets:
                latest_markets[key] = prepare_record(row, requested_date)

        results = list(latest_markets.values())
        results.sort(
            key=lambda item: (
                item.get("modal_price") is not None,
                item.get("modal_price") or 0
            ),
            reverse=True
        )
        return results

    except (mysql.connector.Error, ValueError) as error:
        print("DATABASE ERROR in get_market_prices:", error)
        return []

    finally:
        if cursor:
            cursor.close()
        if connection and connection.is_connected():
            connection.close()


# ============================================================
# GET ONE MARKET PRICE
# ============================================================

def get_market_price(
    commodity,
    requested_date=None,
    district=None,
    market=None
):
    requested_date = convert_date(requested_date or date.today())
    if not requested_date:
        return {
            "status": "invalid_date",
            "message": "Invalid requested date."
        }

    results = get_market_prices(
        commodity=commodity,
        requested_date=requested_date,
        district=district,
        market=market
    )

    if not results:
        return {
            "status": "unavailable",
            "commodity": clean_text(commodity),
            "district": clean_text(district) or None,
            "message": "No matching market price found in the database."
        }

    result = results[0]
    result["requested_date"] = requested_date.isoformat()

    if result["status"] == "exact_date_price":
        result["message"] = "Price available for requested date."
    else:
        result["message"] = (
            "Requested date price unavailable. "
            "Showing the latest available earlier record."
        )
    return result


# ============================================================
# COMPARE MARKETS ACROSS KARNATAKA
# ============================================================

def compare_markets(commodity, requested_date=None):
    requested_date = convert_date(requested_date or date.today())
    if not requested_date:
        return {
            "status": "invalid_date",
            "commodity": clean_text(commodity),
            "message": "Invalid requested date."
        }

    results = get_market_prices(
        commodity=commodity,
        requested_date=requested_date
    )

    if not results:
        return {
            "status": "unavailable",
            "commodity": clean_text(commodity),
            "markets_checked": 0,
            "top_5_markets": [],
            "bottom_5_markets": [],
            "message": "No market records found for this crop."
        }

    return {
        "status": "success",
        "commodity": clean_text(commodity),
        "requested_date": requested_date.isoformat(),
        "markets_checked": len(results),
        "top_5_markets": results[:5],
        "bottom_5_markets": results[-5:]
    }


# ============================================================
# FARMER SELLING MARKET RECOMMENDATION
# ============================================================

def recommend_selling_market(
    commodity,
    farmer_district,
    requested_date=None
):
    commodity = clean_text(commodity)
    farmer_district = clean_text(farmer_district)
    requested_date = convert_date(requested_date or date.today())

    if not farmer_district:
        return {
            "status": "invalid_district",
            "message": "Farmer district is required."
        }

    if not requested_date:
        return {
            "status": "invalid_date",
            "message": "Invalid requested date."
        }

    markets = get_market_prices(
        commodity=commodity,
        requested_date=requested_date
    )

    if not markets:
        return {
            "status": "unavailable",
            "commodity": commodity,
            "farmer_district": farmer_district,
            "message": "No market data available for this crop."
        }

    valid_markets = [
        row for row in markets
        if row.get("modal_price") is not None
    ]

    if not valid_markets:
        return {
            "status": "unavailable",
            "commodity": commodity,
            "farmer_district": farmer_district,
            "message": "Matching records do not contain modal prices."
        }

    local_markets = [
        row for row in valid_markets
        if clean_text(row.get("district")).casefold()
        == farmer_district.casefold()
    ]

    local_best = (
        max(local_markets, key=lambda row: row["modal_price"])
        if local_markets else None
    )
    state_best = max(
        valid_markets,
        key=lambda row: row["modal_price"]
    )

    difference = None
    if local_best:
        difference = round(
            state_best["modal_price"] - local_best["modal_price"],
            2
        )

    return {
        "status": "success",
        "commodity": commodity,
        "farmer_district": farmer_district,
        "requested_date": requested_date.isoformat(),
        "local_markets_found": len(local_markets),
        "best_local_market": local_best,
        "best_market_in_karnataka": state_best,
        "modal_price_difference": difference,
        "recommendation_note": (
            "Compare transport, labour, loading, commission and other "
            "selling costs before choosing a distant market. The highest "
            "modal price is not necessarily the highest net return."
        )
    }


# ============================================================
# MAIN AGENT FUNCTION - FOR FASTAPI / OTHER AGENTS
# ============================================================

def run_market_agent(
    commodity,
    farmer_district,
    requested_date=None,
    refresh_api=False
):
    """
    Example integration:
        result = run_market_agent("Cucumber", "Mandya")

    In the application, pass crop and district from the farmer form
    or Agent 1 output. Do not hardcode either value.
    """
    commodity = clean_text(commodity)
    farmer_district = clean_text(farmer_district)

    if not commodity:
        return {
            "status": "invalid_input",
            "message": "Crop name is required."
        }

    if not farmer_district:
        return {
            "status": "invalid_input",
            "message": "Farmer district is required."
        }

    requested_date = convert_date(requested_date or date.today())
    if not requested_date:
        return {
            "status": "invalid_date",
            "message": "Please provide a valid date."
        }

    api_status = "not_requested"

    if refresh_api:
        records = fetch_karnataka_prices()
        if records is not None:
            save_market_records(records)
            api_status = "fetch_completed"
        else:
            api_status = "api_failed_using_database"

    market_prices = get_market_prices(
        commodity=commodity,
        requested_date=requested_date
    )

    if not market_prices:
        return {
            "status": "unavailable",
            "agent": "AgriWise Market Agent",
            "commodity": commodity,
            "farmer_district": farmer_district,
            "requested_date": requested_date.isoformat(),
            "api_status": api_status,
            "number_of_markets": 0,
            "message": (
                "No matching price records were found in the database. "
                "The crop may not be included in the imported dataset, "
                "or the official commodity name may differ."
            )
        }

    comparison = compare_markets(
        commodity=commodity,
        requested_date=requested_date
    )

    recommendation = recommend_selling_market(
        commodity=commodity,
        farmer_district=farmer_district,
        requested_date=requested_date
    )

    local_price = get_market_price(
        commodity=commodity,
        requested_date=requested_date,
        district=farmer_district
    )

    exact_count = sum(
        1 for row in market_prices
        if row.get("status") == "exact_date_price"
    )

    return {
        "status": "success",
        "agent": "AgriWise Market Agent",
        "commodity": commodity,
        "farmer_district": farmer_district,
        "requested_date": requested_date.isoformat(),
        "api_status": api_status,
        "number_of_markets": len(market_prices),
        "markets_with_exact_date_records": exact_count,
        "farmer_district_price": local_price,
        "market_prices": market_prices,
        "market_comparison": comparison,
        "selling_recommendation": recommendation,
        "data_note": (
            "Prices come from records stored in MySQL. Each record "
            "includes its actual arrival date. Historical records are "
            "identified and must not be treated as today's prices. "
            "Recommendations compare modal prices and do not deduct "
            "transport or other selling costs."
        )
    }


# ============================================================
# TERMINAL TEST
# ============================================================

def main():
    print("\nAGRIWISE - MARKET AGENT")
    print("=" * 45)

    commodity = input("Enter crop name: ").strip()
    farmer_district = input("Enter farmer district: ").strip()

    refresh = input(
        "Fetch new data from API? (y/n): "
    ).strip().casefold()

    result = run_market_agent(
        commodity=commodity,
        farmer_district=farmer_district,
        requested_date=date.today(),
        refresh_api=(refresh == "y")
    )

    print("\nAGRIWISE MARKET ANALYSIS")
    print("=" * 45)

    if result.get("status") != "success":
        print(result)
        return

    print("Crop:", result["commodity"])
    print("Farmer district:", result["farmer_district"])
    print("Markets found:", result["number_of_markets"])
    print(
        "Exact-date records:",
        result["markets_with_exact_date_records"]
    )
    print("API status:", result["api_status"])

    print("\nFARMER DISTRICT PRICE")
    print(result["farmer_district_price"])

    print("\nTOP 5 MARKETS")
    for market_row in result["market_comparison"]["top_5_markets"]:
        print(
            market_row["market"],
            "|", market_row["district"],
            "| Commodity:", market_row["commodity"],
            "| Modal price:", market_row["modal_price"],
            "| Arrival date:", market_row["arrival_date"]
        )

    print("\nBOTTOM 5 MARKETS")
    for market_row in result["market_comparison"]["bottom_5_markets"]:
        print(
            market_row["market"],
            "|", market_row["district"],
            "| Modal price:", market_row["modal_price"],
            "| Arrival date:", market_row["arrival_date"]
        )

    print("\nSELLING MARKET RECOMMENDATION")
    print(result["selling_recommendation"])

    print("\nDATA NOTE")
    print(result["data_note"])


if __name__ == "__main__":
    main()
