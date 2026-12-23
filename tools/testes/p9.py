"""Coisas que dependem da data e da hora."""
from base import *;import dados
VER="s=>{const e=document.querySelector(s);return !e||e.hidden||!e.offsetParent?'':e.innerText.replace(/\\s+/g,' ').trim()}"
async def main():
    C=Conta()
    async with async_playwright() as pw:
        nav=await navegador(pw)
        async def em(q,D=None,ls=None,limpa=True,**k):
            h=q[:10];D=D or {**dados.rico(h,75 if h<'2027' else max(1,(datetime.date.fromisoformat(h)-datetime.date(2027,1,1)).days),5),**({'r27':True,'ini27':0} if h>='2027' else {})}
            a=Aparelho(nav,Banco(),dict(GOOGLE),escala=1);l=BASE_LS(h);l.update(ls or {});l={k_:v for k_,v in l.items() if v is not None};await a.liga(q+'-03:00',D,l,espera=9)
            if limpa:await a.limpa()
            return a
        # oração em grupo (quarta)
        for q,esp in(('2026-12-23T22:29:00','Das 22h30'),('2026-12-23T22:31:00','agora'),('2026-12-23T22:49:00','agora'),('2026-12-23T22:51:00',''),('2026-12-24T22:35:00','')):
            a=await em(q);t=await a.js(VER,'#h-ora');C.ok('oração '+q[5:16],(esp in t) if esp else t=='',t);await a.c.close()
        # virada do dia com o app aberto
        a=await em('2026-12-23T23:58:30');u0=await a.x('todayS');await a.passa(200000,25);await a.p.wait_for_timeout(500);await a.passa(6000,5);C.ok('à meia-noite o app recarrega sozinho',await a.x('todayS')=='2026-12-24',[u0,await a.x('todayS')]);await a.c.close()
        # saudação
        for h,s in((4,'Boa noite'),(8,'Bom dia'),(13,'Boa tarde'),(19,'Boa noite')):
            a=await em(f'2026-12-26T{h:02d}:10:00');t=await a.js(VER,'#hello');C.ok(f'saudação às {h}h',t.startswith(s),t);await a.c.close()
        # anúncio e novidades
        for q,an in(('2026-12-30T09:50:00',True),('2026-12-30T10:05:00',False),('2027-01-01T08:00:00',False)):
            a=await em(q,ls={'cig-an-periodo-de-teste-'+q[:10]:None},limpa=False);await a.passa(9000,6);C.ok('anúncio em '+q[5:16]+(' aparece' if an else ' não aparece'),(await a.js("document.getElementById('an').classList.contains('on')"))==an,await a.js("[...document.querySelectorAll('.modal.on,#an.on')].map(e=>e.id).join()"));await a.limpa();print('   novidades na lista:',await a.x("[nvList().filter(n=>n.tipo==='att').length,nvList().filter(n=>n.tipo!=='att').length,nvCont()]"),'| aviso de teste:',bool(await a.js(VER,'#h-test')) if await a.js("!!document.getElementById('h-test')") else await a.js("!!document.querySelector('.testb')&&!!document.querySelector('.testb').offsetParent"));await a.c.close()
        # 1º de janeiro: aviso da virada, passo a passo e depois a saudação
        D=dados.rico('2026-12-31',75,10);a=await em('2027-01-01T07:00:00',D=D,ls={'cig-tour27':None,'cig-msg-2027-01-01':None},limpa=False);t=await a.js("document.querySelector('#modal.on')?document.getElementById('m-t').textContent:''");C.ok('1º/1: aviso de que o plano começou','plano de 2027 começou' in t,t);await a.foto('p9-virada');await a.js("document.getElementById('m-ok').click()");await a.passa(1500,2);C.ok('1º/1: passo a passo abre',await a.js("document.getElementById('tour').classList.contains('on')"));
        for _ in range(9):await a.js("(document.getElementById('tr-ok')||[...document.querySelectorAll('#tour button')].find(e=>/Próximo|Começar|Pronto/.test(e.innerText))).click()");await a.passa(400)
        C.ok('passo a passo termina',not await a.js("document.getElementById('tour').classList.contains('on')"));C.ok('Hoje no dia 1',await a.x('cur')==0 and 'Gênesis 1' in await a.js(VER,'#h-read'),await a.js(VER,'#h-read'));print('   erros',a.erros);LS=await a.js("Object.fromEntries(Object.entries(localStorage))");await a.c.close()
        a=await em('2027-01-02T07:00:00',D=json.loads(LS['cig-v1']),ls={k:v for k,v in LS.items() if k!='cig-v1'} | {'cig-msg-2027-01-02':None},limpa=False);C.ok('dia 2: sem passo a passo de novo',not await a.js("document.getElementById('tour').classList.contains('on')"));print('   dia 2:',await a.js("document.querySelector('#modal.on')?document.getElementById('m-t').textContent:''"));await a.c.close()
        # retrospectiva nos dias 1 a 3 do mês
        for q,v in(('2027-02-01T09:00:00',True),('2027-02-03T09:00:00',True),('2027-02-04T09:00:00',False),('2027-01-02T09:00:00',False)):
            a=await em(q);t=await a.js("document.getElementById('v-hoje').innerText");C.ok('retrospectiva na Hoje em '+q[5:10],('etrospectiva' in t)==v,[x for x in t.split('\n') if 'etrosp' in x][:2]);await a.c.close()
        # aniversário de batismo
        a=await em('2027-05-10T09:00:00',ls={'cig-msg-2027-05-10':None},limpa=False);t=await a.js("document.querySelector('#modal.on')?document.getElementById('m-t').textContent+' '+document.getElementById('m-p').textContent:''");C.ok('aniversário de batismo','batismo' in t and '12 anos' in t,t);await a.c.close()
        # carta de dezembro de 2027 e fim do plano
        a=await em('2027-12-05T09:00:00');C.ok('carta de dezembro abre em 31/12',await a.x("abreEm('2027-12-05')")=='2027-12-31');await a.c.close()
        a=await em('2027-12-31T20:00:00');t=await a.js(VER,'#h-date')+' '+await a.js(VER,'#h-read');C.ok('31/12 é o dia 365','Dia 365' in t and 'Apocalipse' in t,t);await a.c.close()
        await nav.close()
    C.fim()
asyncio.run(main())
