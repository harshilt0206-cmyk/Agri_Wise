
"""
AGRIWISE - SMART CROP PLANNER
Multi-category crop recommendations and mixed-crop planning.

Uses existing:
    crop_data.py
    crop_profiles.py

Does not modify either database.
"""

from crop_data import CROP_DATABASE
from crop_profiles import CROP_PROFILES


# ============================================================
# 1. BASIC HELPER FUNCTIONS
# ============================================================

def normalize(value):
    if value is None:
        return ""
    return str(value).strip().lower()


def get_number(value):
    try:
        return float(value)
    except (TypeError, ValueError):
        return None


def get_cost_range(profile):
    """
    Read crop cost from different existing profile formats.

    Supports:
    1. cost_per_acre -> total_cost -> low/high
    2. cost_per_acre -> low/high
    3. establishment_cost_per_acre -> low/high

    Important: total_cost is checked before direct low/high
    because some profiles store individual expense values
    at the top level.
    """

    cost = profile.get("cost_per_acre")

    if isinstance(cost, dict):

        # Format 1: Nested total cost
        total_cost = cost.get("total_cost")

        if isinstance(total_cost, dict):
            low = get_number(total_cost.get("low"))
            high = get_number(total_cost.get("high"))

            if low is not None and high is not None:
                return low, high

        # Format 2: Direct total cost
        low = get_number(cost.get("low"))
        high = get_number(cost.get("high"))

        if low is not None and high is not None:
            return low, high

    # Format 3: Perennial establishment cost
    establishment = profile.get("establishment_cost_per_acre")

    if isinstance(establishment, dict):
        low = get_number(establishment.get("low"))
        high = get_number(establishment.get("high"))

        if low is not None and high is not None:
            return low, high

    return None, None


def get_duration_range(profile):
    """Return (min_days, max_days) from scalar or [min, max] duration_days."""
    raw = profile.get("duration_days")
    if isinstance(raw, (list, tuple)) and raw:
        nums = [get_number(x) for x in raw if get_number(x) is not None]
        if nums:
            return min(nums), max(nums)
    val = get_number(raw)
    if val is not None:
        return val, val
    return None, None


def get_duration(profile):
    """Return representative duration in days (midpoint for range lists)."""
    low, high = get_duration_range(profile)
    if low is None or high is None:
        return None
    return round((low + high) / 2)


def extract_water_level(raw_water):
    """Extract canonical water level from descriptive profile or farmer strings."""
    w = normalize(raw_water)
    if not w or w == "unknown":
        return None
    for level in (
        "very high",
        "medium to high",
        "low to medium",
        "very low",
        "high",
        "medium",
        "low",
    ):
        if w.startswith(level) or level in w:
            return level
    if "rainfed" in w or "limited" in w:
        return "low"
    if "moderate" in w:
        return "medium"
    if "assured" in w or "good" in w or "canal" in w or "borewell" in w:
        return "high"
    return None


def soil_matches(farmer_soil, crop_soils):
    """Match soil descriptions by tokens/substrings (e.g. 'Red Sandy Loam' vs 'Red loamy soil')."""
    if not farmer_soil or not crop_soils:
        return False
    f_norm = normalize(farmer_soil)
    stop = {"soil", "soils", "land", "type", "well", "drained", "well-drained", "deep", "shallow"}
    f_tokens = {t for t in f_norm.replace(",", " ").replace("/", " ").split() if t not in stop}
    for s in crop_soils:
        s_norm = normalize(s)
        if f_norm == s_norm or f_norm in s_norm or s_norm in f_norm:
            return True
        s_tokens = {t for t in s_norm.replace(",", " ").replace("/", " ").split() if t not in stop}
        if f_tokens and s_tokens and len(f_tokens & s_tokens) >= 1:
            # Avoid matching generic "loam" alone if color/type explicitly conflicts (red vs black)
            if ("red" in f_tokens and "black" in s_tokens) or ("black" in f_tokens and "red" in s_tokens):
                continue
            return True
    return False


def district_matches(farmer_district, suitable_districts):
    if not farmer_district or not suitable_districts:
        return False
    d_norm = normalize(farmer_district)
    aliases = {
        "bengaluru urban": "bengaluru",
        "bengaluru rural": "bengaluru",
        "mysore": "mysuru",
        "bangalore": "bengaluru",
        "bellary": "ballari",
        "gulbarga": "kalaburagi",
        "bijapur": "vijayapura",
        "belgaum": "belagavi",
        "shimoga": "shivamogga",
        "tumkur": "tumakuru",
        "chikmagalur": "chikkamagaluru",
        "mangalore": "dakshina kannada",
    }
    d_canon = aliases.get(d_norm, d_norm)
    for sd in suitable_districts:
        sd_norm = normalize(sd)
        sd_canon = aliases.get(sd_norm, sd_norm)
        if d_norm == sd_norm or d_canon == sd_canon or d_canon in sd_norm or sd_norm in d_canon:
            return True
    return False


def get_range_match(value, value_range):

    if value is None:
        return None

    if not isinstance(value_range, (list, tuple)):
        return None

    if len(value_range) < 2:
        return None

    low = get_number(value_range[0])
    high = get_number(value_range[1])

    if low is None or high is None:
        return None

    return low <= value <= high


# ============================================================
# 2. GET CROPS FROM SELECTED CATEGORIES
# ============================================================

def get_crop_candidates(selected_categories):

    if isinstance(selected_categories, str):
        selected_categories = [selected_categories]

    candidates = []
    seen = set()

    for category in selected_categories:

        if category not in CROP_DATABASE:
            continue

        for crop in CROP_DATABASE[category]:

            if crop not in seen:
                candidates.append(crop)
                seen.add(crop)

    return candidates


# ============================================================
# 3. GET CROP PROFILES
# ============================================================

def get_candidate_crop_profiles(selected_categories):

    if isinstance(selected_categories, str):
        selected_categories = [selected_categories]

    candidates = []
    seen = set()

    for category in selected_categories:

        if category not in CROP_DATABASE:
            continue

        for crop in CROP_DATABASE[category]:

            if crop in seen:
                continue

            profile = CROP_PROFILES.get(crop)

            if not profile:
                continue

            matching_categories = [
                cat for cat in selected_categories
                if cat in CROP_DATABASE
                and crop in CROP_DATABASE[cat]
            ]

            candidates.append({
                "crop_name": crop,
                "category": category,
                "categories": matching_categories,
                "profile": profile
            })

            seen.add(crop)

    return candidates


# ============================================================
# 4. VALIDATE FARMER INPUT
# ============================================================

def validate_farmer_input(farmer_input):

    errors = []

    if not isinstance(farmer_input, dict):
        return ["Farmer input must be a dictionary."]

    categories = farmer_input.get("selected_categories", [])

    if isinstance(categories, str):
        categories = [categories]

    if not isinstance(categories, list):
        errors.append("Selected categories must be a list.")

    elif not 2 <= len(categories) <= 3:
        errors.append("Please select 2 or 3 crop categories.")

    else:
        if len(set(categories)) != len(categories):
            errors.append("Duplicate category selections are not allowed.")

        for category in categories:
            if category not in CROP_DATABASE:
                errors.append(f"Unknown category: {category}")

    land_size = get_number(farmer_input.get("land_size_acres"))

    if land_size is None or land_size <= 0:
        errors.append("Enter a valid land size in acres.")

    return errors


# ============================================================
# 5. CROP SUITABILITY SCORING
# ============================================================

def calculate_crop_suitability(profile, farmer_input):

    score = 0
    reasons = []
    warnings = []

    # Soil type: 15 points
    farmer_soil = normalize(farmer_input.get("soil_type"))
    crop_soils = profile.get("soil_types", [])

    if farmer_soil and crop_soils:

        if soil_matches(farmer_soil, crop_soils):
            score += 15
            reasons.append("Soil type matches listed preferences.")
        else:
            warnings.append("Soil type does not closely match listed preferences.")

    # Soil pH: 15 points
    soil_ph = get_number(farmer_input.get("soil_ph"))

    ph_min = get_number(profile.get("soil_ph_min"))
    ph_max = get_number(profile.get("soil_ph_max"))

    if soil_ph is not None and ph_min is not None and ph_max is not None:

        if ph_min <= soil_ph <= ph_max:
            score += 15
            reasons.append("Soil pH is within the listed range.")
        else:
            warnings.append("Soil pH is outside the listed range.")

    # District: 15 points
    district = normalize(farmer_input.get("district"))
    suitable_districts = profile.get("suitable_districts", [])

    if district and suitable_districts:

        if district_matches(district, suitable_districts):
            score += 15
            reasons.append("District is listed in the crop profile.")
        else:
            warnings.append("District is not listed in the crop profile.")

    # Agro-climatic zone: 15 points
    zone = normalize(farmer_input.get("agro_climatic_zone"))
    crop_zones = profile.get("agro_climatic_zones", [])

    if zone and crop_zones:

        if any(zone == normalize(z) or zone in normalize(z) or normalize(z) in zone for z in crop_zones):
            score += 15
            reasons.append("Agro-climatic zone matches.")
        else:
            warnings.append("Agro-climatic zone is not listed.")

    # Rainfall: 10 points
    rainfall = get_number(farmer_input.get("rainfall_mm"))

    rainfall_match = get_range_match(
        rainfall,
        profile.get("rainfall_range_mm")
    )

    if rainfall_match is True:
        score += 10
        reasons.append("Rainfall is within the listed range.")
    elif rainfall_match is False:
        warnings.append("Rainfall is outside the listed range.")

    # Temperature: 10 points
    temperature = get_number(farmer_input.get("temperature_c"))

    temperature_match = get_range_match(
        temperature,
        profile.get("temperature_range_c")
    )

    if temperature_match is True:
        score += 10
        reasons.append("Temperature is within the listed range.")
    elif temperature_match is False:
        warnings.append("Temperature is outside the listed range.")

    # Water availability: 10 points
    farmer_water = extract_water_level(farmer_input.get("water_availability"))
    crop_water = extract_water_level(profile.get("water_requirement"))

    water_compatibility = {
        "very low": ["very low", "low"],
        "low": ["very low", "low", "low to medium"],
        "low to medium": ["very low", "low", "low to medium", "medium"],
        "medium": ["very low", "low", "low to medium", "medium"],
        "medium to high": ["very low", "low", "low to medium", "medium", "medium to high", "high"],
        "high": [
            "very low", "low", "low to medium", "medium",
            "medium to high", "high", "very high"
        ],
        "very high": [
            "very low", "low", "low to medium", "medium",
            "medium to high", "high", "very high"
        ],
    }

    if farmer_water and crop_water:

        compatible = water_compatibility.get(farmer_water, [])

        if crop_water in compatible:
            score += 10
            reasons.append("Water requirement appears compatible.")
        else:
            warnings.append("Available water may not meet crop requirements.")

    # Crop duration: 10 points
    preferred_duration = get_number(
        farmer_input.get("preferred_duration_days")
    )

    crop_duration = get_duration(profile)

    if preferred_duration is not None and crop_duration is not None:

        if crop_duration <= preferred_duration:
            score += 10
            reasons.append("Crop duration fits the preference.")
        else:
            warnings.append("Crop duration is longer than preferred.")

    return {
        "score": round(score, 2),
        "reasons": reasons,
        "warnings": warnings
    }


# ============================================================
# 6. RANK CROP CANDIDATES
# ============================================================

def rank_crop_candidates(farmer_input):

    errors = validate_farmer_input(farmer_input)

    if errors:
        return {
            "success": False,
            "errors": errors,
            "crops": []
        }

    categories = farmer_input["selected_categories"]

    candidates = get_candidate_crop_profiles(categories)

    ranked_crops = []

    for candidate in candidates:

        profile = candidate["profile"]

        suitability = calculate_crop_suitability(
            profile,
            farmer_input
        )

        cost_low, cost_high = get_cost_range(profile)

        ranked_crops.append({
            "crop_name": candidate["crop_name"],
            "category": candidate["category"],
            "categories": candidate["categories"],

            "suitability_score": suitability["score"],
            "reasons": suitability["reasons"],
            "warnings": suitability["warnings"],

            "estimated_cost_per_acre": {
                "low": cost_low,
                "high": cost_high,
                "currency": "INR"
            },

            "duration_days": get_duration(profile),
            "duration_range": list(get_duration_range(profile)) if get_duration(profile) is not None else None,
            "water_requirement": profile.get("water_requirement", "unknown"),
            "risk_level": profile.get("risk_level", "Unknown"),
            "profile": profile
        })

    ranked_crops.sort(
        key=lambda item: item["suitability_score"],
        reverse=True
    )

    return {
        "success": True,
        "selected_categories": categories,
        "total_candidates": len(ranked_crops),
        "crops": ranked_crops
    }


# ============================================================
# 7. GENERATE MIXED-CROP PLANS
# ============================================================

def generate_crop_plans(farmer_input, number_of_plans=5):

    result = rank_crop_candidates(farmer_input)

    if not result["success"]:
        return result

    ranked_crops = result["crops"]

    if not ranked_crops:
        return {
            "success": False,
            "message": "No crop profiles found.",
            "plans": []
        }

    categories = farmer_input["selected_categories"]
    land_size = get_number(farmer_input.get("land_size_acres"))
    budget = get_number(farmer_input.get("budget"))

    # Keep the best candidates from each selected category.
    category_options = {}

    for category in categories:

        category_options[category] = [
            crop for crop in ranked_crops
            if category in crop["categories"]
        ]

    # Build different combinations using category-wise
    # ranked alternatives rather than simply rotating crops.
    plans = []
    plan_count = max(1, min(int(number_of_plans), 5))

    for plan_index in range(plan_count):

        plan_crops = []

        for category in categories:

            options = category_options.get(category, [])

            if not options:
                continue

            # Select a different ranked alternative for each plan
            # when enough candidates are available.
            selected = options[plan_index % len(options)]

            if selected not in plan_crops:
                plan_crops.append(selected)

        # Add more high-ranked crops if available.
        for crop in ranked_crops:

            if len(plan_crops) >= 5:
                break

            if crop not in plan_crops:
                plan_crops.append(crop)

        if not plan_crops:
            continue

        # Provisional equal allocation.
        # Later this will be replaced by land suitability,
        # spacing, shape, irrigation and crop compatibility.
        area_per_crop = land_size / len(plan_crops)

        crop_details = []
        total_low = 0
        total_high = 0
        all_costs_known = True

        for crop in plan_crops:

            low, high = get_cost_range(crop["profile"])

            if low is None or high is None:
                all_costs_known = False
                crop_low = None
                crop_high = None
            else:
                crop_low = round(low * area_per_crop, 2)
                crop_high = round(high * area_per_crop, 2)

                total_low += crop_low
                total_high += crop_high

            crop_details.append({
                "crop_name": crop["crop_name"],
                "category": crop["category"],
                "categories": crop["categories"],
                "allocated_land_acres": round(area_per_crop, 2),
                "suitability_score": crop["suitability_score"],
                "estimated_cost": {
                    "low": crop_low,
                    "high": crop_high,
                    "currency": "INR"
                },
                "duration_days": crop["duration_days"],
                "risk_level": crop["risk_level"],
                "reasons": crop["reasons"],
                "warnings": crop["warnings"]
            })

        if all_costs_known:
            total_cost = {
                "low": round(total_low, 2),
                "high": round(total_high, 2),
                "currency": "INR"
            }
        else:
            total_cost = {
                "low": None,
                "high": None,
                "currency": "INR",
                "message": "Some crop cost data is unavailable."
            }

        budget_status = "Not evaluated"

        if budget is not None and all_costs_known:

            if total_high <= budget:
                budget_status = "Within estimated budget"

            elif total_low <= budget:
                budget_status = "May fit budget; verify actual costs"

            else:
                budget_status = "Estimated cost exceeds budget"

        average_score = sum(
            crop["suitability_score"] for crop in plan_crops
        ) / len(plan_crops)

        plans.append({
            "plan_name": f"Mixed Crop Plan {len(plans) + 1}",
            "crops": crop_details,
            "total_land_acres": land_size,
            "estimated_total_cost": total_cost,
            "budget_status": budget_status,
            "average_suitability_score": round(average_score, 2),
            "important_note": (
                "Prototype plan. Verify crop compatibility, "
                "spacing, season, land shape, water and local costs "
                "before implementation."
            )
        })

    return {
        "success": True,
        "selected_categories": categories,
        "land_size_acres": land_size,
        "number_of_plans": len(plans),
        "plans": plans
    }


# ============================================================
# 8. TOP 5-10 CROP RECOMMENDATIONS
# ============================================================

def get_top_crop_recommendations(farmer_input, top_n=10):

    top_n = max(5, min(int(top_n), 10))

    result = rank_crop_candidates(farmer_input)

    if not result["success"]:
        return result

    result["crops"] = result["crops"][:top_n]
    result["returned_crops"] = len(result["crops"])

    return result


# ============================================================
# 9. TEST THE CROP PLANNER
# ============================================================

if __name__ == "__main__":

    sample_farmer = {
        "selected_categories": [
            "fruits",
            "vegetables",
            "grains_and_millets"
        ],

        "land_size_acres": 3,

        "soil_type": "Red loam",
        "soil_ph": 6.5,

        "district": "Mysuru",
        "agro_climatic_zone": "Southern Dry Zone",

        "rainfall_mm": 800,
        "temperature_c": 28,

        "water_availability": "medium",

        "budget": 150000,

        "preferred_duration_days": 180
    }

    print("\nAGRIWISE - SMART CROP PLANNER")
    print("=" * 55)

    recommendations = get_top_crop_recommendations(
        sample_farmer,
        top_n=10
    )

    if recommendations["success"]:

        print("\nTOP CROP RECOMMENDATIONS")
        print("-" * 55)

        for index, crop in enumerate(
            recommendations["crops"], start=1
        ):

            print(f"\n{index}. {crop['crop_name']}")
            print("Category:", crop["category"])
            print("Suitability:", crop["suitability_score"])
            print("Cost per acre:", crop["estimated_cost_per_acre"])
            print("Reasons:", crop["reasons"])
            print("Warnings:", crop["warnings"])

        print("\n\nMIXED-CROP PLANS")
        print("=" * 55)

        plans = generate_crop_plans(sample_farmer)

        if plans["success"]:

            for plan in plans["plans"]:

                print("\n", plan["plan_name"])

                for crop in plan["crops"]:
                    print(
                        crop["crop_name"],
                        "-",
                        crop["allocated_land_acres"],
                        "acres"
                    )

                print("Estimated cost:", plan["estimated_total_cost"])
                print("Budget status:", plan["budget_status"])

    else:
        print("Input errors:", recommendations["errors"])
