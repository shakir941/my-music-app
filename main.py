from fastapi import FastAPI
from fastapi.responses import HTMLResponse,FileResponse
import urllib.request
import urllib.parse
import json
import ssl

app = FastAPI()

@app.get("/", response_class=HTMLResponse)
def read_root():
    with open("index.html", "r", encoding="utf-8") as f:
        return f.read()
@app.get("/manifest.json")
def get_manifest():
    return FileResponse("manifest.json", media_type="application/manifest+json")

@app.get("/icon.svg")
def get_icon():
    return FileResponse("icon.svg", media_type="image/svg+xml")@app.get("/sw.js")
def get_sw():
    return FileResponse("sw.js", media_type="application/javascript")

@app.get("/icon.png")
def get_png():
    import base64
    png_b64 = "iVBORw0KGgoAAAANSUhEUgAAAMAAAADACAYAAABS3GwHAAAACXBIWXMAAAsTAAALEwEAmpwYAAAAWklEQVR4nO3BMQEAAADCoPVPbQ0PoAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAB4G8GAAAF30W6FAAAAAElFTkSuQmCC"
    return Response(content=base64.b64decode(png_b64), media_type="image/png")

 

@app.get("/search")
def search_music(query: str):
    q = urllib.parse.quote(query + " аудио")
    host = "rutube" + "." + "ru"
    url = f"https://{host}/api/search/video/?query={q}&limit=5"
    ctx = ssl._create_unverified_context()
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req, context=ctx, timeout=8) as res:
            data = json.loads(res.read().decode("utf-8"))
        results = []
        for item in data.get("results", []):
            vid = item.get("id")
            if vid:
                results.append({
                    "title": item.get("title"),
                    "id": vid
                })
        return {"tracks": results}
    except Exception as e:
        return {"tracks": [], "error": str(e)}
