from pathlib import Path
from aiohttp import web
BASE = Path(__file__).resolve().parent
async def home(request):
    return web.FileResponse(BASE / "index.html", headers={"Cache-Control": "no-store"})

import asyncio, json, time, uuid
runs={}
async def produce(run):
    for i in range(1,13):
        await asyncio.sleep(0.5)
        run.append({"id":i,"score":10+i,"sent":round(time.time()*1000)})
async def start(request):
    token=uuid.uuid4().hex
    runs[token]=[]
    asyncio.create_task(produce(runs[token]))
    return web.json_response({"token":token})
async def poll(request):
    run=runs[request.query["token"]]
    return web.json_response(run[-1] if run else None)
async def event_stream(request):
    run=runs[request.query["token"]]
    response=web.StreamResponse(headers={"Content-Type":"text/event-stream","Cache-Control":"no-cache"})
    await response.prepare(request)
    i=0
    try:
        while i<12:
            if i<len(run):
                await response.write(("data: "+json.dumps(run[i],separators=(",",":"))+"\n\n").encode())
                i+=1
            else: await asyncio.sleep(0.02)
    except ConnectionResetError: pass
    return response
async def socket(request):
    run=runs[request.query["token"]]
    ws=web.WebSocketResponse()
    await ws.prepare(request)
    i=0
    while i<12 and not ws.closed:
        if i<len(run):
            await ws.send_str(json.dumps(run[i],separators=(",",":")))
            i+=1
        else: await asyncio.sleep(0.02)
    await ws.close()
    return ws
app=web.Application()
app.router.add_get("/",home)
app.router.add_post("/start",start)
app.router.add_get("/poll",poll)
app.router.add_get("/events",event_stream)
app.router.add_get("/ws",socket)
if __name__=="__main__":
    print("Open http://localhost:8004 in Chrome")
    web.run_app(app,host="127.0.0.1",port=8004)
