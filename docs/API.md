# AgriGrow API Documentation

Base URL: `http://localhost:8000/api/v1`

Interactive docs: `/docs` (Swagger) · `/redoc` (ReDoc)

## Endpoints

### Locations & Reference Data

| Method | Path | Description |
|--------|------|-------------|
| GET | `/locations` | Pakistan provinces and districts |
| GET | `/crops` | Available crops list |
| GET | `/water-sources` | Irrigation method options |
| GET | `/geocode?district=&province=` | Geocode a district |

### Core Analysis

| Method | Path | Description |
|--------|------|-------------|
| POST | `/report` | **Full farm report** (all features combined) |
| POST | `/recommendations` | Top 5 crop recommendations |
| POST | `/soil/analyze` | Soil fertility analysis |
| GET | `/weather/{lat}/{lon}` | Weather forecast + analysis |

### Individual Features

| Method | Path | Description |
|--------|------|-------------|
| GET | `/profit/{crop_id}/{acres}` | Profit estimate for a crop |
| POST | `/fertilizer?crop_id=&acres=` | Fertilizer schedule |
| GET | `/risk/{crop_id}?lat=&lon=&planting_month=` | Lifecycle risk analysis |
| GET | `/disease/{crop_id}?temp=&humidity=` | Disease risk prediction |
| POST | `/disease/detect` | Upload leaf image for detection |
| GET | `/calendar/{crop_id}?planting_month=` | Crop calendar |
| GET | `/market-prices` | Current crop prices |
| GET | `/satellite/{lat}/{lon}` | NDVI / vegetation health |
| POST | `/assistant` | Farm assistant chat |

## POST /report — Full Report

**Request body:**

```json
{
  "location": {
    "country": "Pakistan",
    "province": "punjab",
    "district": "Lahore"
  },
  "land_area_acres": 5,
  "soil": {
    "nitrogen": 280,
    "phosphorus": 18,
    "potassium": 150,
    "ph": 7.0
  },
  "water_source": "canal",
  "planting_month": 10
}
```

Leave soil fields empty/null to auto-fetch from SoilGrids API.

**Response includes:** recommendations, soil analysis, weather, risk analysis, profit estimates, fertilizer plan, disease risks, market prices.

## POST /assistant

```json
{
  "message": "Can I grow cotton in Sukkur?"
}
```

## POST /disease/detect

Multipart form upload with `file` field (leaf image).

## External APIs Used

| API | Purpose | Auth |
|-----|---------|------|
| Open-Meteo | Weather forecast + historical | None |
| SoilGrids (ISRIC) | Soil properties | None |
| Nominatim (OSM) | Geocoding | User-Agent header |

## Error Codes

| Code | Meaning |
|------|---------|
| 404 | Unknown crop ID |
| 422 | Validation error (invalid input) |
| 500 | External API failure (graceful fallback) |
