import httpx


NOMINATIM_URL = "https://nominatim.openstreetmap.org/search"


async def geocode(district: str, province: str, country: str = "Pakistan") -> dict | None:
    query = f"{district}, {province}, {country}"
    params = {"q": query, "format": "json", "limit": 1}
    headers = {"User-Agent": "AgriGrow/1.0 (agricultural-platform)"}
    try:
        async with httpx.AsyncClient(timeout=10.0) as client:
            resp = await client.get(NOMINATIM_URL, params=params, headers=headers)
            if resp.status_code == 200:
                results = resp.json()
                if results:
                    return {
                        "lat": float(results[0]["lat"]),
                        "lon": float(results[0]["lon"]),
                        "display_name": results[0].get("display_name", query),
                    }
    except Exception:
        pass
    return None
