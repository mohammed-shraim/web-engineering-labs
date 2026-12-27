from pathlib import Path
from aiohttp import web
BASE = Path(__file__).resolve().parent
async def home(request):
    return web.FileResponse(BASE / "index.html", headers={"Cache-Control": "no-store"})

import asyncio
async def data(request):
    sample=int(request.query.get("id","1"))
    attempt=int(request.query.get("attempt","0"))
    # Six of the 20 first attempts fail. ID 18 fails on every retry.
    fail=(sample % 10 in (2,5,8) and attempt==0) or sample==18
    if fail:
        if sample % 10 == 8:
            await asyncio.sleep(0.8)
        return web.json_response({"error":"Simulated temporary failure"},status=503)
    return web.json_response({"id":sample,"message":f"Reading {sample}"})
app=web.Application()
app.router.add_get("/",home)
app.router.add_get("/api/data",data)
if __name__=="__main__":
    print("Open http://localhost:8002 in Chrome")
    web.run_app(app,host="127.0.0.1",port=8002)
