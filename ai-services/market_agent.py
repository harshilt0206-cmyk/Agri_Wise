"""
AgriWise Agent 4: Karnataka Market & Profit Strategist.
Sources: data.gov.in AGMARKNET API (primary), verified project CSV cache (fallback),
and MySQL persistence (when configured). Never synthesizes market prices.
"""
import os, time
from pathlib import Path
from datetime import date, datetime
from statistics import median
import requests
import pandas as pd
from dotenv import load_dotenv

from weather_and_schemes import get_relevant_schemes

BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env")
RESOURCE_ID = "9ef84268-d588-465a-a308-a864a43d0070"
API_URL = f"https://api.data.gov.in/resource/{RESOURCE_ID}"
API_KEY = os.getenv("DATA_GOV_API_KEY", "").strip()
CSV_CANDIDATES = [BASE_DIR / "karnataka_cleaned_prices.csv",
                  BASE_DIR / "karnataka_market_prices.xlsx.csv"]
DEMO_CSV_PATH = BASE_DIR / "market_demo_prices.csv"
DB_CONFIG = {
    "host": os.getenv("MYSQL_HOST", "localhost"),
    "port": int(os.getenv("MYSQL_PORT", "3306")),
    "user": os.getenv("MYSQL_USER", "root"),
    "password": os.getenv("MYSQL_PASSWORD", ""),
    "database": os.getenv("MYSQL_DATABASE", "agriwise_db"),
    "connection_timeout": 8,
}
TIMEOUT = (10, 25)

def _date(v):
    if isinstance(v, (date, datetime)): return v.date() if isinstance(v, datetime) else v
    for fmt in ("%Y-%m-%d", "%d/%m/%Y", "%d-%m-%Y"):
        try: return datetime.strptime(str(v).strip(), fmt).date()
        except (ValueError, TypeError): pass
    return None

def _normalise(row, source):
    def get(*keys):
        for k in keys:
            if row.get(k) not in (None, ""): return row.get(k)
        return ""
    dt = _date(get("arrival_date", "Arrival_Date"))
    try:
        mn = float(get("min_price", "Min_x0020_Price") or 0)
        mx = float(get("max_price", "Max_x0020_Price") or 0)
        md = float(get("modal_price", "Modal_x0020_Price") or 0)
    except (TypeError, ValueError): return None
    state = str(get("state", "State")).strip()
    commodity = str(get("commodity", "Commodity")).strip()
    if not dt or state.casefold() != "karnataka" or not commodity or md <= 0: return None
    return {"state": state, "district": str(get("district","District")).strip(),
        "market": str(get("market","Market")).strip(), "commodity": commodity,
        "variety": str(get("variety","Variety")).strip(), "grade": str(get("grade","Grade")).strip(),
        "arrival_date": dt.isoformat(), "min_price": mn, "max_price": mx,
        "modal_price": md, "source": source}

def fetch_karnataka_prices(max_records=5000):
    """Fetch current AGMARKNET pages. Returns None on API failure, [] on valid empty response."""
    if not API_KEY: return None
    all_rows, offset, page_size = [], 0, 100
    session = requests.Session()
    while offset < max_records:
        params = {"api-key": API_KEY, "format": "json", "limit": min(page_size, max_records-offset),
                  "offset": offset, "filters[state.keyword]": "Karnataka"}
        try:
            response = session.get(API_URL, params=params, headers={"Accept":"application/json"},
                                   timeout=TIMEOUT)
            response.raise_for_status()
            payload = response.json()
            if not isinstance(payload.get("records"), list): return None
            batch = payload["records"]
            all_rows.extend([x for x in (_normalise(r, "data.gov.in") for r in batch) if x])
            total = int(payload.get("total", payload.get("count", len(batch))) or len(batch))
            if not batch or len(batch) < page_size or offset + len(batch) >= total: break
            offset += len(batch)
        except (requests.RequestException, ValueError, TypeError):
            return None
    return all_rows

def load_csv_fallback():
    for path in CSV_CANDIDATES:
        if not path.exists(): continue
        try:
            df = pd.read_csv(path)
            rows = []
            for row in df.to_dict(orient="records"):
                item = _normalise(row, "project CSV cache")
                if item: rows.append(item)
            if rows: return rows, path.name
        except Exception: continue
    return [], None

def load_simulated_demo_fallback(commodity=None, district=None):
    """Last-resort clearly labelled simulated demo fallback when zero real/historical rows match."""
    if not DEMO_CSV_PATH.exists():
        return []
    try:
        df = pd.read_csv(DEMO_CSV_PATH)
        if commodity:
            df = df[df["commodity"].astype(str).str.lower().str.contains(commodity.strip().lower(), na=False)]
        rows = []
        for row in df.to_dict(orient="records"):
            item = _normalise(row, "SIMULATED_DEMO_NOT_LIVE")
            if item:
                item["data_status"] = "SIMULATED_DEMO"
                rows.append(item)
        return rows
    except Exception:
        return []
def _mysql():
    if not DB_CONFIG["password"]: return None
    try:
        import mysql.connector
        return mysql.connector.connect(**DB_CONFIG)
    except Exception:
        return None

def save_market_records(records):
    """Idempotent SQL upsert; requires database/schema.sql to be applied."""
    if not records: return {"saved": 0, "database": "not_configured"}
    conn = _mysql()
    if conn is None: return {"saved": 0, "database": "unavailable_or_not_configured"}
    saved = 0
    try:
        cur = conn.cursor()
        sql = """INSERT INTO market_prices
        (state,district,market,commodity,variety,grade,arrival_date,min_price,max_price,modal_price,source)
        VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
        ON DUPLICATE KEY UPDATE min_price=VALUES(min_price), max_price=VALUES(max_price),
        modal_price=VALUES(modal_price), source=VALUES(source)"""
        values = [(r["state"],r["district"],r["market"],r["commodity"],r["variety"],r["grade"],
                   r["arrival_date"],r["min_price"],r["max_price"],r["modal_price"],r["source"]) for r in records]
        cur.executemany(sql, values); conn.commit(); saved = cur.rowcount
        cur.close()
        return {"saved": saved, "database": "connected"}
    except Exception as exc:
        conn.rollback()
        return {"saved": 0, "database": "schema_or_write_error", "detail": str(exc)[:250]}
    finally: conn.close()

def _records_from_sql():
    conn = _mysql()
    if conn is None: return []
    try:
        cur=conn.cursor(dictionary=True)
        cur.execute("""SELECT state,district,market,commodity,variety,grade,arrival_date,
        min_price,max_price,modal_price,source FROM market_prices
        WHERE state='Karnataka' AND source <> 'SIMULATED_DEMO_NOT_LIVE'
        ORDER BY arrival_date DESC""")
        rows=cur.fetchall(); cur.close()
        for r in rows:
            if hasattr(r.get("arrival_date"), "isoformat"): r["arrival_date"]=r["arrival_date"].isoformat()
            for num_k in ("min_price", "max_price", "modal_price"):
                if r.get(num_k) is not None:
                    r[num_k] = float(r[num_k])
        return rows
    except Exception: return []
    finally: conn.close()

def market_records(refresh=False):
    api_state="not_requested"
    records=[]
    if refresh:
        fetched=fetch_karnataka_prices()
        if fetched is not None and fetched:
            db=save_market_records(fetched)
            records=fetched; api_state="connected"
            return records, api_state, db, "A_LIVE_API"
        api_state="missing_key_or_api_unavailable"
    records=_records_from_sql()
    if records:
        return records, api_state, {"database":"connected"}, "B_VERIFIED_HISTORICAL"
    records, filename=load_csv_fallback()
    if records:
        # Seed the SQL cache from the verified bundled CSV when MySQL is configured.
        persistence = save_market_records(records)
        return records, api_state, {"database": persistence.get("database"),
                                    "saved_from_csv": persistence.get("saved", 0),
                                    "fallback_file": filename}, "B_VERIFIED_HISTORICAL"
    return [], api_state, {"database":"no_records","fallback_file":filename}, "UNAVAILABLE"


def _analyze_historical_trend(matched_rows, is_simulated=False):
    if is_simulated:
        return {
            "status": "simulated_demo_only",
            "dates_available": sorted({r["arrival_date"] for r in matched_rows}),
            "trend_direction": "not_applicable",
            "series": [],
            "note": "SIMULATED DEMO DATA — synthetic values only; do not use for trend or selling decisions.",
        }
    by_date = {}
    for r in matched_rows:
        by_date.setdefault(r["arrival_date"], []).append(r["modal_price"])
    dates = sorted(by_date.keys())
    series = [
        {
            "date": d,
            "avg_modal_price": round(sum(by_date[d]) / len(by_date[d]), 2),
            "markets_reporting": len(by_date[d]),
        }
        for d in dates
    ]
    if len(dates) < 2:
        return {
            "status": "insufficient_history",
            "dates_available": dates,
            "trend_direction": "insufficient_data",
            "series": series,
            "note": (
                f"Only {len(dates)} observation date ({dates[0]}) is available in verified records. "
                "Multi-day price trends and arrival-driven oversupply predictions cannot be computed without fabricating data."
                if dates else "No verified historical dates available."
            ),
        }
    first_avg = series[0]["avg_modal_price"]
    last_avg = series[-1]["avg_modal_price"]
    pct_change = round(((last_avg - first_avg) / first_avg) * 100, 2) if first_avg else 0.0
    direction = "upward" if pct_change > 2 else ("downward" if pct_change < -2 else "stable")
    return {
        "status": "available",
        "dates_available": dates,
        "trend_direction": direction,
        "percent_change": pct_change,
        "series": series,
        "note": f"Observed average modal price moved {pct_change:+.2f}% across {len(dates)} available dates.",
    }


def run_market_agent(commodity, farmer_district, requested_date=None, refresh_api=False, allow_demo_fallback=False):
    commodity=(commodity or "").strip()
    district=(farmer_district or "").strip()
    if not commodity or not district:
        return {"status":"invalid_input","message":"Crop and farmer district are required."}
    target=_date(requested_date or date.today())
    if not target: return {"status":"invalid_date","message":"Use YYYY-MM-DD for the requested date."}

    records, api_status, persistence, data_category = market_records(refresh_api)
    matched=[r for r in records if r["commodity"].casefold()==commodity.casefold()
             or commodity.casefold() in r["commodity"].casefold()]
    matched=[r for r in matched if _date(r["arrival_date"]) and _date(r["arrival_date"])<=target]

    is_simulated = False
    if not matched and allow_demo_fallback:
        demo_rows = load_simulated_demo_fallback(commodity=commodity, district=district)
        if demo_rows:
            matched = demo_rows
            data_category = "C_SIMULATED_DEMO"
            is_simulated = True

    # Latest available record per market, not fabricated daily values.
    latest={}
    for r in sorted(matched,key=lambda x:x["arrival_date"],reverse=True):
        latest.setdefault((r["district"].casefold(),r["market"].casefold()),r)
    rows=sorted(latest.values(),key=lambda x:x["modal_price"],reverse=True)

    schemes = get_relevant_schemes(district=district, crop_name=commodity)

    if not rows:
        return {
            "status": "unavailable",
            "agent": "AgriWise Market & Profit Strategist",
            "commodity": commodity,
            "farmer_district": district,
            "requested_date": target.isoformat(),
            "data_category": data_category,
            "is_simulated": False,
            "api_status": api_status,
            "database": persistence,
            "government_schemes": schemes,
            "message": (
                f"No verified Karnataka mandi record was found for '{commodity}' up to {target.isoformat()}. "
                "No price or trend has been fabricated."
            ),
        }

    local=[r for r in rows if r["district"].casefold()==district.casefold()]
    top_local=local[0] if local else None
    top_state=rows[0]
    modal_prices = [r["modal_price"] for r in rows if r.get("modal_price")]
    min_modal = min(modal_prices) if modal_prices else None
    max_modal = max(modal_prices) if modal_prices else None
    median_modal = round(median(modal_prices), 2) if modal_prices else None

    trend_info = _analyze_historical_trend(matched, is_simulated=is_simulated)

    price_risks = []
    if is_simulated:
        price_risks.append("SIMULATED DEMO DATA ONLY — not actual APMC prices.")
    else:
        if min_modal and max_modal and max_modal > min_modal * 1.4:
            price_risks.append(
                f"Wide inter-market price spread observed (₹{min_modal:.0f} to ₹{max_modal:.0f}/quintal across Karnataka markets); "
                "price depends strongly on grade, variety, and local mandi demand."
            )
        if trend_info["status"] == "insufficient_history":
            price_risks.append(
                "Arrival tonnage and multi-day price series are not available in this snapshot; "
                "oversupply risk and future price forecasts cannot be reliably predicted."
            )
        elif trend_info.get("trend_direction") == "downward":
            price_risks.append(
                f"Recent observed modal prices show a downward drift ({trend_info.get('percent_change', 0):+.2f}%); "
                "check local mandi arrivals before bulk dispatch."
            )
        if not top_local:
            price_risks.append(
                f"No direct observation found inside {district} district for the latest available date; "
                "compare nearby district APMCs shown below."
            )

    strategy = [
        (
            f"Compare your nearest market ({top_local['market']} at ₹{top_local['modal_price']:.0f}/qtl on {top_local['arrival_date']}) "
            f"against the highest observed Karnataka market ({top_state['market']}, {top_state['district']} at ₹{top_state['modal_price']:.0f}/qtl) "
            "after subtracting transport, loading, mandi commission, and transit spoilage."
            if top_local
            else f"Highest observed Karnataka market is {top_state['market']} ({top_state['district']}) at ₹{top_state['modal_price']:.0f}/qtl ({top_state['arrival_date']}); evaluate transport distance and freight cost before dispatching outside {district}."
        ),
        "Sort and grade produce before taking it to the APMC yard; better grades typically fetch prices closer to the upper range.",
        "Where the crop allows staggered harvesting or short-term curing/storage, avoid selling the entire harvest on a single low-price day.",
        "Check e-NAM assaying/bidding and nearby Farmer Producer Organisations (FPOs) for collective transport and direct buyer linkages.",
    ]

    category_labels = {
        "A_LIVE_API": "A · Live / Recently Retrieved AGMARKNET API Observations",
        "B_VERIFIED_HISTORICAL": "B · Verified Historical Market Observations (SQL / Project CSV)",
        "C_SIMULATED_DEMO": "C · SIMULATED DEMO DATA — NOT LIVE APMC PRICES",
    }

    latest_obs_date = max(r["arrival_date"] for r in rows)
    earliest_obs_date = min(r["arrival_date"] for r in rows)

    return {
        "status": "success",
        "agent": "AgriWise Market & Profit Strategist",
        "commodity": commodity,
        "farmer_district": district,
        "requested_date": target.isoformat(),
        "data_category": data_category,
        "data_category_label": category_labels.get(data_category, data_category),
        "is_simulated": is_simulated,
        "api_status": api_status,
        "database": persistence,
        "records_found": len(rows),
        "available_crops": len(set(r["commodity"] for r in records)) if records else 0,
        "available_districts": len(set(r["district"] for r in records)) if records else 0,
        "data_date_range": {"from": earliest_obs_date, "to": latest_obs_date},
        "best_local_market": top_local,
        "best_market_in_karnataka": top_state,
        "top_markets": rows[:10],
        "market_records": rows[:100],
        # Structured 8-part Agent 4 report (Section 6.7)
        "market_snapshot": {
            "commodity": commodity,
            "markets_with_observations": len(rows),
            "latest_observation_date": latest_obs_date,
            "min_modal_price": min_modal,
            "median_modal_price": median_modal,
            "max_modal_price": max_modal,
            "best_local_market": top_local,
            "best_state_market": top_state,
            "price_unit": "INR per quintal (₹/quintal, wholesale)",
        },
        "historical_price_trend": trend_info,
        "current_observations": rows[:30],
        "price_risks": price_risks,
        "marketing_strategy": strategy,
        "strategy": strategy,
        "nearby_markets": {
            "local_district_markets": local,
            "top_karnataka_markets": rows[:10],
        },
        "government_schemes": schemes,
        "data_freshness_status": {
            "category": data_category,
            "label": category_labels.get(data_category, data_category),
            "is_simulated": is_simulated,
            "api_status": api_status,
            "latest_observation_date": latest_obs_date,
            "database_status": persistence,
        },
        "data_disclaimer": (
            "AGMARKNET modal prices are wholesale observations (typically ₹/quintal), not guaranteed farm-gate sale prices. "
            "Missing dates are not interpolated; observation dates are shown explicitly."
        ),
    }


def get_market_summary(refresh=False):
    records, api_status, persistence, data_category = market_records(refresh)
    return {"status":"success" if records else "unavailable","api_status":api_status,
        "data_category": data_category,
        "is_simulated": data_category == "C_SIMULATED_DEMO",
        "database":persistence,"record_count":len(records),
        "crop_count":len(set(r["commodity"] for r in records)),
        "district_count":len(set(r["district"] for r in records)),
        "latest_date":max((r["arrival_date"] for r in records),default=None),
        "records":sorted(records,key=lambda r:r["arrival_date"],reverse=True)[:500],
        "disclaimer":"Only verified source records are shown (excluding simulated demo rows). No synthetic crop prices or missing-day records are generated."}
