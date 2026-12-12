"""
AGRIWISE - SMART CROP PLANNER AGENT

Uses existing:
    crop_recommendation.py
    crop_data.py
    crop_profiles.py
    land_soil_agent.py

Features:
    1. Top 5 individual crop recommendations
    2. Five plans for each combination size (2, 3, 4 crops)
    3. Land allocation and estimated investment
    4. Budget and data-quality warnings
    5. Agent 1 -> Agent 2 integration

Does not modify existing crop databases.
"""

from itertools import combinations

from crop_recommendation import (
    rank_crop_candidates,
    get_cost_range,
    get_duration_range,
    extract_water_level,
)

from crop_data import CROP_DATABASE


# ============================================================
# 1. BASIC HELPERS
# ============================================================

def get_number(value):
    try:
        if value is None:
            return None
        return float(value)
    except (TypeError, ValueError):
        return None


def normalize(value):
    if value is None:
        return ""
    return str(value).strip().lower()


def get_land_area(farmer_input):
    """
    Support both Agent 1 and Agent 2 land-area field names.
    """
    return get_number(
        farmer_input.get(
            "land_size_acres",
            farmer_input.get("land_area_acres")
        )
    )


def prepare_planner_input(farmer_input):
    """
    Standardize land-area field.
    """

    data = dict(farmer_input)

    land_area = get_land_area(data)

    if land_area is not None:
        data["land_size_acres"] = land_area

    return data


def normalize_combination_sizes(sizes):

    if sizes is None:
        sizes = [2, 3, 4]

    if isinstance(sizes, int):
        sizes = [sizes]

    valid_sizes = []

    for size in sizes:
        try:
            size = int(size)

            if size in [2, 3, 4] and size not in valid_sizes:
                valid_sizes.append(size)

        except (TypeError, ValueError):
            continue

    return valid_sizes


# ============================================================
# 2. PREPARE CROP CANDIDATES
# ============================================================

def get_ranked_candidates(farmer_input, candidate_limit=15):

    result = rank_crop_candidates(farmer_input)

    if not result.get("success"):
        return result

    crops = result.get("crops", [])

    candidates = crops[:candidate_limit]

    return {
        "success": True,
        "total_candidates": len(crops),
        "candidates": candidates
    }


# ============================================================
# 3. SCORE A MIXED-CROP PLAN
# ============================================================

def calculate_plan_score(crops):

    if not crops:
        return 0

    average_suitability = sum(
        crop["suitability_score"] for crop in crops
    ) / len(crops)

    score = average_suitability

    # Duration diversity bonus
    durations = [
        crop.get("duration_days")
        for crop in crops
        if crop.get("duration_days") is not None
    ]

    duration_bonus = 0

    if len(durations) >= 2:

        if max(durations) - min(durations) >= 60:
            duration_bonus = 5

        elif max(durations) - min(durations) >= 30:
            duration_bonus = 2

    score += duration_bonus

    # Category diversity bonus
    categories = set()

    for crop in crops:
        categories.update(crop.get("categories", []))

    category_bonus = min(len(categories) * 2, 6)

    score += category_bonus

    return round(min(score, 100), 2)


# ============================================================
# 4. CHECK PLAN INVESTMENT
# ============================================================

def _crops_water_compatible(crops):
    """Avoid pairing very high waterlogging-tolerant crops with very low/waterlogging-sensitive crops."""
    levels = [
        extract_water_level(c.get("profile", {}).get("water_requirement"))
        for c in crops
    ]
    levels = [l for l in levels if l]
    if ("very high" in levels or "high" in levels) and ("very low" in levels or "low" in levels):
        return False
    return True


def _format_duration_display(profile, fallback_days):
    low, high = get_duration_range(profile)
    if low is not None and high is not None:
        if int(low) == int(high):
            return f"{int(low)} days"
        return f"{int(low)}–{int(high)} days"
    if fallback_days is not None:
        return f"~{int(fallback_days)} days"
    return "Duration varies / see profile"


def _compute_land_shares(crops, land_area):
    """
    Allocate land proportionally (100% total, never exceeding farmer land).
    Shorter-duration / lower-cost crops or primary crops get balanced practical shares.
    """
    n = len(crops)
    if n == 2:
        pcts = [55, 45]
    elif n == 3:
        pcts = [40, 35, 25]
    elif n == 4:
        pcts = [30, 25, 25, 20]
    else:
        base = round(100 / n)
        pcts = [base] * n
        pcts[0] += 100 - sum(pcts)
    # Sort crops by suitability so highest suitability receives the largest share
    ordered = sorted(crops, key=lambda c: c.get("suitability_score", 0), reverse=True)
    shares = []
    acres_used = 0.0
    for idx, crop in enumerate(ordered):
        pct = pcts[idx]
        if idx == len(ordered) - 1:
            acres = round(max(0.0, land_area - acres_used), 3)
        else:
            acres = round(land_area * (pct / 100.0), 3)
            acres_used += acres
        shares.append((crop, pct, acres, round(acres * 40.0, 1)))
    return shares


def calculate_plan_cost(crops, land_area):

    shares = _compute_land_shares(crops, land_area)

    total_low = 0
    total_high = 0

    all_costs_known = True

    crop_details = []

    for crop, pct, area_acres, area_guntas in shares:

        profile = crop.get("profile", {})

        low, high = get_cost_range(profile)

        if low is None or high is None:

            all_costs_known = False

            crop_low = None
            crop_high = None

        else:

            crop_low = round(low * area_acres, 2)
            crop_high = round(high * area_acres, 2)

            total_low += crop_low
            total_high += crop_high

        crop_details.append({

            "crop_name": crop["crop_name"],

            "category": crop["category"],

            "allocated_land_acres": area_acres,

            "allocated_land_guntas": area_guntas,

            "allocation_percentage": pct,

            "suitability_score": crop["suitability_score"],

            "duration_days": crop.get("duration_days"),

            "duration_display": _format_duration_display(profile, crop.get("duration_days")),

            "water_requirement": profile.get("water_requirement", "Not specified"),

            "growing_seasons": profile.get("growing_seasons", []),

            "risk_level": crop.get("risk_level", "Unknown"),

            "estimated_cost": {
                "low": crop_low,
                "high": crop_high,
                "currency": "INR"
            },

            "harvesting_months": profile.get(
                "harvesting_months", []
            ),

            "data_status": profile.get(
                "data_status", "Unknown"
            ),

            "source_name": profile.get(
                "source_name", []
            ),

            "source_year": profile.get(
                "source_year", []
            ),

            "assumptions": profile.get(
                "assumptions", []
            ),

            "reasons": crop.get("reasons", []),

            "warnings": crop.get("warnings", [])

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
            "message": "Cost data is missing for one or more crops."
        }

    return crop_details, total_cost, all_costs_known


# ============================================================
# 5. CHECK BUDGET
# ============================================================

def check_budget(total_cost, budget, all_costs_known):

    if budget is None:
        return "Budget not provided"

    if not all_costs_known:
        return "Cannot fully evaluate: some cost data is missing"

    if total_cost["high"] <= budget:
        return "Within estimated budget"

    if total_cost["low"] <= budget:
        return "May fit budget; verify actual costs"

    return "Estimated cost exceeds budget"


# ============================================================
# 6. BUILD ONE PLAN
# ============================================================

def _derive_plan_theme(crop_details, plan_number):
    cats = [c["category"].replace("_", " ").title() for c in crop_details]
    unique_cats = list(dict.fromkeys(cats))
    durations = [c["duration_days"] for c in crop_details if c.get("duration_days") is not None]
    if durations and max(durations) - min(durations) >= 60:
        return f"Plan {plan_number}: Staggered Harvest ({' + '.join(unique_cats[:3])})"
    if len(unique_cats) >= 2:
        return f"Plan {plan_number}: Diversified {' & '.join(unique_cats[:2])} Mix"
    return f"Plan {plan_number}: Mixed {unique_cats[0] if unique_cats else 'Crop'} Combination"


def _build_harvest_period(crop_details):
    months = []
    for c in crop_details:
        for m in c.get("harvesting_months") or []:
            if m not in months:
                months.append(m)
    if months:
        return f"Profile harvesting months: {', '.join(months[:6])}"
    durations = [c["duration_days"] for c in crop_details if c.get("duration_days") is not None]
    if durations:
        return f"Approximately {int(min(durations))} to {int(max(durations))} days after sowing/planting (season-dependent)"
    return "Depends on sowing season and local variety"


def _build_plan_reason(crop_details, budget_status, water_compatible):
    names = ", ".join(c["crop_name"] for c in crop_details)
    cats = list(dict.fromkeys(c["category"].replace("_", " ") for c in crop_details))
    durations = [c["duration_days"] for c in crop_details if c.get("duration_days") is not None]
    line1 = f"Combines {names} across {', '.join(cats)} to avoid relying on a single crop."
    if durations and max(durations) - min(durations) >= 45:
        line2 = f"Staggers harvest timelines (~{int(min(durations))} to {int(max(durations))} days) so cash flow and labour are spread out."
    else:
        line2 = "Matches your selected categories and local agro-climatic profile while balancing land allocation."
    line3 = (
        "Water requirements are compatible across the selected plots"
        if water_compatible
        else "Group plots by irrigation schedule because water needs differ slightly"
    )
    if budget_status == "Within estimated budget":
        line3 += " and estimated cultivation cost is within your budget."
    else:
        line3 += f" ({budget_status.lower()})."
    return f"{line1} {line2} {line3}"


def build_plan_details(crops, land_area, budget, plan_number, custom_name=None):

    crop_details, total_cost, all_costs_known = (
        calculate_plan_cost(crops, land_area)
    )

    average_suitability = round(
        sum(crop["suitability_score"] for crop in crops)
        / len(crops),
        2
    )

    duration_values = [
        crop["duration_days"]
        for crop in crops
        if crop.get("duration_days") is not None
    ]

    if duration_values:

        duration_range = {
            "minimum_days": int(min(duration_values)),
            "maximum_days": int(max(duration_values))
        }

    else:

        duration_range = None

    budget_status = check_budget(total_cost, budget, all_costs_known)
    water_compatible = _crops_water_compatible(crops)

    risks = []
    for c in crop_details:
        for w in (c.get("warnings") or []):
            msg = f"{c['crop_name']}: {w}"
            if msg not in risks:
                risks.append(msg)
    if not water_compatible:
        risks.append("Crops in this plan have contrasting water needs; keep separate irrigation blocks.")
    if budget_status == "Estimated cost exceeds budget":
        risks.append("Estimated investment exceeds stated budget; consider reducing high-input crop area.")
    if not risks:
        risks.append("Weather variability, pest pressure, and market price fluctuations can still affect returns.")

    sources = []
    statuses = []
    for c in crop_details:
        st = c.get("data_status")
        if st and st not in statuses:
            statuses.append(st)
        for s in (c.get("source_name") or []):
            if s and s not in sources:
                sources.append(s)

    return {

        "plan_name": custom_name or _derive_plan_theme(crop_details, plan_number),

        "number_of_crops": len(crops),

        "crops": crop_details,

        "total_land_acres": round(land_area, 3),

        "total_allocation_percentage": sum(c["allocation_percentage"] for c in crop_details),

        "estimated_total_cost": total_cost,

        "budget_status": budget_status,

        "average_suitability_score": average_suitability,

        "crop_duration_range": duration_range,

        "water_requirement_summary": ", ".join(
            f"{c['crop_name']}: {c['water_requirement']}" for c in crop_details
        ),

        "expected_harvest_period": _build_harvest_period(crop_details),

        "recommendation_reason": _build_plan_reason(crop_details, budget_status, water_compatible),

        "risks_and_limitations": risks[:6],

        "verification_status": {
            "data_statuses": statuses,
            "sources": sources,
            "note": "Indicative profile values; verify local variety, spacing, and costs with your KVK/RSK."
        },

        "compatibility_status": (
            "Water regimes checked for basic compatibility; verify exact spacing and intercropping layout locally."
            if water_compatible
            else "Contrasting water requirements detected; cultivate in separate bunded/irrigated plots."
        ),

        "land_allocation_status": (
            "Total allocation equals 100% of available land (never exceeds farmer land). Adjust plot boundaries for land shape and irrigation."
        ),

        "important_note": (
            "This is a risk-aware decision-support option, not a guarantee of zero loss, fixed yield, or profit. "
            "Verify local costs, crop suitability, season, and market demand before planting."
        )

    }


# ============================================================
# 7. GENERATE FIVE PLANS FOR EACH COMBINATION SIZE
# ============================================================

def generate_plans_by_combination(
    ranked_crops,
    land_area,
    budget,
    combination_sizes,
    plans_per_size=5
):

    all_plan_groups = []

    for size in combination_sizes:

        possible_combinations = list(
            combinations(ranked_crops, size)
        )

        scored_combinations = []

        for crop_combination in possible_combinations:

            crops = list(crop_combination)

            score = calculate_plan_score(crops)

            scored_combinations.append({

                "crops": crops,

                "score": score

            })

        scored_combinations.sort(
            key=lambda item: item["score"],
            reverse=True
        )

        selected_combinations = scored_combinations[
            :plans_per_size
        ]

        plans = []

        for index, item in enumerate(
            selected_combinations,
            start=1
        ):

            plan = build_plan_details(
                crops=item["crops"],
                land_area=land_area,
                budget=budget,
                plan_number=index
            )

            plan["plan_score"] = item["score"]

            plans.append(plan)

        all_plan_groups.append({

            "combination_size": size,

            "requested_plans": plans_per_size,

            "generated_plans": len(plans),

            "plans": plans,

            "message": (
                "Five plans generated."
                if len(plans) == plans_per_size
                else
                "Fewer than five unique plans were available "
                "from the current candidate profiles."
            )

        })

    return all_plan_groups


def generate_five_alternative_plans(ranked_crops, land_area, budget, selected_categories=None):
    """
    Generate FIVE distinct, compatible, risk-aware alternative farming plans
    combining 2-4 crops across the farmer's chosen categories and budget.
    """
    pool = ranked_crops[:15]
    candidates = []
    for size in (2, 3, 4):
        if len(pool) < size:
            continue
        for comb in combinations(pool, size):
            crops = list(comb)
            if not _crops_water_compatible(crops):
                continue
            cats = set()
            for c in crops:
                cats.update(c.get("categories", [c.get("category")]))
            base_score = calculate_plan_score(crops)
            if selected_categories:
                cat_cov = len(cats & set(selected_categories))
                base_score += cat_cov * 3
            _, total_cost, all_known = calculate_plan_cost(crops, land_area)
            b_status = check_budget(total_cost, budget, all_known)
            if budget is not None and all_known:
                if b_status == "Within estimated budget":
                    base_score += 8
                elif b_status == "May fit budget; verify actual costs":
                    base_score += 3
                else:
                    base_score -= 10
            candidates.append({
                "crops": crops,
                "score": round(base_score, 2),
                "size": size,
                "names": frozenset(c["crop_name"] for c in crops),
            })

    if not candidates and len(pool) >= 2:
        for comb in combinations(pool[:8], 2):
            crops = list(comb)
            candidates.append({
                "crops": crops,
                "score": calculate_plan_score(crops),
                "size": 2,
                "names": frozenset(c["crop_name"] for c in crops),
            })

    candidates.sort(key=lambda x: x["score"], reverse=True)

    selected = []
    used_sets = []
    desired_sizes = [2, 3, 2, 3, 4]
    for target_size in desired_sizes:
        for item in candidates:
            if item["size"] != target_size:
                continue
            if any(len(item["names"] & u) >= len(item["names"]) for u in used_sets):
                continue
            if sum(1 for u in used_sets if len(item["names"] & u) >= max(2, len(item["names"]) - 1)) >= 2:
                continue
            selected.append(item)
            used_sets.append(item["names"])
            break

    if len(selected) < 5:
        for item in candidates:
            if len(selected) >= 5:
                break
            if item["names"] in used_sets:
                continue
            selected.append(item)
            used_sets.append(item["names"])

    plans = []
    for idx, item in enumerate(selected[:5], start=1):
        plan = build_plan_details(
            crops=item["crops"],
            land_area=land_area,
            budget=budget,
            plan_number=idx,
        )
        plan["plan_score"] = item["score"]
        plans.append(plan)
    return plans


# ============================================================
# 8. MAIN CROP PLANNER AGENT
# ============================================================

def run_crop_planner_agent(
    farmer_input,
    combination_sizes=None,
    top_n=5,
    plans_per_size=5
):

    farmer_input = prepare_planner_input(farmer_input)

    land_area = get_land_area(farmer_input)

    if land_area is None or land_area <= 0:

        return {
            "success": False,
            "errors": ["Valid land area in acres is required."]
        }

    combination_sizes = normalize_combination_sizes(
        combination_sizes
    )

    if not combination_sizes:

        return {
            "success": False,
            "errors": [
                "Select at least one valid combination size: 2, 3 or 4."
            ]
        }

    # Get ranked crop candidates
    candidate_result = get_ranked_candidates(
        farmer_input,
        candidate_limit=15
    )

    if not candidate_result.get("success"):

        return {
            "success": False,
            "errors": candidate_result.get("errors", [])
        }

    ranked_crops = candidate_result["candidates"]

    if not ranked_crops:

        return {
            "success": False,
            "errors": ["No suitable crop profiles were found."]
        }

    # Top individual crop recommendations
    top_n = max(1, min(int(top_n), 10))

    top_crops = []

    for crop in ranked_crops[:top_n]:

        profile = crop.get("profile", {})

        top_crops.append({

            "crop_name": crop["crop_name"],

            "category": crop["category"],

            "suitability_score": crop["suitability_score"],

            "duration_days": crop.get("duration_days"),

            "risk_level": crop.get("risk_level", "Unknown"),

            "estimated_cost_per_acre": crop.get(
                "estimated_cost_per_acre"
            ),

            "harvesting_months": profile.get(
                "harvesting_months", []
            ),

            "data_status": profile.get(
                "data_status", "Unknown"
            ),

            "source_name": profile.get(
                "source_name", []
            ),

            "reasons": crop.get("reasons", []),

            "warnings": crop.get("warnings", [])

        })

    budget = get_number(farmer_input.get("budget"))

    # Generate mixed crop alternatives
    plan_groups = generate_plans_by_combination(
        ranked_crops=ranked_crops,
        land_area=land_area,
        budget=budget,
        combination_sizes=combination_sizes,
        plans_per_size=plans_per_size
    )

    five_plans = generate_five_alternative_plans(
        ranked_crops=ranked_crops,
        land_area=land_area,
        budget=budget,
        selected_categories=farmer_input.get("selected_categories", []),
    )

    total_plans = sum(
        group["generated_plans"]
        for group in plan_groups
    )

    return {

        "success": True,

        "agent": "AgriWise Smart Crop Planner",

        "farmer_summary": {

            "land_area_acres": land_area,

            "district": farmer_input.get("district"),

            "taluk": farmer_input.get("taluk"),

            "agro_climatic_zone": farmer_input.get("agro_climatic_zone"),

            "selected_categories": farmer_input.get(
                "selected_categories", []
            ),

            "budget_inr": budget,

            "soil_type": farmer_input.get("soil_type"),

            "soil_ph": farmer_input.get("soil_ph"),

            "water_availability": farmer_input.get(
                "water_availability"
            )

        },

        "candidate_summary": {

            "total_ranked_candidates": candidate_result[
                "total_candidates"
            ],

            "candidates_considered_for_plans": len(ranked_crops)

        },

        "top_five_crop_recommendations": top_crops,

        "five_alternative_plans": five_plans,

        "mixed_crop_plans": plan_groups,

        "total_mixed_crop_plans_generated": total_plans,

        "overall_warning": (
            "No crop plan can guarantee zero loss or fixed profit. "
            "Recommendations depend on the accuracy and verification "
            "of soil, climate, cost, yield and market data."
        )

    }


# ============================================================
# 9. CONNECT AGENT 1 -> AGENT 2
# ============================================================

def get_category_key(preference):
    """
    Convert a farmer-friendly category label into an existing
    CROP_DATABASE key. Never invent a category key.
    """

    label = normalize(preference)

    if not label:
        return None

    # Exact key or case-insensitive key match
    for key in CROP_DATABASE.keys():

        if normalize(key) == label:
            return key

    # Common farmer-facing labels
    aliases = {

        "fruit": ["fruits"],

        "fruits": ["fruits"],

        "vegetable": ["vegetables"],

        "vegetables": ["vegetables"],

        "grain": [
            "grains_and_millets",
            "grains",
            "millets"
        ],

        "grains": [
            "grains_and_millets",
            "grains"
        ],

        "millet": [
            "grains_and_millets",
            "millets"
        ],

        "millets": [
            "grains_and_millets",
            "millets"
        ],

        "grains and millets": [
            "grains_and_millets"
        ],

        "pulses": ["pulses"],

        "oilseeds": ["oilseeds"],

        "commercial crops": ["commercial_crops"],

        "plantation crops": ["plantation_crops"],

        "spices": ["spices"],

        "flower": ["flowers"],

        "flowers": ["flowers"],

        "fodder": ["fodder_crops", "fodder"],

        "fodder crops": ["fodder_crops"],

        "tree": ["trees_and_multipurpose_crops"],

        "trees": ["trees_and_multipurpose_crops"],

        "trees and multipurpose crops": ["trees_and_multipurpose_crops"],

    }

    for candidate in aliases.get(label, []):

        for key in CROP_DATABASE.keys():

            if normalize(key) == normalize(candidate):
                return key

    return None


def normalize_agent1_output(
    agent1_result,
    selected_categories=None
):
    """
    Convert Agent 1's result into the exact input format expected
    by Agent 2.

    Agent 1 structure:
        {
            "success": True,
            "crop_planner_input": {...}
        }
    """

    if not isinstance(agent1_result, dict):

        return {
            "success": False,
            "errors": ["Agent 1 result must be a dictionary."]
        }

    if agent1_result.get("success") is False:

        return {
            "success": False,
            "errors": ["Agent 1 did not complete successfully."]
        }

    source = agent1_result.get("crop_planner_input")

    # Also allow direct crop_planner_input
    if not isinstance(source, dict):
        source = agent1_result

    farmer_input = dict(source)

    # Standardize land size
    land_area = get_number(
        farmer_input.get(
            "land_size_acres",
            farmer_input.get("land_area_acres")
        )
    )

    if land_area is not None:
        farmer_input["land_size_acres"] = land_area

    # Get farmer crop preferences
    preferences = selected_categories

    if preferences is None:

        preferences = farmer_input.get(
            "selected_categories",
            farmer_input.get("crop_preferences", [])
        )

    if isinstance(preferences, str):
        preferences = [preferences]

    if not isinstance(preferences, (list, tuple)):
        preferences = []

    mapped_categories = []

    unknown_categories = []

    for preference in preferences:

        key = get_category_key(preference)

        if key is None:

            unknown_categories.append(str(preference))

        elif key not in mapped_categories:

            mapped_categories.append(key)

    if unknown_categories:

        return {

            "success": False,

            "errors": [
                "These crop preferences do not match categories "
                "in CROP_DATABASE: " + ", ".join(unknown_categories)
            ],

            "available_categories": list(CROP_DATABASE.keys())

        }

    if len(mapped_categories) < 2:

        return {

            "success": False,

            "errors": [
                "Agent 2 requires at least two valid crop categories. "
                "Select two or three categories."
            ],

            "available_categories": list(CROP_DATABASE.keys())

        }

    if len(mapped_categories) > 3:

        return {

            "success": False,

            "errors": [
                "Select a maximum of three crop categories for this planner."
            ],

            "available_categories": list(CROP_DATABASE.keys())

        }

    farmer_input["selected_categories"] = mapped_categories

    # Normalize water availability using canonical extractor
    raw_water = farmer_input.get("water_availability") or farmer_input.get("irrigation_source")
    water_level = extract_water_level(raw_water)
    if water_level:
        if water_level == "very low":
            water_level = "low"
        elif water_level == "very high":
            water_level = "high"
        farmer_input["water_availability"] = water_level
    else:
        farmer_input["water_availability"] = None
        if raw_water not in (None, ""):
            farmer_input["water_availability_note"] = str(raw_water)

    # Do not invent missing numeric values
    for field in (
        "soil_ph",
        "rainfall_mm",
        "temperature_c",
        "preferred_duration_days"
    ):

        if field in farmer_input:

            farmer_input[field] = get_number(
                farmer_input[field]
            )

    farmer_input["agent1_data_status"] = farmer_input.get(
        "data_status",
        "not_specified"
    )

    farmer_input["agent1_is_simulated"] = bool(
        farmer_input.get("is_simulated", False)
    )

    return {

        "success": True,

        "farmer_input": farmer_input,

        "mapping_summary": {

            "selected_categories": mapped_categories,

            "water_availability_for_scoring": farmer_input.get(
                "water_availability"
            ),

            "water_availability_original": raw_water,

            "soil_data_status": farmer_input["agent1_data_status"],

            "soil_data_is_simulated": farmer_input["agent1_is_simulated"]

        }

    }


# ============================================================
# 10. RUN AGENT 1 -> AGENT 2
# ============================================================

def run_agent1_to_agent2(
    agent1_result,
    selected_categories=None,
    combination_sizes=None,
    top_n=5,
    plans_per_size=5
):
    """
    Call this after Agent 1 completes.

    Example:
        agent1_result = run_land_soil_agent(...)
        result = run_agent1_to_agent2(agent1_result)
    """

    prepared = normalize_agent1_output(
        agent1_result=agent1_result,
        selected_categories=selected_categories
    )

    if not prepared.get("success"):
        return prepared

    result = run_crop_planner_agent(
        farmer_input=prepared["farmer_input"],
        combination_sizes=combination_sizes,
        top_n=top_n,
        plans_per_size=plans_per_size
    )

    result["agent_connection"] = {

        "flow": "Agent 1 -> Agent 2",

        "status": (
            "completed"
            if result.get("success")
            else "failed"
        ),

        "input_mapping": prepared["mapping_summary"]

    }

    return result


# ============================================================
# 11. COMPLETE AGRIWISE PIPELINE
# ============================================================

def run_full_agriwise_pipeline(
    farmer_details,
    soil_report_path,
    land_image_paths=None,
    selected_categories=None,
    combination_sizes=None,
    top_n=5,
    plans_per_size=5
):
    """
    Runs Agent 1 and then Agent 2 sequentially.

    Land photographs are optional.
    """

    try:

        from land_soil_agent import run_land_soil_agent

    except ImportError as error:

        return {

            "success": False,

            "errors": [
                "Could not import run_land_soil_agent from "
                "land_soil_agent.py. Check that both files are "
                f"in the same ai-services folder. Details: {error}"
            ]

        }

    # Run Agent 1
    agent1_result = run_land_soil_agent(

        farmer_details=farmer_details,

        soil_report_path=soil_report_path,

        land_image_paths=land_image_paths

    )

    if (
        not isinstance(agent1_result, dict)
        or not agent1_result.get("success")
    ):

        return {

            "success": False,

            "failed_agent": "Agent 1",

            "agent1_result": agent1_result,

            "errors": (
                agent1_result.get(
                    "errors",
                    ["Agent 1 failed."]
                )
                if isinstance(agent1_result, dict)
                else ["Agent 1 returned an invalid result."]
            )

        }

    # Run Agent 2 using Agent 1 output
    agent2_result = run_agent1_to_agent2(

        agent1_result=agent1_result,

        selected_categories=selected_categories,

        combination_sizes=combination_sizes,

        top_n=top_n,

        plans_per_size=plans_per_size

    )

    return {

        "success": bool(agent2_result.get("success")),

        "agent1_status": "completed",

        "agent2_status": (
            "completed"
            if agent2_result.get("success")
            else "failed"
        ),

        "agent1_result": agent1_result,

        "agent2_result": agent2_result

    }


# ============================================================
# 12. PRINT RESULTS
# ============================================================

def print_crop_planner_result(result):

    print("\nAGRIWISE SMART CROP PLANNER")
    print("=" * 60)

    if not result.get("success"):

        print("AGENT 2 COULD NOT RUN")

        for error in result.get("errors", []):
            print("-", error)

        if result.get("available_categories"):

            print(
                "Available categories:",
                result["available_categories"]
            )

        return

    print("\nTOP CROP RECOMMENDATIONS")
    print("-" * 60)

    for index, crop in enumerate(
        result.get("top_five_crop_recommendations", []),
        start=1
    ):

        print(
            f"{index}. {crop['crop_name']} | "
            f"Category: {crop['category']} | "
            f"Suitability: {crop['suitability_score']} | "
            f"Duration: {crop.get('duration_days')} days"
        )

    print("\nMIXED CROP PLANS")
    print("=" * 60)

    for group in result.get("mixed_crop_plans", []):

        print(
            f"\n{group['combination_size']}-CROP PLANS "
            f"({group['generated_plans']} generated)"
        )

        for plan in group.get("plans", []):

            print(f"\n{plan['plan_name']}")

            for crop in plan["crops"]:

                print(
                    f"  - {crop['crop_name']}: "
                    f"{crop['allocated_land_acres']} acres"
                )

            print(
                "  Estimated cost:",
                plan["estimated_total_cost"]
            )

            print(
                "  Budget:",
                plan["budget_status"]
            )

    print(
        "\nTOTAL MIXED-CROP PLANS:",
        result.get("total_mixed_crop_plans_generated", 0)
    )

    connection = result.get("agent_connection", {})

    if connection:

        print(
            "\nAGENT CONNECTION:",
            connection.get("status")
        )

        print(
            "CATEGORY MAPPING:",
            connection.get("input_mapping", {})
        )


# ============================================================
# 13. STANDALONE AGENT 2 TEST
# ============================================================

if __name__ == "__main__":

    sample_farmer = {

        "selected_categories": [
            "fruits",
            "vegetables",
            "grains_and_millets"
        ],

        "land_area_acres": 3,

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

    result = run_crop_planner_agent(

        farmer_input=sample_farmer,

        combination_sizes=[2, 3, 4],

        top_n=5,

        plans_per_size=5

    )

    print_crop_planner_result(result)
    # ============================================================
# FULL AGENT 1 -> AGENT 2 INTEGRATION TEST
# ============================================================

from pathlib import Path
from land_soil_agent import run_land_soil_agent

if __name__ == "__main__":

    print("\nTESTING AGENT 1 -> AGENT 2 CONNECTION")
    print("=" * 60)

    soil_folder = Path("uploads/soil_reports")

    soil_files = list(soil_folder.glob("*.pdf"))

    if not soil_files:

        print("No soil PDF found. Check the soil_reports folder.")

    else:

        farmer_details = {

            "village": "Maddur",

            "taluk": "Maddur",

            "district": "Mandya",

            "land_area_acres": 3,

            "soil_type": "Red Sandy Loam",

            "budget": 150000,

            "water_availability": "Available",

            "irrigation_source": "Canal and Borewell",

            "crop_preferences": [
                "Fruits",
                "Vegetables",
                "Grains and Millets"
            ],

            "previous_crop": "Paddy"

        }

        # Run Agent 1
        agent1_result = run_land_soil_agent(

            farmer_details=farmer_details,

            soil_report_path=str(soil_files[0]),

            land_image_paths=None

        )

        if agent1_result.get("success"):

            print("\nAgent 1 completed successfully.")

            # Pass Agent 1 output to Agent 2
            final_result = run_agent1_to_agent2(

                agent1_result=agent1_result,

                combination_sizes=[2, 3, 4],

                top_n=5,

                plans_per_size=5

            )

            print_crop_planner_result(final_result)

        else:

            print("\nAgent 1 failed.")

            print(agent1_result)