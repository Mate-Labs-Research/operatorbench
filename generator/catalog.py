"""Static inputs for the synthetic store simulator: US sales tax jurisdictions and store verticals.

Everything here is invented for the simulator. Rates are plausible, not legal advice, and no real store,
brand or person is described.
"""

from __future__ import annotations

# state: (state rate, shipping taxable, [(local tax title, rate), ...], population weight)
STATES = {
    "CA": (0.0725, False, [("Los Angeles County Tax", 0.0225), ("San Diego County Tax", 0.0050), ("Alameda County Tax", 0.0300)], 39.0),
    "TX": (0.0625, True, [("Houston City Tax", 0.0100), ("Austin City Tax", 0.0100), ("Dallas MTA Tax", 0.0100)], 30.0),
    "FL": (0.0600, True, [("Miami-Dade County Tax", 0.0100), ("Orange County Tax", 0.0050), ("Hillsborough County Tax", 0.0150)], 22.0),
    "NY": (0.0400, True, [("New York City Tax", 0.04875), ("Erie County Tax", 0.0475), ("Westchester County Tax", 0.0400)], 20.0),
    "PA": (0.0600, True, [("Philadelphia City Tax", 0.0200), ("Allegheny County Tax", 0.0100)], 13.0),
    "IL": (0.0625, False, [("Chicago City Tax", 0.0125), ("Cook County Tax", 0.0175)], 12.6),
    "OH": (0.0575, True, [("Franklin County Tax", 0.0175), ("Cuyahoga County Tax", 0.0225)], 11.8),
    "GA": (0.0400, True, [("Fulton County Tax", 0.0390), ("DeKalb County Tax", 0.0400)], 10.9),
    "NC": (0.0475, True, [("Mecklenburg County Tax", 0.0250), ("Wake County Tax", 0.0250)], 10.7),
    "MI": (0.0600, False, [], 10.0),
    "NJ": (0.06625, True, [], 9.3),
    "VA": (0.0430, False, [("Northern Virginia Regional Tax", 0.0170)], 8.7),
    "WA": (0.0650, True, [("Seattle City Tax", 0.0385), ("Spokane City Tax", 0.0240)], 7.8),
    "AZ": (0.0560, False, [("Maricopa County Tax", 0.0070), ("Phoenix City Tax", 0.0230)], 7.4),
    "TN": (0.0700, True, [("Davidson County Tax", 0.0225)], 7.1),
    "MA": (0.0625, False, [], 7.0),
    "IN": (0.0700, True, [], 6.9),
    "MD": (0.0600, False, [], 6.2),
    "MO": (0.04225, False, [("St. Louis County Tax", 0.0526)], 6.2),
    "WI": (0.0500, True, [("Milwaukee County Tax", 0.0090)], 5.9),
    "CO": (0.0290, False, [("Denver City Tax", 0.0481), ("RTD Tax", 0.0100)], 5.9),
    "MN": (0.06875, True, [("Hennepin County Tax", 0.0015)], 5.7),
    "SC": (0.0600, False, [("Charleston County Tax", 0.0300)], 5.4),
    "CT": (0.0635, True, [], 3.6),
    "UT": (0.0485, True, [("Salt Lake County Tax", 0.0225)], 3.4),
    "NV": (0.0685, False, [("Clark County Tax", 0.0153)], 3.2),
    "OR": (0.0, False, [], 4.2),
    "MT": (0.0, False, [], 1.1),
    "NH": (0.0, False, [], 1.4),
    "DE": (0.0, False, [], 1.0),
}

STATE_NAMES = {
    "CA": "California", "TX": "Texas", "FL": "Florida", "NY": "New York", "PA": "Pennsylvania", "IL": "Illinois",
    "OH": "Ohio", "GA": "Georgia", "NC": "North Carolina", "MI": "Michigan", "NJ": "New Jersey", "VA": "Virginia",
    "WA": "Washington", "AZ": "Arizona", "TN": "Tennessee", "MA": "Massachusetts", "IN": "Indiana", "MD": "Maryland",
    "MO": "Missouri", "WI": "Wisconsin", "CO": "Colorado", "MN": "Minnesota", "SC": "South Carolina",
    "CT": "Connecticut", "UT": "Utah", "NV": "Nevada", "OR": "Oregon", "MT": "Montana", "NH": "New Hampshire",
    "DE": "Delaware",
}

TIMEZONES = {
    "America/New_York": "Eastern",
    "America/Chicago": "Central",
    "America/Denver": "Mountain",
    "America/Phoenix": "Arizona",
    "America/Los_Angeles": "Pacific",
}

# vertical: description, vendor, [(product_type, (low, high) price, [title words], variants)], bundle type or None,
# subscriptions?
VERTICALS = {
    "apparel": (
        "Women's apparel brand",
        [
            ("Dresses", (68, 189), ["Linen", "Wrap", "Midi", "Slip", "Shirt", "Tiered", "Knit"], ["XS", "S", "M", "L", "XL"]),
            ("Tops", (34, 98), ["Cotton", "Silk", "Ribbed", "Boxy", "Puff Sleeve", "Poplin"], ["XS", "S", "M", "L", "XL"]),
            ("Pants", (58, 148), ["Wide Leg", "Straight", "Cargo", "Pleated", "Barrel"], ["0", "2", "4", "6", "8", "10", "12"]),
            ("Outerwear", (128, 298), ["Wool", "Quilted", "Trench", "Shacket", "Puffer"], ["XS", "S", "M", "L"]),
            ("Accessories", (18, 78), ["Silk Scarf", "Canvas Tote", "Hair Clip", "Leather Belt", "Beanie"], ["One Size"]),
        ],
        None,
        False,
    ),
    "home_textiles": (
        "Home textiles brand selling bedding and bath",
        [
            ("Sheets", (89, 249), ["Percale", "Sateen", "Linen", "Jersey"], ["Twin", "Full", "Queen", "King"]),
            ("Towels", (24, 79), ["Waffle", "Plush", "Turkish", "Quick-Dry"], ["Hand", "Bath", "Sheet"]),
            ("Blankets", (98, 228), ["Cotton Waffle", "Merino", "Chunky Knit", "Quilted"], ["Throw", "Queen", "King"]),
            ("Pillows", (39, 119), ["Down", "Down Alternative", "Side Sleeper", "Organic"], ["Standard", "King"]),
        ],
        ("Bath Sets", ["Hand", "Bath", "Washcloth"], (89, 169)),
        False,
    ),
    "outdoor": (
        "Outdoor bags and gear brand",
        [
            ("Backpacks", (89, 239), ["Trail", "Commuter", "Daypack", "Roll-Top", "Travel"], ["20L", "28L", "35L"]),
            ("Bags", (39, 149), ["Sling", "Duffel", "Hip Pack", "Tote"], ["Black", "Olive", "Sand", "Navy"]),
            ("Accessories", (12, 49), ["Bottle Sleeve", "Packing Cube", "Rain Cover", "Key Clip"], ["One Size"]),
            ("Apparel", (39, 129), ["Fleece", "Shell Jacket", "Tech Tee", "Trail Short"], ["S", "M", "L", "XL"]),
        ],
        ("Travel Kits", ["Packing Cube", "Toiletry Pouch", "Laundry Sack"], (69, 119)),
        False,
    ),
    "supplements": (
        "Wellness supplements brand",
        [
            ("Powders", (39, 89), ["Greens", "Collagen", "Electrolyte", "Protein", "Fiber"], ["30 servings", "60 servings"]),
            ("Capsules", (24, 59), ["Magnesium", "Vitamin D3", "Omega-3", "Probiotic", "Ashwagandha"], ["60 count", "120 count"]),
            ("Accessories", (12, 35), ["Shaker", "Travel Pack", "Scoop Set"], ["One Size"]),
        ],
        ("Starter Kits", ["Greens", "Electrolyte", "Shaker"], (79, 129)),
        True,
    ),
    "skincare": (
        "Skincare brand",
        [
            ("Cleansers", (22, 42), ["Gel", "Cream", "Oil", "Balm"], ["50 ml", "150 ml"]),
            ("Serums", (38, 88), ["Vitamin C", "Peptide", "Niacinamide", "Retinal"], ["15 ml", "30 ml"]),
            ("Moisturizers", (34, 78), ["Daily", "Barrier", "Night", "Gel"], ["50 ml"]),
            ("Sun Care", (24, 42), ["Mineral SPF 30", "Tinted SPF 40"], ["50 ml"]),
        ],
        ("Kits", ["Cleanser", "Serum", "Moisturizer"], (79, 139)),
        True,
    ),
    "coffee": (
        "Specialty coffee roaster",
        [
            ("Coffee", (16, 32), ["House Blend", "Ethiopia", "Colombia", "Decaf", "Espresso", "Kenya"], ["12 oz", "2 lb"]),
            ("Equipment", (24, 189), ["Pour Over Kit", "Burr Grinder", "Gooseneck Kettle", "French Press"], ["Standard"]),
            ("Merch", (14, 38), ["Mug", "Tote", "Cap"], ["One Size"]),
        ],
        ("Tasting Sets", ["Ethiopia", "Colombia", "Kenya"], (39, 59)),
        True,
    ),
    "pet": (
        "Pet supplies brand",
        [
            ("Food", (29, 79), ["Salmon Recipe", "Chicken Recipe", "Grain-Free", "Puppy"], ["4 lb", "12 lb", "24 lb"]),
            ("Treats", (9, 24), ["Jerky", "Dental Chews", "Training Bites"], ["Small", "Large"]),
            ("Toys", (8, 29), ["Rope", "Squeaky", "Puzzle", "Fetch Ball"], ["One Size"]),
            ("Beds", (59, 179), ["Orthopedic", "Donut", "Cooling"], ["S", "M", "L"]),
        ],
        ("Bundles", ["Treats", "Toy", "Bowl"], (39, 69)),
        True,
    ),
    "kitchen": (
        "Cookware brand",
        [
            ("Cookware", (79, 249), ["Fry Pan", "Saucepan", "Dutch Oven", "Saute Pan", "Stock Pot"], ['8"', '10"', '12"']),
            ("Knives", (49, 179), ["Chef's Knife", "Paring Knife", "Bread Knife", "Santoku"], ["Standard"]),
            ("Tools", (12, 49), ["Spatula", "Tongs", "Cutting Board", "Trivet"], ["Standard"]),
        ],
        ("Sets", ["Fry Pan", "Saucepan", "Saute Pan", "Lid"], (299, 549)),
        False,
    ),
    "jewelry": (
        "Fine jewelry brand",
        [
            ("Rings", (98, 690), ["Stacking", "Signet", "Solitaire", "Band", "Pave"], ["5", "6", "7", "8", "9"]),
            ("Necklaces", (78, 890), ["Chain", "Pendant", "Tennis", "Charm"], ['16"', '18"']),
            ("Earrings", (48, 590), ["Hoop", "Stud", "Huggie", "Drop"], ["Gold", "Silver"]),
        ],
        None,
        False,
    ),
    "garden": (
        "Home and garden retailer",
        [
            ("Planters", (24, 129), ["Terracotta", "Glazed", "Self-Watering", "Hanging"], ["Small", "Medium", "Large"]),
            ("Tools", (14, 69), ["Pruner", "Trowel", "Hand Rake", "Weeder", "Hori Knife"], ["Standard"]),
            ("Outdoor Decor", (29, 149), ["Lantern", "Wind Chime", "Bird Feeder", "Doormat"], ["Standard"]),
        ],
        ("Tool Sets", ["Pruner", "Trowel", "Hand Rake", "Weeder", "Gloves"], (79, 139)),
        False,
    ),
}

# Fictional third-party app names. Numeric source ids stand for apps that create orders.
APP_SOURCES = {
    "returns_exchange": "580111",
    "importer": "294517",
    "tiktok": "6167201",
    "wholesale": "shopify_draft_order",
}

REPLACEMENT_GATEWAYS = [
    "Warranty replacement",
    "Reship - lost parcel",
    "Courtesy replacement",
    "Replacement order",
]

LEGIT_MANUAL_GATEWAYS = ["Wire transfer", "Bank deposit", "Check"]

CARRIERS = [("USPS", 0.62), ("UPS", 0.26), ("FedEx", 0.12)]


# ---------------------------------------------------------------- V2.1 additions

# The rest of the US (state rate, shipping taxable, local options, population weight in millions).
STATES.update({
    "AL": (0.0400, True, [("Jefferson County Tax", 0.0200), ("Mobile City Tax", 0.0500)], 5.1),
    "AK": (0.0, False, [], 0.7),
    "AR": (0.0650, True, [("Pulaski County Tax", 0.0100)], 3.1),
    "HI": (0.0400, True, [("Oahu Surcharge", 0.0050)], 1.4),
    "ID": (0.0600, False, [], 2.0),
    "IA": (0.0600, False, [("Polk County Option Tax", 0.0100)], 3.2),
    "KS": (0.0650, True, [("Sedgwick County Tax", 0.0100)], 2.9),
    "KY": (0.0600, True, [], 4.5),
    "LA": (0.0445, False, [("Orleans Parish Tax", 0.0500)], 4.6),
    "ME": (0.0550, False, [], 1.4),
    "MS": (0.0700, True, [], 2.9),
    "NE": (0.0550, True, [("Omaha City Tax", 0.0150)], 2.0),
    "NM": (0.04875, True, [("Albuquerque Gross Receipts", 0.0275)], 2.1),
    "ND": (0.0500, True, [("Fargo City Tax", 0.0200)], 0.8),
    "OK": (0.0450, False, [("Tulsa City Tax", 0.0365)], 4.1),
    "RI": (0.0700, True, [], 1.1),
    "SD": (0.0420, True, [("Sioux Falls City Tax", 0.0200)], 0.9),
    "VT": (0.0600, True, [("Burlington Local Option", 0.0100)], 0.65),
    "WV": (0.0600, True, [], 1.8),
    "WY": (0.0400, True, [("Laramie County Tax", 0.0200)], 0.58),
    "DC": (0.0600, False, [], 0.68),
})
STATE_NAMES.update({
    "AL": "Alabama", "AK": "Alaska", "AR": "Arkansas", "HI": "Hawaii", "ID": "Idaho", "IA": "Iowa", "KS": "Kansas",
    "KY": "Kentucky", "LA": "Louisiana", "ME": "Maine", "MS": "Mississippi", "NE": "Nebraska", "NM": "New Mexico",
    "ND": "North Dakota", "OK": "Oklahoma", "RI": "Rhode Island", "SD": "South Dakota", "VT": "Vermont",
    "WV": "West Virginia", "WY": "Wyoming", "DC": "District of Columbia",
})

# Canada: province -> ([(tax title, rate)], shipping taxable, population weight in millions)
PROVINCES = {
    "ON": ([("ON HST", 0.13)], True, 15.6),
    "QC": ([("GST", 0.05), ("QC QST", 0.09975)], True, 9.0),
    "BC": ([("GST", 0.05), ("BC PST", 0.07)], False, 5.6),
    "AB": ([("GST", 0.05)], True, 4.8),
    "MB": ([("GST", 0.05), ("MB RST", 0.07)], True, 1.5),
    "SK": ([("GST", 0.05), ("SK PST", 0.06)], True, 1.2),
    "NS": ([("NS HST", 0.14)], True, 1.1),
    "NB": ([("NB HST", 0.15)], True, 0.85),
    "NL": ([("NL HST", 0.15)], True, 0.54),
    "PE": ([("PE HST", 0.15)], True, 0.17),
    "YT": ([("GST", 0.05)], True, 0.05),
    "NT": ([("GST", 0.05)], True, 0.05),
    "NU": ([("GST", 0.05)], True, 0.04),
}
PROVINCE_NAMES = {
    "ON": "Ontario", "QC": "Quebec", "BC": "British Columbia", "AB": "Alberta", "MB": "Manitoba",
    "SK": "Saskatchewan", "NS": "Nova Scotia", "NB": "New Brunswick", "NL": "Newfoundland and Labrador",
    "PE": "Prince Edward Island", "YT": "Yukon", "NT": "Northwest Territories", "NU": "Nunavut",
}
TIMEZONES.update({
    "America/Toronto": "Eastern", "America/Vancouver": "Pacific", "America/Edmonton": "Mountain",
    "America/Winnipeg": "Central", "America/Halifax": "Atlantic",
})
COUNTRY_TIMEZONES = {
    "US": ["America/New_York", "America/Chicago", "America/Denver", "America/Phoenix", "America/Los_Angeles"],
    "CA": ["America/Toronto", "America/Vancouver", "America/Edmonton", "America/Winnipeg", "America/Halifax"],
}
# Where cross-border orders go, with the shopper's presentment currency.
ABROAD = {
    "US": [("CA", "CAD", 0.55), ("GB", "GBP", 0.25), ("DE", "EUR", 0.12), ("NL", "EUR", 0.08)],
    "CA": [("US", "USD", 0.80), ("GB", "GBP", 0.12), ("FR", "EUR", 0.08)],
}
CARRIERS_BY_COUNTRY = {
    "US": [("USPS", 0.62), ("UPS", 0.26), ("FedEx", 0.12)],
    "CA": [("Canada Post", 0.58), ("Purolator", 0.22), ("UPS", 0.12), ("FedEx", 0.08)],
}

# Generic names a store gives its hand-recorded payment methods. Genuine phone and invoice payments and payments
# typed in to mark free replacements as paid share them, as in real stores: the name never tells which is which.
MANUAL_GATEWAY_POOL = ["manual", "manual", "manual", "Cash on Delivery (COD)", "Bank Deposit", "Money Order",
                       "Invoice", "Phone order", "Custom payment", "Check", "Net 30 terms", "External terminal"]
# Numeric app ids for apps that create orders; each store draws its own.
APP_ID_POOL = [str(n) for n in (580111, 294517, 6167201, 1354745, 2329312, 3890849, 4555605, 5263073, 7051459,
                                7512033, 8162301, 8907143, 9221147, 1048213, 1663551, 2071559, 2918437, 3302041)]

# Product-name parts that make two stores in the same vertical look different.
NAME_PREFIXES = ["Everyday", "Classic", "Signature", "Studio", "Field", "Weekend", "Coastal", "Alpine", "Heritage",
                 "Urban", "Meadow", "Harbor", "Juniper", "Willow", "Summit", "Atlas", "Nova", "Orchard", "Canyon",
                 "Prairie", "Linden", "Marlow", "Hollis", "Ember", "Saltwater", "Northside", "Bramble", "Fable"]
LINE_SUFFIXES = ["", "", "", " II", " Plus", " Mini", " Pro", " Lite", " XL", " Original", " Essential"]

VERTICALS.update({
    "baby": (
        "Baby and nursery brand",
        [
            ("Swaddles", (24, 58), ["Muslin", "Bamboo", "Organic Cotton", "Knit", "Waffle"], ["One Size"]),
            ("Sleepwear", (28, 64), ["Zip Footie", "Sleep Sack", "Two-Piece", "Gown", "Romper"], ["0-3M", "3-6M", "6-12M", "12-18M"]),
            ("Nursery", (38, 189), ["Crib Sheet", "Changing Pad Cover", "Play Mat", "Storage Basket", "Night Light"], ["Oat", "Sage", "Cloud"]),
            ("Feeding", (12, 46), ["Silicone Bib", "Suction Bowl", "Sippy Cup", "Teether", "Snack Cup"], ["Mist", "Clay", "Fern"]),
        ],
        ("Gift Sets", ["Muslin Swaddle", "Knit Hat", "Teether Ring", "Burp Cloth"], (64, 98)),
        False,
    ),
    "stationery": (
        "Stationery and planner brand",
        [
            ("Planners", (24, 52), ["Weekly", "Daily", "Undated", "Academic", "Goal"], ["A5", "B6", "Pocket"]),
            ("Notebooks", (12, 34), ["Dot Grid", "Lined", "Blank", "Grid", "Sketch"], ["A5", "B5", "Pocket"]),
            ("Pens", (6, 38), ["Gel", "Fountain", "Fineliner", "Brush", "Highlighter Set"], ["Black", "Blue", "Assorted"]),
            ("Accessories", (8, 42), ["Washi Tape Set", "Sticky Notes", "Pen Case", "Desk Pad", "Bookmark Set"], ["One Size"]),
        ],
        None,
        False,
    ),
    "toys": (
        "Toys and games brand",
        [
            ("Puzzles", (18, 46), ["500 Piece", "1000 Piece", "Floor", "Wooden", "Mystery"], ["Standard"]),
            ("Board Games", (24, 69), ["Strategy", "Party", "Cooperative", "Word", "Family"], ["Standard"]),
            ("Building Sets", (29, 149), ["Starter", "Castle", "Vehicle", "Robot", "Marble Run"], ["Standard"]),
            ("Plush", (16, 42), ["Bear", "Bunny", "Dino", "Whale", "Fox"], ["Small", "Large"]),
        ],
        None,
        False,
    ),
    "fitness": (
        "Home fitness brand",
        [
            ("Equipment", (24, 389), ["Adjustable Dumbbell", "Kettlebell", "Resistance Band Set", "Pull-Up Bar", "Jump Rope"], ["Standard"]),
            ("Mats", (38, 128), ["Yoga", "Pilates", "Recovery", "Travel", "Cork"], ["4mm", "6mm"]),
            ("Recovery", (19, 249), ["Foam Roller", "Massage Gun", "Massage Ball", "Compression Sleeve", "Stretch Strap"], ["Standard"]),
            ("Apparel", (28, 88), ["Training Tee", "Legging", "Short", "Sports Bra", "Hoodie"], ["XS", "S", "M", "L", "XL"]),
        ],
        ("Kits", ["Resistance Bands", "Door Anchor", "Handles", "Ankle Straps"], (49, 89)),
        False,
    ),
    "candles": (
        "Candles and home fragrance brand",
        [
            ("Candles", (24, 68), ["Fig and Cedar", "Sea Salt", "Amber", "Tomato Leaf", "Smoked Vanilla", "Linen"], ["8 oz", "14 oz"]),
            ("Diffusers", (38, 72), ["Reed", "Ultrasonic", "Ceramic", "Car", "Room"], ["Standard"]),
            ("Room Sprays", (18, 34), ["Citrus", "Lavender", "Pine", "Rose", "Eucalyptus"], ["4 oz"]),
            ("Accessories", (12, 48), ["Wick Trimmer", "Snuffer", "Match Jar", "Tray", "Lid"], ["One Size"]),
        ],
        ("Gift Sets", ["Mini Candle", "Mini Candle", "Mini Candle", "Room Spray"], (58, 86)),
        True,
    ),
    "tea": (
        "Loose-leaf tea brand",
        [
            ("Tea", (12, 38), ["Earl Grey", "Sencha", "Chai", "Rooibos", "Oolong", "Chamomile", "Matcha"], ["50 g", "100 g", "250 g"]),
            ("Teaware", (18, 96), ["Teapot", "Infuser", "Cup Set", "Kettle", "Whisk"], ["Standard"]),
            ("Samplers", (24, 48), ["Green", "Black", "Herbal", "Caffeine-Free", "Seasonal"], ["Standard"]),
        ],
        ("Gift Sets", ["Tea Tin", "Tea Tin", "Infuser", "Honey Sticks"], (54, 82)),
        True,
    ),
    "footwear": (
        "Footwear brand",
        [
            ("Sneakers", (88, 168), ["Court", "Runner", "Canvas", "Slip-On", "High-Top"], ["7", "8", "9", "10", "11", "12"]),
            ("Boots", (148, 289), ["Chelsea", "Hiking", "Rain", "Work", "Ankle"], ["7", "8", "9", "10", "11"]),
            ("Sandals", (48, 118), ["Slide", "Strap", "Platform", "Sport", "Clog"], ["6", "7", "8", "9", "10"]),
            ("Care", (9, 32), ["Cleaning Kit", "Insoles", "Laces", "Waterproof Spray", "Shoe Trees"], ["One Size"]),
        ],
        None,
        False,
    ),
    "haircare": (
        "Haircare brand",
        [
            ("Shampoo", (18, 42), ["Repair", "Volume", "Curl", "Clarifying", "Scalp"], ["8 oz", "16 oz"]),
            ("Conditioner", (18, 42), ["Repair", "Volume", "Curl", "Leave-In", "Deep"], ["8 oz", "16 oz"]),
            ("Styling", (16, 38), ["Texture Spray", "Hair Oil", "Curl Cream", "Heat Protectant", "Pomade"], ["Standard"]),
            ("Tools", (24, 189), ["Wide-Tooth Comb", "Boar Brush", "Silk Scrunchie Set", "Dryer Diffuser", "Clip Set"], ["One Size"]),
        ],
        ("Kits", ["Shampoo Mini", "Conditioner Mini", "Hair Oil Mini"], (36, 58)),
        True,
    ),
})


# ---------------------------------------------------------------- V1 calibration additions (world.py, rates.py)

# US territories and military addresses: provinces of the US in the platform's address data. No sales tax is collected
# on them here; weights are small, set so a store with the real median volume ships to about 52 codes in 30 days
# (real stores: p10 43, median 52, p90 56).
STATES.update({
    "PR": (0.0, False, [], 0.15), "GU": (0.0, False, [], 0.015), "VI": (0.0, False, [], 0.012),
    "AS": (0.0, False, [], 0.002), "MP": (0.0, False, [], 0.002),
    "AE": (0.0, False, [], 0.04), "AP": (0.0, False, [], 0.03), "AA": (0.0, False, [], 0.008),
})
STATE_NAMES.update({
    "PR": "Puerto Rico", "GU": "Guam", "VI": "U.S. Virgin Islands", "AS": "American Samoa",
    "MP": "Northern Mariana Islands", "AE": "Armed Forces Europe", "AP": "Armed Forces Pacific",
    "AA": "Armed Forces Americas",
})

# Destinations abroad: country -> (presentment currency, weight from a US store, weight from a Canadian store).
COUNTRIES_ABROAD = {
    "CA": ("CAD", 40.0, 0.0), "US": ("USD", 0.0, 70.0), "GB": ("GBP", 10.0, 6.0), "AU": ("AUD", 8.0, 4.0),
    "DE": ("EUR", 4.0, 2.0), "FR": ("EUR", 2.5, 2.5), "NL": ("EUR", 2.0, 1.0), "IE": ("EUR", 1.5, 0.8),
    "NZ": ("NZD", 2.0, 1.0), "JP": ("JPY", 2.0, 1.0), "MX": ("MXN", 2.0, 0.8), "SG": ("SGD", 1.2, 0.5),
    "HK": ("HKD", 1.2, 0.6), "KR": ("KRW", 1.0, 0.4), "AE": ("AED", 1.0, 0.4), "SE": ("SEK", 1.0, 0.4),
    "CH": ("CHF", 1.0, 0.4), "IT": ("EUR", 1.2, 0.6), "ES": ("EUR", 1.2, 0.5), "DK": ("DKK", 0.8, 0.3),
    "NO": ("NOK", 0.8, 0.3), "BE": ("EUR", 0.8, 0.4), "AT": ("EUR", 0.6, 0.2), "IL": ("ILS", 0.8, 0.3),
    "BR": ("BRL", 0.6, 0.2), "PH": ("PHP", 0.8, 0.5), "IN": ("INR", 0.6, 0.4), "SA": ("SAR", 0.5, 0.2),
    "TW": ("TWD", 0.6, 0.2), "FI": ("EUR", 0.4, 0.2), "PL": ("PLN", 0.5, 0.2), "PT": ("EUR", 0.4, 0.2),
    "CZ": ("CZK", 0.3, 0.1), "GR": ("EUR", 0.3, 0.1), "ZA": ("ZAR", 0.4, 0.2), "CL": ("CLP", 0.3, 0.1),
    "CO": ("COP", 0.3, 0.1), "MY": ("MYR", 0.4, 0.2), "TH": ("THB", 0.3, 0.1), "QA": ("QAR", 0.2, 0.1),
    "KW": ("KWD", 0.2, 0.1), "IS": ("ISK", 0.2, 0.1), "LU": ("EUR", 0.2, 0.1), "CR": ("CRC", 0.2, 0.1),
    "PE": ("PEN", 0.2, 0.1), "AR": ("ARS", 0.2, 0.1), "VN": ("VND", 0.2, 0.1), "ID": ("IDR", 0.2, 0.1),
    "HU": ("HUF", 0.2, 0.1), "RO": ("RON", 0.2, 0.1), "TR": ("TRY", 0.2, 0.1), "EE": ("EUR", 0.1, 0.05),
    "BS": ("BSD", 0.2, 0.05), "BM": ("BMD", 0.15, 0.05), "KY": ("KYD", 0.15, 0.05), "JM": ("JMD", 0.15, 0.1),
    "TT": ("TTD", 0.1, 0.05), "DO": ("DOP", 0.15, 0.05), "BB": ("BBD", 0.1, 0.05), "PA": ("PAB", 0.1, 0.05),
}

# Fictional numeric app ids (none is an id seen in the real-store tables), by what the app does. Each store draws its
# own apps from the role's pool, weighted so a popular app is shared by many stores, as with real apps.
RETURNS_APPS = [("6312010", 30), ("397045330473", 18), ("3325733", 14), ("9055904", 10), ("343863607089", 8),
                ("2222721", 6), ("431722109345", 5), ("4865321", 4), ("5963454", 3), ("7534274", 2)]
IMPORT_APPS = [("3370284", 40), ("366832945345", 25), ("4019743", 20), ("5777107", 15)]
B2B_APPS = [("2420175", 30), ("5738611", 20), ("425670830113", 15), ("7048187", 15), ("8831681", 10),
            ("5502170", 10)]
GIFT_APPS = [("5694285", 40), ("311194869777", 30), ("1100108", 30)]  # free-gift and sample apps ($0 orders)
OTHER_APPS = [("8919889", 20), ("7424612", 14), ("3109067", 12), ("2219349", 10), ("423625861113", 9),
              ("3787275", 8), ("2300943", 8), ("3453972", 6), ("4373838", 6), ("2210427", 5), ("8123197", 5),
              ("269362693601", 4), ("322587149089", 4), ("2300540", 3), ("9212997", 3), ("1513850", 3),
              ("9012320", 2), ("299001795777", 2), ("7710692", 2), ("4672478", 2)]
# Marketplaces: (source name, payment gateway, share of marketplace stores using it). Numeric sources are connector
# apps.
MARKETPLACES = [("tiktok", "TikTok Shop", 0.60), ("5561491", "Amazon", 0.16), ("faire", "Faire", 0.12),
                ("347628429537", "Walmart", 0.08), ("ebay", "eBay", 0.04)]
# Other named sales channels (orders created by a channel that is neither a marketplace nor a numeric app).
NAMED_CHANNELS = ["partner_portal", "mobile_app", "social_shop", "headless", "buy_button", "retail_partner",
                  "concierge", "chat_checkout"]

# Carriers: (tracking company, share of stores that use it for >= 5% of labels). Real US stores: USPS 51%, UPS 47%,
# FedEx 38%, DHL 20%.
CARRIER_POOL = {
    "US": [("USPS", 0.51), ("UPS", 0.47), ("FedEx", 0.38), ("DHL eCommerce", 0.20), ("Amazon Logistics", 0.08),
           ("OnTrac", 0.05), ("Other", 0.15)],
    "CA": [("Canada Post", 0.85), ("UPS", 0.40), ("Purolator", 0.35), ("FedEx", 0.30), ("DHL Express", 0.15),
           ("Canpar", 0.10), ("Other", 0.12)],
}
# Card, wallet and BNPL gateways besides the store's own card processor: (gateway, chance a store with room for one
# more uses it, its share of online payments).
# Build 3: Shop Pay Installments folds into shopify_payments (world.make_config); the BNPL chances are lower because
# third-party processors on app orders, web checkouts and orders abroad (surface) now fill part of the store's count of
# processor names (base_rates_v1: median 2, p75 3, p90 5)
PROCESSOR_POOL = [("paypal", 0.85, (0.06, 0.20)), ("shop_pay_installments", 0.35, (0.01, 0.05)),
                  ("afterpay", 0.12, (0.01, 0.05)), ("klarna", 0.12, (0.01, 0.05)), ("affirm", 0.07, (0.005, 0.04)),
                  ("amazon_payments", 0.06, (0.01, 0.04)), ("sezzle", 0.05, (0.005, 0.03))]
# Typed (hand-recorded) payment names. Real stores almost always type payments as "manual"; about 10% also use one
# offline name; a merchant-named replacement method was seen at 3 of 666 stores.
OFFLINE_GATEWAY_NAMES = ["Bank Deposit", "Pay by Wire", "External Terminal - Visa", "External Terminal - Mastercard",
                         "Credit Terms", "Pay by invoice", "Cash in Store", "ACH Payment", "Bank Transfer"]
REPLACEMENT_GATEWAY_NAMES = ["No Charge", "Reorders", "Reposicion"]

# Tags. A store's own vocabulary is drawn from STATIC_TAGS; high-cardinality tags (affiliates, batches) are made up
# per store. Export-sync tags look like import markers but mark orders sent to another system.
STATIC_TAGS = ["VIP", "gift", "sms-optin", "email-flow", "loyalty-gold", "loyalty-silver", "loyalty-bronze",
               "ugc-request", "bfcm", "Subscription", "Subscription First Order", "Subscription Recurring Order",
               "fraud-check-passed", "low-risk", "risk-reviewed", "wholesale-lead", "pre-order", "gift-wrap", "rush",
               "local-delivery", "international", "repeat", "referral", "affiliate", "social-ads", "social-organic",
               "search-ads", "visual-search", "organic", "paid-social", "3pl-sent", "picked", "packed", "printed",
               "label-printed", "address-validated", "insured", "signature-required", "fragile", "promo",
               "free-gift", "upsell", "survey-done", "review-requested", "helpdesk", "priority", "hold",
               "address-changed", "split-ship", "sample-added", "student", "military", "teacher", "employee",
               "first-responder", "newsletter", "quiz", "bundle-builder", "gift-message", "no-invoice",
               "warehouse-east", "warehouse-west", "carrier-calculated", "ships-free", "app-order", "returning-buyer",
               "creator-program", "tiered-discount", "sale-item", "final-sale", "clearance", "launch", "restock",
               "waitlist", "preorder-batch-2", "custom", "engraving", "monogram"]
EXPORT_SYNC_TAGS = ["erp_synced", "erp-imported", "imported-to-erp", "wms-imported", "imported complete",
                    "exported", "accounting-synced"]
IMPORT_TAGS = ["imported", "migrated", "legacy", "import", "migrated order", "legacy-order", "old-store"]

# ---------------------------------------------------------------- second simulator round (mechanism catalogue)
# Each value is set from Mate's real-store mechanism catalogue and base-rate study; world.make_config draws the
# per-store rates.

# The shopping app's channel: orders placed in it carry this source name. Shop Cash is spent almost only there.
SHOP_APP_SOURCE = "6921508"  # fictional app id
SHOP_CASH_AMOUNTS = [5.0, 5.0, 10.0, 10.0, 10.0, 15.0, 20.0, 20.0, 25.0, 25.0, 30.0, 40.0, 50.0]
# Carriers whose labels never get a carrier event (regional carriers, a marketplace's delivery network, blank names):
# (tracking company, weight). Real stores with such a carrier: 57 "other", 33 Amazon, 26 blank (qB2).
NO_FEED_CARRIERS = {"US": [("Other", 0.45), ("Amazon Logistics", 0.30), ("", 0.25)],
                    "CA": [("Other", 0.50), ("Canpar", 0.20), ("", 0.30)]}
# Share of a store's labels on its no-feed carrier, at the stores that have one (qB2: p10, p25, p50, p75, p90).
NO_FEED_SHARE_Q = [(0.10, 0.001), (0.25, 0.012), (0.50, 0.055), (0.75, 0.35), (0.90, 0.816)]  # base_rates_v1 qB2
# Carriers whose tracking reaches a store for only some of its parcels (qB2's "mixed" store-carrier pairs, mostly
# "other" carriers, marketplace delivery networks and regional couriers).
# (carrier, weight): base_rates_v1 qB2's store-carrier groups with 10-98% of labels without an event are "other"
# carriers at 93 of 130 stores, then national posts, Amazon and blanks
MIXED_CARRIERS = {"US": [("Other", 0.7), ("Amazon Logistics", 0.1), ("Veho", 0.07), ("UniUni", 0.07), ("Better Trucks", 0.06)],
                  "CA": [("Other", 0.6), ("Canpar", 0.1), ("Intelcom", 0.1), ("UniUni", 0.1), ("Loomis", 0.1)]}
# partners abroad whose tracking reaches the store for only some parcels (qB2: the "other national" posts 57% of
# labels without an event); the big national carriers report as at home
ABROAD_SILENT = {"Asendia": 0.55, "Passport": 0.55, "Royal Mail": 0.55, "Australia Post": 0.55, "Purolator": 0.4}
# State retail delivery fees, recorded as tax lines: state -> (title, fee before 1 July 2026, fee from then, minimum
# taxable goods for the fee to apply).
DELIVERY_FEES = {"CO": ("Colorado Retail Delivery Fee", 0.30, 0.31, 0.0),
                 "MN": ("Minnesota Retail Delivery Fee", 0.50, 0.50, 100.0)}
# Unflagged test orders: codes, product titles and tags staff use.
TEST_CODES = ["TEST100", "STAFFTEST", "QA100", "TESTORDER", "INTERNAL100", "TEST-FREE", "DEVTEST"]
TEST_PRODUCT_TITLES = ["Test Product", "TEST ITEM - DO NOT BUY", "Test product (do not ship)", "Checkout Test",
                       "zz Test SKU", "Sample Test Listing"]
TEST_TAG_WORDS = ["TEST", "test", "test-order", "testing", "TEST ORDER", "qa-test", "internal-test", "test-do-not-ship"]
# A/B and campaign tags that contain "test" on real paid orders (a decoy, at a few stores).
AB_TEST_TAGS = ["ab-test-b", "price-test-2", "test-variant-B", "split-test", "landing-test-A", "bundle-test",
                "AB_TEST_GROUP_2", "offer-test"]
