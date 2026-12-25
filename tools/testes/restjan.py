"""Celular novo em janeiro, conta com backup de dezembro: traz os dados, zera as leituras do teste e explica."""
from base import *;import dados
from regras import regra_de
from avisos_ab import TIT
async def main():
    C=Conta();U_=GOOGLE['uid']
    async with async_playwright() as pw:
        nav=await navegador(pw);b=Banco(regra_de());b.d['usuarios/testesilva']={'uid':U_,'at':1};b.contas[U_]=dict(GOOGLE)
        a=await celular(nav,'2026-12-28T16:00:00-03:00',dados.rico('2026-12-28',80,9),b);await a.x('clPush()');await a.passa(1500,2);await a.c.close()
        n=Aparelho(nav,b,None);await n.liga('2027-01-10T09:00:00-03:00',None,{},espera=12)
        await n.js("document.getElementById('gt-have').click()");await n.passa(400);await n.js("document.getElementById('gt-ck').closest('label').click()");await n.js("document.getElementById('gt-go').click()");await n.passa(9000,6)
        t=await n.js(TIT);S=await n.S();print('   primeira janela:',t,'|',len(S['read']),'leituras',len(S['notes']),'anotações',await n.x("JSON.stringify([S.r27,ajOn(),clRest])"));C.ok('explica a virada','plano de 2027 começou' in t,t);C.ok('leituras zeradas, anotações de volta',S['read']==[] and len(S['notes'])==4)
        await n.js("document.getElementById('m-ok').click()");await n.passa(1500,2);C.ok('passo a passo',await n.js("!!document.querySelector('#tour.on')"));await n.js("[...document.querySelectorAll('#tour button')].find(e=>/Pular/.test(e.innerText)).click()");await n.passa(5000,4);print('   depois:',await n.js("[...document.querySelectorAll('.modal.on,.sheet.on,#tour.on')].map(e=>e.id+' '+e.innerText.slice(0,80)).join()"));await n.limpa();await n.foto('restjan')
        LS=await n.js("Object.fromEntries(Object.entries(localStorage))");C.ok('sem erro',not n.erros,n.erros);C.ok('sem recusa',not b.negados,b.negados[:2]);await n.c.close()
        m=Aparelho(nav,b,dict(GOOGLE));await m.liga('2027-01-10T20:00:00-03:00',None,LS,espera=10);print('   segunda abertura:',await m.js(TIT));C.ok('não repete a virada','começou' not in await m.js(TIT));await m.c.close();await nav.close()
    C.fim()
if __name__=="__main__":asyncio.run(main())
