import httpx
from typing import Optional


OPEN_METEO_FORECAST = "https://api.open-meteo.com/v1/forecast"
OPEN_METEO_HISTORICAL = "https://archive-api.open-meteo.com/v1/archive"


async def fetch_weather(lat: float, lon: float) -> dict:
    params = {
        "latitude": lat,
        "longitude": lon,
        "current": "temperature_2m,relative_humidity_2m,precipitation,wind_speed_10m",
        "daily": "temperature_2m_max,temperature_2m_min,precipitation_sum,relative_humidity_2m_mean",
        "forecast_days": 16,
        "timezone": "auto",
    }
    async with httpx.AsyncClient(timeout=15.0) as client:
        resp = await client.get(OPEN_METEO_FORECAST, params=params)
        resp.raise_for_status()
        return resp.json()


async def fetch_historical_weather(lat: float, lon: float, days_back: int = 365) -> dict:
    from datetime import date, timedelta
    end = date.today() - timedelta(days=5)
    start = end - timedelta(days=days_back)
    params = {
        "latitude": lat,
        "longitude": lon,
        "start_date": start.isoformat(),
        "end_date": end.isoformat(),
        "daily": "temperature_2m_max,temperature_2m_min,precipitation_sum",
        "timezone": "auto",
    }
    async with httpx.AsyncClient(timeout=15.0) as client:
        resp = await client.get(OPEN_METEO_HISTORICAL, params=params)
        resp.raise_for_status()
        return resp.json()


def analyze_weather(forecast: dict, historical: Optional[dict] = None) -> dict:
    current = forecast.get("current", {})
    daily = forecast.get("daily", {})

    current_temp = current.get("temperature_2m", 25.0)
    current_humidity = current.get("relative_humidity_2m", 50.0)

    precip_7d = sum(daily.get("precipitation_sum", [])[:7])
    precip_30d = sum(daily.get("precipitation_sum", [])[:16])

    temps_max = daily.get("temperature_2m_max", [])[:7]
    temps_min = daily.get("temperature_2m_min", [])[:7]
    avg_temp = 25.0
    if temps_max and temps_min:
        avg_temp = sum((t + m) / 2 for t, m in zip(temps_max, temps_min)) / len(temps_max)

    warnings = []
    suitability = 80.0

    if precip_7d > 80:
        warnings.append("Heavy rainfall expected in the next 7 days")
        suitability -= 15
    elif precip_7d < 5 and avg_temp > 35:
        warnings.append("Dry and hot conditions — irrigation needed")
        suitability -= 10

    if any(t > 42 for t in temps_max[:7]):
        warnings.append("Heat stress warning — temperatures above 42°C expected")
        suitability -= 20

    if any(t < 5 for t in temps_min[:7]):
        warnings.append("Frost risk — minimum temperatures below 5°C")
        suitability -= 25

    if current_humidity > 85:
        warnings.append("High humidity — increased disease risk")
        suitability -= 10

    if avg_temp > 20 and avg_temp < 35 and 10 < precip_7d < 60:
        suitability += 10

    suitability = max(0, min(100, suitability))

    if precip_7d > 50:
        summary = "Wet conditions expected — good for rice, monitor for waterlogging"
    elif precip_7d < 10 and avg_temp > 30:
        summary = "Hot and dry — ensure adequate irrigation"
    elif avg_temp < 15:
        summary = "Cool conditions — suitable for rabi crops"
    else:
        summary = "Moderate weather — generally favorable for most crops"

    return {
        "current_temp": round(current_temp, 1),
        "current_humidity": round(current_humidity, 1),
        "forecast_summary": summary,
        "rainfall_mm_7d": round(precip_7d, 1),
        "rainfall_mm_30d": round(precip_30d, 1),
        "avg_temp_7d": round(avg_temp, 1),
        "suitability_score": round(suitability, 1),
        "warnings": warnings,
        "daily_forecast": {
            "dates": daily.get("time", [])[:7],
            "temp_max": daily.get("temperature_2m_max", [])[:7],
            "temp_min": daily.get("temperature_2m_min", [])[:7],
            "precipitation": daily.get("precipitation_sum", [])[:7],
        },
    }
