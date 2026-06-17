from datetime import date, timedelta
from app.data.crops import CROPS


def analyze_crop_risks(crop_id: str, weather: dict, planting_month: int) -> dict:
    crop = CROPS.get(crop_id)
    if not crop:
        raise ValueError(f"Unknown crop: {crop_id}")

    daily = weather.get("daily_forecast", {})
    temps_max = daily.get("temp_max", [])
    temps_min = daily.get("temp_min", [])
    precip = daily.get("precipitation", [])

    avg_temp = weather.get("avg_temp_7d", 25)
    total_rain = weather.get("rainfall_mm_7d", 0)
    humidity = weather.get("current_humidity", 50)

    stages = []
    day_offset = 0

    for stage_name, stage_info in crop["stages"].items():
        stage_days = stage_info["days"]
        risk_factors = stage_info["risk_factors"]
        risk_score = 20.0
        descriptions = []

        for factor in risk_factors:
            if factor == "heat" and avg_temp > 38:
                risk_score += 25
                descriptions.append(f"High temperatures ({avg_temp}°C) during {stage_name}")
            elif factor == "heavy_rain" and total_rain > 60:
                risk_score += 30
                descriptions.append(f"Heavy rainfall ({total_rain}mm) expected during {stage_name}")
            elif factor == "frost" and temps_min and any(t < 3 for t in temps_min):
                risk_score += 35
                descriptions.append(f"Frost risk during {stage_name} stage")
            elif factor == "drought" and total_rain < 5 and avg_temp > 30:
                risk_score += 25
                descriptions.append(f"Drought conditions during {stage_name}")
            elif factor == "waterlogging" and total_rain > 80:
                risk_score += 20
                descriptions.append(f"Waterlogging risk during {stage_name}")
            elif factor == "pest" and humidity > 70 and 25 < avg_temp < 35:
                risk_score += 15
                descriptions.append(f"Favorable conditions for pests during {stage_name}")

        if stage_name == "flowering" and humidity > 80:
            risk_score += 15
            descriptions.append("High humidity increases fungal disease risk at flowering")

        risk_score = max(0, min(100, risk_score))
        yield_reduction = round(risk_score * 0.15, 1)

        if risk_score >= 60:
            level = "High"
        elif risk_score >= 35:
            level = "Medium"
        else:
            level = "Low"

        desc = descriptions[0] if descriptions else f"No significant risks during {stage_name} stage"

        stages.append({
            "stage": stage_name.capitalize(),
            "risk_level": level,
            "risk_score": round(risk_score, 1),
            "description": desc,
            "yield_reduction_pct": yield_reduction,
        })
        day_offset += stage_days

    overall = sum(s["risk_score"] for s in stages) / len(stages) if stages else 0
    if overall >= 60:
        overall_level = "High"
    elif overall >= 35:
        overall_level = "Medium"
    else:
        overall_level = "Low"

    return {
        "crop_id": crop_id,
        "crop_name": crop["name"],
        "overall_risk": overall_level,
        "overall_risk_score": round(overall, 1),
        "stages": stages,
    }
