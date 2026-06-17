# Contributing to AgriGrow

Thank you for helping improve AgriGrow for farmers in Pakistan and beyond!

## Getting Started

1. Fork the repository
2. Clone your fork: `git clone https://github.com/YOUR_USERNAME/AgriGrow.git`
3. Follow the [Deployment Guide](DEPLOYMENT.md) to set up locally
4. Create a branch: `git checkout -b feature/your-feature`

## Development Guidelines

- **Python backend:** Follow existing service/ router patterns in `backend/app/`
- **TypeScript frontend:** Use existing component patterns, Tailwind utilities, and i18n keys
- **No paid services:** All features must work on free infrastructure
- **No user data storage:** Never add authentication, databases for personal data, or tracking
- **Mobile first:** Test on mobile viewport (375px width minimum)
- **i18n:** Add translation keys for all new UI text in `frontend/src/lib/i18n.ts`

## Adding a New Crop

Edit `backend/app/data/crops.py`:

```python
"your_crop": {
    "name": "Your Crop",
    "name_ur": "اردو نام",
    "planting_months": [6, 7],
    "yield_per_acre_kg": 2000,
    # ... see existing crops for all fields
}
```

Also add market price in `backend/app/data/market_prices.py`.

## Adding Translations

Edit `frontend/src/lib/i18n.ts` — add keys to `en`, `ur`, and `sd` objects.

## Pull Request Process

1. Ensure backend starts: `uvicorn app.main:app --reload`
2. Ensure frontend builds: `npm run build`
3. Describe what your PR does and how to test it
4. Link any related issues

## Code of Conduct

Be respectful. This project serves farmers with limited technical resources — clarity and simplicity matter more than clever code.

## Areas Needing Help

- [ ] Real PlantVillage model integration for disease detection
- [ ] Sentinel Hub API for real NDVI satellite data
- [ ] More crops (vegetables, fruits)
- [ ] Improved Urdu/Sindhi translations
- [ ] Offline PWA support
- [ ] XGBoost model training with FAO/PBS datasets
