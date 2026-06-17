"""Pakistan location data for provinces and districts."""

PAKISTAN = {
    "country": "Pakistan",
    "country_code": "PK",
    "provinces": {
        "punjab": {
            "name": "Punjab",
            "name_ur": "پنجاب",
            "name_sd": "پنجاب",
            "districts": [
                "Lahore", "Faisalabad", "Multan", "Rawalpindi", "Gujranwala",
                "Sargodha", "Bahawalpur", "Sialkot", "Sheikhupura", "Gujrat",
                "Jhang", "Sahiwal", "Okara", "Kasur", "Mianwali", "Attock",
                "Vehari", "Khanewal", "Dera Ghazi Khan", "Muzaffargarh",
                "Rahim Yar Khan", "Layyah", "Bhakkar", "Chiniot", "Hafizabad",
                "Narowal", "Pakpattan", "Toba Tek Singh", "Lodhran", "Nankana Sahib",
            ],
            "lat": 31.1704,
            "lon": 72.7097,
        },
        "sindh": {
            "name": "Sindh",
            "name_ur": "سندھ",
            "name_sd": "سنڌ",
            "districts": [
                "Karachi", "Hyderabad", "Sukkur", "Larkana", "Mirpur Khas",
                "Nawabshah", "Jacobabad", "Khairpur", "Dadu", "Thatta",
                "Badin", "Sanghar", "Shikarpur", "Ghotki", "Matiari",
                "Tando Allahyar", "Tando Muhammad Khan", "Umerkot", "Tharparkar",
                "Jamshoro", "Kashmore", "Qambar Shahdadkot", "Sujawal",
            ],
            "lat": 25.8943,
            "lon": 68.5247,
        },
        "kpk": {
            "name": "Khyber Pakhtunkhwa",
            "name_ur": "خیبر پختونخوا",
            "name_sd": "خيبر پختونخوا",
            "districts": [
                "Peshawar", "Mardan", "Swat", "Abbottabad", "Kohat",
                "Bannu", "Dera Ismail Khan", "Mansehra", "Charsadda", "Nowshera",
                "Swabi", "Haripur", "Chitral", "Malakand", "Buner",
                "Dir Lower", "Dir Upper", "Shangla", "Tank", "Lakki Marwat",
            ],
            "lat": 34.0151,
            "lon": 71.5249,
        },
        "balochistan": {
            "name": "Balochistan",
            "name_ur": "بلوچستان",
            "name_sd": "بلوچستان",
            "districts": [
                "Quetta", "Gwadar", "Khuzdar", "Turbat", "Chaman",
                "Sibi", "Loralai", "Zhob", "Kalat", "Mastung",
                "Nushki", "Panjgur", "Kech", "Lasbela", "Awaran",
            ],
            "lat": 28.4907,
            "lon": 65.0959,
        },
        "gb": {
            "name": "Gilgit-Baltistan",
            "name_ur": "گلگت بلتستان",
            "name_sd": "گلگت بلتستان",
            "districts": [
                "Gilgit", "Skardu", "Hunza", "Ghizer", "Diamer",
                "Astore", "Ghanche", "Nagar", "Shigar", "Kharmang",
            ],
            "lat": 35.9208,
            "lon": 74.3144,
        },
        "ajk": {
            "name": "Azad Jammu & Kashmir",
            "name_ur": "آزاد جموں و کشمیر",
            "name_sd": "آزاد جمھوري ڪشمير",
            "districts": [
                "Muzaffarabad", "Mirpur", "Kotli", "Bhimber", "Rawalakot",
                "Bagh", "Haveli", "Neelum", "Poonch", "Sudhnuti",
            ],
            "lat": 33.9259,
            "lon": 73.7811,
        },
    },
}

DISTRICT_COORDS = {
    "Lahore": (31.5497, 74.3436),
    "Faisalabad": (31.4504, 73.1350),
    "Multan": (30.1575, 71.5249),
    "Karachi": (24.8607, 67.0011),
    "Hyderabad": (25.3960, 68.3578),
    "Sukkur": (27.7052, 68.8574),
    "Peshawar": (34.0151, 71.5249),
    "Quetta": (30.1798, 66.9750),
    "Rawalpindi": (33.5651, 73.0169),
    "Bahawalpur": (29.3956, 71.6833),
    "Larkana": (27.5590, 68.2120),
    "Mardan": (34.1989, 72.0408),
    "Sargodha": (32.0836, 72.6711),
    "Gujranwala": (32.1877, 74.1945),
    "Muzaffarabad": (34.3700, 73.4700),
    "Gilgit": (35.9208, 74.3144),
}

def get_coords(province: str, district: str) -> tuple[float, float]:
    if district in DISTRICT_COORDS:
        return DISTRICT_COORDS[district]
    prov = PAKISTAN["provinces"].get(province.lower())
    if prov:
        return (prov["lat"], prov["lon"])
    return (30.3753, 69.3451)
