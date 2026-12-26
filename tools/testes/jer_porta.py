"""Lugares da vista No chão de 3d/jerusalem.html: porta Formosa, Gólgota, as duas pedras do túmulo e Jesus nas cenas, aberta pelo app. Uso: jer_porta.py [blivre|kja] [light|dark] [largura]. Fotos em /tmp/t/jp-<tr>.png"""
from base import *;import dados,sys,io
from PIL import Image
async def main(tr='blivre',tema='light',w='390'):
    C=Conta();w=int(w)
    async with async_playwright() as pw:
        nav=await navegador(pw);D=dados.rico('2026-12-26',78,12);D['prof']['tr']=tr;a=await celular(nav,'2026-12-26T16:00:00-03:00',D,Banco(),w=w,tema=tema,escala=1);await a.p.clock.resume()
        F=[]
        async def abre(i):
            await a.x(f"openIl('{i}')");await a.p.wait_for_timeout(700);await a.js("document.getElementById('il-3b').click()")
            for _ in range(90):
                await a.p.wait_for_timeout(400)
                if await a.js("document.getElementById('il-3w').innerText===''&&!!document.querySelector('#il-3f iframe')"):break
            return [x for x in a.p.frames if '/3d/' in x.url][0]
        async def foto():F.append(Image.open(io.BytesIO(await a.p.screenshot(type='jpeg',quality=88,timeout=90000))))
        T="({h:document.querySelector('#info h2')?.textContent,q:document.querySelector('#info blockquote')?.textContent,c:document.querySelector('#info cite')?.textContent,r:document.querySelector('#info .rec')?.textContent,l:document.documentElement.scrollWidth>innerWidth+1})"
        f=await abre('crucificacao');await a.p.wait_for_timeout(6000);t=await f.evaluate(T);C.ok('crucificação abre no Gólgota, com o versículo','Gólgota' in (t['h'] or '') and bool(t['q']),t);await foto()
        await a.js("document.getElementById('il-3x').click()");await a.p.wait_for_timeout(500);await a.js("document.querySelectorAll('.sheet.on .x').forEach(b=>b.click())");await a.p.wait_for_timeout(500)
        f=await abre('porta-formosa');await a.p.wait_for_timeout(5000);t=await f.evaluate(T);C.ok('porta Formosa abre já na cena','Formos' in (t['h'] or '') and bool(t['q']),t);await foto()
        await f.evaluate("document.querySelector('[data-p=formosa]').click()");await a.p.wait_for_timeout(1500);t=await f.evaluate(T);C.ok('peça da porta','Formos' in (t['h'] or '') and bool(t['q']),t)
        vis=lambda i:f.evaluate("i=>{const b=document.getElementById(i);return !!b&&!b.hidden&&b.getClientRects().length>0}",i)
        C.ok('botões da cena e da pedra escondidos fora do lugar deles',not await vis('b-porta') and not await vis('b-pedra'))
        await f.evaluate("document.querySelector('[data-v=chao]').click()");await a.p.wait_for_timeout(800);ruim=[]
        for k in range(8):
            await f.evaluate("k=>{cob.value=k;cob.dispatchEvent(new Event('input',{bubbles:true}))}",k);await a.p.wait_for_timeout(3000);t=await f.evaluate(T);p,q=await vis('b-porta'),await vis('b-pedra')
            if p!=(k==7) or q!=(k==6) or not t['q'] or t['l'] or 'undefined' in str(t):ruim.append((k,p,q,t))
            if k in(0,1,4,5):await foto()
            if k==6:
                r0=t['r'];await foto();await f.evaluate("document.getElementById('b-pedra').click()");await a.p.wait_for_timeout(900);t=await f.evaluate(T);await foto()
                if t['r']==r0:ruim.append('texto da pedra não muda')
        C.ok('oito lugares, com os botões certos',not ruim,ruim);await foto();vs=[]
        await f.evaluate("document.getElementById('b-porta').click()")
        for _ in range(120):
            await a.p.wait_for_timeout(500);t=await f.evaluate(T)
            if t['h'] not in vs:vs.append(t['h'])
            if await vis('b-porta'):break
        await a.p.wait_for_timeout(600);await foto();C.ok('a cena passa pelos três momentos e termina',len(vs)==3 and await vis('b-porta'),vs)
        await f.evaluate("document.querySelector('[data-v=sem]').click()");await a.p.wait_for_timeout(1200);C.ok('sai do lugar e os botões somem',not await vis('b-porta') and not await vis('b-pedra'))
        C.ok('sem erro',not a.erros,a.erros[:4]);n=len(F);M=Image.new('RGB',(F[0].width*n,F[0].height))
        for i,x in enumerate(F):M.paste(x,(i*F[0].width,0))
        os.makedirs('/tmp/t',exist_ok=True);M.save(f'/tmp/t/jp-{tr}.png');C.fim() if hasattr(C,'fim') else print(C.__dict__);await nav.close()
import os
asyncio.run(main(*sys.argv[1:]))
