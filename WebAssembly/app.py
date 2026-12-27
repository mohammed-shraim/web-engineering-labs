from pathlib import Path
from aiohttp import web
BASE = Path(__file__).resolve().parent
async def home(request):
    return web.FileResponse(BASE / "index.html", headers={"Cache-Control": "no-store"})

async def wasm(request):
    return web.FileResponse(BASE/"grayscale.wasm",headers={"Content-Type":"application/wasm","Cache-Control":"no-store"})
app=web.Application()
app.router.add_get("/",home)
app.router.add_get("/grayscale.wasm",wasm)
if __name__=="__main__":
    print("Open http://localhost:8005 in Chrome")
    web.run_app(app,host="127.0.0.1",port=8005)
