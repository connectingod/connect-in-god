"""Letra grande do sistema (26/12/2026): o Chrome do Android aumenta só as letras (até 1,3 vez no ajuste comum). Aumenta cada letra da tela e procura texto cortado, sobreposto ou fora
da tela. Fotos em grande-*.png. python3 letra_sis.py [1.3]"""
from base import *;import dados,sys
from leitor import VS,JS
AUD=open(AQUI+'/auditor.js').read();F=float(sys.argv[1]) if len(sys.argv)>1 else 1.3
AUM="""([s,k])=>{const b=s?document.querySelector(s):document.body,L=[...b.querySelectorAll('*')].filter(e=>!e.closest('svg'));const v=L.map(e=>[e,parseFloat(getComputedStyle(e).fontSize),getComputedStyle(e).lineHeight]);v.forEach(([e,f])=>{e.style.fontSize=(f*k)+'px'})}"""
FORA="""s=>{const o=[];const c=document.querySelector(s);if(!c)return o;c.querySelectorAll('button,a,.card,p,h2,h3,h4,b,small,span').forEach(e=>{if(e.closest('svg')||!e.offsetParent||e.closest('.sr'))return;const cs=getComputedStyle(e);if(/hidden|clip/.test(cs.overflowY)&&e.scrollHeight>e.clientHeight+6&&e.clientHeight>0&&(e.textContent||'').trim()&&cs.webkitLineClamp==='none')o.push(['cortado embaixo',(e.id?'#'+e.id:'')+'.'+String(e.className).slice(0,30),(e.textContent||'').trim().slice(0,40),e.scrollHeight+'>'+e.clientHeight]);
 if(e.tagName==='BUTTON'&&!/hidden|clip/.test(cs.overflow)){const r=e.getBoundingClientRect();for(const q of e.querySelectorAll('b,span,small')){if(q.closest('svg')||!q.offsetParent||q.closest('.sr')||getComputedStyle(q).position==='absolute')continue;const t=q.getBoundingClientRect();if(t.width&&(t.right>r.right+3||t.bottom>r.bottom+3)){o.push(['sai do botão',(e.id?'#'+e.id:'')+'.'+String(e.className).slice(0,30),(q.textContent||'').trim().slice(0,40)]);break}}}});return o}"""
async def main():
    async with async_playwright() as pw:
        nav=await navegador(pw);T=[]
        for w,h in((390,844),(360,740)):
            a=await celular(nav,'2026-12-26T16:00:00-03:00',dados.rico('2026-12-26',75,12),dados.semente(Banco(),'2026-12-26'),w=w,h=h,escala=1)
            async def ve(n,s):
                await a.js(AUM,[s,F]);await a.passa(250);R=[tuple(r[:3]) for r in await a.js(AUD,s) if r[0] not in('toque pequeno','letra pequena','botão ou campo sem nome') and r[1] not in('.sr','.on.ok','.on','#mf-gl')]+[tuple(r) for r in await a.js(FORA,s)]
                for r in dict.fromkeys(R):T.append((w,n)+r)
                if w==390:await a.foto('grande-'+n)
            for v in VS:
                try:await a.vai(v)
                except Exception:continue
                await a.passa(500);await a.limpa();await ve(v,'#v-'+v)
            await a.js(AUM,['body>.tabs',F]);await a.passa(200)
            for n,x,s in JS:
                await a.limpa();await a.x(x);await a.passa(900,2)
                if n=='versículo':await a.js("document.querySelector('#sh-text .vs').click()");await a.passa(400);s='#vsm'
                await ve(n.replace(' ','_'),s)
            await a.c.close()
        for t in dict.fromkeys(T):print(*t,sep=' | ')
        print(len(T),'achados com a letra',F,'vez maior');await nav.close()
if __name__=='__main__':asyncio.run(main())
