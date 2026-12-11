from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from pathlib import Path
import tempfile
import os
import json
import shutil
import requests
from typing import Optional

from location_service import analyze_farmer_location
from farmer_input import FarmerInput
from upload_service import save_soil_report, save_land_photos
from soil_service import analyze_soil_report
from ollama_service import ask_ollama

app = FastAPI(title="AgriWise AI Services", version="2.0")

# Vite development server + local production frontend.
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
        "http://localhost:4173",
        "http://127.0.0.1:4173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {"message": "AgriWise AI Services are running successfully"}

@app.get("/health")
def health_check():
    return {"status": "healthy", "service": "AgriWise AI"}

class LocationRequest(BaseModel):
    district: str
    taluk: str

@app.post("/location/analyze")
def location_analysis(data: LocationRequest):
    return analyze_farmer_location(data.district, data.taluk)

@app.post("/farmer-input")
def submit_farmer_input(data: FarmerInput):
    farmer_details = data.model_dump()
    if data.location_method == "manual":
        location_result = analyze_farmer_location(data.district, data.taluk)
    else:
        location_result = {
            "success": True,
            "message": "Map coordinates received.",
            "latitude": data.latitude,
            "longitude": data.longitude
        }
    return {
        "success": True,
        "message": "Farmer input received successfully.",
        "farmer_details": farmer_details,
        "location_analysis": location_result,
        "next_stage": "Soil and land analysis"
    }

@app.post("/upload/soil-report")
def upload_soil_report(file: UploadFile = File(...)):
    if not file.filename or Path(file.filename).suffix.lower() != ".pdf":
        raise HTTPException(status_code=400, detail="Please upload a PDF soil report.")
    return {"success": True, "message": "Soil report uploaded successfully.", "file": save_soil_report(file)}

@app.post("/soil-analysis")
async def soil_analysis(file: UploadFile = File(...)):
    if not file.filename or Path(file.filename).suffix.lower() != ".pdf":
        raise HTTPException(status_code=400, detail="Please upload a PDF soil report.")
    content = await file.read()
    if not content:
        raise HTTPException(status_code=400, detail="The uploaded PDF is empty.")
    temporary_path = None
    try:
        with tempfile.NamedTemporaryFile(suffix=".pdf", delete=False) as temp:
            temp.write(content)
            temporary_path = temp.name
        result = analyze_soil_report(temporary_path)
        if not result.get("success"):
            raise HTTPException(status_code=422, detail=result.get("message", "Soil report analysis failed."))
        return {"success": True, "message": "Soil report analyzed successfully.", "soil_analysis": result}
    finally:
        if temporary_path and os.path.exists(temporary_path):
            os.remove(temporary_path)

@app.post("/upload/land-photos")
async def upload_land_photos(
    photo1: UploadFile = File(...),
    photo2: UploadFile = File(...),
    photo3: Optional[UploadFile] = File(None)
):
    files = [photo1, photo2] + ([photo3] if photo3 else [])
    return {
        "success": True,
        "message": "Land photographs uploaded successfully.",
        "total_photos": len(files),
        "files": save_land_photos(files)
    }

class CropAdvisorRequest(BaseModel):
    location: str
    soil_type: str
    rainfall: float
    land_size: float
    budget: float

def recommend_crops(soil_type, rainfall, budget):
    soil = (soil_type or "").lower()
    if "red" in soil:
        crops = ["Ragi", "Groundnut", "Maize", "Pulses"]
    elif "black" in soil:
        crops = ["Cotton", "Soybean", "Pigeon Pea", "Sorghum"]
    elif "alluvial" in soil:
        crops = ["Rice", "Wheat", "Sugarcane", "Pulses"]
    elif "sandy" in soil:
        crops = ["Groundnut", "Millets", "Watermelon"]
    else:
        crops = ["Millets", "Pulses", "Maize"]
    if rainfall < 500:
        crops = [c for c in crops if c in ["Ragi", "Millets", "Pulses", "Groundnut", "Sorghum"]]
    elif rainfall >= 1000 and "Rice" not in crops:
        crops.append("Rice")
    if budget < 20000:
        message = "Consider low-investment crops and start with proper planning."
    elif budget < 50000:
        message = "Your budget may support moderate-investment crops."
    else:
        message = "Your budget may support a wider range of crop options."
    return crops, message

@app.post("/crop-advisor")
def crop_advisor(data: CropAdvisorRequest):
    crops, message = recommend_crops(data.soil_type, data.rainfall, data.budget)
    return {
        "location": data.location, "soil_type": data.soil_type,
        "rainfall": data.rainfall, "land_size": data.land_size,
        "budget": data.budget, "recommended_crops": crops,
        "budget_analysis": message
    }

@app.post("/ai/crop-advisor")
def ai_crop_advisor(data: CropAdvisorRequest):
    prompt = f"""You are AgriWise, a Karnataka-first agricultural assistant.
Farmer location: {data.location}
Soil type: {data.soil_type}
Annual rainfall (mm): {data.rainfall}
Land size (acres): {data.land_size}
Budget (INR): {data.budget}
Give preliminary crop options, possible mixed cropping approaches, budget considerations,
and missing information. Never guarantee profit/zero loss or invent yields, costs,
prices, durations or suitability. Distinguish general ideas from verified facts."""
    result = ask_ollama(prompt)
    if result.startswith(("Ollama connection error:", "AI service error:")):
        raise HTTPException(status_code=503, detail=result)
    return {"success": True, "agent": "AgriWise AI Crop Advisor", "ai_recommendation": result, "verification_required": True}


# -------------------- AGENT 1 -> AGENT 2 --------------------
@app.post("/api/crop-planner")
async def api_crop_planner(
    farmer_details: str = Form(...),
    soil_report: UploadFile = File(...),
    land_photos: list[UploadFile] = File(default=[])
):
    if not soil_report.filename or Path(soil_report.filename).suffix.lower() != ".pdf":
        raise HTTPException(status_code=400, detail="Soil report must be a PDF.")
    if len(land_photos) > 3:
        raise HTTPException(status_code=400, detail="Upload a maximum of 3 land photographs.")
    try:
        details = json.loads(farmer_details)
    except json.JSONDecodeError:
        raise HTTPException(status_code=400, detail="Farmer details are not valid JSON.")
    if not isinstance(details, dict):
        raise HTTPException(status_code=400, detail="Farmer details must be a JSON object.")

    temp_paths = []
    try:
        with tempfile.NamedTemporaryFile(suffix=".pdf", delete=False) as temp:
            temp.write(await soil_report.read())
            soil_path = temp.name
            temp_paths.append(soil_path)
        photo_paths = []
        for photo in land_photos:
            ext = Path(photo.filename or "").suffix.lower()
            if ext not in {".jpg", ".jpeg", ".png", ".webp"}:
                raise HTTPException(status_code=400, detail="Land photos must be JPG, PNG or WEBP.")
            with tempfile.NamedTemporaryFile(suffix=ext, delete=False) as temp:
                shutil.copyfileobj(photo.file, temp)
                photo_paths.append(temp.name)
                temp_paths.append(temp.name)

        from crop_planner_agent import run_full_agriwise_pipeline
        result = run_full_agriwise_pipeline(
            farmer_details=details,
            soil_report_path=soil_path,
            land_image_paths=photo_paths or None,
            selected_categories=details.get("selected_categories"),
            combination_sizes=details.get("combination_sizes", [2, 3, 4]),
            top_n=5,
            plans_per_size=3
        )
        if not isinstance(result, dict) or not result.get("success"):
            detail = result.get("errors") or result.get("message") or "Crop planning pipeline failed."
            raise HTTPException(status_code=422, detail=detail)
        return result
    except HTTPException:
        raise
    except Exception as error:
        raise HTTPException(status_code=500, detail=f"Crop planner failed: {type(error).__name__}: {error}")
    finally:
        for path in temp_paths:
            try:
                if os.path.exists(path):
                    os.remove(path)
            except OSError:
                pass




# -------------------- WEATHER & FARM ADVISORY --------------------
@app.get("/api/weather")
def api_weather(district: str, taluk: str = ""):
    """Return a short 5-day forecast and cautious farm reminders.
    Uses Open-Meteo geocoding + forecast; no API key is required.
    """
    place = ", ".join(part for part in [taluk.strip(), district.strip(), "Karnataka", "India"] if part)
    try:
        geo = requests.get(
            "https://geocoding-api.open-meteo.com/v1/search",
            params={"name": place, "count": 5, "language": "en", "format": "json"},
            timeout=12
        )
        geo.raise_for_status()
        results = geo.json().get("results") or []
        if not results:
            # Retry with district only if taluk lookup has no result.
            geo = requests.get(
                "https://geocoding-api.open-meteo.com/v1/search",
                params={"name": f"{district}, Karnataka, India", "count": 5, "language": "en", "format": "json"},
                timeout=12
            )
            geo.raise_for_status()
            results = geo.json().get("results") or []
        if not results:
            raise HTTPException(status_code=404, detail="Weather location could not be found. Check the district and taluk.")
        place_info = results[0]
        forecast = requests.get(
            "https://api.open-meteo.com/v1/forecast",
            params={
                "latitude": place_info["latitude"],
                "longitude": place_info["longitude"],
                "current": "temperature_2m,precipitation,wind_speed_10m",
                "daily": "temperature_2m_max,precipitation_probability_max,precipitation_sum",
                "forecast_days": 5,
                "timezone": "Asia/Kolkata"
            },
            timeout=12
        )
        forecast.raise_for_status()
        payload = forecast.json()
        daily_data = payload.get("daily", {})
        dates = daily_data.get("time", [])
        rain_probs = daily_data.get("precipitation_probability_max", [])
        rain_mm = daily_data.get("precipitation_sum", [])
        highs = daily_data.get("temperature_2m_max", [])
        daily = []
        for i, date in enumerate(dates):
            daily.append({
                "date": date,
                "day": date[5:],
                "temperature_max": round(highs[i]) if i < len(highs) and highs[i] is not None else None,
                "rain_probability": int(rain_probs[i]) if i < len(rain_probs) and rain_probs[i] is not None else 0,
                "rain_mm": round(rain_mm[i], 1) if i < len(rain_mm) and rain_mm[i] is not None else 0
            })
        today = daily[0] if daily else {}
        rain_chance = today.get("rain_probability", 0)
        rain_amount = today.get("rain_mm", 0)
        if rain_chance >= 60 or rain_amount >= 5:
            advisory = "Rain is possible. Avoid applying fertilizer or spraying crop-protection products just before expected rain; check the product label and local forecast."
        elif rain_chance <= 20 and (today.get("temperature_max") or 0) >= 32:
            advisory = "Low rain chance and warm conditions. Check soil moisture before irrigation; avoid over-watering and follow the crop's growth-stage needs."
        else:
            advisory = "Check field soil moisture before watering. Apply manure or fertilizer only according to the soil test, crop stage and locally verified recommendation."
        current = payload.get("current", {})
        return {
            "success": True,
            "location": place_info.get("name", place),
            "timezone": payload.get("timezone", "Asia/Kolkata"),
            "current": {
                "temperature_c": current.get("temperature_2m"),
                "wind_kmh": current.get("wind_speed_10m"),
                "precipitation_mm": current.get("precipitation")
            },
            "daily": daily,
            "farm_advisory": advisory,
            "source": "Open-Meteo forecast",
            "note": "Forecasts can change. Recheck before irrigation, manure application or spraying."
        }
    except HTTPException:
        raise
    except requests.RequestException as error:
        raise HTTPException(status_code=503, detail=f"Weather provider unavailable: {error}")
    except (KeyError, TypeError, ValueError) as error:
        raise HTTPException(status_code=502, detail=f"Could not read weather forecast: {error}")


# -------------------- AGENT 3: CROP DISEASE --------------------
@app.post("/api/crop-doctor")
async def api_crop_doctor(
    crop_name: str = Form(...),
    symptoms: str = Form(""),
    crop_age: str = Form(""),
    crop_stage: str = Form(""),
    affected_area: str = Form(""),
    spread: str = Form(""),
    images: list[UploadFile] = File(...)
):
    if not images or len(images) > 3:
        raise HTTPException(status_code=400, detail="Upload between 1 and 3 crop photographs.")
    temp_paths = []
    try:
        for image in images:
            ext = Path(image.filename or "").suffix.lower()
            if ext not in {".jpg", ".jpeg", ".png", ".webp"}:
                raise HTTPException(status_code=400, detail="Crop photos must be JPG, PNG or WEBP.")
            content = await image.read()
            if not content:
                raise HTTPException(status_code=400, detail="One uploaded image is empty.")
            if len(content) > 15 * 1024 * 1024:
                raise HTTPException(status_code=400, detail="Each crop photo must be 15 MB or smaller.")
            with tempfile.NamedTemporaryFile(suffix=ext, delete=False) as temp:
                temp.write(content)
                temp_paths.append(temp.name)

        from crop_disease_agent import run_crop_disease_agent
        result = run_crop_disease_agent(
            crop_name=crop_name,
            image_paths=temp_paths,
            crop_age=crop_age or None,
            crop_stage=crop_stage or None,
            affected_area=affected_area or None,
            spread=spread or None
        )
        if not result.get("success"):
            raise HTTPException(status_code=422, detail=result.get("message", result.get("status", "Disease analysis failed.")))
        if symptoms:
            result["farmer_reported_symptoms"] = symptoms
        return result
    except HTTPException:
        raise
    except Exception as error:
        raise HTTPException(status_code=502, detail=f"Crop disease analysis failed: {type(error).__name__}: {error}")
    finally:
        for path in temp_paths:
            try:
                if os.path.exists(path):
                    os.remove(path)
            except OSError:
                pass


# -------------------- AGENT 4: MARKET INTELLIGENCE --------------------
class MarketRequest(BaseModel):
    commodity: str
    farmer_district: str
    requested_date: Optional[str] = None
    refresh_api: bool = False

@app.post("/api/market-intelligence")
def api_market_intelligence(data: MarketRequest):
    try:
        from market_agent import run_market_agent
        result = run_market_agent(
            commodity=data.commodity,
            farmer_district=data.farmer_district,
            requested_date=data.requested_date,
            refresh_api=data.refresh_api
        )
        return result
    except Exception as error:
        raise HTTPException(
            status_code=503,
            detail=f"Market service unavailable: {type(error).__name__}: {error}. Check MySQL connection and market_prices table."
        )
