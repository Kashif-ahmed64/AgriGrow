"""Current market prices for Pakistan crops (PKR per kg)."""

MARKET_PRICES = {
    "wheat": {"price": 55, "trend": "stable", "unit": "kg"},
    "cotton": {"price": 180, "trend": "rising", "unit": "kg"},
    "rice": {"price": 90, "trend": "stable", "unit": "kg"},
    "sugarcane": {"price": 4.5, "trend": "stable", "unit": "kg"},
    "maize": {"price": 45, "trend": "falling", "unit": "kg"},
    "mango": {"price": 80, "trend": "seasonal", "unit": "kg"},
    "potato": {"price": 35, "trend": "falling", "unit": "kg"},
    "sunflower": {"price": 120, "trend": "rising", "unit": "kg"},
    "chickpea": {"price": 150, "trend": "stable", "unit": "kg"},
    "onion": {"price": 40, "trend": "stable", "unit": "kg"},
    "tomato": {"price": 30, "trend": "seasonal", "unit": "kg"},
    "chili": {"price": 200, "trend": "rising", "unit": "kg"},
    "banana": {"price": 50, "trend": "stable", "unit": "kg"},
    "mustard": {"price": 180, "trend": "stable", "unit": "kg"},
    "lentil": {"price": 220, "trend": "rising", "unit": "kg"},
}

HISTORICAL_PRICES = {
    "wheat": [48, 50, 52, 55, 55],
    "cotton": [150, 160, 170, 175, 180],
    "rice": [80, 82, 85, 88, 90],
    "sugarcane": [3.8, 4.0, 4.2, 4.3, 4.5],
    "maize": [50, 48, 47, 46, 45],
    "mango": [60, 70, 75, 80, 80],
    "potato": [45, 42, 38, 36, 35],
    "sunflower": [100, 105, 110, 115, 120],
    "chickpea": [130, 135, 140, 145, 150],
    "onion": [35, 38, 40, 42, 40],
    "tomato": [25, 28, 35, 40, 30],
    "chili": [160, 170, 185, 195, 200],
    "banana": [45, 48, 50, 52, 50],
    "mustard": [165, 170, 175, 178, 180],
    "lentil": [190, 200, 210, 215, 220],
}

MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
