import httpx
from typing import Optional


SOILGRIDS_URL = "https://rest.isric.org/soilgrids/v2.0/properties/query"


async def fetch_soilgrids(lat: float, lon: float) -> Optional[dict]:
    properties = ["nitrogen", "phh2o", "soc", "cec", "clay", "sand"]
    params = {
        "lon": lon,
        "lat": lat,
        "property": properties,
        "depth": "0-5cm",
        "value": "mean",
    }
    try:
        async with httpx.AsyncClient(timeout=20.0) as client:
            resp = await client.get(SOILGRIDS_URL, params=params)
            if resp.status_code == 200:
                return resp.json()
    except Exception:
        pass
    return None


def _extract_soilgrids_value(data: dict, prop: str, default: float) -> float:
    try:
        layers = data.get("properties", {}).get("layers", [])
        for layer in layers:
            if layer.get("name") == prop:
                depths = layer.get("depths", [])
                if depths:
                    val = depths[0].get("values", {}).get("mean")
                    if val is not None:
                        return float(val)
    except Exception:
        pass
    return default


def analyze_soil(
    nitrogen: Optional[float] = None,
    phosphorus: Optional[float] = None,
    potassium: Optional[float] = None,
    ph: Optional[float] = None,
    moisture: Optional[float] = None,
    organic_matter: Optional[float] = None,
    soilgrids_data: Optional[dict] = None,
) -> dict:
    source = "user_input"
    n = nitrogen
    p = phosphorus
    k = potassium
    ph_val = ph
    om = organic_matter

    if soilgrids_data and (n is None or ph_val is None):
        source = "soilgrids_api"
        if n is None:
            n_raw = _extract_soilgrids_value(soilgrids_data, "nitrogen", 0.15)
            n = n_raw * 10000
        if ph_val is None:
            ph_raw = _extract_soilgrids_value(soilgrids_data, "phh2o", 70)
            ph_val = ph_raw / 10
        if om is None:
            soc = _extract_soilgrids_value(soilgrids_data, "soc", 15)
            om = soc / 10

    n = n if n is not None else 280.0
    p = p if p is not None else 18.0
    k = k if k is not None else 150.0
    ph_val = ph_val if ph_val is not None else 7.0
    om = om if om is not None else 1.5
    moisture = moisture if moisture is not None else 25.0

    deficiencies = []
    score = 70.0

    if n < 200:
        deficiencies.append("Nitrogen")
        score -= 15
    elif n > 400:
        score += 5

    if p < 12:
        deficiencies.append("Phosphorus")
        score -= 12
    elif p > 25:
        score += 5

    if k < 100:
        deficiencies.append("Potassium")
        score -= 10
    elif k > 200:
        score += 5

    if ph_val < 5.5:
        deficiencies.append("pH too low (acidic)")
        score -= 15
    elif ph_val > 8.5:
        deficiencies.append("pH too high (alkaline)")
        score -= 15
    elif 6.0 <= ph_val <= 7.5:
        score += 10

    if om < 1.0:
        deficiencies.append("Organic matter")
        score -= 10
    elif om > 2.5:
        score += 8

    if moisture < 15:
        deficiencies.append("Moisture")
        score -= 8

    score = max(0, min(100, score))

    if score >= 80:
        rating = "Excellent"
        suitability = "Highly suitable for most crops"
    elif score >= 60:
        rating = "Good"
        suitability = "Suitable with minor amendments"
    elif score >= 40:
        rating = "Fair"
        suitability = "Requires fertilizer and soil improvement"
    else:
        rating = "Poor"
        suitability = "Significant soil treatment needed"

    return {
        "fertility_score": round(score, 1),
        "health_rating": rating,
        "deficiencies": deficiencies,
        "suitability": suitability,
        "nitrogen": round(n, 1),
        "phosphorus": round(p, 1),
        "potassium": round(k, 1),
        "ph": round(ph_val, 1),
        "organic_matter": round(om, 2),
        "moisture": round(moisture, 1),
        "source": source,
    }
