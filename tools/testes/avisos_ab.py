"""Avisos que só aparecem uma vez na abertura: não podem se perder quando o app recarrega sozinho ou é fechado antes de a janela aparecer."""
from base import *;import dados
from regras import regra_de
TIT="(()=>{const m=document.querySelector('#modal.on');return m?document.getElementById('m-t').textContent:''})()"
async def abre(nav,b,q,D,ls,fecha=0,espera=9):
    """fecha: abre e fecha o app nesses milissegundos (sem ver nada) e abre de novo com o que ficou no celular; 'versão': há versão nova no site, e o app recarrega"""
    a=Aparelho(nav,b,dict(GOOGLE))
    if fecha=='versão':a.versao='20991231000000';await a.liga(q,D,ls,espera=espera);await a.passa(3000,3);assert '?v=2099' in a.p.url,a.p.url;return a
    await a.liga(q,D,ls,espera=0 if fecha else espera)
    if not fecha:return a
    await a.passa(fecha);LS=await a.js("Object.fromEntries(Object.entries(localStorage))");await a.c.close()
    c=Aparelho(nav,b,dict(GOOGLE));await c.liga(q[:17]+'40'+q[19:],None,LS,espera=espera);return c
async def main():
    C=Conta()
    async with async_playwright() as pw:
        nav=await navegador(pw)
        def banco():
            b=Banco(regra_de());b.d['usuarios/testesilva']={'uid':GOOGLE['uid'],'at':1};b.contas[GOOGLE['uid']]=dict(GOOGLE);return b
        for f in(0,900,2500,'versão'):
            ls={**BASE_LS('2027-01-01')};ls.pop('cig-msg-2027-01-01',None);b=banco();a=await abre(nav,b,'2027-01-01T07:00:00-03:00',dados.rico('2026-12-31',75,10),ls,f)
            t=await a.js(TIT);C.ok(f'virada, {f}: explica por que zerou','plano de 2027 começou' in t,t);S=await a.S();C.ok('   leituras zeradas e anotações guardadas',S['read']==[] and len(S['notes'])>0,(len(S['read']),len(S['notes'])))
            await a.js("document.getElementById('m-ok').click()");await a.passa(1200,2);C.ok('   depois de fechar, abre o passo a passo',await a.js("!!document.querySelector('#tour.on')") or bool(await a.js("localStorage.getItem('cig-tour27')")));LS=await a.js("Object.fromEntries(Object.entries(localStorage))");await a.c.close()
            c=Aparelho(nav,b,dict(GOOGLE));await c.liga('2027-01-01T09:00:00-03:00',None,LS,espera=9);t=await c.js(TIT);C.ok('   não repete na abertura seguinte','começou' not in t,t);C.ok('   sem erro',not c.erros,c.erros);await c.c.close()
        # plano ajustado: quem ainda não leu nada abre depois de 1º/1
        for f in(0,900,'versão'):
            D=dados.rico('2026-12-31',75,10);D.update(read=[],days=[],best=0,r27=True);D.pop('ini27',None);D.pop('aj',None);b=banco();ls={**BASE_LS('2027-01-20'),'cig-tour27':'1'};ls.pop('cig-msg-2027-01-20',None)
            a=await abre(nav,b,'2027-01-20T07:00:00-03:00',D,ls,f);t=await a.js(TIT);C.ok(f'plano ajustado, {f}: explica','plano foi ajustado' in t,t);await a.js("document.getElementById('m-ok').click()");await a.passa(700)
            LS=await a.js("Object.fromEntries(Object.entries(localStorage))");await a.c.close();c=Aparelho(nav,b,dict(GOOGLE));await c.liga('2027-01-20T09:00:00-03:00',None,LS,espera=9);t=await c.js(TIT);C.ok('   não repete','ajustado' not in t,t);C.ok('   sem erro',not c.erros,c.erros);await c.c.close()
        # recuperação que não deu: segunda vez com uma leitura só
        for f in(0,900,'versão'):
            D=dados.rico('2027-03-09',60,8);D.update(r27=True,ini27=0);D['vd']={'n':1,'m':'2027-03','uso':None,'hj':None,'usos':[],'rec':{'d':'2027-03-09','falta':3,'tot':4,'tol':1,'perd':['2027-03-05','2027-03-06']}}
            if '2027-03-09' not in D['days']:D['days'].append('2027-03-09')
            D['vd']['hj']={'d':'2027-03-09','dias':[60],'n':1};b=banco();ls={**BASE_LS('2027-03-10'),'cig-tour27':'1'};ls.pop('cig-msg-2027-03-10',None)
            a=await abre(nav,b,'2027-03-10T07:00:00-03:00',D,ls,f);t=await a.js(TIT);C.ok(f'recuperação, {f}: explica','recomeçou' in t,t);await a.js("document.getElementById('m-ok').click()");await a.passa(700)
            LS=await a.js("Object.fromEntries(Object.entries(localStorage))");await a.c.close();c=Aparelho(nav,b,dict(GOOGLE));await c.liga('2027-03-10T09:00:00-03:00',None,LS,espera=9);t=await c.js(TIT);C.ok('   não repete','recomeçou' not in t,t);C.ok('   sem erro',not c.erros,c.erros);await c.c.close()
        await nav.close()
    C.fim()
if __name__=="__main__":asyncio.run(main())
