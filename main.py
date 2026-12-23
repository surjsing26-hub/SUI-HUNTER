import argparse, json, threading, pathlib, secrets
from engine import audit, import_report, history, analyze, ROOT
from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt
from rich.text import Text
import time
console=Console()
def cli():
    while True:
        console.clear()
        for color in ['cyan','magenta','bright_green']:
            console.print(Text('▓▒░  S U I   H U N T E R  ░▒▓',style='bold '+color,justify='center')); time.sleep(.08)
        console.print(Panel('[cyan]V3.0 // INTELLIGENCE ENGINE[/cyan]\n[green]01[/green] Local lab audit    [green]02[/green] Import JSON\n[green]03[/green] Evidence vault      [green]04[/green] Local AI review\n[green]05[/green] Export reports      [green]00[/green] Exit',title='surjsing26-hub | github.com/surjsing26-hub',border_style='bright_green'))
        choice=Prompt.ask('sui@hunter')
        try:
            if choice=='00': return
            if choice=='01':
                url=Prompt.ask('Local lab URL'); consent=Prompt.ask('Authorized? type YES')=='YES'; result=audit(url,consent)
            elif choice=='02': result=import_report(json.loads(pathlib.Path(Prompt.ask('JSON file')).read_text()))
            elif choice=='03': result=history()
            elif choice=='04': result=analyze(history()[0]['report'])
            elif choice=='05':
                path=ROOT/'reports.json'; path.write_text(json.dumps(history(),indent=2)); result=str(path)
            else: continue
            console.print(Text(str(result)))
        except Exception as e: console.print(Text(str(e),style='red'))
        Prompt.ask('Press Enter',default='')
def web():
    import uvicorn
    from fastapi import FastAPI, Request, HTTPException
    from fastapi.responses import FileResponse
    app=FastAPI(docs_url=None,redoc_url=None,openapi_url=None)
    token=secrets.token_urlsafe(32)
    @app.middleware('http')
    async def guard(request,call_next):
        from starlette.responses import JSONResponse
        if request.headers.get('host')!='127.0.0.1:8080': return JSONResponse({'error':'Invalid host'},403)
        if request.method=='POST' and request.headers.get('x-sui-token')!=token: return JSONResponse({'error':'Invalid token'},403)
        return await call_next(request)
    @app.get('/')
    def home(): return FileResponse(ROOT/'static'/'index.html')
    @app.get('/api/state')
    def state(): return {'token':token,'reports':history()}
    @app.post('/api/action')
    def action(body:dict):
        try:
            mode=body.get('mode')
            if mode=='audit': return audit(body['url'],body.get('consent') is True)
            if mode=='import': return import_report(body['report'])
            if mode=='ai': return {'analysis':analyze(history()[0]['report'])}
            raise ValueError('Unknown action')
        except Exception as e: raise HTTPException(400,str(e))
    uvicorn.run(app,host='127.0.0.1',port=8080)
if __name__=='__main__':
    p=argparse.ArgumentParser(); p.add_argument('--web',action='store_true'); p.add_argument('--all',action='store_true'); p.add_argument('--cli',action='store_true'); a=p.parse_args()
    if a.all: threading.Thread(target=web,daemon=True).start(); cli()
    elif a.web: web()
    else: cli()
