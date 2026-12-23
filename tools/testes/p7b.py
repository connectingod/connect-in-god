"""3D: abre cada página, toca em todos os botões e anota erros. Uso: p7b.py <0|1> (metade das páginas)"""
from base import *;import sys,time as T,glob
R_=RAIZ;PG=[('3d/'+os.path.basename(f),None) for f in sorted(glob.glob(R_+'/3d/*.html'))]
async def main(q,tema='light'):
    async with async_playwright() as pw:
        nav=await navegador(pw)
        for pg,_ in PG[int(q)::2]:
            t0=T.time();c=await nav.new_context(viewport={'width':390,'height':844},device_scale_factor=1,color_scheme=tema,locale='pt-BR',is_mobile=True,has_touch=True);p=await c.new_page();er=[];p.on('pageerror',lambda e:er.append('ERRO '+str(e)[:200]));p.on('console',lambda m:er.append(m.type+' '+m.text[:200]) if m.type in('error','warning') and 'GPU stall' not in m.text and 'net::' not in m.text and 'ReadPixels' not in m.text else None)
            async def rota(r):
                u=r.request.url
                if u.endswith('/__w.html'):return await r.fulfill(content_type='text/html',body='<!doctype html><body style="margin:0"><script>window.CIG3D={tema:"'+tema+'",versos:null,credito:"",pronto(){window.__pronto=performance.now()},falhou(x){window.__falhou=x},fecha(){window.__fechou=1}}</script><iframe id=q style="border:0;width:390px;height:844px;display:block" src="'+pg+'"></iframe>')
                if 'fonts.googleapis' in u:return await r.fulfill(content_type='text/css',body=CSS)
                if 'localhost' in u or u.startswith(('data:','blob:')):return await r.continue_()
                await r.abort()
            await c.route('**/*',rota)
            try:
                await p.goto('http://localhost:8131/__w.html',wait_until='load',timeout=60000);ok=False;fr=p.frames[1]
                for _ in range(120):
                    if await p.evaluate("!!window.__pronto||!!window.__falhou"):ok=True;break
                    await p.wait_for_timeout(500)
                st=await p.evaluate("[window.__pronto|0,window.__falhou||'']");n0=len(er);bt=0;sem=[]
                for i in range(70):
                    r=await fr.evaluate("""i=>{const V=[...document.querySelectorAll('button,[role=button]')].filter(e=>{const r=e.getBoundingClientRect();return r.width>0&&r.height>0&&!e.disabled});const ja=window.__ja||(window.__ja=new Set());const e=V.find(e=>!ja.has(e)&&!/fech|voltar ao app|^x$/i.test((e.id||'')+' '+(e.getAttribute('aria-label')||'')));if(!e)return null;ja.add(e);const t=(e.getAttribute('aria-label')||e.innerText||e.id).trim().slice(0,30);e.click();return t}""",i)
                    if r is None:break
                    bt+=1;await p.wait_for_timeout(260)
                    if len(er)>n0:sem.append((r,er[n0:][:2]));n0=len(er)
                fx=await fr.evaluate("[document.documentElement.scrollWidth>innerWidth+1,[...document.querySelectorAll('button,h1,h2,p,span,b')].filter(e=>{const r=e.getBoundingClientRect(),s=getComputedStyle(e);return r.width&&s.visibility!=='hidden'&&(r.right>innerWidth+2||r.left<-2)&&!e.closest('[style*=overflow],.rol,.pcs,nav')}).slice(0,4).map(e=>(e.id||e.className)+':'+e.innerText.slice(0,20))]")
                await p.screenshot(path=FORA+'/d3-'+os.path.basename(pg)[:-5]+'-'+tema+'.png',timeout=60000)
                print(pg,'pronto' if ok and not st[1] else 'NAO ABRIU',st,'botões',bt,'erros',er[:3] if er else 0,sem[:2],fx if fx[0] or fx[1] else '',round(T.time()-t0),'s',flush=True)
            except Exception as e:print(pg,'FALHOU',str(e)[:250],er[:3],flush=True)
            await c.close()
        await nav.close()
asyncio.run(main(*sys.argv[1:]))
