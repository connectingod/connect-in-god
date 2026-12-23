"""Hoje e leitura: a leitura do dia do começo ao fim, com trava, anotação, grifo, letra, tradução, conclusão e desmarcação."""
from base import *;import dados
from regras import regra_de
async def main():
    C=Conta()
    async with async_playwright() as pw:
        nav=await navegador(pw);q='2027-01-05T19:00:00-03:00';D=dados.novo();D.update(read=[0,1,2,3],days=dados.dias('2027-01-04',4),best=4,r27=True,ini27=0)
        b=Banco(regra_de());a=await celular(nav,q,D,b);X=a.x
        C.ok('abre no dia 5 do plano',await X('cur')==4,await X('cur'));C.ok('título certo',(await a.js("document.getElementById('h-read').textContent")).replace(' ',' ').strip()==(await X('label(4)')),await a.js("document.getElementById('h-read').textContent"))
        await a.p.tap('#h-open');await a.passa(1500,3);C.ok('leitura aberta com texto',await a.js("document.querySelectorAll('#sh-text .vs').length")>50)
        t=lambda:a.js("document.getElementById('sh-done').textContent");C.ok('trava antes do fim',await t()=='Leia até o fim para concluir',await t());await a.p.evaluate("document.getElementById('sh-done').click()");await a.passa(300);C.ok('não conclui antes do fim',len((await a.S())['read'])==4)
        await a.js("document.getElementById('sh-note').value='Minha anotação de teste';document.getElementById('sh-note').dispatchEvent(new Event('input',{bubbles:true}))");await a.passa(1200);C.ok('anotação salva',(await a.S())['notes'].get('4')=='Minha anotação de teste',(await a.S())['notes'])
        await a.js("document.getElementById('sheet').scrollTop=1e7");await a.passa(600);tx=await t();C.ok('conta o tempo',tx.startswith('Concluir em'),tx);n=await X('PLAN[4].length');await a.passa(30000*n+1500,20);C.ok('libera no tempo certo',await t()=='Concluí esta leitura',await t())
        await a.js("document.getElementById('sh-done').click()");await a.passa(400);S=await a.S();C.ok('leitura marcada, dia e sequência',S['read'][-1]==4 and S['days'][-1]=='2027-01-05' and await X('streak()')==5,[S['read'],S['days'],await X('streak()')])
        C.ok('botão vira Lido',(await t()).startswith('Lido'),await t());await a.passa(3000,4);C.ok('comemoração some sozinha',await a.js("document.querySelectorAll('.fxd').length")==0)
        print('   avisos:',await avisos(a));await a.js("document.getElementById('sh-x').click()");await a.passa(800);C.ok('fecha a leitura',not await a.js("document.getElementById('sheet').classList.contains('on')"));C.ok('Hoje mostra Lido',await a.js("!document.getElementById('h-done').hidden"));C.ok('corpo volta a rolar',await a.js("getComputedStyle(document.body).overflow")!='hidden')
        # desmarcar pela leitura
        print('   avisos:',await avisos(a));await a.p.tap('#h-open');await a.passa(1500,2);await a.js("document.getElementById('sh-done').click()");await a.passa(400);await a.js("document.getElementById('m-ok').click()");await a.passa(600);S=await a.S();C.ok('desmarcar volta a 4 dias',len(S['read'])==4 and await X('streak()')==4 and '2027-01-05' not in S['days'],[S['read'],S['days']]);await a.js("document.getElementById('sh-x').click()");await a.passa(500)
        # dia futuro do plano: lê mas não conclui
        await X('openDay(9)');await a.passa(1500,2);await a.js("document.getElementById('sheet').scrollTop=1e7");await a.passa(400);C.ok('dia futuro travado',(await t()).startswith('Disponível em 10/01'),await t());await a.js("document.getElementById('sh-done').click()");await a.passa(300);C.ok('dia futuro não conclui',len((await a.S())['read'])==4);await a.js("document.getElementById('sh-x').click()");await a.passa(400)
        # tradução, letra, grifo
        await X('openDay(4)');await a.passa(1500,2);v0=await a.js("document.querySelector('#sh-text .vs').textContent");await a.js("document.querySelector('#trsel [data-tr=kja]').click()");await a.passa(1800,3);v1=await a.js("document.querySelector('#sh-text .vs').textContent");C.ok('troca para KJA',v0!=v1 and (await a.S())['prof']['tr']=='kja',[v0[:40],v1[:40]]);C.ok('crédito da KJA aparece',await a.js("!!document.querySelector('#sh-text .kcr')"))
        await a.js("document.querySelector('#sh-text .vs').click()");await a.passa(700);C.ok('menu do versículo abre',await a.js("document.getElementById('vsm').classList.contains('on')"));await a.js("document.querySelector('#vsm [data-hc=y]').click()");await a.passa(700);S=await a.S();C.ok('grifo salvo e pintado',len(S['hl'])==1 and await a.js("!!document.querySelector('#sh-text .vs.hl-y')"),S['hl'])
        await a.js("document.querySelector('#sh-text .vs').click()");await a.passa(600);await a.js("document.querySelector('#vsm .vm-no,#vsm [data-hc=\"\"]').click()");await a.passa(500);C.ok('tira o grifo',len((await a.S())['hl'])==0)
        await a.js("document.querySelector('#trsel [data-tr=blivre],#trsel [data-tr=bl],#trsel button:not(.on)').click()");await a.passa(1500,2);C.ok('volta para a Bíblia Livre',await a.js("document.querySelector('#sh-text .vs').textContent")==v0)
        f0=await X('S.prof.fs||18');await a.js("document.getElementById('sh-aa').click();document.getElementById('sh-amm').click()");await a.passa(300);C.ok('aumenta a letra',await X('S.prof.fs')==f0+2,await X('S.prof.fs'));await a.js("document.getElementById('sh-am').click()");await a.passa(200)
        for _ in range(12):await a.js("document.getElementById('sh-amm').click()")
        C.ok('letra tem máximo',await X('S.prof.fs')==28);await a.foto('p4-letra')
        for _ in range(12):await a.js("document.getElementById('sh-am').click()")
        C.ok('letra tem mínimo',await X('S.prof.fs')==14)
        # Esc fecha
        await a.p.keyboard.press('Escape');await a.passa(400);C.ok('Esc fecha a leitura',not await a.js("document.getElementById('sheet').classList.contains('on')"))
        # setas do dia na Hoje
        await a.js("document.getElementById('prev').click()");await a.passa(200);C.ok('dia anterior',await X('cur')==3);[await a.js("document.getElementById('prev').click()") for _ in range(8)];C.ok('não passa do dia 1',await X('cur')==0,await X('cur'));await X('cur=364;rHoje()');await a.js("document.getElementById('next').click()");C.ok('não passa do dia 365',await X('cur')==364,await X('cur'))
        C.ok('sem erro de código',not a.erros,a.erros);C.ok('nada recusado pelo banco',not b.negados,b.negados[:3]);await a.c.close()
        # leitura sem internet: aviso e volta
        a=await celular(nav,q,{**D,'read':[0,1,2,3]},Banco());a.sem_rede=True;await a.x('openDay(100)');await a.passa(2500,3);C.ok('sem internet mostra aviso','Não foi possível abrir' in await a.js("document.getElementById('sh-text').textContent"),await a.js("document.getElementById('sh-text').textContent.slice(0,80)"));a.sem_rede=False;await a.js("document.getElementById('sh-x').click()");await a.x('openDay(100)');await a.passa(2000,3);C.ok('volta a abrir com internet',await a.js("document.querySelectorAll('#sh-text .vs').length")>20);await a.c.close()
        await nav.close()
    C.fim()
if __name__=='__main__':asyncio.run(main())
