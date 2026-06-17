from app.models.schemas import FertilizerScheduleItem


def recommend_fertilizer(soil: dict, crop_id: str = "wheat", land_area: float = 1.0) -> dict:
    deficiencies = soil.get("deficiencies", [])
    n = soil.get("nitrogen", 280)
    p = soil.get("phosphorus", 18)
    k = soil.get("potassium", 150)
    ph = soil.get("ph", 7.0)

    schedule: list[FertilizerScheduleItem] = []
    urea_bags = 0.0
    dap_bags = 0.0
    sop_bags = 0.0

    base_urea = 2.0 * land_area
    base_dap = 1.0 * land_area
    base_sop = 0.5 * land_area

    if "Nitrogen" in deficiencies or n < 200:
        urea_bags = base_urea * 1.5
        schedule.append(FertilizerScheduleItem(
            day=0, fertilizer="Urea", quantity=f"{urea_bags * 0.6:.1f} Bags",
            notes="Apply at sowing — mix with soil",
        ))
        schedule.append(FertilizerScheduleItem(
            day=30, fertilizer="Urea", quantity=f"{urea_bags * 0.4:.1f} Bags",
            notes="Top dressing during vegetative stage",
        ))
    else:
        urea_bags = base_urea
        schedule.append(FertilizerScheduleItem(
            day=0, fertilizer="Urea", quantity=f"{urea_bags:.1f} Bags",
            notes="Standard nitrogen application at sowing",
        ))

    if "Phosphorus" in deficiencies or p < 12:
        dap_bags = base_dap * 1.5
        schedule.append(FertilizerScheduleItem(
            day=0, fertilizer="DAP", quantity=f"{dap_bags:.1f} Bags",
            notes="Phosphorus boost — apply with seeds",
        ))
    else:
        dap_bags = base_dap
        schedule.append(FertilizerScheduleItem(
            day=0, fertilizer="DAP", quantity=f"{dap_bags:.1f} Bags",
            notes="Standard phosphorus at sowing",
        ))

    if "Potassium" in deficiencies or k < 100:
        sop_bags = base_sop * 2
        schedule.append(FertilizerScheduleItem(
            day=45, fertilizer="SOP", quantity=f"{sop_bags:.1f} Bags",
            notes="Potassium for flowering and fruiting",
        ))
    else:
        sop_bags = base_sop
        schedule.append(FertilizerScheduleItem(
            day=60, fertilizer="SOP", quantity=f"{sop_bags:.1f} Bags",
            notes="Maintenance potassium dose",
        ))

    if ph < 5.5:
        schedule.append(FertilizerScheduleItem(
            day=0, fertilizer="Agricultural Lime", quantity=f"{2 * land_area:.1f} Bags",
            notes="Raise soil pH — apply 2 weeks before sowing",
        ))
    elif ph > 8.0:
        schedule.append(FertilizerScheduleItem(
            day=0, fertilizer="Gypsum", quantity=f"{1 * land_area:.1f} Bags",
            notes="Lower soil pH and improve structure",
        ))

    if "Organic matter" in deficiencies:
        schedule.append(FertilizerScheduleItem(
            day=-14, fertilizer="Farmyard Manure", quantity=f"{5 * land_area:.0f} Tons",
            notes="Apply 2 weeks before sowing — improves soil health",
        ))

    schedule.append(FertilizerScheduleItem(
        day=75, fertilizer="Zinc Sulphate", quantity=f"{0.5 * land_area:.1f} kg",
        notes="Micronutrient — foliar spray if deficiency signs appear",
    ))

    schedule.sort(key=lambda x: x.day)

    return {
        "deficiencies": deficiencies,
        "schedule": schedule,
        "total_urea_bags": round(urea_bags, 1),
        "total_dap_bags": round(dap_bags, 1),
        "total_sop_bags": round(sop_bags, 1),
    }
