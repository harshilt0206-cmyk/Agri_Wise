
# AgriWise - Karnataka Taluk to Agro-Climatic Zone Mapping
#
# Historical reference:
# KSNDMC, Department of Revenue, Government of Karnataka
# Drought Vulnerability Assessment in Karnataka, 2017
#
# Taluk names and boundaries must be checked against current
# administrative records before production use.

from agro_climatic_zones import KARNATAKA_ZONES


# Format:
# "Zone ID": {
#     "District": ["Taluk 1", "Taluk 2"]
# }

ZONE_TALUKS = {

    "zone_1": {
        "Kalaburagi": ["Aland", "Chincholi"],
        "Bidar": [
            "Bhalki", "Basavakalyan", "Bidar",
            "Humnabad", "Aurad"
        ]
    },

    "zone_2": {
        "Raichur": ["Raichur", "Deodurga", "Manvi"],
        "Kalaburagi": [
            "Afzalpur", "Chitapur", "Kalaburagi",
            "Jewargi", "Sedam"
        ],
        "Yadgir": ["Shorapur", "Shahapur", "Yadgir"]
    },

    "zone_3": {
        "Davangere": ["Harapanahalli"],
        "Ballari": [
            "Ballari", "H.B. Halli", "Hadagali",
            "Hospet", "Kudligi", "Sandur", "Siruguppa"
        ],
        "Koppal": [
            "Gangavathi", "Koppal", "Kushtagi", "Yelbarga"
        ],
        "Raichur": ["Lingasugur", "Sindhanur"],
        "Belagavi": [
            "Ramdurg", "Gokak", "Raibag",
            "Soundatti", "Athani"
        ],
        "Bagalkote": [
            "Badami", "Bagalkote", "Hungund",
            "Jamakhandi", "Mudhol", "Bilgi"
        ],
        "Vijayapura": [
            "Basavana Bagewadi", "Vijayapura",
            "Indi", "Muddebihal", "Sindagi"
        ],
        "Gadag": ["Ron", "Naragund", "Gadag", "Mundargi"],
        "Dharwad": ["Navalgund"]
    },

    "zone_4": {
        "Tumakuru": [
            "Madhugiri", "Pavagada", "Koratagere",
            "C.N. Halli", "Sira", "Tiptur"
        ],
        "Chitradurga": [
            "Chitradurga", "Hiriyur", "Hosadurga",
            "Holalkere", "Molakalmuru", "Challakere"
        ],
        "Davangere": ["Davangere", "Harihara", "Jagalur"],
        "Hassan": ["Arasikere"],
        "Chikkamagaluru": ["Kadur"]
    },

    "zone_5": {
        "Bengaluru Urban": [
            "Anekal", "Bengaluru North",
            "Bengaluru South", "Bengaluru East"
        ],
        "Bengaluru Rural": [
            "Devanahalli", "Dodballapur",
            "Hosakote", "Nelamangala"
        ],
        "Ramanagara": [
            "Channapatna", "Kanakapura",
            "Magadi", "Ramanagara"
        ],
        "Kolar": [
            "Bangarpet", "Kolar", "Malur",
            "Mulbagal", "Srinivaspura"
        ],
        "Chikkaballapur": [
            "Bagepalli", "Chikkaballapur", "Chintamani",
            "Gudibanda", "Gauribidanur", "Sidlaghatta"
        ],
        "Tumakuru": ["Gubbi", "Tumakuru"]
    },

    "zone_6": {
        "Tumakuru": ["Turuvekere", "Kunigal"],
        "Chamarajanagar": [
            "Kollegal", "Chamarajanagar",
            "Yelandur", "Gundlupet"
        ],
        "Mysuru": [
            "K.R. Nagar", "T. Narasipur",
            "Mysuru", "Nanjangud"
        ],
        "Mandya": [
            "Nagamangala", "Srirangapatna", "Malavalli",
            "Maddur", "Mandya", "Pandavapura", "K.R. Pet"
        ],
        "Hassan": ["Channarayapatna", "Hassan"]
    },

    "zone_7": {
        "Davangere": ["Honnali", "Channagiri"],
        "Mysuru": ["H.D. Kote", "Hunsur", "Periyapatna"],
        "Shivamogga": [
            "Bhadravathi", "Shivamogga", "Shikaripur"
        ],
        "Hassan": [
            "Holenarasipura", "Alur", "Arkalgud", "Belur"
        ],
        "Chikkamagaluru": ["Tarikere"]
    },

    "zone_8": {
        "Belagavi": [
            "Hukkeri", "Chikkodi", "Bailhongal", "Belagavi"
        ],
        "Gadag": ["Shirahatti"],
        "Haveri": [
            "Haveri", "Shiggaon", "Savanur",
            "Byadgi", "Hirekerur", "Ranebennur"
        ],
        "Dharwad": ["Kundgol", "Hubli", "Dharwad"]
    },

    "zone_9": {
        "Belagavi": ["Khanapur"],
        "Haveri": ["Hangal"],
        "Dharwad": ["Kalghatgi"],
        "Shivamogga": [
            "Sorab", "Thirthahalli", "Sagar", "Hosanagar"
        ],
        "Hassan": ["Sakleshpur"],
        "Chikkamagaluru": [
            "Koppa", "Sringeri", "Mudigere",
            "Narasimharajapura", "Chikkamagaluru"
        ],
        "Kodagu": ["Virajpet", "Somwarpet", "Madikeri"],
        "Uttara Kannada": [
            "Sirsi", "Siddapur", "Yellapur",
            "Supa", "Haliyal", "Mundgod"
        ]
    },

    "zone_10": {
        "Dakshina Kannada": [
            "Bantwal", "Belthangady", "Mangaluru",
            "Puttur", "Sulya"
        ],
        "Udupi": ["Udupi", "Karkala", "Kundapur"],
        "Uttara Kannada": [
            "Karwar", "Kumta", "Honnavar",
            "Bhatkal", "Ankola"
        ]
    }
}


# Convert the zone-wise data into a searchable dictionary.
TALUK_ZONE_MAPPING = {}

for zone_id, districts in ZONE_TALUKS.items():

    for district, taluks in districts.items():

        for taluk in taluks:

            key = (district.lower(), taluk.lower())

            TALUK_ZONE_MAPPING[key] = zone_id


def get_zone_by_taluk(district, taluk):
    """Find the agro-climatic zone using district and taluk."""

    key = (district.strip().lower(), taluk.strip().lower())

    zone_id = TALUK_ZONE_MAPPING.get(key)

    if zone_id is None:
        return None

    return KARNATAKA_ZONES.get(zone_id)


def get_all_taluk_mappings():
    return TALUK_ZONE_MAPPING


def get_taluks_by_zone(zone_id):
    """Return district-wise taluks for a zone."""

    return ZONE_TALUKS.get(zone_id, {})


def get_zone_id_by_taluk(district, taluk):
    key = (district.strip().lower(), taluk.strip().lower())
    return TALUK_ZONE_MAPPING.get(key)
