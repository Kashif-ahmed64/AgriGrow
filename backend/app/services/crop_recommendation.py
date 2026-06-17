from app.data.crops import CROPS, WATER_SOURCES, DIFFICULTY_LABELS


def _score_ph(crop: dict, ph: float) -> float:
    if crop["soil_ph_min"] <= ph <= crop["soil_ph_max"]:
        return 100.0
    margin = 0.5
    if ph < crop["soil_ph_min"]:
        diff = crop["soil_ph_min"] - ph
    else:
        diff = ph - crop["soil_ph_max"]
    return max(0, 100 - diff * 30)


def _score_nutrients(crop: dict, n: float, p: float, k: float) -> float:
    score = 70.0
    req_map = {"low": 150, "medium": 250, "high": 350}
    n_req = req_map.get(crop["n_requirement"], 250)
    if n >= n_req:
        score += 15
    elif n >= n_req * 0.6:
        score += 5
    else:
        score -= 15

    p_req = req_map.get(crop["p_requirement"], 18) * 0.07
    if p >= p_req:
        score += 10
    else:
        score -= 10

    k_req = req_map.get(crop["k_requirement"], 150) * 0.5
    if k >= k_req:
        score += 10
    else:
        score -= 8

    return max(0, min(100, score))


def _score_weather(crop: dict, avg_temp: float, rainfall: float) -> float:
    score = 70.0
    if crop["temp_min"] <= avg_temp <= crop["temp_max"]:
        score += 20
    else:
        if avg_temp < crop["temp_min"]:
            score -= (crop["temp_min"] - avg_temp) * 3
        else:
            score -= (avg_temp - crop["temp_max"]) * 3

    if crop["rainfall_mm_min"] <= rainfall <= crop["rainfall_mm_max"]:
        score += 10
    elif rainfall < crop["rainfall_mm_min"]:
        score -= 15
    elif rainfall > crop["rainfall_mm_max"]:
        score -= 10

    return max(0, min(100, score))


def _score_season(crop: dict, planting_month: int) -> float:
    if planting_month in crop["planting_months"]:
        return 100.0
    adjacent = [(planting_month - 1) % 12 or 12, (planting_month + 1 - 1) % 12 + 1]
    if any(m in crop["planting_months"] for m in adjacent):
        return 60.0
    return 20.0


def _score_water(crop: dict, water_source: str, rainfall_mm: float) -> float:
    ws = WATER_SOURCES.get(water_source, WATER_SOURCES["canal"])
    available = rainfall_mm * 4 + (500 * ws["factor"])
    required = crop["water_mm"]
    ratio = available / required if required > 0 else 1
    if ratio >= 1.0:
        return 100.0
    elif ratio >= 0.7:
        return 70.0
    elif ratio >= 0.5:
        return 40.0
    return 15.0


def _score_province(crop: dict, province: str) -> float:
    if province.lower() in crop["provinces"]:
        return 100.0
    return 30.0


def _calc_profitability(crop: dict, land_area: float) -> tuple[float, float]:
    total_cost = (
        crop["seed_cost_per_acre"] + crop["fertilizer_cost_per_acre"]
        + crop["labor_cost_per_acre"] + crop["water_cost_per_acre"]
        + crop["pesticide_cost_per_acre"]
    ) * land_area
    revenue = crop["yield_per_acre_kg"] * crop["market_price_per_kg"] * land_area
    profit = revenue - total_cost
    roi = (profit / total_cost * 100) if total_cost > 0 else 0
    profit_score = min(100, max(0, roi))
    return round(profit_score, 1), round(profit, 0)


def recommend_crops(
    province: str,
    planting_month: int,
    land_area: float,
    soil: dict,
    weather: dict,
    water_source: str,
    top_n: int = 5,
) -> list[dict]:
    results = []
    avg_temp = weather.get("avg_temp_7d", 25)
    rainfall = weather.get("rainfall_mm_30d", 100)

    for crop_id, crop in CROPS.items():
        ph_score = _score_ph(crop, soil["ph"])
        nutrient_score = _score_nutrients(crop, soil["nitrogen"], soil["phosphorus"], soil["potassium"])
        weather_score = _score_weather(crop, avg_temp, rainfall)
        season_score = _score_season(crop, planting_month)
        water_score = _score_water(crop, water_source, rainfall)
        province_score = _score_province(crop, province)

        suitability = (
            ph_score * 0.15
            + nutrient_score * 0.20
            + weather_score * 0.25
            + season_score * 0.20
            + water_score * 0.10
            + province_score * 0.10
        )

        profit_score, expected_profit = _calc_profitability(crop, land_area)
        yield_est = crop["yield_per_acre_kg"] * land_area

        results.append({
            "crop_id": crop_id,
            "name": crop["name"],
            "suitability_score": round(suitability, 1),
            "yield_estimate_kg": round(yield_est, 0),
            "difficulty": DIFFICULTY_LABELS[crop["difficulty"]],
            "water_requirement_mm": crop["water_mm"],
            "profitability_score": profit_score,
            "expected_profit_pkr": expected_profit,
        })

    results.sort(key=lambda x: x["suitability_score"], reverse=True)
    return results[:top_n]
