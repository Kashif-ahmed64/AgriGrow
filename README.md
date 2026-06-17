# AgriGrow

**AI-Powered Crop Intelligence Platform for Pakistan**

AgriGrow is a free, open-source, mobile-responsive web platform that helps farmers determine the most profitable and suitable crops to grow based on location, soil, weather, water availability, and budget.

- No signup · No login · No subscriptions · No personal data stored · No payment gateway

## Features

| # | Feature | Status |
|---|---------|--------|
| 1 | Crop Recommendation Engine | ✅ Rule-based scoring |
| 2 | Soil Intelligence (SoilGrids API) | ✅ Auto-detect + manual input |
| 3 | Weather Intelligence (Open-Meteo) | ✅ Live forecasts |
| 4 | Crop Lifecycle Risk Analysis | ✅ Stage-by-stage |
| 5 | Profit Estimator | ✅ Full cost breakdown + ROI |
| 6 | Fertilizer Recommendations | ✅ Scheduled plan |
| 7 | Disease Prediction | ✅ Weather-based risk |
| 8 | Disease Detection (Images) | ✅ Upload + analysis |
| 9 | Smart Crop Calendar | ✅ Sowing to harvest |
| 10 | AI Farm Assistant | ✅ Rule-based chat |
| 11 | Market Price Dashboard | ✅ Charts + trends |
| 12 | Satellite Monitoring (NDVI) | ✅ Location-based estimate |

## Tech Stack

- **Frontend:** Next.js 15, React, TypeScript, Tailwind CSS, Recharts
- **Backend:** FastAPI, Python 3.11+
- **APIs:** Open-Meteo, SoilGrids, Nominatim (all free, no API keys)
- **Deployment:** Vercel (frontend) + Render (backend)

## What's New in v1.1

- **15 crops** including Tomato, Chili, Banana, Mustard, Lentil
- **Image-based disease detection** using leaf color analysis (Pillow)
- **Crop calendar page** with sowing, irrigation, and fertilizer schedule
- **Satellite NDVI monitoring** in reports (Sentinel Hub optional)
- **PWA support** — install on mobile home screen
- **Deployment ready** — Vercel + Render configs included

## Quick Start

### Backend

```bash
cd backend
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```

API docs: http://localhost:8000/docs

### Frontend

```bash
cd frontend
npm install
npm run dev
```

App: http://localhost:3000

## Project Structure

```
AgriGrow/
├── backend/
│   ├── app/
│   │   ├── main.py              # FastAPI entry point
│   │   ├── data/                # Crop DB, locations, prices
│   │   ├── models/              # Pydantic schemas
│   │   ├── routers/             # API routes
│   │   └── services/            # Business logic
│   └── requirements.txt
├── frontend/
│   └── src/
│       ├── app/                 # Next.js pages
│       ├── components/          # UI components
│       └── lib/                 # API client, i18n, utils
├── docs/
│   ├── API.md
│   ├── DEPLOYMENT.md
│   └── CONTRIBUTING.md
└── LICENSE                      # MIT
```

## User Workflow

1. Select Location (province + district)
2. Enter Land Area (acres)
3. Enter Soil Values (or auto-detect)
4. Select Water Source
5. Select Planting Month
6. Generate Report
7. View Recommendations

## Languages

- English
- Urdu (اردو)
- Sindhi (سنڌي)

## License

MIT License — see [LICENSE](LICENSE)

## Contributing

See [docs/CONTRIBUTING.md](docs/CONTRIBUTING.md)

## Deployment

See [docs/DEPLOYMENT.md](docs/DEPLOYMENT.md)
