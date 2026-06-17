from fastapi import APIRouter, UploadFile, File, HTTPException
from app.models.schemas import (
    FarmInput, LocationInput, SoilInput, AssistantMessage,
)
from app.data.pakistan_locations import PAKISTAN
from app.data.crops import CROPS, WATER_SOURCES
from app.data.market_prices import MARKET_PRICES, HISTORICAL_PRICES, MONTHS
from app.data.pakistan_locations import get_coords
from app.services.report import generate_full_report
from app.services.weather import fetch_weather, analyze_weather
from app.services.soil import fetch_soilgrids, analyze_soil
from app.services.crop_recommendation import recommend_crops
from app.services.profit import estimate_profit
from app.services.fertilizer import recommend_fertilizer
from app.services.disease import predict_diseases, detect_disease_from_image
from app.services.risk_analysis import analyze_crop_risks
from app.services.calendar import generate_calendar
from app.services.assistant import answer_question
from app.services.satellite import get_satellite_data
from app.services.geocoding import geocode

router = APIRouter()


@router.get("/locations")
async def get_locations():
    return PAKISTAN


@router.get("/crops")
async def get_crops():
    return {cid: {"name": c["name"], "name_ur": c["name_ur"], "difficulty": c["difficulty"]}
            for cid, c in CROPS.items()}


@router.get("/water-sources")
async def get_water_sources():
    return WATER_SOURCES


@router.post("/report")
async def create_report(farm: FarmInput):
    return await generate_full_report(farm)


@router.post("/recommendations")
async def get_recommendations(farm: FarmInput):
    lat, lon = get_coords(farm.location.province, farm.location.district)
    forecast = await fetch_weather(lat, lon)
    weather = analyze_weather(forecast)
    soilgrids = await fetch_soilgrids(lat, lon) if not farm.soil.nitrogen else None
    soil = analyze_soil(
        nitrogen=farm.soil.nitrogen, phosphorus=farm.soil.phosphorus,
        potassium=farm.soil.potassium, ph=farm.soil.ph,
        moisture=farm.soil.moisture, organic_matter=farm.soil.organic_matter,
        soilgrids_data=soilgrids,
    )
    return recommend_crops(
        farm.location.province, farm.planting_month, farm.land_area_acres,
        soil, weather, farm.water_source,
    )


@router.post("/soil/analyze")
async def analyze_soil_endpoint(soil: SoilInput):
    soilgrids = None
    if soil.latitude and soil.longitude:
        soilgrids = await fetch_soilgrids(soil.latitude, soil.longitude)
    return analyze_soil(
        nitrogen=soil.nitrogen, phosphorus=soil.phosphorus,
        potassium=soil.potassium, ph=soil.ph,
        moisture=soil.moisture, organic_matter=soil.organic_matter,
        soilgrids_data=soilgrids,
    )


@router.get("/weather/{lat}/{lon}")
async def get_weather(lat: float, lon: float):
    forecast = await fetch_weather(lat, lon)
    return analyze_weather(forecast)


@router.get("/profit/{crop_id}/{acres}")
async def get_profit(crop_id: str, acres: float):
    try:
        return estimate_profit(crop_id, acres)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.post("/fertilizer")
async def get_fertilizer(soil: SoilInput, crop_id: str = "wheat", acres: float = 1.0):
    soilgrids = None
    if soil.latitude and soil.longitude:
        soilgrids = await fetch_soilgrids(soil.latitude, soil.longitude)
    analysis = analyze_soil(
        nitrogen=soil.nitrogen, phosphorus=soil.phosphorus,
        potassium=soil.potassium, ph=soil.ph,
        moisture=soil.moisture, organic_matter=soil.organic_matter,
        soilgrids_data=soilgrids,
    )
    return recommend_fertilizer(analysis, crop_id, acres)


@router.get("/risk/{crop_id}")
async def get_risk(crop_id: str, lat: float = 30.0, lon: float=69.0, planting_month: int = 10):
    forecast = await fetch_weather(lat, lon)
    weather = analyze_weather(forecast)
    try:
        return analyze_crop_risks(crop_id, weather, planting_month)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.get("/disease/{crop_id}")
async def get_disease_risk(crop_id: str, temp: float = 25.0, humidity: float = 60.0):
    return predict_diseases(crop_id, temp, humidity)


@router.post("/disease/detect")
async def detect_disease(file: UploadFile = File(...)):
    content = await file.read()
    result = detect_disease_from_image(file.filename or "unknown.jpg", content)
    return result


@router.get("/calendar/{crop_id}")
async def get_calendar(crop_id: str, planting_month: int = 10):
    try:
        return generate_calendar(crop_id, planting_month)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.get("/market-prices")
async def get_market_prices():
    prices = []
    for crop_id, info in MARKET_PRICES.items():
        prices.append({
            "crop_id": crop_id,
            "crop_name": CROPS[crop_id]["name"],
            "current_price": info["price"],
            "unit": info["unit"],
            "trend": info["trend"],
            "historical_prices": HISTORICAL_PRICES.get(crop_id, []),
            "months": MONTHS[-5:],
        })
    return prices


@router.get("/satellite/{lat}/{lon}")
async def get_satellite(lat: float, lon: float):
    return await get_satellite_data(lat, lon)


@router.post("/assistant")
async def chat(msg: AssistantMessage):
    return answer_question(msg.message, msg.context)


@router.get("/geocode")
async def geocode_location(district: str, province: str, country: str = "Pakistan"):
    result = await geocode(district, province, country)
    if not result:
        lat, lon = get_coords(province, district)
        return {"lat": lat, "lon": lon, "display_name": f"{district}, {province}"}
    return result
