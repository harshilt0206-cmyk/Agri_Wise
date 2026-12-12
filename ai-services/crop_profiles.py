
# ============================================================
# AgriWise - Detailed Crop Profiles
# Karnataka-first agricultural knowledge base
# ============================================================

from crop_data import CROP_DATABASE


# ------------------------------------------------------------
# 1. COMMON PROFILE TEMPLATE
# ------------------------------------------------------------

def create_crop_profile(crop_name, categories):

    return {
        "crop_name": crop_name,
        "category": categories,

        # Basic crop information
        "description": None,
        "crop_type": None,

        # Soil requirements
        "soil_types": [],
        "soil_ph_min": None,
        "soil_ph_max": None,

        # Climate and water
        "water_requirement": "unknown",
        "irrigation_type": [],
        "rainfall_range_mm": None,
        "temperature_range_c": None,

        # Cultivation
        "growing_seasons": [],
        "sowing_months": [],
        "harvesting_months": [],
        "duration_days": None,
        "labour_requirement": "unknown",
        "investment_level": "unknown",

        # Karnataka suitability
        "agro_climatic_zones": [],
        "suitable_districts": [],
        "marketing_locations": [],

        # Per-acre financial information
        "cost_per_acre": {
            "land_preparation": None,
            "seeds_or_seedlings": None,
            "manure_and_fertilizers": None,
            "labour": None,
            "irrigation": None,
            "plant_protection": None,
            "harvesting": None,
            "transport_and_marketing": None,
            "other_expenses": None,
            "total_cost": None
        },

        "yield_per_acre_quintals": None,
        "expected_selling_price_per_quintal": None,
        "expected_gross_revenue": None,
        "expected_profit_or_loss": None,

        # Historical report information
        "historical_data": [],

        # Risk and recommendation information
        "risk_level": "unknown",
        "major_risks": [],
        "suitable_farmer_conditions": [],

        # Data quality and provenance
        "data_status": "estimated_pending",
        "source_name": [],
        "source_year": [],
        "assumptions": [],
        "last_updated": None
    }


# ------------------------------------------------------------
# 2. AUTOMATICALLY CREATE PROFILES FOR ALL CROPS
# ------------------------------------------------------------

CROP_PROFILES = {}

for category, crops in CROP_DATABASE.items():

    for crop in crops:

        if crop not in CROP_PROFILES:

            CROP_PROFILES[crop] = create_crop_profile(
                crop_name=crop,
                categories=[category]
            )

        else:

            if category not in CROP_PROFILES[crop]["category"]:
                CROP_PROFILES[crop]["category"].append(category)


# ------------------------------------------------------------
# 3. HISTORICAL DATA FROM UPLOADED KARNATAKA REPORT
# ------------------------------------------------------------
#
# Source:
# Karnataka Agriculture Price Commission
# Perspective Report - December 2016
# Annexure 2: Break-Up of Cost of Cultivation and Return
# in Karnataka: 2015-16
#
# IMPORTANT:
# These are historical 2015-16 values.
# They must NOT be treated as current costs or prices.
#
# Cost C3 includes rental value of land and managerial cost.
# All financial values below are Rupees per acre.
# ------------------------------------------------------------


# ------------------------------------------------------------
# 3. AGRICULTURAL DESCRIPTIONS FOR ALL CROPS
# ------------------------------------------------------------
#
# These are general agricultural descriptions based on
# agricultural knowledge. They are not yield or suitability
# claims for a particular Karnataka district.
#
# Each unique crop has one description, even if it belongs
# to multiple categories.
# ------------------------------------------------------------

CROP_DESCRIPTIONS = {

    # VEGETABLES

    "Tomato": "A widely cultivated fruit vegetable used fresh and in sauces, puree, juice and food processing. It is an important commercial crop with frequent harvesting.",

    "Brinjal": "A warm-season vegetable grown for its edible fruits. It is used in curries, frying and other regional dishes and can be harvested over multiple pickings.",

    "Chilli": "A commercial spice and vegetable crop grown for green and dried fruits. It is used for flavour, colour and pungency in food and processing.",

    "Capsicum": "A vegetable crop producing green, red, yellow or other coloured sweet peppers. It is used in fresh markets, salads, cooking and food processing.",

    "Potato": "A tuber crop used as a staple food and in chips, fries, starch and other processed products. It requires suitable soil drainage and quality planting tubers.",

    "Onion": "A bulb vegetable used widely in cooking and food processing. It is marketed fresh and can be stored after proper curing and drying.",

    "Garlic": "A bulb crop valued for its strong flavour and culinary and traditional uses. It is sold as fresh bulbs, dried cloves and processed products.",

    "Cabbage": "A leafy vegetable grown for its compact edible head. It is consumed fresh, cooked, pickled and used in commercial food preparation.",

    "Cauliflower": "A cool-season vegetable cultivated for its edible flower head, commonly called the curd. It is sold fresh and used in cooking and processing.",

    "Carrot": "A root vegetable grown for its edible orange, red or other coloured roots. It is consumed fresh, cooked and processed into juice and other products.",

    "Radish": "A fast-growing root vegetable cultivated for its crisp edible roots and leaves. It is used fresh, cooked and in pickles.",

    "Beetroot": "A root vegetable grown for its coloured edible roots and nutritious leaves. It is used in salads, cooking, juice and food processing.",

    "Okra": "A warm-season vegetable grown for its tender green pods, commonly called ladies' finger. Pods are harvested repeatedly for fresh markets.",

    "French Beans": "A legume vegetable grown for its tender green pods. It is marketed fresh and used in cooking, freezing and food processing.",

    "Cluster Beans": "A drought-tolerant legume vegetable grown for tender pods and seeds. Its seeds are also an industrial source of guar gum.",

    "Cowpea": "A multipurpose legume cultivated for green pods, dry seeds and sometimes fodder. It can contribute to soil fertility through biological nitrogen fixation.",

    "Green Peas": "A cool-season legume grown for its immature green seeds. It is consumed fresh, frozen, canned and in cooked dishes.",

    "Cucumber": "A warm-season cucurbit crop grown for its fresh edible fruits. It is consumed raw, in salads, pickles and beverages.",

    "Pumpkin": "A cucurbit vegetable grown for its mature fruits, seeds and sometimes tender shoots. Fruits can be stored and used in cooking and processing.",

    "Bottle Gourd": "A climbing cucurbit crop cultivated for its tender elongated fruits. It is used in curries and other cooked dishes.",

    "Bitter Gourd": "A climbing vegetable crop producing bitter edible fruits. It is used in cooking and traditional food preparations and requires regular harvesting.",

    "Ridge Gourd": "A climbing cucurbit vegetable grown for its tender ridged fruits. Mature dried fruits may also provide natural fibre used as loofah.",

    "Snake Gourd": "A climbing vegetable crop producing long, narrow fruits. Tender fruits are used in curries and other cooked preparations.",

    "Drumstick": "A multipurpose tree crop cultivated for edible pods, leaves and flowers. It is used as a vegetable and for nutrition-oriented food products.",

    "Amaranth": "A fast-growing leafy vegetable cultivated for edible leaves and tender stems. Some varieties are also grown for edible seeds.",


    # FRUITS

    "Mango": "A tropical fruit tree cultivated for its sweet fruits. Mangoes are sold fresh and processed into pulp, juice, pickles, dried products and desserts.",

    "Banana": "A tropical fruit crop grown for bunches of edible fruits. Leaves, flowers and pseudostems also have food and other uses.",

    "Papaya": "A fast-growing tropical fruit crop producing fruits used both ripe and unripe. It is also cultivated for papain, a useful plant enzyme.",

    "Guava": "A hardy tropical fruit tree producing vitamin-rich fruits. Guava is sold fresh and processed into juice, jelly, pulp and other products.",

    "Pomegranate": "A dry-region fruit crop grown for its red, seed-filled fruits. It is marketed fresh and used for juice and processed products.",

    "Grapes": "A perennial fruit vine cultivated for table grapes, raisins and processing. It requires suitable training, pruning and disease management.",

    "Orange": "A citrus fruit tree producing juicy fruits used fresh and for juice and processing. Commercial production depends on suitable climate and orchard management.",

    "Sweet Lime": "A citrus fruit tree producing mildly flavoured fruits. It is commonly marketed fresh and used for juice.",

    "Lemon": "A citrus tree cultivated for acidic fruits used in beverages, cooking, pickles and food processing. Fruits are harvested in multiple rounds.",

    "Sapota": "A tropical fruit tree producing sweet brown fruits. It is consumed fresh and used in milk-based drinks and desserts.",

    "Jackfruit": "A large tropical tree producing edible fruits with fleshy bulbs and seeds. It is used ripe, unripe and in processed food products.",

    "Pineapple": "A tropical fruit crop grown for its edible compound fruit. It is consumed fresh and processed into juice, canned products and preserves.",

    "Watermelon": "A warm-season cucurbit fruit crop producing large, water-rich fruits. It is commonly sold fresh, especially during hot weather.",

    "Muskmelon": "A warm-season melon crop producing aromatic sweet fruits. It is marketed fresh and used in desserts and beverages.",

    "Custard Apple": "A tropical and subtropical fruit tree producing sweet segmented fruits. It is consumed fresh and used in pulp and dessert products.",


    # GRAINS AND MILLETS

    "Rice": "A major cereal crop cultivated for paddy, which is milled into rice for human consumption. It is grown under irrigated and rainfed systems.",

    "Wheat": "A major cereal crop grown for grain used in flour, bread, chapati and other food products. It is generally cultivated in cooler growing periods.",

    "Maize": "A versatile cereal crop used for food, animal feed, poultry feed and industrial processing. Green cobs and mature grain are both marketed.",

    "Ragi": "A nutritious small millet, also called finger millet, grown for grain used in flour, porridge and traditional foods. It is valued for its adaptability.",

    "Jowar": "A drought-tolerant cereal, also known as sorghum, cultivated for grain and fodder. Its grain is used in flour and traditional foods.",

    "Bajra": "A hardy pearl millet cultivated in relatively dry regions. Its grain is used for food and its stalks can be used as livestock fodder.",

    "Foxtail Millet": "A short-duration small millet grown for nutritious grain. It is used in traditional foods and as an alternative to major cereals.",

    "Little Millet": "A small millet cultivated for grain in rainfed farming systems. It is used in rice-like preparations, porridge and other foods.",

    "Kodo Millet": "A hardy small millet grown mainly in rainfed conditions. Its grain is used in traditional foods and millet-based products.",

    "Barnyard Millet": "A short-duration millet cultivated for edible grain. It is used in porridge and other food preparations and can suit some rainfed systems.",

    "Proso Millet": "A short-duration cereal millet grown for small edible grains. It is used in food products and sometimes as bird feed.",

    "Oats": "A cereal crop cultivated for grain, fodder and forage. Grain is used in breakfast foods and livestock feed.",

    "Barley": "A cereal crop grown for grain used in animal feed, food and malting industries. It is generally suited to cooler growing conditions.",

    "Brown Top Millet": "A small millet cultivated for grain and sometimes fodder. It is grown in rainfed systems and used in traditional millet foods.",

    "Sorghum": "A cereal crop grown for grain, fodder and industrial uses. It is drought tolerant and is also known by the regional name jowar.",


    # PULSES

    "Toor Dal": "A pulse crop commonly known as pigeon pea or red gram. Its dry seeds are split and processed into dal, an important protein-rich food.",

    "Green Gram": "A short-duration pulse crop also known as mung bean. It is cultivated for green seeds, dry grain, sprouts and other food products.",

    "Black Gram": "A pulse crop also called urad bean. Its seeds are used in dal, fermented foods, batter and other traditional preparations.",

    "Chickpea": "A cool-season pulse crop also known as gram or chana. Its seeds are consumed whole, split or ground into flour.",

    "Horse Gram": "A hardy pulse crop adapted to relatively dry farming conditions. Its seeds are used in traditional foods and animal feed.",

    "Cowpea": "A multipurpose legume cultivated for dry seeds, green pods and fodder. It is useful in mixed farming and crop rotation systems.",

    "Field Bean": "A legume crop cultivated for edible green pods and mature seeds. It is used in regional dishes and can be grown as a pulse or vegetable.",

    "Lentil": "A cool-season pulse crop producing small edible seeds. It is used in soups, dal and other protein-rich foods.",

    "Moth Bean": "A drought-adapted pulse crop grown mainly in dry regions. Its seeds and sprouts are used as food.",

    "Field Pea": "A cool-season pulse crop cultivated for dry seeds and sometimes green pods. It is used in food preparations and animal feed.",

    "Red Cowpea": "A cowpea type grown for coloured dry seeds and sometimes tender pods. It is used as a pulse and in traditional foods.",

    "Bengal Gram": "A common name for chickpea, a pulse cultivated for whole seeds, split dal and gram flour. It is an important food legume.",

    "Rajma": "A common bean cultivated for its kidney-shaped seeds. The dried beans are cooked thoroughly and used in curries and other dishes.",

    "Lablab Bean": "A legume crop also known as hyacinth bean or field bean in some regions. It is grown for edible pods, seeds and sometimes fodder.",

    "Pigeon Pea": "A perennial or annual pulse crop also called red gram or toor. It produces protein-rich seeds and can be used in intercropping systems.",


    # OILSEEDS

    "Groundnut": "An oilseed legume cultivated for underground pods containing edible kernels. It is used for cooking oil, food products and oil cake.",

    "Sunflower": "An oilseed crop grown for seeds used in edible oil production. Its seed meal can also be used in livestock feed.",

    "Sesame": "An oilseed crop producing small seeds rich in oil. Seeds are used in cooking, sweets, bakery products and oil extraction.",

    "Soybean": "An oilseed legume cultivated for protein- and oil-rich seeds. It is used in edible oil, food products, animal feed and industrial processing.",

    "Mustard": "An oilseed crop grown for seeds used in cooking oil and condiments. Leaves of some types are also consumed as vegetables.",

    "Castor": "An industrial oilseed crop cultivated for seeds containing castor oil. The oil is used in manufacturing and other industrial applications.",

    "Safflower": "An oilseed crop adapted to relatively dry conditions. Its seeds are used for edible oil and its flowers can be used as a natural colouring material.",

    "Linseed": "An oilseed crop also known as flaxseed. Its seeds are used for oil and food products, while its fibre types have textile applications.",

    "Niger Seed": "A small oilseed crop cultivated for seeds used in edible oil and bird feed. It is grown in some rainfed farming systems.",

    "Canola": "A low-erucic-acid oilseed type of rapeseed developed for edible oil production. Its meal can be used as livestock feed.",

    "Perilla": "An aromatic oilseed and herb crop cultivated for seeds and leaves. Its seeds are used for oil and its leaves in some cuisines.",

    "Oil Palm": "A tropical perennial oil crop producing fruit bunches from which palm oil and palm kernel oil are extracted. It requires suitable warm conditions and water.",

    "Coconut": "A perennial palm cultivated for nuts, copra, coconut oil, tender water, fibre and other products. Different parts of the palm have commercial uses.",

    "Flaxseed": "The seed of flax, cultivated for edible oil, food ingredients and industrial uses. Fibre-producing flax is also used in textile production.",

    "Tung": "A perennial oil tree cultivated for seeds containing industrial drying oil. It is a specialised tree crop rather than a common food oilseed.",


    # SPICES

    "Turmeric": "A rhizome crop cultivated for its yellow-orange underground stems. It is used as a spice, colouring ingredient and in traditional products.",

    "Ginger": "A rhizome crop grown for its aromatic underground stems. It is used fresh, dried, powdered, pickled and in food processing.",

    "Black Pepper": "A climbing perennial spice vine producing pepper berries. The dried berries are used as a widely traded seasoning spice.",

    "Cardamom": "A perennial spice crop producing aromatic capsules containing small seeds. It is used in food, beverages and flavouring products.",

    "Coriander": "An annual herb cultivated for aromatic leaves and seeds. Both are used in cooking, spice mixtures and food processing.",

    "Cumin": "An annual spice crop grown for aromatic seeds used in seasoning, spice blends and food preparation.",

    "Fenugreek": "An annual herb grown for edible leaves and aromatic seeds. It is used as a leafy vegetable, spice and ingredient in traditional foods.",

    "Red Chilli": "A chilli crop cultivated for mature red fruits that are dried and processed into spice powder, flakes and other products.",

    "Clove": "An evergreen spice tree cultivated for unopened flower buds that are harvested and dried. Cloves are used as a strong aromatic seasoning.",

    "Nutmeg": "A tropical evergreen tree producing seeds and their surrounding aril, known as nutmeg and mace. Both are valuable spices.",

    "Cinnamon": "A tropical tree cultivated for its aromatic inner bark. Dried bark is used as a spice and flavouring ingredient.",

    "Fennel": "An aromatic herb cultivated for seeds used as a spice and digestive ingredient. Tender leaves and stems may also be consumed.",

    "Ajwain": "An aromatic seed spice crop used in seasoning and traditional food preparations. Its seeds have a strong thyme-like flavour.",

    "Vanilla": "A climbing orchid cultivated for its aromatic pods, which are cured to develop vanilla flavour. It requires support and careful pollination and curing.",


    # PLANTATION CROPS

    "Arecanut": "A perennial palm cultivated for its nuts, which are processed and marketed for chewing and other traditional uses. It is commonly grown in humid regions.",

    "Coffee": "A perennial plantation crop cultivated for berries containing coffee beans. Beans are processed, dried, roasted and marketed for beverages.",

    "Tea": "A perennial plantation crop grown for young leaves and shoots. These are processed into black, green and other tea products.",

    "Rubber": "A tropical tree crop cultivated for latex tapped from its bark. Latex is processed into natural rubber for industrial products.",

    "Cocoa": "A tropical tree crop producing pods containing cocoa beans. Beans are fermented and processed into cocoa powder, butter and chocolate.",

    "Cashew": "A tropical tree crop producing cashew nuts and cashew apples. Nuts are processed for food and the shell provides industrial cashew nut shell liquid.",

    "Betel Leaf": "A climbing vine cultivated for its aromatic leaves. Leaves are harvested repeatedly and marketed for culinary and traditional uses.",


    # COMMERCIAL CROPS

    "Sugarcane": "A long-duration commercial grass cultivated for sugar-rich stalks. It is processed into sugar, jaggery, ethanol and other products.",

    "Cotton": "A fibre crop cultivated for seed cotton, from which lint and cottonseed are separated. Lint is used in textiles and seed for oil and feed products.",

    "Jute": "A bast fibre crop cultivated for stems that provide natural fibre. Fibre is used in sacks, ropes, packaging and other products.",

    "Bamboo": "A fast-growing group of perennial grasses with woody stems. It is cultivated for construction, furniture, paper, crafts and other products.",

    "Tobacco": "A commercial leaf crop grown for cured leaves used in tobacco products. Cultivation and marketing are subject to applicable regulations.",

    "Sunn Hemp": "A fast-growing fibre and green-manure legume. It is cultivated for natural fibre, biomass and improvement of soil organic matter.",

    "Ramie": "A perennial fibre crop cultivated for strong natural bast fibre from its stems. Fibre is used in textiles and specialised materials.",

    "Industrial Hemp": "A fibre and seed crop cultivated for industrial materials and other regulated uses. Its cultivation is subject to local legal requirements.",

    "Flax": "A crop cultivated for fibre from stems and seeds used for linseed oil. Fibre flax is used in linen and other textile products.",

    "Kenaf": "A fast-growing fibre crop cultivated for stems used in paper, cordage and composite materials.",

    "Roselle": "A plant cultivated for edible calyces, leaves and fibre. Its calyces are used in beverages, preserves and food products.",

    "Vetiver": "A perennial aromatic grass grown for its deep roots, which are used to produce essential oil and for soil and slope stabilisation.",

    "Palmarosa": "An aromatic grass cultivated for essential oil rich in geraniol. The oil is used in perfumery, cosmetics and fragrance products.",

    "Lemongrass": "An aromatic grass cultivated for leaves used in essential oil extraction and herbal beverages. Its oil is used in fragrances and related products.",

    "Citronella": "An aromatic grass cultivated for essential oil used in fragrance and insect-repellent formulations.",


    # FLOWERS

    "Marigold": "A flowering crop cultivated for decorative blooms and loose flowers. It is marketed for garlands, festivals, religious uses and natural pigments.",

    "Rose": "A perennial flowering shrub cultivated for cut flowers, loose flowers, fragrance and ornamental landscaping.",

    "Jasmine": "A flowering shrub or climber grown for fragrant flowers. Flowers are sold for garlands, religious uses, perfumery and decoration.",

    "Chrysanthemum": "A flowering crop cultivated for cut flowers and loose blooms. It is marketed for decoration, bouquets and floral arrangements.",

    "Tuberose": "A flowering plant grown for long spikes of highly fragrant white flowers. It is used in garlands, decoration and perfume production.",

    "Gerbera": "A commercial cut-flower crop producing colourful daisy-like blooms. It is commonly grown under protected cultivation for flower markets.",

    "Carnation": "A commercial cut-flower crop producing long-lasting blooms in different colours. It is grown for bouquets and floral arrangements.",

    "Lily": "An ornamental bulbous flowering crop producing attractive blooms. It is marketed as cut flowers and used in gardens and landscaping.",

    "Orchid": "A diverse group of ornamental flowering plants cultivated for distinctive blooms. Commercial production often uses specialised nursery and protected conditions.",

    "Crossandra": "A flowering plant cultivated for colourful blooms used in garlands and traditional decoration. It is grown in gardens and commercial flower plots.",

    "Aster": "An ornamental flowering crop producing daisy-like blooms. It is grown for loose flowers, garlands and cut-flower markets.",

    "Gladiolus": "A bulbous ornamental crop producing tall flower spikes. It is grown commercially for cut flowers and decorative arrangements.",

    "Hibiscus": "A flowering shrub cultivated for ornamental blooms. Flowers and leaves also have traditional uses in some food, hair-care and cultural preparations.",

    "Anthurium": "A tropical ornamental crop producing distinctive colourful spathes and foliage. It is commonly grown under protected conditions for cut flowers and pots.",

    "Bird of Paradise": "An ornamental perennial producing distinctive bird-shaped flowers. It is cultivated for premium cut flowers and landscaping.",


    # FODDER CROPS

    "Napier Grass": "A high-biomass perennial fodder grass cultivated for repeated green fodder harvests. It is commonly cut and fed to livestock.",

    "Fodder Maize": "Maize cultivated specifically for green fodder or silage. It provides bulk feed for cattle and other livestock.",

    "Fodder Sorghum": "Sorghum cultivated for green fodder and silage. It is useful in livestock feeding systems, particularly in suitable rainfed regions.",

    "Lucerne": "A perennial legume fodder crop also known as alfalfa. It provides protein-rich green fodder and can be harvested repeatedly.",

    "Berseem": "A cool-season annual legume fodder crop. It produces nutritious green forage for dairy animals and other livestock.",

    "Fodder Cowpea": "Cowpea cultivated mainly for green biomass and livestock feed. It provides protein-rich fodder and can be used in crop mixtures.",

    "Fodder Oats": "Oats cultivated for green forage, hay or silage. It is used as a cool-season feed crop for livestock.",

    "Fodder Bajra": "Pearl millet cultivated for green fodder and sometimes silage. It is useful in livestock systems in warm and relatively dry regions.",

    "Guinea Grass": "A perennial tropical grass cultivated for repeated green fodder harvests. It is used for cut-and-carry livestock feeding.",

    "Stylo": "A perennial tropical forage legume grown for grazing, hay and soil improvement. It can be useful in suitable dryland pasture systems.",

    "Hedge Lucerne": "A perennial forage legume grown for repeated cutting and green fodder. It can also be used in hedgerows and agroforestry systems.",

    "Desmanthus": "A perennial forage legume cultivated for protein-rich livestock feed and pasture improvement. It can contribute nitrogen to farming systems.",

    "Para Grass": "A tropical perennial grass grown in moist and wet areas for green fodder. It is used for grazing and cut-and-carry feeding.",

    "Rhodes Grass": "A perennial forage grass cultivated for hay, grazing and green fodder. It is useful in suitable pasture and livestock systems.",

    "Fodder Sunflower": "Sunflower cultivated for green biomass and livestock feed, often as part of fodder mixtures or silage systems.",


    # TREES AND MULTIPURPOSE CROPS

    "Teak": "A valuable tropical timber tree cultivated for durable wood used in furniture, construction and joinery. It is a long-term forestry investment.",

    "Sandalwood": "A valuable aromatic tree cultivated for fragrant heartwood and oil. It requires long-term management and compliance with applicable regulations.",

    "Mahogany": "A timber tree cultivated for high-value wood used in furniture, joinery and interior products. Returns generally require a long growing period.",

    "Melia Dubia": "A fast-growing multipurpose timber tree cultivated for wood used in plywood, packing and related industries. It requires suitable site and market planning.",

    "Silver Oak": "A tall multipurpose tree used for timber, shade and as a support tree in some plantation systems. Its suitability depends on local growing conditions.",

    "Neem": "A hardy multipurpose tree valued for shade, timber, seeds and leaves. Neem seed products are used in traditional and agricultural applications.",

    "Eucalyptus": "A group of fast-growing trees cultivated for pulpwood, poles, timber and fuelwood. Species and water suitability must be assessed locally.",

    "Casuarina": "A fast-growing tree cultivated for poles, fuelwood, shelterbelts and coastal protection. Some species can grow in sandy and coastal environments.",

    "Pongamia": "A multipurpose leguminous tree, also called karanja or honge in regional usage. Its seeds contain oil and the tree is used for shade and restoration.",

    "Tamarind": "A long-lived tree cultivated for sour edible pulp used in cooking and processing. It also provides shade, timber and other products.",

    "Amla": "A hardy fruit tree producing Indian gooseberry. Fruits are used fresh and processed into pickles, preserves, powders and traditional products.",

    "Jamun": "A tropical fruit tree producing dark purple edible fruits. It is grown for fresh fruit, processed products, shade and biodiversity value.",

    "Moringa": "A fast-growing multipurpose tree cultivated for edible pods, leaves and flowers. It is used as a vegetable and for nutrition-oriented products.",

    "Honge": "A multipurpose tree commonly associated with Pongamia pinnata. It provides shade, timber and oil-rich seeds and can be used in agroforestry."
}


# ------------------------------------------------------------
# 4. APPLY DESCRIPTIONS TO ALL CROP PROFILES
# ------------------------------------------------------------

for crop_name, description in CROP_DESCRIPTIONS.items():

    if crop_name in CROP_PROFILES:
        CROP_PROFILES[crop_name]["description"] = description
        CROP_PROFILES[crop_name]["description_status"] = (
            "GENERAL_AGRICULTURAL_DESCRIPTION"
        )


# Identify crops still missing a description

CROPS_WITHOUT_DESCRIPTIONS = [
    crop_name
    for crop_name, profile in CROP_PROFILES.items()
    if not profile.get("description")
]

# ------------------------------------------------------------
# 4. PROFILE ACCESS FUNCTIONS
# ------------------------------------------------------------

# ============================================================
# AGRIWISE - KARNATAKA VEGETABLE CULTIVATION PROFILES
# 25 vegetable crops
#
# All cultivation and financial figures in this section are
# prototype estimates, not verified current market quotations.
# Financial values are indicative per-acre ranges in INR.
# ============================================================

VEGETABLE_DETAILS = {

    "Tomato": {
        "soil": ["Red loamy soil", "Sandy loam", "Well-drained loam"],
        "ph": [6.0, 7.5],
        "water": "Medium to high",
        "rainfall": [600, 1200],
        "temperature": [18, 30],
        "seasons": ["Kharif", "Rabi", "Summer with irrigation"],
        "duration": [90, 120],
        "districts": ["Kolar", "Chikkaballapur", "Bengaluru Rural", "Mandya", "Hassan"],
        "zones": ["Eastern Dry Zone", "Southern Dry Zone", "Central Dry Zone"],
        "markets": ["Kolar APMC", "Bengaluru", "Chikkaballapur", "Ramanagara"],
        "irrigation": ["Drip irrigation", "Furrow irrigation"],
        "cost": [65000, 110000],
        "yield": [100, 180],
        "price": [800, 2000],
        "risk": "High",
        "risks": ["Price fluctuation", "Fruit borer", "Early and late blight", "Irregular rainfall"]
    },

    "Brinjal": {
        "soil": ["Sandy loam", "Red loam", "Clay loam"],
        "ph": [5.5, 7.5],
        "water": "Medium",
        "rainfall": [600, 1200],
        "temperature": [20, 32],
        "seasons": ["Kharif", "Rabi", "Summer with irrigation"],
        "duration": [120, 180],
        "districts": ["Kolar", "Mandya", "Mysuru", "Hassan", "Dharwad"],
        "zones": ["Eastern Dry Zone", "Southern Dry Zone", "Northern Transition Zone"],
        "markets": ["Mysuru", "Bengaluru", "Mandya", "Dharwad"],
        "irrigation": ["Drip irrigation", "Furrow irrigation"],
        "cost": [45000, 85000],
        "yield": [70, 120],
        "price": [1000, 2500],
        "risk": "Medium to high",
        "risks": ["Shoot and fruit borer", "Bacterial wilt", "Market price variation"]
    },

    "Chilli": {
        "soil": ["Black soil", "Red loam", "Well-drained sandy loam"],
        "ph": [6.0, 7.5],
        "water": "Medium",
        "rainfall": [600, 1000],
        "temperature": [20, 30],
        "seasons": ["Kharif", "Rabi"],
        "duration": [150, 210],
        "districts": ["Haveri", "Dharwad", "Gadag", "Ballari", "Raichur"],
        "zones": ["Northern Dry Zone", "Central Dry Zone", "Northern Transition Zone"],
        "markets": ["Byadgi", "Hubballi", "Gadag", "Raichur"],
        "irrigation": ["Drip irrigation", "Furrow irrigation"],
        "cost": [55000, 100000],
        "yield": [8, 25],
        "price": [5000, 15000],
        "risk": "High",
        "risks": ["Thrips", "Mites", "Leaf curl virus", "Drying and quality losses", "Price variation"]
    },

    "Capsicum": {
        "soil": ["Well-drained loam", "Sandy loam"],
        "ph": [5.5, 7.0],
        "water": "Medium to high",
        "rainfall": [600, 1000],
        "temperature": [18, 30],
        "seasons": ["Rabi", "Summer with irrigation"],
        "duration": [120, 180],
        "districts": ["Bengaluru Rural", "Chikkaballapur", "Kolar", "Hassan", "Mysuru"],
        "zones": ["Eastern Dry Zone", "Southern Dry Zone", "Southern Transition Zone"],
        "markets": ["Bengaluru", "Kolar", "Mysuru", "Hassan"],
        "irrigation": ["Drip irrigation"],
        "cost": [90000, 180000],
        "yield": [80, 160],
        "price": [1200, 3000],
        "risk": "High",
        "risks": ["Thrips", "Fruit rot", "Temperature stress", "Quality rejection"]
    },

    "Potato": {
        "soil": ["Sandy loam", "Loam", "Well-drained red soil"],
        "ph": [5.0, 6.5],
        "water": "Medium",
        "rainfall": [500, 1000],
        "temperature": [15, 25],
        "seasons": ["Kharif", "Rabi"],
        "duration": [90, 120],
        "districts": ["Hassan", "Chikkaballapur", "Kolar", "Belagavi", "Chikkamagaluru"],
        "zones": ["Southern Transition Zone", "Eastern Dry Zone", "Northern Transition Zone"],
        "markets": ["Hassan", "Bengaluru", "Belagavi", "Chikkaballapur"],
        "irrigation": ["Sprinkler irrigation", "Furrow irrigation"],
        "cost": [75000, 130000],
        "yield": [70, 120],
        "price": [800, 2000],
        "risk": "High",
        "risks": ["Late blight", "Seed tuber cost", "Storage losses", "Price fluctuations"]
    },

    "Onion": {
        "soil": ["Red loam", "Black soil", "Sandy loam"],
        "ph": [6.0, 7.5],
        "water": "Medium",
        "rainfall": [500, 1000],
        "temperature": [13, 30],
        "seasons": ["Kharif", "Rabi", "Late Kharif"],
        "duration": [100, 150],
        "districts": ["Dharwad", "Gadag", "Belagavi", "Chitradurga", "Chikkaballapur"],
        "zones": ["Northern Dry Zone", "Central Dry Zone", "Eastern Dry Zone"],
        "markets": ["Hubballi", "Dharwad", "Gadag", "Bengaluru"],
        "irrigation": ["Drip irrigation", "Furrow irrigation"],
        "cost": [45000, 85000],
        "yield": [50, 100],
        "price": [700, 2500],
        "risk": "High",
        "risks": ["Price volatility", "Bulb rot", "Storage losses", "Unseasonal rain"]
    },

    "Garlic": {
        "soil": ["Sandy loam", "Loam", "Well-drained clay loam"],
        "ph": [5.5, 7.5],
        "water": "Medium",
        "rainfall": [500, 900],
        "temperature": [12, 25],
        "seasons": ["Rabi"],
        "duration": [120, 180],
        "districts": ["Belagavi", "Dharwad", "Haveri", "Chitradurga"],
        "zones": ["Northern Transition Zone", "Central Dry Zone"],
        "markets": ["Belagavi", "Hubballi", "Dharwad", "Bengaluru"],
        "irrigation": ["Drip irrigation", "Furrow irrigation"],
        "cost": [70000, 130000],
        "yield": [20, 50],
        "price": [3000, 9000],
        "risk": "Medium to high",
        "risks": ["Seed clove cost", "Purple blotch", "Bulb rot", "Storage losses"]
    },

    "Cabbage": {
        "soil": ["Loam", "Sandy loam", "Clay loam"],
        "ph": [6.0, 7.5],
        "water": "Medium to high",
        "rainfall": [600, 1200],
        "temperature": [15, 25],
        "seasons": ["Rabi", "Winter"],
        "duration": [90, 120],
        "districts": ["Kolar", "Chikkaballapur", "Hassan", "Mysuru", "Belagavi"],
        "zones": ["Eastern Dry Zone", "Southern Transition Zone", "Northern Transition Zone"],
        "markets": ["Bengaluru", "Kolar", "Mysuru", "Belagavi"],
        "irrigation": ["Drip irrigation", "Sprinkler irrigation"],
        "cost": [45000, 85000],
        "yield": [100, 180],
        "price": [500, 1500],
        "risk": "Medium",
        "risks": ["Diamondback moth", "Head splitting", "Black rot", "Price fluctuation"]
    },

    "Cauliflower": {
        "soil": ["Loam", "Sandy loam", "Clay loam"],
        "ph": [6.0, 7.5],
        "water": "Medium to high",
        "rainfall": [600, 1200],
        "temperature": [15, 25],
        "seasons": ["Rabi", "Winter"],
        "duration": [90, 130],
        "districts": ["Kolar", "Chikkaballapur", "Hassan", "Mysuru", "Belagavi"],
        "zones": ["Eastern Dry Zone", "Southern Transition Zone", "Northern Transition Zone"],
        "markets": ["Bengaluru", "Kolar", "Mysuru", "Belagavi"],
        "irrigation": ["Drip irrigation", "Sprinkler irrigation"],
        "cost": [50000, 95000],
        "yield": [80, 150],
        "price": [700, 1800],
        "risk": "Medium to high",
        "risks": ["Black rot", "Curd discolouration", "Diamondback moth", "Heat stress"]
    },

    "Carrot": {
        "soil": ["Sandy loam", "Loose loam"],
        "ph": [5.5, 7.0],
        "water": "Medium",
        "rainfall": [500, 1000],
        "temperature": [15, 25],
        "seasons": ["Rabi", "Winter"],
        "duration": [90, 120],
        "districts": ["Kolar", "Chikkaballapur", "Hassan", "Mysuru"],
        "zones": ["Eastern Dry Zone", "Southern Transition Zone"],
        "markets": ["Bengaluru", "Kolar", "Mysuru"],
        "irrigation": ["Drip irrigation", "Sprinkler irrigation"],
        "cost": [45000, 80000],
        "yield": [80, 140],
        "price": [800, 2000],
        "risk": "Medium",
        "risks": ["Root forking", "Poor germination", "Leaf blight", "Price fluctuation"]
    },

    "Radish": {
        "soil": ["Sandy loam", "Loose loam"],
        "ph": [5.5, 7.0],
        "water": "Medium",
        "rainfall": [500, 1000],
        "temperature": [10, 25],
        "seasons": ["Rabi", "Winter", "Mild summer"],
        "duration": [40, 70],
        "districts": ["Kolar", "Bengaluru Rural", "Mysuru", "Hassan"],
        "zones": ["Eastern Dry Zone", "Southern Dry Zone"],
        "markets": ["Bengaluru", "Mysuru", "Kolar"],
        "irrigation": ["Drip irrigation", "Sprinkler irrigation"],
        "cost": [25000, 50000],
        "yield": [50, 100],
        "price": [600, 1500],
        "risk": "Low to medium",
        "risks": ["Root cracking", "Pest damage", "Heat-related quality loss"]
    },

    "Beetroot": {
        "soil": ["Sandy loam", "Loam"],
        "ph": [6.0, 7.5],
        "water": "Medium",
        "rainfall": [500, 1000],
        "temperature": [15, 25],
        "seasons": ["Rabi", "Winter"],
        "duration": [60, 100],
        "districts": ["Kolar", "Chikkaballapur", "Mysuru", "Hassan"],
        "zones": ["Eastern Dry Zone", "Southern Transition Zone"],
        "markets": ["Bengaluru", "Mysuru", "Kolar"],
        "irrigation": ["Drip irrigation", "Sprinkler irrigation"],
        "cost": [30000, 60000],
        "yield": [60, 110],
        "price": [700, 1800],
        "risk": "Low to medium",
        "risks": ["Leaf spot", "Root cracking", "Market oversupply"]
    },

    "Okra": {
        "soil": ["Sandy loam", "Red loam", "Well-drained clay loam"],
        "ph": [6.0, 7.5],
        "water": "Medium",
        "rainfall": [500, 1000],
        "temperature": [22, 35],
        "seasons": ["Kharif", "Rabi", "Summer"],
        "duration": [90, 120],
        "districts": ["Kolar", "Mandya", "Mysuru", "Hassan", "Ballari"],
        "zones": ["Eastern Dry Zone", "Southern Dry Zone", "Central Dry Zone"],
        "markets": ["Bengaluru", "Mysuru", "Mandya", "Kolar"],
        "irrigation": ["Drip irrigation", "Furrow irrigation"],
        "cost": [35000, 70000],
        "yield": [40, 80],
        "price": [1000, 2500],
        "risk": "Medium",
        "risks": ["Yellow vein mosaic virus", "Fruit borer", "Jassids", "Price variation"]
    },

    "French Beans": {
        "soil": ["Sandy loam", "Loam"],
        "ph": [5.5, 7.0],
        "water": "Medium",
        "rainfall": [600, 1200],
        "temperature": [15, 27],
        "seasons": ["Rabi", "Winter", "Summer with irrigation"],
        "duration": [60, 100],
        "districts": ["Kolar", "Chikkaballapur", "Hassan", "Mysuru", "Bengaluru Rural"],
        "zones": ["Eastern Dry Zone", "Southern Transition Zone"],
        "markets": ["Bengaluru", "Kolar", "Mysuru"],
        "irrigation": ["Drip irrigation", "Furrow irrigation"],
        "cost": [40000, 80000],
        "yield": [40, 80],
        "price": [1500, 3500],
        "risk": "Medium",
        "risks": ["Rust", "Pod borer", "Anthracnose", "Price fluctuation"]
    },

    "Cluster Beans": {
        "soil": ["Sandy loam", "Red soil", "Well-drained loam"],
        "ph": [6.0, 8.0],
        "water": "Low to medium",
        "rainfall": [300, 800],
        "temperature": [25, 35],
        "seasons": ["Kharif", "Summer with irrigation"],
        "duration": [90, 120],
        "districts": ["Ballari", "Raichur", "Koppal", "Chitradurga", "Tumakuru"],
        "zones": ["Northern Dry Zone", "Central Dry Zone", "Eastern Dry Zone"],
        "markets": ["Ballari", "Raichur", "Koppal", "Bengaluru"],
        "irrigation": ["Drip irrigation", "Protective irrigation"],
        "cost": [25000, 55000],
        "yield": [25, 60],
        "price": [1200, 3000],
        "risk": "Medium",
        "risks": ["Pod borer", "Waterlogging", "Irregular rainfall", "Market variation"]
    },

    "Cowpea": {
        "soil": ["Sandy loam", "Red loam", "Well-drained soil"],
        "ph": [5.5, 7.5],
        "water": "Low to medium",
        "rainfall": [400, 900],
        "temperature": [20, 32],
        "seasons": ["Kharif", "Summer"],
        "duration": [60, 100],
        "districts": ["Mysuru", "Mandya", "Tumakuru", "Chitradurga", "Raichur"],
        "zones": ["Southern Dry Zone", "Central Dry Zone", "Northern Dry Zone"],
        "markets": ["Mysuru", "Mandya", "Bengaluru", "Raichur"],
        "irrigation": ["Protective irrigation", "Drip irrigation"],
        "cost": [20000, 45000],
        "yield": [25, 60],
        "price": [1500, 3500],
        "risk": "Low to medium",
        "risks": ["Aphids", "Pod borers", "Water stress"]
    },

    "Green Peas": {
        "soil": ["Loam", "Sandy loam"],
        "ph": [6.0, 7.5],
        "water": "Medium",
        "rainfall": [500, 900],
        "temperature": [10, 25],
        "seasons": ["Rabi", "Winter"],
        "duration": [80, 120],
        "districts": ["Belagavi", "Hassan", "Chikkamagaluru", "Mysuru"],
        "zones": ["Northern Transition Zone", "Southern Transition Zone"],
        "markets": ["Belagavi", "Mysuru", "Bengaluru"],
        "irrigation": ["Drip irrigation", "Furrow irrigation"],
        "cost": [40000, 75000],
        "yield": [30, 70],
        "price": [1500, 3500],
        "risk": "Medium",
        "risks": ["Powdery mildew", "Pod borer", "Heat stress"]
    },

    "Cucumber": {
        "soil": ["Sandy loam", "Well-drained loam"],
        "ph": [5.5, 7.0],
        "water": "Medium to high",
        "rainfall": [500, 1000],
        "temperature": [20, 32],
        "seasons": ["Kharif", "Rabi", "Summer"],
        "duration": [50, 80],
        "districts": ["Kolar", "Bengaluru Rural", "Mysuru", "Mandya", "Hassan"],
        "zones": ["Eastern Dry Zone", "Southern Dry Zone"],
        "markets": ["Bengaluru", "Kolar", "Mysuru", "Mandya"],
        "irrigation": ["Drip irrigation"],
        "cost": [30000, 65000],
        "yield": [60, 120],
        "price": [600, 1800],
        "risk": "Medium",
        "risks": ["Fruit fly", "Downy mildew", "Powdery mildew", "Price variation"]
    },

    "Pumpkin": {
        "soil": ["Sandy loam", "Loam", "Well-drained red soil"],
        "ph": [5.5, 7.5],
        "water": "Medium",
        "rainfall": [500, 1000],
        "temperature": [20, 32],
        "seasons": ["Kharif", "Summer"],
        "duration": [90, 120],
        "districts": ["Mysuru", "Mandya", "Tumakuru", "Kolar", "Hassan"],
        "zones": ["Southern Dry Zone", "Eastern Dry Zone", "Central Dry Zone"],
        "markets": ["Mysuru", "Mandya", "Bengaluru"],
        "irrigation": ["Drip irrigation", "Furrow irrigation"],
        "cost": [25000, 50000],
        "yield": [60, 120],
        "price": [500, 1500],
        "risk": "Medium",
        "risks": ["Fruit fly", "Powdery mildew", "Fruit rot", "Market oversupply"]
    },

    "Bottle Gourd": {
        "soil": ["Sandy loam", "Loam"],
        "ph": [6.0, 7.5],
        "water": "Medium to high",
        "rainfall": [500, 1000],
        "temperature": [20, 32],
        "seasons": ["Kharif", "Rabi", "Summer"],
        "duration": [70, 100],
        "districts": ["Mysuru", "Mandya", "Kolar", "Tumakuru", "Hassan"],
        "zones": ["Southern Dry Zone", "Eastern Dry Zone"],
        "markets": ["Mysuru", "Mandya", "Bengaluru"],
        "irrigation": ["Drip irrigation", "Furrow irrigation"],
        "cost": [30000, 60000],
        "yield": [70, 130],
        "price": [600, 1600],
        "risk": "Medium",
        "risks": ["Fruit fly", "Powdery mildew", "Fruit rot", "Price variation"]
    },

    "Bitter Gourd": {
        "soil": ["Sandy loam", "Well-drained loam"],
        "ph": [5.5, 7.0],
        "water": "Medium to high",
        "rainfall": [600, 1000],
        "temperature": [22, 32],
        "seasons": ["Kharif", "Rabi", "Summer"],
        "duration": [90, 120],
        "districts": ["Kolar", "Mysuru", "Mandya", "Hassan", "Bengaluru Rural"],
        "zones": ["Eastern Dry Zone", "Southern Dry Zone"],
        "markets": ["Bengaluru", "Mysuru", "Kolar", "Mandya"],
        "irrigation": ["Drip irrigation"],
        "cost": [45000, 85000],
        "yield": [40, 80],
        "price": [1500, 3500],
        "risk": "Medium to high",
        "risks": ["Fruit fly", "Downy mildew", "Powdery mildew", "Market fluctuation"]
    },

    "Ridge Gourd": {
        "soil": ["Sandy loam", "Loam"],
        "ph": [6.0, 7.5],
        "water": "Medium",
        "rainfall": [500, 1000],
        "temperature": [20, 32],
        "seasons": ["Kharif", "Rabi", "Summer"],
        "duration": [90, 120],
        "districts": ["Kolar", "Mysuru", "Mandya", "Tumakuru", "Hassan"],
        "zones": ["Eastern Dry Zone", "Southern Dry Zone"],
        "markets": ["Bengaluru", "Mysuru", "Mandya"],
        "irrigation": ["Drip irrigation"],
        "cost": [35000, 70000],
        "yield": [40, 80],
        "price": [1200, 3000],
        "risk": "Medium",
        "risks": ["Fruit fly", "Powdery mildew", "Poor fruit quality"]
    },

    "Snake Gourd": {
        "soil": ["Sandy loam", "Loam"],
        "ph": [5.5, 7.5],
        "water": "Medium",
        "rainfall": [500, 1000],
        "temperature": [22, 32],
        "seasons": ["Kharif", "Rabi", "Summer"],
        "duration": [90, 120],
        "districts": ["Mysuru", "Mandya", "Kolar", "Hassan"],
        "zones": ["Southern Dry Zone", "Eastern Dry Zone"],
        "markets": ["Mysuru", "Bengaluru", "Mandya"],
        "irrigation": ["Drip irrigation", "Furrow irrigation"],
        "cost": [35000, 70000],
        "yield": [40, 90],
        "price": [1000, 2500],
        "risk": "Medium",
        "risks": ["Fruit fly", "Powdery mildew", "Water stress"]
    },

    "Drumstick": {
        "soil": ["Sandy loam", "Red soil", "Well-drained loam"],
        "ph": [6.0, 8.0],
        "water": "Low to medium",
        "rainfall": [400, 1000],
        "temperature": [20, 35],
        "seasons": ["Rainy season planting", "Irrigated planting"],
        "duration": [180, 365],
        "districts": ["Mysuru", "Mandya", "Tumakuru", "Chitradurga", "Ballari"],
        "zones": ["Southern Dry Zone", "Central Dry Zone", "Eastern Dry Zone"],
        "markets": ["Mysuru", "Bengaluru", "Mandya", "Tumakuru"],
        "irrigation": ["Drip irrigation", "Protective irrigation"],
        "cost": [35000, 80000],
        "yield": [30, 100],
        "price": [1500, 4000],
        "risk": "Medium",
        "risks": ["Pod fly", "Fruit borers", "Wind damage", "Market fluctuations"]
    },

    "Amaranth": {
        "soil": ["Loam", "Sandy loam", "Well-drained garden soil"],
        "ph": [5.5, 7.5],
        "water": "Medium",
        "rainfall": [500, 1000],
        "temperature": [20, 35],
        "seasons": ["Year-round with irrigation", "Kharif", "Rabi"],
        "duration": [25, 60],
        "districts": ["Bengaluru Rural", "Kolar", "Mysuru", "Mandya", "Hassan"],
        "zones": ["Eastern Dry Zone", "Southern Dry Zone"],
        "markets": ["Bengaluru", "Mysuru", "Mandya", "Kolar"],
        "irrigation": ["Sprinkler irrigation", "Drip irrigation"],
        "cost": [18000, 40000],
        "yield": [30, 80],
        "price": [1000, 3000],
        "risk": "Low to medium",
        "risks": ["Leaf spot", "Leaf-eating insects", "Short shelf life", "Market oversupply"]
    }
}


# ------------------------------------------------------------
# APPLY VEGETABLE DATA TO CROP PROFILES
# ------------------------------------------------------------

# Estimated cost distribution:
# These percentages are prototype assumptions and should
# eventually be replaced by crop- and district-specific budgets.

VEGETABLE_COST_SHARES = {
    "land_preparation": 0.08,
    "seeds_or_seedlings": 0.12,
    "manure_and_fertilizers": 0.18,
    "labour": 0.28,
    "irrigation": 0.07,
    "plant_protection": 0.10,
    "harvesting": 0.09,
    "transport_and_marketing": 0.05,
    "other_expenses": 0.03
}


def build_estimated_cost_breakdown(cost_range):
    """
    Creates a low and high per-acre cost breakdown.
    All amounts are estimated prototype values.
    """

    low_total, high_total = cost_range

    breakdown = {}

    for expense, share in VEGETABLE_COST_SHARES.items():
        breakdown[expense] = {
            "low": round(low_total * share),
            "high": round(high_total * share)
        }

    breakdown["total_cost"] = {
        "low": low_total,
        "high": high_total
    }

    return breakdown


for crop_name, data in VEGETABLE_DETAILS.items():

    if crop_name not in CROP_PROFILES:
        continue

    profile = CROP_PROFILES[crop_name]

    profile["soil_types"] = data["soil"]
    profile["soil_ph_min"] = data["ph"][0]
    profile["soil_ph_max"] = data["ph"][1]

    profile["water_requirement"] = data["water"]
    profile["rainfall_range_mm"] = data["rainfall"]
    profile["temperature_range_c"] = data["temperature"]

    profile["growing_seasons"] = data["seasons"]
    profile["duration_days"] = data["duration"]

    profile["irrigation_type"] = data["irrigation"]

    profile["suitable_districts"] = data["districts"]
    profile["agro_climatic_zones"] = data["zones"]
    profile["marketing_locations"] = data["markets"]

    profile["cost_per_acre"] = build_estimated_cost_breakdown(
        data["cost"]
    )

    profile["yield_per_acre_quintals"] = data["yield"]
    profile["expected_selling_price_per_quintal"] = data["price"]

    # Revenue range: low yield x low price; high yield x high price.
    low_revenue = data["yield"][0] * data["price"][0]
    high_revenue = data["yield"][1] * data["price"][1]

    profile["expected_gross_revenue"] = {
        "low": low_revenue,
        "high": high_revenue
    }

    # Conservative range: low revenue minus high cost;
    # optimistic range: high revenue minus low cost.
    profile["expected_profit_or_loss"] = {
        "low": low_revenue - data["cost"][1],
        "high": high_revenue - data["cost"][0]
    }

    profile["risk_level"] = data["risk"]
    profile["major_risks"] = data["risks"]

    profile["data_status"] = "ESTIMATED"
    profile["source_name"].append(
        "AgriWise prototype agricultural estimate"
    )
    profile["assumptions"].append(
        "Cultivation and financial values are indicative "
        "estimates, not verified current district-level data."
    )


# ------------------------------------------------------------
# VEGETABLE DATA COMPLETION AUDIT
# ------------------------------------------------------------

VEGETABLES_WITH_MISSING_DATA = []

for crop_name in CROP_DATABASE.get("vegetables", []):

    profile = CROP_PROFILES.get(crop_name, {})

    required_fields = [
        "description",
        "soil_types",
        "soil_ph_min",
        "soil_ph_max",
        "water_requirement",
        "rainfall_range_mm",
        "temperature_range_c",
        "growing_seasons",
        "duration_days",
        "suitable_districts",
        "agro_climatic_zones",
        "marketing_locations",
        "cost_per_acre",
        "yield_per_acre_quintals",
        "expected_selling_price_per_quintal",
        "expected_gross_revenue",
        "expected_profit_or_loss",
        "major_risks"
    ]

    missing = [
        field for field in required_fields
        if not profile.get(field)
    ]

    if missing:
        VEGETABLES_WITH_MISSING_DATA.append({
            "crop": crop_name,
            "missing_fields": missing
        })

def get_crop_profile(crop_name):
    """
    Return the detailed profile of a crop.
    Returns None if the crop does not exist.
    """

    return CROP_PROFILES.get(crop_name)


def get_all_crop_profiles():
    """
    Return all crop profiles.
    """

    return CROP_PROFILES


def get_crops_by_category(category):
    """
    Return all crop profiles belonging to a category.
    """

    if category not in CROP_DATABASE:
        return {}

    return {
        crop: CROP_PROFILES[crop]
        for crop in CROP_DATABASE[category]
        if crop in CROP_PROFILES
    }


def get_unverified_crops():
    """
    Return crops that do not yet have verified
    agricultural profiles.
    """

    return [
        crop_name
        for crop_name, profile in CROP_PROFILES.items()
        if profile["data_status"] != "verified"
    ]


def get_crops_with_historical_data():
    """
    Return crops having historical report data.
    """

    return {
        crop_name: profile["historical_data"]
        for crop_name, profile in CROP_PROFILES.items()
        if profile["historical_data"]
    }


def get_profile_summary():
    """
    Return crop database statistics.
    """

    total_crops = len(CROP_PROFILES)

    historical_count = sum(
        1
        for profile in CROP_PROFILES.values()
        if profile["historical_data"]
    )

    return {
        "total_unique_crops": total_crops,
        "crops_with_historical_data": historical_count,
        "crops_pending_data": total_crops - historical_count
    }


# ============================================================
# AGRIWISE - FRUIT CROP PROFILES
# 15 Karnataka-oriented fruit crops
# Financial values are indicative prototype estimates in INR.
# Price unit: INR per quintal (100 kg).
# Yield unit: quintals per acre.
# ============================================================

FRUIT_DETAILS = {

    "Mango": {
        "description": "A tropical fruit tree producing sweet fruits used fresh and for pulp, juice, pickles and processing.",
        "soil": ["Red loam", "Lateritic soil", "Well-drained sandy loam"],
        "ph": [5.5, 7.5],
        "water": "Low to medium after establishment; regular irrigation for young plants",
        "rainfall": [600, 1500],
        "temperature": [24, 35],
        "seasons": ["Monsoon planting", "Irrigated planting"],
        "duration": [180, 365],
        "bearing_years": [4, 7],
        "districts": ["Kolar", "Chikkaballapur", "Ramanagara", "Mysuru", "Dharwad", "Vijayapura"],
        "zones": ["Eastern Dry Zone", "Southern Dry Zone", "Northern Dry Zone", "Central Dry Zone"],
        "markets": ["Kolar", "Bengaluru", "Ramanagara", "Mysuru", "Hubballi"],
        "irrigation": ["Drip irrigation", "Basin irrigation"],
        "cost": [35000, 75000],
        "yield": [30, 80],
        "price": [2500, 6000],
        "risk": "Medium to high",
        "risks": ["Mango hopper", "Powdery mildew", "Fruit fly", "Irregular flowering", "Price fluctuation"],
        "cost_basis": "Indicative annual maintenance and harvesting cost for a bearing orchard; initial orchard establishment excluded."
    },

    "Banana": {
        "description": "A tropical fruit crop grown for edible bunches. Leaves, flowers and pseudostems also have commercial and household uses.",
        "soil": ["Deep loam", "Alluvial soil", "Well-drained clay loam"],
        "ph": [6.0, 7.5],
        "water": "High",
        "rainfall": [1000, 2500],
        "temperature": [20, 35],
        "seasons": ["Year-round with irrigation", "Monsoon planting"],
        "duration": [300, 420],
        "bearing_years": [1, 1],
        "districts": ["Chamarajanagar", "Mysuru", "Mandya", "Belagavi", "Bagalkot", "Shivamogga"],
        "zones": ["Southern Dry Zone", "Southern Transition Zone", "Northern Transition Zone", "Malnad Zone"],
        "markets": ["Mysuru", "Bengaluru", "Chamarajanagar", "Belagavi", "Hubballi"],
        "irrigation": ["Drip irrigation", "Basin irrigation"],
        "cost": [90000, 160000],
        "yield": [120, 250],
        "price": [1000, 2500],
        "risk": "Medium to high",
        "risks": ["Fusarium wilt", "Sigatoka leaf disease", "Wind damage", "Water stress", "Market fluctuation"],
        "cost_basis": "Indicative cost for one crop cycle, including planting material, crop maintenance and harvest."
    },

    "Papaya": {
        "description": "A fast-growing tropical fruit crop producing fruits consumed ripe or unripe. It is also cultivated for papain.",
        "soil": ["Sandy loam", "Red loam", "Well-drained loam"],
        "ph": [6.0, 7.5],
        "water": "Medium to high; sensitive to waterlogging",
        "rainfall": [600, 1500],
        "temperature": [22, 35],
        "seasons": ["Monsoon planting", "Year-round with irrigation"],
        "duration": [240, 365],
        "bearing_years": [8, 12],
        "districts": ["Kolar", "Chikkaballapur", "Tumakuru", "Mysuru", "Mandya", "Hassan"],
        "zones": ["Eastern Dry Zone", "Southern Dry Zone", "Central Dry Zone"],
        "markets": ["Bengaluru", "Kolar", "Mysuru", "Tumakuru"],
        "irrigation": ["Drip irrigation"],
        "cost": [65000, 120000],
        "yield": [100, 220],
        "price": [800, 2200],
        "risk": "High",
        "risks": ["Papaya ring spot virus", "Root rot", "Mealybug", "Wind damage", "Price fluctuation"],
        "cost_basis": "Indicative cost for a commercial crop cycle; orchard establishment and replacement costs may vary."
    },

    "Guava": {
        "description": "A hardy fruit tree producing fruits consumed fresh and processed into juice, pulp, jelly and other products.",
        "soil": ["Red loam", "Sandy loam", "Well-drained clay loam"],
        "ph": [5.0, 7.5],
        "water": "Low to medium",
        "rainfall": [600, 1500],
        "temperature": [20, 35],
        "seasons": ["Monsoon planting", "Irrigated planting"],
        "duration": [180, 365],
        "bearing_years": [2, 4],
        "districts": ["Kolar", "Chikkaballapur", "Bengaluru Rural", "Mysuru", "Tumakuru"],
        "zones": ["Eastern Dry Zone", "Southern Dry Zone", "Central Dry Zone"],
        "markets": ["Bengaluru", "Kolar", "Mysuru", "Tumakuru"],
        "irrigation": ["Drip irrigation", "Basin irrigation"],
        "cost": [30000, 65000],
        "yield": [40, 100],
        "price": [1500, 4000],
        "risk": "Medium",
        "risks": ["Fruit fly", "Wilt", "Fruit canker", "Pruning requirement", "Market variation"],
        "cost_basis": "Indicative annual maintenance and harvesting cost for a bearing orchard; establishment excluded."
    },

    "Pomegranate": {
        "description": "A fruit crop suited to several dry and semi-arid environments. Its fruits are sold fresh and used for juice and processing.",
        "soil": ["Well-drained loam", "Sandy loam", "Light black soil"],
        "ph": [6.0, 8.0],
        "water": "Medium; controlled irrigation is important",
        "rainfall": [500, 1000],
        "temperature": [20, 38],
        "seasons": ["Monsoon planting", "Irrigated planting"],
        "duration": [180, 365],
        "bearing_years": [2, 3],
        "districts": ["Bagalkot", "Vijayapura", "Koppal", "Ballari", "Chitradurga", "Tumakuru"],
        "zones": ["Northern Dry Zone", "Central Dry Zone", "Eastern Dry Zone"],
        "markets": ["Bagalkot", "Vijayapura", "Bengaluru", "Hubballi"],
        "irrigation": ["Drip irrigation"],
        "cost": [55000, 110000],
        "yield": [35, 80],
        "price": [3000, 8000],
        "risk": "High",
        "risks": ["Bacterial blight", "Fruit cracking", "Thrips", "Wilt", "Export quality rejection"],
        "cost_basis": "Indicative annual cost for a bearing orchard; initial establishment and major rehabilitation excluded."
    },

    "Grapes": {
        "description": "A perennial fruit vine grown for table grapes, raisins and processing. It requires specialised training, pruning and canopy management.",
        "soil": ["Well-drained red loam", "Sandy loam", "Light black soil"],
        "ph": [6.0, 8.0],
        "water": "Medium to high",
        "rainfall": [500, 1000],
        "temperature": [15, 35],
        "seasons": ["Irrigated commercial production", "Region-specific pruning cycles"],
        "duration": [150, 210],
        "bearing_years": [2, 3],
        "districts": ["Vijayapura", "Bagalkot", "Belagavi", "Kolar", "Chikkaballapur"],
        "zones": ["Northern Dry Zone", "Central Dry Zone", "Eastern Dry Zone"],
        "markets": ["Vijayapura", "Bagalkot", "Bengaluru", "Belagavi"],
        "irrigation": ["Drip irrigation"],
        "cost": [100000, 200000],
        "yield": [60, 140],
        "price": [2500, 7000],
        "risk": "High",
        "risks": ["Downy mildew", "Powdery mildew", "Berry cracking", "Residue management", "Market quality rejection"],
        "cost_basis": "Indicative annual bearing-vineyard cost; trellis and initial establishment may require substantial additional investment."
    },

    "Orange": {
        "description": "A citrus fruit tree producing juicy fruits used fresh and for juice and processing.",
        "soil": ["Well-drained loam", "Sandy loam", "Red loam"],
        "ph": [5.5, 7.5],
        "water": "Medium",
        "rainfall": [700, 1500],
        "temperature": [15, 32],
        "seasons": ["Monsoon planting", "Irrigated planting"],
        "duration": [180, 365],
        "bearing_years": [4, 6],
        "districts": ["Kodagu", "Chikkamagaluru", "Hassan", "Shivamogga", "Belagavi"],
        "zones": ["Malnad Zone", "Southern Transition Zone", "Northern Transition Zone"],
        "markets": ["Mysuru", "Bengaluru", "Shivamogga", "Belagavi"],
        "irrigation": ["Drip irrigation", "Basin irrigation"],
        "cost": [40000, 85000],
        "yield": [30, 80],
        "price": [2000, 5000],
        "risk": "Medium to high",
        "risks": ["Citrus greening", "Citrus canker", "Fruit drop", "Nutrient deficiency"],
        "cost_basis": "Indicative annual maintenance and harvest cost for a bearing orchard; establishment excluded."
    },

    "Sweet Lime": {
        "description": "A citrus fruit tree producing mildly flavoured fruits commonly sold fresh and used for juice.",
        "soil": ["Sandy loam", "Red loam", "Well-drained loam"],
        "ph": [6.0, 8.0],
        "water": "Medium",
        "rainfall": [500, 1000],
        "temperature": [20, 35],
        "seasons": ["Monsoon planting", "Irrigated planting"],
        "duration": [180, 365],
        "bearing_years": [3, 5],
        "districts": ["Vijayapura", "Bagalkot", "Koppal", "Ballari", "Chitradurga"],
        "zones": ["Northern Dry Zone", "Central Dry Zone", "Eastern Dry Zone"],
        "markets": ["Vijayapura", "Bagalkot", "Hubballi", "Bengaluru"],
        "irrigation": ["Drip irrigation", "Basin irrigation"],
        "cost": [35000, 75000],
        "yield": [30, 80],
        "price": [1800, 4500],
        "risk": "Medium",
        "risks": ["Citrus greening", "Canker", "Fruit drop", "Water stress"],
        "cost_basis": "Indicative annual maintenance cost for a bearing orchard; establishment excluded."
    },

    "Lemon": {
        "description": "A citrus fruit tree producing acidic fruits used in beverages, cooking, pickles and processing.",
        "soil": ["Sandy loam", "Red loam", "Well-drained black soil"],
        "ph": [5.5, 8.0],
        "water": "Medium",
        "rainfall": [500, 1200],
        "temperature": [20, 35],
        "seasons": ["Monsoon planting", "Irrigated planting"],
        "duration": [180, 365],
        "bearing_years": [3, 5],
        "districts": ["Vijayapura", "Bagalkot", "Kolar", "Chikkaballapur", "Tumakuru"],
        "zones": ["Northern Dry Zone", "Eastern Dry Zone", "Central Dry Zone"],
        "markets": ["Bengaluru", "Vijayapura", "Bagalkot", "Kolar"],
        "irrigation": ["Drip irrigation", "Basin irrigation"],
        "cost": [35000, 75000],
        "yield": [35, 90],
        "price": [2000, 6000],
        "risk": "Medium",
        "risks": ["Citrus canker", "Citrus greening", "Leaf miner", "Price fluctuations"],
        "cost_basis": "Indicative annual maintenance cost for a bearing orchard; establishment excluded."
    },

    "Sapota": {
        "description": "A tropical evergreen fruit tree producing sweet brown fruits consumed fresh and used in desserts and beverages.",
        "soil": ["Deep sandy loam", "Red loam", "Well-drained alluvial soil"],
        "ph": [6.0, 8.0],
        "water": "Low to medium after establishment",
        "rainfall": [1000, 2000],
        "temperature": [22, 35],
        "seasons": ["Monsoon planting", "Irrigated planting"],
        "duration": [180, 365],
        "bearing_years": [4, 6],
        "districts": ["Kolar", "Chikkaballapur", "Bengaluru Rural", "Mysuru", "Tumakuru"],
        "zones": ["Eastern Dry Zone", "Southern Dry Zone", "Central Dry Zone"],
        "markets": ["Bengaluru", "Kolar", "Mysuru", "Tumakuru"],
        "irrigation": ["Drip irrigation", "Basin irrigation"],
        "cost": [30000, 65000],
        "yield": [40, 100],
        "price": [1500, 4000],
        "risk": "Medium",
        "risks": ["Fruit fly", "Leaf webber", "Fruit drop", "Post-harvest damage"],
        "cost_basis": "Indicative annual maintenance and harvest cost for a bearing orchard; establishment excluded."
    },

    "Jackfruit": {
        "description": "A large tropical tree producing fruits with edible bulbs and seeds. Fruits are used ripe, unripe and in processed products.",
        "soil": ["Deep loam", "Lateritic soil", "Red loam"],
        "ph": [5.5, 7.5],
        "water": "Low to medium after establishment",
        "rainfall": [1000, 2500],
        "temperature": [20, 35],
        "seasons": ["Monsoon planting"],
        "duration": [180, 365],
        "bearing_years": [5, 8],
        "districts": ["Shivamogga", "Uttara Kannada", "Dakshina Kannada", "Kodagu", "Hassan"],
        "zones": ["Malnad Zone", "Coastal Zone", "Southern Transition Zone"],
        "markets": ["Shivamogga", "Mangaluru", "Sirsi", "Mysuru", "Bengaluru"],
        "irrigation": ["Basin irrigation", "Protective irrigation"],
        "cost": [20000, 50000],
        "yield": [30, 100],
        "price": [1000, 3500],
        "risk": "Medium",
        "risks": ["Fruit borer", "Fruit rot", "Seasonal market access", "Bulky fruit transport"],
        "cost_basis": "Indicative annual maintenance and harvest cost for a bearing tree orchard; establishment excluded."
    },

    "Pineapple": {
        "description": "A tropical fruit crop producing compound fruits consumed fresh and processed into juice, canned products and preserves.",
        "soil": ["Sandy loam", "Lateritic soil", "Well-drained loam"],
        "ph": [4.5, 6.5],
        "water": "Medium",
        "rainfall": [1000, 2000],
        "temperature": [20, 32],
        "seasons": ["Monsoon planting", "Irrigated planting"],
        "duration": [450, 600],
        "bearing_years": [1, 2],
        "districts": ["Uttara Kannada", "Dakshina Kannada", "Kodagu", "Shivamogga", "Chikkamagaluru"],
        "zones": ["Coastal Zone", "Malnad Zone"],
        "markets": ["Mangaluru", "Sirsi", "Shivamogga", "Bengaluru"],
        "irrigation": ["Drip irrigation", "Sprinkler irrigation"],
        "cost": [70000, 130000],
        "yield": [80, 160],
        "price": [1200, 3000],
        "risk": "Medium",
        "risks": ["Mealybug wilt", "Heart rot", "Uneven fruit size", "Transport damage"],
        "cost_basis": "Indicative cost for a production cycle; planting material and ratoon management vary."
    },

    "Watermelon": {
        "description": "A warm-season cucurbit fruit crop producing large water-rich fruits sold mainly in fresh markets.",
        "soil": ["Sandy loam", "Loam", "Well-drained red soil"],
        "ph": [6.0, 7.5],
        "water": "Medium to high during fruit development",
        "rainfall": [400, 800],
        "temperature": [22, 35],
        "seasons": ["Rabi", "Summer", "Irrigated dry-season cultivation"],
        "duration": [80, 110],
        "bearing_years": [1, 1],
        "districts": ["Kolar", "Chikkaballapur", "Tumakuru", "Mysuru", "Mandya", "Ballari"],
        "zones": ["Eastern Dry Zone", "Southern Dry Zone", "Central Dry Zone"],
        "markets": ["Bengaluru", "Kolar", "Mysuru", "Tumakuru", "Mandya"],
        "irrigation": ["Drip irrigation", "Furrow irrigation"],
        "cost": [35000, 70000],
        "yield": [80, 160],
        "price": [500, 1600],
        "risk": "Medium to high",
        "risks": ["Fruit fly", "Fusarium wilt", "Powdery mildew", "Price crash during peak arrivals"],
        "cost_basis": "Indicative cost for one seasonal crop cycle."
    },

    "Muskmelon": {
        "description": "A warm-season melon crop producing sweet aromatic fruits marketed fresh and used in beverages and desserts.",
        "soil": ["Sandy loam", "Well-drained loam"],
        "ph": [6.0, 7.5],
        "water": "Medium; avoid excess moisture near maturity",
        "rainfall": [400, 800],
        "temperature": [22, 35],
        "seasons": ["Rabi", "Summer"],
        "duration": [80, 110],
        "bearing_years": [1, 1],
        "districts": ["Kolar", "Chikkaballapur", "Tumakuru", "Mysuru", "Mandya"],
        "zones": ["Eastern Dry Zone", "Southern Dry Zone", "Central Dry Zone"],
        "markets": ["Bengaluru", "Kolar", "Mysuru", "Tumakuru"],
        "irrigation": ["Drip irrigation"],
        "cost": [35000, 70000],
        "yield": [50, 110],
        "price": [800, 2200],
        "risk": "Medium to high",
        "risks": ["Powdery mildew", "Fruit fly", "Fruit cracking", "Market oversupply"],
        "cost_basis": "Indicative cost for one seasonal crop cycle."
    },

    "Custard Apple": {
        "description": "A tropical and subtropical fruit tree producing sweet segmented fruits consumed fresh and used for pulp and desserts.",
        "soil": ["Well-drained red soil", "Sandy loam", "Light black soil"],
        "ph": [6.0, 8.0],
        "water": "Low to medium; avoid waterlogging",
        "rainfall": [500, 1000],
        "temperature": [20, 35],
        "seasons": ["Monsoon planting"],
        "duration": [150, 240],
        "bearing_years": [3, 5],
        "districts": ["Chitradurga", "Tumakuru", "Ballari", "Chamarajanagar", "Vijayapura"],
        "zones": ["Central Dry Zone", "Eastern Dry Zone", "Northern Dry Zone"],
        "markets": ["Tumakuru", "Chitradurga", "Bengaluru", "Mysuru"],
        "irrigation": ["Protective irrigation", "Drip irrigation"],
        "cost": [20000, 50000],
        "yield": [20, 60],
        "price": [2000, 6000],
        "risk": "Medium",
        "risks": ["Fruit borer", "Pollination limitations", "Fruit cracking", "Short shelf life"],
        "cost_basis": "Indicative annual maintenance and harvest cost for a bearing orchard; establishment excluded."
    }
}


# ------------------------------------------------------------
# APPLY FRUIT PROFILES
# ------------------------------------------------------------

for crop_name, data in FRUIT_DETAILS.items():

    if crop_name not in CROP_PROFILES:
        continue

    profile = CROP_PROFILES[crop_name]

    profile["description"] = data["description"]
    profile["soil_types"] = data["soil"]
    profile["soil_ph_min"] = data["ph"][0]
    profile["soil_ph_max"] = data["ph"][1]

    profile["water_requirement"] = data["water"]
    profile["rainfall_range_mm"] = data["rainfall"]
    profile["temperature_range_c"] = data["temperature"]

    profile["growing_seasons"] = data["seasons"]
    profile["duration_days"] = data["duration"]
    profile["bearing_years"] = data["bearing_years"]

    profile["irrigation_type"] = data["irrigation"]

    profile["suitable_districts"] = data["districts"]
    profile["agro_climatic_zones"] = data["zones"]
    profile["marketing_locations"] = data["markets"]

    low_cost, high_cost = data["cost"]
    low_yield, high_yield = data["yield"]
    low_price, high_price = data["price"]

    profile["cost_per_acre"] = {
        "low": low_cost,
        "high": high_cost,
        "basis": data["cost_basis"],
        "currency": "INR"
    }

    profile["yield_per_acre_quintals"] = {
        "low": low_yield,
        "high": high_yield
    }

    profile["expected_selling_price_per_quintal"] = {
        "low": low_price,
        "high": high_price,
        "currency": "INR",
        "price_type": "Indicative farm-gate prototype estimate"
    }

    low_revenue = low_yield * low_price
    high_revenue = high_yield * high_price

    profile["expected_gross_revenue"] = {
        "low": low_revenue,
        "high": high_revenue,
        "currency": "INR"
    }

    profile["expected_profit_or_loss"] = {
        "low": low_revenue - high_cost,
        "high": high_revenue - low_cost,
        "currency": "INR",
        "warning": "Illustrative range, not a guaranteed return."
    }

    profile["risk_level"] = data["risk"]
    profile["major_risks"] = data["risks"]

    profile["data_status"] = "ESTIMATED_CROP_SPECIFIC_PROTOTYPE"

    profile.setdefault("source_name", [])
    profile.setdefault("assumptions", [])

    profile["source_name"].append(
        "AgriWise crop-specific prototype estimate"
    )

    profile["assumptions"].append(
        "Soil, climate, district, yield, cost and price ranges "
        "are indicative. Validate locally before farmer use."
    )

    profile["financial_estimate_scope"] = data["cost_basis"]
    profile["crop_specific_validation_required"] = True


# ------------------------------------------------------------
# FRUIT CATEGORY AUDIT
# ------------------------------------------------------------

FRUITS_WITH_MISSING_DATA = []

FRUIT_REQUIRED_FIELDS = [
    "description",
    "soil_types",
    "soil_ph_min",
    "soil_ph_max",
    "water_requirement",
    "rainfall_range_mm",
    "temperature_range_c",
    "growing_seasons",
    "duration_days",
    "bearing_years",
    "suitable_districts",
    "agro_climatic_zones",
    "marketing_locations",
    "cost_per_acre",
    "yield_per_acre_quintals",
    "expected_selling_price_per_quintal",
    "expected_gross_revenue",
    "expected_profit_or_loss",
    "major_risks"
]

for crop_name in FRUIT_DETAILS:

    profile = CROP_PROFILES.get(crop_name, {})

    missing = [
        field for field in FRUIT_REQUIRED_FIELDS
        if not profile.get(field)
    ]

    if missing:
        FRUITS_WITH_MISSING_DATA.append({
            "crop": crop_name,
            "missing_fields": missing
        })


if __name__ == "__main__":

    print("\nAGRIWISE FRUIT PROFILE AUDIT")
    print("=" * 40)

    print("Fruit profiles defined:", len(FRUIT_DETAILS))

    print(
        "Fruit profiles populated:",
        sum(
            1 for crop in FRUIT_DETAILS
            if crop in CROP_PROFILES
            and CROP_PROFILES[crop].get("cost_per_acre")
        )
    )

    print("Missing fruit data:", FRUITS_WITH_MISSING_DATA)

    print("\nMango profile:")
    print(CROP_PROFILES.get("Mango", {}))

    if not FRUITS_WITH_MISSING_DATA:
        print("\nSUCCESS: All 15 fruit profiles are populated.")


# ============================================================
# AGRIWISE - GRAINS AND MILLETS
# 15 catalogue entries, including crop aliases.
# All financial values are indicative prototype estimates.
# Currency: INR | Yield: quintals per acre
# ============================================================

GRAIN_DETAILS = {

    "Rice": {
        "description": "A major cereal crop cultivated for edible grain. Paddy is processed into rice and used as a staple food.",
        "soil": ["Clay loam", "Alluvial soil", "Loam"],
        "ph": [5.5, 7.5],
        "water": "High; water management is important",
        "rainfall": [1000, 2000],
        "temperature": [20, 35],
        "seasons": ["Kharif", "Rabi where irrigated"],
        "duration": [110, 160],
        "districts": ["Mandya", "Mysuru", "Raichur", "Koppal", "Ballari", "Shivamogga", "Udupi"],
        "zones": ["Southern Dry Zone", "Northern Dry Zone", "Malnad Zone", "Coastal Zone"],
        "markets": ["Mandya", "Mysuru", "Raichur", "Gangavathi", "Davangere"],
        "irrigation": ["Canal irrigation", "Basin irrigation", "Alternate wetting and drying"],
        "cost": [30000, 55000],
        "yield": [18, 35],
        "price": [1800, 2600],
        "risk": "Medium",
        "risks": ["Blast disease", "Bacterial leaf blight", "Water shortage", "Stem borer", "Price fluctuation"]
    },

    "Wheat": {
        "description": "A cool-season cereal cultivated for grain used in flour, bread, chapati and processed food.",
        "soil": ["Well-drained loam", "Clay loam", "Black soil"],
        "ph": [6.0, 7.5],
        "water": "Medium",
        "rainfall": [400, 900],
        "temperature": [10, 25],
        "seasons": ["Rabi"],
        "duration": [110, 150],
        "districts": ["Belagavi", "Bagalkot", "Vijayapura", "Dharwad", "Haveri"],
        "zones": ["Northern Dry Zone", "Northern Transition Zone"],
        "markets": ["Belagavi", "Dharwad", "Hubballi", "Bagalkot"],
        "irrigation": ["Sprinkler irrigation", "Furrow irrigation"],
        "cost": [22000, 38000],
        "yield": [8, 16],
        "price": [2200, 2800],
        "risk": "Medium",
        "risks": ["Rust diseases", "Terminal heat", "Aphids", "Moisture stress"]
    },

    "Maize": {
        "description": "A versatile cereal crop used for food, poultry and livestock feed, starch and industrial processing.",
        "soil": ["Red loam", "Black soil", "Well-drained loam"],
        "ph": [5.5, 7.5],
        "water": "Medium",
        "rainfall": [500, 1000],
        "temperature": [18, 35],
        "seasons": ["Kharif", "Rabi", "Summer where irrigated"],
        "duration": [90, 130],
        "districts": ["Davanagere", "Haveri", "Belagavi", "Ballari", "Koppal", "Chitradurga"],
        "zones": ["Central Dry Zone", "Northern Dry Zone", "Northern Transition Zone"],
        "markets": ["Davangere", "Haveri", "Ranebennur", "Koppal", "Hubballi"],
        "irrigation": ["Drip irrigation", "Furrow irrigation", "Rainfed cultivation"],
        "cost": [25000, 45000],
        "yield": [18, 32],
        "price": [1800, 2500],
        "risk": "Medium",
        "risks": ["Fall armyworm", "Stem borer", "Turcicum leaf blight", "Drought"]
    },

    "Ragi": {
        "description": "Finger millet is a nutritious millet rich in calcium and dietary fibre. It is used for flour, porridge and traditional foods.",
        "soil": ["Red sandy loam", "Red loam", "Lateritic soil"],
        "ph": [5.0, 7.5],
        "water": "Low to medium",
        "rainfall": [500, 1000],
        "temperature": [20, 30],
        "seasons": ["Kharif", "Rabi in suitable irrigated locations"],
        "duration": [100, 130],
        "districts": ["Tumakuru", "Ramanagara", "Chikkaballapur", "Bengaluru Rural", "Mysuru", "Hassan"],
        "zones": ["Eastern Dry Zone", "Southern Dry Zone", "Central Dry Zone"],
        "markets": ["Tumakuru", "Bengaluru", "Ramanagara", "Mysuru"],
        "irrigation": ["Rainfed", "Protective irrigation", "Sprinkler irrigation"],
        "cost": [18000, 32000],
        "yield": [6, 14],
        "price": [3000, 4500],
        "risk": "Low to medium",
        "risks": ["Blast disease", "Bird damage", "Weed competition", "Irregular rainfall"]
    },

    "Jowar": {
        "description": "Sorghum is a drought-tolerant cereal used for traditional food, fodder and industrial purposes.",
        "soil": ["Black soil", "Red loam", "Medium-deep soil"],
        "ph": [5.5, 8.0],
        "water": "Low to medium",
        "rainfall": [400, 800],
        "temperature": [25, 35],
        "seasons": ["Kharif", "Rabi"],
        "duration": [100, 140],
        "districts": ["Vijayapura", "Bagalkot", "Kalaburagi", "Raichur", "Ballari", "Dharwad"],
        "zones": ["Northern Dry Zone", "North Eastern Dry Zone", "Central Dry Zone"],
        "markets": ["Vijayapura", "Kalaburagi", "Raichur", "Hubballi"],
        "irrigation": ["Rainfed", "Protective irrigation"],
        "cost": [16000, 30000],
        "yield": [6, 14],
        "price": [2500, 4000],
        "risk": "Low to medium",
        "risks": ["Shoot fly", "Grain mould", "Bird damage", "Drought"]
    },

    "Bajra": {
        "description": "Pearl millet is a hardy cereal suitable for dryland farming and used for food and livestock feed.",
        "soil": ["Sandy loam", "Light black soil", "Red soil"],
        "ph": [5.5, 8.0],
        "water": "Low",
        "rainfall": [300, 700],
        "temperature": [25, 35],
        "seasons": ["Kharif"],
        "duration": [75, 100],
        "districts": ["Chitradurga", "Ballari", "Vijayapura", "Koppal", "Raichur"],
        "zones": ["Central Dry Zone", "Northern Dry Zone", "Eastern Dry Zone"],
        "markets": ["Ballari", "Chitradurga", "Raichur", "Koppal"],
        "irrigation": ["Rainfed", "Protective irrigation"],
        "cost": [14000, 27000],
        "yield": [5, 12],
        "price": [2200, 3500],
        "risk": "Low",
        "risks": ["Downy mildew", "Ergot", "Bird damage", "Drought"]
    },

    "Foxtail Millet": {
        "description": "A short-duration millet grown for nutritious grain and valued for dryland farming and diversified diets.",
        "soil": ["Red sandy loam", "Sandy loam", "Light black soil"],
        "ph": [5.5, 7.5],
        "water": "Low",
        "rainfall": [400, 800],
        "temperature": [20, 32],
        "seasons": ["Kharif"],
        "duration": [80, 110],
        "districts": ["Chitradurga", "Tumakuru", "Chikkaballapur", "Kolar", "Ballari"],
        "zones": ["Central Dry Zone", "Eastern Dry Zone", "Southern Dry Zone"],
        "markets": ["Tumakuru", "Bengaluru", "Chitradurga", "Kolar"],
        "irrigation": ["Rainfed", "Protective irrigation"],
        "cost": [14000, 26000],
        "yield": [4, 9],
        "price": [3500, 5500],
        "risk": "Low to medium",
        "risks": ["Bird damage", "Grain storage pests", "Weeds", "Rainfall uncertainty"]
    },

    "Little Millet": {
        "description": "A small millet cultivated in rainfed areas and used for nutritious grain and traditional food products.",
        "soil": ["Red soil", "Sandy loam", "Shallow upland soil"],
        "ph": [5.0, 7.5],
        "water": "Low",
        "rainfall": [400, 900],
        "temperature": [20, 32],
        "seasons": ["Kharif"],
        "duration": [80, 110],
        "districts": ["Mysuru", "Chamarajanagar", "Chitradurga", "Tumakuru", "Hassan"],
        "zones": ["Southern Dry Zone", "Central Dry Zone", "Southern Transition Zone"],
        "markets": ["Mysuru", "Tumakuru", "Bengaluru", "Chamarajanagar"],
        "irrigation": ["Rainfed", "Protective irrigation"],
        "cost": [14000, 26000],
        "yield": [3, 8],
        "price": [3500, 5500],
        "risk": "Low",
        "risks": ["Bird damage", "Weed competition", "Low grain recovery", "Irregular rainfall"]
    },

    "Kodo Millet": {
        "description": "A hardy minor millet suitable for selected dryland conditions and used for grain and health-oriented food products.",
        "soil": ["Red soil", "Sandy loam", "Light black soil"],
        "ph": [5.0, 7.5],
        "water": "Low",
        "rainfall": [500, 1000],
        "temperature": [20, 32],
        "seasons": ["Kharif"],
        "duration": [90, 120],
        "districts": ["Mysuru", "Chamarajanagar", "Chitradurga", "Hassan", "Tumakuru"],
        "zones": ["Southern Dry Zone", "Central Dry Zone", "Southern Transition Zone"],
        "markets": ["Mysuru", "Chamarajanagar", "Bengaluru", "Tumakuru"],
        "irrigation": ["Rainfed", "Protective irrigation"],
        "cost": [14000, 27000],
        "yield": [3, 8],
        "price": [3500, 5500],
        "risk": "Low to medium",
        "risks": ["Weed competition", "Bird damage", "Storage pests", "Rainfall variability"]
    },

    "Barnyard Millet": {
        "description": "A fast-growing millet used as a nutritious grain and suitable for selected rainfed and short-season systems.",
        "soil": ["Sandy loam", "Red soil", "Well-drained loam"],
        "ph": [5.0, 7.5],
        "water": "Low to medium",
        "rainfall": [500, 1000],
        "temperature": [18, 32],
        "seasons": ["Kharif", "Rabi in suitable locations"],
        "duration": [75, 100],
        "districts": ["Mysuru", "Hassan", "Chamarajanagar", "Tumakuru"],
        "zones": ["Southern Dry Zone", "Southern Transition Zone", "Central Dry Zone"],
        "markets": ["Mysuru", "Hassan", "Bengaluru", "Tumakuru"],
        "irrigation": ["Rainfed", "Protective irrigation"],
        "cost": [14000, 26000],
        "yield": [3, 8],
        "price": [3500, 5500],
        "risk": "Low",
        "risks": ["Bird damage", "Weeds", "Grain storage losses", "Market access"]
    },

    "Proso Millet": {
        "description": "A short-duration millet with low water requirements, grown for grain and used in food products.",
        "soil": ["Sandy loam", "Red soil", "Light loam"],
        "ph": [5.5, 7.5],
        "water": "Low",
        "rainfall": [400, 800],
        "temperature": [20, 32],
        "seasons": ["Kharif", "Short-season cultivation"],
        "duration": [60, 90],
        "districts": ["Chitradurga", "Tumakuru", "Mysuru", "Chamarajanagar"],
        "zones": ["Central Dry Zone", "Southern Dry Zone", "Eastern Dry Zone"],
        "markets": ["Tumakuru", "Mysuru", "Bengaluru", "Chitradurga"],
        "irrigation": ["Rainfed", "Protective irrigation"],
        "cost": [12000, 24000],
        "yield": [3, 7],
        "price": [3500, 5500],
        "risk": "Low",
        "risks": ["Bird damage", "Weed competition", "Low local market demand"]
    },

    "Oats": {
        "description": "A cool-season cereal grown for grain, animal feed and forage. It is also used in food processing.",
        "soil": ["Loam", "Clay loam", "Well-drained soil"],
        "ph": [5.5, 7.5],
        "water": "Medium",
        "rainfall": [500, 1000],
        "temperature": [10, 25],
        "seasons": ["Rabi", "Cool-season irrigated cultivation"],
        "duration": [100, 140],
        "districts": ["Belagavi", "Dharwad", "Haveri", "Hassan", "Shivamogga"],
        "zones": ["Northern Transition Zone", "Malnad Zone", "Southern Transition Zone"],
        "markets": ["Belagavi", "Dharwad", "Hubballi", "Hassan"],
        "irrigation": ["Sprinkler irrigation", "Furrow irrigation"],
        "cost": [20000, 38000],
        "yield": [8, 18],
        "price": [1800, 3000],
        "risk": "Medium",
        "risks": ["Rust", "Loose smut", "Heat stress", "Limited grain market"]
    },

    "Barley": {
        "description": "A cool-season cereal used for animal feed, malt production and selected food products.",
        "soil": ["Well-drained loam", "Sandy loam", "Light black soil"],
        "ph": [6.0, 8.0],
        "water": "Low to medium",
        "rainfall": [400, 800],
        "temperature": [10, 25],
        "seasons": ["Rabi"],
        "duration": [110, 140],
        "districts": ["Belagavi", "Dharwad", "Haveri"],
        "zones": ["Northern Transition Zone", "Northern Dry Zone"],
        "markets": ["Belagavi", "Dharwad", "Hubballi"],
        "irrigation": ["Rainfed", "Protective irrigation"],
        "cost": [20000, 35000],
        "yield": [7, 14],
        "price": [1800, 2800],
        "risk": "Medium to high",
        "risks": ["Limited local market", "Rust", "Heat stress", "Uncertain procurement"]
    },

    "Brown Top Millet": {
        "description": "A drought-tolerant minor millet grown in selected dryland areas and used for grain and diversified food products.",
        "soil": ["Red sandy loam", "Sandy loam", "Light soil"],
        "ph": [5.0, 7.5],
        "water": "Low",
        "rainfall": [400, 900],
        "temperature": [20, 32],
        "seasons": ["Kharif"],
        "duration": [80, 110],
        "districts": ["Tumakuru", "Chitradurga", "Chikkaballapur", "Mysuru"],
        "zones": ["Central Dry Zone", "Eastern Dry Zone", "Southern Dry Zone"],
        "markets": ["Tumakuru", "Bengaluru", "Mysuru"],
        "irrigation": ["Rainfed", "Protective irrigation"],
        "cost": [14000, 26000],
        "yield": [3, 8],
        "price": [3500, 5500],
        "risk": "Low to medium",
        "risks": ["Bird damage", "Weed competition", "Limited organised markets"]
    },

    "Sorghum": {
        "description": "Sorghum, also known as Jowar, is a drought-tolerant cereal used for grain, fodder and industrial processing.",
        "soil": ["Black soil", "Red loam", "Medium-deep soil"],
        "ph": [5.5, 8.0],
        "water": "Low to medium",
        "rainfall": [400, 800],
        "temperature": [25, 35],
        "seasons": ["Kharif", "Rabi"],
        "duration": [100, 140],
        "districts": ["Vijayapura", "Bagalkot", "Kalaburagi", "Raichur", "Ballari", "Dharwad"],
        "zones": ["Northern Dry Zone", "North Eastern Dry Zone", "Central Dry Zone"],
        "markets": ["Vijayapura", "Kalaburagi", "Raichur", "Hubballi"],
        "irrigation": ["Rainfed", "Protective irrigation"],
        "cost": [16000, 30000],
        "yield": [6, 14],
        "price": [2500, 4000],
        "risk": "Low to medium",
        "risks": ["Shoot fly", "Grain mould", "Bird damage", "Drought"]
    }
}


# ------------------------------------------------------------
# APPLY GRAIN AND MILLET PROFILES
# ------------------------------------------------------------

for crop_name, data in GRAIN_DETAILS.items():

    if crop_name not in CROP_PROFILES:
        continue

    profile = CROP_PROFILES[crop_name]

    profile["description"] = data["description"]
    profile["soil_types"] = data["soil"]
    profile["soil_ph_min"] = data["ph"][0]
    profile["soil_ph_max"] = data["ph"][1]

    profile["water_requirement"] = data["water"]
    profile["rainfall_range_mm"] = data["rainfall"]
    profile["temperature_range_c"] = data["temperature"]

    profile["growing_seasons"] = data["seasons"]
    profile["duration_days"] = data["duration"]
    profile["irrigation_type"] = data["irrigation"]

    profile["suitable_districts"] = data["districts"]
    profile["agro_climatic_zones"] = data["zones"]
    profile["marketing_locations"] = data["markets"]

    low_cost, high_cost = data["cost"]
    low_yield, high_yield = data["yield"]
    low_price, high_price = data["price"]

    profile["cost_per_acre"] = {
        "low": low_cost,
        "high": high_cost,
        "currency": "INR",
        "basis": "Indicative cost for one crop season"
    }

    profile["yield_per_acre_quintals"] = {
        "low": low_yield,
        "high": high_yield
    }

    profile["expected_selling_price_per_quintal"] = {
        "low": low_price,
        "high": high_price,
        "currency": "INR",
        "price_type": "Indicative farm-gate prototype estimate"
    }

    low_revenue = low_yield * low_price
    high_revenue = high_yield * high_price

    profile["expected_gross_revenue"] = {
        "low": low_revenue,
        "high": high_revenue,
        "currency": "INR"
    }

    profile["expected_profit_or_loss"] = {
        "low": low_revenue - high_cost,
        "high": high_revenue - low_cost,
        "currency": "INR",
        "warning": "Illustrative estimate, not a guaranteed return"
    }

    profile["risk_level"] = data["risk"]
    profile["major_risks"] = data["risks"]

    profile["data_status"] = "ESTIMATED_CROP_SPECIFIC_PROTOTYPE"

    profile.setdefault("source_name", [])
    profile.setdefault("assumptions", [])

    profile["source_name"].append(
        "AgriWise grain and millet prototype estimate"
    )

    profile["assumptions"].append(
        "Values are indicative Karnataka-oriented estimates. "
        "Actual suitability and economics depend on variety, "
        "district, season, irrigation and market."
    )

    profile["crop_specific_validation_required"] = True


# ------------------------------------------------------------
# GRAIN AND MILLET AUDIT
# ------------------------------------------------------------

GRAINS_WITH_MISSING_DATA = []

GRAIN_REQUIRED_FIELDS = [
    "description",
    "soil_types",
    "soil_ph_min",
    "soil_ph_max",
    "water_requirement",
    "rainfall_range_mm",
    "temperature_range_c",
    "growing_seasons",
    "duration_days",
    "suitable_districts",
    "agro_climatic_zones",
    "marketing_locations",
    "cost_per_acre",
    "yield_per_acre_quintals",
    "expected_selling_price_per_quintal",
    "expected_gross_revenue",
    "expected_profit_or_loss",
    "major_risks"
]

for crop_name in GRAIN_DETAILS:

    profile = CROP_PROFILES.get(crop_name, {})

    missing = [
        field for field in GRAIN_REQUIRED_FIELDS
        if not profile.get(field)
    ]

    if missing:
        GRAINS_WITH_MISSING_DATA.append({
            "crop": crop_name,
            "missing_fields": missing
        })


if __name__ == "__main__":

    print("\nAGRIWISE GRAINS AND MILLETS AUDIT")
    print("=" * 45)

    print("Catalogue entries:", len(GRAIN_DETAILS))

    print(
        "Profiles populated:",
        sum(
            1 for crop in GRAIN_DETAILS
            if crop in CROP_PROFILES
            and CROP_PROFILES[crop].get("cost_per_acre")
        )
    )

    print("Missing data:", GRAINS_WITH_MISSING_DATA)

    print("\nRice profile:")
    print(CROP_PROFILES.get("Rice", {}))

    if not GRAINS_WITH_MISSING_DATA:
        print("\nSUCCESS: All grain and millet entries populated.")

# ============================================================
# AGRIWISE - PULSE CROP PROFILES
# 15 catalogue entries
# All financial values are indicative prototype estimates.
# Currency: INR | Yield: quintals per acre
# ============================================================

PULSE_DETAILS = {

    "Toor Dal": {
        "description": "Pigeon pea, commonly called tur or arhar, is a major pulse crop used for dal and other food products. It also improves soil fertility through biological nitrogen fixation.",
        "soil": ["Black cotton soil", "Red loam", "Well-drained clay loam"],
        "ph": [6.0, 8.0],
        "water": "Low to medium; sensitive to waterlogging",
        "rainfall": [600, 1000],
        "temperature": [20, 35],
        "seasons": ["Kharif"],
        "duration": [150, 210],
        "districts": ["Kalaburagi", "Bidar", "Yadgir", "Vijayapura", "Raichur", "Bagalkot"],
        "zones": ["North Eastern Dry Zone", "Northern Dry Zone"],
        "markets": ["Kalaburagi", "Bidar", "Yadgir", "Raichur", "Vijayapura"],
        "irrigation": ["Rainfed", "Protective irrigation"],
        "cost": [18000, 35000],
        "yield": [3, 8],
        "price": [5500, 8500],
        "risk": "Medium",
        "risks": ["Pod borer", "Fusarium wilt", "Sterility mosaic disease", "Excess rainfall"]
    },

    "Green Gram": {
        "description": "Green gram or mung bean is a short-duration pulse used for dal, sprouts and food processing. It is suitable for crop rotation.",
        "soil": ["Sandy loam", "Red loam", "Well-drained black soil"],
        "ph": [6.0, 7.5],
        "water": "Low to medium",
        "rainfall": [500, 800],
        "temperature": [25, 35],
        "seasons": ["Kharif", "Summer", "Rabi in suitable irrigated areas"],
        "duration": [60, 90],
        "districts": ["Kalaburagi", "Bidar", "Raichur", "Vijayapura", "Tumakuru", "Chitradurga"],
        "zones": ["North Eastern Dry Zone", "Northern Dry Zone", "Central Dry Zone"],
        "markets": ["Kalaburagi", "Raichur", "Bidar", "Bengaluru", "Vijayapura"],
        "irrigation": ["Rainfed", "Drip irrigation", "Protective irrigation"],
        "cost": [14000, 28000],
        "yield": [3, 7],
        "price": [6500, 9500],
        "risk": "Medium",
        "risks": ["Yellow mosaic virus", "Whitefly", "Powdery mildew", "Pod borers"]
    },

    "Black Gram": {
        "description": "Black gram or urad bean is an important pulse used for dal, idli, dosa and other food products. It is also grown in mixed and rotation systems.",
        "soil": ["Black soil", "Clay loam", "Red loam"],
        "ph": [6.0, 7.5],
        "water": "Low to medium",
        "rainfall": [600, 1000],
        "temperature": [25, 35],
        "seasons": ["Kharif", "Rabi", "Summer where suitable"],
        "duration": [70, 100],
        "districts": ["Kalaburagi", "Bidar", "Raichur", "Vijayapura", "Mysuru", "Mandya"],
        "zones": ["North Eastern Dry Zone", "Northern Dry Zone", "Southern Dry Zone"],
        "markets": ["Kalaburagi", "Raichur", "Mysuru", "Mandya", "Bengaluru"],
        "irrigation": ["Rainfed", "Protective irrigation"],
        "cost": [14000, 28000],
        "yield": [3, 7],
        "price": [6000, 9000],
        "risk": "Medium",
        "risks": ["Yellow mosaic virus", "Leaf crinkle virus", "Pod borers", "Waterlogging"]
    },

    "Chickpea": {
        "description": "Chickpea or gram is a major rabi pulse used as whole grain, roasted gram, flour and dal. It is adapted to relatively dry growing conditions.",
        "soil": ["Black cotton soil", "Clay loam", "Well-drained loam"],
        "ph": [6.0, 8.0],
        "water": "Low; excessive irrigation can reduce crop performance",
        "rainfall": [400, 800],
        "temperature": [15, 30],
        "seasons": ["Rabi"],
        "duration": [100, 140],
        "districts": ["Kalaburagi", "Bidar", "Vijayapura", "Bagalkot", "Raichur", "Dharwad"],
        "zones": ["North Eastern Dry Zone", "Northern Dry Zone", "Northern Transition Zone"],
        "markets": ["Kalaburagi", "Bidar", "Vijayapura", "Bagalkot", "Hubballi"],
        "irrigation": ["Rainfed", "Protective irrigation"],
        "cost": [18000, 35000],
        "yield": [4, 9],
        "price": [5000, 7500],
        "risk": "Medium",
        "risks": ["Fusarium wilt", "Pod borer", "Ascochyta blight", "Terminal heat"]
    },

    "Horse Gram": {
        "description": "Horse gram is a hardy drought-tolerant pulse used for traditional food, animal feed and soil improvement.",
        "soil": ["Red soil", "Sandy loam", "Shallow upland soil"],
        "ph": [5.5, 7.5],
        "water": "Low",
        "rainfall": [400, 900],
        "temperature": [20, 35],
        "seasons": ["Kharif", "Late Kharif", "Rabi in suitable regions"],
        "duration": [100, 120],
        "districts": ["Tumakuru", "Chitradurga", "Chamarajanagar", "Mysuru", "Hassan", "Kolar"],
        "zones": ["Central Dry Zone", "Southern Dry Zone", "Eastern Dry Zone"],
        "markets": ["Tumakuru", "Mysuru", "Chitradurga", "Bengaluru"],
        "irrigation": ["Rainfed", "Protective irrigation"],
        "cost": [12000, 24000],
        "yield": [3, 7],
        "price": [4500, 7500],
        "risk": "Low",
        "risks": ["Pod borers", "Weed competition", "Irregular rainfall", "Limited organised markets"]
    },

    "Cowpea": {
        "description": "Cowpea is a versatile pulse cultivated for dry grain, green pods, fodder and vegetable use.",
        "soil": ["Sandy loam", "Red loam", "Well-drained black soil"],
        "ph": [5.5, 7.5],
        "water": "Low to medium",
        "rainfall": [500, 1000],
        "temperature": [20, 35],
        "seasons": ["Kharif", "Summer", "Year-round in suitable irrigated systems"],
        "duration": [65, 100],
        "districts": ["Mysuru", "Tumakuru", "Chitradurga", "Kolar", "Chamarajanagar", "Hassan"],
        "zones": ["Southern Dry Zone", "Central Dry Zone", "Eastern Dry Zone"],
        "markets": ["Mysuru", "Tumakuru", "Bengaluru", "Kolar"],
        "irrigation": ["Rainfed", "Drip irrigation", "Protective irrigation"],
        "cost": [15000, 30000],
        "yield": [4, 9],
        "price": [4500, 7500],
        "risk": "Medium",
        "risks": ["Aphids", "Pod borer", "Mosaic virus", "Waterlogging"]
    },

    "Field Bean": {
        "description": "Field bean is a traditional pulse crop cultivated for dry seeds and green pods. It is important in mixed farming and local food systems.",
        "soil": ["Red loam", "Sandy loam", "Well-drained clay loam"],
        "ph": [5.5, 7.5],
        "water": "Medium",
        "rainfall": [600, 1000],
        "temperature": [18, 30],
        "seasons": ["Kharif", "Rabi in suitable areas"],
        "duration": [100, 150],
        "districts": ["Bengaluru Rural", "Kolar", "Chikkaballapur", "Tumakuru", "Mysuru", "Hassan"],
        "zones": ["Eastern Dry Zone", "Southern Dry Zone", "Southern Transition Zone"],
        "markets": ["Kolar", "Bengaluru", "Mysuru", "Tumakuru"],
        "irrigation": ["Rainfed", "Drip irrigation", "Protective irrigation"],
        "cost": [18000, 35000],
        "yield": [4, 10],
        "price": [5000, 9000],
        "risk": "Medium",
        "risks": ["Pod borers", "Anthracnose", "Aphids", "Rainfall variation"]
    },

    "Lentil": {
        "description": "Lentil is a cool-season pulse used for dal and food processing. It is generally grown in relatively dry rabi conditions.",
        "soil": ["Well-drained loam", "Sandy loam", "Clay loam"],
        "ph": [6.0, 8.0],
        "water": "Low",
        "rainfall": [300, 700],
        "temperature": [15, 27],
        "seasons": ["Rabi"],
        "duration": [100, 130],
        "districts": ["Belagavi", "Dharwad", "Haveri", "Bagalkot", "Vijayapura"],
        "zones": ["Northern Dry Zone", "Northern Transition Zone"],
        "markets": ["Belagavi", "Dharwad", "Hubballi", "Bagalkot"],
        "irrigation": ["Rainfed", "Protective irrigation"],
        "cost": [18000, 32000],
        "yield": [3, 7],
        "price": [5500, 8500],
        "risk": "Medium to high",
        "risks": ["Rust", "Wilt", "Terminal heat", "Limited local seed and market access"]
    },

    "Moth Bean": {
        "description": "Moth bean is a drought-adapted pulse grown in arid and semi-arid environments for grain and fodder.",
        "soil": ["Sandy soil", "Sandy loam", "Light red soil"],
        "ph": [6.0, 8.0],
        "water": "Very low",
        "rainfall": [250, 500],
        "temperature": [25, 40],
        "seasons": ["Kharif"],
        "duration": [75, 100],
        "districts": ["Ballari", "Raichur", "Koppal", "Vijayapura", "Chitradurga"],
        "zones": ["Northern Dry Zone", "Central Dry Zone"],
        "markets": ["Ballari", "Raichur", "Koppal", "Vijayapura"],
        "irrigation": ["Rainfed", "Protective irrigation"],
        "cost": [12000, 24000],
        "yield": [2, 5],
        "price": [5000, 8000],
        "risk": "Medium",
        "risks": ["Drought during flowering", "Pod borers", "Low local market demand", "Weed competition"]
    },

    "Field Pea": {
        "description": "Field pea is a cool-season pulse cultivated for dry seeds, green peas and livestock feed.",
        "soil": ["Well-drained loam", "Clay loam", "Sandy loam"],
        "ph": [6.0, 7.5],
        "water": "Medium",
        "rainfall": [400, 800],
        "temperature": [10, 25],
        "seasons": ["Rabi"],
        "duration": [90, 120],
        "districts": ["Belagavi", "Dharwad", "Haveri", "Hassan", "Shivamogga"],
        "zones": ["Northern Transition Zone", "Southern Transition Zone", "Malnad Zone"],
        "markets": ["Belagavi", "Dharwad", "Hubballi", "Mysuru"],
        "irrigation": ["Sprinkler irrigation", "Protective irrigation"],
        "cost": [20000, 38000],
        "yield": [5, 10],
        "price": [3500, 6500],
        "risk": "Medium",
        "risks": ["Powdery mildew", "Rust", "Aphids", "Heat stress"]
    },

    "Red Cowpea": {
        "description": "A red-seeded cowpea type grown for dry grain and traditional food uses. Local variety performance and market demand need verification.",
        "soil": ["Sandy loam", "Red loam", "Well-drained soil"],
        "ph": [5.5, 7.5],
        "water": "Low to medium",
        "rainfall": [500, 900],
        "temperature": [20, 35],
        "seasons": ["Kharif", "Summer where irrigated"],
        "duration": [65, 100],
        "districts": ["Mysuru", "Chamarajanagar", "Tumakuru", "Hassan", "Kolar"],
        "zones": ["Southern Dry Zone", "Central Dry Zone", "Southern Transition Zone"],
        "markets": ["Mysuru", "Tumakuru", "Bengaluru", "Chamarajanagar"],
        "irrigation": ["Rainfed", "Protective irrigation"],
        "cost": [15000, 30000],
        "yield": [3, 8],
        "price": [4500, 8000],
        "risk": "Medium",
        "risks": ["Pod borers", "Aphids", "Seed availability", "Uncertain variety-specific market demand"]
    },

    "Bengal Gram": {
        "description": "Bengal gram is another common name for chickpea or gram. It is cultivated for whole grain, roasted gram and flour.",
        "soil": ["Black cotton soil", "Clay loam", "Well-drained loam"],
        "ph": [6.0, 8.0],
        "water": "Low",
        "rainfall": [400, 800],
        "temperature": [15, 30],
        "seasons": ["Rabi"],
        "duration": [100, 140],
        "districts": ["Kalaburagi", "Bidar", "Vijayapura", "Bagalkot", "Raichur", "Dharwad"],
        "zones": ["North Eastern Dry Zone", "Northern Dry Zone", "Northern Transition Zone"],
        "markets": ["Kalaburagi", "Bidar", "Vijayapura", "Bagalkot", "Hubballi"],
        "irrigation": ["Rainfed", "Protective irrigation"],
        "cost": [18000, 35000],
        "yield": [4, 9],
        "price": [5000, 7500],
        "risk": "Medium",
        "risks": ["Fusarium wilt", "Pod borer", "Ascochyta blight", "Terminal heat"]
    },

    "Rajma": {
        "description": "Rajma or kidney bean is a pulse grown for dry edible seeds. It generally prefers cooler growing conditions than many tropical pulses.",
        "soil": ["Well-drained loam", "Sandy loam", "Clay loam"],
        "ph": [5.5, 7.0],
        "water": "Medium",
        "rainfall": [500, 1000],
        "temperature": [15, 25],
        "seasons": ["Rabi in suitable cooler areas", "Season-specific cultivation"],
        "duration": [90, 120],
        "districts": ["Kodagu", "Chikkamagaluru", "Hassan", "Belagavi", "Shivamogga"],
        "zones": ["Malnad Zone", "Southern Transition Zone", "Northern Transition Zone"],
        "markets": ["Madikeri", "Chikkamagaluru", "Mysuru", "Bengaluru"],
        "irrigation": ["Drip irrigation", "Sprinkler irrigation"],
        "cost": [25000, 45000],
        "yield": [4, 10],
        "price": [6000, 10000],
        "risk": "High",
        "risks": ["Anthracnose", "Rust", "Bacterial blight", "Heat stress", "Uncertain local suitability"]
    },

    "Lablab Bean": {
        "description": "Lablab bean, also called hyacinth bean, is cultivated for edible green pods, dry seeds and fodder. It is an important traditional crop in parts of Karnataka.",
        "soil": ["Red loam", "Sandy loam", "Well-drained clay loam"],
        "ph": [5.5, 7.5],
        "water": "Low to medium",
        "rainfall": [500, 1000],
        "temperature": [20, 32],
        "seasons": ["Kharif", "Rabi in suitable regions"],
        "duration": [90, 150],
        "districts": ["Bengaluru Rural", "Kolar", "Chikkaballapur", "Tumakuru", "Mysuru", "Hassan"],
        "zones": ["Eastern Dry Zone", "Southern Dry Zone", "Southern Transition Zone"],
        "markets": ["Bengaluru", "Kolar", "Mysuru", "Tumakuru"],
        "irrigation": ["Rainfed", "Drip irrigation", "Protective irrigation"],
        "cost": [18000, 35000],
        "yield": [4, 10],
        "price": [5000, 9000],
        "risk": "Medium",
        "risks": ["Pod borers", "Aphids", "Anthracnose", "Excess moisture"]
    },

    "Pigeon Pea": {
        "description": "Pigeon pea, also called tur or arhar, is a long-duration pulse used for dal and intercropping. It is adapted to many semi-arid farming systems.",
        "soil": ["Black soil", "Red loam", "Well-drained clay loam"],
        "ph": [6.0, 8.0],
        "water": "Low to medium",
        "rainfall": [600, 1000],
        "temperature": [20, 35],
        "seasons": ["Kharif"],
        "duration": [150, 210],
        "districts": ["Kalaburagi", "Bidar", "Yadgir", "Vijayapura", "Raichur", "Bagalkot"],
        "zones": ["North Eastern Dry Zone", "Northern Dry Zone"],
        "markets": ["Kalaburagi", "Bidar", "Yadgir", "Raichur", "Vijayapura"],
        "irrigation": ["Rainfed", "Protective irrigation"],
        "cost": [18000, 35000],
        "yield": [3, 8],
        "price": [5500, 8500],
        "risk": "Medium",
        "risks": ["Pod borer", "Fusarium wilt", "Sterility mosaic disease", "Excess rainfall"]
    }
}


# ------------------------------------------------------------
# APPLY PULSE PROFILES
# ------------------------------------------------------------

for crop_name, data in PULSE_DETAILS.items():

    if crop_name not in CROP_PROFILES:
        continue

    profile = CROP_PROFILES[crop_name]

    profile["description"] = data["description"]
    profile["soil_types"] = data["soil"]
    profile["soil_ph_min"] = data["ph"][0]
    profile["soil_ph_max"] = data["ph"][1]

    profile["water_requirement"] = data["water"]
    profile["rainfall_range_mm"] = data["rainfall"]
    profile["temperature_range_c"] = data["temperature"]

    profile["growing_seasons"] = data["seasons"]
    profile["duration_days"] = data["duration"]
    profile["irrigation_type"] = data["irrigation"]

    profile["suitable_districts"] = data["districts"]
    profile["agro_climatic_zones"] = data["zones"]
    profile["marketing_locations"] = data["markets"]

    low_cost, high_cost = data["cost"]
    low_yield, high_yield = data["yield"]
    low_price, high_price = data["price"]

    profile["cost_per_acre"] = {
        "low": low_cost,
        "high": high_cost,
        "currency": "INR",
        "basis": "Indicative cost for one crop season"
    }

    profile["yield_per_acre_quintals"] = {
        "low": low_yield,
        "high": high_yield
    }

    profile["expected_selling_price_per_quintal"] = {
        "low": low_price,
        "high": high_price,
        "currency": "INR",
        "price_type": "Indicative farm-gate prototype estimate"
    }

    low_revenue = low_yield * low_price
    high_revenue = high_yield * high_price

    profile["expected_gross_revenue"] = {
        "low": low_revenue,
        "high": high_revenue,
        "currency": "INR"
    }

    profile["expected_profit_or_loss"] = {
        "low": low_revenue - high_cost,
        "high": high_revenue - low_cost,
        "currency": "INR",
        "warning": "Illustrative estimate, not a guaranteed return"
    }

    profile["risk_level"] = data["risk"]
    profile["major_risks"] = data["risks"]

    profile["data_status"] = "ESTIMATED_CROP_SPECIFIC_PROTOTYPE"

    profile.setdefault("source_name", [])
    profile.setdefault("assumptions", [])

    profile["source_name"].append(
        "AgriWise pulse prototype estimate"
    )

    profile["assumptions"].append(
        "Values are indicative Karnataka-oriented estimates. "
        "Validate locally for variety, season, district and market."
    )

    profile["crop_specific_validation_required"] = True


# ------------------------------------------------------------
# PULSE CATEGORY AUDIT
# ------------------------------------------------------------

PULSES_WITH_MISSING_DATA = []

PULSE_REQUIRED_FIELDS = [
    "description",
    "soil_types",
    "soil_ph_min",
    "soil_ph_max",
    "water_requirement",
    "rainfall_range_mm",
    "temperature_range_c",
    "growing_seasons",
    "duration_days",
    "suitable_districts",
    "agro_climatic_zones",
    "marketing_locations",
    "cost_per_acre",
    "yield_per_acre_quintals",
    "expected_selling_price_per_quintal",
    "expected_gross_revenue",
    "expected_profit_or_loss",
    "major_risks"
]

for crop_name in PULSE_DETAILS:

    profile = CROP_PROFILES.get(crop_name, {})

    missing = [
        field for field in PULSE_REQUIRED_FIELDS
        if not profile.get(field)
    ]

    if missing:
        PULSES_WITH_MISSING_DATA.append({
            "crop": crop_name,
            "missing_fields": missing
        })


if __name__ == "__main__":

    print("\nAGRIWISE PULSE PROFILE AUDIT")
    print("=" * 40)

    print("Catalogue entries:", len(PULSE_DETAILS))

    print(
        "Profiles populated:",
        sum(
            1 for crop in PULSE_DETAILS
            if crop in CROP_PROFILES
            and CROP_PROFILES[crop].get("cost_per_acre")
        )
    )

    print("Missing data:", PULSES_WITH_MISSING_DATA)

    print("\nToor Dal profile:")
    print(CROP_PROFILES.get("Toor Dal", {}))

    if not PULSES_WITH_MISSING_DATA:
        print("\nSUCCESS: All 15 pulse entries populated.")


# ============================================================
# AGRIWISE - OILSEED CROP PROFILES
# 15 catalogue entries
# Financial values are indicative prototype estimates.
# Currency: INR | Yield: quintals per acre
# ============================================================

OILSEED_DETAILS = {

    "Groundnut": {
        "description": "Groundnut is an important oilseed and food legume cultivated for edible oil, kernels, snacks and oil cake used as animal feed.",
        "soil": ["Sandy loam", "Red loam", "Well-drained light soil"],
        "ph": [5.5, 7.5],
        "water": "Medium; sensitive to drought during pegging and pod development",
        "rainfall": [500, 1000],
        "temperature": [20, 35],
        "seasons": ["Kharif", "Rabi", "Summer where irrigated"],
        "duration": [100, 130],
        "districts": ["Tumakuru", "Chitradurga", "Dharwad", "Haveri", "Belagavi", "Chikkaballapur"],
        "zones": ["Central Dry Zone", "Eastern Dry Zone", "Northern Transition Zone"],
        "markets": ["Tumakuru", "Chitradurga", "Dharwad", "Hubballi", "Bengaluru"],
        "irrigation": ["Rainfed", "Sprinkler irrigation", "Protective irrigation"],
        "cost": [22000, 42000],
        "yield": [6, 12],
        "price": [5000, 7500],
        "risk": "Medium",
        "risks": ["Groundnut leaf spot", "Stem rot", "Aflatoxin contamination", "Drought during pod development"]
    },

    "Sunflower": {
        "description": "Sunflower is an oilseed crop cultivated for edible oil and oil cake. It can be grown in selected rainfed and irrigated farming systems.",
        "soil": ["Black soil", "Red loam", "Well-drained sandy loam"],
        "ph": [6.0, 8.0],
        "water": "Low to medium",
        "rainfall": [400, 900],
        "temperature": [20, 35],
        "seasons": ["Kharif", "Rabi", "Summer where suitable"],
        "duration": [85, 110],
        "districts": ["Vijayapura", "Bagalkot", "Raichur", "Ballari", "Koppal", "Dharwad"],
        "zones": ["Northern Dry Zone", "North Eastern Dry Zone", "Central Dry Zone"],
        "markets": ["Vijayapura", "Bagalkot", "Raichur", "Hubballi"],
        "irrigation": ["Rainfed", "Sprinkler irrigation", "Protective irrigation"],
        "cost": [18000, 33000],
        "yield": [4, 9],
        "price": [4500, 7000],
        "risk": "Medium",
        "risks": ["Head rot", "Alternaria leaf spot", "Bird damage", "Poor seed setting"]
    },

    "Sesame": {
        "description": "Sesame is an oilseed crop cultivated for edible seeds and oil. Its seeds are used in sweets, bakery products and traditional foods.",
        "soil": ["Sandy loam", "Red loam", "Well-drained light soil"],
        "ph": [5.5, 8.0],
        "water": "Low; sensitive to waterlogging",
        "rainfall": [400, 800],
        "temperature": [25, 35],
        "seasons": ["Kharif", "Summer in suitable areas"],
        "duration": [80, 110],
        "districts": ["Tumakuru", "Chitradurga", "Mysuru", "Hassan", "Raichur", "Koppal"],
        "zones": ["Central Dry Zone", "Southern Dry Zone", "Northern Dry Zone"],
        "markets": ["Tumakuru", "Mysuru", "Raichur", "Bengaluru"],
        "irrigation": ["Rainfed", "Protective irrigation"],
        "cost": [14000, 27000],
        "yield": [2, 5],
        "price": [7000, 11000],
        "risk": "Medium",
        "risks": ["Phyllody", "Leaf spot", "Capsule shattering", "Waterlogging"]
    },

    "Soybean": {
        "description": "Soybean is an important protein and oilseed crop used for edible oil, soy food, animal feed and industrial processing.",
        "soil": ["Black cotton soil", "Clay loam", "Well-drained loam"],
        "ph": [6.0, 7.5],
        "water": "Medium; avoid waterlogging",
        "rainfall": [600, 1000],
        "temperature": [20, 32],
        "seasons": ["Kharif"],
        "duration": [90, 120],
        "districts": ["Belagavi", "Dharwad", "Haveri", "Bidar", "Kalaburagi", "Vijayapura"],
        "zones": ["Northern Transition Zone", "Northern Dry Zone", "North Eastern Dry Zone"],
        "markets": ["Belagavi", "Dharwad", "Hubballi", "Kalaburagi"],
        "irrigation": ["Rainfed", "Protective irrigation"],
        "cost": [22000, 40000],
        "yield": [6, 12],
        "price": [4000, 6000],
        "risk": "Medium to high",
        "risks": ["Yellow mosaic virus", "Stem fly", "Rust", "Waterlogging", "Price fluctuation"]
    },

    "Mustard": {
        "description": "Mustard is a cool-season oilseed crop grown for edible oil, condiments and oil cake. Suitability depends on winter temperatures.",
        "soil": ["Loam", "Sandy loam", "Well-drained clay loam"],
        "ph": [6.0, 8.0],
        "water": "Low to medium",
        "rainfall": [300, 700],
        "temperature": [10, 25],
        "seasons": ["Rabi"],
        "duration": [100, 140],
        "districts": ["Belagavi", "Dharwad", "Haveri", "Bagalkot", "Vijayapura"],
        "zones": ["Northern Dry Zone", "Northern Transition Zone"],
        "markets": ["Belagavi", "Dharwad", "Hubballi", "Bagalkot"],
        "irrigation": ["Rainfed", "Protective irrigation"],
        "cost": [18000, 33000],
        "yield": [4, 8],
        "price": [5000, 7500],
        "risk": "Medium to high",
        "risks": ["Alternaria blight", "White rust", "Aphids", "High temperature during flowering"]
    },

    "Castor": {
        "description": "Castor is a commercial oilseed crop cultivated for industrial oil used in lubricants, chemicals, cosmetics and pharmaceutical manufacturing.",
        "soil": ["Sandy loam", "Red loam", "Light black soil"],
        "ph": [5.5, 8.0],
        "water": "Low to medium",
        "rainfall": [500, 1000],
        "temperature": [20, 35],
        "seasons": ["Kharif", "Rabi in suitable regions"],
        "duration": [150, 240],
        "districts": ["Ballari", "Raichur", "Koppal", "Vijayapura", "Chitradurga"],
        "zones": ["Northern Dry Zone", "Central Dry Zone", "Eastern Dry Zone"],
        "markets": ["Raichur", "Ballari", "Koppal", "Hubballi"],
        "irrigation": ["Rainfed", "Protective irrigation"],
        "cost": [18000, 35000],
        "yield": [4, 9],
        "price": [5000, 7500],
        "risk": "Medium",
        "risks": ["Castor semilooper", "Capsule borer", "Wilt", "Industrial market price variation"]
    },

    "Safflower": {
        "description": "Safflower is a dryland oilseed crop grown for edible oil and coloured petals used in food and traditional products.",
        "soil": ["Deep black soil", "Medium black soil", "Well-drained loam"],
        "ph": [6.0, 8.0],
        "water": "Low",
        "rainfall": [400, 800],
        "temperature": [15, 30],
        "seasons": ["Rabi"],
        "duration": [120, 160],
        "districts": ["Vijayapura", "Bagalkot", "Kalaburagi", "Raichur", "Bidar"],
        "zones": ["Northern Dry Zone", "North Eastern Dry Zone"],
        "markets": ["Vijayapura", "Bagalkot", "Kalaburagi", "Raichur"],
        "irrigation": ["Rainfed", "Protective irrigation"],
        "cost": [16000, 30000],
        "yield": [3, 7],
        "price": [5000, 7500],
        "risk": "Low to medium",
        "risks": ["Aphids", "Alternaria leaf spot", "Drought", "Thorny harvesting operations"]
    },

    "Linseed": {
        "description": "Linseed, also called flaxseed, is cultivated for oil-rich seeds used in food, oil extraction and industrial applications.",
        "soil": ["Loam", "Clay loam", "Well-drained black soil"],
        "ph": [5.5, 7.5],
        "water": "Low to medium",
        "rainfall": [400, 800],
        "temperature": [15, 27],
        "seasons": ["Rabi"],
        "duration": [110, 150],
        "districts": ["Belagavi", "Dharwad", "Haveri", "Bagalkot", "Vijayapura"],
        "zones": ["Northern Transition Zone", "Northern Dry Zone"],
        "markets": ["Belagavi", "Dharwad", "Hubballi"],
        "irrigation": ["Rainfed", "Protective irrigation"],
        "cost": [18000, 32000],
        "yield": [3, 7],
        "price": [5000, 8500],
        "risk": "Medium",
        "risks": ["Rust", "Wilt", "Capsule damage", "Limited specialised markets"]
    },

    "Niger Seed": {
        "description": "Niger seed is a traditional oilseed crop cultivated in selected rainfed areas. Its seeds are used for edible oil and bird feed.",
        "soil": ["Red soil", "Sandy loam", "Shallow upland soil"],
        "ph": [5.0, 7.5],
        "water": "Low",
        "rainfall": [600, 1200],
        "temperature": [18, 30],
        "seasons": ["Kharif"],
        "duration": [90, 120],
        "districts": ["Uttara Kannada", "Shivamogga", "Chikkamagaluru", "Hassan", "Mysuru"],
        "zones": ["Malnad Zone", "Southern Transition Zone"],
        "markets": ["Shivamogga", "Sirsi", "Mysuru", "Bengaluru"],
        "irrigation": ["Rainfed", "Protective irrigation"],
        "cost": [14000, 26000],
        "yield": [2, 5],
        "price": [7000, 11000],
        "risk": "Medium",
        "risks": ["Aphids", "Leaf spot", "Seed shattering", "Limited market demand"]
    },

    "Canola": {
        "description": "Canola refers to selected low-erucic-acid rapeseed varieties used for edible oil. It requires variety-specific cool-season evaluation.",
        "soil": ["Well-drained loam", "Sandy loam", "Clay loam"],
        "ph": [6.0, 7.5],
        "water": "Low to medium",
        "rainfall": [400, 700],
        "temperature": [10, 25],
        "seasons": ["Rabi; experimental or suitable cool locations"],
        "duration": [100, 140],
        "districts": ["Belagavi", "Dharwad", "Haveri"],
        "zones": ["Northern Transition Zone"],
        "markets": ["Belagavi", "Dharwad", "Hubballi"],
        "irrigation": ["Protective irrigation"],
        "cost": [22000, 40000],
        "yield": [4, 8],
        "price": [5000, 8000],
        "risk": "High",
        "risks": ["Heat stress", "Aphids", "Limited locally adapted varieties", "Uncertain procurement"],
        "suitability_note": "Do not recommend commercially in Karnataka without local trial and variety verification."
    },

    "Perilla": {
        "description": "Perilla is an aromatic oilseed crop cultivated in selected regions for edible seed oil and leaves. It is not a mainstream Karnataka commercial crop.",
        "soil": ["Well-drained loam", "Sandy loam"],
        "ph": [5.5, 7.5],
        "water": "Medium",
        "rainfall": [700, 1500],
        "temperature": [15, 30],
        "seasons": ["Monsoon; trial-based planting"],
        "duration": [100, 150],
        "districts": ["Kodagu", "Chikkamagaluru", "Shivamogga"],
        "zones": ["Malnad Zone"],
        "markets": ["Chikkamagaluru", "Shivamogga", "Mangaluru"],
        "irrigation": ["Rainfed", "Protective irrigation"],
        "cost": [25000, 45000],
        "yield": [2, 5],
        "price": [6000, 12000],
        "risk": "High",
        "risks": ["Limited seed availability", "Lack of established buyers", "Unverified local performance"],
        "suitability_note": "Experimental crop only; do not provide a commercial profit recommendation without field trials and buyer confirmation."
    },

    "Oil Palm": {
        "description": "Oil palm is a perennial plantation crop producing fresh fruit bunches processed into palm oil. It requires suitable warm, humid conditions and assured processing access.",
        "soil": ["Deep well-drained loam", "Deep alluvial soil"],
        "ph": [4.5, 7.0],
        "water": "Very high; dependable water availability is essential",
        "rainfall": [1800, 3000],
        "temperature": [22, 32],
        "seasons": ["Monsoon planting"],
        "duration": [365, 730],
        "bearing_years": [3, 4],
        "districts": ["Selected irrigated and humid locations only; district suitability requires verification"],
        "zones": ["Selected coastal and humid zones only; site verification required"],
        "markets": ["Only locations with accessible oil-palm processing facilities"],
        "irrigation": ["Drip irrigation", "Micro-sprinkler irrigation"],
        "cost": [50000, 100000],
        "yield": [40, 100],
        "price": [800, 1800],
        "risk": "High",
        "risks": ["Long immature period", "High water requirement", "Processing-unit access", "Transport cost", "Price policy changes"],
        "bearing_years": [3, 4],
        "cost_basis": "Indicative mature-stage annual cost only; establishment and immature-period expenses excluded.",
        "suitability_note": "Never recommend without confirming water, processing-unit access and state programme eligibility."
    },

    "Coconut": {
        "description": "Coconut is a perennial plantation crop providing nuts, copra, coconut oil, tender coconut and other value-added products.",
        "soil": ["Sandy loam", "Lateritic soil", "Coastal alluvial soil", "Red loam"],
        "ph": [5.0, 8.0],
        "water": "Medium to high",
        "rainfall": [1000, 2500],
        "temperature": [20, 35],
        "seasons": ["Monsoon planting", "Irrigated planting"],
        "duration": [365, 730],
        "bearing_years": [5, 7],
        "districts": ["Tumakuru", "Hassan", "Mysuru", "Dakshina Kannada", "Udupi", "Chitradurga"],
        "zones": ["Southern Dry Zone", "Southern Transition Zone", "Coastal Zone"],
        "markets": ["Tiptur", "Arsikere", "Mysuru", "Mangaluru", "Bengaluru"],
        "irrigation": ["Drip irrigation", "Basin irrigation"],
        "cost": [35000, 75000],
        "yield": [40, 100],
        "price": [1500, 3500],
        "risk": "Medium",
        "risks": ["Rhinoceros beetle", "Red palm weevil", "Bud rot", "Drought", "Copra price variation"],
        "cost_basis": "Indicative annual maintenance and harvest cost for a bearing plantation; establishment excluded."
    },

    "Flaxseed": {
        "description": "Flaxseed is the seed of linseed and is used for edible oil, food products and industrial applications.",
        "soil": ["Loam", "Clay loam", "Well-drained black soil"],
        "ph": [5.5, 7.5],
        "water": "Low to medium",
        "rainfall": [400, 800],
        "temperature": [15, 27],
        "seasons": ["Rabi"],
        "duration": [110, 150],
        "districts": ["Belagavi", "Dharwad", "Haveri", "Bagalkot", "Vijayapura"],
        "zones": ["Northern Transition Zone", "Northern Dry Zone"],
        "markets": ["Belagavi", "Dharwad", "Hubballi"],
        "irrigation": ["Rainfed", "Protective irrigation"],
        "cost": [18000, 32000],
        "yield": [3, 7],
        "price": [5000, 8500],
        "risk": "Medium",
        "risks": ["Rust", "Wilt", "Capsule damage", "Limited specialised markets"]
    },

    "Tung": {
        "description": "Tung is a perennial oilseed tree cultivated for seeds containing industrial drying oil. It is not a common commercial field crop in Karnataka.",
        "soil": ["Deep well-drained loam", "Sandy loam"],
        "ph": [5.0, 7.0],
        "water": "Medium during establishment",
        "rainfall": [1000, 1800],
        "temperature": [15, 30],
        "seasons": ["Monsoon planting"],
        "duration": [365, 730],
        "bearing_years": [4, 7],
        "districts": ["No verified mainstream Karnataka commercial district; trial evaluation required"],
        "zones": ["No confirmed Karnataka commercial zone; local trial required"],
        "markets": ["Specialised industrial oil buyers; buyer verification required"],
        "irrigation": ["Protective irrigation during establishment"],
        "cost": [30000, 60000],
        "yield": [0, 0],
        "price": [0, 0],
        "risk": "Very high",
        "risks": ["Unverified local adaptation", "Long gestation", "Lack of buyers", "Uncertain market price"],
        "suitability_note": "Experimental tree only. No reliable Karnataka commercial yield or selling price assumed."
    }
}


# ------------------------------------------------------------
# APPLY OILSEED PROFILES
# ------------------------------------------------------------

for crop_name, data in OILSEED_DETAILS.items():

    if crop_name not in CROP_PROFILES:
        continue

    profile = CROP_PROFILES[crop_name]

    profile["description"] = data["description"]
    profile["soil_types"] = data["soil"]
    profile["soil_ph_min"] = data["ph"][0]
    profile["soil_ph_max"] = data["ph"][1]

    profile["water_requirement"] = data["water"]
    profile["rainfall_range_mm"] = data["rainfall"]
    profile["temperature_range_c"] = data["temperature"]

    profile["growing_seasons"] = data["seasons"]
    profile["duration_days"] = data["duration"]
    profile["irrigation_type"] = data["irrigation"]

    profile["suitable_districts"] = data["districts"]
    profile["agro_climatic_zones"] = data["zones"]
    profile["marketing_locations"] = data["markets"]

    profile["cost_per_acre"] = {
        "low": data["cost"][0],
        "high": data["cost"][1],
        "currency": "INR",
        "basis": data.get("cost_basis", "Indicative seasonal crop cost")
    }

    profile["yield_per_acre_quintals"] = {
        "low": data["yield"][0],
        "high": data["yield"][1]
    }

    profile["expected_selling_price_per_quintal"] = {
        "low": data["price"][0],
        "high": data["price"][1],
        "currency": "INR",
        "price_type": "Indicative prototype estimate"
    }

    low_revenue = data["yield"][0] * data["price"][0]
    high_revenue = data["yield"][1] * data["price"][1]

    profile["expected_gross_revenue"] = {
        "low": low_revenue,
        "high": high_revenue,
        "currency": "INR"
    }

    profile["expected_profit_or_loss"] = {
        "low": low_revenue - data["cost"][1],
        "high": high_revenue - data["cost"][0],
        "currency": "INR",
        "warning": "Illustrative estimate; not a guaranteed return."
    }

    profile["risk_level"] = data["risk"]
    profile["major_risks"] = data["risks"]

    if data.get("bearing_years"):
        profile["bearing_years"] = data["bearing_years"]

    if data.get("suitability_note"):
        profile["suitability_note"] = data["suitability_note"]

    profile["data_status"] = "ESTIMATED_CROP_SPECIFIC_PROTOTYPE"

    profile.setdefault("source_name", [])
    profile.setdefault("assumptions", [])

    profile["source_name"].append(
        "AgriWise oilseed prototype estimate"
    )

    profile["assumptions"].append(
        "Indicative values require local agricultural and market verification."
    )

    profile["crop_specific_validation_required"] = True


# ------------------------------------------------------------
# OILSEED CATEGORY AUDIT
# ------------------------------------------------------------

OILSEEDS_WITH_MISSING_DATA = []

OILSEED_REQUIRED_FIELDS = [
    "description",
    "soil_types",
    "soil_ph_min",
    "soil_ph_max",
    "water_requirement",
    "rainfall_range_mm",
    "temperature_range_c",
    "growing_seasons",
    "duration_days",
    "suitable_districts",
    "agro_climatic_zones",
    "marketing_locations",
    "cost_per_acre",
    "yield_per_acre_quintals",
    "expected_selling_price_per_quintal",
    "expected_gross_revenue",
    "expected_profit_or_loss",
    "major_risks"
]

for crop_name in OILSEED_DETAILS:

    profile = CROP_PROFILES.get(crop_name, {})

    missing = [
        field for field in OILSEED_REQUIRED_FIELDS
        if profile.get(field) is None or profile.get(field) == ""
    ]

    if missing:
        OILSEEDS_WITH_MISSING_DATA.append({
            "crop": crop_name,
            "missing_fields": missing
        })


if __name__ == "__main__":

    print("\nAGRIWISE OILSEED PROFILE AUDIT")
    print("=" * 45)

    print("Catalogue entries:", len(OILSEED_DETAILS))

    print(
        "Profiles populated:",
        sum(
            1 for crop in OILSEED_DETAILS
            if crop in CROP_PROFILES
            and CROP_PROFILES[crop].get("cost_per_acre")
        )
    )

    print("Missing data:", OILSEEDS_WITH_MISSING_DATA)

    print("\nGroundnut profile:")
    print(CROP_PROFILES.get("Groundnut", {}))

    if not OILSEEDS_WITH_MISSING_DATA:
        print("\nSUCCESS: All 15 oilseed entries populated.")


# ============================================================
# AGRIWISE - SPICE CROP PROFILES
# 15 catalogue entries
# Financial values are indicative prototype estimates.
# Currency: INR | Yield: quintals per acre
# ============================================================

SPICE_DETAILS = {

    "Turmeric": {
        "description": "Turmeric is a rhizome spice used in food, medicine, colouring and processing industries.",
        "soil": ["Red loam", "Clay loam", "Well-drained sandy loam"],
        "ph": [5.5, 7.5],
        "water": "Medium to high; avoid waterlogging",
        "rainfall": [1000, 2000],
        "temperature": [20, 35],
        "seasons": ["Kharif", "Monsoon planting"],
        "duration": [210, 270],
        "districts": ["Chamarajanagar", "Hassan", "Shivamogga", "Mysuru", "Belagavi"],
        "zones": ["Southern Transition Zone", "Southern Dry Zone", "Malnad Zone"],
        "markets": ["Chamarajanagar", "Erode", "Mysuru", "Bengaluru"],
        "irrigation": ["Drip irrigation", "Furrow irrigation", "Rainfed with adequate rainfall"],
        "cost": [50000, 100000],
        "yield": [50, 100],
        "price": [5000, 10000],
        "risk": "Medium",
        "risks": ["Rhizome rot", "Leaf blotch", "Shoot borer", "Price fluctuation"]
    },

    "Ginger": {
        "description": "Ginger is a rhizome spice used in food, beverages, medicine and processing.",
        "soil": ["Sandy loam", "Red loam", "Rich organic loam"],
        "ph": [5.5, 6.5],
        "water": "High but requires good drainage",
        "rainfall": [1500, 3000],
        "temperature": [20, 30],
        "seasons": ["Kharif", "Monsoon planting"],
        "duration": [210, 270],
        "districts": ["Shivamogga", "Chikkamagaluru", "Kodagu", "Hassan", "Uttara Kannada"],
        "zones": ["Malnad Zone", "Southern Transition Zone", "Coastal Zone"],
        "markets": ["Shivamogga", "Mysuru", "Bengaluru", "Kochi"],
        "irrigation": ["Rainfed", "Drip irrigation", "Sprinkler irrigation"],
        "cost": [60000, 120000],
        "yield": [40, 80],
        "price": [3000, 8000],
        "risk": "High",
        "risks": ["Soft rot", "Bacterial wilt", "Rhizome scale", "Seed rhizome cost", "Market fluctuation"]
    },

    "Black Pepper": {
        "description": "Black pepper is a perennial climbing spice cultivated for dried peppercorns.",
        "soil": ["Lateritic soil", "Forest loam", "Well-drained red loam"],
        "ph": [5.0, 6.5],
        "water": "Medium to high; requires moisture and drainage",
        "rainfall": [1500, 3000],
        "temperature": [20, 32],
        "seasons": ["Monsoon planting"],
        "duration": [365, 730],
        "bearing_years": [3, 4],
        "districts": ["Kodagu", "Chikkamagaluru", "Shivamogga", "Uttara Kannada"],
        "zones": ["Malnad Zone", "Coastal Zone"],
        "markets": ["Madikeri", "Sakleshpur", "Shivamogga", "Mangaluru"],
        "irrigation": ["Drip irrigation", "Protective irrigation"],
        "cost": [35000, 75000],
        "yield": [2, 6],
        "price": [30000, 60000],
        "risk": "High",
        "risks": ["Quick wilt", "Foot rot", "Pollu beetle", "Vine damage", "Price variation"],
        "cost_basis": "Indicative annual maintenance and harvest cost for a bearing plantation; establishment excluded."
    },

    "Cardamom": {
        "description": "Cardamom is a perennial spice grown for aromatic capsules used in food, beverages and flavouring.",
        "soil": ["Forest loam", "Rich humus soil", "Well-drained lateritic soil"],
        "ph": [5.0, 6.5],
        "water": "High; requires humid conditions and moisture",
        "rainfall": [1500, 4000],
        "temperature": [10, 30],
        "seasons": ["Monsoon planting"],
        "duration": [365, 730],
        "bearing_years": [2, 3],
        "districts": ["Kodagu", "Chikkamagaluru", "Selected humid high-altitude locations"],
        "zones": ["Malnad Zone"],
        "markets": ["Madikeri", "Sakleshpur", "Bengaluru"],
        "irrigation": ["Sprinkler irrigation", "Drip irrigation"],
        "cost": [60000, 130000],
        "yield": [1, 4],
        "price": [80000, 200000],
        "risk": "Very high",
        "risks": ["Capsule rot", "Thrips", "Shoot borer", "Climate sensitivity", "Price volatility"],
        "cost_basis": "Indicative annual maintenance and harvest cost for a bearing plantation; establishment excluded.",
        "suitability_note": "Restrict recommendations to verified suitable humid high-altitude locations."
    },

    "Coriander": {
        "description": "Coriander is an annual spice crop cultivated for dried seeds and fresh leaves.",
        "soil": ["Sandy loam", "Loam", "Well-drained black soil"],
        "ph": [6.0, 8.0],
        "water": "Low to medium",
        "rainfall": [500, 750],
        "temperature": [15, 30],
        "seasons": ["Rabi", "Winter"],
        "duration": [90, 120],
        "districts": ["Vijayapura", "Bagalkot", "Raichur", "Ballari", "Koppal"],
        "zones": ["Northern Dry Zone", "North Eastern Dry Zone"],
        "markets": ["Vijayapura", "Hubballi", "Bengaluru"],
        "irrigation": ["Rainfed", "Protective irrigation"],
        "cost": [15000, 30000],
        "yield": [2, 5],
        "price": [7000, 15000],
        "risk": "Medium",
        "risks": ["Powdery mildew", "Wilt", "Aphids", "Uneven seed maturity"]
    },

    "Cumin": {
        "description": "Cumin is an annual seed spice used in cooking and food processing. It generally prefers dry conditions.",
        "soil": ["Sandy loam", "Loam", "Well-drained soil"],
        "ph": [6.0, 8.0],
        "water": "Low; sensitive to excess moisture",
        "rainfall": [300, 500],
        "temperature": [15, 30],
        "seasons": ["Rabi; dry-season cultivation"],
        "duration": [100, 120],
        "districts": ["No mainstream Karnataka commercial district confirmed"],
        "zones": ["Trial-based evaluation only"],
        "markets": ["Buyer and procurement verification required"],
        "irrigation": ["Controlled irrigation"],
        "cost": [25000, 45000],
        "yield": [2, 5],
        "price": [15000, 30000],
        "risk": "High",
        "risks": ["Fusarium wilt", "Alternaria blight", "Excess humidity", "Lack of locally validated production"],
        "suitability_note": "Do not recommend commercially without local trials and variety verification."
    },

    "Fenugreek": {
        "description": "Fenugreek is an annual spice and leafy vegetable crop cultivated for seeds and leaves.",
        "soil": ["Loam", "Sandy loam", "Well-drained clay loam"],
        "ph": [6.0, 8.0],
        "water": "Low to medium",
        "rainfall": [300, 600],
        "temperature": [10, 30],
        "seasons": ["Rabi", "Winter"],
        "duration": [90, 120],
        "districts": ["Vijayapura", "Bagalkot", "Dharwad", "Belagavi", "Raichur"],
        "zones": ["Northern Dry Zone", "Northern Transition Zone"],
        "markets": ["Hubballi", "Vijayapura", "Bengaluru"],
        "irrigation": ["Rainfed", "Protective irrigation"],
        "cost": [15000, 28000],
        "yield": [3, 7],
        "price": [5000, 10000],
        "risk": "Medium",
        "risks": ["Powdery mildew", "Aphids", "Root rot", "Price fluctuation"]
    },

    "Red Chilli": {
        "description": "Red chilli is an important spice crop cultivated for dried chilli pods, powder and processing.",
        "soil": ["Black soil", "Red loam", "Well-drained sandy loam"],
        "ph": [6.0, 7.5],
        "water": "Medium; avoid waterlogging",
        "rainfall": [600, 1200],
        "temperature": [20, 35],
        "seasons": ["Kharif", "Rabi in suitable irrigated areas"],
        "duration": [150, 210],
        "districts": ["Byadgi", "Haveri", "Ballari", "Raichur", "Koppal", "Dharwad"],
        "zones": ["Northern Dry Zone", "Central Dry Zone", "North Eastern Dry Zone"],
        "markets": ["Byadgi", "Hubballi", "Raichur", "Ballari"],
        "irrigation": ["Drip irrigation", "Furrow irrigation", "Rainfed"],
        "cost": [35000, 75000],
        "yield": [5, 15],
        "price": [10000, 25000],
        "risk": "High",
        "risks": ["Thrips", "Mites", "Anthracnose", "Leaf curl virus", "Price volatility"]
    },

    "Clove": {
        "description": "Clove is an evergreen perennial tree spice cultivated for dried flower buds.",
        "soil": ["Deep loam", "Lateritic soil", "Humus-rich forest soil"],
        "ph": [5.5, 6.5],
        "water": "High during establishment; humid conditions preferred",
        "rainfall": [1500, 3000],
        "temperature": [20, 30],
        "seasons": ["Monsoon planting"],
        "duration": [365, 730],
        "bearing_years": [6, 8],
        "districts": ["Kodagu", "Uttara Kannada", "Dakshina Kannada", "Chikkamagaluru"],
        "zones": ["Malnad Zone", "Coastal Zone"],
        "markets": ["Mangaluru", "Madikeri", "Bengaluru"],
        "irrigation": ["Drip irrigation", "Protective irrigation"],
        "cost": [30000, 65000],
        "yield": [1, 3],
        "price": [50000, 100000],
        "risk": "High",
        "risks": ["Leaf spot", "Stem borer", "Drought stress", "Long gestation", "Market fluctuation"],
        "cost_basis": "Indicative annual maintenance and harvest cost for a bearing plantation; establishment excluded.",
        "suitability_note": "Long-term plantation crop; do not calculate first-year profit using mature-tree yield."
    },

    "Nutmeg": {
        "description": "Nutmeg is a perennial tree spice cultivated for nutmeg seed and mace.",
        "soil": ["Deep loam", "Lateritic soil", "Well-drained forest soil"],
        "ph": [5.5, 6.5],
        "water": "Medium to high",
        "rainfall": [1500, 3000],
        "temperature": [20, 30],
        "seasons": ["Monsoon planting"],
        "duration": [365, 730],
        "bearing_years": [6, 8],
        "districts": ["Kodagu", "Uttara Kannada", "Dakshina Kannada", "Chikkamagaluru"],
        "zones": ["Malnad Zone", "Coastal Zone"],
        "markets": ["Mangaluru", "Madikeri", "Bengaluru"],
        "irrigation": ["Drip irrigation", "Protective irrigation"],
        "cost": [30000, 65000],
        "yield": [1, 4],
        "price": [30000, 70000],
        "risk": "High",
        "risks": ["Fruit rot", "Stem borer", "Drought stress", "Long gestation", "Market access"],
        "cost_basis": "Indicative annual maintenance and harvest cost for a bearing plantation; establishment excluded."
    },

    "Cinnamon": {
        "description": "Cinnamon is a perennial spice tree cultivated for its aromatic inner bark.",
        "soil": ["Sandy loam", "Lateritic soil", "Well-drained loam"],
        "ph": [5.0, 6.5],
        "water": "Medium to high",
        "rainfall": [1500, 2500],
        "temperature": [20, 30],
        "seasons": ["Monsoon planting"],
        "duration": [365, 730],
        "bearing_years": [3, 4],
        "districts": ["Uttara Kannada", "Kodagu", "Dakshina Kannada", "Shivamogga"],
        "zones": ["Coastal Zone", "Malnad Zone"],
        "markets": ["Mangaluru", "Sirsi", "Bengaluru"],
        "irrigation": ["Rainfed in suitable humid areas", "Drip irrigation"],
        "cost": [25000, 55000],
        "yield": [2, 6],
        "price": [15000, 35000],
        "risk": "Medium to high",
        "risks": ["Leaf spot", "Bark quality variation", "Harvesting skill requirement", "Buyer availability"],
        "cost_basis": "Indicative annual maintenance and harvest cost for an established plantation; establishment excluded."
    },

    "Fennel": {
        "description": "Fennel is an annual seed spice used in cooking, food processing and traditional products.",
        "soil": ["Loam", "Sandy loam", "Well-drained black soil"],
        "ph": [6.0, 8.0],
        "water": "Medium",
        "rainfall": [400, 700],
        "temperature": [15, 25],
        "seasons": ["Rabi"],
        "duration": [120, 150],
        "districts": ["Vijayapura", "Bagalkot", "Belagavi", "Dharwad"],
        "zones": ["Northern Dry Zone", "Northern Transition Zone"],
        "markets": ["Vijayapura", "Hubballi", "Bengaluru"],
        "irrigation": ["Protective irrigation", "Drip irrigation"],
        "cost": [20000, 38000],
        "yield": [3, 7],
        "price": [8000, 16000],
        "risk": "Medium",
        "risks": ["Powdery mildew", "Aphids", "Seed shattering", "Market fluctuation"]
    },

    "Ajwain": {
        "description": "Ajwain is an annual seed spice cultivated for aromatic seeds used in food and traditional preparations.",
        "soil": ["Sandy loam", "Loam", "Well-drained soil"],
        "ph": [6.0, 8.0],
        "water": "Low to medium",
        "rainfall": [400, 700],
        "temperature": [15, 30],
        "seasons": ["Rabi"],
        "duration": [120, 150],
        "districts": ["Limited local cultivation; trial evaluation required"],
        "zones": ["Northern Dry Zone; local suitability verification required"],
        "markets": ["Buyer verification required", "Bengaluru"],
        "irrigation": ["Rainfed", "Protective irrigation"],
        "cost": [18000, 35000],
        "yield": [2, 5],
        "price": [10000, 20000],
        "risk": "Medium to high",
        "risks": ["Poor seed setting", "Aphids", "Disease", "Limited local market information"],
        "suitability_note": "Validate local variety performance and buyer demand before commercial recommendation."
    },

    "Garlic": {
        "description": "Garlic is a bulb spice cultivated for fresh bulbs, dried garlic and processing.",
        "soil": ["Sandy loam", "Loam", "Well-drained clay loam"],
        "ph": [6.0, 7.5],
        "water": "Medium; avoid waterlogging",
        "rainfall": [500, 800],
        "temperature": [12, 25],
        "seasons": ["Rabi", "Winter"],
        "duration": [120, 180],
        "districts": ["Belagavi", "Dharwad", "Haveri", "Vijayapura", "Bagalkot"],
        "zones": ["Northern Transition Zone", "Northern Dry Zone"],
        "markets": ["Belagavi", "Hubballi", "Bengaluru"],
        "irrigation": ["Drip irrigation", "Furrow irrigation"],
        "cost": [35000, 70000],
        "yield": [20, 50],
        "price": [5000, 12000],
        "risk": "Medium to high",
        "risks": ["Purple blotch", "Thrips", "Basal rot", "Storage losses", "Price fluctuation"]
    },

    "Vanilla": {
        "description": "Vanilla is a perennial climbing orchid cultivated for cured aromatic pods used in food and flavouring industries.",
        "soil": ["Rich organic loam", "Well-drained forest soil", "Humus-rich soil"],
        "ph": [5.5, 7.0],
        "water": "Medium to high; requires humid conditions and drainage",
        "rainfall": [1500, 3000],
        "temperature": [20, 30],
        "seasons": ["Monsoon planting"],
        "duration": [365, 730],
        "bearing_years": [3, 4],
        "districts": ["Kodagu", "Chikkamagaluru", "Shivamogga", "Uttara Kannada"],
        "zones": ["Malnad Zone", "Coastal Zone"],
        "markets": ["Madikeri", "Chikkamagaluru", "Bengaluru"],
        "irrigation": ["Drip irrigation", "Micro-sprinkler irrigation"],
        "cost": [50000, 110000],
        "yield": [1, 3],
        "price": [50000, 150000],
        "risk": "Very high",
        "risks": ["Requires hand pollination in many production settings", "Stem rot", "Poor curing quality", "Long gestation", "Limited buyers"],
        "cost_basis": "Indicative annual maintenance and harvest cost for a bearing plantation; establishment excluded.",
        "suitability_note": "Recommend only where growers have pollination, curing and confirmed buyer arrangements."
    }
}


# ------------------------------------------------------------
# APPLY SPICE PROFILES
# ------------------------------------------------------------

for crop_name, data in SPICE_DETAILS.items():

    if crop_name not in CROP_PROFILES:
        continue

    profile = CROP_PROFILES[crop_name]

    profile["description"] = data["description"]
    profile["soil_types"] = data["soil"]
    profile["soil_ph_min"] = data["ph"][0]
    profile["soil_ph_max"] = data["ph"][1]

    profile["water_requirement"] = data["water"]
    profile["rainfall_range_mm"] = data["rainfall"]
    profile["temperature_range_c"] = data["temperature"]

    profile["growing_seasons"] = data["seasons"]
    profile["duration_days"] = data["duration"]
    profile["irrigation_type"] = data["irrigation"]

    profile["suitable_districts"] = data["districts"]
    profile["agro_climatic_zones"] = data["zones"]
    profile["marketing_locations"] = data["markets"]

    profile["cost_per_acre"] = {
        "low": data["cost"][0],
        "high": data["cost"][1],
        "currency": "INR",
        "basis": data.get("cost_basis", "Indicative seasonal crop cost")
    }

    profile["yield_per_acre_quintals"] = {
        "low": data["yield"][0],
        "high": data["yield"][1]
    }

    profile["expected_selling_price_per_quintal"] = {
        "low": data["price"][0],
        "high": data["price"][1],
        "currency": "INR",
        "price_type": "Indicative prototype estimate"
    }

    low_revenue = data["yield"][0] * data["price"][0]
    high_revenue = data["yield"][1] * data["price"][1]

    profile["expected_gross_revenue"] = {
        "low": low_revenue,
        "high": high_revenue,
        "currency": "INR"
    }

    profile["expected_profit_or_loss"] = {
        "low": low_revenue - data["cost"][1],
        "high": high_revenue - data["cost"][0],
        "currency": "INR",
        "warning": "Illustrative estimate; not a guaranteed return."
    }

    profile["risk_level"] = data["risk"]
    profile["major_risks"] = data["risks"]

    if data.get("bearing_years"):
        profile["bearing_years"] = data["bearing_years"]

    if data.get("suitability_note"):
        profile["suitability_note"] = data["suitability_note"]

    profile["data_status"] = "ESTIMATED_CROP_SPECIFIC_PROTOTYPE"

    profile.setdefault("source_name", [])
    profile.setdefault("assumptions", [])

    profile["source_name"].append("AgriWise spice prototype estimate")
    profile["assumptions"].append(
        "Indicative values require local agricultural and market verification."
    )

    profile["crop_specific_validation_required"] = True


# ------------------------------------------------------------
# SPICE CATEGORY AUDIT
# ------------------------------------------------------------

SPICES_WITH_MISSING_DATA = []

SPICE_REQUIRED_FIELDS = [
    "description",
    "soil_types",
    "soil_ph_min",
    "soil_ph_max",
    "water_requirement",
    "rainfall_range_mm",
    "temperature_range_c",
    "growing_seasons",
    "duration_days",
    "suitable_districts",
    "agro_climatic_zones",
    "marketing_locations",
    "cost_per_acre",
    "yield_per_acre_quintals",
    "expected_selling_price_per_quintal",
    "expected_gross_revenue",
    "expected_profit_or_loss",
    "major_risks"
]

for crop_name in SPICE_DETAILS:

    profile = CROP_PROFILES.get(crop_name, {})

    missing = [
        field for field in SPICE_REQUIRED_FIELDS
        if profile.get(field) is None or profile.get(field) == ""
    ]

    if crop_name not in CROP_PROFILES:
        missing.append("crop_not_found_in_CROP_PROFILES")

    if missing:
        SPICES_WITH_MISSING_DATA.append({
            "crop": crop_name,
            "missing_fields": missing
        })


# Check separately for experimental crops and unavailable economics.
SPICES_NEEDING_VALIDATION = [
    crop for crop, data in SPICE_DETAILS.items()
    if data.get("suitability_note")
]


if __name__ == "__main__":

    print("\nAGRIWISE SPICE PROFILE AUDIT")
    print("=" * 45)

    print("Catalogue entries:", len(SPICE_DETAILS))

    print(
        "Profiles populated:",
        sum(
            1 for crop in SPICE_DETAILS
            if crop in CROP_PROFILES
            and CROP_PROFILES[crop].get("cost_per_acre")
        )
    )

    print("Missing data:", SPICES_WITH_MISSING_DATA)
    print("Crops needing local validation:", SPICES_NEEDING_VALIDATION)

    print("\nTurmeric profile:")
    print(CROP_PROFILES.get("Turmeric", {}))

    if not SPICES_WITH_MISSING_DATA:
        print("\nSUCCESS: All 15 spice entries structurally populated.")



# ============================================================
# AGRIWISE - PLANTATION CROP PROFILES
# 15 catalogue entries
# Financial values are indicative prototype estimates.
# Currency: INR | Yield: quintals per acre
# ============================================================

PLANTATION_DETAILS = {

    "Coconut": {
        "description": "Perennial plantation crop producing nuts, copra, tender coconut and coconut oil.",
        "soil": ["Sandy loam", "Lateritic soil", "Coastal alluvial soil", "Red loam"],
        "ph": [5.0, 8.0], "water": "Medium to high",
        "rainfall": [1000, 2500], "temperature": [20, 35],
        "seasons": ["Monsoon planting", "Irrigated planting"],
        "duration": [365, 730], "bearing_years": [5, 7],
        "districts": ["Tumakuru", "Hassan", "Mysuru", "Dakshina Kannada", "Udupi", "Chitradurga"],
        "zones": ["Southern Dry Zone", "Southern Transition Zone", "Coastal Zone"],
        "markets": ["Tiptur", "Arsikere", "Mysuru", "Mangaluru"],
        "irrigation": ["Drip irrigation", "Basin irrigation"],
        "establishment_cost": [80000, 160000],
        "cost": [35000, 75000], "yield": [40, 100],
        "price": [1500, 3500], "risk": "Medium",
        "risks": ["Rhinoceros beetle", "Red palm weevil", "Bud rot", "Drought", "Price variation"]
    },

    "Arecanut": {
        "description": "Perennial plantation crop cultivated for arecanut used in chewing products and processing.",
        "soil": ["Deep loam", "Lateritic soil", "Well-drained red soil"],
        "ph": [5.5, 7.0], "water": "High; regular moisture is important",
        "rainfall": [1500, 4000], "temperature": [14, 36],
        "seasons": ["Monsoon planting"],
        "duration": [365, 730], "bearing_years": [5, 7],
        "districts": ["Shivamogga", "Chikkamagaluru", "Dakshina Kannada", "Uttara Kannada", "Tumakuru"],
        "zones": ["Malnad Zone", "Coastal Zone", "Southern Transition Zone"],
        "markets": ["Shivamogga", "Sagar", "Channagiri", "Mangaluru"],
        "irrigation": ["Drip irrigation", "Basin irrigation"],
        "establishment_cost": [150000, 300000],
        "cost": [60000, 120000], "yield": [5, 15],
        "price": [25000, 55000], "risk": "High",
        "risks": ["Yellow leaf disease", "Mahali disease", "Koleroga", "Drought", "Price fluctuation"]
    },

    "Coffee": {
        "description": "Perennial plantation crop producing coffee beans, mainly Arabica and Robusta.",
        "soil": ["Deep forest loam", "Lateritic soil", "Well-drained organic soil"],
        "ph": [5.0, 6.5], "water": "Medium; rainfall distribution is important",
        "rainfall": [1500, 2500], "temperature": [15, 30],
        "seasons": ["Monsoon planting"],
        "duration": [365, 730], "bearing_years": [3, 4],
        "districts": ["Kodagu", "Chikkamagaluru", "Hassan"],
        "zones": ["Malnad Zone", "Southern Transition Zone"],
        "markets": ["Madikeri", "Virajpet", "Sakleshpur", "Chikkamagaluru"],
        "irrigation": ["Rainfed", "Protective irrigation"],
        "establishment_cost": [120000, 250000],
        "cost": [50000, 100000], "yield": [3, 10],
        "price": [15000, 35000], "risk": "High",
        "risks": ["Coffee berry borer", "White stem borer", "Leaf rust", "Drought", "Price fluctuation"]
    },

    "Tea": {
        "description": "Perennial plantation crop whose tender leaves are harvested and processed into tea.",
        "soil": ["Acidic loam", "Deep well-drained soil", "Humus-rich soil"],
        "ph": [4.5, 5.5], "water": "High; requires regular moisture",
        "rainfall": [1500, 3000], "temperature": [18, 30],
        "seasons": ["Monsoon planting"],
        "duration": [365, 730], "bearing_years": [3, 5],
        "districts": ["Selected high-rainfall locations in Chikkamagaluru and Kodagu; verify site suitability"],
        "zones": ["Malnad Zone; site-specific verification required"],
        "markets": ["Chikkamagaluru", "Mysuru", "Bengaluru"],
        "irrigation": ["Rainfed", "Sprinkler irrigation"],
        "establishment_cost": [150000, 300000],
        "cost": [70000, 140000], "yield": [20, 60],
        "price": [2000, 5000], "risk": "High",
        "risks": ["Blister blight", "Red spider mite", "Labour cost", "Processing access", "Market variation"],
        "suitability_note": "Do not recommend without confirming local elevation, climate, processing access and commercial feasibility."
    },

    "Rubber": {
        "description": "Perennial plantation tree cultivated for natural latex used in rubber products.",
        "soil": ["Deep lateritic soil", "Well-drained loam", "Red loam"],
        "ph": [4.5, 6.5], "water": "High during establishment",
        "rainfall": [2000, 3500], "temperature": [20, 34],
        "seasons": ["Monsoon planting"],
        "duration": [365, 730], "bearing_years": [6, 7],
        "districts": ["Dakshina Kannada", "Udupi", "Kodagu", "Uttara Kannada"],
        "zones": ["Coastal Zone", "Malnad Zone"],
        "markets": ["Mangaluru", "Puttur", "Udupi"],
        "irrigation": ["Rainfed", "Protective irrigation during establishment"],
        "establishment_cost": [100000, 200000],
        "cost": [40000, 85000], "yield": [3, 8],
        "price": [15000, 25000], "risk": "High",
        "risks": ["Abnormal leaf fall", "Tapping panel dryness", "Wind damage", "Latex price fluctuation"]
    },

    "Cocoa": {
        "description": "Perennial plantation crop producing cocoa beans used in chocolate and food processing.",
        "soil": ["Deep loam", "Well-drained red soil", "Humus-rich soil"],
        "ph": [5.0, 7.0], "water": "Medium to high",
        "rainfall": [1200, 2500], "temperature": [20, 32],
        "seasons": ["Monsoon planting"],
        "duration": [365, 730], "bearing_years": [3, 5],
        "districts": ["Dakshina Kannada", "Udupi", "Kodagu", "Shivamogga"],
        "zones": ["Coastal Zone", "Malnad Zone"],
        "markets": ["Mangaluru", "Udupi", "Shivamogga"],
        "irrigation": ["Drip irrigation", "Rainfed in suitable humid areas"],
        "establishment_cost": [70000, 140000],
        "cost": [30000, 65000], "yield": [2, 6],
        "price": [12000, 25000], "risk": "Medium to high",
        "risks": ["Black pod disease", "Stem canker", "Pod borer", "Market access"]
    },

    "Cashew": {
        "description": "Perennial tree crop cultivated for cashew nuts and cashew apple products.",
        "soil": ["Sandy loam", "Lateritic soil", "Red soil"],
        "ph": [5.0, 7.0], "water": "Low to medium after establishment",
        "rainfall": [1000, 2000], "temperature": [20, 35],
        "seasons": ["Monsoon planting"],
        "duration": [365, 730], "bearing_years": [3, 4],
        "districts": ["Uttara Kannada", "Udupi", "Dakshina Kannada", "Shivamogga", "Belagavi"],
        "zones": ["Coastal Zone", "Malnad Zone"],
        "markets": ["Mangaluru", "Udupi", "Kumta", "Bengaluru"],
        "irrigation": ["Rainfed", "Protective irrigation"],
        "establishment_cost": [50000, 100000],
        "cost": [20000, 45000], "yield": [3, 8],
        "price": [8000, 18000], "risk": "Medium",
        "risks": ["Tea mosquito bug", "Stem and root borer", "Anthracnose", "Irregular flowering"]
    },

    "Oil Palm": {
        "description": "Perennial plantation crop producing fresh fruit bunches for palm oil processing.",
        "soil": ["Deep well-drained loam", "Deep alluvial soil"],
        "ph": [4.5, 7.0], "water": "Very high; dependable water is essential",
        "rainfall": [1800, 3000], "temperature": [22, 32],
        "seasons": ["Monsoon planting"],
        "duration": [365, 730], "bearing_years": [3, 4],
        "districts": ["Selected irrigated locations only; district suitability requires verification"],
        "zones": ["Selected humid and irrigated locations only"],
        "markets": ["Locations with accessible oil-palm processing facilities"],
        "irrigation": ["Drip irrigation", "Micro-sprinkler irrigation"],
        "establishment_cost": [100000, 200000],
        "cost": [50000, 100000], "yield": [40, 100],
        "price": [800, 1800], "risk": "High",
        "risks": ["High water requirement", "Long immature period", "Processing access", "Transport cost", "Price policy changes"],
        "suitability_note": "Never recommend without confirming water availability, processing access and state programme eligibility."
    },

    "Betel Leaf": {
        "description": "Climbing perennial vine cultivated for fresh betel leaves used in traditional and commercial markets.",
        "soil": ["Rich loam", "Sandy loam", "Well-drained organic soil"],
        "ph": [5.5, 7.0], "water": "High; requires regular moisture and humidity",
        "rainfall": [1000, 2500], "temperature": [20, 35],
        "seasons": ["Monsoon planting", "Year-round under managed irrigation"],
        "duration": [180, 365], "bearing_years": [1, 2],
        "districts": ["Dakshina Kannada", "Udupi", "Uttara Kannada", "Mysuru"],
        "zones": ["Coastal Zone", "Southern Transition Zone"],
        "markets": ["Mangaluru", "Udupi", "Mysuru", "Bengaluru"],
        "irrigation": ["Drip irrigation", "Manual irrigation"],
        "establishment_cost": [60000, 120000],
        "cost": [40000, 90000], "yield": [20, 60],
        "price": [3000, 10000], "risk": "High",
        "risks": ["Leaf rot", "Foot rot", "Leaf quality rejection", "Labour requirement", "Perishable produce"]
    },

    "Black Pepper": {
        "description": "Perennial climbing spice crop producing dried peppercorns, often cultivated with support trees.",
        "soil": ["Lateritic soil", "Forest loam", "Well-drained red loam"],
        "ph": [5.0, 6.5], "water": "Medium to high",
        "rainfall": [1500, 3000], "temperature": [20, 32],
        "seasons": ["Monsoon planting"],
        "duration": [365, 730], "bearing_years": [3, 4],
        "districts": ["Kodagu", "Chikkamagaluru", "Shivamogga", "Uttara Kannada"],
        "zones": ["Malnad Zone", "Coastal Zone"],
        "markets": ["Madikeri", "Sakleshpur", "Shivamogga", "Mangaluru"],
        "irrigation": ["Drip irrigation", "Protective irrigation"],
        "establishment_cost": [60000, 120000],
        "cost": [35000, 75000], "yield": [2, 6],
        "price": [30000, 60000], "risk": "High",
        "risks": ["Quick wilt", "Foot rot", "Pollu beetle", "Vine damage", "Price variation"]
    },

    "Vanilla": {
        "description": "Perennial climbing orchid cultivated for cured aromatic pods used in flavouring and food industries.",
        "soil": ["Rich organic loam", "Well-drained forest soil", "Humus-rich soil"],
        "ph": [5.5, 7.0], "water": "Medium to high",
        "rainfall": [1500, 3000], "temperature": [20, 30],
        "seasons": ["Monsoon planting"],
        "duration": [365, 730], "bearing_years": [3, 4],
        "districts": ["Kodagu", "Chikkamagaluru", "Shivamogga", "Uttara Kannada"],
        "zones": ["Malnad Zone", "Coastal Zone"],
        "markets": ["Madikeri", "Chikkamagaluru", "Bengaluru"],
        "irrigation": ["Drip irrigation", "Micro-sprinkler irrigation"],
        "establishment_cost": [80000, 160000],
        "cost": [50000, 110000], "yield": [1, 3],
        "price": [50000, 150000], "risk": "Very high",
        "risks": ["Stem rot", "Hand pollination requirement", "Curing quality", "Long gestation", "Limited buyers"],
        "suitability_note": "Recommend only where pollination, curing facilities and confirmed buyers are available."
    },

    "Cardamom": {
        "description": "Perennial spice crop cultivated for aromatic capsules used in food and flavouring.",
        "soil": ["Forest loam", "Rich humus soil", "Well-drained lateritic soil"],
        "ph": [5.0, 6.5], "water": "High; humid conditions required",
        "rainfall": [1500, 4000], "temperature": [10, 30],
        "seasons": ["Monsoon planting"],
        "duration": [365, 730], "bearing_years": [2, 3],
        "districts": ["Kodagu", "Chikkamagaluru", "Selected humid high-altitude locations"],
        "zones": ["Malnad Zone"],
        "markets": ["Madikeri", "Sakleshpur", "Bengaluru"],
        "irrigation": ["Sprinkler irrigation", "Drip irrigation"],
        "establishment_cost": [100000, 200000],
        "cost": [60000, 130000], "yield": [1, 4],
        "price": [80000, 200000], "risk": "Very high",
        "risks": ["Capsule rot", "Thrips", "Shoot borer", "Climate sensitivity", "Price volatility"],
        "suitability_note": "Restrict recommendations to verified suitable humid high-altitude locations."
    },

    "Clove": {
        "description": "Evergreen perennial tree spice cultivated for dried flower buds.",
        "soil": ["Deep loam", "Lateritic soil", "Humus-rich forest soil"],
        "ph": [5.5, 6.5], "water": "High during establishment",
        "rainfall": [1500, 3000], "temperature": [20, 30],
        "seasons": ["Monsoon planting"],
        "duration": [365, 730], "bearing_years": [6, 8],
        "districts": ["Kodagu", "Uttara Kannada", "Dakshina Kannada", "Chikkamagaluru"],
        "zones": ["Malnad Zone", "Coastal Zone"],
        "markets": ["Mangaluru", "Madikeri", "Bengaluru"],
        "irrigation": ["Drip irrigation", "Protective irrigation"],
        "establishment_cost": [70000, 140000],
        "cost": [30000, 65000], "yield": [1, 3],
        "price": [50000, 100000], "risk": "High",
        "risks": ["Leaf spot", "Stem borer", "Drought stress", "Long gestation", "Market fluctuation"]
    },

    "Nutmeg": {
        "description": "Perennial tree spice cultivated for nutmeg seeds and mace.",
        "soil": ["Deep loam", "Lateritic soil", "Well-drained forest soil"],
        "ph": [5.5, 6.5], "water": "Medium to high",
        "rainfall": [1500, 3000], "temperature": [20, 30],
        "seasons": ["Monsoon planting"],
        "duration": [365, 730], "bearing_years": [6, 8],
        "districts": ["Kodagu", "Uttara Kannada", "Dakshina Kannada", "Chikkamagaluru"],
        "zones": ["Malnad Zone", "Coastal Zone"],
        "markets": ["Mangaluru", "Madikeri", "Bengaluru"],
        "irrigation": ["Drip irrigation", "Protective irrigation"],
        "establishment_cost": [70000, 140000],
        "cost": [30000, 65000], "yield": [1, 4],
        "price": [30000, 70000], "risk": "High",
        "risks": ["Fruit rot", "Stem borer", "Drought stress", "Long gestation", "Market access"]
    },

    "Cinnamon": {
        "description": "Perennial spice tree cultivated for its aromatic inner bark.",
        "soil": ["Sandy loam", "Lateritic soil", "Well-drained loam"],
        "ph": [5.0, 6.5], "water": "Medium to high",
        "rainfall": [1500, 2500], "temperature": [20, 30],
        "seasons": ["Monsoon planting"],
        "duration": [365, 730], "bearing_years": [3, 4],
        "districts": ["Uttara Kannada", "Kodagu", "Dakshina Kannada", "Shivamogga"],
        "zones": ["Coastal Zone", "Malnad Zone"],
        "markets": ["Mangaluru", "Sirsi", "Bengaluru"],
        "irrigation": ["Rainfed in suitable humid areas", "Drip irrigation"],
        "establishment_cost": [50000, 100000],
        "cost": [25000, 55000], "yield": [2, 6],
        "price": [15000, 35000], "risk": "Medium to high",
        "risks": ["Leaf spot", "Bark quality variation", "Harvesting skill", "Buyer availability"]
    }
}


# ------------------------------------------------------------
# APPLY PLANTATION PROFILES
# ------------------------------------------------------------

for crop_name, data in PLANTATION_DETAILS.items():

    if crop_name not in CROP_PROFILES:
        continue

    profile = CROP_PROFILES[crop_name]

    profile["description"] = data["description"]
    profile["soil_types"] = data["soil"]
    profile["soil_ph_min"] = data["ph"][0]
    profile["soil_ph_max"] = data["ph"][1]

    profile["water_requirement"] = data["water"]
    profile["rainfall_range_mm"] = data["rainfall"]
    profile["temperature_range_c"] = data["temperature"]

    profile["growing_seasons"] = data["seasons"]
    profile["duration_days"] = data["duration"]
    profile["irrigation_type"] = data["irrigation"]

    profile["suitable_districts"] = data["districts"]
    profile["agro_climatic_zones"] = data["zones"]
    profile["marketing_locations"] = data["markets"]

    profile["establishment_cost_per_acre"] = {
        "low": data["establishment_cost"][0],
        "high": data["establishment_cost"][1],
        "currency": "INR",
        "basis": "Indicative one-time establishment estimate"
    }

    profile["cost_per_acre"] = {
        "low": data["cost"][0],
        "high": data["cost"][1],
        "currency": "INR",
        "basis": "Indicative annual maintenance cost for an established plantation"
    }

    profile["yield_per_acre_quintals"] = {
        "low": data["yield"][0],
        "high": data["yield"][1]
    }

    profile["expected_selling_price_per_quintal"] = {
        "low": data["price"][0],
        "high": data["price"][1],
        "currency": "INR",
        "price_type": "Indicative prototype estimate"
    }

    low_revenue = data["yield"][0] * data["price"][0]
    high_revenue = data["yield"][1] * data["price"][1]

    profile["expected_gross_revenue"] = {
        "low": low_revenue,
        "high": high_revenue,
        "currency": "INR",
        "basis": "Mature or established plantation stage"
    }

    profile["expected_profit_or_loss"] = {
        "low": low_revenue - data["cost"][1],
        "high": high_revenue - data["cost"][0],
        "currency": "INR",
        "warning": "Mature-stage illustrative estimate only; excludes initial establishment and immature-period losses."
    }

    profile["risk_level"] = data["risk"]
    profile["major_risks"] = data["risks"]
    profile["bearing_years"] = data["bearing_years"]
    profile["data_status"] = "ESTIMATED_CROP_SPECIFIC_PROTOTYPE"
    profile["cost_basis"] = "Mature plantation annual maintenance; establishment cost stored separately."

    if data.get("suitability_note"):
        profile["suitability_note"] = data["suitability_note"]

    profile.setdefault("source_name", [])
    profile.setdefault("assumptions", [])

    profile["source_name"].append("AgriWise plantation prototype estimate")
    profile["assumptions"].append(
        "Indicative values require local agricultural, plantation and market verification."
    )

    profile["crop_specific_validation_required"] = True


# ------------------------------------------------------------
# PLANTATION CATEGORY AUDIT
# ------------------------------------------------------------

PLANTATIONS_WITH_MISSING_DATA = []

PLANTATION_REQUIRED_FIELDS = [
    "description",
    "soil_types",
    "soil_ph_min",
    "soil_ph_max",
    "water_requirement",
    "rainfall_range_mm",
    "temperature_range_c",
    "growing_seasons",
    "duration_days",
    "suitable_districts",
    "agro_climatic_zones",
    "marketing_locations",
    "establishment_cost_per_acre",
    "cost_per_acre",
    "yield_per_acre_quintals",
    "expected_selling_price_per_quintal",
    "expected_gross_revenue",
    "expected_profit_or_loss",
    "bearing_years",
    "major_risks"
]

for crop_name in PLANTATION_DETAILS:

    profile = CROP_PROFILES.get(crop_name, {})

    missing = [
        field for field in PLANTATION_REQUIRED_FIELDS
        if profile.get(field) is None or profile.get(field) == ""
    ]

    if crop_name not in CROP_PROFILES:
        missing.append("crop_not_found_in_CROP_PROFILES")

    if missing:
        PLANTATIONS_WITH_MISSING_DATA.append({
            "crop": crop_name,
            "missing_fields": missing
        })


PLANTATIONS_NEEDING_VALIDATION = [
    crop for crop, data in PLANTATION_DETAILS.items()
    if data.get("suitability_note")
]


if __name__ == "__main__":

    print("\nAGRIWISE PLANTATION PROFILE AUDIT")
    print("=" * 45)

    print("Catalogue entries:", len(PLANTATION_DETAILS))

    print(
        "Profiles populated:",
        sum(
            1 for crop in PLANTATION_DETAILS
            if crop in CROP_PROFILES
            and CROP_PROFILES[crop].get("establishment_cost_per_acre")
        )
    )

    print("Missing data:", PLANTATIONS_WITH_MISSING_DATA)
    print("Crops needing local validation:", PLANTATIONS_NEEDING_VALIDATION)

    print("\nArecanut profile:")
    print(CROP_PROFILES.get("Arecanut", {}))

    if not PLANTATIONS_WITH_MISSING_DATA:
        print("\nSUCCESS: All 15 plantation entries structurally populated.")


# ============================================================
# AGRIWISE - COMMERCIAL CROP PROFILES
# 15 catalogue entries
# Financial values are indicative prototype estimates.
# Currency: INR | Yield: quintals per acre
# ============================================================

COMMERCIAL_DETAILS = {

    "Sugarcane": {
        "description": "Commercial field crop cultivated for sugar, jaggery, ethanol and other sugarcane-based products.",
        "soil": ["Deep loam", "Clay loam", "Well-drained black soil"],
        "ph": [6.0, 8.0], "water": "Very high",
        "rainfall": [1000, 1800], "temperature": [20, 35],
        "seasons": ["Planting season varies by region"],
        "duration": [300, 450],
        "districts": ["Belagavi", "Bagalkot", "Mandya", "Mysuru", "Vijayapura", "Hassan"],
        "zones": ["Northern Transition Zone", "Southern Dry Zone", "Southern Transition Zone"],
        "markets": ["Belagavi", "Mandya", "Mysuru", "Bagalkot"],
        "irrigation": ["Drip irrigation", "Furrow irrigation"],
        "cost": [70000, 130000], "yield": [300, 500],
        "price": [280, 400], "risk": "High",
        "risks": ["Red rot", "Early shoot borer", "Water shortage", "High input cost", "Sugar mill payment delays"]
    },

    "Cotton": {
        "description": "Commercial fibre crop cultivated for lint, cottonseed and textile industry raw material.",
        "soil": ["Black cotton soil", "Deep clay loam", "Well-drained loam"],
        "ph": [6.0, 8.0], "water": "Medium",
        "rainfall": [500, 1000], "temperature": [21, 35],
        "seasons": ["Kharif"],
        "duration": [150, 210],
        "districts": ["Raichur", "Ballari", "Vijayapura", "Dharwad", "Haveri", "Kalaburagi"],
        "zones": ["Northern Dry Zone", "North Eastern Dry Zone", "Central Dry Zone"],
        "markets": ["Raichur", "Hubballi", "Ballari", "Kalaburagi"],
        "irrigation": ["Rainfed", "Drip irrigation", "Protective irrigation"],
        "cost": [30000, 65000], "yield": [5, 12],
        "price": [6500, 8500], "risk": "High",
        "risks": ["Pink bollworm", "Bollworm complex", "Sucking pests", "Drought", "Market price fluctuation"]
    },

    "Jute": {
        "description": "Natural bast fibre crop used in sacks, ropes, packaging and biodegradable products.",
        "soil": ["Alluvial soil", "Sandy loam", "Clay loam"],
        "ph": [5.0, 7.5], "water": "High",
        "rainfall": [1500, 2500], "temperature": [24, 35],
        "seasons": ["Kharif"],
        "duration": [120, 150],
        "districts": ["No mainstream Karnataka commercial district confirmed"],
        "zones": ["Experimental suitability only"],
        "markets": ["Buyer and processing access must be verified"],
        "irrigation": ["Rainfed", "Protective irrigation"],
        "cost": [25000, 45000], "yield": [8, 15],
        "price": [4000, 7000], "risk": "High",
        "risks": ["Unsuitable local climate", "Fibre quality variation", "Retting water requirement", "Lack of buyers"],
        "suitability_note": "Do not recommend commercially in Karnataka without local trials and buyer confirmation."
    },

    "Bamboo": {
        "description": "Perennial grass cultivated for construction, furniture, paper, handicrafts and industrial uses.",
        "soil": ["Well-drained loam", "Sandy loam", "Red soil"],
        "ph": [5.0, 7.5], "water": "Medium; high during establishment",
        "rainfall": [800, 2500], "temperature": [20, 35],
        "seasons": ["Monsoon planting"],
        "duration": [365, 730], "bearing_years": [3, 5],
        "districts": ["Uttara Kannada", "Shivamogga", "Chikkamagaluru", "Mysuru", "Kodagu"],
        "zones": ["Malnad Zone", "Southern Transition Zone", "Coastal Zone"],
        "markets": ["Mysuru", "Shivamogga", "Bengaluru", "Mangaluru"],
        "irrigation": ["Rainfed", "Drip irrigation during establishment"],
        "cost": [20000, 50000], "yield": [20, 60],
        "price": [300, 1000], "risk": "Medium to high",
        "risks": ["Long gestation", "Clump management", "Fire", "Harvesting and transport costs", "Buyer access"],
        "establishment_cost": [40000, 100000],
        "cost_basis": "Indicative annual maintenance and harvesting cost after establishment."
    },

    "Tobacco": {
        "description": "Commercial leaf crop used in regulated tobacco-product manufacturing.",
        "soil": ["Sandy loam", "Red loam", "Well-drained loam"],
        "ph": [5.5, 7.5], "water": "Medium",
        "rainfall": [500, 1000], "temperature": [20, 30],
        "seasons": ["Season depends on tobacco type and region"],
        "duration": [100, 150],
        "districts": ["Selected tobacco-growing areas require current verification"],
        "zones": ["Region and tobacco type specific"],
        "markets": ["Licensed procurement and regulated market channels only"],
        "irrigation": ["Rainfed", "Protective irrigation"],
        "cost": [30000, 65000], "yield": [5, 12],
        "price": [8000, 18000], "risk": "High",
        "risks": ["Regulatory restrictions", "Leaf quality rejection", "Pests", "Market access", "Price variation"],
        "suitability_note": "Check applicable tobacco cultivation, marketing and procurement regulations before any recommendation."
    },

    "Sunn Hemp": {
        "description": "Fibre and green-manure crop used for natural fibre, soil improvement and agricultural applications.",
        "soil": ["Sandy loam", "Red loam", "Well-drained loam"],
        "ph": [5.0, 8.0], "water": "Low to medium",
        "rainfall": [500, 1500], "temperature": [20, 35],
        "seasons": ["Kharif", "Green manure crop"],
        "duration": [90, 150],
        "districts": ["Tumakuru", "Chitradurga", "Mysuru", "Hassan", "Raichur"],
        "zones": ["Central Dry Zone", "Southern Dry Zone", "Eastern Dry Zone"],
        "markets": ["Local fibre buyers", "Agricultural input markets"],
        "irrigation": ["Rainfed", "Protective irrigation"],
        "cost": [12000, 25000], "yield": [3, 8],
        "price": [4000, 8000], "risk": "Medium",
        "risks": ["Limited fibre buyers", "Fibre processing access", "Weather variation"]
    },

    "Ramie": {
        "description": "Perennial bast fibre crop cultivated for strong natural fibre used in textiles and industrial products.",
        "soil": ["Deep loam", "Sandy loam", "Well-drained fertile soil"],
        "ph": [5.5, 7.0], "water": "High",
        "rainfall": [1500, 2500], "temperature": [20, 32],
        "seasons": ["Monsoon establishment"],
        "duration": [365, 730], "bearing_years": [1, 2],
        "districts": ["No verified mainstream Karnataka commercial district"],
        "zones": ["Trial-based evaluation only"],
        "markets": ["Specialised fibre processors; buyer verification required"],
        "irrigation": ["Rainfed in humid locations", "Protective irrigation"],
        "cost": [30000, 60000], "yield": [10, 25],
        "price": [5000, 12000], "risk": "High",
        "risks": ["Processing requirement", "Fibre extraction cost", "Limited buyers", "Local adaptation uncertainty"],
        "suitability_note": "Experimental commercial crop; require field trials and confirmed fibre processing access."
    },

    "Industrial Hemp": {
        "description": "Industrial fibre and seed crop with cultivation subject to applicable legal permissions and regulatory conditions.",
        "soil": ["Well-drained loam", "Sandy loam"],
        "ph": [6.0, 7.5], "water": "Medium",
        "rainfall": [500, 1000], "temperature": [15, 30],
        "seasons": ["Region and approved variety specific"],
        "duration": [90, 150],
        "districts": ["No district recommendation without legal and agricultural verification"],
        "zones": ["No commercial zone recommendation"],
        "markets": ["Licensed and legally authorised buyers only"],
        "irrigation": ["Rainfed", "Protective irrigation"],
        "cost": [25000, 50000], "yield": [0, 0],
        "price": [0, 0], "risk": "Very high",
        "risks": ["Legal restrictions", "Permission requirements", "Variety verification", "Buyer access"],
        "suitability_note": "Do not recommend cultivation unless the relevant Karnataka authorities confirm legal permission, approved varieties and applicable conditions."
    },

    "Flax": {
        "description": "Flax is a fibre and seed crop. Its seed is also known as linseed or flaxseed.",
        "soil": ["Loam", "Clay loam", "Well-drained black soil"],
        "ph": [5.5, 7.5], "water": "Low to medium",
        "rainfall": [400, 800], "temperature": [15, 27],
        "seasons": ["Rabi"],
        "duration": [110, 150],
        "districts": ["Belagavi", "Dharwad", "Haveri", "Bagalkot", "Vijayapura"],
        "zones": ["Northern Transition Zone", "Northern Dry Zone"],
        "markets": ["Belagavi", "Dharwad", "Hubballi"],
        "irrigation": ["Rainfed", "Protective irrigation"],
        "cost": [18000, 32000], "yield": [3, 7],
        "price": [5000, 8500], "risk": "Medium",
        "risks": ["Rust", "Wilt", "Capsule damage", "Limited specialised markets"],
        "suitability_note": "Seed economics overlap with linseed; avoid duplicate recommendations."
    },

    "Kenaf": {
        "description": "Annual bast fibre crop used for paper, ropes, packaging and biodegradable materials.",
        "soil": ["Sandy loam", "Loam", "Well-drained alluvial soil"],
        "ph": [5.5, 7.5], "water": "Medium to high",
        "rainfall": [800, 1500], "temperature": [20, 35],
        "seasons": ["Kharif"],
        "duration": [120, 180],
        "districts": ["No mainstream Karnataka commercial district confirmed"],
        "zones": ["Trial-based evaluation only"],
        "markets": ["Fibre processors and industrial buyers; verify locally"],
        "irrigation": ["Rainfed", "Protective irrigation"],
        "cost": [22000, 42000], "yield": [10, 25],
        "price": [3000, 7000], "risk": "High",
        "risks": ["Fibre processing access", "Limited buyers", "Weather variation", "Harvesting and retting requirements"],
        "suitability_note": "Do not recommend commercially without local trials and confirmed processing facilities."
    },

    "Roselle": {
        "description": "Multipurpose crop cultivated for fibre, edible calyces and other value-added products.",
        "soil": ["Sandy loam", "Red loam", "Well-drained loam"],
        "ph": [5.5, 7.5], "water": "Medium",
        "rainfall": [600, 1500], "temperature": [20, 35],
        "seasons": ["Kharif"],
        "duration": [120, 180],
        "districts": ["Mysuru", "Hassan", "Tumakuru", "Chitradurga"],
        "zones": ["Southern Dry Zone", "Central Dry Zone"],
        "markets": ["Mysuru", "Bengaluru", "Local food processing buyers"],
        "irrigation": ["Rainfed", "Protective irrigation"],
        "cost": [18000, 35000], "yield": [5, 12],
        "price": [4000, 10000], "risk": "Medium",
        "risks": ["Market uncertainty", "Fibre and calyx quality", "Leaf spot", "Buyer availability"]
    },

    "Vetiver": {
        "description": "Perennial aromatic grass cultivated for roots used in essential oil, fragrance and environmental applications.",
        "soil": ["Sandy loam", "Red soil", "Well-drained loam"],
        "ph": [4.5, 8.0], "water": "Low to medium after establishment",
        "rainfall": [500, 1500], "temperature": [20, 35],
        "seasons": ["Monsoon planting"],
        "duration": [240, 450],
        "districts": ["Mysuru", "Tumakuru", "Chitradurga", "Hassan"],
        "zones": ["Southern Dry Zone", "Central Dry Zone"],
        "markets": ["Essential oil processors", "Bengaluru", "Mysuru"],
        "irrigation": ["Rainfed", "Protective irrigation"],
        "cost": [25000, 50000], "yield": [10, 25],
        "price": [3000, 10000], "risk": "Medium to high",
        "risks": ["Distillation access", "Root harvesting cost", "Oil quality variation", "Limited buyers"]
    },

    "Palmarosa": {
        "description": "Aromatic perennial grass cultivated for essential oil used in fragrance, cosmetics and personal care products.",
        "soil": ["Sandy loam", "Red loam", "Well-drained soil"],
        "ph": [6.0, 8.0], "water": "Low to medium",
        "rainfall": [500, 1500], "temperature": [20, 35],
        "seasons": ["Monsoon planting"],
        "duration": [150, 365], "bearing_years": [1, 2],
        "districts": ["Tumakuru", "Chitradurga", "Mysuru", "Hassan"],
        "zones": ["Central Dry Zone", "Southern Dry Zone"],
        "markets": ["Essential oil distillation units", "Bengaluru", "Mysuru"],
        "irrigation": ["Rainfed", "Drip irrigation"],
        "cost": [22000, 45000], "yield": [15, 35],
        "price": [2500, 6000], "risk": "Medium",
        "risks": ["Distillation access", "Oil quality", "Buyer availability", "Market variation"]
    },

    "Lemongrass": {
        "description": "Aromatic perennial grass cultivated for citral-rich essential oil used in fragrance, cleaning and personal care products.",
        "soil": ["Sandy loam", "Red loam", "Well-drained soil"],
        "ph": [5.0, 8.0], "water": "Low to medium",
        "rainfall": [700, 1500], "temperature": [20, 35],
        "seasons": ["Monsoon planting"],
        "duration": [150, 365], "bearing_years": [1, 2],
        "districts": ["Tumakuru", "Chitradurga", "Mysuru", "Hassan", "Belagavi"],
        "zones": ["Central Dry Zone", "Southern Dry Zone", "Northern Transition Zone"],
        "markets": ["Essential oil distillation units", "Bengaluru", "Mysuru"],
        "irrigation": ["Rainfed", "Drip irrigation"],
        "cost": [20000, 45000], "yield": [15, 35],
        "price": [2500, 6000], "risk": "Medium",
        "risks": ["Distillation access", "Oil recovery variation", "Labour requirement", "Buyer availability"]
    },

    "Citronella": {
        "description": "Aromatic perennial grass cultivated for citronella oil used in fragrance and insect-repellent products.",
        "soil": ["Sandy loam", "Red loam", "Well-drained loam"],
        "ph": [5.0, 8.0], "water": "Medium",
        "rainfall": [1000, 2000], "temperature": [20, 35],
        "seasons": ["Monsoon planting"],
        "duration": [150, 365], "bearing_years": [1, 2],
        "districts": ["Kodagu", "Shivamogga", "Uttara Kannada", "Hassan"],
        "zones": ["Malnad Zone", "Coastal Zone", "Southern Transition Zone"],
        "markets": ["Essential oil distillation units", "Mangaluru", "Bengaluru"],
        "irrigation": ["Rainfed", "Drip irrigation"],
        "cost": [25000, 50000], "yield": [15, 35],
        "price": [2500, 6500], "risk": "Medium to high",
        "risks": ["Distillation access", "Oil quality", "Market fluctuation", "Buyer availability"]
    }
}


# ------------------------------------------------------------
# APPLY COMMERCIAL CROP PROFILES
# ------------------------------------------------------------

for crop_name, data in COMMERCIAL_DETAILS.items():

    if crop_name not in CROP_PROFILES:
        continue

    profile = CROP_PROFILES[crop_name]

    profile["description"] = data["description"]
    profile["soil_types"] = data["soil"]
    profile["soil_ph_min"] = data["ph"][0]
    profile["soil_ph_max"] = data["ph"][1]

    profile["water_requirement"] = data["water"]
    profile["rainfall_range_mm"] = data["rainfall"]
    profile["temperature_range_c"] = data["temperature"]

    profile["growing_seasons"] = data["seasons"]
    profile["duration_days"] = data["duration"]
    profile["irrigation_type"] = data["irrigation"]

    profile["suitable_districts"] = data["districts"]
    profile["agro_climatic_zones"] = data["zones"]
    profile["marketing_locations"] = data["markets"]

    profile["cost_per_acre"] = {
        "low": data["cost"][0],
        "high": data["cost"][1],
        "currency": "INR",
        "basis": data.get("cost_basis", "Indicative crop-cycle or annual production cost")
    }

    profile["yield_per_acre_quintals"] = {
        "low": data["yield"][0],
        "high": data["yield"][1]
    }

    profile["expected_selling_price_per_quintal"] = {
        "low": data["price"][0],
        "high": data["price"][1],
        "currency": "INR",
        "price_type": "Indicative prototype estimate"
    }

    low_revenue = data["yield"][0] * data["price"][0]
    high_revenue = data["yield"][1] * data["price"][1]

    profile["expected_gross_revenue"] = {
        "low": low_revenue,
        "high": high_revenue,
        "currency": "INR"
    }

    profile["expected_profit_or_loss"] = {
        "low": low_revenue - data["cost"][1],
        "high": high_revenue - data["cost"][0],
        "currency": "INR",
        "warning": "Illustrative estimate; not a guaranteed return."
    }

    profile["risk_level"] = data["risk"]
    profile["major_risks"] = data["risks"]
    profile["data_status"] = "ESTIMATED_CROP_SPECIFIC_PROTOTYPE"

    if data.get("bearing_years"):
        profile["bearing_years"] = data["bearing_years"]

    if data.get("establishment_cost"):
        profile["establishment_cost_per_acre"] = {
            "low": data["establishment_cost"][0],
            "high": data["establishment_cost"][1],
            "currency": "INR"
        }

    if data.get("suitability_note"):
        profile["suitability_note"] = data["suitability_note"]

    profile.setdefault("source_name", [])
    profile.setdefault("assumptions", [])

    profile["source_name"].append("AgriWise commercial crop prototype estimate")
    profile["assumptions"].append(
        "Indicative values require local agricultural, legal and market verification."
    )

    profile["crop_specific_validation_required"] = True


# ------------------------------------------------------------
# COMMERCIAL CATEGORY AUDIT
# ------------------------------------------------------------

COMMERCIALS_WITH_MISSING_DATA = []

COMMERCIAL_REQUIRED_FIELDS = [
    "description",
    "soil_types",
    "soil_ph_min",
    "soil_ph_max",
    "water_requirement",
    "rainfall_range_mm",
    "temperature_range_c",
    "growing_seasons",
    "duration_days",
    "suitable_districts",
    "agro_climatic_zones",
    "marketing_locations",
    "cost_per_acre",
    "yield_per_acre_quintals",
    "expected_selling_price_per_quintal",
    "expected_gross_revenue",
    "expected_profit_or_loss",
    "major_risks"
]

for crop_name in COMMERCIAL_DETAILS:

    profile = CROP_PROFILES.get(crop_name, {})

    missing = [
        field for field in COMMERCIAL_REQUIRED_FIELDS
        if profile.get(field) is None or profile.get(field) == ""
    ]

    if crop_name not in CROP_PROFILES:
        missing.append("crop_not_found_in_CROP_PROFILES")

    if missing:
        COMMERCIALS_WITH_MISSING_DATA.append({
            "crop": crop_name,
            "missing_fields": missing
        })


COMMERCIALS_NEEDING_VALIDATION = [
    crop for crop, data in COMMERCIAL_DETAILS.items()
    if data.get("suitability_note")
]


if __name__ == "__main__":

    print("\nAGRIWISE COMMERCIAL CROP PROFILE AUDIT")
    print("=" * 45)

    print("Catalogue entries:", len(COMMERCIAL_DETAILS))

    print(
        "Profiles populated:",
        sum(
            1 for crop in COMMERCIAL_DETAILS
            if crop in CROP_PROFILES
            and CROP_PROFILES[crop].get("cost_per_acre")
        )
    )

    print("Missing data:", COMMERCIALS_WITH_MISSING_DATA)
    print("Crops needing legal/local validation:", COMMERCIALS_NEEDING_VALIDATION)

    print("\nSugarcane profile:")
    print(CROP_PROFILES.get("Sugarcane", {}))

    if not COMMERCIALS_WITH_MISSING_DATA:
        print("\nSUCCESS: All 15 commercial entries structurally populated.")


# ============================================================
# AGRIWISE - FLOWER CROP PROFILES
# 15 catalogue entries
# Financial values are indicative prototype estimates.
# Currency: INR | Yield: quintals per acre
# ============================================================

FLOWER_DETAILS = {

    "Marigold": {
        "description": "Annual flower crop cultivated for loose flowers, garlands, decoration and religious markets.",
        "soil": ["Sandy loam", "Red loam", "Well-drained loam"],
        "ph": [6.0, 7.5], "water": "Medium",
        "rainfall": [600, 1200], "temperature": [18, 35],
        "seasons": ["Kharif", "Rabi", "Summer with irrigation"],
        "duration": [90, 120],
        "districts": ["Bengaluru Rural", "Kolar", "Chikkaballapur", "Tumakuru", "Mysuru"],
        "zones": ["Eastern Dry Zone", "Southern Dry Zone", "Central Dry Zone"],
        "markets": ["Bengaluru", "Kolar", "Mysuru", "Hosur"],
        "irrigation": ["Drip irrigation", "Furrow irrigation"],
        "cost": [25000, 50000], "yield": [40, 80],
        "price": [2000, 6000], "risk": "Medium",
        "risks": ["Aphids", "Bud rot", "Powdery mildew", "Seasonal price fluctuation"]
    },

    "Rose": {
        "description": "Perennial flower crop cultivated for cut flowers, loose flowers, bouquets and fragrance products.",
        "soil": ["Sandy loam", "Red loam", "Well-drained fertile soil"],
        "ph": [6.0, 7.5], "water": "Medium to high",
        "rainfall": [700, 1500], "temperature": [15, 30],
        "seasons": ["Year-round with suitable management"],
        "duration": [365, 730], "bearing_years": [1, 2],
        "districts": ["Bengaluru Rural", "Kolar", "Chikkaballapur", "Hassan", "Mysuru"],
        "zones": ["Eastern Dry Zone", "Southern Dry Zone", "Southern Transition Zone"],
        "markets": ["Bengaluru", "Kolar", "Mysuru", "Hosur"],
        "irrigation": ["Drip irrigation"],
        "cost": [70000, 140000], "yield": [30, 70],
        "price": [5000, 15000], "risk": "High",
        "risks": ["Black spot", "Powdery mildew", "Thrips", "Mites", "Flower quality rejection"],
        "establishment_cost": [100000, 250000],
        "cost_basis": "Indicative annual maintenance and harvesting cost for an established plantation."
    },

    "Jasmine": {
        "description": "Perennial flowering shrub cultivated for fragrant flowers used in garlands, decoration and perfume products.",
        "soil": ["Sandy loam", "Red loam", "Well-drained loam"],
        "ph": [6.0, 7.5], "water": "Medium",
        "rainfall": [800, 1500], "temperature": [20, 35],
        "seasons": ["Monsoon planting", "Year-round flowering with management"],
        "duration": [365, 730], "bearing_years": [1, 2],
        "districts": ["Mysuru", "Chamarajanagar", "Bengaluru Rural", "Tumakuru", "Hassan"],
        "zones": ["Southern Dry Zone", "Southern Transition Zone", "Eastern Dry Zone"],
        "markets": ["Mysuru", "Bengaluru", "Chamarajanagar", "Madurai"],
        "irrigation": ["Drip irrigation", "Basin irrigation"],
        "cost": [35000, 75000], "yield": [15, 35],
        "price": [5000, 15000], "risk": "Medium to high",
        "risks": ["Budworm", "Root rot", "Bud quality variation", "Perishable flowers", "Price fluctuation"],
        "establishment_cost": [40000, 90000]
    },

    "Chrysanthemum": {
        "description": "Flower crop cultivated for loose flowers, cut flowers, garlands and ornamental markets.",
        "soil": ["Sandy loam", "Red loam", "Well-drained loam"],
        "ph": [6.0, 7.5], "water": "Medium",
        "rainfall": [600, 1200], "temperature": [15, 30],
        "seasons": ["Seasonal planting", "Year-round under managed conditions"],
        "duration": [100, 150],
        "districts": ["Bengaluru Rural", "Kolar", "Chikkaballapur", "Tumakuru", "Mysuru"],
        "zones": ["Eastern Dry Zone", "Southern Dry Zone"],
        "markets": ["Bengaluru", "Mysuru", "Kolar"],
        "irrigation": ["Drip irrigation", "Sprinkler irrigation"],
        "cost": [30000, 65000], "yield": [30, 60],
        "price": [3000, 9000], "risk": "Medium",
        "risks": ["Aphids", "Leaf spot", "Powdery mildew", "Photoperiod sensitivity"]
    },

    "Tuberose": {
        "description": "Perennial bulb flower crop cultivated for fragrant flower spikes used in decoration, garlands and perfume products.",
        "soil": ["Sandy loam", "Red loam", "Well-drained fertile soil"],
        "ph": [6.0, 7.5], "water": "Medium",
        "rainfall": [700, 1500], "temperature": [20, 35],
        "seasons": ["Monsoon planting", "Year-round with irrigation"],
        "duration": [120, 180], "bearing_years": [1, 2],
        "districts": ["Bengaluru Rural", "Kolar", "Chikkaballapur", "Mysuru"],
        "zones": ["Eastern Dry Zone", "Southern Dry Zone"],
        "markets": ["Bengaluru", "Mysuru", "Kolar"],
        "irrigation": ["Drip irrigation", "Furrow irrigation"],
        "cost": [35000, 70000], "yield": [20, 45],
        "price": [4000, 10000], "risk": "Medium",
        "risks": ["Bulb rot", "Thrips", "Flower spike damage", "Market fluctuation"],
        "establishment_cost": [30000, 60000]
    },

    "Gerbera": {
        "description": "High-value cut flower cultivated for bouquets, floral arrangements and commercial flower markets.",
        "soil": ["Well-drained sandy loam", "Cocopeat-based growing media"],
        "ph": [5.5, 6.5], "water": "Medium; sensitive to waterlogging",
        "rainfall": [800, 1500], "temperature": [15, 28],
        "seasons": ["Year-round under protected cultivation"],
        "duration": [365, 730], "bearing_years": [2, 3],
        "districts": ["Bengaluru Rural", "Kolar", "Chikkaballapur", "Hassan"],
        "zones": ["Eastern Dry Zone", "Southern Transition Zone"],
        "markets": ["Bengaluru", "Mysuru", "Hosur"],
        "irrigation": ["Drip irrigation", "Fertigation"],
        "cost": [150000, 300000], "yield": [40, 100],
        "price": [5000, 12000], "risk": "High",
        "risks": ["Powdery mildew", "Root rot", "Thrips", "Protected structure maintenance", "Market rejection"],
        "establishment_cost": [800000, 1800000],
        "cost_basis": "Indicative annual production and maintenance cost; protected structure establishment is separate.",
        "suitability_note": "Recommend only after checking protected cultivation investment, water quality, electricity and buyer access."
    },

    "Carnation": {
        "description": "High-value cut flower cultivated for bouquets, floral arrangements and ornamental markets.",
        "soil": ["Well-drained loam", "Sandy loam", "Protected cultivation media"],
        "ph": [6.0, 7.0], "water": "Medium",
        "rainfall": [700, 1500], "temperature": [10, 25],
        "seasons": ["Year-round under protected cultivation"],
        "duration": [365, 730], "bearing_years": [1, 2],
        "districts": ["Selected suitable high-altitude and protected cultivation locations"],
        "zones": ["Site-specific evaluation required"],
        "markets": ["Bengaluru", "Mysuru", "Hosur"],
        "irrigation": ["Drip irrigation", "Fertigation"],
        "cost": [150000, 300000], "yield": [40, 90],
        "price": [6000, 15000], "risk": "High",
        "risks": ["Fusarium wilt", "Thrips", "Stem cracking", "Temperature sensitivity", "Market rejection"],
        "establishment_cost": [800000, 1800000],
        "cost_basis": "Indicative annual production cost; protected structure establishment is separate.",
        "suitability_note": "Requires suitable climate or protected cultivation and confirmed cut-flower buyers."
    },

    "Lily": {
        "description": "Ornamental bulb flower cultivated for cut flowers, bouquets and premium floral arrangements.",
        "soil": ["Well-drained sandy loam", "Organic loam", "Soilless growing media"],
        "ph": [5.5, 6.8], "water": "Medium",
        "rainfall": [700, 1500], "temperature": [12, 25],
        "seasons": ["Seasonal production", "Protected cultivation"],
        "duration": [90, 150],
        "districts": ["Bengaluru Rural", "Kolar", "Chikkaballapur", "Selected cooler locations"],
        "zones": ["Site-specific evaluation required"],
        "markets": ["Bengaluru", "Mysuru", "Hosur"],
        "irrigation": ["Drip irrigation", "Fertigation"],
        "cost": [80000, 180000], "yield": [10, 25],
        "price": [10000, 25000], "risk": "High",
        "risks": ["Bulb cost", "Botrytis", "Temperature sensitivity", "Storage and transport", "Premium market uncertainty"],
        "establishment_cost": [100000, 300000],
        "suitability_note": "Verify bulb availability, suitable variety, temperature management and premium buyers before recommending."
    },

    "Orchid": {
        "description": "Ornamental flowering plant cultivated for premium cut flowers, potted plants and decorative markets.",
        "soil": ["Bark-based media", "Coco chips", "Well-aerated orchid growing media"],
        "ph": [5.0, 6.5], "water": "Medium to high humidity with controlled watering",
        "rainfall": [1200, 3000], "temperature": [18, 30],
        "seasons": ["Year-round under managed conditions"],
        "duration": [365, 730], "bearing_years": [1, 3],
        "districts": ["Kodagu", "Chikkamagaluru", "Uttara Kannada", "Selected protected locations"],
        "zones": ["Malnad Zone", "Coastal Zone"],
        "markets": ["Bengaluru", "Mangaluru", "Mysuru"],
        "irrigation": ["Mist irrigation", "Drip irrigation"],
        "cost": [100000, 250000], "yield": [5, 20],
        "price": [15000, 40000], "risk": "Very high",
        "risks": ["Fungal diseases", "Humidity management", "High initial investment", "Specialised handling", "Market access"],
        "establishment_cost": [500000, 1500000],
        "cost_basis": "Indicative annual production cost; shade house and infrastructure establishment is separate.",
        "suitability_note": "Select orchid species and production method based on local climate and confirmed buyers."
    },

    "Crossandra": {
        "description": "Perennial flower crop cultivated for loose flowers used in garlands and traditional decoration.",
        "soil": ["Red loam", "Sandy loam", "Well-drained soil"],
        "ph": [6.0, 7.5], "water": "Medium",
        "rainfall": [600, 1200], "temperature": [20, 35],
        "seasons": ["Monsoon planting", "Year-round with irrigation"],
        "duration": [180, 365], "bearing_years": [1, 2],
        "districts": ["Mysuru", "Chamarajanagar", "Bengaluru Rural", "Tumakuru"],
        "zones": ["Southern Dry Zone", "Southern Transition Zone"],
        "markets": ["Mysuru", "Bengaluru", "Chamarajanagar"],
        "irrigation": ["Drip irrigation", "Basin irrigation"],
        "cost": [25000, 50000], "yield": [10, 25],
        "price": [5000, 12000], "risk": "Medium",
        "risks": ["Leaf spot", "Root rot", "Flower quality variation", "Seasonal price fluctuation"],
        "establishment_cost": [25000, 50000]
    },

    "Aster": {
        "description": "Seasonal ornamental flower crop cultivated for loose flowers, cut flowers and decoration.",
        "soil": ["Sandy loam", "Red loam", "Well-drained loam"],
        "ph": [6.0, 7.5], "water": "Medium",
        "rainfall": [600, 1200], "temperature": [15, 30],
        "seasons": ["Seasonal planting"],
        "duration": [100, 140],
        "districts": ["Bengaluru Rural", "Kolar", "Chikkaballapur", "Mysuru"],
        "zones": ["Eastern Dry Zone", "Southern Dry Zone"],
        "markets": ["Bengaluru", "Mysuru", "Kolar"],
        "irrigation": ["Drip irrigation", "Sprinkler irrigation"],
        "cost": [25000, 50000], "yield": [15, 35],
        "price": [3000, 8000], "risk": "Medium",
        "risks": ["Wilt", "Leaf spot", "Aphids", "Seasonal demand variation"]
    },

    "Gladiolus": {
        "description": "Corm-based ornamental crop cultivated for long flower spikes used in bouquets and decoration.",
        "soil": ["Sandy loam", "Well-drained loam", "Red loam"],
        "ph": [6.0, 7.0], "water": "Medium",
        "rainfall": [600, 1200], "temperature": [15, 28],
        "seasons": ["Seasonal planting", "Cooler production periods"],
        "duration": [90, 150],
        "districts": ["Bengaluru Rural", "Kolar", "Chikkaballapur", "Hassan"],
        "zones": ["Eastern Dry Zone", "Southern Transition Zone"],
        "markets": ["Bengaluru", "Mysuru", "Hosur"],
        "irrigation": ["Drip irrigation", "Furrow irrigation"],
        "cost": [40000, 80000], "yield": [15, 35],
        "price": [5000, 12000], "risk": "Medium to high",
        "risks": ["Corm rot", "Thrips", "Fusarium wilt", "Corm storage losses", "Market fluctuation"]
    },

    "Hibiscus": {
        "description": "Perennial flowering shrub cultivated for ornamental flowers, garlands and selected value-added products.",
        "soil": ["Red loam", "Sandy loam", "Well-drained garden soil"],
        "ph": [6.0, 7.5], "water": "Medium",
        "rainfall": [700, 1500], "temperature": [20, 35],
        "seasons": ["Monsoon planting", "Year-round with irrigation"],
        "duration": [180, 365], "bearing_years": [1, 2],
        "districts": ["Mysuru", "Bengaluru Rural", "Tumakuru", "Hassan"],
        "zones": ["Southern Dry Zone", "Eastern Dry Zone"],
        "markets": ["Bengaluru", "Mysuru", "Local ornamental and herbal product buyers"],
        "irrigation": ["Drip irrigation", "Basin irrigation"],
        "cost": [20000, 45000], "yield": [10, 25],
        "price": [3000, 9000], "risk": "Medium",
        "risks": ["Mealybugs", "Aphids", "Leaf spot", "Variable flower demand"],
        "establishment_cost": [20000, 45000],
        "suitability_note": "Flower yield and market value depend strongly on the selected hibiscus type and intended use."
    },

    "Anthurium": {
        "description": "Premium tropical ornamental flower cultivated for cut flowers and potted plant markets.",
        "soil": ["Cocopeat", "Bark-based media", "Well-aerated organic media"],
        "ph": [5.5, 6.5], "water": "Medium to high humidity with good drainage",
        "rainfall": [1500, 3000], "temperature": [18, 30],
        "seasons": ["Year-round under protected cultivation"],
        "duration": [365, 730], "bearing_years": [1, 2],
        "districts": ["Kodagu", "Chikkamagaluru", "Uttara Kannada", "Selected protected locations"],
        "zones": ["Malnad Zone", "Coastal Zone"],
        "markets": ["Bengaluru", "Mangaluru", "Mysuru"],
        "irrigation": ["Drip irrigation", "Mist irrigation"],
        "cost": [100000, 220000], "yield": [5, 20],
        "price": [15000, 40000], "risk": "Very high",
        "risks": ["Bacterial blight", "Root rot", "Humidity management", "High infrastructure cost", "Market rejection"],
        "establishment_cost": [500000, 1200000],
        "cost_basis": "Indicative annual production cost; shade house and infrastructure establishment is separate.",
        "suitability_note": "Requires suitable protected cultivation, humidity management and confirmed premium flower buyers."
    },

    "Bird of Paradise": {
        "description": "Perennial ornamental plant cultivated for distinctive exotic flowers used in premium floral arrangements and landscaping.",
        "soil": ["Rich loam", "Sandy loam", "Well-drained organic soil"],
        "ph": [5.5, 7.5], "water": "Medium",
        "rainfall": [1000, 2000], "temperature": [18, 32],
        "seasons": ["Monsoon planting"],
        "duration": [365, 730], "bearing_years": [2, 4],
        "districts": ["Mysuru", "Kodagu", "Chikkamagaluru", "Uttara Kannada"],
        "zones": ["Southern Transition Zone", "Malnad Zone", "Coastal Zone"],
        "markets": ["Bengaluru", "Mysuru", "Mangaluru"],
        "irrigation": ["Drip irrigation", "Basin irrigation"],
        "cost": [35000, 75000], "yield": [5, 15],
        "price": [10000, 30000], "risk": "High",
        "risks": ["Long time to flowering", "Rhizome rot", "Wind damage", "Limited premium buyers"],
        "establishment_cost": [80000, 180000],
        "cost_basis": "Indicative annual maintenance and harvesting cost after establishment."
    }
}


# ------------------------------------------------------------
# APPLY FLOWER PROFILES
# ------------------------------------------------------------

for crop_name, data in FLOWER_DETAILS.items():

    if crop_name not in CROP_PROFILES:
        continue

    profile = CROP_PROFILES[crop_name]

    profile["description"] = data["description"]
    profile["soil_types"] = data["soil"]
    profile["soil_ph_min"] = data["ph"][0]
    profile["soil_ph_max"] = data["ph"][1]

    profile["water_requirement"] = data["water"]
    profile["rainfall_range_mm"] = data["rainfall"]
    profile["temperature_range_c"] = data["temperature"]

    profile["growing_seasons"] = data["seasons"]
    profile["duration_days"] = data["duration"]
    profile["irrigation_type"] = data["irrigation"]

    profile["suitable_districts"] = data["districts"]
    profile["agro_climatic_zones"] = data["zones"]
    profile["marketing_locations"] = data["markets"]

    profile["cost_per_acre"] = {
        "low": data["cost"][0],
        "high": data["cost"][1],
        "currency": "INR",
        "basis": data.get("cost_basis", "Indicative crop-cycle or annual production cost")
    }

    profile["yield_per_acre_quintals"] = {
        "low": data["yield"][0],
        "high": data["yield"][1]
    }

    profile["expected_selling_price_per_quintal"] = {
        "low": data["price"][0],
        "high": data["price"][1],
        "currency": "INR",
        "price_type": "Indicative prototype estimate"
    }

    low_revenue = data["yield"][0] * data["price"][0]
    high_revenue = data["yield"][1] * data["price"][1]

    profile["expected_gross_revenue"] = {
        "low": low_revenue,
        "high": high_revenue,
        "currency": "INR"
    }

    profile["expected_profit_or_loss"] = {
        "low": low_revenue - data["cost"][1],
        "high": high_revenue - data["cost"][0],
        "currency": "INR",
        "warning": "Illustrative estimate; not a guaranteed return."
    }

    profile["risk_level"] = data["risk"]
    profile["major_risks"] = data["risks"]
    profile["data_status"] = "ESTIMATED_CROP_SPECIFIC_PROTOTYPE"

    if data.get("bearing_years"):
        profile["bearing_years"] = data["bearing_years"]

    if data.get("establishment_cost"):
        profile["establishment_cost_per_acre"] = {
            "low": data["establishment_cost"][0],
            "high": data["establishment_cost"][1],
            "currency": "INR",
            "basis": "Indicative establishment or protected cultivation setup estimate"
        }

    if data.get("suitability_note"):
        profile["suitability_note"] = data["suitability_note"]

    profile.setdefault("source_name", [])
    profile.setdefault("assumptions", [])

    profile["source_name"].append("AgriWise flower prototype estimate")
    profile["assumptions"].append(
        "Indicative values require local horticultural, infrastructure and market verification."
    )

    profile["crop_specific_validation_required"] = True


# ------------------------------------------------------------
# FLOWER CATEGORY AUDIT
# ------------------------------------------------------------

FLOWERS_WITH_MISSING_DATA = []

FLOWER_REQUIRED_FIELDS = [
    "description",
    "soil_types",
    "soil_ph_min",
    "soil_ph_max",
    "water_requirement",
    "rainfall_range_mm",
    "temperature_range_c",
    "growing_seasons",
    "duration_days",
    "suitable_districts",
    "agro_climatic_zones",
    "marketing_locations",
    "cost_per_acre",
    "yield_per_acre_quintals",
    "expected_selling_price_per_quintal",
    "expected_gross_revenue",
    "expected_profit_or_loss",
    "major_risks"
]

for crop_name in FLOWER_DETAILS:

    profile = CROP_PROFILES.get(crop_name, {})

    missing = [
        field for field in FLOWER_REQUIRED_FIELDS
        if profile.get(field) is None or profile.get(field) == ""
    ]

    if crop_name not in CROP_PROFILES:
        missing.append("crop_not_found_in_CROP_PROFILES")

    if missing:
        FLOWERS_WITH_MISSING_DATA.append({
            "crop": crop_name,
            "missing_fields": missing
        })


FLOWERS_NEEDING_VALIDATION = [
    crop for crop, data in FLOWER_DETAILS.items()
    if data.get("suitability_note")
]


if __name__ == "__main__":

    print("\nAGRIWISE FLOWER PROFILE AUDIT")
    print("=" * 45)

    print("Catalogue entries:", len(FLOWER_DETAILS))

    print(
        "Profiles populated:",
        sum(
            1 for crop in FLOWER_DETAILS
            if crop in CROP_PROFILES
            and CROP_PROFILES[crop].get("cost_per_acre")
        )
    )

    print("Missing data:", FLOWERS_WITH_MISSING_DATA)
    print("Crops needing local validation:", FLOWERS_NEEDING_VALIDATION)

    print("\nMarigold profile:")
    print(CROP_PROFILES.get("Marigold", {}))

    if not FLOWERS_WITH_MISSING_DATA:
        print("\nSUCCESS: All 15 flower entries structurally populated.")


# ============================================================
# CATEGORY 10: FODDER CROPS
# Indicative prototype data - requires local validation
# ============================================================

FODDER_DETAILS = {
    "Napier Grass": {
        "description": "Perennial high-biomass grass used for repeated green fodder harvests.",
        "soil_types": ["Loamy", "Sandy loam", "Clay loam"],
        "soil_ph_min": 5.5, "soil_ph_max": 8.0,
        "water_requirement": "High",
        "rainfall_range_mm": [1000, 2500],
        "temperature_range_c": [20, 35],
        "growing_seasons": ["Kharif", "Rabi", "Year-round with irrigation"],
        "duration_days": 75,
        "irrigation_type": "Regular irrigation; repeated cutting",
        "suitable_districts": ["Mysuru", "Mandya", "Hassan", "Tumakuru", "Bengaluru Rural"],
        "agro_climatic_zones": ["Southern Transition Zone", "Southern Dry Zone", "Eastern Dry Zone"],
        "marketing_locations": ["Local dairy farms", "Dairy cooperatives", "Livestock farms"],
        "green_fodder_yield_tonnes_per_acre_per_year": [35, 60],
        "dry_matter_percentage": [15, 22],
        "livestock_suitability": ["Dairy cattle", "Buffaloes", "Goats"],
        "cost_per_acre": {"low": 18000, "high": 35000, "currency": "INR", "basis": "Indicative establishment and annual cultivation; verify cutting and irrigation costs"},
        "yield_per_acre_quintals": {"low": 350, "high": 600},
        "expected_selling_price_per_quintal": {"low": 100, "high": 250, "currency": "INR", "price_type": "Illustrative local green fodder value; not a live market quote"},
        "expected_gross_revenue": {"low": 35000, "high": 150000, "currency": "INR"},
        "expected_profit_or_loss": {"low": 0, "high": 100000, "currency": "INR", "warning": "Highly dependent on repeated harvests, transport and local buyers"},
        "risk_level": "Medium",
        "major_risks": ["High water requirement", "Need for regular cutting", "Transport cost due to bulky fresh fodder"],
        "data_status": "ESTIMATED_CROP_SPECIFIC_PROTOTYPE",
        "source_name": "Indicative agronomic prototype assumptions",
        "assumptions": "Perennial crop; annual production is after establishment. Do not apply annual yield to the first establishment period."
    },

    "Fodder Maize": {
        "description": "Fast-growing annual cereal harvested green for silage or fresh livestock feed.",
        "soil_types": ["Well-drained loam", "Sandy loam", "Clay loam"],
        "soil_ph_min": 5.5, "soil_ph_max": 7.5,
        "water_requirement": "Medium to high",
        "rainfall_range_mm": [500, 1000],
        "temperature_range_c": [18, 32],
        "growing_seasons": ["Kharif", "Rabi with irrigation", "Summer with irrigation"],
        "duration_days": 65,
        "irrigation_type": "Rainfed or supplementary irrigation",
        "suitable_districts": ["Belagavi", "Dharwad", "Haveri", "Mysuru", "Hassan"],
        "agro_climatic_zones": ["Northern Transition Zone", "Central Dry Zone", "Southern Transition Zone"],
        "marketing_locations": ["Dairy farms", "Silage producers", "Livestock farms"],
        "green_fodder_yield_tonnes_per_acre_per_year": [12, 20],
        "dry_matter_percentage": [20, 30],
        "livestock_suitability": ["Dairy cattle", "Buffaloes"],
        "cost_per_acre": {"low": 12000, "high": 22000, "currency": "INR", "basis": "One crop cycle; indicative"},
        "yield_per_acre_quintals": {"low": 120, "high": 200},
        "expected_selling_price_per_quintal": {"low": 100, "high": 250, "currency": "INR", "price_type": "Illustrative green fodder value"},
        "expected_gross_revenue": {"low": 12000, "high": 50000, "currency": "INR"},
        "expected_profit_or_loss": {"low": -10000, "high": 30000, "currency": "INR", "warning": "Silage processing and transport can change returns"},
        "risk_level": "Medium",
        "major_risks": ["Water stress", "Lodging", "Harvest timing affects fodder quality"],
        "data_status": "ESTIMATED_CROP_SPECIFIC_PROTOTYPE",
        "source_name": "Indicative agronomic prototype assumptions",
        "assumptions": "Annual crop; yield is fresh green biomass, not grain yield."
    },

    "Fodder Sorghum": {
        "description": "Drought-tolerant annual forage crop used as green fodder, hay or silage.",
        "soil_types": ["Black soil", "Red loam", "Sandy loam"],
        "soil_ph_min": 5.5, "soil_ph_max": 8.5,
        "water_requirement": "Low to medium",
        "rainfall_range_mm": [400, 800],
        "temperature_range_c": [25, 35],
        "growing_seasons": ["Kharif", "Rabi", "Summer with irrigation"],
        "duration_days": 60,
        "irrigation_type": "Mostly rainfed; supplementary irrigation when needed",
        "suitable_districts": ["Vijayapura", "Bagalkot", "Kalaburagi", "Raichur", "Koppal"],
        "agro_climatic_zones": ["Northern Dry Zone", "North Eastern Dry Zone", "Central Dry Zone"],
        "marketing_locations": ["Dairy farms", "Livestock farms", "Local fodder markets"],
        "green_fodder_yield_tonnes_per_acre_per_year": [10, 18],
        "dry_matter_percentage": [20, 30],
        "livestock_suitability": ["Cattle", "Buffaloes", "Sheep", "Goats"],
        "cost_per_acre": {"low": 9000, "high": 18000, "currency": "INR", "basis": "One crop cycle; indicative"},
        "yield_per_acre_quintals": {"low": 100, "high": 180},
        "expected_selling_price_per_quintal": {"low": 100, "high": 220, "currency": "INR", "price_type": "Illustrative green fodder value"},
        "expected_gross_revenue": {"low": 10000, "high": 39600, "currency": "INR"},
        "expected_profit_or_loss": {"low": -8000, "high": 25000, "currency": "INR", "warning": "Depends on rainfall, fodder quality and local demand"},
        "risk_level": "Medium",
        "major_risks": ["Drought during establishment", "Prussic acid risk in young or stressed plants", "Nitrate accumulation under some stress conditions"],
        "data_status": "ESTIMATED_CROP_SPECIFIC_PROTOTYPE",
        "source_name": "Indicative agronomic prototype assumptions",
        "assumptions": "Do not recommend feeding young, drought-stressed or otherwise suspect sorghum without checking safe harvest stage and local livestock guidance."
    },

    "Lucerne": {
        "description": "Perennial legume fodder rich in protein, suitable for repeated cutting under irrigation.",
        "soil_types": ["Deep loam", "Well-drained clay loam", "Alluvial soil"],
        "soil_ph_min": 6.0, "soil_ph_max": 8.0,
        "water_requirement": "Medium to high",
        "rainfall_range_mm": [500, 900],
        "temperature_range_c": [15, 30],
        "growing_seasons": ["Rabi", "Year-round with irrigation"],
        "duration_days": 90,
        "irrigation_type": "Regular irrigation with good drainage",
        "suitable_districts": ["Belagavi", "Dharwad", "Mysuru", "Hassan", "Mandya"],
        "agro_climatic_zones": ["Northern Transition Zone", "Southern Transition Zone", "Southern Dry Zone"],
        "marketing_locations": ["Dairy farms", "Fodder suppliers", "Livestock farms"],
        "green_fodder_yield_tonnes_per_acre_per_year": [20, 35],
        "dry_matter_percentage": [18, 25],
        "livestock_suitability": ["Dairy cattle", "Buffaloes", "Goats", "Sheep"],
        "cost_per_acre": {"low": 18000, "high": 32000, "currency": "INR", "basis": "Indicative establishment and annual maintenance"},
        "yield_per_acre_quintals": {"low": 200, "high": 350},
        "expected_selling_price_per_quintal": {"low": 150, "high": 350, "currency": "INR", "price_type": "Illustrative green fodder value"},
        "expected_gross_revenue": {"low": 30000, "high": 122500, "currency": "INR"},
        "expected_profit_or_loss": {"low": -2000, "high": 90000, "currency": "INR", "warning": "Repeated cutting and irrigation costs affect returns"},
        "risk_level": "Medium",
        "major_risks": ["Waterlogging", "Poor establishment", "Bloat risk when fed as lush legume fodder"],
        "data_status": "ESTIMATED_CROP_SPECIFIC_PROTOTYPE",
        "source_name": "Indicative agronomic prototype assumptions",
        "assumptions": "Perennial forage; mature production depends on stand age, variety and cutting management."
    },

    "Berseem": {
        "description": "Cool-season annual legume fodder with good palatability and protein content.",
        "soil_types": ["Fertile loam", "Clay loam", "Alluvial soil"],
        "soil_ph_min": 6.0, "soil_ph_max": 8.0,
        "water_requirement": "High",
        "rainfall_range_mm": [400, 800],
        "temperature_range_c": [15, 25],
        "growing_seasons": ["Rabi"],
        "duration_days": 90,
        "irrigation_type": "Frequent irrigation",
        "suitable_districts": ["Belagavi", "Dharwad", "Haveri", "Mysuru"],
        "agro_climatic_zones": ["Northern Transition Zone", "Southern Transition Zone"],
        "marketing_locations": ["Dairy farms", "Livestock farms", "Local fodder suppliers"],
        "green_fodder_yield_tonnes_per_acre_per_year": [15, 25],
        "dry_matter_percentage": [15, 22],
        "livestock_suitability": ["Dairy cattle", "Buffaloes", "Sheep", "Goats"],
        "cost_per_acre": {"low": 14000, "high": 25000, "currency": "INR", "basis": "One Rabi season; indicative"},
        "yield_per_acre_quintals": {"low": 150, "high": 250},
        "expected_selling_price_per_quintal": {"low": 120, "high": 300, "currency": "INR", "price_type": "Illustrative green fodder value"},
        "expected_gross_revenue": {"low": 18000, "high": 75000, "currency": "INR"},
        "expected_profit_or_loss": {"low": -7000, "high": 50000, "currency": "INR", "warning": "Suitable season and irrigation are essential"},
        "risk_level": "Medium",
        "major_risks": ["Heat sensitivity", "High irrigation requirement", "Bloat risk if fed excessively as lush legume fodder"],
        "data_status": "ESTIMATED_CROP_SPECIFIC_PROTOTYPE",
        "source_name": "Indicative agronomic prototype assumptions",
        "assumptions": "Cool-season fodder; verify local suitability before recommending in warmer districts."
    },

    "Fodder Cowpea": {
        "description": "Short-duration annual legume used as nutritious green fodder and for improving soil nitrogen.",
        "soil_types": ["Sandy loam", "Red loam", "Well-drained loam"],
        "soil_ph_min": 5.5, "soil_ph_max": 7.5,
        "water_requirement": "Low to medium",
        "rainfall_range_mm": [400, 900],
        "temperature_range_c": [20, 35],
        "growing_seasons": ["Kharif", "Summer with irrigation"],
        "duration_days": 55,
        "irrigation_type": "Rainfed or supplementary irrigation",
        "suitable_districts": ["Mysuru", "Mandya", "Hassan", "Tumakuru", "Chitradurga"],
        "agro_climatic_zones": ["Southern Dry Zone", "Central Dry Zone", "Southern Transition Zone"],
        "marketing_locations": ["Dairy farms", "Livestock farms", "Local fodder markets"],
        "green_fodder_yield_tonnes_per_acre_per_year": [8, 14],
        "dry_matter_percentage": [18, 25],
        "livestock_suitability": ["Cattle", "Buffaloes", "Sheep", "Goats"],
        "cost_per_acre": {"low": 8000, "high": 16000, "currency": "INR", "basis": "One crop cycle; indicative"},
        "yield_per_acre_quintals": {"low": 80, "high": 140},
        "expected_selling_price_per_quintal": {"low": 120, "high": 280, "currency": "INR", "price_type": "Illustrative green fodder value"},
        "expected_gross_revenue": {"low": 9600, "high": 39200, "currency": "INR"},
        "expected_profit_or_loss": {"low": -6400, "high": 25000, "currency": "INR", "warning": "Returns depend on local fodder demand"},
        "risk_level": "Low to medium",
        "major_risks": ["Waterlogging", "Pest damage", "Poor fodder quality if harvest is delayed"],
        "data_status": "ESTIMATED_CROP_SPECIFIC_PROTOTYPE",
        "source_name": "Indicative agronomic prototype assumptions",
        "assumptions": "Annual crop; fresh biomass estimate for one crop cycle."
    },

    "Fodder Oats": {
        "description": "Cool-season annual cereal forage used as green fodder, hay or silage.",
        "soil_types": ["Loam", "Clay loam", "Well-drained fertile soil"],
        "soil_ph_min": 5.5, "soil_ph_max": 7.5,
        "water_requirement": "Medium",
        "rainfall_range_mm": [450, 800],
        "temperature_range_c": [15, 25],
        "growing_seasons": ["Rabi"],
        "duration_days": 75,
        "irrigation_type": "Rainfed or 2-3 supplementary irrigations where required",
        "suitable_districts": ["Belagavi", "Dharwad", "Haveri", "Mysuru", "Hassan"],
        "agro_climatic_zones": ["Northern Transition Zone", "Southern Transition Zone"],
        "marketing_locations": ["Dairy farms", "Silage producers", "Livestock farms"],
        "green_fodder_yield_tonnes_per_acre_per_year": [10, 18],
        "dry_matter_percentage": [18, 25],
        "livestock_suitability": ["Dairy cattle", "Buffaloes", "Sheep", "Goats"],
        "cost_per_acre": {"low": 10000, "high": 19000, "currency": "INR", "basis": "One Rabi crop cycle; indicative"},
        "yield_per_acre_quintals": {"low": 100, "high": 180},
        "expected_selling_price_per_quintal": {"low": 100, "high": 250, "currency": "INR", "price_type": "Illustrative green fodder value"},
        "expected_gross_revenue": {"low": 10000, "high": 45000, "currency": "INR"},
        "expected_profit_or_loss": {"low": -9000, "high": 30000, "currency": "INR", "warning": "Cool-season suitability and buyer access affect returns"},
        "risk_level": "Medium",
        "major_risks": ["Heat stress", "Rust disease", "Poor growth under water stress"],
        "data_status": "ESTIMATED_CROP_SPECIFIC_PROTOTYPE",
        "source_name": "Indicative agronomic prototype assumptions",
        "assumptions": "Annual cool-season crop; green biomass estimate."
    },

    "Fodder Bajra": {
        "description": "Pearl millet grown as a drought-tolerant annual green fodder crop.",
        "soil_types": ["Sandy loam", "Red soil", "Light black soil"],
        "soil_ph_min": 5.5, "soil_ph_max": 8.0,
        "water_requirement": "Low to medium",
        "rainfall_range_mm": [300, 700],
        "temperature_range_c": [25, 38],
        "growing_seasons": ["Kharif", "Summer with irrigation"],
        "duration_days": 55,
        "irrigation_type": "Mostly rainfed; supplementary irrigation when needed",
        "suitable_districts": ["Vijayapura", "Bagalkot", "Koppal", "Raichur", "Chitradurga"],
        "agro_climatic_zones": ["Northern Dry Zone", "Central Dry Zone", "North Eastern Dry Zone"],
        "marketing_locations": ["Dairy farms", "Livestock farms", "Local fodder markets"],
        "green_fodder_yield_tonnes_per_acre_per_year": [8, 14],
        "dry_matter_percentage": [20, 30],
        "livestock_suitability": ["Cattle", "Buffaloes", "Sheep", "Goats"],
        "cost_per_acre": {"low": 8000, "high": 16000, "currency": "INR", "basis": "One crop cycle; indicative"},
        "yield_per_acre_quintals": {"low": 80, "high": 140},
        "expected_selling_price_per_quintal": {"low": 100, "high": 220, "currency": "INR", "price_type": "Illustrative green fodder value"},
        "expected_gross_revenue": {"low": 8000, "high": 30800, "currency": "INR"},
        "expected_profit_or_loss": {"low": -8000, "high": 22000, "currency": "INR", "warning": "Depends on rainfall and local demand"},
        "risk_level": "Medium",
        "major_risks": ["Drought", "Bird damage", "Prussic acid risk in young or stressed plants"],
        "data_status": "ESTIMATED_CROP_SPECIFIC_PROTOTYPE",
        "source_name": "Indicative agronomic prototype assumptions",
        "assumptions": "Harvest at a safe growth stage; do not feed young or drought-stressed plants without local expert guidance."
    },

    "Guinea Grass": {
        "description": "Perennial tropical grass suitable for repeated cutting and cut-and-carry livestock feeding.",
        "soil_types": ["Loam", "Sandy loam", "Clay loam"],
        "soil_ph_min": 5.0, "soil_ph_max": 8.0,
        "water_requirement": "Medium to high",
        "rainfall_range_mm": [800, 2000],
        "temperature_range_c": [20, 35],
        "growing_seasons": ["Kharif", "Year-round with irrigation"],
        "duration_days": 75,
        "irrigation_type": "Rainfed in suitable rainfall areas; irrigation in dry periods",
        "suitable_districts": ["Mysuru", "Hassan", "Kodagu", "Shivamogga", "Chikkamagaluru"],
        "agro_climatic_zones": ["Southern Transition Zone", "Hilly Zone", "Coastal Zone"],
        "marketing_locations": ["Dairy farms", "Livestock farms", "Fodder suppliers"],
        "green_fodder_yield_tonnes_per_acre_per_year": [20, 35],
        "dry_matter_percentage": [18, 25],
        "livestock_suitability": ["Dairy cattle", "Buffaloes", "Goats"],
        "cost_per_acre": {"low": 15000, "high": 28000, "currency": "INR", "basis": "Indicative establishment and annual maintenance"},
        "yield_per_acre_quintals": {"low": 200, "high": 350},
        "expected_selling_price_per_quintal": {"low": 100, "high": 250, "currency": "INR", "price_type": "Illustrative green fodder value"},
        "expected_gross_revenue": {"low": 20000, "high": 87500, "currency": "INR"},
        "expected_profit_or_loss": {"low": -8000, "high": 60000, "currency": "INR", "warning": "Repeated cutting and water availability determine returns"},
        "risk_level": "Medium",
        "major_risks": ["Poor performance under prolonged drought", "Weed competition during establishment", "Declining quality if cutting is delayed"],
        "data_status": "ESTIMATED_CROP_SPECIFIC_PROTOTYPE",
        "source_name": "Indicative agronomic prototype assumptions",
        "assumptions": "Perennial grass; annual yield assumes a well-established stand and repeated cuts."
    },

    "Stylo": {
        "description": "Perennial forage legume suitable for dryland grazing and soil improvement.",
        "soil_types": ["Sandy soil", "Red loam", "Well-drained lateritic soil"],
        "soil_ph_min": 5.0, "soil_ph_max": 7.5,
        "water_requirement": "Low",
        "rainfall_range_mm": [500, 1200],
        "temperature_range_c": [20, 35],
        "growing_seasons": ["Kharif"],
        "duration_days": 120,
        "irrigation_type": "Mostly rainfed after establishment",
        "suitable_districts": ["Chitradurga", "Tumakuru", "Chikkaballapur", "Kolar", "Ballari"],
        "agro_climatic_zones": ["Central Dry Zone", "Eastern Dry Zone", "Northern Dry Zone"],
        "marketing_locations": ["Livestock farms", "Sheep and goat farms", "Pasture users"],
        "green_fodder_yield_tonnes_per_acre_per_year": [4, 9],
        "dry_matter_percentage": [20, 30],
        "livestock_suitability": ["Sheep", "Goats", "Cattle"],
        "cost_per_acre": {"low": 7000, "high": 15000, "currency": "INR", "basis": "Indicative establishment and maintenance"},
        "yield_per_acre_quintals": {"low": 40, "high": 90},
        "expected_selling_price_per_quintal": {"low": 120, "high": 250, "currency": "INR", "price_type": "Illustrative green fodder value"},
        "expected_gross_revenue": {"low": 4800, "high": 22500, "currency": "INR"},
        "expected_profit_or_loss": {"low": -10000, "high": 15000, "currency": "INR", "warning": "Often more valuable as grazing and soil improvement than as a transported fresh-fodder sale"},
        "risk_level": "Medium",
        "major_risks": ["Slow establishment", "Poor performance in waterlogged soil", "Seed availability"],
        "data_status": "ESTIMATED_CROP_SPECIFIC_PROTOTYPE",
        "source_name": "Indicative agronomic prototype assumptions",
        "assumptions": "Perennial forage legume; local variety and grazing management affect yield."
    },

    "Hedge Lucerne": {
        "description": "Perennial shrubby legume used for cut-and-carry fodder, especially in dryland systems.",
        "soil_types": ["Red soil", "Sandy loam", "Well-drained loam"],
        "soil_ph_min": 5.5, "soil_ph_max": 8.0,
        "water_requirement": "Low to medium",
        "rainfall_range_mm": [500, 1000],
        "temperature_range_c": [20, 35],
        "growing_seasons": ["Kharif", "Year-round after establishment"],
        "duration_days": 120,
        "irrigation_type": "Rainfed after establishment; occasional irrigation in dry periods",
        "suitable_districts": ["Chitradurga", "Tumakuru", "Kolar", "Chikkaballapur", "Mysuru"],
        "agro_climatic_zones": ["Central Dry Zone", "Eastern Dry Zone", "Southern Dry Zone"],
        "marketing_locations": ["Dairy farms", "Goat farms", "Livestock farms"],
        "green_fodder_yield_tonnes_per_acre_per_year": [8, 15],
        "dry_matter_percentage": [20, 30],
        "livestock_suitability": ["Goats", "Sheep", "Cattle"],
        "cost_per_acre": {"low": 10000, "high": 22000, "currency": "INR", "basis": "Indicative establishment and annual maintenance"},
        "yield_per_acre_quintals": {"low": 80, "high": 150},
        "expected_selling_price_per_quintal": {"low": 120, "high": 280, "currency": "INR", "price_type": "Illustrative green fodder value"},
        "expected_gross_revenue": {"low": 9600, "high": 42000, "currency": "INR"},
        "expected_profit_or_loss": {"low": -12000, "high": 30000, "currency": "INR", "warning": "Establishment and local use determine economic value"},
        "risk_level": "Medium",
        "major_risks": ["Slow establishment", "Poor drainage", "Need for appropriate pruning and feeding management"],
        "data_status": "ESTIMATED_CROP_SPECIFIC_PROTOTYPE",
        "source_name": "Indicative agronomic prototype assumptions",
        "assumptions": "Perennial shrub; production estimates assume established plants."
    },

    "Desmanthus": {
        "description": "Perennial tropical forage legume used for protein-rich fodder and pasture improvement.",
        "soil_types": ["Red loam", "Sandy loam", "Black soil with drainage"],
        "soil_ph_min": 5.0, "soil_ph_max": 8.0,
        "water_requirement": "Low to medium",
        "rainfall_range_mm": [500, 1200],
        "temperature_range_c": [20, 35],
        "growing_seasons": ["Kharif", "Year-round after establishment"],
        "duration_days": 120,
        "irrigation_type": "Mostly rainfed after establishment",
        "suitable_districts": ["Mysuru", "Tumakuru", "Chitradurga", "Kolar", "Hassan"],
        "agro_climatic_zones": ["Southern Dry Zone", "Central Dry Zone", "Eastern Dry Zone"],
        "marketing_locations": ["Dairy farms", "Goat farms", "Livestock farms"],
        "green_fodder_yield_tonnes_per_acre_per_year": [8, 15],
        "dry_matter_percentage": [20, 30],
        "livestock_suitability": ["Cattle", "Goats", "Sheep"],
        "cost_per_acre": {"low": 9000, "high": 19000, "currency": "INR", "basis": "Indicative establishment and maintenance"},
        "yield_per_acre_quintals": {"low": 80, "high": 150},
        "expected_selling_price_per_quintal": {"low": 120, "high": 280, "currency": "INR", "price_type": "Illustrative green fodder value"},
        "expected_gross_revenue": {"low": 9600, "high": 42000, "currency": "INR"},
        "expected_profit_or_loss": {"low": -9400, "high": 30000, "currency": "INR", "warning": "Local adoption and livestock demand affect returns"},
        "risk_level": "Medium",
        "major_risks": ["Seed establishment", "Waterlogging", "Poor management of mixed pasture"],
        "data_status": "ESTIMATED_CROP_SPECIFIC_PROTOTYPE",
        "source_name": "Indicative agronomic prototype assumptions",
        "assumptions": "Perennial legume; yield is for an established stand."
    },

    "Para Grass": {
        "description": "Perennial tropical grass adapted to moist areas and used for cut-and-carry fodder.",
        "soil_types": ["Moist loam", "Clay loam", "Seasonally wet soil"],
        "soil_ph_min": 5.0, "soil_ph_max": 8.0,
        "water_requirement": "High",
        "rainfall_range_mm": [1000, 2500],
        "temperature_range_c": [22, 35],
        "growing_seasons": ["Kharif", "Year-round in moist areas"],
        "duration_days": 75,
        "irrigation_type": "Frequent moisture; suitable for moist and low-lying areas",
        "suitable_districts": ["Udupi", "Dakshina Kannada", "Uttara Kannada", "Shivamogga", "Kodagu"],
        "agro_climatic_zones": ["Coastal Zone", "Hilly Zone", "Southern Transition Zone"],
        "marketing_locations": ["Dairy farms", "Livestock farms", "Local fodder suppliers"],
        "green_fodder_yield_tonnes_per_acre_per_year": [15, 30],
        "dry_matter_percentage": [15, 22],
        "livestock_suitability": ["Cattle", "Buffaloes"],
        "cost_per_acre": {"low": 13000, "high": 26000, "currency": "INR", "basis": "Indicative establishment and maintenance"},
        "yield_per_acre_quintals": {"low": 150, "high": 300},
        "expected_selling_price_per_quintal": {"low": 100, "high": 220, "currency": "INR", "price_type": "Illustrative green fodder value"},
        "expected_gross_revenue": {"low": 15000, "high": 66000, "currency": "INR"},
        "expected_profit_or_loss": {"low": -11000, "high": 50000, "currency": "INR", "warning": "Do not recommend in dry locations without assured irrigation"},
        "risk_level": "Medium",
        "major_risks": ["Water shortage", "Poor establishment in dry soil", "Low suitability for dryland farms"],
        "data_status": "ESTIMATED_CROP_SPECIFIC_PROTOTYPE",
        "source_name": "Indicative agronomic prototype assumptions",
        "assumptions": "Perennial grass; annual yield assumes moist conditions and repeated harvests."
    },

    "Rhodes Grass": {
        "description": "Perennial grass used for hay, grazing and cut-and-carry fodder in tropical and subtropical regions.",
        "soil_types": ["Sandy loam", "Red loam", "Well-drained clay loam"],
        "soil_ph_min": 5.5, "soil_ph_max": 8.5,
        "water_requirement": "Low to medium",
        "rainfall_range_mm": [500, 1200],
        "temperature_range_c": [20, 35],
        "growing_seasons": ["Kharif", "Year-round with suitable moisture"],
        "duration_days": 90,
        "irrigation_type": "Rainfed in suitable rainfall areas; supplementary irrigation in dry periods",
        "suitable_districts": ["Chitradurga", "Tumakuru", "Mysuru", "Belagavi", "Dharwad"],
        "agro_climatic_zones": ["Central Dry Zone", "Southern Dry Zone", "Northern Transition Zone"],
        "marketing_locations": ["Dairy farms", "Hay producers", "Livestock farms"],
        "green_fodder_yield_tonnes_per_acre_per_year": [10, 20],
        "dry_matter_percentage": [20, 30],
        "livestock_suitability": ["Cattle", "Sheep", "Goats"],
        "cost_per_acre": {"low": 12000, "high": 24000, "currency": "INR", "basis": "Indicative establishment and annual maintenance"},
        "yield_per_acre_quintals": {"low": 100, "high": 200},
        "expected_selling_price_per_quintal": {"low": 100, "high": 250, "currency": "INR", "price_type": "Illustrative green fodder value"},
        "expected_gross_revenue": {"low": 10000, "high": 50000, "currency": "INR"},
        "expected_profit_or_loss": {"low": -14000, "high": 38000, "currency": "INR", "warning": "Hay quality, moisture and buyer access affect selling value"},
        "risk_level": "Medium",
        "major_risks": ["Poor establishment", "Water stress", "Reduced quality when over-mature"],
        "data_status": "ESTIMATED_CROP_SPECIFIC_PROTOTYPE",
        "source_name": "Indicative agronomic prototype assumptions",
        "assumptions": "Perennial grass; annual production assumes established stand and suitable cutting intervals."
    },

    "Fodder Sunflower": {
        "description": "Annual broad-leaved crop grown as green fodder or as part of mixed forage systems.",
        "soil_types": ["Loam", "Sandy loam", "Black soil with good drainage"],
        "soil_ph_min": 6.0, "soil_ph_max": 8.0,
        "water_requirement": "Medium",
        "rainfall_range_mm": [400, 800],
        "temperature_range_c": [20, 35],
        "growing_seasons": ["Kharif", "Rabi with irrigation", "Summer with irrigation"],
        "duration_days": 75,
        "irrigation_type": "Rainfed or supplementary irrigation",
        "suitable_districts": ["Vijayapura", "Bagalkot", "Dharwad", "Haveri", "Mysuru"],
        "agro_climatic_zones": ["Northern Dry Zone", "Northern Transition Zone", "Southern Dry Zone"],
        "marketing_locations": ["Dairy farms", "Livestock farms", "Local fodder suppliers"],
        "green_fodder_yield_tonnes_per_acre_per_year": [8, 14],
        "dry_matter_percentage": [18, 25],
        "livestock_suitability": ["Cattle", "Buffaloes", "Sheep", "Goats"],
        "cost_per_acre": {"low": 10000, "high": 19000, "currency": "INR", "basis": "One crop cycle; indicative"},
        "yield_per_acre_quintals": {"low": 80, "high": 140},
        "expected_selling_price_per_quintal": {"low": 100, "high": 220, "currency": "INR", "price_type": "Illustrative green fodder value"},
        "expected_gross_revenue": {"low": 8000, "high": 30800, "currency": "INR"},
        "expected_profit_or_loss": {"low": -11000, "high": 20000, "currency": "INR", "warning": "Market for fresh fodder may be limited"},
        "risk_level": "Medium",
        "major_risks": ["Bird damage", "Water stress", "Fodder quality depends on harvest stage"],
        "data_status": "ESTIMATED_CROP_SPECIFIC_PROTOTYPE",
        "source_name": "Indicative agronomic prototype assumptions",
        "assumptions": "Annual forage crop; yield is fresh biomass, not seed yield."
    }
}


# Add the fodder profiles to the main crop profile dictionary.
for crop_name, details in FODDER_DETAILS.items():
    if crop_name not in CROP_PROFILES:
        print(f"WARNING: {crop_name} is missing from CROP_PROFILES")
        continue

    CROP_PROFILES[crop_name].update(details)

FODDER_WITH_MISSING_DATA = [
    crop for crop in FODDER_DETAILS
    if crop not in CROP_PROFILES
    or not CROP_PROFILES[crop].get("cost_per_acre")
    or not CROP_PROFILES[crop].get("green_fodder_yield_tonnes_per_acre_per_year")
]

if __name__ == "__main__":
    print("Fodder profiles added:", len(FODDER_DETAILS))
    print("Fodder profiles populated:", sum(
        1 for crop in FODDER_DETAILS
        if crop in CROP_PROFILES
        and CROP_PROFILES[crop].get("green_fodder_yield_tonnes_per_acre_per_year")
    ))
    print("Fodder profiles missing data:", FODDER_WITH_MISSING_DATA)


# ============================================================
# CATEGORY 11: TREES AND MULTIPURPOSE CROPS
# Indicative prototype estimates - local validation required
# ============================================================

TREE_DETAILS = {

    "Teak": {
        "description": "High-value timber tree grown for durable wood.",
        "product_type": ["Timber"],
        "soil_types": ["Deep loam", "Well-drained red soil", "Alluvial soil"],
        "soil_ph_min": 6.0, "soil_ph_max": 8.0,
        "water_requirement": "Medium",
        "rainfall_range_mm": [750, 2500],
        "temperature_range_c": [20, 38],
        "duration_days": 7300,
        "first_harvest_years": [15, 25],
        "commercial_maturity_years": [25, 40],
        "suitable_districts": ["Mysuru", "Hassan", "Kodagu", "Shivamogga", "Chikkamagaluru"],
        "agro_climatic_zones": ["Hilly Zone", "Southern Transition Zone", "Coastal Zone"],
        "irrigation_type": "Supplementary irrigation during establishment",
        "establishment_cost_per_acre": {"low": 30000, "high": 70000, "currency": "INR"},
        "annual_maintenance_cost_per_acre": {"low": 5000, "high": 12000, "currency": "INR"},
        "first_harvest_years_range": [15, 25],
        "mature_yield": {"value": None, "unit": "Cubic metres of timber per acre", "status": "Requires spacing and site-specific inventory"},
        "expected_selling_price": {"value": None, "unit": "INR per cubic metre", "status": "Requires verified timber grade and legal market quotation"},
        "risk_level": "High",
        "major_risks": ["Long investment period", "Fire", "Theft", "Pests", "Timber harvesting and transit regulations"],
        "legal_checks": ["Verify Karnataka tree-felling and transit requirements before planting or harvesting"],
        "data_status": "ESTIMATED_ESTABLISHMENT_COST; TIMBER_REVENUE_UNVERIFIED",
        "source_name": "Indicative prototype assumptions",
        "assumptions": "Do not calculate guaranteed profit without tree count, survival rate, timber volume, grade and verified sale price."
    },

    "Sandalwood": {
        "description": "High-value aromatic heartwood tree; a parasitic plant requiring suitable host plants.",
        "product_type": ["Heartwood", "Sandalwood oil"],
        "soil_types": ["Red soil", "Sandy loam", "Well-drained loam"],
        "soil_ph_min": 6.0, "soil_ph_max": 8.0,
        "water_requirement": "Low to medium",
        "rainfall_range_mm": [500, 1600],
        "temperature_range_c": [15, 35],
        "duration_days": 4380,
        "first_harvest_years": [12, 15],
        "commercial_maturity_years": [15, 20],
        "suitable_districts": ["Mysuru", "Chamarajanagar", "Tumakuru", "Kolar", "Chikkaballapur"],
        "agro_climatic_zones": ["Southern Dry Zone", "Eastern Dry Zone", "Central Dry Zone"],
        "irrigation_type": "Supplementary irrigation during establishment; suitable host plants required",
        "establishment_cost_per_acre": {"low": 40000, "high": 100000, "currency": "INR"},
        "annual_maintenance_cost_per_acre": {"low": 8000, "high": 18000, "currency": "INR"},
        "first_harvest_years_range": [12, 15],
        "mature_yield": {"value": None, "unit": "Kilograms of heartwood per acre", "status": "Depends on tree survival, age and heartwood formation"},
        "expected_selling_price": {"value": None, "unit": "INR per kilogram", "status": "Requires verified legal buyer and heartwood grade"},
        "risk_level": "Very high",
        "major_risks": ["Theft", "Long gestation", "Host plant management", "Heartwood variability", "Disease"],
        "legal_checks": ["Verify current Karnataka sandalwood ownership, registration, harvesting, transport and sale requirements"],
        "data_status": "ESTIMATED_ESTABLISHMENT_COST; HEARTWOOD_REVENUE_UNVERIFIED",
        "source_name": "Indicative prototype assumptions",
        "assumptions": "Never promise a fixed sandalwood income. Revenue requires legal verification and measured heartwood quantity and quality."
    },

    "Mahogany": {
        "description": "Timber tree cultivated for wood production.",
        "product_type": ["Timber"],
        "soil_types": ["Deep loam", "Sandy loam", "Well-drained red soil"],
        "soil_ph_min": 5.5, "soil_ph_max": 7.5,
        "water_requirement": "Medium",
        "rainfall_range_mm": [1000, 2500],
        "temperature_range_c": [20, 35],
        "duration_days": 5475,
        "first_harvest_years": [15, 25],
        "commercial_maturity_years": [20, 30],
        "suitable_districts": ["Kodagu", "Hassan", "Shivamogga", "Mysuru", "Chikkamagaluru"],
        "agro_climatic_zones": ["Hilly Zone", "Southern Transition Zone", "Coastal Zone"],
        "irrigation_type": "Regular irrigation during early establishment",
        "establishment_cost_per_acre": {"low": 25000, "high": 60000, "currency": "INR"},
        "annual_maintenance_cost_per_acre": {"low": 5000, "high": 12000, "currency": "INR"},
        "first_harvest_years_range": [15, 25],
        "mature_yield": {"value": None, "unit": "Cubic metres of timber per acre", "status": "Requires site-specific inventory"},
        "expected_selling_price": {"value": None, "unit": "INR per cubic metre", "status": "Requires verified timber quotation"},
        "risk_level": "High",
        "major_risks": ["Long investment period", "Pests", "Fire", "Timber market uncertainty"],
        "legal_checks": ["Verify species identification and Karnataka tree-felling and transit rules"],
        "data_status": "ESTIMATED_ESTABLISHMENT_COST; TIMBER_REVENUE_UNVERIFIED",
        "source_name": "Indicative prototype assumptions",
        "assumptions": "Timber income cannot be predicted from planting cost alone."
    },

    "Melia Dubia": {
        "description": "Fast-growing timber tree commonly considered for agroforestry and industrial wood.",
        "product_type": ["Industrial timber", "Plywood wood"],
        "soil_types": ["Red loam", "Sandy loam", "Well-drained black soil"],
        "soil_ph_min": 5.5, "soil_ph_max": 8.0,
        "water_requirement": "Medium",
        "rainfall_range_mm": [700, 1500],
        "temperature_range_c": [20, 38],
        "duration_days": 2190,
        "first_harvest_years": [5, 8],
        "commercial_maturity_years": [6, 10],
        "suitable_districts": ["Hassan", "Mysuru", "Tumakuru", "Mandya", "Chikkaballapur"],
        "agro_climatic_zones": ["Southern Dry Zone", "Central Dry Zone", "Southern Transition Zone"],
        "irrigation_type": "Regular irrigation during establishment; supplementary irrigation later",
        "establishment_cost_per_acre": {"low": 25000, "high": 50000, "currency": "INR"},
        "annual_maintenance_cost_per_acre": {"low": 5000, "high": 12000, "currency": "INR"},
        "first_harvest_years_range": [5, 8],
        "mature_yield": {"value": None, "unit": "Cubic metres of timber per acre", "status": "Depends on spacing, girth and survival"},
        "expected_selling_price": {"value": None, "unit": "INR per cubic metre", "status": "Requires confirmed industrial buyer"},
        "risk_level": "Medium to high",
        "major_risks": ["Industrial buyer dependency", "Water stress", "Wind damage", "Timber price variation"],
        "legal_checks": ["Verify applicable tree-felling and transit rules"],
        "data_status": "ESTIMATED_ESTABLISHMENT_COST; TIMBER_REVENUE_UNVERIFIED",
        "source_name": "Indicative prototype assumptions",
        "assumptions": "Confirm plywood or timber buyer specifications before planting commercially."
    },

    "Silver Oak": {
        "description": "Agroforestry and shade tree commonly grown alongside plantation crops.",
        "product_type": ["Timber", "Shade", "Farm boundary planting"],
        "soil_types": ["Deep loam", "Red soil", "Well-drained lateritic soil"],
        "soil_ph_min": 5.0, "soil_ph_max": 7.5,
        "water_requirement": "Medium",
        "rainfall_range_mm": [1000, 2500],
        "temperature_range_c": [15, 32],
        "duration_days": 3650,
        "first_harvest_years": [10, 15],
        "commercial_maturity_years": [15, 25],
        "suitable_districts": ["Kodagu", "Chikkamagaluru", "Hassan", "Shivamogga", "Uttara Kannada"],
        "agro_climatic_zones": ["Hilly Zone", "Coastal Zone", "Southern Transition Zone"],
        "irrigation_type": "Supplementary irrigation during establishment",
        "establishment_cost_per_acre": {"low": 18000, "high": 40000, "currency": "INR"},
        "annual_maintenance_cost_per_acre": {"low": 3000, "high": 9000, "currency": "INR"},
        "first_harvest_years_range": [10, 15],
        "mature_yield": {"value": None, "unit": "Cubic metres of timber per acre", "status": "Depends on planting arrangement and harvest size"},
        "expected_selling_price": {"value": None, "unit": "INR per cubic metre", "status": "Requires local timber market verification"},
        "risk_level": "Medium",
        "major_risks": ["Wind damage", "Competition for light and water", "Timber market uncertainty"],
        "legal_checks": ["Verify local harvesting and transit requirements"],
        "data_status": "ESTIMATED_ESTABLISHMENT_COST; TIMBER_REVENUE_UNVERIFIED",
        "source_name": "Indicative prototype assumptions",
        "assumptions": "For boundary or shade planting, calculate income based on actual tree count rather than a full-acre plantation."
    },

    "Neem": {
        "description": "Multipurpose drought-tolerant tree used for shade, seed, oil and traditional products.",
        "product_type": ["Seeds", "Neem oil", "Leaves", "Timber"],
        "soil_types": ["Red soil", "Sandy soil", "Black soil with drainage"],
        "soil_ph_min": 5.0, "soil_ph_max": 8.5,
        "water_requirement": "Low",
        "rainfall_range_mm": [400, 1200],
        "temperature_range_c": [20, 40],
        "duration_days": 1825,
        "first_harvest_years": [4, 7],
        "commercial_maturity_years": [8, 15],
        "suitable_districts": ["Vijayapura", "Bagalkot", "Kolar", "Chitradurga", "Tumakuru"],
        "agro_climatic_zones": ["Northern Dry Zone", "Central Dry Zone", "Eastern Dry Zone"],
        "irrigation_type": "Water during establishment; generally low irrigation after establishment",
        "establishment_cost_per_acre": {"low": 12000, "high": 30000, "currency": "INR"},
        "annual_maintenance_cost_per_acre": {"low": 2000, "high": 6000, "currency": "INR"},
        "first_harvest_years_range": [4, 7],
        "mature_yield": {"value": None, "unit": "Kilograms of seeds per acre per year", "status": "Varies with age, tree count and rainfall"},
        "expected_selling_price": {"value": None, "unit": "INR per kilogram of seeds", "status": "Requires local buyer quotation"},
        "risk_level": "Low to medium",
        "major_risks": ["Slow early growth", "Variable seed production", "Lack of local seed buyers"],
        "legal_checks": ["Check harvesting and transit rules for timber if applicable"],
        "data_status": "ESTIMATED_ESTABLISHMENT_COST; SEED_REVENUE_UNVERIFIED",
        "source_name": "Indicative prototype assumptions",
        "assumptions": "Seed production and timber production are separate revenue streams and must not be double-counted."
    },

    "Eucalyptus": {
        "description": "Fast-growing commercial tree used for pulpwood, poles and industrial timber.",
        "product_type": ["Pulpwood", "Poles", "Industrial timber"],
        "soil_types": ["Red soil", "Sandy loam", "Well-drained loam"],
        "soil_ph_min": 5.0, "soil_ph_max": 8.0,
        "water_requirement": "Low to medium after establishment",
        "rainfall_range_mm": [500, 1500],
        "temperature_range_c": [18, 38],
        "duration_days": 2190,
        "first_harvest_years": [5, 8],
        "commercial_maturity_years": [6, 10],
        "suitable_districts": ["Tumakuru", "Chitradurga", "Kolar", "Chikkaballapur", "Hassan"],
        "agro_climatic_zones": ["Central Dry Zone", "Eastern Dry Zone", "Southern Dry Zone"],
        "irrigation_type": "Supplementary irrigation during establishment",
        "establishment_cost_per_acre": {"low": 20000, "high": 45000, "currency": "INR"},
        "annual_maintenance_cost_per_acre": {"low": 4000, "high": 10000, "currency": "INR"},
        "first_harvest_years_range": [5, 8],
        "mature_yield": {"value": None, "unit": "Tonnes of wood per acre", "status": "Depends on species, spacing, rotation and site"},
        "expected_selling_price": {"value": None, "unit": "INR per tonne", "status": "Requires pulpwood buyer quotation"},
        "risk_level": "High",
        "major_risks": ["Water competition", "Fire", "Market dependency", "Species suitability"],
        "legal_checks": ["Verify applicable Karnataka harvesting, transport and local planting restrictions"],
        "data_status": "ESTIMATED_ESTABLISHMENT_COST; TIMBER_REVENUE_UNVERIFIED",
        "source_name": "Indicative prototype assumptions",
        "assumptions": "Do not recommend monoculture automatically; evaluate groundwater, nearby crops and local ecological conditions."
    },

    "Casuarina": {
        "description": "Fast-growing multipurpose tree used for poles, fuelwood and windbreaks.",
        "product_type": ["Poles", "Fuelwood", "Timber", "Windbreak"],
        "soil_types": ["Sandy soil", "Coastal soil", "Well-drained loam"],
        "soil_ph_min": 5.0, "soil_ph_max": 8.5,
        "water_requirement": "Low to medium",
        "rainfall_range_mm": [600, 1500],
        "temperature_range_c": [20, 38],
        "duration_days": 1825,
        "first_harvest_years": [4, 7],
        "commercial_maturity_years": [5, 8],
        "suitable_districts": ["Uttara Kannada", "Udupi", "Dakshina Kannada", "Tumakuru", "Chitradurga"],
        "agro_climatic_zones": ["Coastal Zone", "Central Dry Zone", "Southern Dry Zone"],
        "irrigation_type": "Supplementary irrigation during establishment",
        "establishment_cost_per_acre": {"low": 18000, "high": 40000, "currency": "INR"},
        "annual_maintenance_cost_per_acre": {"low": 3000, "high": 8000, "currency": "INR"},
        "first_harvest_years_range": [4, 7],
        "mature_yield": {"value": None, "unit": "Tonnes of wood per acre", "status": "Depends on species and rotation"},
        "expected_selling_price": {"value": None, "unit": "INR per tonne", "status": "Requires local pole or wood buyer quotation"},
        "risk_level": "Medium",
        "major_risks": ["Wind damage", "Fire", "Market access", "Unsuitable planting conditions"],
        "legal_checks": ["Verify local planting, felling and transit requirements"],
        "data_status": "ESTIMATED_ESTABLISHMENT_COST; TIMBER_REVENUE_UNVERIFIED",
        "source_name": "Indicative prototype assumptions",
        "assumptions": "Use locally suitable planting material; do not assume coastal suitability for every inland farm."
    },

    "Pongamia": {
        "description": "Multipurpose leguminous tree grown for seeds, oil, shade and agroforestry.",
        "product_type": ["Seeds", "Non-edible oil", "Shade", "Farm boundary planting"],
        "soil_types": ["Red soil", "Sandy loam", "Black soil with drainage"],
        "soil_ph_min": 5.0, "soil_ph_max": 8.5,
        "water_requirement": "Low",
        "rainfall_range_mm": [500, 1500],
        "temperature_range_c": [20, 38],
        "duration_days": 1825,
        "first_harvest_years": [4, 7],
        "commercial_maturity_years": [8, 12],
        "suitable_districts": ["Mysuru", "Mandya", "Tumakuru", "Chitradurga", "Kolar"],
        "agro_climatic_zones": ["Southern Dry Zone", "Central Dry Zone", "Eastern Dry Zone"],
        "irrigation_type": "Water during establishment; low irrigation after establishment",
        "establishment_cost_per_acre": {"low": 15000, "high": 35000, "currency": "INR"},
        "annual_maintenance_cost_per_acre": {"low": 2500, "high": 7000, "currency": "INR"},
        "first_harvest_years_range": [4, 7],
        "mature_yield": {"value": None, "unit": "Kilograms of seeds per acre per year", "status": "Depends on age, tree count and seed production"},
        "expected_selling_price": {"value": None, "unit": "INR per kilogram of seeds", "status": "Requires verified seed or oil buyer"},
        "risk_level": "Medium",
        "major_risks": ["Long establishment", "Variable seed yield", "Limited local processing and buyers"],
        "legal_checks": ["Check applicable local tree and seed-oil sale rules"],
        "data_status": "ESTIMATED_ESTABLISHMENT_COST; SEED_REVENUE_UNVERIFIED",
        "source_name": "Indicative prototype assumptions",
        "assumptions": "Seed income depends on collection, processing and a confirmed buyer."
    },

    "Tamarind": {
        "description": "Long-lived fruit tree producing tamarind pods used in food processing and household markets.",
        "product_type": ["Fruit pulp", "Pods", "Seeds", "Leaves"],
        "soil_types": ["Red soil", "Sandy loam", "Deep loam"],
        "soil_ph_min": 5.0, "soil_ph_max": 8.5,
        "water_requirement": "Low",
        "rainfall_range_mm": [500, 1500],
        "temperature_range_c": [20, 40],
        "duration_days": 2190,
        "first_harvest_years": [6, 10],
        "commercial_maturity_years": [10, 15],
        "suitable_districts": ["Chamarajanagar", "Mysuru", "Tumakuru", "Chitradurga", "Kolar"],
        "agro_climatic_zones": ["Southern Dry Zone", "Central Dry Zone", "Eastern Dry Zone"],
        "irrigation_type": "Supplementary irrigation during establishment",
        "establishment_cost_per_acre": {"low": 18000, "high": 40000, "currency": "INR"},
        "annual_maintenance_cost_per_acre": {"low": 3000, "high": 8000, "currency": "INR"},
        "first_harvest_years_range": [6, 10],
        "mature_yield": {"value": None, "unit": "Kilograms of pods per acre per year", "status": "Depends on variety, tree age and tree count"},
        "expected_selling_price": {"value": None, "unit": "INR per kilogram of pods", "status": "Requires local market quotation"},
        "risk_level": "Medium",
        "major_risks": ["Long gestation", "Irregular fruiting", "Harvest labour", "Price fluctuations"],
        "legal_checks": ["Check local tree-felling requirements if timber use is planned"],
        "data_status": "ESTIMATED_ESTABLISHMENT_COST; FRUIT_REVENUE_UNVERIFIED",
        "source_name": "Indicative prototype assumptions",
        "assumptions": "Fruit income begins only after bearing; mature yield varies considerably by tree and variety."
    },

    "Amla": {
        "description": "Fruit tree producing vitamin-C-rich amla used for food and herbal processing.",
        "product_type": ["Fresh fruit", "Dried fruit", "Processed products"],
        "soil_types": ["Sandy loam", "Red soil", "Light black soil"],
        "soil_ph_min": 5.5, "soil_ph_max": 9.0,
        "water_requirement": "Low to medium",
        "rainfall_range_mm": [500, 1500],
        "temperature_range_c": [20, 40],
        "duration_days": 1095,
        "first_harvest_years": [3, 5],
        "commercial_maturity_years": [6, 8],
        "suitable_districts": ["Tumakuru", "Mysuru", "Chitradurga", "Kolar", "Chikkaballapur"],
        "agro_climatic_zones": ["Central Dry Zone", "Southern Dry Zone", "Eastern Dry Zone"],
        "irrigation_type": "Regular irrigation during establishment; supplementary irrigation during dry periods",
        "establishment_cost_per_acre": {"low": 25000, "high": 55000, "currency": "INR"},
        "annual_maintenance_cost_per_acre": {"low": 6000, "high": 14000, "currency": "INR"},
        "first_harvest_years_range": [3, 5],
        "mature_yield": {"value": None, "unit": "Kilograms of fresh fruit per acre per year", "status": "Depends on variety, tree count and maturity"},
        "expected_selling_price": {"value": None, "unit": "INR per kilogram of fresh fruit", "status": "Requires local buyer quotation"},
        "risk_level": "Medium",
        "major_risks": ["Fruit drop", "Pests", "Market access", "Harvest and processing costs"],
        "legal_checks": [],
        "data_status": "ESTIMATED_ESTABLISHMENT_COST; FRUIT_REVENUE_UNVERIFIED",
        "source_name": "Indicative prototype assumptions",
        "assumptions": "Use variety-specific yield and spacing data before calculating orchard revenue."
    },

    "Jamun": {
        "description": "Fruit tree producing edible jamun fruits and providing shade.",
        "product_type": ["Fresh fruit", "Processed fruit", "Seeds"],
        "soil_types": ["Deep loam", "Alluvial soil", "Moist red soil"],
        "soil_ph_min": 5.5, "soil_ph_max": 8.0,
        "water_requirement": "Low to medium after establishment",
        "rainfall_range_mm": [600, 2000],
        "temperature_range_c": [20, 38],
        "duration_days": 1825,
        "first_harvest_years": [5, 8],
        "commercial_maturity_years": [8, 12],
        "suitable_districts": ["Mysuru", "Mandya", "Hassan", "Shivamogga", "Belagavi"],
        "agro_climatic_zones": ["Southern Dry Zone", "Southern Transition Zone", "Northern Transition Zone"],
        "irrigation_type": "Supplementary irrigation during establishment",
        "establishment_cost_per_acre": {"low": 20000, "high": 45000, "currency": "INR"},
        "annual_maintenance_cost_per_acre": {"low": 4000, "high": 10000, "currency": "INR"},
        "first_harvest_years_range": [5, 8],
        "mature_yield": {"value": None, "unit": "Kilograms of fresh fruit per acre per year", "status": "Depends on variety, tree age and tree count"},
        "expected_selling_price": {"value": None, "unit": "INR per kilogram of fresh fruit", "status": "Requires local market quotation"},
        "risk_level": "Medium",
        "major_risks": ["Short fruit season", "Perishability", "Harvest labour", "Limited processing access"],
        "legal_checks": [],
        "data_status": "ESTIMATED_ESTABLISHMENT_COST; FRUIT_REVENUE_UNVERIFIED",
        "source_name": "Indicative prototype assumptions",
        "assumptions": "Commercial returns depend on harvest logistics and nearby fruit buyers."
    },

    "Moringa": {
        "description": "Multipurpose tree crop grown for drumsticks, leaves and seed products.",
        "product_type": ["Drumsticks", "Leaves", "Seeds"],
        "soil_types": ["Sandy loam", "Red soil", "Well-drained loam"],
        "soil_ph_min": 5.0, "soil_ph_max": 8.5,
        "water_requirement": "Low to medium",
        "rainfall_range_mm": [500, 1500],
        "temperature_range_c": [20, 38],
        "duration_days": 180,
        "first_harvest_years": [0.5, 1],
        "commercial_maturity_years": [1, 3],
        "suitable_districts": ["Mysuru", "Mandya", "Tumakuru", "Kolar", "Chitradurga"],
        "agro_climatic_zones": ["Southern Dry Zone", "Central Dry Zone", "Eastern Dry Zone"],
        "irrigation_type": "Supplementary irrigation; avoid waterlogging",
        "establishment_cost_per_acre": {"low": 18000, "high": 40000, "currency": "INR"},
        "annual_maintenance_cost_per_acre": {"low": 10000, "high": 25000, "currency": "INR"},
        "first_harvest_years_range": [0.5, 1],
        "mature_yield": {"value": None, "unit": "Kilograms of drumsticks per acre per year", "status": "Variety and management dependent"},
        "expected_selling_price": {"value": None, "unit": "INR per kilogram of drumsticks", "status": "Requires local buyer quotation"},
        "risk_level": "Medium",
        "major_risks": ["Price variation", "Pest damage", "Harvest labour", "Perishability"],
        "legal_checks": [],
        "data_status": "ESTIMATED_ESTABLISHMENT_COST; FRUIT_REVENUE_UNVERIFIED",
        "source_name": "Indicative prototype assumptions",
        "assumptions": "Moringa is faster-bearing than timber trees; use separate production models for leaves, pods and seeds."
    },

    "Bamboo": {
        "description": "Perennial multipurpose grass used for construction, poles, handicrafts, biomass and shoots.",
        "product_type": ["Bamboo culms", "Poles", "Shoots", "Biomass"],
        "soil_types": ["Loam", "Sandy loam", "Moist well-drained soil"],
        "soil_ph_min": 5.0, "soil_ph_max": 7.5,
        "water_requirement": "Medium",
        "rainfall_range_mm": [800, 2500],
        "temperature_range_c": [18, 35],
        "duration_days": 1825,
        "first_harvest_years": [3, 5],
        "commercial_maturity_years": [5, 7],
        "suitable_districts": ["Kodagu", "Uttara Kannada", "Shivamogga", "Hassan", "Chikkamagaluru"],
        "agro_climatic_zones": ["Hilly Zone", "Coastal Zone", "Southern Transition Zone"],
        "irrigation_type": "Supplementary irrigation during establishment",
        "establishment_cost_per_acre": {"low": 25000, "high": 60000, "currency": "INR"},
        "annual_maintenance_cost_per_acre": {"low": 5000, "high": 12000, "currency": "INR"},
        "first_harvest_years_range": [3, 5],
        "mature_yield": {"value": None, "unit": "Number of harvestable culms per acre per year", "status": "Species, clump age and harvest management dependent"},
        "expected_selling_price": {"value": None, "unit": "INR per culm", "status": "Requires local industrial or construction buyer quotation"},
        "risk_level": "Medium",
        "major_risks": ["Long establishment", "Species suitability", "Market access", "Poor clump management"],
        "legal_checks": ["Verify species-specific harvesting and transit requirements"],
        "data_status": "ESTIMATED_ESTABLISHMENT_COST; CULM_REVENUE_UNVERIFIED",
        "source_name": "Indicative prototype assumptions",
        "assumptions": "Use species-specific culm size, harvest age and buyer requirements. Do not treat bamboo as an ordinary annual crop."
    },

    "Honge": {
        "description": "Pongamia pinnata, a multipurpose leguminous tree also known as Indian beech.",
        "product_type": ["Seeds", "Non-edible oil", "Shade", "Agroforestry"],
        "soil_types": ["Red soil", "Sandy loam", "Black soil with drainage"],
        "soil_ph_min": 5.0, "soil_ph_max": 8.5,
        "water_requirement": "Low",
        "rainfall_range_mm": [500, 1500],
        "temperature_range_c": [20, 38],
        "duration_days": 1825,
        "first_harvest_years": [4, 7],
        "commercial_maturity_years": [8, 12],
        "suitable_districts": ["Mysuru", "Mandya", "Tumakuru", "Chitradurga", "Kolar"],
        "agro_climatic_zones": ["Southern Dry Zone", "Central Dry Zone", "Eastern Dry Zone"],
        "irrigation_type": "Water during establishment; low irrigation after establishment",
        "establishment_cost_per_acre": {"low": 15000, "high": 35000, "currency": "INR"},
        "annual_maintenance_cost_per_acre": {"low": 2500, "high": 7000, "currency": "INR"},
        "first_harvest_years_range": [4, 7],
        "mature_yield": {"value": None, "unit": "Kilograms of seeds per acre per year", "status": "Depends on age, tree count and seed production"},
        "expected_selling_price": {"value": None, "unit": "INR per kilogram of seeds", "status": "Requires verified seed or oil buyer"},
        "risk_level": "Medium",
        "major_risks": ["Long establishment", "Variable seed production", "Limited local processing"],
        "legal_checks": [],
        "data_status": "ESTIMATED_ESTABLISHMENT_COST; SEED_REVENUE_UNVERIFIED",
        "source_name": "Indicative prototype assumptions",
        "assumptions": "Honge and Pongamia are the same species; maintain one canonical crop identity in the final database."
    }
}


# Add profiles to the existing crop profile database.
for crop_name, details in TREE_DETAILS.items():
    if crop_name not in CROP_PROFILES:
        print(f"WARNING: {crop_name} is missing from CROP_PROFILES")
        continue

    CROP_PROFILES[crop_name].update(details)


# Tree profile verification.
TREE_MISSING = [
    crop for crop in TREE_DETAILS
    if crop not in CROP_PROFILES
    or not CROP_PROFILES[crop].get("establishment_cost_per_acre")
    or not CROP_PROFILES[crop].get("first_harvest_years_range")
]

if __name__ == "__main__":
    print("Tree catalogue entries:", len(TREE_DETAILS))
    print("Tree profiles populated:", sum(
        1 for crop in TREE_DETAILS
        if crop in CROP_PROFILES
        and CROP_PROFILES[crop].get("establishment_cost_per_acre")
    ))
    print("Tree profiles missing:", TREE_MISSING)



# ------------------------------------------------------------
# 5. TEST THE CROP PROFILE DATABASE
# ------------------------------------------------------------

if __name__ == "__main__":

    print("\nAGRIWISE CROP PROFILE DATABASE")
    print("=" * 45)

    print("Total unique crops:", len(CROP_PROFILES))

    print("\nHistorical data available for:")

    for crop_name in get_crops_with_historical_data():
        print("-", crop_name)

    print("\nProfile summary:")
    print(get_profile_summary())

    print("\nTomato historical data:")

    tomato = get_crop_profile("Tomato")

    if tomato:
        print(tomato["historical_data"])

    print("\nCrop profile database loaded successfully.")
    
    print("\nCROP DESCRIPTION AUDIT")
    print("----------------------")
    print("Total unique crops:", len(CROP_PROFILES))
    print("Descriptions added:", len(CROP_DESCRIPTIONS))
    print("Missing descriptions:", len(CROPS_WITHOUT_DESCRIPTIONS))

    if CROPS_WITHOUT_DESCRIPTIONS:
        print("Missing crop names:", CROPS_WITHOUT_DESCRIPTIONS)
    else:
        print("SUCCESS: All crops have descriptions!")
