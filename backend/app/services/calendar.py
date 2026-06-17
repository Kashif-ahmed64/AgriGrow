from datetime import date, timedelta
from app.data.crops import CROPS


def generate_calendar(crop_id: str, planting_month: int, year: int | None = None) -> dict:
    crop = CROPS.get(crop_id)
    if not crop:
        raise ValueError(f"Unknown crop: {crop_id}")

    year = year or date.today().year
    if planting_month < date.today().month and year == date.today().year:
        year += 1

    sowing = date(year, planting_month, 15)
    harvest = sowing + timedelta(days=crop["duration_days"])

    events = [
        {"date": (sowing - timedelta(days=14)).isoformat(), "event_type": "preparation",
         "description": "Land preparation and plowing"},
        {"date": (sowing - timedelta(days=7)).isoformat(), "event_type": "preparation",
         "description": "Apply basal fertilizer (DAP + farmyard manure)"},
        {"date": sowing.isoformat(), "event_type": "sowing",
         "description": f"Sow {crop['name']} seeds"},
        {"date": (sowing + timedelta(days=7)).isoformat(), "event_type": "irrigation",
         "description": "First irrigation — light watering for germination"},
        {"date": (sowing + timedelta(days=21)).isoformat(), "event_type": "irrigation",
         "description": "Second irrigation — vegetative growth"},
        {"date": (sowing + timedelta(days=30)).isoformat(), "event_type": "fertilizer",
         "description": "Top dressing — Urea application"},
        {"date": (sowing + timedelta(days=45)).isoformat(), "event_type": "irrigation",
         "description": "Third irrigation"},
        {"date": (sowing + timedelta(days=60)).isoformat(), "event_type": "fertilizer",
         "description": "Potassium (SOP) application before flowering"},
        {"date": (sowing + timedelta(days=75)).isoformat(), "event_type": "pesticide",
         "description": "Pest monitoring and preventive spray if needed"},
        {"date": harvest.isoformat(), "event_type": "harvest",
         "description": f"Harvest {crop['name']}"},
    ]

    return {
        "crop_id": crop_id,
        "crop_name": crop["name"],
        "sowing_date": sowing.isoformat(),
        "harvest_date": harvest.isoformat(),
        "events": events,
    }
