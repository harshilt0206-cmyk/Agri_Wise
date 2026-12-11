
"""
AGRIWISE - AGENT 1
LAND & SOIL INTELLIGENCE AGENT

Responsibilities:
1. Read the compulsory farmer soil report PDF.
2. Preserve original laboratory measurements.
3. Interpret soil conditions using Qwen through Ollama.
4. Analyse up to 3 optional land photographs using Qwen Vision.
5. Separate laboratory data, farmer information and visual observations.
6. Prepare reliable structured input for Agent 2.
"""

import base64
import json
import os
import re
import urllib.error
import urllib.request

from pathlib import Path

from soil_service import analyze_soil_report
from ollama_service import ask_ollama


# ============================================================
# CONFIGURATION
# ============================================================

OLLAMA_URL = os.getenv(
    "OLLAMA_URL",
    "http://127.0.0.1:11434"
)

VISION_MODEL = "qwen2.5vl:3b"

MAX_LAND_IMAGES = 3


# ============================================================
# 1. NORMALIZE IMAGE INPUT
# ============================================================

def normalize_image_paths(land_image_paths=None):
    """
    Accepts:
        None
        "path/to/image.jpg"
        ["image1.jpg", "image2.jpg"]

    Returns a list of image paths.
    """

    if not land_image_paths:
        return []

    if isinstance(land_image_paths, (str, Path)):
        image_paths = [land_image_paths]

    elif isinstance(land_image_paths, (list, tuple)):
        image_paths = list(land_image_paths)

    else:
        raise ValueError(
            "Land image paths must be a file path or a list of file paths."
        )

    if len(image_paths) > MAX_LAND_IMAGES:
        raise ValueError(
            f"Maximum {MAX_LAND_IMAGES} land photographs are allowed."
        )

    supported_extensions = {
        ".jpg", ".jpeg", ".png", ".webp"
    }

    validated_paths = []

    for image_path in image_paths:

        path = Path(image_path)

        if not path.is_file():
            raise FileNotFoundError(
                f"Land photograph not found: {path}"
            )

        if path.suffix.lower() not in supported_extensions:
            raise ValueError(
                f"Unsupported image format: {path.name}. "
                "Use JPG, JPEG, PNG or WEBP."
            )

        validated_paths.append(path)

    return validated_paths


# ============================================================
# 2. ANALYSE LAND PHOTOGRAPHS USING QWEN VISION
# ============================================================

def analyze_land_photos(land_image_paths=None):
    """
    Uses the locally installed qwen2.5vl:3b model.

    Photographs are optional.
    Returns observations only, not laboratory measurements.
    """

    image_paths = normalize_image_paths(land_image_paths)

    if not image_paths:
        return {
            "success": True,
            "status": "not_provided",
            "message": "No land photographs were provided.",
            "number_of_images": 0,
            "observations": []
        }

    encoded_images = []

    for image_path in image_paths:

        with open(image_path, "rb") as image_file:
            encoded_image = base64.b64encode(
                image_file.read()
            ).decode("utf-8")

        encoded_images.append(encoded_image)

    vision_prompt = """
You are the Land Photograph Observation module of AgriWise.

Analyse the supplied photographs of a farmer's agricultural land.

Report only what can reasonably be observed visually.

Look for:
1. Visible soil colour and surface appearance.
2. Visible rocks, stones or gravel.
3. Visible vegetation or crop growth.
4. Visible slope or uneven terrain.
5. Visible standing water or waterlogging signs.
6. Visible dry or cracked soil.
7. Visible surface erosion signs.
8. Possible observations the farmer should inspect physically.

STRICT RULES:

- Do not calculate or estimate soil pH.
- Do not estimate nitrogen, phosphorus or potassium.
- Do not identify exact soil texture from photographs alone.
- Do not claim soil fertility or nutrient deficiency from photographs.
- Do not confirm drainage quality from one photograph.
- Do not estimate land area or land boundaries.
- Do not claim a disease or pest is present without clear visual evidence.
- Use "not_visible" when an observation cannot be made.
- Use cautious language such as "appears", "possibly" or "visible signs".
- Do not invent information.

Return ONLY valid JSON in this structure:

{
  "overall_visual_summary": "",
  "observations": [
    {
      "observation": "",
      "evidence": "",
      "confidence": "low/medium/high"
    }
  ],
  "possible_land_concerns": [],
  "recommended_physical_inspections": [],
  "visual_limitations": [
    "Photographs cannot establish laboratory soil measurements."
  ]
}
"""

    request_data = {
        "model": VISION_MODEL,
        "prompt": vision_prompt,
        "images": encoded_images,
        "stream": False
    }

    request = urllib.request.Request(
        url=f"{OLLAMA_URL}/api/generate",
        data=json.dumps(request_data).encode("utf-8"),
        headers={
            "Content-Type": "application/json"
        },
        method="POST"
    )

    try:

        with urllib.request.urlopen(
            request,
            timeout=240
        ) as response:

            response_data = json.loads(
                response.read().decode("utf-8")
            )

        model_response = response_data.get("response", "")

        if not model_response:
            raise ValueError(
                "Vision model returned an empty response."
            )

        visual_analysis = parse_ai_json(model_response)

        return {
            "success": True,
            "status": "analysed",
            "model": VISION_MODEL,
            "number_of_images": len(image_paths),
            "image_names": [
                path.name for path in image_paths
            ],
            "observations": visual_analysis
        }

    except urllib.error.URLError as error:

        raise RuntimeError(
            "Could not connect to Ollama Vision. "
            f"Check whether Ollama is running. Details: {error}"
        )

    except Exception as error:

        raise RuntimeError(
            f"Land photograph analysis failed: {error}"
        )


# ============================================================
# 3. PREPARE STRUCTURED FARMER AND SOIL DATA
# ============================================================

def prepare_land_soil_data(
    farmer_details,
    soil_report_path=None,
    land_image_paths=None
):

    if not isinstance(farmer_details, dict):
        return {
            "success": False,
            "message": "Farmer details must be provided as a dictionary."
        }

    # Soil report is compulsory.
    if not soil_report_path:
        return {
            "success": False,
            "message": "Soil report PDF is compulsory for Agent 1."
        }

    soil_path = Path(soil_report_path)

    if not soil_path.is_file():
        return {
            "success": False,
            "message": f"Soil report not found: {soil_path}"
        }

    # Process soil PDF.
    report = analyze_soil_report(str(soil_path))

    if not report.get("success"):
        return {
            "success": False,
            "message": "Soil report processing failed.",
            "details": report
        }

    soil_analysis = {
        "sample_id": report.get("sample_id"),
        "is_simulated": report.get("is_simulated"),
        "data_status": report.get("data_status"),
        "soil_measurements": report.get(
            "soil_measurements", {}
        ),
        "laboratory_ratings": report.get(
            "laboratory_ratings", {}
        ),
        "laboratory_recommendations": report.get(
            "laboratory_recommendations", {}
        )
    }

    # Analyse optional land photographs.
    try:

        visual_analysis = analyze_land_photos(
            land_image_paths
        )

    except Exception as error:

        return {
            "success": False,
            "message": str(error),
            "stage": "land_photo_analysis"
        }

    return {
        "success": True,
        "farmer_details": farmer_details,
        "soil_analysis": soil_analysis,
        "visual_analysis": visual_analysis
    }


# ============================================================
# 4. BUILD AI SOIL INTERPRETATION PROMPT
# ============================================================

def build_land_soil_prompt(data):

    farmer = data["farmer_details"]
    soil = data["soil_analysis"]
    visual = data["visual_analysis"]

    measurements = soil.get(
        "soil_measurements", {}
    )

    ratings = soil.get(
        "laboratory_ratings", {}
    )

    compact_measurements = {}

    for key, item in measurements.items():

        if not isinstance(item, dict):
            continue

        compact_measurements[key] = {
            "value": item.get("value"),
            "unit": item.get("unit"),
            "status": item.get("status")
        }

    prompt_data = {
        "farmer_information": farmer,

        "laboratory_data": {
            "data_status": soil.get("data_status"),
            "is_simulated": soil.get("is_simulated"),
            "measurements": compact_measurements,
            "ratings": ratings
        },

        "land_photograph_observations": visual
    }

    prompt = f"""
You are AgriWise Land and Soil Intelligence Agent.

Analyse the farmer's information and prepare a reliable farm profile
for the AgriWise Crop Planner Agent.

INPUT DATA:

{json.dumps(prompt_data, separators=(",", ":"))}

YOUR RESPONSIBILITIES:

1. Explain the overall soil condition using laboratory data.
2. Identify soil strengths using laboratory ratings.
3. Identify soil limitations using laboratory ratings.
4. Explain general irrigation considerations.
5. Explain the supplied location context.
6. Interpret the land photograph observations cautiously.
7. Identify genuinely missing information.
8. Give practical general recommendations.
9. Prepare information for the Crop Planner Agent.

IMPORTANT RULES:

- Never invent soil measurements.
- Never change laboratory values.
- Never call medium or sufficient values deficient.
- Use laboratory ratings when identifying soil limitations.
- Do not treat visual observations as laboratory results.
- Do not infer pH, NPK, fertility or exact soil texture from photographs.
- Do not confirm drainage quality based only on photographs.
- Do not mark supplied farmer details as missing.
- Do not invent fertilizer quantities or pesticide dosages.
- Do not guarantee crop yield, profit or zero loss.
- Clearly state whether the soil report is simulated.
- If photographs are not provided, state that visual analysis was not performed.
- Use only supplied information for the crop planner input.

Return ONLY valid JSON.

Use exactly this structure:

{{
  "soil_summary": "",
  "soil_strengths": [],
  "soil_limitations": [],
  "water_and_irrigation_analysis": "",
  "location_analysis": "",
  "land_visual_summary": "",
  "missing_information": [],
  "recommendations": [],
  "data_reliability": "",
  "crop_planner_input": {{
    "soil_type": "",
    "soil_ph": null,
    "organic_carbon": null,
    "nitrogen": null,
    "phosphorus": null,
    "potassium": null,
    "irrigation_source": "",
    "district": "",
    "taluk": "",
    "land_area_acres": null,
    "limitations": []
  }}
}}

Do not create additional laboratory values.
"""


    return prompt


# ============================================================
# 5. SAFELY READ AI JSON RESPONSE
# ============================================================

def parse_ai_json(response):

    if not isinstance(response, str) or not response.strip():
        raise ValueError("AI response is empty.")

    cleaned = response.strip()

    cleaned = re.sub(
        r"^```(?:json)?\s*|\s*```$",
        "",
        cleaned,
        flags=re.IGNORECASE
    ).strip()

    start = cleaned.find("{")
    end = cleaned.rfind("}")

    if start == -1 or end == -1:
        raise ValueError(
            "No JSON object found in AI response."
        )

    return json.loads(cleaned[start:end + 1])


# ============================================================
# 6. BUILD TRUSTED CROP PLANNER INPUT
# ============================================================

def build_crop_planner_input(data):

    farmer = data["farmer_details"]
    soil = data["soil_analysis"]

    measurements = soil.get(
        "soil_measurements", {}
    )

    ratings = soil.get(
        "laboratory_ratings", {}
    )

    # Read numerical values only from extracted report data.
    def get_measurement(key):

        item = measurements.get(key, {})

        if not isinstance(item, dict):
            return None

        if item.get("status") != "extracted":
            return None

        return item.get("value")

    # Build limitations from laboratory ratings.
    limitations = []

    for key, rating in ratings.items():

        if not isinstance(rating, str) or not rating.strip():
            continue

        rating_lower = rating.strip().lower()

        if rating_lower in ("low", "deficient"):

            label = measurements.get(key, {}).get(
                "parameter",
                key.replace("_", " ").title()
            )

            limitations.append(
                f"{label}: {rating}"
            )

        elif rating_lower in (
            "slightly alkaline",
            "alkaline",
            "strongly alkaline",
            "slightly acidic",
            "strongly acidic"
        ):

            limitations.append(
                f"Soil condition: {rating}"
            )

    # Include the farmer's actual inputs.
    crop_planner_input = {

        "soil_type": farmer.get("soil_type"),

        "soil_ph": get_measurement("ph"),

        "organic_carbon": get_measurement(
            "organic_carbon"
        ),

        "nitrogen": get_measurement("nitrogen"),

        "phosphorus": get_measurement("phosphorus"),

        "potassium": get_measurement("potassium"),

        "irrigation_source": farmer.get(
            "irrigation_source"
        ),

        "district": farmer.get("district"),

        "taluk": farmer.get("taluk"),

        "village": farmer.get("village"),

        "land_area_acres": farmer.get(
            "land_area_acres"
        ),

        "budget": farmer.get("budget"),

        "crop_preferences": farmer.get(
            "crop_preferences"
        ),

        "previous_crop": farmer.get("previous_crop"),

        "water_availability": farmer.get(
            "water_availability"
        ),

        "limitations": limitations,

        "data_status": soil.get(
            "data_status",
            "unknown"
        ),

        "is_simulated": soil.get("is_simulated"),

        "land_visual_analysis": data.get(
            "visual_analysis"
        )
    }

    return crop_planner_input


# ============================================================
# 7. RUN AGENT 1
# ============================================================

def run_land_soil_agent(
    farmer_details,
    soil_report_path=None,
    land_image_paths=None
):

    print("\n[AGENT 1] Starting Land & Soil Intelligence...")

    # Prepare farmer, PDF and photograph data.
    data = prepare_land_soil_data(
        farmer_details=farmer_details,
        soil_report_path=soil_report_path,
        land_image_paths=land_image_paths
    )

    if not data["success"]:
        return data

    print("[AGENT 1] Soil report processed.")

    visual = data["visual_analysis"]

    if visual["status"] == "analysed":
        print(
            f"[AGENT 1] Analysed {visual['number_of_images']} "
            "land photograph(s)."
        )
    else:
        print("[AGENT 1] No land photographs provided.")

    # Build soil interpretation prompt.
    prompt = build_land_soil_prompt(data)

    print("[AGENT 1] Sending farm data to Qwen...")
    print("[AGENT 1] Waiting for AI interpretation...")

    ai_response = ask_ollama(prompt)

    if not ai_response:
        return {
            "success": False,
            "message": "AI returned an empty response."
        }

    if (
        ai_response.startswith("Ollama connection error:")
        or ai_response.startswith("AI service error:")
    ):
        return {
            "success": False,
            "message": ai_response
        }

    try:

        # Parse AI interpretation.
        analysis = parse_ai_json(ai_response)

        # Build trusted crop planner input independently.
        trusted_crop_input = build_crop_planner_input(data)

        # Never trust AI to copy original measurements.
        analysis["crop_planner_input"] = trusted_crop_input

        # Return complete Agent 1 result.
        return {

            "success": True,

            "agent": "Land and Soil Intelligence Agent",

            "input_data": data,

            "analysis": analysis,

            "crop_planner_input": trusted_crop_input
        }

    except (ValueError, json.JSONDecodeError) as error:

        return {
            "success": False,
            "message": f"Could not parse AI JSON: {error}",
            "raw_response": ai_response
        }

    except Exception as error:

        return {
            "success": False,
            "message": f"Agent 1 processing error: {error}"
        }


# ============================================================
# 8. TEST AGENT 1
# ============================================================

if __name__ == "__main__":

    print("\nAGRIWISE - AGENT 1")
    print("=" * 50)

    farmer_details = {

        "village": "Sample Village",

        "district": "Mandya",

        "taluk": "Maddur",

        "land_area_acres": 2.5,

        "soil_type": "Red Sandy Loam",

        "irrigation_source": "Canal / Borewell",

        "water_availability": "Available",

        "budget": 100000,

        "crop_preferences": [
            "Fruits",
            "Vegetables"
        ],

        "previous_crop": "Paddy (Kharif)"
    }

    # Find an existing soil report.
    pdf_files = sorted(
        Path("uploads/soil_reports").glob("*.pdf")
    )

    if not pdf_files:

        print("No soil report PDF found.")

    else:

        selected_pdf = pdf_files[0]

        print(
            f"Using soil report: {selected_pdf.name}"
        )

        # Optional: add your land photographs here.
        # Example:
        # land_photos = [
        #     "uploads/land_photos/land1.jpg",
        #     "uploads/land_photos/land2.jpg"
        # ]

        land_photos = []

        result = run_land_soil_agent(
            farmer_details=farmer_details,
            soil_report_path=str(selected_pdf),
            land_image_paths=land_photos
        )

        print("\nAGENT 1 RESULT")
        print("=" * 50)

        print(
            json.dumps(
                result,
                indent=2,
                ensure_ascii=False
            )
        )
