import base64
import json
import os
import re
import urllib.request
import urllib.error
from gemini_service import analyze_crop_image, is_gemini_available
from crop_disease_database import (
    match_ai_disease_results,
    get_symptom_guidance,
)
from datetime import datetime
from difflib import get_close_matches
# ============================================================
# 1. CONFIGURATION
# ============================================================
OLLAMA_URL = "http://127.0.0.1:11434/api/generate"
VISION_MODEL = "qwen2.5vl:3b"
MAX_IMAGES = 3
MAX_IMAGE_SIZE_MB = 15
REQUEST_TIMEOUT = 240
# Import the existing crop catalogue.
try:
    from crop_data import CROP_DATABASE
except ImportError:
    CROP_DATABASE = {}
# ============================================================
# 2. CROP CATEGORY NORMALIZATION
# ============================================================
CATEGORY_ALIASES = {
    "vegetable": "vegetables",
    "vegetables": "vegetables",
    "fruit": "fruits",
    "fruits": "fruits",
    "grain": "grains_and_millets",
    "grains": "grains_and_millets",
    "millets": "grains_and_millets",
    "grains and millets": "grains_and_millets",
    "pulse": "pulses",
    "pulses": "pulses",
    "oilseed": "oilseeds",
    "oilseeds": "oilseeds",
    "spice": "spices",
    "spices": "spices",
    "plantation": "plantation_crops",
    "plantation crops": "plantation_crops",
    "commercial": "commercial_crops",
    "commercial crops": "commercial_crops",
    "flower": "flowers",
    "flowers": "flowers",
    "fodder": "fodder_crops",
    "fodder crops": "fodder_crops",
    "tree": "trees_and_multipurpose_crops",
    "trees": "trees_and_multipurpose_crops",
    "trees and multipurpose crops":
        "trees_and_multipurpose_crops"
}
def normalize_text(value):
    """Normalize names for matching."""
    if not value:
        return ""
    value = str(value).lower().strip()
    value = re.sub(r"[_-]+", " ", value)
    value = re.sub(r"\s+", " ", value)
    return value
# Common farmer names and frequent spelling variations.
# Add more aliases as we test the catalogue with farmers.
CROP_NAME_ALIASES = {
    "tamato": "tomato",
    "tomoto": "tomato",
    "tomatos": "tomato",
    "onoin": "onion",
    "onin": "onion",
    "onion": "onion",
    "bhindi": "okra",
    "ladies finger": "okra",
    "lady finger": "okra",
    "ladys finger": "okra",
    "eggplant": "brinjal",
    "egg plant": "brinjal",
    "chilly": "chilli",
    "chillies": "chilli",
    "green chilli": "chilli",
    "green chillies": "chilli",
    "paddy": "rice",
    "corn": "maize",
    "ground nut": "groundnut",
    "peanut": "groundnut",
}
def get_catalogue_crop_names():
    """Return unique crop names from the existing crop catalogue."""
    names = []
    for crops in CROP_DATABASE.values():
        names.extend(crops)
    return sorted(set(names), key=lambda item: normalize_text(item))
def find_crop_category(crop_name):
    """Find the category for a canonical crop name."""
    normalized_crop = normalize_text(crop_name)
    for category, crops in CROP_DATABASE.items():
        for crop in crops:
            if normalize_text(crop) == normalized_crop:
                return category
    return "unknown"
def recognize_crop_name(farmer_input):
    """Recognize everyday crop names and common spelling mistakes."""
    original = str(farmer_input or "").strip()
    normalized = normalize_text(original)
    if not normalized:
        return {
            "success": False,
            "status": "empty_input",
            "message": "Please enter the crop name.",
            "suggestions": []
        }
    catalogue = get_catalogue_crop_names()
    canonical_by_normalized = {
        normalize_text(crop): crop for crop in catalogue
    }
    # First: exact catalogue match.
    if normalized in canonical_by_normalized:
        matched = canonical_by_normalized[normalized]
        return build_crop_match(original, matched, "exact_match")
    # Second: known everyday names and spelling aliases.
    alias_target = CROP_NAME_ALIASES.get(normalized)
    if alias_target:
        matched = canonical_by_normalized.get(normalize_text(alias_target))
        if matched:
            return build_crop_match(original, matched, "common_name_or_spelling_alias")
    # Third: fuzzy match against actual catalogue crop names.
    candidates = list(canonical_by_normalized.keys())
    close = get_close_matches(normalized, candidates, n=3, cutoff=0.78)
    if not close:
        return {
            "success": False,
            "status": "crop_not_recognized",
            "original_input": original,
            "message": "We could not recognize this crop. Please check the name or select a crop.",
            "suggestions": []
        }
    # If two candidates are similarly close, ask for confirmation
    # instead of silently selecting a potentially wrong crop.
    if len(close) > 1:
        from difflib import SequenceMatcher
        first_score = SequenceMatcher(None, normalized, close[0]).ratio()
        second_score = SequenceMatcher(None, normalized, close[1]).ratio()
        if first_score - second_score < 0.06:
            return {
                "success": False,
                "status": "crop_confirmation_required",
                "original_input": original,
                "message": "Please confirm which crop you mean.",
                "suggestions": [canonical_by_normalized[item] for item in close]
            }
    matched = canonical_by_normalized[close[0]]
    return build_crop_match(original, matched, "fuzzy_spelling_match")
def build_crop_match(original, crop, match_type):
    category = find_crop_category(crop)
    return {
        "success": category != "unknown",
        "status": "crop_recognized" if category != "unknown" else "crop_not_in_catalogue",
        "original_input": original,
        "recognized_crop": crop,
        "category": category,
        "match_type": match_type,
        "message": f"Recognized crop: {crop}" if category != "unknown" else "Crop name matched, but it is not in the crop catalogue."
    }
def get_crop_information(crop_name):
    recognized = recognize_crop_name(crop_name)
    if not recognized.get("success"):
        return {
            "crop": crop_name,
            "category": "unknown",
            "crop_found_in_catalogue": False,
            "recognition": recognized
        }
    return {
        "crop": recognized["recognized_crop"],
        "category": recognized["category"],
        "crop_found_in_catalogue": True,
        "recognition": recognized
    }
# ============================================================
# 3. COMMON SYMPTOM GROUPS
# ============================================================
# These are symptom groups, NOT confirmed diseases.
# Similar symptoms can have different causes.
SYMPTOM_GROUPS = {
    "leaf_spots": [
        "brown spots on leaves",
        "black spots",
        "yellow spots",
        "circular lesions",
        "leaf lesions"
    ],
    "leaf_yellowing": [
        "yellow leaves",
        "yellow patches",
        "chlorosis",
        "yellowing between veins"
    ],
    "leaf_curling": [
        "curled leaves",
        "upward leaf curling",
        "downward leaf curling",
        "twisted leaves"
    ],
    "powdery_growth": [
        "white powder on leaves",
        "powdery coating",
        "white fungal-looking growth"
    ],
    "leaf_wilting": [
        "drooping leaves",
        "wilting",
        "loss of leaf firmness"
    ],
    "leaf_damage": [
        "holes in leaves",
        "eaten leaf edges",
        "chewed leaves",
        "visible pest damage"
    ],
    "stem_rot": [
        "rotting stem",
        "dark stem lesions",
        "stem discoloration",
        "collar damage"
    ],
    "fruit_rot": [
        "rotting fruit",
        "dark fruit patches",
        "sunken fruit lesions",
        "fruit discoloration"
    ],
    "root_problem": [
        "root rot",
        "root discoloration",
        "poor root development"
    ]
}
# ============================================================
# 4. COMMON NATURAL AND PREVENTIVE GUIDANCE
# ============================================================
# General guidance only.
# The AI must still check whether each action is appropriate
# for the particular crop and suspected problem.
GENERAL_GUIDANCE = {
    "leaf_spots": [
        "Inspect nearby plants for similar symptoms.",
        "Avoid unnecessary wetting of foliage.",
        "Maintain suitable plant spacing and airflow.",
        "Remove severely affected leaves only when appropriate.",
        "Dispose of infected plant material safely."
    ],
    "leaf_yellowing": [
        "Check irrigation and drainage conditions.",
        "Avoid applying fertilizer without identifying the cause.",
        "Inspect both upper and lower leaf surfaces.",
        "Compare symptoms on young and older leaves."
    ],
    "leaf_curling": [
        "Inspect leaves for insects and visible pest activity.",
        "Check whether symptoms are spreading to new growth.",
        "Avoid excessive or irregular irrigation.",
        "Remove severely affected plants only when advised."
    ],
    "powdery_growth": [
        "Improve airflow around plants where practical.",
        "Avoid excessive nitrogen fertilizer.",
        "Inspect nearby plants for similar symptoms.",
        "Avoid unnecessary overhead irrigation."
    ],
    "leaf_wilting": [
        "Check soil moisture before adding water.",
        "Inspect the stem base and roots if possible.",
        "Check for waterlogging and drainage problems.",
        "Do not assume wilting is caused by a fungal disease."
    ],
    "leaf_damage": [
        "Inspect the underside of leaves.",
        "Look for eggs, larvae and visible insects.",
        "Monitor whether new leaf damage is increasing.",
        "Use physical removal only when practical and safe."
    ],
    "stem_rot": [
        "Avoid injuring the stem during field operations.",
        "Check whether the stem base is waterlogged.",
        "Improve drainage where required.",
        "Seek local agricultural advice for serious stem damage."
    ],
    "fruit_rot": [
        "Remove rotting fruits where appropriate.",
        "Avoid leaving infected fruits in the field.",
        "Handle healthy fruits carefully.",
        "Check whether the damage is spreading."
    ],
    "root_problem": [
        "Check soil drainage and waterlogging.",
        "Avoid unnecessary irrigation.",
        "Inspect roots from an affected plant if practical.",
        "Seek expert confirmation before applying treatment."
    ],
    "unknown": [
        "Observe the plant and record symptom changes.",
        "Avoid unnecessary pesticide application.",
        "Check nearby plants for similar symptoms.",
        "Obtain a clearer photograph or expert assessment."
    ]
}
# ============================================================
# 5. VERIFIED PESTICIDE KNOWLEDGE BASE
# ============================================================
# IMPORTANT:
#
# Do not add a pesticide just because an AI model suggests it.
#
# Add an entry only after verifying:
# 1. Crop name
# 2. Disease or pest
# 3. Product and active ingredient
# 4. Approved crop and target use
# 5. Label dosage and application method
# 6. Pre-harvest interval, if applicable
# 7. Safety precautions
# 8. Reliable source
#
# A pesticide approved for one crop must not automatically
# be recommended for another crop.
#
# Keep this empty until verified information is available.
VERIFIED_TREATMENTS = {
    # Example STRUCTURE only. This is NOT a real recommendation.
    #
    # "tomato": {
    #     "early blight": {
    #         "verified": True,
    #         "products": [
    #             {
    #                 "product_name": "Verified product name",
    #                 "active_ingredient": "Verified ingredient",
    #                 "formulation": "Verified formulation",
    #                 "dose": "Exact label dose",
    #                 "dose_unit": "As stated on label",
    #                 "application_method": "As stated on label",
    #                 "waiting_period": "As stated on label",
    #                 "safety": ["Follow the product label"],
    #                 "source": "Official label or recommendation URL",
    #                 "verified_on": "YYYY-MM-DD"
    #             }
    #         ]
    #     }
    # }
}
# ============================================================
# 6. TREATMENT LOOKUP
# ============================================================
def get_verified_treatments(crop_name, disease_name):
    """
    Return treatments only for the exact verified crop-disease
    combination.
    No cross-crop pesticide assumptions are allowed.
    """
    crop_key = normalize_text(crop_name)
    disease_key = normalize_text(disease_name)
    crop_data = VERIFIED_TREATMENTS.get(crop_key)
    if not crop_data:
        return {
            "status": "not_available",
            "message": (
                "No verified pesticide information is currently "
                "available for this crop."
            ),
            "products": []
        }
    disease_data = crop_data.get(disease_key)
    if not disease_data or not disease_data.get("verified"):
        return {
            "status": "not_available",
            "message": (
                "No verified treatment information is available "
                "for this crop-disease combination."
            ),
            "products": []
        }
    products = disease_data.get("products", [])
    if not products:
        return {
            "status": "not_available",
            "message": "No verified product information is available.",
            "products": []
        }
    return {
        "status": "verified_information_available",
        "message": "Crop-specific verified information found.",
        "products": products
    }
# ============================================================
# 7. IMAGE VALIDATION AND ENCODING
# ============================================================
def normalize_image_paths(image_paths):
    if image_paths is None:
        return []
    if isinstance(image_paths, str):
        image_paths = [image_paths]
    if not isinstance(image_paths, (list, tuple)):
        raise ValueError("Image paths must be a list.")
    if len(image_paths) > MAX_IMAGES:
        raise ValueError(
            f"A maximum of {MAX_IMAGES} images is allowed."
        )
    valid_paths = []
    for path in image_paths:
        if not path:
            continue
        path = os.path.abspath(str(path))
        if not os.path.isfile(path):
            raise FileNotFoundError(
                f"Image not found: {path}"
            )
        extension = os.path.splitext(path)[1].lower()
        if extension not in [".jpg", ".jpeg", ".png", ".webp"]:
            raise ValueError(
                "Supported image formats: JPG, JPEG, PNG and WEBP."
            )
        file_size = os.path.getsize(path)
        if file_size > MAX_IMAGE_SIZE_MB * 1024 * 1024:
            raise ValueError(
                f"Image exceeds {MAX_IMAGE_SIZE_MB} MB: {path}"
            )
        valid_paths.append(path)
    return valid_paths
def encode_images(image_paths):
    """Encode images; resize/compress when Pillow is available to reduce latency."""
    encoded_images = []
    for path in image_paths:
        image_bytes = None
        try:
            from PIL import Image
            from io import BytesIO

            with Image.open(path) as image:
                image = image.convert("RGB")
                image.thumbnail((1024, 1024))
                buffer = BytesIO()
                image.save(buffer, format="JPEG", quality=82, optimize=True)
                image_bytes = buffer.getvalue()
        except ImportError:
            # Pillow is optional. Original image bytes still work with Ollama.
            with open(path, "rb") as image_file:
                image_bytes = image_file.read()
        except Exception:
            # If an image cannot be re-encoded, send its original bytes.
            with open(path, "rb") as image_file:
                image_bytes = image_file.read()

        encoded_images.append(base64.b64encode(image_bytes).decode("utf-8"))
    return encoded_images
# ============================================================
# 8. AI PROMPT
# ============================================================
def build_disease_prompt(
    crop_name,
    crop_category,
    symptoms=None,
    crop_age=None,
    crop_stage=None,
    affected_area=None,
    spread=None
):
    return f"""
You are the crop-health image analysis component of AgriWise.
Your task is to analyse the uploaded crop photographs carefully.
FARMER INFORMATION:
Crop: {crop_name}
Crop category: {crop_category}
Farmer-reported symptoms: {symptoms or "Not provided"}
Crop age: {crop_age or "Not provided"}
Crop growth stage: {crop_stage or "Not provided"}
Affected area: {affected_area or "Not provided"}
Disease spread: {spread or "Not provided"}
IMPORTANT RULES:
1. Analyse only visible evidence in the photographs.
2. Return up to THREE probable disease or pest matches.
3. Similar symptoms may have different causes.
   Do not treat a symptom as a confirmed disease.
4. Consider non-disease causes:
   - Nutrient deficiency
   - Water stress
   - Waterlogging
   - Heat or weather damage
   - Insect damage
   - Mechanical injury
5. Do not invent disease names.
6. Do not invent pesticide names, product names, dosage,
   mixing ratios, spray intervals or waiting periods.
7. Do not claim a pesticide is approved for this crop.
8. Do not assume that two different crops can use the same
   pesticide merely because their symptoms look similar.
9. Do not diagnose root diseases from leaf photographs alone.
10. Do not claim exact severity if the affected area cannot
    be judged from the photographs.
11. A long-aged crop is not automatically free from treatment.
    Consider crop stage and seriousness separately.
12. If the photographs are unclear, say so.
SEVERITY:
LOW:
Small or limited visible damage, with no clear evidence of
rapid spread.
MODERATE:
Several affected leaves or plant parts, or visible spread.
HIGH:
Extensive damage, serious wilting, major stem damage or
rapidly spreading symptoms.
If severity cannot be determined, return "uncertain".
MEDICINE DECISION:
- Low severity: normally suggest monitoring and appropriate
  natural or cultural management first.
- Moderate severity: suggest management and expert assessment.
  Do not automatically prescribe a pesticide.
- High severity: advise prompt agricultural expert assessment.
- Uncertain severity: do not recommend chemical treatment
  without further inspection.
NATURAL GUIDANCE:
Suggest only reasonable crop-care actions.
Do not promise that a natural remedy will cure the disease.
RETURN ONLY VALID JSON.
Do not use Markdown or code fences.
Use this exact JSON structure:
{{
  "image_quality": "good / moderate / poor",
  "crop_identification": "{crop_name}",
  "visible_symptoms": [
    "symptom 1",
    "symptom 2"
  ],
  "affected_plant_parts": [
    "leaf / stem / fruit / root / other"
  ],
  "possible_matches": [
    {{
      "disease_name": "Possible disease name",
      "cause_type": "fungal / bacterial / viral / pest / abiotic / unknown",
      "confidence": 0,
      "matching_symptoms": [
        "visible matching symptom"
      ],
      "alternative_explanation": "Possible alternative cause",
      "severity": "low / moderate / high / uncertain",
      "reason": "Why this is a possible match"
    }}
  ],
  "overall_severity": "low / moderate / high / uncertain",
  "spread_assessment": "limited / spreading / widespread / unknown",
  "medicine_necessary": "no / consider_after_inspection / urgent_expert_assessment / uncertain",
  "natural_guidance": [
    "practical guidance"
  ],
  "prevention": [
    "preventive measure"
  ],
  "expert_attention_required": false,
  "limitations": [
    "This is an image-based preliminary assessment."
  ]
}}
The confidence value must be an integer from 0 to 100.
Return an empty possible_matches list if there is not enough
evidence to suggest a probable match.
"""
# ============================================================
# 9. OLLAMA VISION REQUEST
# ============================================================
def _call_ollama_vision(prompt, image_paths):
    encoded = encode_images(image_paths)
    payload = {
        "model": VISION_MODEL,
        "prompt": prompt,
        "images": encoded,
        "stream": False,
    }
    req = urllib.request.Request(
        OLLAMA_URL,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=REQUEST_TIMEOUT) as resp:
        data = json.loads(resp.read().decode("utf-8"))
        text = (data.get("response") or "").strip()
        if not text:
            raise ValueError("Ollama Vision returned an empty response.")
        return text


def call_vision_model(prompt, image_paths):
    if not image_paths:
        raise ValueError("No crop image provided.")

    gemini_error = None
    if is_gemini_available():
        try:
            return analyze_crop_image(prompt, image_paths), "gemini-3.5-flash-lite"
        except Exception as err:
            gemini_error = err

    try:
        return _call_ollama_vision(prompt, image_paths), VISION_MODEL
    except Exception as ollama_err:
        if gemini_error:
            raise RuntimeError(
                f"Both Gemini Vision ({gemini_error}) and Ollama Vision ({ollama_err}) failed."
            ) from ollama_err
        raise RuntimeError(f"Vision analysis unavailable: {ollama_err}") from ollama_err
# ============================================================
# 10. JSON PARSING
# ============================================================

def parse_ai_json(raw_response):
    """Parse Ollama JSON and tolerate common harmless formatting mistakes."""
    if not isinstance(raw_response, str) or not raw_response.strip():
        raise ValueError("The AI returned an empty response.")

    cleaned = raw_response.strip()
    cleaned = re.sub(r"^```(?:json)?\s*", "", cleaned, flags=re.IGNORECASE)
    cleaned = re.sub(r"\s*```$", "", cleaned).strip()

    # Keep only the outermost JSON object.
    start = cleaned.find("{")
    end = cleaned.rfind("}")
    if start < 0 or end <= start:
        raise ValueError("The AI response did not contain a complete JSON object.")
    cleaned = cleaned[start:end + 1]

    # Remove control characters and trailing commas before } or ].
    cleaned = "".join(ch for ch in cleaned if ch in "\n\r\t" or ord(ch) >= 32)
    cleaned = re.sub(r",\s*([}\]])", r"\1", cleaned)

    try:
        data = json.loads(cleaned)
    except json.JSONDecodeError as first_error:
        # One conservative cleanup for common quote/whitespace artefacts.
        cleaned = cleaned.replace("\u201c", '"').replace("\u201d", '"')
        cleaned = cleaned.replace("\u2018", "'").replace("\u2019", "'")
        cleaned = re.sub(r",\s*([}\]])", r"\1", cleaned)
        try:
            data = json.loads(cleaned)
        except json.JSONDecodeError:
            raise ValueError(
                f"Ollama returned incomplete or invalid JSON "
                f"(line {first_error.lineno}, column {first_error.colno})."
            ) from first_error

    if not isinstance(data, dict):
        raise ValueError("AI response must be a JSON object.")
    return data


def build_safe_fallback_analysis(reason="The AI response could not be parsed."):
    """Return a safe uncertain result instead of crashing the farmer workflow."""
    return {
        "image_quality": "uncertain",
        "crop_identification": "",
        "visible_symptoms": [],
        "affected_plant_parts": [],
        "possible_matches": [],
        "overall_severity": "uncertain",
        "spread_assessment": "unknown",
        "medicine_necessary": "uncertain",
        "natural_guidance": [
            "Do not spray pesticide based only on this incomplete result.",
            "Take clear photographs of both sides of affected leaves.",
            "Ask a local agriculture officer or KVK expert to inspect the crop."
        ],
        "prevention": [],
        "expert_attention_required": True,
        "limitations": [
            "The image assessment did not return valid structured data.",
            str(reason)[:300]
        ]
    }


# ============================================================
# 11. VALIDATE AI RESULTS
# ============================================================
VALID_SEVERITIES = {
    "low",
    "moderate",
    "high",
    "uncertain"
}
def validate_analysis(data):
    if not isinstance(data.get("possible_matches"), list):
        data["possible_matches"] = []
    # Never show more than 3 probable matches.
    data["possible_matches"] = data["possible_matches"][:3]
    valid_matches = []
    for match in data["possible_matches"]:
        if not isinstance(match, dict):
            continue
        disease_name = match.get("disease_name")
        if not disease_name:
            continue
        try:
            confidence = int(match.get("confidence", 0))
        except (ValueError, TypeError):
            confidence = 0
        confidence = max(0, min(100, confidence))
        severity = normalize_text(
            match.get("severity", "uncertain")
        )
        if severity not in VALID_SEVERITIES:
            severity = "uncertain"
        match["confidence"] = confidence
        match["severity"] = severity
        if not isinstance(match.get("matching_symptoms"), list):
            match["matching_symptoms"] = []
        valid_matches.append(match)
    # Merge duplicate disease names, keep the strongest match, then rank.
    unique_matches = {}
    for match in valid_matches:
        disease_key = normalize_text(match.get("disease_name", ""))
        previous = unique_matches.get(disease_key)
        if previous is None or match.get("confidence", 0) > previous.get("confidence", 0):
            unique_matches[disease_key] = match
    data["possible_matches"] = sorted(
        unique_matches.values(),
        key=lambda item: item.get("confidence", 0),
        reverse=True
    )[:3]
    overall = normalize_text(
        data.get("overall_severity", "uncertain")
    )
    if overall not in VALID_SEVERITIES:
        overall = "uncertain"
    data["overall_severity"] = overall
    decision = normalize_text(
        data.get("medicine_necessary", "uncertain")
    )
    allowed_decisions = {
        "no",
        "consider_after_inspection",
        "urgent_expert_assessment",
        "uncertain"
    }
    if decision not in allowed_decisions:
        decision = "uncertain"
    data["medicine_necessary"] = decision
    # Keep AI-generated pesticide recommendations out of the
    # output. Only our verified registry may provide products.
    data.pop("pesticides", None)
    data.pop("pesticide_recommendations", None)
    data.pop("medicines", None)
    return data
# ============================================================
# 12. SYMPTOM GROUP MATCHING
# ============================================================
def identify_symptom_groups(symptoms):
    """Match common wording variations to reusable symptom groups."""
    text = normalize_text(" ".join(str(item) for item in symptoms))
    keyword_groups = {
        "leaf_spots": ["spot", "spots", "lesion", "lesions", "brown patch", "black patch"],
        "leaf_yellowing": ["yellow", "yellowing", "chlorosis"],
        "leaf_curling": ["curl", "curled", "curling", "twisted"],
        "powdery_growth": ["powder", "powdery", "white coating", "white growth"],
        "leaf_wilting": ["wilt", "wilting", "drooping"],
        "leaf_damage": ["hole", "holes", "eaten", "chewed", "insect damage"],
        "stem_rot": ["stem rot", "stem lesion", "stem discoloration", "collar rot"],
        "fruit_rot": ["fruit rot", "rotting fruit", "fruit lesion"],
        "root_problem": ["root rot", "root discoloration", "poor root development"]
    }
    groups_found = []
    for group, keywords in keyword_groups.items():
        if any(keyword in text for keyword in keywords):
            groups_found.append(group)
    return groups_found
# ============================================================
# 13. SEVERITY AND MEDICINE DECISION
# ============================================================
def make_treatment_decision(analysis):
    severity = analysis.get(
        "overall_severity",
        "uncertain"
    )
    medicine_decision = analysis.get(
        "medicine_necessary",
        "uncertain"
    )
    expert_required = bool(
        analysis.get("expert_attention_required", False)
    )
    if severity == "low":
        return {
            "decision": "medicine_not_recommended_initially",
            "message": (
                "The visible damage appears limited. "
                "Chemical treatment may not be necessary now. "
                "Follow suitable crop-care guidance and monitor "
                "the plant."
            ),
            "chemical_treatment_allowed": False,
            "monitoring_required": True,
            "expert_attention_required": expert_required
        }
    if severity == "moderate":
        return {
            "decision": "inspect_before_chemical_treatment",
            "message": (
                "The symptoms may require attention. "
                "Start with suitable crop-care measures and "
                "obtain confirmation before applying pesticides."
            ),
            "chemical_treatment_allowed": (
                medicine_decision == "consider_after_inspection"
            ),
            "monitoring_required": True,
            "expert_attention_required": expert_required
        }
    if severity == "high":
        return {
            "decision": "urgent_expert_assessment",
            "message": (
                "The visible damage may be serious. "
                "Contact an agricultural expert promptly. "
                "Do not apply an unverified pesticide."
            ),
            "chemical_treatment_allowed": False,
            "monitoring_required": True,
            "expert_attention_required": True
        }
    return {
        "decision": "insufficient_evidence",
        "message": (
            "The available images are not sufficient to "
            "determine severity or whether medicine is needed. "
            "Upload clearer images or seek expert inspection."
        ),
        "chemical_treatment_allowed": False,
        "monitoring_required": True,
        "expert_attention_required": True
    }
# ============================================================
# 14. BUILD NATURAL GUIDANCE
# ============================================================
def build_natural_guidance(analysis):
    symptoms = analysis.get("visible_symptoms", [])
    groups = identify_symptom_groups(symptoms)
    guidance = []
    for group in groups:
        guidance.extend(
            GENERAL_GUIDANCE.get(group, [])
        )
    guidance.extend(
        analysis.get("natural_guidance", [])
    )
    # Remove duplicates while preserving order.
    guidance = list(dict.fromkeys(guidance))
    if not guidance:
        guidance = GENERAL_GUIDANCE["unknown"]
    return {
        "symptom_groups": groups,
        "recommendations": guidance
    }
# ============================================================
# 15. BUILD VERIFIED PESTICIDE RECOMMENDATIONS
# ============================================================
def build_pesticide_recommendations(
    crop_name,
    analysis,
    treatment_decision
):
    if not treatment_decision["chemical_treatment_allowed"]:
        return {
            "status": "not_recommended_at_this_stage",
            "message": (
                "Chemical treatment is not recommended based "
                "on the current severity decision."
            ),
            "products": []
        }
    all_products = []
    unavailable_diseases = []
    for match in analysis.get("possible_matches", []):
        disease_name = match.get("disease_name", "")
        if not disease_name:
            continue
        treatment = get_verified_treatments(
            crop_name,
            disease_name
        )
        if treatment["status"] == "verified_information_available":
            for product in treatment["products"]:
                all_products.append({
                    "disease": disease_name,
                    **product
                })
        else:
            unavailable_diseases.append(disease_name)
    if not all_products:
        return {
            "status": "verification_required",
            "message": (
                "No verified pesticide recommendation is "
                "currently available for the suspected disease "
                "in this crop. Do not use a pesticide based only "
                "on visual similarity."
            ),
            "products": [],
            "diseases_without_verified_treatment":
                unavailable_diseases
        }
    return {
        "status": "verified_information_available",
        "message": (
            "The following products have entries in the "
            "crop-specific verified treatment database. "
            "Always follow the current product label."
        ),
        "products": all_products
    }
# ============================================================
# 16. SHORT FARMER-FRIENDLY REPORT
# ============================================================

def build_farmer_friendly_response(result):
    """Build a short report suitable for a farmer-facing screen."""

    analysis = result.get("disease_analysis", {})
    decision = result.get("treatment_decision", {})
    natural = result.get("natural_guidance", {})
    pesticides = result.get("pesticide_recommendations", {})
    matches = analysis.get("possible_matches", [])
    database_result = result.get("disease_database_result", {})

    # Step 1: Identify the AI's most likely suggestion.
    if matches:
        best = matches[0]
        disease = best.get("disease_name", "Possible disease")
        confidence = best.get("confidence", 0)

        probable = (
            f"AI image analysis suggests {disease} "
            f"({confidence}% model score). "
            "This is a preliminary possibility, not a confirmed diagnosis."
        )
    else:
        probable = (
            "No disease could be identified confidently from this image. "
            "Please upload a clearer photo or seek local expert inspection."
        )

    # Step 2: Check crop-specific database status.
    if isinstance(database_result, dict):

        verified_matches = database_result.get(
            "verified_profile_matches", []
        )

        unverified_matches = database_result.get(
            "unverified_ai_matches", []
        )

        if verified_matches:
            database_status = (
                f"crop_linked_profile_found: "
                f"{len(verified_matches)} matching profile(s)"
            )
        elif unverified_matches:
            database_status = "ai_match_not_found_in_crop_database"
        else:
            database_status = "no_crop_database_match"

    else:
        database_status = "database_check_unavailable"

    # Step 3: Pesticide recommendation.
    products = pesticides.get("products", [])

    if products:
        product = products[0]
        product_name = product.get(
            "product_name", "Verified product"
        )
        dose = product.get("dose")

        medicine = (
            f"{product_name}. {dose}"
            if dose
            else f"{product_name}; follow its current crop-specific label."
        )
    else:
        medicine = (
            "No verified crop-specific pesticide suggestion is available; "
            "do not spray an unverified product."
        )

    # Step 4: Natural guidance.
    natural_items = natural.get("recommendations", [])

    natural_text = (
        " ".join(natural_items[:2])
        if natural_items
        else "Maintain field hygiene and monitor the plant."
    )

    # Step 5: Farmer suggestion.
    decision_name = decision.get("decision")

    if decision_name == "medicine_not_recommended_initially":
        suggestion = (
            "Medicine is not needed initially; monitor the crop "
            "and check whether symptoms spread."
        )

    elif decision_name == "urgent_expert_assessment":
        suggestion = (
            "Get prompt advice from an agricultural expert; "
            "avoid unverified spraying."
        )

    elif decision_name == "inspect_before_chemical_treatment":
        suggestion = (
            "Inspect affected plants and confirm the disease "
            "before considering chemical treatment."
        )

    else:
        suggestion = (
            "The result is uncertain; upload clearer images "
            "or ask an agricultural expert to inspect the crop."
        )

    # Step 6: Final farmer report.
    probable_diseases = []
    for m in matches[:3]:
        probable_diseases.append({
            "disease_name": m.get("disease_name", "Unknown"),
            "cause_type": m.get("cause_type", "unknown"),
            "confidence": m.get("confidence", 0),
            "visible_symptoms": m.get("matching_symptoms") or analysis.get("visible_symptoms", []),
            "explanation": (
                f"{m.get('reason') or 'Visible signs appear consistent with this condition.'} "
                "This is a visual possibility only and cannot confirm the diagnosis without lab/expert check."
            ),
            "recommended_next_action": (
                m.get("alternative_explanation")
                or "Inspect nearby plants and confirm with a local KVK or agricultural officer before chemical spraying."
            ),
        })

    return {
        "crop": result.get(
            "crop_information", {}
        ).get("crop", "Unknown"),

        "image_quality": analysis.get("image_quality", "unknown"),

        "visible_symptoms": analysis.get("visible_symptoms", []),

        "severity": analysis.get(
            "overall_severity", "uncertain"
        ),

        "probable_disease": probable,

        "probable_diseases": probable_diseases,

        "database_check": database_status,

        "medicine_suggestion": medicine,

        "chemical_management": {
            "status": pesticides.get("status", "not_available"),
            "message": pesticides.get("message", medicine),
            "products": products,
        },

        "natural_method": natural_text,

        "natural_management": natural_items,

        "farmer_suggestion": suggestion,

        "note": (
            "Preliminary image-based assessment, "
            "not a confirmed diagnosis."
        )
    }

# ============================================================
# 17. MAIN DISEASE DETECTION FUNCTION
# ============================================================

def run_crop_disease_agent(
    crop_name,
    image_paths,
    symptoms=None,
    crop_age=None,
    crop_stage=None,
    affected_area=None,
    spread=None
):
    """
    Main Agent 3 function using Gemini Vision (with Ollama Vision fallback).

    Inputs:
        crop_name: Farmer's crop name
        image_paths: One to three image paths
        symptoms: Optional farmer-observed symptoms
        crop_age: Optional crop age
        crop_stage: Optional crop stage
        affected_area: Optional affected area
        spread: Optional spread information

    Returns:
        Disease analysis, severity decision,
        natural guidance and verified treatments.
    """

    if not crop_name or not str(crop_name).strip():
        raise ValueError("Crop name is required.")

    raw_crop = str(crop_name).strip()
    crop_recognition = recognize_crop_name(raw_crop)

    if crop_recognition.get("success"):
        crop_name = crop_recognition["recognized_crop"]
        crop_info = get_crop_information(crop_name)
        crop_info["recognition"] = crop_recognition
    elif crop_recognition.get("status") == "crop_confirmation_required":
        return {
            "success": False,
            "status": "crop_confirmation_required",
            "crop_recognition": crop_recognition,
        }
    else:
        # Allow "Other" or uncatalogued crops to still be visually inspected
        crop_name = raw_crop
        crop_info = {
            "crop": raw_crop,
            "category": "other",
            "crop_found_in_catalogue": False,
            "recognition": crop_recognition,
        }

    # Step 1: Validate images.
    paths = normalize_image_paths(image_paths)

    if not paths:
        return {
            "success": False,
            "status": "image_required",
            "message": (
                "Please upload at least one crop image "
                "for disease analysis."
            )
        }

    # Step 2: Build disease analysis prompt.
    prompt = build_disease_prompt(
        crop_name=crop_name,
        crop_category=crop_info["category"],
        symptoms=symptoms,
        crop_age=crop_age,
        crop_stage=crop_stage,
        affected_area=affected_area,
        spread=spread
    )

    # Step 3: Run vision model (Gemini primary, Ollama Vision fallback).
    raw_response, model_used = call_vision_model(prompt, paths)

    # Step 4: Parse response.
    # Retry once if model returns malformed JSON.
    try:
        analysis = parse_ai_json(raw_response)

    except ValueError as first_parse_error:

        retry_prompt = (
            prompt
            + "\nIMPORTANT RETRY: Return one compact, complete "
            "JSON object only. Do not include Markdown, comments, "
            "or text outside JSON. Use at most two possible_matches "
            "and short phrases. If uncertain, use an empty "
            "possible_matches list and "
            "overall_severity='uncertain'."
        )

        try:
            retry_response, model_used = call_vision_model(retry_prompt, paths)
            analysis = parse_ai_json(retry_response)

        except Exception as retry_error:

            analysis = build_safe_fallback_analysis(
                f"First response: {first_parse_error}; "
                f"retry: {retry_error}"
            )

    # Step 5: Validate AI response.
    analysis = validate_analysis(analysis)

    # Match AI disease predictions with crop disease database.
    disease_database_result = match_ai_disease_results(
        crop_name,
        analysis.get("possible_matches", [])
    )

    symptom_inputs = list(analysis.get("visible_symptoms", []))
    if symptoms:
        symptom_inputs.append(symptoms)
    symptom_database_result = get_symptom_guidance(symptom_inputs)

    # Step 6: Make severity decision.
    treatment_decision = make_treatment_decision(analysis)

    # Step 7: Natural guidance.
    natural_guidance = build_natural_guidance(analysis)

    # Step 8: Crop-specific pesticide lookup (strictly disabled if not in catalogue).
    if crop_info.get("crop_found_in_catalogue"):
        pesticide_recommendations = build_pesticide_recommendations(
            crop_name,
            analysis,
            treatment_decision
        )
    else:
        pesticide_recommendations = {
            "status": "not_available",
            "message": (
                "No verified chemical recommendation is available for this crop entry. "
                "Consult a local agricultural officer or KVK before applying any pesticide."
            ),
            "products": [],
        }

    # Step 9: Build complete result.
    result = {
        "success": True,
        "status": "analysis_completed",
        "agent": "AgriWise Crop Disease Agent",
        "model_used": model_used,
        "timestamp": datetime.now().isoformat(
            timespec="seconds"
        ),
        "crop_information": crop_info,
        "images_analysed": len(paths),
        "farmer_symptoms": symptoms,
        "disease_analysis": analysis,
        "treatment_decision": treatment_decision,
        "natural_guidance": natural_guidance,
        "pesticide_recommendations":
            pesticide_recommendations,
        "important_warning": (
            "This is a preliminary image-based assessment, "
            "not a confirmed laboratory diagnosis. Similar "
            "symptoms can have different causes. Confirm serious "
            "or uncertain cases with a qualified agricultural "
            "expert. Use pesticides only when their current "
            "label permits the specific crop and target."
        ),
        "disease_database_result": disease_database_result,
        "symptom_database_result": symptom_database_result,
    }

    # Step 10: Farmer-friendly report.
    result["farmer_report"] = (
        build_farmer_friendly_response(result)
    )

    return result

# ============================================================
# 18. SIMPLE TEST FUNCTION
# ============================================================
def test_crop_disease_agent():
    print("\n========== AGRIWISE AGENT 3 ==========\n")
    crop_name = input(
        "Enter crop name (example: Tomato): "
    ).strip()
    print(
        "\nEnter image paths separated by commas."
    )
    print(
        "You can provide 1 to 3 images."
    )
    raw_paths = input(
        "Image paths: "
    ).strip()
    image_paths = [
        path.strip().strip('"')
        for path in raw_paths.split(",")
        if path.strip()
    ]
    crop_age = input(
        "Crop age (optional): "
    ).strip() or None
    crop_stage = input(
        "Crop growth stage (optional): "
    ).strip() or None
    affected_area = input(
        "Affected area (optional): "
    ).strip() or None
    spread = input(
        "Is the disease spreading? (optional): "
    ).strip() or None
    try:
        result = run_crop_disease_agent(
            crop_name=crop_name,
            image_paths=image_paths,
            crop_age=crop_age,
            crop_stage=crop_stage,
            affected_area=affected_area,
            spread=spread
        )
        if result.get("success"):
            print("\n========== AGRIWISE FARMER REPORT ==========\n")
            print(json.dumps(result.get("farmer_report", {}), indent=2, ensure_ascii=False))
            print("\\n========== DATABASE CHECK ==========")
            print(json.dumps(result.get("disease_database_result", {}), indent=2, ensure_ascii=False))
            print("\\n========== SYMPTOM GUIDANCE ==========")
            print(json.dumps(result.get("symptom_database_result", {}), indent=2, ensure_ascii=False))
        else:
            print(json.dumps(result, indent=2, ensure_ascii=False))
    except Exception as error:
        print("\nERROR:")
        print(str(error))
if __name__ == "__main__":
    test_crop_disease_agent()
