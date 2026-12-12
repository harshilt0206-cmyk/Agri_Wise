
from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from pathlib import Path
from typing import List, Optional
import json
import tempfile
import os

from location_service import analyze_farmer_location
from taluk_mapping import ZONE_TALUKS
from agro_climatic_zones import KARNATAKA_ZONES
from crop_data import CROP_DATABASE, get_all_unique_crops
from farmer_input import FarmerInput
from upload_service import save_soil_report, save_land_photos
from soil_service import analyze_soil_report
from ollama_service import ask_ollama
from gemini_service import generate_text, is_gemini_available
from land_soil_agent import run_land_soil_agent
from crop_planner_agent import run_agent1_to_agent2
from crop_disease_agent import run_crop_disease_agent
from market_agent import run_market_agent, get_market_summary
from weather_and_schemes import (
    get_weather_report,
    get_relevant_schemes,
    KARNATAKA_DISTRICT_COORDS,
)

app = FastAPI(title="AgriWise AI Services")
_allowed_origins = os.getenv("CORS_ALLOW_ORIGINS", "http://localhost:5173,http://127.0.0.1:5173").split(",")
app.add_middleware(
    CORSMiddleware,
    allow_origins=[origin.strip() for origin in _allowed_origins if origin.strip()],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def home():
    return {
        "message": "AgriWise AI Services are running successfully"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "service": "AgriWise AI",
        "gemini_configured": is_gemini_available(),
        "supported_crops_count": len(get_all_unique_crops()),
    }


@app.get("/api/meta/locations")
def get_locations_and_crops_metadata():
    """Return Karnataka districts, taluks, agro-climatic zones, and supported crop catalogue."""
    district_taluks = {}
    for _zone_id, districts in ZONE_TALUKS.items():
        for dist, taluks in districts.items():
            existing = district_taluks.setdefault(dist, [])
            for t in taluks:
                if t not in existing:
                    existing.append(t)
    for dist_key in KARNATAKA_DISTRICT_COORDS.keys():
        title_name = dist_key.title()
        if not any(d.lower() == dist_key for d in district_taluks):
            district_taluks[title_name] = []
    sorted_districts = {
        d: sorted(ts) for d, ts in sorted(district_taluks.items(), key=lambda x: x[0])
    }
    return {
        "success": True,
        "districts": sorted_districts,
        "agro_climatic_zones": [z["name"] for z in KARNATAKA_ZONES.values()],
        "crop_categories": list(CROP_DATABASE.keys()),
        "crops_by_category": CROP_DATABASE,
        "all_crops": get_all_unique_crops(),
        "total_unique_crops": len(get_all_unique_crops()),
    }


@app.get("/api/weather")
def weather_endpoint(
    district: Optional[str] = None,
    taluk: Optional[str] = None,
    lat: Optional[float] = None,
    lon: Optional[float] = None,
):
    return get_weather_report(
        district=district,
        taluk=taluk,
        latitude=lat,
        longitude=lon,
    )


@app.get("/api/schemes")
def schemes_endpoint(
    district: Optional[str] = None,
    categories: Optional[str] = None,
    crop: Optional[str] = None,
):
    cat_list = (
        [c.strip() for c in categories.split(",") if c.strip()]
        if categories
        else None
    )
    return get_relevant_schemes(
        categories=cat_list,
        crop_name=crop,
        district=district,
    )


# Location input
class LocationRequest(BaseModel):
    district: str
    taluk: str


@app.post("/location/analyze")
def location_analysis(data: LocationRequest):
    return analyze_farmer_location(
        data.district,
        data.taluk
    )


# Farmer input
@app.post("/farmer-input")
def submit_farmer_input(data: FarmerInput):

    farmer_details = data.model_dump()

    if data.location_method == "manual":
        location_result = analyze_farmer_location(
            data.district,
            data.taluk
        )
    else:
        location_result = {
            "success": False,
            "message": "Map location integration is pending.",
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


# Upload soil report
@app.post("/upload/soil-report")
def upload_soil_report(file: UploadFile = File(...)):

    result = save_soil_report(file)

    return {
        "success": True,
        "message": "Soil report uploaded successfully.",
        "file": result
    }


# Analyze an uploaded soil report
@app.post("/soil-analysis")
async def soil_analysis(file: UploadFile = File(...)):

    if not file.filename or Path(file.filename).suffix.lower() != ".pdf":
        raise HTTPException(
            status_code=400,
            detail="Please upload a PDF soil report."
        )

    content = await file.read()

    if not content:
        raise HTTPException(
            status_code=400,
            detail="The uploaded PDF is empty."
        )

    temporary_path = None

    try:
        with tempfile.NamedTemporaryFile(
            suffix=".pdf",
            delete=False
        ) as temporary_file:

            temporary_file.write(content)
            temporary_path = temporary_file.name

        result = analyze_soil_report(temporary_path)

        if not result["success"]:
            raise HTTPException(
                status_code=422,
                detail=result.get("message", "Soil report analysis failed.")
            )

        return {
            "success": True,
            "message": "Soil report analyzed successfully.",
            "soil_analysis": result
        }

    finally:
        if temporary_path and os.path.exists(temporary_path):
            os.remove(temporary_path)


# Upload 2 or 3 land photographs
@app.post("/upload/land-photos")
async def upload_land_photos(
    photo1: UploadFile = File(...),
    photo2: UploadFile = File(...),
    photo3: UploadFile | None = File(None)
):

    files = [photo1, photo2]

    if photo3 is not None:
        files.append(photo3)

    results = save_land_photos(files)

    return {
        "success": True,
        "message": "Land photographs uploaded successfully.",
        "total_photos": len(results),
        "files": results
    }


# Crop advisor input
class CropAdvisorRequest(BaseModel):
    location: str
    soil_type: str
    rainfall: float
    land_size: float
    budget: float


# Existing rule-based crop recommendation logic
def recommend_crops(soil_type, rainfall, budget):

    crops = []
    soil = soil_type.lower()

    if "red" in soil:
        crops.extend(["Ragi", "Groundnut", "Maize", "Pulses"])

    elif "black" in soil:
        crops.extend(["Cotton", "Soybean", "Pigeon Pea", "Sorghum"])

    elif "alluvial" in soil:
        crops.extend(["Rice", "Wheat", "Sugarcane", "Pulses"])

    elif "sandy" in soil:
        crops.extend(["Groundnut", "Millets", "Watermelon"])

    else:
        crops.extend(["Millets", "Pulses", "Maize"])

    if rainfall < 500:
        crops = [
            crop for crop in crops
            if crop in [
                "Ragi", "Millets", "Pulses",
                "Groundnut", "Sorghum"
            ]
        ]

    elif rainfall >= 1000:
        if "Rice" not in crops:
            crops.append("Rice")

    if budget < 20000:
        budget_message = "Consider low-investment crops and start with proper planning."
    elif budget < 50000:
        budget_message = "Your budget may support moderate-investment crops."
    else:
        budget_message = "Your budget may support a wider range of crop options."

    return crops, budget_message


# Existing crop advisor API - preserved
@app.post("/crop-advisor")
def crop_advisor(data: CropAdvisorRequest):

    recommended_crops, budget_message = recommend_crops(
        data.soil_type,
        data.rainfall,
        data.budget
    )

    return {
        "location": data.location,
        "soil_type": data.soil_type,
        "rainfall": data.rainfall,
        "land_size": data.land_size,
        "budget": data.budget,
        "recommended_crops": recommended_crops,
        "budget_analysis": budget_message
    }


# NEW: Ollama-powered AI crop advisor
@app.post("/ai/crop-advisor")
def ai_crop_advisor(data: CropAdvisorRequest):

    prompt = f"""
You are the AI agricultural assistant for AgriWise,
a Karnataka-first agricultural assistance platform.

Analyze the following farmer information:

Location: {data.location}
Soil type: {data.soil_type}
Annual rainfall in mm: {data.rainfall}
Land size in acres: {data.land_size}
Available budget in INR: {data.budget}

Provide an organized preliminary crop-planning response.

Include:
1. Important factors affecting crop selection.
2. Possible crop options to investigate.
3. Possible multi-crop planning approaches.
4. Budget considerations.
5. Information still needed before making a reliable recommendation.

Important rules:
- Do not guarantee profit or claim that a crop has zero risk.
- Do not invent crop yields, prices, costs, rainfall requirements,
  crop durations or profitability figures.
- Do not claim that a crop is verified as suitable without reliable
  region-specific agricultural evidence.
- Clearly distinguish general suggestions from verified facts.
- State that a soil test, irrigation details, season and local
  agricultural advice are needed before final decisions.
- Do not make future market price predictions without historical
  market data.
- Be clear and practical for an Indian farmer.
"""

    model_used = "qwen2.5:3b"
    result = None

    if is_gemini_available():
        try:
            result = generate_text(prompt, temperature=0.2, max_output_tokens=1200)
            model_used = "gemini-3.5-flash-lite"
        except Exception:
            result = None

    if not result:
        result = ask_ollama(prompt)
        model_used = "qwen2.5:3b"

    if result.startswith("Ollama connection error:") or result.startswith("AI service error:"):
        raise HTTPException(
            status_code=503,
            detail=result
        )

    return {
        "success": True,
        "agent": "AgriWise AI Crop Advisor",
        "model": model_used,
        "farmer_input": data.model_dump(),
        "ai_recommendation": result,
        "verification_required": True
    }


# ============================================================
# COORDINATED AGENT 1 + AGENT 2 + WEATHER + AGENT 4 PLANNER
# ============================================================

def _parse_categories_input(raw_categories: str) -> List[str]:
    text = (raw_categories or "").strip()
    if not text:
        return []
    if text.startswith("["):
        try:
            parsed = json.loads(text)
            if isinstance(parsed, list):
                return [str(x).strip() for x in parsed if str(x).strip()]
        except json.JSONDecodeError:
            pass
    return [c.strip() for c in text.split(",") if c.strip()]


@app.post("/api/crop-planner")
async def coordinated_crop_planner(
    district: str = Form(...),
    taluk: Optional[str] = Form(None),
    land_area: float = Form(...),
    land_unit: str = Form("acres"),
    land_shape: Optional[str] = Form("regular"),
    land_dimensions: Optional[str] = Form(None),
    selected_categories: str = Form(...),
    budget: Optional[float] = Form(None),
    water_availability: Optional[str] = Form(None),
    irrigation_source: Optional[str] = Form(None),
    soil_type: Optional[str] = Form(None),
    previous_crop: Optional[str] = Form(None),
    preferred_duration_days: Optional[float] = Form(None),
    latitude: Optional[float] = Form(None),
    longitude: Optional[float] = Form(None),
    soil_report: Optional[UploadFile] = File(None),
    land_photos: Optional[List[UploadFile]] = File(None),
):
    if land_area <= 0:
        raise HTTPException(status_code=400, detail="Land area must be greater than zero.")

    unit_norm = (land_unit or "acres").strip().lower()
    if unit_norm in ("guntha", "guntas", "gunta"):
        land_area_acres = round(land_area / 40.0, 4)
    else:
        land_area_acres = round(land_area, 4)

    categories_list = _parse_categories_input(selected_categories)
    if len(categories_list) < 2 or len(categories_list) > 3:
        raise HTTPException(
            status_code=400,
            detail="Please select 2 or 3 crop preference categories.",
        )

    valid_photos = [p for p in (land_photos or []) if p and p.filename]
    if len(valid_photos) > 3:
        raise HTTPException(
            status_code=400,
            detail="A maximum of 3 land photographs can be uploaded.",
        )

    temp_files: List[str] = []
    soil_pdf_path: Optional[str] = None
    photo_paths: List[str] = []

    try:
        if soil_report and soil_report.filename:
            if Path(soil_report.filename).suffix.lower() != ".pdf":
                raise HTTPException(status_code=400, detail="Soil Health Card must be a PDF file.")
            pdf_bytes = await soil_report.read()
            if not pdf_bytes:
                raise HTTPException(status_code=400, detail="Uploaded Soil Health Card PDF is empty.")
            with tempfile.NamedTemporaryFile(suffix=".pdf", delete=False) as tf:
                tf.write(pdf_bytes)
                soil_pdf_path = tf.name
                temp_files.append(soil_pdf_path)

        for photo in valid_photos:
            ext = Path(photo.filename).suffix.lower()
            if ext not in (".jpg", ".jpeg", ".png", ".webp"):
                raise HTTPException(
                    status_code=400,
                    detail=f"Unsupported land photo format for {photo.filename}. Use JPG, PNG, or WEBP.",
                )
            img_bytes = await photo.read()
            if not img_bytes:
                continue
            with tempfile.NamedTemporaryFile(suffix=ext, delete=False) as tf:
                tf.write(img_bytes)
                photo_paths.append(tf.name)
                temp_files.append(tf.name)

        # Stage 1: Location & Weather context
        location_analysis = (
            analyze_farmer_location(district, taluk)
            if taluk
            else {"success": False, "message": "Taluk not provided; using district-level weather."}
        )
        weather_info = get_weather_report(
            district=district,
            taluk=taluk,
            latitude=latitude,
            longitude=longitude,
        )

        farmer_details = {
            "state": "Karnataka",
            "district": district.strip(),
            "taluk": taluk.strip() if taluk else None,
            "land_area_acres": land_area_acres,
            "land_input_value": land_area,
            "land_input_unit": unit_norm,
            "land_shape": land_shape,
            "land_dimensions": land_dimensions,
            "soil_type": soil_type,
            "irrigation_source": irrigation_source,
            "water_availability": water_availability,
            "budget": budget,
            "crop_preferences": categories_list,
            "previous_crop": previous_crop,
            "preferred_duration_days": preferred_duration_days,
        }
        if weather_info.get("success") and weather_info.get("current_observed"):
            cur_temp = weather_info["current_observed"].get("temperature_c")
            if cur_temp is not None:
                farmer_details["temperature_c"] = cur_temp

        # Stage 2: Agent 2 — Soil & Land Intelligence
        soil_land_result = run_land_soil_agent(
            farmer_details=farmer_details,
            soil_report_path=soil_pdf_path,
            land_image_paths=photo_paths if photo_paths else None,
        )
        if not soil_land_result.get("success"):
            raise HTTPException(
                status_code=422,
                detail=soil_land_result.get("message", "Soil and land analysis failed."),
            )

        # Stage 3: Agent 1 — Smart Crop Planner (5 alternative combinations)
        planner_result = run_agent1_to_agent2(
            agent1_result=soil_land_result,
            selected_categories=categories_list,
            combination_sizes=[2, 3, 4],
            top_n=5,
            plans_per_size=5,
        )
        if not planner_result.get("success"):
            raise HTTPException(
                status_code=422,
                detail="; ".join(planner_result.get("errors", ["Crop planning failed."])),
            )

        # Stage 4: Agent 4 — Market highlights for top recommended crops & Government Schemes
        market_highlights = []
        seen_crops = set()
        for plan in planner_result.get("five_alternative_plans", [])[:2]:
            for crop_item in plan.get("crops", []):
                cname = crop_item["crop_name"]
                if cname in seen_crops or len(seen_crops) >= 3:
                    continue
                seen_crops.add(cname)
                mkt = run_market_agent(commodity=cname, farmer_district=district, refresh_api=False)
                if mkt.get("status") == "success":
                    market_highlights.append({
                        "crop": cname,
                        "data_category": mkt.get("data_category"),
                        "best_local_market": mkt.get("best_local_market"),
                        "best_karnataka_market": mkt.get("best_market_in_karnataka"),
                        "latest_date": mkt.get("data_date_range", {}).get("to"),
                    })
                else:
                    market_highlights.append({
                        "crop": cname,
                        "status": "unavailable",
                        "message": mkt.get("message"),
                    })

        mapped_cats = planner_result.get("agent_connection", {}).get("input_mapping", {}).get("selected_categories", [])
        schemes = get_relevant_schemes(categories=mapped_cats, district=district)

        return {
            "success": True,
            "pipeline": "Location & Weather -> Agent 2 (Soil & Land) -> Agent 1 (Crop Planner) -> Agent 4 (Market & Schemes)",
            "farmer_input": farmer_details,
            "location_analysis": location_analysis,
            "weather": weather_info,
            "soil_and_land_analysis": {
                "model_used": soil_land_result.get("model_used"),
                "soil_data_provided": soil_land_result.get("input_data", {}).get("soil_analysis", {}).get("provided"),
                "soil_analysis": soil_land_result.get("input_data", {}).get("soil_analysis"),
                "visual_analysis": soil_land_result.get("input_data", {}).get("visual_analysis"),
                "interpretation": soil_land_result.get("analysis"),
            },
            "crop_planner": planner_result,
            "market_highlights": market_highlights,
            "government_schemes": schemes,
        }
    finally:
        for p in temp_files:
            if p and os.path.exists(p):
                try:
                    os.remove(p)
                except OSError:
                    pass


# ============================================================
# AGENT 3 - CROP DISEASE DOCTOR
# ============================================================

@app.post("/api/crop-doctor")
async def crop_doctor_endpoint(
    crop_name: str = Form(...),
    images: List[UploadFile] = File(...),
    symptoms: Optional[str] = Form(None),
    crop_age: Optional[str] = Form(None),
    crop_stage: Optional[str] = Form(None),
    affected_area: Optional[str] = Form(None),
    spread: Optional[str] = Form(None),
    district: Optional[str] = Form(None),
    taluk: Optional[str] = Form(None),
):
    valid_images = [img for img in images if img and img.filename]
    if not valid_images:
        raise HTTPException(status_code=400, detail="Please upload at least one crop or leaf photograph.")
    if len(valid_images) > 3:
        raise HTTPException(status_code=400, detail="A maximum of 3 photographs can be analysed.")

    temp_files: List[str] = []
    try:
        for img in valid_images:
            ext = Path(img.filename).suffix.lower()
            if ext not in (".jpg", ".jpeg", ".png", ".webp"):
                raise HTTPException(
                    status_code=400,
                    detail=f"Unsupported image format: {img.filename}. Use JPG, PNG, or WEBP.",
                )
            content = await img.read()
            if not content:
                raise HTTPException(status_code=400, detail=f"Uploaded image {img.filename} is empty.")
            with tempfile.NamedTemporaryFile(suffix=ext, delete=False) as tf:
                tf.write(content)
                temp_files.append(tf.name)

        result = run_crop_disease_agent(
            crop_name=crop_name,
            image_paths=temp_files,
            symptoms=symptoms,
            crop_age=crop_age,
            crop_stage=crop_stage,
            affected_area=affected_area,
            spread=spread,
        )
        if not result.get("success"):
            raise HTTPException(
                status_code=422,
                detail=result.get("message")
                or result.get("crop_recognition", {}).get("message")
                or "Crop disease analysis could not be completed.",
            )

        if district:
            weather = get_weather_report(district=district, taluk=taluk)
            if weather.get("success"):
                result["weather_spraying_advisory"] = [
                    adv for adv in weather.get("agricultural_advisories", [])
                    if "Spray" in adv.get("topic", "") or "Rain" in adv.get("topic", "")
                ]

        return result
    finally:
        for p in temp_files:
            if p and os.path.exists(p):
                try:
                    os.remove(p)
                except OSError:
                    pass


# ============================================================
# AGENT 4 - MARKET & PROFIT STRATEGIST
# ============================================================
class MarketAgentRequest(BaseModel):
    commodity: str
    farmer_district: str
    requested_date: str | None = None
    refresh_api: bool = False
    allow_demo_fallback: bool = False

@app.get("/market/health")
def market_health():
    return get_market_summary(refresh=False)

@app.get("/market/summary")
def market_summary(refresh: bool = False):
    return get_market_summary(refresh=refresh)

@app.post("/market/agent")
def market_agent_endpoint(data: MarketAgentRequest):
    result = run_market_agent(
        commodity=data.commodity,
        farmer_district=data.farmer_district,
        requested_date=data.requested_date,
        refresh_api=data.refresh_api,
        allow_demo_fallback=data.allow_demo_fallback,
    )
    if result.get("status") == "invalid_input":
        raise HTTPException(status_code=400, detail=result.get("message"))
    if result.get("status") == "invalid_date":
        raise HTTPException(status_code=400, detail=result.get("message"))
    return result
