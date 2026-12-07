from fastapi import FastAPI
from fastapi.responses import HTMLResponse, FileResponse
from ytmusicapi import YTMusic
import urllib.request
import urllib.parse
import json
import re
import ssl

app = FastAPI()
ytm = YTMusic()

@app.get("/", response_class=HTMLResponse)
def read_root():
    with open("index.html", "r", encoding="utf-8") as f:
        return f.read()

@app.get("/manifest.json")
def get_manifest():
    return FileResponse("manifest.json", media_type="application/manifest+json")

@app.get("/icon.svg")
def get_icon():
    return FileResponse("icon.svg", media_type="image/svg+xml")

@app.get("/sw.js")
def get_sw():
    return FileResponse("sw.js", media_type="application/javascript")
@app.get("/search")
def search_music(query: str):
    try:
        items = ytm.search(query, filter="songs", limit=15)
        results = []
        for item in items:
            vid = item.get("videoId")
            artists = ", ".join([a["name"] for a in item.get("artists", [])])
            title = item.get("title", "")
            if vid:
                results.append({"title": f"{artists} — {title}", "id": vid})
        return {"tracks": results}
    except Exception as e:
        return {"tracks": [], "error": str(e)}

@app.get("/mp3")
def get_mp3(q: str):
    query = urllib.parse.quote(q)
    ctx = ssl._create_unverified_context()
    headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}
    try:
        url = f"https://mp3party.net{query}"
        req = urllib.request.Request(url, headers=headers)
        html = urllib.request.urlopen(req, context=ctx, timeout=8).read().decode("utf-8", errors="ignore")
        links = re.findall(r'https://dl\.mp3party\.net/online/[^"\']+\.mp3', html)
        if links:
            return {"url": links[0]}
        return {"error": "MP3 не найден в каталоге"}
    except Exception as e:
        return {"error": str(e)}
