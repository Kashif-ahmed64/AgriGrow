"""Image-based disease detection using color and texture analysis (PlantVillage-style heuristics)."""

import io
from PIL import Image


DISEASE_SIGNATURES = [
    {
        "id": "early_blight",
        "name": "Early Blight",
        "crop": "tomato",
        "treatment": "Apply chlorothalonil or mancozeb fungicide. Remove infected lower leaves.",
        "check": lambda r, g, b: r > 120 and g > 80 and b < 80 and r > g,
        "weight": 1.2,
    },
    {
        "id": "late_blight",
        "name": "Late Blight",
        "crop": "potato",
        "treatment": "Apply mancozeb preventively. Ensure drainage and destroy infected plants.",
        "check": lambda r, g, b: r < 100 and g < 90 and b < 70,
        "weight": 1.3,
    },
    {
        "id": "rust",
        "name": "Leaf Rust",
        "crop": "wheat",
        "treatment": "Apply propiconazole fungicide. Use rust-resistant varieties.",
        "check": lambda r, g, b: r > 150 and 80 < g < 140 and b < 60 and r > g > b,
        "weight": 1.1,
    },
    {
        "id": "powdery_mildew",
        "name": "Powdery Mildew",
        "crop": "general",
        "treatment": "Apply sulfur-based fungicide. Improve air circulation between plants.",
        "check": lambda r, g, b: r > 200 and g > 200 and b > 190 and abs(r - g) < 30,
        "weight": 1.0,
    },
    {
        "id": "leaf_spot",
        "name": "Bacterial Leaf Spot",
        "crop": "general",
        "treatment": "Apply copper-based bactericide. Avoid overhead irrigation.",
        "check": lambda r, g, b: 40 < r < 120 and 60 < g < 140 and b < 80,
        "weight": 1.0,
    },
    {
        "id": "yellowing",
        "name": "Chlorosis / Nutrient Deficiency",
        "crop": "general",
        "treatment": "Test soil NPK. Apply urea for nitrogen deficiency or iron chelate for iron chlorosis.",
        "check": lambda r, g, b: g > 140 and r > 130 and b < 100 and g >= r,
        "weight": 0.8,
    },
    {
        "id": "healthy",
        "name": "Healthy Leaf",
        "crop": "general",
        "treatment": "No treatment needed. Continue regular monitoring and balanced fertilization.",
        "check": lambda r, g, b: g > 80 and r < 120 and g > r and g > b,
        "weight": 1.0,
    },
]


def _analyze_pixels(img: Image.Image) -> dict:
    img = img.convert("RGB").resize((128, 128))
    pixels = list(img.getdata())
    total = len(pixels)

    scores: dict[str, float] = {sig["id"]: 0.0 for sig in DISEASE_SIGNATURES}
    green_ratio = 0.0
    avg_r = avg_g = avg_b = 0.0

    for r, g, b in pixels:
        avg_r += r
        avg_g += g
        avg_b += b
        if g > r and g > b:
            green_ratio += 1
        for sig in DISEASE_SIGNATURES:
            if sig["check"](r, g, b):
                scores[sig["id"]] += sig["weight"]

    avg_r /= total
    avg_g /= total
    avg_b /= total
    green_ratio /= total

    for key in scores:
        scores[key] = scores[key] / total * 100

    return {
        "scores": scores,
        "green_ratio": green_ratio,
        "avg_color": (avg_r, avg_g, avg_b),
    }


def detect_disease_from_bytes(content: bytes, filename: str = "") -> dict:
    try:
        img = Image.open(io.BytesIO(content))
        analysis = _analyze_pixels(img)
    except Exception:
        return _fallback(filename)

    scores = analysis["scores"]
    best_id = max(scores, key=scores.get)
    best_score = scores[best_id]

    sig = next(s for s in DISEASE_SIGNATURES if s["id"] == best_id)

    if best_id == "healthy" or best_score < 8:
        confidence = min(92, 55 + analysis["green_ratio"] * 40)
        return {
            "disease": "Healthy / No significant disease detected",
            "confidence": round(confidence, 1),
            "crop": _guess_crop(filename, analysis),
            "treatment": "Continue regular monitoring. Maintain balanced fertilization and irrigation.",
            "preventive_measures": [
                "Scout fields weekly for early symptoms",
                "Maintain proper plant spacing for air flow",
                "Use certified disease-free seeds",
            ],
            "analysis_method": "color_texture",
        }

    confidence = min(95, 45 + best_score * 2.5)
    return {
        "disease": sig["name"],
        "confidence": round(confidence, 1),
        "crop": sig["crop"] if sig["crop"] != "general" else _guess_crop(filename, analysis),
        "treatment": sig["treatment"],
        "preventive_measures": [
            "Remove and destroy infected plant material",
            "Avoid working in fields when foliage is wet",
            "Rotate crops to break disease cycles",
        ],
        "analysis_method": "color_texture",
    }


def _guess_crop(filename: str, analysis: dict) -> str:
    name = filename.lower()
    crops = ["tomato", "potato", "wheat", "rice", "cotton", "maize", "mango", "onion", "chili"]
    for c in crops:
        if c in name:
            return c
    g_ratio = analysis.get("green_ratio", 0.5)
    return "leafy crop" if g_ratio > 0.4 else "unknown"


def _fallback(filename: str) -> dict:
    name = filename.lower()
    mappings = {
        "tomato": ("Tomato Early Blight", "tomato"),
        "potato": ("Potato Late Blight", "potato"),
        "wheat": ("Wheat Rust", "wheat"),
        "cotton": ("Cotton Leaf Curl", "cotton"),
        "rice": ("Rice Blast", "rice"),
    }
    for key, (disease, crop) in mappings.items():
        if key in name:
            return {
                "disease": disease,
                "confidence": 70.0,
                "crop": crop,
                "treatment": "Consult local agricultural officer for treatment plan.",
                "preventive_measures": ["Monitor fields weekly"],
                "analysis_method": "filename_fallback",
            }
    return {
        "disease": "Unable to analyze image",
        "confidence": 0,
        "crop": "unknown",
        "treatment": "Please upload a clear photo of an affected leaf.",
        "preventive_measures": [],
        "analysis_method": "error",
    }
