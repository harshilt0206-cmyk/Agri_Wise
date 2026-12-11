"""
AGRIWISE - ALL-CATEGORY CROP DISEASE KNOWLEDGE DATABASE

Uses the existing crop_data.py catalogue.
Supports all crop categories without duplicating crop names.

IMPORTANT:
- This is a structured knowledge base and matching layer, not a trained
  diagnostic model.
- Symptom patterns are not confirmed diagnoses.
- Pesticide registry starts empty intentionally. Add products only after
  verifying current Indian registration/label and crop-target use.
- A disease profile must be linked to a crop only after crop-specific
  source verification.
"""

from __future__ import annotations

import re
from difflib import get_close_matches
from typing import Any, Dict, List, Optional


# ---------------------------------------------------------------------
# 1. LOAD THE EXISTING CROP CATALOGUE
# ---------------------------------------------------------------------

try:
    from crop_data import CROP_DATABASE
except ImportError:
    CROP_DATABASE = {}


def normalize_name(value: Any) -> str:
    """Normalize crop/disease names for matching."""
    value = str(value or "").lower().strip()
    value = re.sub(r"[_\-]+", " ", value)
    value = re.sub(r"\s+", " ", value)
    return value


def get_all_crops() -> Dict[str, str]:
    """
    Return unique crop names mapped to their first catalogue category.
    Example: {"tomato": "vegetables", ...}
    """
    result: Dict[str, str] = {}

    for category, crop_names in CROP_DATABASE.items():
        for crop in crop_names:
            key = normalize_name(crop)
            if key and key not in result:
                result[key] = category

    return result


CROP_INDEX = get_all_crops()


def get_crop_count() -> int:
    return len(CROP_INDEX)


def recognize_crop(crop_name: str) -> Dict[str, Any]:
    """Exact/fuzzy recognition against the existing crop catalogue."""
    original = str(crop_name or "").strip()
    key = normalize_name(original)

    if not key:
        return {
            "success": False,
            "status": "empty_crop_name",
            "message": "Enter a crop name."
        }

    if key in CROP_INDEX:
        return {
            "success": True,
            "status": "exact_match",
            "input": original,
            "crop": key,
            "category": CROP_INDEX[key]
        }

    candidates = list(CROP_INDEX.keys())
    matches = get_close_matches(key, candidates, n=3, cutoff=0.80)

    if len(matches) == 1:
        match = matches[0]
        return {
            "success": True,
            "status": "fuzzy_match_needs_confirmation",
            "input": original,
            "crop": match,
            "category": CROP_INDEX[match],
            "suggestions": matches,
            "confirmation_required": True
        }

    return {
        "success": False,
        "status": "crop_not_recognized",
        "input": original,
        "suggestions": matches,
        "message": "Please check the crop name or select a suggestion."
    }


# ---------------------------------------------------------------------
# 2. COMMON VISIBLE SYMPTOM GROUPS
# These group observations only. They are not disease diagnoses.
# ---------------------------------------------------------------------

SYMPTOM_GROUPS = {
    "leaf_spots": {
        "plant_parts": ["leaf"],
        "keywords": [
            "leaf spot", "leaf spots", "brown spot", "black spot",
            "circular spot", "lesion", "lesions", "necrotic spot"
        ],
        "possible_cause_groups": [
            "fungal", "bacterial", "abiotic", "pest_damage"
        ],
        "caution": (
            "Leaf spots can have fungal, bacterial, pest-related or "
            "environmental causes. Image appearance alone may not separate them."
        )
    },
    "leaf_yellowing": {
        "plant_parts": ["leaf"],
        "keywords": [
            "yellow leaf", "yellow leaves", "yellowing", "chlorosis",
            "yellow patch", "interveinal yellowing"
        ],
        "possible_cause_groups": [
            "nutrient", "water_stress", "root_problem", "viral", "other"
        ],
        "caution": (
            "Yellowing is a symptom, not a disease diagnosis. Check crop stage, "
            "soil, irrigation, roots and pest signs."
        )
    },
    "leaf_curling": {
        "plant_parts": ["leaf", "shoot"],
        "keywords": [
            "leaf curl", "leaf curling", "curled leaf", "twisted leaf",
            "distorted leaf", "cupped leaf"
        ],
        "possible_cause_groups": [
            "viral", "pest", "herbicide_or_chemical", "environmental"
        ],
        "caution": (
            "Leaf curling may result from viruses, insects, chemical injury "
            "or environmental stress."
        )
    },
    "powdery_growth": {
        "plant_parts": ["leaf", "stem", "fruit"],
        "keywords": [
            "powdery growth", "white powder", "powdery coating",
            "white fungal growth"
        ],
        "possible_cause_groups": ["fungal", "other"],
        "caution": (
            "Confirm the appearance and crop before selecting a disease profile."
        )
    },
    "wilting": {
        "plant_parts": ["leaf", "stem"],
        "keywords": [
            "wilt", "wilting", "drooping", "collapsed plant",
            "loss of turgor"
        ],
        "possible_cause_groups": [
            "water_stress", "root_disease", "vascular_disease", "other"
        ],
        "caution": (
            "Wilting can be caused by drought, waterlogging, root damage "
            "or vascular disease. A leaf photo alone is insufficient."
        )
    },
    "leaf_chewing_or_holes": {
        "plant_parts": ["leaf"],
        "keywords": [
            "holes in leaves", "chewed leaves", "eaten leaf edges",
            "skeletonized leaf", "feeding damage"
        ],
        "possible_cause_groups": ["insect", "other_pest", "mechanical"],
        "caution": (
            "Inspect both leaf surfaces and nearby plants for insects, larvae "
            "or eggs before deciding on control."
        )
    },
    "stem_lesion_or_rot": {
        "plant_parts": ["stem", "collar"],
        "keywords": [
            "stem rot", "stem lesion", "dark stem", "collar rot",
            "stem canker", "stem discoloration"
        ],
        "possible_cause_groups": ["fungal", "bacterial", "physical", "other"],
        "caution": (
            "Stem damage may require close inspection. Do not infer the cause "
            "from a distant plant photograph."
        )
    },
    "fruit_or_pod_rot": {
        "plant_parts": ["fruit", "pod"],
        "keywords": [
            "fruit rot", "pod rot", "rotting fruit", "sunken fruit",
            "fruit lesion", "fruit decay"
        ],
        "possible_cause_groups": ["fungal", "bacterial", "physical", "other"],
        "caution": (
            "Fruit or pod symptoms need crop- and stage-specific identification."
        )
    },
    "root_symptoms": {
        "plant_parts": ["root"],
        "keywords": [
            "root rot", "brown roots", "black roots", "root decay",
            "poor root development"
        ],
        "possible_cause_groups": ["fungal", "oomycete", "waterlogging", "other"],
        "caution": (
            "Root diseases cannot be reliably diagnosed from leaf images alone. "
            "Request a root photograph or field inspection."
        )
    },
    "mosaic_or_mottling": {
        "plant_parts": ["leaf"],
        "keywords": [
            "mosaic", "mottling", "light and dark green patches",
            "vein clearing", "mosaic pattern"
        ],
        "possible_cause_groups": ["viral", "nutrient", "other"],
        "caution": (
            "Mosaic-like patterns can have multiple causes. Virus confirmation "
            "may require expert or laboratory assessment."
        )
    },
    "rust_like_pustules": {
        "plant_parts": ["leaf", "stem"],
        "keywords": [
            "rust", "rust pustules", "orange pustules", "brown pustules",
            "powdery pustules"
        ],
        "possible_cause_groups": ["fungal", "other"],
        "caution": (
            "Check the underside of leaves and confirm the crop-specific rust."
        )
    },
    "blight_or_browning": {
        "plant_parts": ["leaf", "stem", "shoot"],
        "keywords": [
            "blight", "leaf blight", "shoot blight", "rapid browning",
            "drying leaves"
        ],
        "possible_cause_groups": ["fungal", "bacterial", "abiotic", "other"],
        "caution": (
            "Blight is a broad symptom description. Identify the causal problem "
            "before choosing a treatment."
        )
    }
}


def identify_symptom_groups(symptoms: List[str]) -> List[str]:
    """Map AI-visible symptom descriptions to broad symptom groups."""
    text = normalize_name(" ".join(str(x) for x in (symptoms or [])))
    found = []

    for group_name, profile in SYMPTOM_GROUPS.items():
        if any(normalize_name(k) in text for k in profile["keywords"]):
            found.append(group_name)

    return found


# ---------------------------------------------------------------------
# 3. GENERAL CULTURAL / NON-CHEMICAL GUIDANCE
# General suggestions only; agent must check crop relevance.
# ---------------------------------------------------------------------

GENERAL_CULTURAL_GUIDANCE = {
    "leaf_spots": [
        "Inspect nearby plants and monitor whether new spots appear.",
        "Avoid unnecessary leaf wetness and maintain suitable airflow.",
        "Remove badly affected leaves only when appropriate for the crop."
    ],
    "leaf_yellowing": [
        "Check irrigation, drainage and the age of affected leaves.",
        "Do not apply fertilizer until the likely cause is understood.",
        "Inspect roots and both sides of leaves for additional clues."
    ],
    "leaf_curling": [
        "Inspect young leaves and their undersides for insects.",
        "Check whether new growth is also becoming distorted.",
        "Avoid unnecessary pesticide or fertilizer application."
    ],
    "powdery_growth": [
        "Inspect nearby plants for similar powdery growth.",
        "Maintain suitable spacing and airflow where practical.",
        "Avoid excess fertilizer and follow crop-specific advice."
    ],
    "wilting": [
        "Check soil moisture before irrigating.",
        "Check for waterlogging and inspect the stem base.",
        "Seek field inspection if plants remain wilted after correcting water stress."
    ],
    "leaf_chewing_or_holes": [
        "Inspect both sides of leaves for eggs, larvae and insects.",
        "Monitor fresh damage and identify the pest before control.",
        "Use physical removal only when practical and safe."
    ],
    "stem_lesion_or_rot": [
        "Inspect the stem base and surrounding soil closely.",
        "Avoid injuring stems during field operations.",
        "Check drainage and seek expert advice for severe stem damage."
    ],
    "fruit_or_pod_rot": [
        "Remove rotting fruits or pods where appropriate.",
        "Avoid leaving infected plant material in the field.",
        "Handle healthy produce carefully and monitor spread."
    ],
    "root_symptoms": [
        "Check drainage and avoid unnecessary irrigation.",
        "Inspect roots from an affected plant if practical.",
        "Obtain field or laboratory confirmation before treatment."
    ],
    "mosaic_or_mottling": [
        "Inspect nearby plants for similar patterns.",
        "Check for insect vectors and seek crop-specific advice.",
        "Do not assume a virus from leaf colour alone."
    ],
    "rust_like_pustules": [
        "Inspect both sides of leaves for characteristic pustules.",
        "Monitor spread to nearby plants.",
        "Use crop-specific disease guidance after confirming the rust."
    ],
    "blight_or_browning": [
        "Inspect the affected plant parts and monitor the rate of spread.",
        "Remove severely affected material only when recommended.",
        "Seek confirmation before selecting a chemical treatment."
    ]
}


# ---------------------------------------------------------------------
# 4. DISEASE PROFILE REGISTRY
#
# Profiles below are examples for structuring and testing.
# They are NOT automatically attached to every crop.
# Add crop links only after confirming the disease occurs on that crop.
# ---------------------------------------------------------------------

DISEASE_PROFILES = {
    "tomato_early_blight": {
        "disease_name": "Early blight",
        "canonical_key": "early blight",
        "cause": "fungal",
        "typical_plant_parts": ["leaf", "stem", "fruit"],
        "symptoms": [
            "brown leaf spots",
            "concentric target-like rings",
            "yellowing around older leaf lesions"
        ],
        "similar_diseases": [
            "septoria leaf spot",
            "late blight",
            "other leaf spots"
        ],
        "natural_management": [
            "Remove severely affected lower leaves where appropriate.",
            "Maintain suitable spacing and airflow.",
            "Avoid unnecessary overhead irrigation and field debris buildup."
        ],
        "source_status": "reference_required_before_deployment",
        "sources": [
            "PlantVillage dataset can support image-class examples; "
            "use a crop-specific extension source to verify diagnosis and management."
        ]
    },
    "tomato_late_blight": {
        "disease_name": "Late blight",
        "canonical_key": "late blight",
        "cause": "oomycete",
        "typical_plant_parts": ["leaf", "stem", "fruit"],
        "symptoms": [
            "water-soaked appearing lesions",
            "rapidly expanding dark lesions",
            "fruit lesions"
        ],
        "similar_diseases": [
            "early blight",
            "other leaf blights"
        ],
        "natural_management": [
            "Seek prompt confirmation if symptoms spread rapidly.",
            "Avoid prolonged leaf wetness where practical.",
            "Remove infected material only according to local crop advice."
        ],
        "source_status": "reference_required_before_deployment",
        "sources": [
            "PlantVillage dataset can support image-class examples; "
            "use a crop-specific extension source to verify diagnosis and management."
        ]
    },
    "tomato_septoria_leaf_spot": {
        "disease_name": "Septoria leaf spot",
        "canonical_key": "septoria leaf spot",
        "cause": "fungal",
        "typical_plant_parts": ["leaf"],
        "symptoms": [
            "small circular leaf spots",
            "dark margins",
            "paler centres"
        ],
        "similar_diseases": [
            "early blight",
            "other fungal leaf spots"
        ],
        "natural_management": [
            "Remove badly affected leaves when appropriate.",
            "Reduce splash dispersal and maintain field sanitation.",
            "Monitor nearby plants for new symptoms."
        ],
        "source_status": "reference_required_before_deployment",
        "sources": [
            "PlantVillage dataset can support image-class examples; "
            "use a crop-specific extension source to verify diagnosis and management."
        ]
    }
}


# ---------------------------------------------------------------------
# 5. CROP-DISEASE LINK REGISTRY
#
# A disease profile is usable for a crop only when that exact link
# has been reviewed. This prevents unsafe cross-crop disease transfer.
# ---------------------------------------------------------------------

CROP_DISEASE_LINKS = {
    "tomato": {
        "profiles": [
            "tomato_early_blight",
            "tomato_late_blight",
            "tomato_septoria_leaf_spot"
        ],
        "verification_status": "starter_examples_pending_source_review",
        "category": "vegetables"
    }
}


# ---------------------------------------------------------------------
# 6. VERIFIED PESTICIDE REGISTRY
#
# EMPTY BY DESIGN. Populate only after verifying current official
# registration/label for exact crop + target + formulation.
# ---------------------------------------------------------------------

VERIFIED_PESTICIDES = {
    # Example structure only - NOT a pesticide recommendation:
    #
    # "tomato": {
    #     "early blight": [
    #         {
    #             "product_name": "Verified product name",
    #             "active_ingredient": "Verified active ingredient",
    #             "formulation": "As printed on current label",
    #             "dose": "Exact label dose",
    #             "dose_unit": "Exact label unit",
    #             "application_method": "Exact label method",
    #             "pre_harvest_interval": "Exact label interval",
    #             "safety_precautions": ["As stated on label"],
    #             "source_name": "Official label / authority",
    #             "source_url": "https://...",
    #             "verified_date": "YYYY-MM-DD",
    #             "verified_by": "Reviewer name/role"
    #         }
    #     ]
    # }
}


# ---------------------------------------------------------------------
# 7. LOOKUP FUNCTIONS
# ---------------------------------------------------------------------

def get_crop_category(crop_name: str) -> Optional[str]:
    return CROP_INDEX.get(normalize_name(crop_name))


def get_crop_disease_profiles(crop_name: str) -> List[Dict[str, Any]]:
    """Return only disease profiles explicitly linked to this crop."""
    crop_key = normalize_name(crop_name)
    link = CROP_DISEASE_LINKS.get(crop_key)

    if not link:
        return []

    results = []
    for profile_id in link.get("profiles", []):
        profile = DISEASE_PROFILES.get(profile_id)
        if profile:
            results.append(profile)

    return results


def get_disease_profile(crop_name: str, disease_name: str) -> Optional[Dict[str, Any]]:
    """Exact crop + disease lookup; no cross-crop fallback."""
    disease_key = normalize_name(disease_name)

    for profile in get_crop_disease_profiles(crop_name):
        if normalize_name(profile.get("canonical_key")) == disease_key:
            return profile

        if normalize_name(profile.get("disease_name")) == disease_key:
            return profile

    return None


def get_similar_diseases(crop_name: str, disease_name: str) -> List[str]:
    profile = get_disease_profile(crop_name, disease_name)
    if not profile:
        return []
    return profile.get("similar_diseases", [])[:3]


def get_natural_management(crop_name: str, disease_name: str) -> List[str]:
    profile = get_disease_profile(crop_name, disease_name)
    if not profile:
        return []
    return profile.get("natural_management", [])[:3]


def get_verified_pesticides(crop_name: str, disease_name: str) -> Dict[str, Any]:
    """Return verified products only for the exact crop-disease pair."""
    crop_key = normalize_name(crop_name)
    disease_key = normalize_name(disease_name)

    crop_products = VERIFIED_PESTICIDES.get(crop_key, {})
    products = crop_products.get(disease_key, [])

    if not products:
        return {
            "status": "not_available",
            "products": [],
            "message": (
                "No verified pesticide entry is available for this exact "
                "crop and disease. Do not substitute a product approved "
                "for another crop."
            )
        }

    return {
        "status": "verified_entry_available",
        "products": products,
        "message": "Check the current product label before use."
    }


# ---------------------------------------------------------------------
# 8. SYMPTOM-BASED GUIDANCE
# ---------------------------------------------------------------------

def get_symptom_guidance(symptoms: List[str]) -> Dict[str, Any]:
    groups = identify_symptom_groups(symptoms or [])

    guidance = []
    cautions = []

    for group in groups:
        profile = SYMPTOM_GROUPS[group]
        cautions.append(profile["caution"])
        guidance.extend(GENERAL_CULTURAL_GUIDANCE.get(group, []))

    # Preserve order and remove duplicates.
    guidance = list(dict.fromkeys(guidance))[:4]
    cautions = list(dict.fromkeys(cautions))[:3]

    if not groups:
        guidance = [
            "Upload a clear photograph showing the affected plant part.",
            "Avoid unnecessary pesticide use until the cause is understood."
        ]
        cautions = [
            "Visible symptoms are insufficient for a reliable disease match."
        ]

    return {
        "symptom_groups": groups,
        "general_guidance": guidance,
        "diagnostic_cautions": cautions
    }


# ---------------------------------------------------------------------
# 9. COMBINE AI MATCHES WITH THE KNOWLEDGE BASE
# ---------------------------------------------------------------------

def match_ai_disease_results(
    crop_name: str,
    ai_matches: List[Dict[str, Any]]
) -> Dict[str, Any]:
    """
    Validate AI-proposed disease names against crop-specific profiles.
    Unknown profiles remain unverified; they are not treated as confirmed.
    """
    accepted = []
    unverified = []

    for match in (ai_matches or [])[:3]:
        disease_name = str(match.get("disease_name", "")).strip()

        if not disease_name:
            continue

        profile = get_disease_profile(crop_name, disease_name)

        if profile:
            accepted.append({
                "ai_match": match,
                "knowledge_profile": profile,
                "knowledge_status": "crop_linked_profile_found"
            })
        else:
            unverified.append({
                "disease_name": disease_name,
                "confidence": match.get("confidence", 0),
                "status": "not_verified_in_crop_database"
            })

    accepted.sort(
        key=lambda item: item["ai_match"].get("confidence", 0),
        reverse=True
    )

    return {
        "crop": normalize_name(crop_name),
        "verified_profile_matches": accepted,
        "unverified_ai_matches": unverified,
        "message": (
            "An AI image match is not a confirmed diagnosis. "
            "Only crop-linked profiles are treated as database matches."
        )
    }


# ---------------------------------------------------------------------
# 10. SHORT FARMER REPORT BUILDER
# ---------------------------------------------------------------------

def build_short_disease_report(
    crop_name: str,
    ai_analysis: Dict[str, Any]
) -> Dict[str, Any]:
    """
    Produces concise farmer-facing content.
    Keep each section to approximately 1-2 sentences.
    """
    matches = ai_analysis.get("possible_matches", []) or []
    severity = normalize_name(ai_analysis.get("overall_severity", "uncertain"))
    symptoms = ai_analysis.get("visible_symptoms", []) or []

    disease_match = match_ai_disease_results(crop_name, matches)
    symptom_info = get_symptom_guidance(symptoms)

    if matches:
        best = sorted(
            matches,
            key=lambda x: x.get("confidence", 0),
            reverse=True
        )[0]
        disease_text = (
            f"Possible {best.get('disease_name', 'plant health issue')}. "
            f"Visible signs: {', '.join(symptoms[:2]) or 'needs closer inspection'}."
        )
    else:
        disease_text = (
            "The disease could not be identified confidently. "
            "Please provide a clearer image of the affected plant part."
        )

    # Treatment is only shown if a verified exact crop-disease entry exists.
    pesticide_text = (
        "No verified pesticide recommendation is available for this "
        "crop-disease combination. Do not use a product intended for another crop."
    )

    if matches:
        best_name = matches[0].get("disease_name", "")
        pesticide_result = get_verified_pesticides(crop_name, best_name)
        if pesticide_result["status"] == "verified_entry_available":
            product = pesticide_result["products"][0]
            pesticide_text = (
                f"{product.get('product_name', 'Verified product')} — "
                f"{product.get('dose', 'Follow the current product label')}. "
                "Follow label precautions and harvest waiting period."
            )

    natural_items = []
    if matches:
        best_name = matches[0].get("disease_name", "")
        natural_items = get_natural_management(crop_name, best_name)

    if not natural_items:
        natural_items = symptom_info["general_guidance"]

    natural_text = " ".join(natural_items[:2]) or (
        "Monitor the plant and avoid unnecessary chemical application."
    )

    if severity == "low":
        suggestion = (
            "Medicine may not be needed at this stage. "
            "Monitor the affected plants and check for new symptoms."
        )
    elif severity == "moderate":
        suggestion = (
            "Inspect nearby plants and confirm the cause before spraying. "
            "Seek local agricultural advice if symptoms increase."
        )
    elif severity == "high":
        suggestion = (
            "Seek prompt advice from an agricultural expert. "
            "Do not delay assessment or apply an unverified pesticide."
        )
    else:
        suggestion = (
            "Severity is uncertain. Upload clearer images or request a field inspection "
            "before deciding on treatment."
        )

    return {
        "crop": crop_name,
        "severity": severity,
        "probable_disease": disease_text,
        "medicine_suggestion": pesticide_text,
        "natural_method": natural_text,
        "farmer_suggestion": suggestion,
        "database_match_status": (
            "crop_profile_found"
            if disease_match["verified_profile_matches"]
            else "profile_not_verified_for_crop"
        ),
        "disclaimer": (
            "Preliminary image assessment only. Confirm uncertain cases with "
            "a qualified agricultural expert."
        )
    }


# ---------------------------------------------------------------------
# 11. DATABASE STATUS / QUICK TEST
# ---------------------------------------------------------------------

def get_database_status() -> Dict[str, Any]:
    category_counts = {
        category: len(crops)
        for category, crops in CROP_DATABASE.items()
    }

    return {
        "categories_loaded": len(CROP_DATABASE),
        "category_crop_counts": category_counts,
        "unique_crop_names": get_crop_count(),
        "disease_profiles": len(DISEASE_PROFILES),
        "crop_disease_links": len(CROP_DISEASE_LINKS),
        "verified_pesticide_crop_entries": len(VERIFIED_PESTICIDES),
        "note": (
            "Most crop-disease links and all pesticide entries still require "
            "crop-specific source verification."
        )
    }


if __name__ == "__main__":
    import json

    print("\n========== AGRIWISE DISEASE DATABASE ==========\n")
    print(json.dumps(get_database_status(), indent=4))

    print("\nTomato disease profiles:")
    print(json.dumps(
        [p["disease_name"] for p in get_crop_disease_profiles("tomato")],
        indent=4
    ))

    print("\nTomato early blight pesticide lookup:")
    print(json.dumps(
        get_verified_pesticides("tomato", "early blight"),
        indent=4
    ))
