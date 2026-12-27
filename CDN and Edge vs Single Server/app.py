from pathlib import Path
from aiohttp import web
BASE = Path(__file__).resolve().parent
async def home(request):
    return web.FileResponse(BASE / "index.html", headers={"Cache-Control": "no-store"})

async def asset(request):
    return web.FileResponse(BASE / "lodash.min.js", headers={"Cache-Control": "no-store", "Timing-Allow-Origin": "*"})
app = web.Application()
app.router.add_get("/", home)
app.router.add_get("/lodash.min.js", asset)
if __name__ == "__main__":
    print("Open http://localhost:8001 in Chrome")
    web.run_app(app, host="127.0.0.1", port=8001)
