"""A pergunta quando os dois aparelhos têm novidades: aparência e as duas respostas."""
from base import *;import dados
from regras import regra_de
from p2b import esconde,le
async def main():
    C=Conta();U_=GOOGLE['uid']
    async with async_playwright() as pw:
        nav=await navegador(pw)
        for escolha in('m-ok','m-no'):
            b=Banco(regra_de());b.d['usuarios/testesilva']={'uid':U_,'at':1};b.contas[U_]=dict(GOOGLE);D=dados.novo();D.update(read=[0,1,2],days=dados.dias('2027-01-03',3),best=3,r27=True,ini27=0,notes={'0':'primeira'})
            ls=BASE_LS('2027-01-05');A=Aparelho(nav,b,dict(GOOGLE));await A.liga('2027-01-05T10:00:00-03:00',D,ls,espera=11);await A.limpa();await A.x('clPush()');await A.passa(600)
            # outro aparelho gravou dados com novidades
            code=await A.x("bkMake({...S,read:[0,1,2,3,4],notes:{0:'primeira',4:'do outro celular'}})");b.d['backups/'+U_]={'data':code,'at':1799150000000,'v':1}
            LS=await A.js("Object.fromEntries(Object.entries(localStorage))");await A.c.close();S0=json.loads(LS['cig-v1']);S0['notes']['1']='só neste aparelho';LS['cig-cloud-suj']='1'
            B=Aparelho(nav,b,dict(GOOGLE),w=390 if escolha=='m-ok' else 320,h=844 if escolha=='m-ok' else 568);await B.liga('2027-01-05T18:00:00-03:00',S0,{k:v for k,v in LS.items() if k!='cig-v1'},espera=11);await B.passa(6000,4)
            for _ in range(3):
                t=await B.js("document.querySelector('#modal.on')?document.getElementById('m-t').textContent:''")
                if 'outro aparelho' in t:break
                if t:await B.js("document.getElementById('m-no').offsetParent?document.getElementById('m-no').click():document.getElementById('modal').classList.remove('on')")
                await B.passa(6000,4)
            C.ok('pergunta aparece','outro aparelho' in t,t);await B.foto('p2c-'+escolha);await B.js(f"document.getElementById('{escolha}').click()");await B.passa(6000,4);S=await B.S();r=await le(B,b,U_)
            if escolha=='m-ok':C.ok('trazer os da conta',len(S['read'])==5 and S['notes'].get('4')=='do outro celular' and '1' not in S['notes'] and r['l']==5,[S['read'],S['notes'],r])
            else:C.ok('manter os deste aparelho',len(S['read'])==3 and S['notes'].get('1') and r['l']==3 and r['n']==2,[S['read'],S['notes'],r])
            C.ok('sem erro',not B.erros and not b.negados,[B.erros,b.negados[:1]]);await B.c.close()
        await nav.close()
    C.fim()
asyncio.run(main())
