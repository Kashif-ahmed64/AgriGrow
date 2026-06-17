from app.data.crops import CROPS

DISEASE_DATA = {
    "rust": {
        "name": "Wheat Rust",
        "conditions": {"humidity_min": 70, "temp_min": 15, "temp_max": 25},
        "measures": ["Use resistant varieties", "Apply propiconazole fungicide", "Avoid dense planting"],
    },
    "smut": {
        "name": "Smut",
        "conditions": {"humidity_min": 60, "temp_min": 10, "temp_max": 20},
        "measures": ["Treat seeds with fungicide", "Use certified seeds", "Crop rotation"],
    },
    "bollworm": {
        "name": "Cotton Bollworm",
        "conditions": {"humidity_min": 50, "temp_min": 25, "temp_max": 35},
        "measures": ["Install pheromone traps", "Apply Bt cotton varieties", "Spray emamectin benzoate"],
    },
    "leaf_curl": {
        "name": "Cotton Leaf Curl Virus",
        "conditions": {"humidity_min": 40, "temp_min": 28, "temp_max": 38},
        "measures": ["Control whitefly vectors", "Remove infected plants", "Use resistant varieties"],
    },
    "blast": {
        "name": "Rice Blast",
        "conditions": {"humidity_min": 80, "temp_min": 20, "temp_max": 30},
        "measures": ["Avoid excess nitrogen", "Apply tricyclazole", "Maintain proper spacing"],
    },
    "late_blight": {
        "name": "Late Blight",
        "conditions": {"humidity_min": 85, "temp_min": 10, "temp_max": 25},
        "measures": ["Apply mancozeb preventively", "Ensure good drainage", "Remove infected foliage"],
    },
    "anthracnose": {
        "name": "Anthracnose",
        "conditions": {"humidity_min": 75, "temp_min": 24, "temp_max": 32},
        "measures": ["Prune for air circulation", "Apply copper fungicide", "Remove fallen leaves"],
    },
    "downy_mildew": {
        "name": "Downy Mildew",
        "conditions": {"humidity_min": 80, "temp_min": 15, "temp_max": 22},
        "measures": ["Improve drainage", "Apply metalaxyl", "Avoid overhead irrigation"],
    },
    "wilt": {
        "name": "Wilt",
        "conditions": {"humidity_min": 60, "temp_min": 25, "temp_max": 35},
        "measures": ["Use wilt-resistant varieties", "Soil solarization", "Crop rotation with cereals"],
    },
    "armyworm": {
        "name": "Fall Armyworm",
        "conditions": {"humidity_min": 50, "temp_min": 22, "temp_max": 32},
        "measures": ["Scout fields regularly", "Apply chlorantraniliprole", "Encourage natural predators"],
    },
    "early_blight": {
        "name": "Early Blight",
        "conditions": {"humidity_min": 70, "temp_min": 20, "temp_max": 30},
        "measures": ["Apply chlorothalonil", "Remove lower infected leaves", "Mulch around plants"],
    },
    "blight": {
        "name": "Bacterial Blight",
        "conditions": {"humidity_min": 75, "temp_min": 22, "temp_max": 32},
        "measures": ["Use disease-free seeds", "Apply copper bactericide", "Crop rotation"],
    },
    "pod_borer": {
        "name": "Pod Borer",
        "conditions": {"humidity_min": 50, "temp_min": 20, "temp_max": 35},
        "measures": ["Install pheromone traps", "Spray spinosad", "Harvest early if infestation severe"],
    },
    "purple_blotch": {
        "name": "Purple Blotch",
        "conditions": {"humidity_min": 80, "temp_min": 15, "temp_max": 28},
        "measures": ["Apply mancozeb", "Avoid overhead irrigation", "Ensure proper spacing"],
    },
    "thrips": {
        "name": "Thrips",
        "conditions": {"humidity_min": 40, "temp_min": 25, "temp_max": 35},
        "measures": ["Use blue sticky traps", "Apply imidacloprid", "Remove weed hosts"],
    },
}


def predict_diseases(
    crop_id: str,
    temp: float,
    humidity: float,
    growth_stage: str = "vegetative",
) -> list[dict]:
    crop = CROPS.get(crop_id)
    if not crop:
        return []

    results = []
    for disease_key in crop.get("diseases", []):
        info = DISEASE_DATA.get(disease_key)
        if not info:
            continue

        cond = info["conditions"]
        score = 30.0

        if cond["humidity_min"] <= humidity <= cond.get("humidity_max", 100):
            score += 25
        elif humidity > cond["humidity_min"]:
            score += 15

        if cond["temp_min"] <= temp <= cond["temp_max"]:
            score += 25
        else:
            score -= 10

        if growth_stage in ("flowering", "vegetative") and humidity > 75:
            score += 15

        score = max(0, min(100, score))

        if score >= 60:
            level = "High"
        elif score >= 35:
            level = "Medium"
        else:
            level = "Low"

        results.append({
            "disease": info["name"],
            "risk_score": round(score, 1),
            "risk_level": level,
            "preventive_measures": info["measures"],
        })

    results.sort(key=lambda x: x["risk_score"], reverse=True)
    return results


def detect_disease_from_image(filename: str, content: bytes | None = None) -> dict:
    """Detect disease from leaf image using color analysis or filename fallback."""
    from app.services.disease_image import detect_disease_from_bytes
    if content:
        return detect_disease_from_bytes(content, filename)

    name_lower = filename.lower()
    mappings = {
        "tomato": ("Tomato Early Blight", "tomato", "Apply chlorothalonil fungicide. Remove affected leaves."),
        "potato": ("Potato Late Blight", "potato", "Apply mancozeb. Improve drainage and air circulation."),
        "corn": ("Maize Gray Leaf Spot", "maize", "Apply strobilurin fungicide. Rotate crops."),
        "grape": ("Grape Black Rot", "grape", "Apply captan fungicide. Remove mummified berries."),
        "apple": ("Apple Scab", "apple", "Apply sulfur fungicide. Prune for air flow."),
        "pepper": ("Pepper Bacterial Spot", "pepper", "Apply copper-based bactericide. Use disease-free seeds."),
        "cotton": ("Cotton Leaf Curl", "cotton", "Control whitefly. Remove infected plants."),
        "wheat": ("Wheat Rust", "wheat", "Apply propiconazole. Use resistant varieties."),
        "rice": ("Rice Blast", "rice", "Apply tricyclazole. Avoid excess nitrogen."),
    }

    for key, (disease, crop, treatment) in mappings.items():
        if key in name_lower:
            return {
                "disease": disease,
                "confidence": 78.5,
                "crop": crop,
                "treatment": treatment,
                "preventive_measures": [
                    "Use certified disease-free seeds",
                    "Monitor fields weekly",
                    "Maintain proper plant spacing",
                ],
            }

    return {
        "disease": "Healthy / No disease detected",
        "confidence": 65.0,
        "crop": "unknown",
        "treatment": "Continue regular monitoring. No treatment needed at this time.",
        "preventive_measures": [
            "Maintain balanced fertilization",
            "Ensure adequate irrigation",
            "Scout for pests and diseases weekly",
        ],
    }
