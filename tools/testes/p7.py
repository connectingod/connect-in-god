"""Bíblia: 90 ilustrações nas duas traduções, pesquisa, leitura livre, grifos."""
from base import *;import dados
from p5 import poe,cl,toast
MEDE="""()=>{const R=[],s=document.querySelector('#il-sh.on svg.ilsvg,#il-sh.on #il-amp svg');if(!s)return [['sem desenho']];const vb=s.viewBox.baseVal,m=s.getScreenCTM();const L=[...s.querySelectorAll('text')].map(t=>{const r=t.getBoundingClientRect();return {t:t.textContent.trim(),r}}).filter(x=>x.t);const S=s.getBoundingClientRect();for(const x of L)if(x.r.left<S.left-1||x.r.right>S.right+1||x.r.top<S.top-2||x.r.bottom>S.bottom+3)R.push(['texto fora do desenho',x.t.slice(0,40)]);
 for(let i=0;i<L.length;i++)for(let j=i+1;j<L.length;j++){const a=L[i].r,b=L[j].r,w=Math.min(a.right,b.right)-Math.max(a.left,b.left),h=Math.min(a.bottom,b.bottom)-Math.max(a.top,b.top);if(w>3&&h>4&&L[i].t!==L[j].t)R.push(['textos sobrepostos',L[i].t.slice(0,28),L[j].t.slice(0,28),Math.round(w)+'x'+Math.round(h)])}
 const b=document.getElementById('il-sh');if(b.scrollWidth>b.clientWidth+1)R.push(['rola para o lado']);if(/undefined|NaN|\\[object/.test(b.innerText))R.push(['texto estranho']);if(!document.querySelector('#il-sh blockquote,#il-sh .il-v,#il-sh p'))R.push(['sem versículo']);return R}"""
async def main():
    C=Conta()
    async with async_playwright() as pw:
        nav=await navegador(pw)
        for tr in('blivre','kja'):
            for w,tema in((390,'light'),(320,'dark')):
                D=dados.rico();D['prof']['tr']=tr;a=await celular(nav,'2026-12-23T16:00:00-03:00',D,Banco(),w=w,tema=tema,escala=1);ids=await a.x('ILUS.map(x=>x.id)');await a.vai('ilus');R=[]
                for i in ids:
                    await a.x(f"openIl('{i}')");await a.passa(250)
                    if tr=='kja':await a.passa(250)
                    for m in await a.js(MEDE):R.append([i]+m)
                C.ok(f'90 ilustrações {tr} {w}px {tema}',not R and not a.erros,[len(R),R[:14],a.erros[:3]])
                for r in R[:25]:print('     ',r)
                if w==390 and tr=='blivre':
                    # ampliar, fechar, contagem de vistas só pelo plano
                    await cl(a,'#il-amp',500);C.ok('ampliar abre em tela cheia',await a.js("!!document.querySelector('#il-zm.on,#il-zm:not([hidden])')"));await a.p.keyboard.press('Escape');await a.passa(300);await a.limpa()
                    # pesquisa
                    await a.vai('busca');await a.x("BURES.length");await poe(a,'#bu-q','João 3:16');await a.js("document.getElementById('f-bu').requestSubmit()");await a.passa(1500,3);t=await a.js("document.getElementById('v-busca').innerText");C.ok('pesquisa por referência','Porque Deus amou' in t,t[:200])
                    await poe(a,'#bu-q','bom pastor');await a.js("document.getElementById('f-bu').requestSubmit()");await a.passa(9000,30);t=await a.js("document.getElementById('v-busca').innerText");C.ok('pesquisa por palavra','pastor' in t.lower() and 'João' in t,t[:260]);await a.foto('p7-busca')
                    await poe(a,'#bu-q','zzzz');await a.js("document.getElementById('f-bu').requestSubmit()");await a.passa(5000,12);t=await a.js("document.getElementById('bu-st').innerText+document.getElementById('bu-list').innerText");C.ok('nada encontrado avisa','enhum' in t or 'ncontr' in t,t[:200])
                    # leitura livre
                    await a.vai('ler');await a.js("[...document.querySelectorAll('#v-ler button')].find(e=>/Salmos/.test(e.innerText)).click()");await a.passa(700);n=await a.js("document.querySelectorAll('#v-ler button').length");await a.x('openChap(18,119)');await a.passa(1500,3);C.ok('Salmo 119 abre com 176 versículos',await a.js("document.querySelectorAll('#sh-text .vs').length")==176);C.ok('leitura livre não marca o plano',len((await a.S())['read'])==75);await a.js("(document.getElementById('sh-nx')||document.querySelector('#sh-chnav button:last-child')).click()");await a.passa(1200,2);print('   próximo capítulo:',await a.js("document.getElementById('sh-t').textContent"));await a.x('openChap(65,22)');await a.passa(1000,2);print('   depois do fim da Bíblia:',await a.js("[...document.querySelectorAll('#sh-chnav button')].map(b=>b.innerText.trim()+(b.disabled?' (travado)':'')).join(' | ')"));await a.js("document.getElementById('sh-x').click()");await a.passa(400)
                    await a.vai('grifos');C.ok('três grifos na tela',await a.js("document.querySelectorAll('#v-grifos [data-gv]').length")==3);C.ok('sem erro de código',not a.erros,a.erros)
                await a.c.close()
        await nav.close()
    C.fim()
if __name__=='__main__':asyncio.run(main())
