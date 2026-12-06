from fastapi import FastAPI
from fastapi.responses import HTMLResponse, FileResponse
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
    return FileResponse("icon.svg", media_type="image/svg+xml")

@app.get("/sw.js")
def get_sw():
    return FileResponse("sw.js", media_type="application/javascript")
@app.get("/search")
def search_music(query: str):
    q = urllib.parse.quote(query)
    host = "discoveryprovider" + "." + "audius" + "." + "co"
    url = f"https://{host}/v1/tracks/search?query={q}&app_name=my_music_app"
    ctx = ssl._create_unverified_context()
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req, context=ctx, timeout=8) as res:
            data = json.loads(res.read().decode("utf-8"))
        results = []
        for item in data.get("data", [])[:12]:
            tid = item.get("id")
            user = item.get("user", {}).get("name", "")
            if tid:
                results.append({
                    "title": f"{user} — {item.get('title', '')}",
                    "id": tid
                })
        return {"tracks": results}
    except Exception as e:
        return {"tracks": [], "error": str(e)}

@app.get("/stream/{tid}")
def get_stream(tid: str):
    host = "discoveryprovider" + "." + "audius" + "." + "co"
    return {"url": f"https://{host}/v1/tracks/{tid}/stream?app_name=my_music_app"}
