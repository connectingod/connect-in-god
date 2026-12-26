"""Minha estante › Personalizar: tudo o que a pessoa toca funciona com toque de verdade, na posição da tela, e a janela aberta fica por cima.
Defeito de 26/12/2026: Arrumar objetos abria atrás de Meu escritório, e só aparecia ao fechar a de cima."""
from base import *;import dados,sys
TOPO="""id=>{const e=document.getElementById(id),r=e.getBoundingClientRect(),x=r.left+r.width/2;return e.classList.contains('on')&&[r.top+40,r.top+r.height/2,r.bottom-30].every(y=>e.contains(document.elementFromPoint(x,y)))}"""
ROLA="""e=>{const b=e.closest('#ep-b');if(!b)return e.scrollIntoView({block:'nearest',inline:'center'});const s=document.getElementById('ep-sh'),t=document.getElementById('ep-tb').getBoundingClientRect().bottom,f=document.getElementById('ep-ok').getBoundingClientRect().top,r=e.getBoundingClientRect();s.scrollTop+=r.top+r.height/2-(t+f)/2}"""
async def main():
    C=Conta()
    async with async_playwright() as pw:
        nav=await navegador(pw)
        for w,h,tema in((390,844,'light'),(320,568,'dark'),(820,1180,'light'),(1180,820,'dark')) if len(sys.argv)<2 else ((320,568,'dark'),):
            a=await celular(nav,'2027-06-15T15:00:00-03:00',dados.rico('2027-06-15',160,12),Banco(),w=w,h=h,tema=tema,escala=1);p=a.p;q=f'{w}x{h} {tema}: '
            async def toque(sel):
                e=p.locator(sel).first;await e.evaluate(ROLA);await p.wait_for_timeout(120);b=await e.bounding_box();x,y=b['x']+b['width']/2,b['y']+min(b['height']/2,60)
                ok=await p.evaluate('([s,x,y])=>{const e=document.elementFromPoint(x,y);return !!e&&!!e.closest(s)}',[sel,x,y]);await p.mouse.click(x,y);await p.wait_for_timeout(250);return ok or await p.evaluate('([s,x,y])=>{const e=document.elementFromPoint(x,y);return e?e.id+"."+e.className:""}',[sel,x,y])
            await a.x("estSet({ok:true});show('est');epAbre('d')");await p.wait_for_timeout(300)
            C.ok(q+'Meu escritório por cima',await p.evaluate(TOPO,'ep-sh'))
            ok=await toque('#ep-b .ea-ab');C.ok(q+'Arrumar objetos abre por cima',ok is True and await p.evaluate(TOPO,'ea-sh'))
            k=await p.evaluate("document.querySelector('#ea-l [data-eat]').dataset.eat");await toque('#ea-l [data-eat]');n=await p.evaluate("document.querySelectorAll('#ea-sp .ea-p').length");C.ok(q+'tocar no objeto mostra os lugares',n>0,[k,n])
            antes=await a.x("JSON.stringify(estCf())");await toque('#ea-sp .ea-p');C.ok(q+'tocar no lugar guarda',antes!=await a.x("JSON.stringify(estCf())"))
            await toque('#ea-x');C.ok(q+'fechar volta para Meu escritório',await p.evaluate(TOPO,'ep-sh'))
            for g in ('ep-o.ep-d',):
                L=await p.evaluate("[...document.querySelectorAll('#ep-b [data-epd]')].map(b=>[b.dataset.epd,b.classList.contains('lk')])");F=[]
                for k,tr in L:
                    m=await a.x("JSON.stringify(estCf().d)");t=await toque(f'#ep-b [data-epd="{k}"]')
                    if t is not True:F.append([k,t])
                    if tr:continue
                    if await p.evaluate("document.getElementById('ea-sh').classList.contains('on')"):
                        if not await p.evaluate(TOPO,'ea-sh') or await a.x('EA.k')!=k:F.append([k,'por baixo'])
                        await toque('#ea-x')
                    elif m==await a.x("JSON.stringify(estCf().d)") and not await p.evaluate("!!document.querySelector('#toast.on,.toast.on,#toast')"):F.append([k,'nada mudou'])
                C.ok(q+f'as {len(L)} decorações respondem ao toque',not F,F[:8])
            for ab,s in(('m','[data-epm]:not(.on)'),('p','[data-epp]:not(.on)')):
                await toque(f'#ep-tb [data-eptb="{ab}"]');m=await a.x("JSON.stringify(estCf())");await toque('#ep-b '+s);C.ok(q+f'aba {ab} muda',m!=await a.x("JSON.stringify(estCf())"))
            await toque('#ep-ok');C.ok(q+'Pronto fecha',not await p.evaluate("document.getElementById('ep-sh').classList.contains('on')"));C.ok(q+'sem erro',not a.erros,a.erros[:3]);await a.c.close()
        await nav.close()
    C.fim()
asyncio.run(main())
