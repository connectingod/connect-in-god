"""As 365 leituras do plano, abertas uma a uma nas duas traduções: todo versículo de books/ na tela, sem texto estranho."""
from base import *;import dados
async def main():
    C=Conta()
    async with async_playwright() as pw:
        nav=await navegador(pw);D=dados.rico('2027-12-31',364,12);D['r27']=True;a=await celular(nav,'2027-12-31T09:00:00-03:00',D,dados.semente(Banco(),'2027-12-31'),escala=1);tot={}
        cap=await a.x("(()=>{const V=new Set();PLAN.forEach(d=>d.forEach(([b,c])=>V.add(b*1000+c)));return [PLAN.length,PLAN.reduce((x,d)=>x+d.length,0),V.size]})()");C.ok('365 dias, 1.189 capítulos, nenhum repetido',cap==[365,1189,1189],cap)
        for tr,pasta in(('blivre','books'),('kja','books-kja')):
            await a.x(f"trSet('{tr}')");await a.passa(800);ruim=[];n=0
            BK=[json.load(open(f'{RAIZ}/{pasta}/{i}.json')) for i in range(1,67)];BK=[x['v'] if isinstance(x,dict) else x for x in BK];PL=await a.x('PLAN')
            for i in range(365):
                await a.x(f'openDay({i})')
                for _ in range(60):
                    r=await a.js("(()=>{const t=document.getElementById('sh-text');return [t.querySelectorAll('.vs').length,t.querySelectorAll('h4').length,/undefined|NaN|\\[object|[\\[\\]{}|]|null/.exec(t.innerText)?.[0]||'',document.getElementById('sh-t').textContent,document.getElementById('sheet').scrollWidth>innerWidth+1,[...t.querySelectorAll('.vs')].filter(e=>e.textContent.replace(/^\\d+/,'').trim().length<4).length]})()")
                    if r[0]:break
                    await a.p.wait_for_timeout(25)
                q=sum(len(BK[b][c-1]) for b,c in PL[i]);n+=r[0]
                if r[0]!=q or r[1]!=len(PL[i]) or r[2] or not r[3].strip() or r[4] or r[5]:ruim.append((i+1,r,q))
                await a.js("document.getElementById('sheet').classList.remove('on')")
            C.ok(f'{tr}: {n} versículos nas 365 leituras',not ruim,ruim[:6])
        C.ok('sem erro',not a.erros,a.erros[:3]);await nav.close()
    C.fim()
if __name__=='__main__':asyncio.run(main())
