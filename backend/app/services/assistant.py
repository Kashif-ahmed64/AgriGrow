from app.data.crops import CROPS
from app.data.pakistan_locations import PAKISTAN


def answer_question(message: str, context: dict | None = None) -> dict:
    msg = message.lower().strip()
    sources = ["AgriGrow Agricultural Knowledge Base"]

    if "cotton" in msg and ("sukkur" in msg or "sindh" in msg or "grow" in msg):
        return {
            "answer": (
                "Yes, cotton can be grown in Sukkur, Sindh. Sukkur is one of Pakistan's major "
                "cotton-growing regions with suitable hot climate (25-40°C) and access to Indus "
                "canal irrigation. Best planting time is April-May. Expected yield is around "
                "800 kg per acre. Ensure bollworm management and adequate water during flowering."
            ),
            "sources": sources + ["Pakistan Cotton Research Institute"],
        }

    if "fertilizer" in msg or "urea" in msg or "dap" in msg:
        return {
            "answer": (
                "Fertilizer recommendations depend on your soil test. General guidelines for wheat: "
                "At sowing — 1 bag DAP + 2 bags Urea per acre. At 30 days — 1 bag Urea top dressing. "
                "At 60 days — 0.5 bag SOP for grain filling. Always test soil NPK levels first. "
                "Use our Soil Intelligence module for personalized recommendations."
            ),
            "sources": sources + ["FAO Fertilizer Guidelines"],
        }

    if "rain" in msg or "delay" in msg or "sow" in msg:
        return {
            "answer": (
                "If heavy rainfall (>50mm) is forecast in the next 7 days, consider delaying sowing "
                "by 5-7 days to avoid seed rot and waterlogging. For already-sown crops, ensure "
                "proper drainage. Light rain (10-30mm) is beneficial for germination. Check our "
                "Weather Intelligence module for your specific location forecast."
            ),
            "sources": sources + ["Open-Meteo Weather Data"],
        }

    if "wheat" in msg:
        return {
            "answer": (
                "Wheat is Pakistan's staple crop, best sown October-November (Rabi season). "
                "Requires 450mm water, pH 6.0-7.5, and 120 days to harvest. Expected yield: "
                "2500 kg/acre. Current market price: ~PKR 55/kg. Punjab and Sindh are top "
                "producing provinces."
            ),
            "sources": sources,
        }

    if "profit" in msg or "cost" in msg or "roi" in msg:
        return {
            "answer": (
                "Profitability varies by crop and region. Top profitable crops in Pakistan: "
                "Cotton (ROI ~45%), Chickpea (ROI ~40%), Sunflower (ROI ~35%), Wheat (ROI ~25%). "
                "Use our Profit Estimator with your land area for exact calculations including "
                "seed, fertilizer, labor, water, and pesticide costs."
            ),
            "sources": sources + ["Pakistan Bureau of Statistics"],
        }

    if "disease" in msg or "pest" in msg:
        return {
            "answer": (
                "Common crop diseases in Pakistan: Wheat Rust, Cotton Bollworm, Rice Blast, "
                "Potato Late Blight. High humidity (>75%) and temperatures 20-30°C increase "
                "disease risk. Use our Disease Prediction module for crop-specific analysis, "
                "or upload a leaf photo for AI detection."
            ),
            "sources": sources + ["PlantVillage Dataset"],
        }

    if "water" in msg or "irrigation" in msg:
        return {
            "answer": (
                "Water requirements vary: Rice (1200mm), Sugarcane (1500mm), Cotton (700mm), "
                "Wheat (450mm), Maize (500mm). Canal irrigation is most common in Punjab/Sindh. "
                "Drip irrigation saves 30-40% water. Monitor soil moisture and weather forecast "
                "to optimize irrigation scheduling."
            ),
            "sources": sources,
        }

    provinces = PAKISTAN["provinces"]
    for prov_key, prov_data in provinces.items():
        if prov_key in msg or prov_data["name"].lower() in msg:
            districts = ", ".join(prov_data["districts"][:5])
            return {
                "answer": (
                    f"{prov_data['name']} has diverse agricultural zones. Major districts include "
                    f"{districts}, and more. Select your district in our location step for "
                    f"precise crop recommendations based on local climate and soil."
                ),
                "sources": sources,
            }

    crop_names = {cid: c["name"].lower() for cid, c in CROPS.items()}
    for cid, cname in crop_names.items():
        if cname in msg or cid in msg:
            crop = CROPS[cid]
            return {
                "answer": (
                    f"{crop['name']} — Planting months: {crop['planting_months']}, "
                    f"Duration: {crop['duration_days']} days, Water need: {crop['water_mm']}mm, "
                    f"Expected yield: {crop['yield_per_acre_kg']} kg/acre, "
                    f"Market price: PKR {crop['market_price_per_kg']}/kg, "
                    f"Difficulty: {crop['difficulty']}."
                ),
                "sources": sources,
            }

    return {
        "answer": (
            "I can help with crop recommendations, fertilizer advice, weather analysis, "
            "profit estimates, disease warnings, and planting schedules. Try asking: "
            "'Can I grow cotton in Sukkur?', 'What fertilizer for wheat?', or "
            "'Should I delay sowing due to rain?'"
        ),
        "sources": sources,
    }
