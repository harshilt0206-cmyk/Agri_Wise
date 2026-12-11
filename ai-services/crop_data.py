
# AgriWise - Master Crop Database
# Karnataka-first crop catalogue
#
# This file stores crop names and category mappings only.
# Detailed crop information will be stored in crop_profiles.py.
# Crop suitability and financial calculations will be handled separately.
#
# Crop names are canonical: aliases are not counted as separate crops.

CROP_DATABASE = {

    "vegetables": [
        "Tomato",
        "Brinjal",
        "Chilli",
        "Capsicum",
        "Potato",
        "Onion",
        "Garlic",
        "Cabbage",
        "Cauliflower",
        "Carrot",
        "Radish",
        "Beetroot",
        "Okra",
        "French Beans",
        "Cluster Beans",
        "Cowpea",
        "Green Peas",
        "Cucumber",
        "Pumpkin",
        "Bottle Gourd",
        "Bitter Gourd",
        "Ridge Gourd",
        "Snake Gourd",
        "Drumstick",
        "Amaranth"
    ],

    "fruits": [
        "Mango",
        "Banana",
        "Papaya",
        "Guava",
        "Pomegranate",
        "Grapes",
        "Orange",
        "Sweet Lime",
        "Lemon",
        "Sapota",
        "Jackfruit",
        "Pineapple",
        "Watermelon",
        "Muskmelon",
        "Custard Apple"
    ],

    "grains_and_millets": [
        "Rice",
        "Wheat",
        "Maize",
        "Ragi",
        "Jowar",
        "Bajra",
        "Foxtail Millet",
        "Little Millet",
        "Kodo Millet",
        "Barnyard Millet",
        "Proso Millet",
        "Oats",
        "Barley",
        "Brown Top Millet",
        "Sorghum"
    ],

    "pulses": [
        "Toor Dal",
        "Green Gram",
        "Black Gram",
        "Chickpea",
        "Horse Gram",
        "Cowpea",
        "Field Bean",
        "Lentil",
        "Moth Bean",
        "Field Pea",
        "Red Cowpea",
        "Bengal Gram",
        "Rajma",
        "Lablab Bean",
        "Pigeon Pea"
    ],

    "oilseeds": [
        "Groundnut",
        "Sunflower",
        "Sesame",
        "Soybean",
        "Mustard",
        "Castor",
        "Safflower",
        "Linseed",
        "Niger Seed",
        "Canola",
        "Perilla",
        "Oil Palm",
        "Coconut",
        "Flaxseed",
        "Tung"
    ],

    "spices": [
        "Turmeric",
        "Ginger",
        "Black Pepper",
        "Cardamom",
        "Coriander",
        "Cumin",
        "Fenugreek",
        "Red Chilli",
        "Clove",
        "Nutmeg",
        "Cinnamon",
        "Fennel",
        "Ajwain",
        "Garlic",
        "Vanilla"
    ],

    "plantation_crops": [
        "Coconut",
        "Arecanut",
        "Coffee",
        "Tea",
        "Rubber",
        "Cocoa",
        "Cashew",
        "Oil Palm",
        "Betel Leaf",
        "Black Pepper",
        "Vanilla",
        "Cardamom",
        "Clove",
        "Nutmeg",
        "Cinnamon"
    ],

    "commercial_crops": [
        "Sugarcane",
        "Cotton",
        "Jute",
        "Bamboo",
        "Tobacco",
        "Sunn Hemp",
        "Ramie",
        "Industrial Hemp",
        "Flax",
        "Kenaf",
        "Roselle",
        "Vetiver",
        "Palmarosa",
        "Lemongrass",
        "Citronella"
    ],

    "flowers": [
        "Marigold",
        "Rose",
        "Jasmine",
        "Chrysanthemum",
        "Tuberose",
        "Gerbera",
        "Carnation",
        "Lily",
        "Orchid",
        "Crossandra",
        "Aster",
        "Gladiolus",
        "Hibiscus",
        "Anthurium",
        "Bird of Paradise"
    ],

    "fodder_crops": [
        "Napier Grass",
        "Fodder Maize",
        "Fodder Sorghum",
        "Lucerne",
        "Berseem",
        "Fodder Cowpea",
        "Fodder Oats",
        "Fodder Bajra",
        "Guinea Grass",
        "Stylo",
        "Hedge Lucerne",
        "Desmanthus",
        "Para Grass",
        "Rhodes Grass",
        "Fodder Sunflower"
    ],

    "trees_and_multipurpose_crops": [
        "Teak",
        "Sandalwood",
        "Mahogany",
        "Melia Dubia",
        "Silver Oak",
        "Neem",
        "Eucalyptus",
        "Casuarina",
        "Pongamia",
        "Tamarind",
        "Amla",
        "Jamun",
        "Moringa",
        "Bamboo",
        "Honge"
    ]
}


# Helper functions

def get_crops_by_category(category):
    """Return crops belonging to a category."""
    return CROP_DATABASE.get(category, [])


def get_all_categories():
    """Return all crop categories."""
    return list(CROP_DATABASE.keys())


def get_all_unique_crops():
    """Return unique crop names across all categories."""
    unique_crops = set()

    for crops in CROP_DATABASE.values():
        unique_crops.update(crops)

    return sorted(unique_crops)


def get_crop_count():
    """Return category counts and total unique crop count."""
    category_counts = {
        category: len(crops)
        for category, crops in CROP_DATABASE.items()
    }

    return {
        "category_counts": category_counts,
        "total_category_entries": sum(category_counts.values()),
        "total_unique_crops": len(get_all_unique_crops())
    }


if __name__ == "__main__":
    print("AgriWise Crop Database")
    print("----------------------")

    for category, crops in CROP_DATABASE.items():
        print(f"{category}: {len(crops)} crops")

    print("----------------------")
    print("Summary:", get_crop_count())
