"""O celular perdeu os dados guardados, mas a conta Google continua conectada: o backup volta sozinho, sem pedir o cadastro de novo."""
from base import *;import dados
from regras import regra_de
from p3a import est
async def main():
    C=Conta();U_=GOOGLE['uid']
    async with async_playwright() as pw:
        nav=await navegador(pw);b=Banco(regra_de());b.d['usuarios/testesilva']={'uid':U_,'at':1};b.contas[U_]=dict(GOOGLE);D=dados.rico()
        a=await celular(nav,'2026-12-23T16:00:00-03:00',D,b);await a.x('clPush()');await a.passa(800);C.ok('backup gravado',any('backups' in k for k in b.d));await a.c.close()
        c=Aparelho(nav,b,dict(GOOGLE));await c.liga('2026-12-24T09:00:00-03:00',None,{'cig-tour27':'1','cig-an-periodo-de-teste-2026-12-24':'1'},espera=14);await c.passa(6000,4)
        e=await est(c);S=await c.S() or {};C.ok('leituras de volta',len(S.get('read',[]))==len(D['read']),len(S.get('read',[])));C.ok('nome de volta',S.get('prof',{}).get('full')==D['prof']['full']);C.ok('sem comemorar nível antigo','nível' not in str(e['m']),e['m'] or e['v'])
        # celular cheio: as marcas pequenas ficaram, os dados não (26/12/2026)
        f=Aparelho(nav,b,dict(GOOGLE));await f.liga('2027-03-10T09:00:00-03:00',None,{'cig-tour27':'1','cig-cloud':'1','cig-acc':json.dumps({'e':'teste@gmail.com','at':1})},espera=14);await f.passa(6000,4);C.ok('com o backup já ligado também traz, sem pedir cadastro',(await f.S() or {}).get('prof',{}).get('full')==D['prof']['full'] and not await f.js("document.querySelector('#modal.on #m-names:not([hidden])')&&1"),await est(f));C.ok('sem erro no celular cheio',not f.erros,f.erros);await f.c.close()
        C.ok('sem recusa das regras',not b.negados,b.negados[:2]);C.ok('sem erro',not c.erros,c.erros);await nav.close()
    C.fim()
asyncio.run(main())
