"""Conta: dados antigos no celular, sair e entrar com outra conta, sem internet, perfil incompleto, trocar o @, bloqueio e silêncio."""
from base import *;import dados,sys
from regras import regra_de
from p3a import est
URL='http://localhost:8131/index.html'
async def ok(a):await a.js("document.getElementById('m-ok').click()");await a.passa(2500,3)
async def no(a):await a.js("document.getElementById('m-no').click()");await a.passa(1500,2)
async def entra(a,modo='gt-new'):
    await a.js("m=>document.getElementById(m).click()",modo);await a.passa(300);await a.js("()=>{const c=document.getElementById('gt-ck');if(!c.checked)c.closest('label').click();document.getElementById('gt-go').click()}");await a.passa(8000,5)
async def main():
    async with async_playwright() as pw:
        nav=await navegador(pw);q='2026-12-26T19:00:00-03:00';nada={'cig-an-periodo-de-teste-2026-12-26':'1'}
        # C. aparelho com dados e sem conta
        b=Banco(regra_de());a=Aparelho(nav,b,{'uid':'aANONX','isAnonymous':True});D=dados.rico('2026-12-26',20,5);await a.liga(q,D,nada,url=URL,espera=12);e=await est(a);print('C1 dados sem conta:',e['gate'],await a.js("document.getElementById('gt-new').textContent"));await entra(a);print('C2',await est(a),a.erros);print('   backup gravado:',[k for k in b.d if k.startswith('backups')],'negados',b.negados[:3]);S=await a.S();print('   leituras intactas',len(S['read']),S['prof']['user'],[k for k in b.d if k.startswith('usuarios')])
        for _ in range(4):
            e=await est(a)
            if e['m']:print('   janela:',e['m'][:90]);await ok(a)
        # D. sair e entrar com outra conta no mesmo celular
        await a.vai('cfg');await a.js("document.getElementById('ac-out').click()");await a.passa(500);print('D1',(await est(a))['m']);await ok(a);print('D2',await est(a))
        a.google={'uid':'uOUTRA000000000000000000001','email':'outra@gmail.com','displayName':'Outra Pessoa'};await entra(a,'gt-have');e=await est(a);print('D3 outra conta',e,a.erros)
        await a.passa(9000,4);e=await est(a);print('D4',e);print('   @ no aparelho',(await a.S())['prof'].get('user'),'donos',{k:v['uid'] for k,v in b.d.items() if k.startswith('usuarios')});print('   membros',{k:(v['nome'],v.get('user')) for k,v in b.d.items() if k.startswith('members')},'negados',b.negados[:4]);await a.foto('d4');await a.c.close()
        # E. sem internet na primeira abertura e depois
        b=Banco(regra_de());a=Aparelho(nav,b,None);a.sem_rede=False
        a._rota0=a._rota
        async def corta(r):
            u=r.request.url
            if 'gstatic' in u:return await r.abort()
            return await a._rota0(r)
        a._rota=corta;await a.liga(q,None,nada,url=URL,espera=14);print('E1 sem Firebase, pessoa nova',await est(a),a.erros);await entra(a);print('   mensagem',await a.js("document.getElementById('gt-msg').textContent"));await a.c.close()
        a=Aparelho(nav,b,None);a._rota0=a._rota;a._rota=corta;await a.liga(q,D,{**nada,'cig-acc':json.dumps({'e':'t@gmail.com','at':1})},url=URL,espera=14);print('E2 sem Firebase, já conectada',await est(a),a.erros);await a.c.close()
        # F. perfil sem gênero, sem @, sem os dois
        for nome,tira in [('sem gênero',['genero']),('sem @',['user']),('sem os dois',['genero','user']),('sem nome completo',['full'])]:
            b=Banco(regra_de());D2=dados.rico('2026-12-26',5,3)
            for k in tira:D2['prof'][k]=''
            a=Aparelho(nav,b,dict(GOOGLE));await a.liga(q,D2,{**nada,'cig-acc':json.dumps({'e':'t@gmail.com','at':1}),'cig-cloud':'1'},url=URL,espera=10);e=await est(a);print('F',nome,'->',e['m'],e['w'],a.erros,'negados',b.negados[:2]);await a.foto('f-'+tira[0]+str(len(tira)))
            vis=await a.js("[...document.querySelectorAll('#m-names input,#m-names .gn')].filter(e=>e.offsetParent).map(e=>e.id)");print('   campos',vis);await a.c.close()
        await nav.close()
if __name__=='__main__':asyncio.run(main())
