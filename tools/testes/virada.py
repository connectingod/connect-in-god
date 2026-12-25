"""Ensaio da noite da virada: app aberto à meia-noite, leitura começada antes e terminada depois, segundo celular e volta de manhã."""
from base import *;import dados
from regras import regra_de
TIT="(()=>{const m=document.querySelector('#modal.on');return m?document.getElementById('m-t').textContent:''})()"
OQ="(()=>[...document.querySelectorAll('.modal.on,.sheet.on,#tour.on,#an.on')].map(e=>e.id).join()+' | '+(document.querySelector('#modal.on')?document.getElementById('m-t').textContent:''))()"
def banco():
    b=Banco(regra_de());b.d['usuarios/testesilva']={'uid':GOOGLE['uid'],'at':1};b.contas[GOOGLE['uid']]=dict(GOOGLE);return b
async def guarda(a):return await a.js("Object.fromEntries(Object.entries(localStorage))")
async def le(a,i):
    await a.x(f'openDay({i})');await a.passa(1200,2);await a.js("(()=>{const s=document.getElementById('sheet');s.scrollTop=s.scrollHeight})()");await a.passa(130000,6)
    await a.js("(()=>{const s=document.getElementById('sheet');s.scrollTop=s.scrollHeight})()");await a.passa(800,2);await a.js("document.getElementById('sh-done').click()");await a.passa(1500,2)
async def main():
    C=Conta()
    async with async_playwright() as pw:
        nav=await navegador(pw);LS31={**BASE_LS('2026-12-31'),'cig-tour27':''}
        # 1. app aberto na tela Hoje à meia-noite
        b=banco();D=dados.rico('2026-12-31',75,10);a=Aparelho(nav,b,dict(GOOGLE));await a.liga('2026-12-31T23:58:30-03:00',D,LS31,espera=11);await a.limpa();await a.passa(100000,8);await a.passa(9000,5)
        t=await a.js(TIT);C.ok('à meia-noite recarrega e explica','plano de 2027 começou' in t,t);S=await a.S();C.ok('leituras zeradas',S['read']==[] and S['days']==[],(S['read'][:3],S['days'][:3]))
        await a.js("document.getElementById('m-ok').click()");await a.passa(1200,2);C.ok('passo a passo abre',await a.js("!!document.querySelector('#tour.on')"));n=0
        while await a.js("!!document.querySelector('#tour.on')") and n<12:await a.js("(document.getElementById('tr-ok')||[...document.querySelectorAll('#tour button')].find(e=>/Próximo|Começar|Pronto/.test(e.innerText))).click()");await a.passa(400);n+=1
        await a.passa(6000,4);print('   depois do passo a passo:',await a.js(OQ),'| passos',n);await a.limpa();await a.foto('virada-1')
        await le(a,0);print('   ao concluir o dia 1:',await a.js(OQ),'|',await a.js("document.getElementById('toast')?document.getElementById('toast').textContent:''"));await a.limpa();S=await a.S();C.ok('dia 1 contado em 2027',S['read']==[0] and S['days']==['2027-01-01'],(S['read'],S['days']));C.ok('XP só de 2027',await a.x('xpTot()')<60,await a.x('[xpTot(),JSON.stringify(xpParts())]'))
        await a.x('clPush()');await a.passa(2500,3);await a.foto('virada-2');C.ok('sem erro',not a.erros,a.erros);C.ok('sem recusa',not b.negados,b.negados[:2])
        # 2. o outro celular da mesma pessoa, com os dados de dezembro
        D2=dados.rico('2026-12-31',75,10);D2['read']=D2['read'][:40];c=Aparelho(nav,b,dict(GOOGLE));await c.liga('2027-01-01T10:00:00-03:00',D2,{**BASE_LS('2027-01-01'),'cig-tour27':'','cig-msg-2027-01-01':''},espera=10);await c.passa(3000,3);t=await c.js(TIT);C.ok('segundo celular também explica','plano de 2027 começou' in t,t)
        await c.js("document.querySelector('#modal.on')&&document.getElementById('m-ok').click()");await c.passa(1500,2);await c.js("document.querySelector('#tour.on')&&[...document.querySelectorAll('#tour button')].forEach(e=>/Pular|Fechar/.test(e.innerText+(e.getAttribute('aria-label')||''))&&e.click())");await c.passa(9000,6);S=await c.S();C.ok('segundo celular traz o dia 1 lido',S['read']==[0],(S['read'][:5],await c.js(OQ)));C.ok('sem erro no segundo',not c.erros,c.erros);await c.c.close();await a.c.close()
        # 3. leitura aberta antes da meia-noite e concluída depois
        b=banco();D=dados.rico('2026-12-31',75,10);D['read']=[i for i in D['read'] if i!=0];a=Aparelho(nav,b,dict(GOOGLE));await a.liga('2026-12-31T23:58:00-03:00',D,LS31,espera=11);await a.limpa();await le(a,0);print('   concluiu às',await a.js("new Date().toTimeString().slice(0,8)"),await a.js(OQ));S=await a.S();print('   gravou',S['days'][-2:],0 in S['read'])
        await a.limpa();await a.js("document.querySelector('.sheet.on')&&document.getElementById('sh-x').click()");await a.passa(45000,5);await a.passa(9000,4);t=await a.js(TIT);print('   depois de fechar:',t);S=await a.S();C.ok('leitura terminada depois da meia-noite vale em 2027',S['read']==[0] and S['days']==['2027-01-01'],(S['read'][:4],S['days'][:4]));
        await a.js("document.getElementById('m-ok').click()");await a.passa(900);await a.limpa();C.ok('sequência 1, melhor 1 e vidas cheias',await a.x('[streak(),S.best,vd().n].join()')=='1,1,3',await a.x('[streak(),S.best,vd().n].join()'));C.ok('Hoje mostra Lido','Lido' in await a.js("document.querySelector('#v-hoje .hero').innerText"));await a.x('setRead(0,false)');await a.passa(400);S=await a.S();C.ok('desmarcar tira o dia da sequência',S['read']==[] and S['days']==[],(S['read'],S['days']));C.ok('nada fica guardado da virada','vira' not in S);C.ok('sem erro',not a.erros,a.erros);await a.c.close()
        # 4. app esquecido aberto numa leitura, volta de manhã
        b=banco();D=dados.rico('2026-12-31',75,10);a=Aparelho(nav,b,dict(GOOGLE));await a.liga('2026-12-31T22:00:00-03:00',D,LS31,espera=11);await a.limpa();await a.x('openDay(80)');await a.passa(900,2)
        await a.js("(()=>{Object.defineProperty(document,'hidden',{configurable:true,get:()=>window.__h});window.__h=true;document.dispatchEvent(new Event('visibilitychange'))})()");await a.p.clock.fast_forward(9*3600*1000);await a.js("(()=>{window.__h=false;document.dispatchEvent(new Event('visibilitychange'))})()");await a.passa(9000,5);t=await a.js(TIT);C.ok('voltou de manhã: explica','plano de 2027 começou' in t,t);C.ok('sem erro',not a.erros,a.erros);await a.c.close()
        await nav.close()
    C.fim()
if __name__=="__main__":asyncio.run(main())
