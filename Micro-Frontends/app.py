from pathlib import Path
from aiohttp import web
BASE = Path(__file__).resolve().parent
async def home(request):
    return web.FileResponse(BASE / "index.html", headers={"Cache-Control": "no-store"})

import asyncio
import sys
PORTS={"menu":8011,"course":8012,"notice":8013}
HEADERS={"Cache-Control":"no-store","Timing-Allow-Origin":"*","Access-Control-Allow-Origin":"*"}
def module_app(name):
    # Each component is served by its own HTTP application and port.
    app=web.Application()
    async def script(request):
        return web.FileResponse(BASE/"components"/(name+".js"),headers=HEADERS)
    app.router.add_get("/"+name+".js",script)
    return app
def shell_app():
    app=web.Application()
    app.router.add_get("/",home)
    for filename in ["shell.html","monolith.html","monolith.js"]:
        async def file(request,filename=filename):
            return web.FileResponse(BASE/filename,headers=HEADERS)
        app.router.add_get("/"+filename,file)
    return app
async def start():
    # Start four independent HTTP services for a convenient one-command demo.
    services=[(shell_app(),8003)]+[(module_app(name),port) for name,port in PORTS.items()]
    runners=[]
    for service,port in services:
        runner=web.AppRunner(service)
        await runner.setup()
        await web.TCPSite(runner,"127.0.0.1",port).start()
        runners.append(runner)
    print("Open http://127.0.0.1:8003 in Chrome",flush=True)
    try:
        await asyncio.Event().wait()
    finally:
        for runner in runners: await runner.cleanup()
if __name__=="__main__":
    if len(sys.argv)==2 and sys.argv[1] in PORTS:
        name=sys.argv[1]
        web.run_app(module_app(name),host="127.0.0.1",port=PORTS[name])
    elif len(sys.argv)==2 and sys.argv[1]=="shell":
        web.run_app(shell_app(),host="127.0.0.1",port=8003)
    else:
        try: asyncio.run(start())
        except KeyboardInterrupt: pass
