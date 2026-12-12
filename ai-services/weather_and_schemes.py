"""
AgriWise Weather, Location Geocoding & Karnataka/India Government Schemes Service.

Uses Open-Meteo (free public forecast API, no API key required) for real weather
observations and forecasts in Asia/Kolkata timezone. Never fabricates weather readings.
Provides factual official Karnataka & Central agricultural schemes with official links.
"""

from __future__ import annotations

from datetime import datetime
from typing import Any, Dict, List, Optional
from zoneinfo import ZoneInfo

import requests

IST = ZoneInfo("Asia/Kolkata")

OPEN_METEO_GEOCODE_URL = "https://geocoding-api.open-meteo.com/v1/search"
OPEN_METEO_FORECAST_URL = "https://api.open-meteo.com/v1/forecast"

# Fallback district centroids in Karnataka (used only if geocoder fails to resolve a taluk)
KARNATAKA_DISTRICT_COORDS: Dict[str, tuple[float, float]] = {
    "bagalkote": (16.1850, 75.6961),
    "ballari": (15.1394, 76.9214),
    "belagavi": (15.8497, 74.4977),
    "bengaluru rural": (13.2846, 77.5900),
    "bengaluru urban": (12.9716, 77.5946),
    "bidar": (17.9104, 77.5199),
    "chamarajanagar": (11.9261, 76.9437),
    "chikkaballapur": (13.4355, 77.7315),
    "chikkamagaluru": (13.3161, 75.7720),
    "chitradurga": (14.2251, 76.3980),
    "dakshina kannada": (12.9141, 74.8560),
    "davangere": (14.4644, 75.9218),
    "dharwad": (15.4589, 75.0078),
    "gadag": (15.4315, 75.6355),
    "hassan": (13.0033, 76.1004),
    "haveri": (14.7951, 75.3991),
    "kalaburagi": (17.3297, 76.8343),
    "kodagu": (12.4244, 75.7382),
    "kolar": (13.1362, 78.1291),
    "koppal": (15.3547, 76.1548),
    "mandya": (12.5218, 76.8951),
    "mysuru": (12.2958, 76.6394),
    "raichur": (16.2120, 77.3439),
    "ramanagara": (12.7150, 77.2814),
    "shivamogga": (13.9299, 75.5681),
    "tumakuru": (13.3379, 77.1173),
    "udupi": (13.3409, 74.7421),
    "uttara kannada": (14.8185, 74.1416),
    "vijayapura": (16.8302, 75.7100),
    "yadgir": (16.7702, 77.1376),
    "vijayanagara": (15.2689, 76.3909),
}

WMO_WEATHER_CODES: Dict[int, str] = {
    0: "Clear sky",
    1: "Mainly clear",
    2: "Partly cloudy",
    3: "Overcast",
    45: "Fog",
    48: "Depositing rime fog",
    51: "Light drizzle",
    53: "Moderate drizzle",
    55: "Dense drizzle",
    61: "Slight rain",
    63: "Moderate rain",
    65: "Heavy rain",
    71: "Slight snow",
    80: "Slight rain showers",
    81: "Moderate rain showers",
    82: "Violent rain showers",
    95: "Thunderstorm",
    96: "Thunderstorm with slight hail",
    99: "Thunderstorm with heavy hail",
}


def geocode_karnataka_location(
    district: Optional[str] = None,
    taluk: Optional[str] = None,
) -> Optional[Dict[str, Any]]:
    """Resolve Karnataka taluk/district to latitude & longitude via Open-Meteo or district table."""
    queries = []
    if taluk and district:
        queries.append(f"{taluk.strip()}, {district.strip()}, Karnataka")
        queries.append(f"{taluk.strip()}, Karnataka")
    if district:
        queries.append(f"{district.strip()}, Karnataka")

    for query in queries:
        try:
            resp = requests.get(
                OPEN_METEO_GEOCODE_URL,
                params={"name": query, "count": 5, "language": "en", "format": "json"},
                timeout=8,
            )
            if resp.status_code == 200:
                results = resp.json().get("results") or []
                for item in results:
                    if item.get("country_code") == "IN":
                        admin1 = (item.get("admin1") or "").lower()
                        if not admin1 or "karnataka" in admin1:
                            return {
                                "latitude": item["latitude"],
                                "longitude": item["longitude"],
                                "resolved_name": item.get("name"),
                                "admin1": item.get("admin1") or "Karnataka",
                                "source": "Open-Meteo Geocoding API",
                            }
        except requests.RequestException:
            pass

    if district:
        coords = KARNATAKA_DISTRICT_COORDS.get(district.strip().lower())
        if coords:
            return {
                "latitude": coords[0],
                "longitude": coords[1],
                "resolved_name": f"{district.strip()} (District Headquarters)",
                "admin1": "Karnataka",
                "source": "Karnataka district coordinate lookup",
            }
    return None


def _build_agricultural_advisories(
    current: Dict[str, Any],
    hourly_next_24h: List[Dict[str, Any]],
    daily_7d: List[Dict[str, Any]],
) -> List[Dict[str, str]]:
    """Generate conservative farm advisories strictly from observed/forecast weather values."""
    advisories: List[Dict[str, str]] = []

    wind_speed = current.get("wind_speed_kmh")
    current_precip = current.get("precipitation_mm") or 0
    max_rain_prob_24h = max(
        (h.get("precipitation_probability") or 0 for h in hourly_next_24h),
        default=0,
    )
    total_rain_24h = round(
        sum((h.get("precipitation_mm") or 0) for h in hourly_next_24h),
        1,
    )
    next_3d_rain = round(
        sum((d.get("precipitation_sum_mm") or 0) for d in daily_7d[:3]),
        1,
    )
    max_temp_today = daily_7d[0].get("temp_max_c") if daily_7d else current.get("temperature_c")

    # 1. Rainfall & Irrigation advisory
    if current_precip > 0 or total_rain_24h >= 5 or max_rain_prob_24h >= 60:
        advisories.append({
            "topic": "Rainfall & Irrigation",
            "level": "caution",
            "message": (
                f"Rain is active or forecast within 24 hours (max probability {max_rain_prob_24h}%, "
                f"expected ~{total_rain_24h} mm). Pause routine irrigation, inspect field drainage, "
                "and avoid waterlogging around sensitive crops."
            ),
        })
    elif next_3d_rain < 2:
        advisories.append({
            "topic": "Irrigation Check",
            "level": "info",
            "message": (
                f"Low rainfall is forecast over the next 3 days (~{next_3d_rain} mm). "
                "Check soil moisture at root depth before scheduling irrigation."
            ),
        })
    else:
        advisories.append({
            "topic": "Moisture Monitoring",
            "level": "info",
            "message": (
                f"Light to moderate rain (~{next_3d_rain} mm) is forecast over 3 days. "
                "Adjust irrigation based on actual field rainfall and soil moisture."
            ),
        })

    # 2. Spraying suitability advisory
    spray_blocked_reasons = []
    if current_precip > 0 or max_rain_prob_24h >= 50:
        spray_blocked_reasons.append(f"rain forecast (up to {max_rain_prob_24h}% probability)")
    if wind_speed is not None and wind_speed > 15:
        spray_blocked_reasons.append(f"elevated wind ({wind_speed} km/h)")

    if spray_blocked_reasons:
        advisories.append({
            "topic": "Spraying Suitability",
            "level": "warning",
            "message": (
                "Spraying is NOT advisable right now due to "
                + " and ".join(spray_blocked_reasons)
                + ". Wait for calm, dry conditions and strictly follow the registered product label."
            ),
        })
    else:
        advisories.append({
            "topic": "Spraying Suitability",
            "level": "ok",
            "message": (
                "Current wind and short-term rain forecast appear relatively calm, "
                "but verify local wind gusts and always follow the product label before any spraying."
            ),
        })

    # 3. Temperature / heat advisory
    if max_temp_today is not None and max_temp_today >= 35:
        advisories.append({
            "topic": "Heat & Evaporation",
            "level": "caution",
            "message": (
                f"High daytime temperature forecast ({max_temp_today}°C). "
                "Schedule irrigation during early morning or late evening to reduce evaporation loss."
            ),
        })

    return advisories


def get_weather_report(
    district: Optional[str] = None,
    taluk: Optional[str] = None,
    latitude: Optional[float] = None,
    longitude: Optional[float] = None,
) -> Dict[str, Any]:
    """
    Fetch real-time weather observation and 7-day/hourly forecast from Open-Meteo.
    Returns an explicit unavailable status if coordinates cannot be resolved or API fails.
    """
    now_ist = datetime.now(IST)
    location_meta: Dict[str, Any] = {
        "district": district,
        "taluk": taluk,
        "resolved_name": None,
        "resolution_method": None,
    }

    if latitude is not None and longitude is not None:
        lat = float(latitude)
        lon = float(longitude)
        location_meta["resolved_name"] = (
            f"{taluk}, {district}" if taluk and district else district or f"{lat:.4f}, {lon:.4f}"
        )
        location_meta["resolution_method"] = "gps_coordinates"
    else:
        geo = geocode_karnataka_location(district=district, taluk=taluk)
        if not geo:
            return {
                "success": False,
                "status": "location_unavailable",
                "message": "Provide a valid Karnataka district/taluk or allow GPS coordinates.",
                "fetched_at_ist": now_ist.isoformat(timespec="seconds"),
                "timezone": "Asia/Kolkata",
            }
        lat = float(geo["latitude"])
        lon = float(geo["longitude"])
        location_meta["resolved_name"] = geo["resolved_name"]
        location_meta["resolution_method"] = geo["source"]

    params = {
        "latitude": lat,
        "longitude": lon,
        "timezone": "Asia/Kolkata",
        "current": (
            "temperature_2m,relative_humidity_2m,apparent_temperature,"
            "precipitation,rain,weather_code,wind_speed_10m"
        ),
        "hourly": "temperature_2m,precipitation_probability,precipitation,relative_humidity_2m,wind_speed_10m",
        "daily": (
            "weather_code,temperature_2m_max,temperature_2m_min,"
            "precipitation_sum,precipitation_probability_max,wind_speed_10m_max"
        ),
        "forecast_days": 7,
    }

    try:
        resp = requests.get(OPEN_METEO_FORECAST_URL, params=params, timeout=12)
        resp.raise_for_status()
        payload = resp.json()
    except (requests.RequestException, ValueError) as exc:
        return {
            "success": False,
            "status": "weather_service_unavailable",
            "message": f"Could not reach Open-Meteo weather service: {exc}",
            "location": {**location_meta, "latitude": lat, "longitude": lon},
            "fetched_at_ist": now_ist.isoformat(timespec="seconds"),
            "timezone": "Asia/Kolkata",
        }

    cur_raw = payload.get("current") or {}
    wmo_code = cur_raw.get("weather_code")
    current_observed = {
        "data_type": "Observed / Current model analysis",
        "observation_time": cur_raw.get("time"),
        "temperature_c": cur_raw.get("temperature_2m"),
        "feels_like_c": cur_raw.get("apparent_temperature"),
        "humidity_pct": cur_raw.get("relative_humidity_2m"),
        "precipitation_mm": cur_raw.get("precipitation"),
        "rain_mm": cur_raw.get("rain"),
        "wind_speed_kmh": cur_raw.get("wind_speed_10m"),
        "weather_code": wmo_code,
        "condition": WMO_WEATHER_CODES.get(wmo_code, "Weather data available"),
    }

    hourly_raw = payload.get("hourly") or {}
    h_times = hourly_raw.get("time") or []
    h_temps = hourly_raw.get("temperature_2m") or []
    h_probs = hourly_raw.get("precipitation_probability") or []
    h_precips = hourly_raw.get("precipitation") or []
    h_hum = hourly_raw.get("relative_humidity_2m") or []
    h_wind = hourly_raw.get("wind_speed_10m") or []

    current_hour_prefix = now_ist.strftime("%Y-%m-%dT%H")
    start_idx = 0
    for idx, t in enumerate(h_times):
        if str(t) >= current_hour_prefix:
            start_idx = idx
            break

    hourly_next_24h = []
    for i in range(start_idx, min(start_idx + 24, len(h_times))):
        hourly_next_24h.append({
            "time": h_times[i],
            "temperature_c": h_temps[i] if i < len(h_temps) else None,
            "precipitation_probability": h_probs[i] if i < len(h_probs) else None,
            "precipitation_mm": h_precips[i] if i < len(h_precips) else None,
            "humidity_pct": h_hum[i] if i < len(h_hum) else None,
            "wind_speed_kmh": h_wind[i] if i < len(h_wind) else None,
        })

    daily_raw = payload.get("daily") or {}
    d_dates = daily_raw.get("time") or []
    d_codes = daily_raw.get("weather_code") or []
    d_tmax = daily_raw.get("temperature_2m_max") or []
    d_tmin = daily_raw.get("temperature_2m_min") or []
    d_psum = daily_raw.get("precipitation_sum") or []
    d_pprob = daily_raw.get("precipitation_probability_max") or []
    d_wind = daily_raw.get("wind_speed_10m_max") or []

    daily_7d = []
    for i, dt_str in enumerate(d_dates):
        code = d_codes[i] if i < len(d_codes) else None
        daily_7d.append({
            "date": dt_str,
            "weather_code": code,
            "condition": WMO_WEATHER_CODES.get(code, "Forecast"),
            "temp_max_c": d_tmax[i] if i < len(d_tmax) else None,
            "temp_min_c": d_tmin[i] if i < len(d_tmin) else None,
            "precipitation_sum_mm": d_psum[i] if i < len(d_psum) else None,
            "precipitation_probability_max": d_pprob[i] if i < len(d_pprob) else None,
            "wind_speed_max_kmh": d_wind[i] if i < len(d_wind) else None,
        })

    advisories = _build_agricultural_advisories(
        current_observed,
        hourly_next_24h,
        daily_7d,
    )

    return {
        "success": True,
        "status": "connected",
        "source": "Open-Meteo Public Weather API (Forecast & Current Analysis)",
        "timezone": "Asia/Kolkata",
        "fetched_at_ist": now_ist.isoformat(timespec="seconds"),
        "location": {**location_meta, "latitude": lat, "longitude": lon},
        "current_observed": current_observed,
        "hourly_forecast_24h": hourly_next_24h,
        "daily_forecast_7d": daily_7d,
        "agricultural_advisories": advisories,
        "forecast_disclaimer": (
            "Weather forecasts are model estimates, not guarantees. "
            "Verify local field conditions before irrigation or chemical spraying."
        ),
    }


# ====================================================================
# KARNATAKA & INDIAN GOVERNMENT AGRICULTURAL SCHEMES
# ====================================================================

GOVERNMENT_SCHEMES: List[Dict[str, Any]] = [
    {
        "scheme_name": "Pradhan Mantri Kisan Samman Nidhi (PM-KISAN)",
        "scope": "Central (All India, including Karnataka)",
        "categories": ["all"],
        "purpose": "Income support for landholding farmer families to meet agricultural input and household needs.",
        "eligibility_conditions": "Cultivable landholding farmer families subject to scheme exclusion criteria (institutional landholders, income-tax payers, etc. are excluded).",
        "potential_benefit": "Direct benefit transfer income support in periodic instalments as notified by Government of India (verify active instalment rules on portal).",
        "application_method": "Online self-registration / e-KYC on PM-KISAN portal, through CSCs, or state nodal / village revenue office.",
        "official_link": "https://pmkisan.gov.in/",
        "source": "Ministry of Agriculture & Farmers Welfare, Government of India",
        "last_verified_date": "2026-12-01",
    },
    {
        "scheme_name": "Pradhan Mantri Fasal Bima Yojana (PMFBY)",
        "scope": "Central + Karnataka State",
        "categories": ["grains_and_millets", "pulses", "oilseeds", "commercial_crops", "vegetables", "fruits", "spices"],
        "purpose": "Crop insurance against non-preventable natural risks from pre-sowing to post-harvest stages for notified crops and areas.",
        "eligibility_conditions": "Farmers (including sharecroppers/tenant farmers) growing notified crops in notified taluks/hoblis of Karnataka within seasonal enrolment cut-off dates.",
        "potential_benefit": "Risk coverage for yield loss due to drought, flood, hailstorm, or unseasonal rain subject to seasonal crop notification and premium share.",
        "application_method": "Apply via PMFBY portal, CSC, bank branch (for loanee/non-loanee farmers), or Karnataka Samrakshane portal before the seasonal cut-off date.",
        "official_link": "https://pmfby.gov.in/",
        "source": "Ministry of Agriculture & Farmers Welfare / Karnataka Agriculture Dept",
        "last_verified_date": "2026-12-01",
    },
    {
        "scheme_name": "e-NAM (National Agriculture Market) & Karnataka APMC Integration",
        "scope": "Central + Karnataka APMCs",
        "categories": ["all"],
        "purpose": "Pan-India electronic trading portal networking APMC mandis for transparent price discovery and online bidding.",
        "eligibility_conditions": "Farmers and FPOs registering with valid Aadhaar, bank passbook, and local APMC details.",
        "potential_benefit": "Access to competitive bidding across buyers/APMCs, assaying facilities, and direct digital payment settlement.",
        "application_method": "Register online on e-NAM portal or at the nearest e-NAM enabled APMC mandi helpdesk.",
        "official_link": "https://www.enam.gov.in/",
        "source": "Small Farmers Agribusiness Consortium (SFAC) / Dept of Agriculture",
        "last_verified_date": "2026-12-01",
    },
    {
        "scheme_name": "Soil Health Card (SHC) Scheme",
        "scope": "Central + Karnataka Dept of Agriculture",
        "categories": ["all"],
        "purpose": "Periodic soil testing and crop-wise soil nutrient management advisories to reduce excess fertilizer costs.",
        "eligibility_conditions": "All farmers owning/cultivating agricultural land; soil samples collected through state soil testing labs / Raitha Samparka Kendras.",
        "potential_benefit": "Free or subsidized laboratory soil analysis covering pH, EC, OC, N, P, K, and micronutrients with balanced amendment guidance.",
        "application_method": "Submit soil sample through your local Raitha Samparka Kendra (RSK) or District Soil Testing Laboratory, or download existing SHC online.",
        "official_link": "https://soilhealth.dac.gov.in/",
        "source": "Department of Agriculture & Farmers Welfare, GoI",
        "last_verified_date": "2026-12-01",
    },
    {
        "scheme_name": "Karnataka Raitha Mitra & Krishi Bhagya / PMKSY Micro-Irrigation",
        "scope": "Karnataka State",
        "categories": ["all"],
        "purpose": "State support for drip/sprinkler micro-irrigation, farm ponds, seed distribution, and soil conservation in Karnataka.",
        "eligibility_conditions": "Karnataka farmers with valid land records (RTC/Pahani) and FRUITS ID; subsidy slabs depend on farmer category (SC/ST/Small/Marginal/General) and district.",
        "potential_benefit": "Subsidy assistance on micro-irrigation equipment (drip/sprinkler) and water-harvesting structures subject to annual state budget allocation.",
        "application_method": "Register on Karnataka FRUITS portal and apply via your taluk Raitha Samparka Kendra (RSK) or K-KISAN portal.",
        "official_link": "https://raitamitra.karnataka.gov.in/",
        "source": "Department of Agriculture, Government of Karnataka",
        "last_verified_date": "2026-12-01",
    },
    {
        "scheme_name": "Karnataka Horticulture Development Schemes (MIDH / NHM)",
        "scope": "Karnataka State + Central",
        "categories": ["fruits", "vegetables", "spices", "flowers", "plantation_crops"],
        "purpose": "Support for area expansion, protected cultivation (polyhouse/shade net), planting material, and post-harvest packhouses for horticulture crops.",
        "eligibility_conditions": "Farmers in Karnataka cultivating eligible horticultural crops with FRUITS ID and required land documents.",
        "potential_benefit": "Subsidy assistance on quality planting material, drip irrigation, shade nets, and post-harvest infrastructure per current MIDH/Karnataka norms.",
        "application_method": "Apply through the Taluk Horticulture Office or Karnataka Horticulture Department portal with FRUITS ID.",
        "official_link": "https://horticulture.karnataka.gov.in/",
        "source": "Department of Horticulture, Government of Karnataka",
        "last_verified_date": "2026-12-01",
    },
    {
        "scheme_name": "Kisan Credit Card (KCC) & Interest Subvention",
        "scope": "Central (Banks / Cooperatives in Karnataka)",
        "categories": ["all"],
        "purpose": "Timely short-term credit for crop cultivation, seeds, fertilizers, and post-harvest expenses at concessional interest rates.",
        "eligibility_conditions": "Owner cultivators, tenant farmers, oral lessees, and SHGs/FPOs subject to bank KYC and land/cultivation verification.",
        "potential_benefit": "Working capital credit with interest subvention for prompt repayment as per RBI/NABARD guidelines.",
        "application_method": "Apply at your nearest PACS (Primary Agricultural Credit Society), cooperative bank, RRB, or commercial bank branch.",
        "official_link": "https://www.myscheme.gov.in/schemes/kcc",
        "source": "NABARD / Ministry of Finance / Dept of Agriculture",
        "last_verified_date": "2026-12-01",
    },
    {
        "scheme_name": "Formation & Promotion of Farmer Producer Organizations (FPOs)",
        "scope": "Central + Karnataka",
        "categories": ["all"],
        "purpose": "Collective input procurement, grading, storage, and direct market linkage to improve bargaining power for small farmers.",
        "eligibility_conditions": "Small, marginal, and tenant farmers joining or forming a registered FPO under NABARD, SFAC, or state horticulture/agriculture federations.",
        "potential_benefit": "Lower input costs via bulk purchase, access to shared grading/storage facilities, and direct institutional/e-NAM buyer access.",
        "application_method": "Contact your nearest taluk Raitha Samparka Kendra, KVK, or NABARD District Development Manager to locate active local FPOs.",
        "official_link": "https://www.sfacindia.com/",
        "source": "SFAC / NABARD",
        "last_verified_date": "2026-12-01",
    },
]


def get_relevant_schemes(
    categories: Optional[List[str]] = None,
    crop_name: Optional[str] = None,
    district: Optional[str] = None,
) -> Dict[str, Any]:
    """
    Return relevant Karnataka and Central agricultural schemes without inventing
    unverified subsidy amounts, deadlines, or claiming automatic farmer eligibility.
    """
    normalized_cats = {str(c).strip().lower() for c in (categories or []) if str(c).strip()}
    matched: List[Dict[str, Any]] = []

    for scheme in GOVERNMENT_SCHEMES:
        scheme_cats = set(scheme.get("categories", []))
        if "all" in scheme_cats or not normalized_cats or bool(scheme_cats & normalized_cats):
            matched.append({
                "scheme_name": scheme["scheme_name"],
                "scope": scheme["scope"],
                "purpose": scheme["purpose"],
                "eligibility_conditions": scheme["eligibility_conditions"],
                "potential_benefit": scheme["potential_benefit"],
                "application_method": scheme["application_method"],
                "official_link": scheme["official_link"],
                "source": scheme["source"],
                "last_verified_date": scheme["last_verified_date"],
            })

    return {
        "district_context": district or "Karnataka",
        "crop_context": crop_name,
        "schemes_count": len(matched),
        "schemes": matched,
        "eligibility_disclaimer": (
            "Listing a scheme does not confirm personal eligibility. Verify active guidelines, "
            "subsidy norms, and seasonal deadlines on the official portal or at your local Raitha Samparka Kendra (RSK)."
        ),
    }
