from fastapi import FastAPI
from fastapi.responses import HTMLResponse, FileResponse
import yt_dlp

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
    opts = {'quiet': True, 'extract_flat': True, 'default_search': 'ytsearch8'}
    try:
        with yt_dlp.YoutubeDL(opts) as ydl:
            info = ydl.extract_info(query + " audio", download=False)
        results = []
        for entry in info.get('entries', []):
            if entry.get('id'):
                results.append({'title': entry.get('title'), 'id': entry.get('id')})
        return {'tracks': results}
    except Exception as e:
        return {'tracks': [], 'error': str(e)}

@app.get("/stream/{vid}")
def get_stream(vid: str):
    opts = {'quiet': True, 'format': 'bestaudio[ext=m4a]/bestaudio'}
    try:
        with yt_dlp.YoutubeDL(opts) as ydl:
            info = ydl.extract_info(f"https://youtube.com{vid}", download=False)
        return {'url': info.get('url')}
    except Exception as e:
        return {'error': str(e)}
