from app.data.crops import CROPS


def estimate_profit(crop_id: str, land_area: float) -> dict:
    crop = CROPS.get(crop_id)
    if not crop:
        raise ValueError(f"Unknown crop: {crop_id}")

    seed = crop["seed_cost_per_acre"] * land_area
    fertilizer = crop["fertilizer_cost_per_acre"] * land_area
    labor = crop["labor_cost_per_acre"] * land_area
    water = crop["water_cost_per_acre"] * land_area
    pesticide = crop["pesticide_cost_per_acre"] * land_area
    total = seed + fertilizer + labor + water + pesticide

    yield_kg = crop["yield_per_acre_kg"] * land_area
    revenue = yield_kg * crop["market_price_per_kg"]
    profit = revenue - total
    roi = (profit / total * 100) if total > 0 else 0

    return {
        "crop_id": crop_id,
        "crop_name": crop["name"],
        "land_area_acres": land_area,
        "seed_cost": round(seed, 0),
        "fertilizer_cost": round(fertilizer, 0),
        "labor_cost": round(labor, 0),
        "water_cost": round(water, 0),
        "pesticide_cost": round(pesticide, 0),
        "total_cost": round(total, 0),
        "expected_yield_kg": round(yield_kg, 0),
        "market_revenue": round(revenue, 0),
        "expected_profit": round(profit, 0),
        "roi_percent": round(roi, 1),
    }
