from datetime import datetime, timezone

from app.data.market_prices import MARKET_PRICES, HISTORICAL_PRICES
from app.data.pakistan_locations import get_coords
from app.services.weather import fetch_weather, fetch_historical_weather, analyze_weather
from app.services.soil import fetch_soilgrids, analyze_soil
from app.services.crop_recommendation import recommend_crops
from app.services.profit import estimate_profit
from app.services.fertilizer import recommend_fertilizer
from app.services.disease import predict_diseases
from app.services.risk_analysis import analyze_crop_risks
from app.services.satellite import get_satellite_data
from app.services.geocoding import geocode
from app.models.schemas import FarmInput


async def generate_full_report(farm: FarmInput) -> dict:
    lat, lon = get_coords(farm.location.province, farm.location.district)

    geo = await geocode(farm.location.district, farm.location.province, farm.location.country)
    if geo:
        lat, lon = geo["lat"], geo["lon"]

    forecast = await fetch_weather(lat, lon)
    try:
        historical = await fetch_historical_weather(lat, lon, days_back=90)
    except Exception:
        historical = None

    weather = analyze_weather(forecast, historical)

    soilgrids = None
    if farm.soil.latitude and farm.soil.longitude:
        soilgrids = await fetch_soilgrids(farm.soil.latitude, farm.soil.longitude)
    elif not all([farm.soil.nitrogen, farm.soil.ph]):
        soilgrids = await fetch_soilgrids(lat, lon)

    soil = analyze_soil(
        nitrogen=farm.soil.nitrogen,
        phosphorus=farm.soil.phosphorus,
        potassium=farm.soil.potassium,
        ph=farm.soil.ph,
        moisture=farm.soil.moisture,
        organic_matter=farm.soil.organic_matter,
        soilgrids_data=soilgrids,
    )

    recommendations = recommend_crops(
        province=farm.location.province,
        planting_month=farm.planting_month,
        land_area=farm.land_area_acres,
        soil=soil,
        weather=weather,
        water_source=farm.water_source,
    )

    top_crop_risks = []
    top_crop_profits = []
    for rec in recommendations[:3]:
        top_crop_risks.append(analyze_crop_risks(rec["crop_id"], weather, farm.planting_month))
        top_crop_profits.append(estimate_profit(rec["crop_id"], farm.land_area_acres))

    satellite = await get_satellite_data(lat, lon)

    top_crop_id = recommendations[0]["crop_id"] if recommendations else "wheat"
    from app.services.calendar import generate_calendar
    crop_calendar = generate_calendar(top_crop_id, farm.planting_month)

    fertilizer = recommend_fertilizer(soil, top_crop_id, farm.land_area_acres)

    disease_risks = predict_diseases(
        top_crop_id,
        weather["current_temp"],
        weather["current_humidity"],
    )

    market_prices = []
    for crop_id, info in MARKET_PRICES.items():
        from app.data.crops import CROPS
        market_prices.append({
            "crop_id": crop_id,
            "crop_name": CROPS[crop_id]["name"],
            "current_price": info["price"],
            "unit": info["unit"],
            "trend": info["trend"],
            "historical_prices": HISTORICAL_PRICES.get(crop_id, []),
        })

    return {
        "location": farm.location.model_dump(),
        "land_area_acres": farm.land_area_acres,
        "planting_month": farm.planting_month,
        "water_source": farm.water_source,
        "coordinates": {"lat": lat, "lon": lon},
        "soil_analysis": soil,
        "weather": {k: v for k, v in weather.items() if k != "daily_forecast"},
        "recommendations": recommendations,
        "top_crop_risks": top_crop_risks,
        "top_crop_profits": top_crop_profits,
        "fertilizer": fertilizer,
        "disease_risks": disease_risks,
        "market_prices": market_prices,
        "satellite": satellite,
        "crop_calendar": crop_calendar,
        "generated_at": datetime.now(timezone.utc).isoformat(),
    }
