"""Backup com dois aparelhos na mesma conta: o que acontece quando um celular parado é aberto depois do outro."""
from base import *;import dados,sys
from regras import regra_de
async def esconde(a,v=True):
    await a.js("v=>{Object.defineProperty(document,'hidden',{value:v,configurable:true});Object.defineProperty(document,'visibilityState',{value:v?'hidden':'visible',configurable:true});document.dispatchEvent(new Event('visibilitychange'))}",v);await a.passa(1500,2)
async def le(a,b,u):
    d=b.d.get('backups/'+u)
    if not d:return None
    x=await a.x("bkRead("+json.dumps(d['data'])+").then(d=>({l:d.read.length,n:Object.keys(d.notes||{}).length}))");return {**x,'at':d['at']}
async def main(porta=os.environ.get('PORTA','8131')):
    C=Conta();U_=GOOGLE['uid'];url=f'http://localhost:{porta}/index.html'
    async with async_playwright() as pw:
        nav=await navegador(pw);b=Banco(regra_de());b.d['usuarios/testesilva']={'uid':U_,'at':1};b.contas[U_]=dict(GOOGLE)
        D=dados.novo();D.update(read=[0,1,2],days=dados.dias('2027-01-03',3),best=3,r27=True,ini27=0,notes={'0':'primeira'})
        A=await celular(nav,'2027-01-03T20:00:00-03:00',D,b,url=url) if False else None
        async def cel(q,D,ls):
            a=Aparelho(nav,b,dict(GOOGLE));await a.liga(q,D,{**BASE_LS(q[:10]),**ls},url=url,espera=11);return a
        A=await cel('2027-01-03T20:00:00-03:00',D,{});await A.limpa();await A.x('clPush()');await A.passa(800);await esconde(A);print('celular antigo salvou:',await le(A,b,U_));lsA=await A.js("Object.fromEntries(Object.entries(localStorage))");await A.c.close()
        # celular novo restaura e avança
        N=Aparelho(nav,b,None);await N.liga('2027-01-07T08:00:00-03:00',None,{'cig-tour27':'1'},url=url,espera=12);await N.js("document.getElementById('gt-have').click()");await N.passa(400);await N.js("document.getElementById('gt-ck').closest('label').click()");await N.js("document.getElementById('gt-go').click()");await N.passa(9000,5);print('celular novo depois de entrar:',len((await N.S())['read']),'leituras',await avisos(N));await N.limpa();await N.js("document.dispatchEvent(new Event('pointerdown',{bubbles:true}))");await N.js("window.dispatchEvent(new Event('pointerdown'))");await N.x("S.read=[0,1,2,3,4,5,6];S.notes={0:'primeira',4:'nova',5:'mais nova'};save('progress')");await N.passa(6000,3);print('celular novo salvou:',await le(N,b,U_));lsN=await N.js("Object.fromEntries(Object.entries(localStorage))");await N.c.close()
        # abre o celular antigo, sem mexer em nada, e fecha
        S0=json.loads(lsA['cig-v1']);A=Aparelho(nav,b,dict(GOOGLE));await A.liga('2027-01-07T12:00:00-03:00',S0,{k:v for k,v in lsA.items() if k!='cig-v1'},url=url,espera=11);await A.passa(9000,5);t=await A.js("document.querySelector('#modal.on')?document.getElementById('m-t').textContent+' | '+document.getElementById('m-p').textContent+' | '+document.getElementById('m-ok').textContent+' / '+document.getElementById('m-no').textContent:''");print('janela no antigo:',t[:420]);await A.foto('p2b-'+porta);await esconde(A);r=await le(A,b,U_);print('backup da conta depois de abrir e fechar o antigo:',r);C.ok('celular parado não apaga o backup mais novo',r['l']==7,r)
        if porta!='8130' and 'outro' in t:
            await esconde(A,False);await A.js("document.getElementById('m-ok').click()");await A.passa(3000,3);C.ok('trazer: o antigo recebe os dados novos',len((await A.S())['read'])==7,len((await A.S())['read']));await A.limpa();await A.x("setRead(7&&3,false)&&0");await esconde(A);print('   segue normal:',await le(A,b,U_))
        await A.c.close();C.ok('nada recusado',not b.negados,b.negados[:2]);await nav.close()
    C.fim()
if __name__=="__main__":asyncio.run(main(*sys.argv[1:]))
