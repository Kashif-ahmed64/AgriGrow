#!/usr/bin/env python3
"""Download real HD crop photographs — Unsplash (free to use) + Wikimedia fallback."""
import os
import time
import json
import urllib.parse
import urllib.request

OUT = os.path.join(os.path.dirname(__file__), "..", "frontend", "public", "crops")
os.makedirs(OUT, exist_ok=True)

HEADERS = {"User-Agent": "Mozilla/5.0 (compatible; AgriGrow/1.0)"}

# Real agricultural photographs from Unsplash (free license)
UNSPLASH = {
    "wheat": "https://images.unsplash.com/photo-1574323347407-f5e1ad6d020b?w=800&q=85&auto=format&fit=crop",
    "cotton": "https://images.unsplash.com/photo-1625246333195-78d9c38ad449?w=800&q=85&auto=format&fit=crop",
    "rice": "https://images.unsplash.com/photo-1586201375761-83865001e31c?w=800&q=85&auto=format&fit=crop",
    "sugarcane": "https://images.unsplash.com/photo-1593113598332-cd288d649329?w=800&q=85&auto=format&fit=crop",
    "maize": "https://images.unsplash.com/photo-1551754655-cd27c959aa8a?w=800&q=85&auto=format&fit=crop",
    "mango": "https://images.unsplash.com/photo-1553279768-8650212710a3?w=800&q=85&auto=format&fit=crop",
    "potato": "https://images.unsplash.com/photo-1518977676601-b53f82aba655?w=800&q=85&auto=format&fit=crop",
    "sunflower": "https://images.unsplash.com/photo-1597848212624-e593b7702c86?w=800&q=85&auto=format&fit=crop",
    "chickpea": "https://images.unsplash.com/photo-1587132137058-96b2d2c8a0a5?w=800&q=85&auto=format&fit=crop",
    "onion": "https://images.unsplash.com/photo-1518977956812-ed9a930d5fca?w=800&q=85&auto=format&fit=crop",
    "tomato": "https://images.unsplash.com/photo-1546094097-3c4e8f7b8f8f?w=800&q=85&auto=format&fit=crop",
    "chili": "https://images.unsplash.com/photo-1563564621567-a8b0e3c2fb2d?w=800&q=85&auto=format&fit=crop",
    "banana": "https://images.unsplash.com/photo-1571771894821-ce9b6c11b08e?w=800&q=85&auto=format&fit=crop",
    "mustard": "https://images.unsplash.com/photo-1499006751211-0a1095091a82?w=800&q=85&auto=format&fit=crop",
    "lentil": "https://images.unsplash.com/photo-1586201375761-83865001e31c?w=800&q=85&auto=format&fit=crop",
}

WIKI_API = "https://commons.wikimedia.org/w/api.php"
WIKI_FILES = {
    "wheat": "Close-up_of_wheat.jpg",
    "cotton": "Cotton_by_Hrushikesh_Kulkarni.jpg",
    "rice": "Rice_grains_(IRRI).jpg",
    "tomato": "Tomato_je.jpg",
    "chili": "Red_chili_peppers.jpg",
    "banana": "Banana-Single.jpg",
}


def download(url: str) -> bytes | None:
    try:
        req = urllib.request.Request(url, headers=HEADERS)
        with urllib.request.urlopen(req, timeout=45) as resp:
            data = resp.read()
        if len(data) > 5000:
            return data
    except Exception:
        pass
    return None


def wiki_thumb(filename: str) -> str | None:
    params = urllib.parse.urlencode({
        "action": "query", "titles": f"File:{filename}",
        "prop": "imageinfo", "iiprop": "url", "iiurlwidth": "800", "format": "json",
    })
    try:
        req = urllib.request.Request(f"{WIKI_API}?{params}", headers=HEADERS)
        with urllib.request.urlopen(req, timeout=30) as resp:
            data = json.loads(resp.read())
        for page in data.get("query", {}).get("pages", {}).values():
            info = page.get("imageinfo", [{}])[0]
            return info.get("thumburl") or info.get("url")
    except Exception:
        return None


for crop_id in UNSPLASH:
    path = os.path.join(OUT, f"{crop_id}.jpg")
    data = download(UNSPLASH[crop_id])
    if not data and crop_id in WIKI_FILES:
        url = wiki_thumb(WIKI_FILES[crop_id])
        if url:
            time.sleep(1)
            data = download(url)
    if data:
        with open(path, "wb") as f:
            f.write(data)
        print(f"OK  {crop_id} ({len(data)//1024} KB)")
    else:
        print(f"FAIL {crop_id}")
    time.sleep(0.5)

print("Done.")
