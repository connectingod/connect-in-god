"""Todos os personagens em 3D: abre cada um, espera ficar pronto, confere o texto e anota erros."""
from base import *;import sys,time as T
async def main():
    async with async_playwright() as pw:
        nav=await navegador(pw);src=open(RAIZ+'/index.html',encoding='utf-8').read();i=src.index('const PERS=[');K=re.findall(r"\['(\w+)','([^']+)','[mf]'\]",src[i:i+2600]);print(len(K),'personagens');ruim=[]
        for k,nome in K:
            c=await nav.new_context(viewport={'width':390,'height':844},device_scale_factor=1,color_scheme='light',locale='pt-BR',is_mobile=True,has_touch=True);p=await c.new_page();er=[];p.on('pageerror',lambda e:er.append(str(e)[:160]));p.on('console',lambda m:er.append(m.text[:160]) if m.type=='error' and 'net::' not in m.text else None)
            async def rota(r):
                u=r.request.url
                if u.endswith('/__w.html'):return await r.fulfill(content_type='text/html',body='<!doctype html><body style="margin:0"><script>window.CIG3D={tema:"light",verso:null,credito:"",pronto(){window.__pronto=1},falhou(x){window.__falhou=x},fecha(){}}</script><iframe style="border:0;width:390px;height:844px;display:block" src="personagens/ver.html?'+QS(k)+'"></iframe>')
                if 'fonts.googleapis' in u:return await r.fulfill(content_type='text/css',body=CSS)
                if 'localhost' in u or u.startswith(('data:','blob:')):return await r.continue_()
                await r.abort()
            await c.route('**/*',rota);t0=T.time();await p.goto('http://localhost:8131/__w.html',timeout=60000)
            for _ in range(80):
                if await p.evaluate("!!window.__pronto||!!window.__falhou"):break
                await p.wait_for_timeout(300)
            st=await p.evaluate("[!!window.__pronto,window.__falhou||'']");fr=p.frames[1];tx=await fr.evaluate("document.body.innerText.replace(/\\s+/g,' ').trim()");ok=st[0] and nome.split()[-1] in tx and not er and len(tx)>120 and 'undefined' not in tx
            for b in range(12):
                r=await fr.evaluate("i=>{const V=[...document.querySelectorAll('button')].filter(e=>e.getBoundingClientRect().width&&!/fech/i.test(e.id+e.getAttribute('aria-label')));if(!V[i])return null;V[i].click();return V[i].innerText}",b)
                if r is None:break
                await p.wait_for_timeout(120)
            if er or not ok:ruim.append((k,st,er[:2],tx[:120]))
            if k in('davi','ester','paulo'):await p.screenshot(path=f'{FORA}/pers-{k}.png',timeout=60000)
            await c.close()
        print('com problema:',ruim);await nav.close()
QS=lambda k:PAR.replace('%',k)
PAR=sys.argv[1] if len(sys.argv)>1 else 'id=%'
asyncio.run(main())
