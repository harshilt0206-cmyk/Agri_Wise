
# AgriWise - Karnataka Agro-Climatic Zones
#
# This file stores regional agricultural information.
# Historical values are clearly identified and must be
# validated against current official agricultural sources
# before being used for crop recommendations.

KARNATAKA_ZONES = {

    "zone_1": {
        "name": "North Eastern Transition Zone",
        "annual_rainfall_mm": [830, 890],
        "elevation_m": [800, 900],
        "soil_types": [
            "Shallow to medium black clay",
            "Lateritic"
        ],
        "major_crops": [
            "Pulses", "Jowar", "Oilseeds",
            "Bajra", "Cotton", "Sugarcane"
        ],
        "data_status": "historical_source_documented"
    },

    "zone_2": {
        "name": "North Eastern Dry Zone",
        "annual_rainfall_mm": [632, 806],
        "elevation_m": [300, 450],
        "soil_types": [
            "Deep to very deep black clay",
            "Shallow to medium black soil"
        ],
        "major_crops": [
            "Rabi Jowar", "Bajra", "Pulses",
            "Oilseeds", "Cotton"
        ],
        "data_status": "historical_source_documented"
    },

    "zone_3": {
        "name": "Northern Dry Zone",
        "annual_rainfall_mm": [465, 785],
        "elevation_m": [450, 900],
        "soil_types": ["Shallow to deep black clay"],
        "major_crops": [
            "Rabi Jowar", "Bajra", "Groundnut",
            "Cotton", "Wheat", "Sugarcane", "Tobacco"
        ],
        "data_status": "historical_source_documented"
    },

    "zone_4": {
        "name": "Central Dry Zone",
        "annual_rainfall_mm": [450, 715],
        "elevation_m": None,
        "soil_types": [
            "Red soils", "Black soils", "Alluvial soils"
        ],
        "major_crops": [
            "Jowar", "Ragi", "Paddy",
            "Oilseeds", "Cotton", "Pulses"
        ],
        "data_status": "source_documented"
    },

    "zone_5": {
        "name": "Eastern Dry Zone",
        "annual_rainfall_mm": [680, 890],
        "elevation_m": None,
        "soil_types": [
            "Red soils", "Lateritic soils", "Alluvial soils"
        ],
        "major_crops": [
            "Ragi", "Maize", "Pulses",
            "Mulberry", "Groundnut",
            "Fruits", "Vegetables", "Flowers"
        ],
        "data_status": "source_documented"
    },

    "zone_6": {
        "name": "Southern Dry Zone",
        "annual_rainfall_mm": [670, 890],
        "elevation_m": None,
        "soil_types": [
            "Red soils", "Black soils", "Alluvial soils",
            "Brown forest soils", "Forest soils"
        ],
        "major_crops": [
            "Rice", "Ragi", "Sugarcane",
            "Pulses", "Minor Millets", "Mulberry"
        ],
        "data_status": "source_documented"
    },

    "zone_7": {
        "name": "Southern Transition Zone",
        "annual_rainfall_mm": [610, 1050],
        "elevation_m": None,
        "soil_types": [
            "Red soils", "Black soils", "Alluvial soils",
            "Lateritic soils", "Brown forest soils"
        ],
        "major_crops": [
            "Rice", "Ragi", "Pulses",
            "Tobacco", "Sugarcane"
        ],
        "data_status": "source_documented"
    },

    "zone_8": {
        "name": "Northern Transition Zone",
        "annual_rainfall_mm": [619, 1303],
        "elevation_m": [450, 900],
        "soil_types": ["Black clay", "Red sandy loam"],
        "major_crops": ["Rice", "Pulses"],
        "data_status": "historical_source_documented"
    },

    "zone_9": {
        "name": "Hilly Zone",
        "annual_rainfall_mm": [904, 3695],
        "elevation_m": None,
        "soil_types": ["Red sandy loam"],
        "major_crops": [],
        "data_status": "historical_source_documented_partial"
    },

    "zone_10": {
        "name": "Coastal Zone",
        "annual_rainfall_mm": [3010, 4694],
        "elevation_m": [300, 800],
        "soil_types": ["Red lateritic", "Coastal alluvial"],
        "major_crops": [
            "Rice", "Pulses", "Sugarcane"
        ],
        "data_status": "historical_source_documented"
    }
}


# Source references
DATA_SOURCES = [
    {
        "name": "University of Agricultural Sciences, Bengaluru",
        "url": "https://uasbangalore.edu.in/",
        "scope": "Zone 4, 5, 6 and 7 information"
    },
    {
        "name": "Karnataka Natural Resource Accounting Report",
        "year": 2001,
        "scope": "Historical regional information for Karnataka zones"
    }
]


def get_all_zones():
    return KARNATAKA_ZONES


def get_zone_names():
    return [
        zone["name"]
        for zone in KARNATAKA_ZONES.values()
    ]


def get_zones_with_data():
    return {
        zone_id: zone
        for zone_id, zone in KARNATAKA_ZONES.items()
        if zone["data_status"] != "pending_verification"
    }


def get_zones_needing_verification():
    return {
        zone_id: zone
        for zone_id, zone in KARNATAKA_ZONES.items()
        if zone["data_status"] in [
            "historical_source_documented",
            "historical_source_documented_partial"
        ]
    }
