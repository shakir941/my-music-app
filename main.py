from fastapi import FastAPI
from fastapi.responses import HTMLResponse, FileResponse
from ytmusicapi import YTMusic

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
