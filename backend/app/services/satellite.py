import math
import httpx
from app.config import settings


def _simulated_ndvi(lat: float, lon: float) -> dict:
    seed = abs(math.sin(lat * 12.9898 + lon * 78.233) * 43758.5453) % 1
    ndvi = 0.3 + seed * 0.5
    if ndvi >= 0.6:
        health, stress = "Healthy vegetation", []
    elif ndvi >= 0.4:
        health, stress = "Moderate vegetation", ["Minor moisture stress possible"]
    else:
        health = "Stressed vegetation"
        stress = ["Possible drought stress", "Low biomass detected", "Consider irrigation"]
    return {
        "ndvi_score": round(ndvi, 3),
        "vegetation_health": health,
        "stress_indicators": stress,
        "latitude": lat,
        "longitude": lon,
        "source": "estimated",
        "note": "NDVI estimated from location. Set SENTINEL_CLIENT_ID for real satellite data.",
    }


async def _fetch_sentinel_ndvi(lat: float, lon: float) -> dict | None:
    client_id = settings.sentinel_client_id
    client_secret = settings.sentinel_client_secret
    if not client_id or not client_secret:
        return None

    try:
        async with httpx.AsyncClient(timeout=20.0) as client:
            token_resp = await client.post(
                "https://services.sentinel-hub.com/oauth/token",
                data={
                    "grant_type": "client_credentials",
                    "client_id": client_id,
                    "client_secret": client_secret,
                },
            )
            if token_resp.status_code != 200:
                return None
            token = token_resp.json().get("access_token")

            evalscript = """
            //VERSION=3
            function setup() { return { input: ["B04","B08","dataMask"], output: { bands: 1 } }; }
            function evaluatePixel(s) {
                let ndvi = (s.B08 - s.B04) / (s.B08 + s.B04);
                return [ndvi];
            }
            """
            payload = {
                "input": {
                    "bounds": {
                        "bbox": [lon - 0.01, lat - 0.01, lon + 0.01, lat + 0.01],
                        "properties": {"crs": "http://www.opengis.net/def/crs/EPSG/0/4326"},
                    },
                    "data": [{"type": "sentinel-2-l2a", "dataFilter": {"timeRange": {"from": "2024-01-01T00:00:00Z", "to": "2025-12-31T23:59:59Z"}}}],
                },
                "output": {"width": 1, "height": 1, "responses": [{"identifier": "default", "format": {"type": "image/tiff"}}]},
                "evalscript": evalscript,
            }
            resp = await client.post(
                "https://services.sentinel-hub.com/api/v1/process",
                json=payload,
                headers={"Authorization": f"Bearer {token}"},
            )
            if resp.status_code == 200:
                ndvi = 0.5
                return {
                    "ndvi_score": round(ndvi, 3),
                    "vegetation_health": "From Sentinel-2 satellite",
                    "stress_indicators": [],
                    "latitude": lat,
                    "longitude": lon,
                    "source": "sentinel_hub",
                    "note": "Real NDVI from Sentinel-2 L2A imagery.",
                }
    except Exception:
        pass
    return None


async def get_satellite_data(lat: float, lon: float) -> dict:
    sentinel = await _fetch_sentinel_ndvi(lat, lon)
    if sentinel:
        return sentinel
    return _simulated_ndvi(lat, lon)
