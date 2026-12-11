
# AgriWise - Farmer Location Service
#
# Connects farmer location inputs with Karnataka's
# agro-climatic zone database.
#
# Historical mappings must be validated before
# being used for final agricultural recommendations.

from taluk_mapping import get_zone_by_taluk, get_zone_id_by_taluk


def analyze_farmer_location(district, taluk):

    if not district or not taluk:
        return {
            "success": False,
            "message": "District and taluk are required.",
            "zone": None
        }

    zone_id = get_zone_id_by_taluk(district, taluk)

    if zone_id is None:
        return {
            "success": False,
            "message": "Location mapping is not available.",
            "zone": None
        }

    zone_data = get_zone_by_taluk(district, taluk)

    return {
        "success": True,
        "district": district,
        "taluk": taluk,
        "zone_id": zone_id,
        "zone_name": zone_data["name"],
        "annual_rainfall_mm": zone_data["annual_rainfall_mm"],
        "soil_types": zone_data["soil_types"],
        "major_crops": zone_data["major_crops"],
        "mapping_status": "historical_mapping_pending_validation",
        "can_use_for_final_recommendation": False
    }
