# Deployment Guide

## Frontend — Vercel (Free)

1. Push the repo to GitHub
2. Import the project in [Vercel](https://vercel.com)
3. Set root directory to `frontend`
4. Add environment variable:
   ```
   NEXT_PUBLIC_API_URL=https://your-backend.onrender.com/api/v1
   ```
5. Deploy

## Backend — Render (Free Tier)

1. Create a new **Web Service** on [Render](https://render.com)
2. Connect your GitHub repo
3. Settings:
   - **Root Directory:** `backend`
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `uvicorn app.main:app --host 0.0.0.0 --port $PORT`
   - **Environment:** Python 3.11+
4. Deploy

The `Procfile` in `backend/` is pre-configured for Render.

## Local Development

```bash
# Terminal 1 — Backend
cd backend
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000

# Terminal 2 — Frontend
cd frontend
npm install
npm run dev
```

## Environment Variables

### Frontend (`frontend/.env.local`)

| Variable | Default | Description |
|----------|---------|-------------|
| `NEXT_PUBLIC_API_URL` | `http://localhost:8000/api/v1` | Backend API base URL |

### Backend

No environment variables required for core functionality. All external APIs are free and keyless.

Optional (future):
- `SENTINEL_HUB_CLIENT_ID` — Real satellite imagery
- `SENTINEL_HUB_CLIENT_SECRET` — Real satellite imagery

## Production Checklist

- [ ] Set `NEXT_PUBLIC_API_URL` to production backend URL
- [ ] Verify CORS allows your Vercel domain (currently `*` for development)
- [ ] Test `/health` endpoint on backend
- [ ] Test full report generation end-to-end
- [ ] Verify mobile responsiveness (Lighthouse 90+)

## Docker (Optional)

```dockerfile
# backend/Dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

```bash
docker build -t agrigrow-api ./backend
docker run -p 8000:8000 agrigrow-api
```
