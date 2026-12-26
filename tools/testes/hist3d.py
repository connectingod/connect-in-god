"""Ilustrações em 3D que contam uma história (3d/historia.js), dentro do app: barra, história tocando sozinha, textos e versículos nas duas traduções.
Uso: hist3d.py [ids separados por vírgula] [blivre|kja] [light|dark] [largura]. As fotos ficam em /tmp/t/h3-<id>-<tr>.png"""
from base import *;import dados,sys,io
from PIL import Image
async def main(ids='sonhos-farao,travessia-mar,jerico',tr='blivre',tema='light',w='390',so=''):
    C=Conta();w=int(w)
    async with async_playwright() as pw:
        nav=await navegador(pw);D=dados.rico('2026-12-26',78,12);D['prof']['tr']=tr;a=await celular(nav,'2026-12-26T16:00:00-03:00',D,Banco(),w=w,tema=tema,escala=1);av=[];a.p.on('console',lambda m:av.append(m.text[:200]) if m.type in('warning','error') and not any(k in m.text for k in('GPU stall','net::','ReadPixels','ERR_')) else None);await a.p.clock.resume()
        for i in ids.split(','):
            await a.x(f"openIl('{i}')");await a.p.wait_for_timeout(700);await a.js("document.getElementById('il-3b').click()")
            for _ in range(90):
                await a.p.wait_for_timeout(400)
                if await a.js("document.getElementById('il-3w').innerText===''&&!!document.querySelector('#il-3f iframe')"):break
            f=[x for x in a.p.frames if '/3d/' in x.url][0];F=[]
            async def foto():F.append(Image.open(io.BytesIO(await a.p.screenshot(type='jpeg',quality=88,timeout=90000))))
            nome=await f.evaluate("document.querySelector('.vis').innerText");ruim=[]
            # cada modo, cada ponto da barra: o título muda junto
            for m in [] if so else await f.evaluate("[...document.querySelectorAll('[data-v]')].map(b=>b.dataset.v)"):
                await f.evaluate("m=>document.querySelector(`[data-v=\"${m}\"]`).click()",m);await a.p.wait_for_timeout(900);n=int(await f.evaluate("+cob.max"));vs=set()
                for k in list(range(n+1))+[0]:
                    await f.evaluate("k=>{cob.value=k;cob.dispatchEvent(new Event('input',{bubbles:true}));cob.dispatchEvent(new Event('change',{bubbles:true}))}",k);await a.p.wait_for_timeout(350);t=await f.evaluate("[document.querySelector('#info h2').textContent,document.querySelector('#info .rec').textContent,document.getElementById('cob-t').textContent]");vs.add(t[0])
                    if not t[1] or 'undefined' in ' '.join(t):ruim.append((m,k,t))
                if len(vs)<min(3,n+1):ruim.append((m,'título não muda',list(vs)))
            C.ok(f'{i} {tr}: barra e textos',not ruim,ruim[:4])
            # peças: versículo, texto e nada saindo da tela
            ruim=[]
            for p in [] if so else await f.evaluate("[...document.querySelectorAll('#pecas [data-p]')].map(b=>b.dataset.p)"):
                await f.evaluate("p=>document.querySelector(`#pecas [data-p=\"${p}\"]`).click()",p);await a.p.wait_for_timeout(160)
                t=await f.evaluate("({q:document.querySelector('#info blockquote')?.textContent,c:document.querySelector('#info cite')?.textContent,x:document.getElementById('info').innerText,l:document.documentElement.scrollWidth>innerWidth+1})")
                if (t['c'] and not (t['q'] or '').strip()) or 'undefined' in t['x'] or t['l'] or (t['c'] and (tr=='kja')!=('King James' in t['c'] or 'KJA' in t['c'])):ruim.append((p,t))
            C.ok(f'{i} {tr}: peças e versículos',not ruim,ruim[:3])
            # história sozinha
            await f.evaluate("document.querySelector('[data-v=hist],[data-v]').click()");await a.p.wait_for_timeout(600);await f.evaluate("document.getElementById('b-hist').click()");q0=time.time();fim=False
            # sem placa de vídeo cada quadro leva 0,2 s e a história não termina: entre as fotos, a página anda sem desenhar
            await f.evaluate("window.__r=B3.ren.render.bind(B3.ren);0")
            for k in range(60):
                await f.evaluate("B3.ren.render=window.__r;0");await a.p.wait_for_timeout(450);await foto();await f.evaluate("B3.ren.render=()=>{};0");await a.p.wait_for_timeout(1700)
                if await f.evaluate("document.getElementById('b-hist').getAttribute('aria-pressed')")=='false':fim=True;await f.evaluate("B3.ren.render=window.__r;B3.pede(3)");await a.p.wait_for_timeout(700);await foto();break
            C.ok(f'{i} {tr}: a história chega ao fim',fim and int(await f.evaluate("+cob.value"))==int(await f.evaluate("+cob.max")),round(time.time()-q0))
            print('   durou',round(time.time()-q0),'s')
            n=7;L=(len(F)+n-1)//n;M=Image.new('RGB',(w*n,F[0].height*L));[M.paste(x,((j%n)*w,(j//n)*x.height)) for j,x in enumerate(F)];M=M.resize((M.width*7//10,M.height*7//10));M.save(f'{FORA}/h3-{i}-{tr}.png')
            await a.js("document.getElementById('il-3x').click()");await a.p.wait_for_timeout(300);await a.js("document.querySelectorAll('.sheet.on .x').forEach(b=>b.click())")
        C.ok('sem erro',not a.erros and not av,(a.erros[:3],list(dict.fromkeys(av))[:4]));await nav.close()
    C.fim()
if __name__=="__main__":asyncio.run(main(*sys.argv[1:]))
