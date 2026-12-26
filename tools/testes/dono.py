"""Duas pessoas no mesmo celular: a pergunta "Estes dados são seus?", começar do zero, trazer para a conta, sair e voltar."""
from base import *;import dados
from regras import regra_de
Q='2026-12-26T19:00:00-03:00';H='2026-12-26'
BIA={'uid':'uBIA00000000000000000000001','email':'bia@gmail.com','displayName':'Bia Souza'}
async def dn(a):return await a.js("document.getElementById('dn').classList.contains('on')")
async def m(a):return await a.js("document.querySelector('#modal.on')?document.getElementById('m-t').textContent:''")
async def entra(a,g):
    a.google=dict(g);await a.js("document.getElementById('gt-new').click()");await a.passa(300);await a.js("()=>{const c=document.getElementById('gt-ck');if(!c.checked)c.closest('label').click();document.getElementById('gt-go').click()}");await a.passa(5000,5);return a.conta['uid']
async def sai(a):
    await a.limpa();await a.vai('cfg');await a.js("document.getElementById('ac-out').click()");await a.passa(400);await a.js("document.getElementById('m-ok').click()");await a.passa(5000,5)
async def escolhe(a,k,t=9000):
    await a.js("k=>{document.querySelector('[data-dn='+k+']').click();document.getElementById('dn-ok').click()}",k);await a.p.wait_for_timeout(700);await a.passa(t,8)
def do(b,u):return [k for k in b.d if u in k or b.d[k].get('uid')==u]
async def ana(nav,b,ls=None,**k):
    b.contas[GOOGLE['uid']]=dict(GOOGLE);D=dados.rico(H,20,5);b.d['usuarios/'+D['prof']['user']]={'uid':GOOGLE['uid'],'at':1}
    a=await celular(nav,Q,D,b,ls=ls,**k);await a.x('clPush()');await a.passa(1500);return a,D
async def main():  # a conta nova herda o uid anônimo da entrada (linkWithPopup), por isso entra() devolve o uid
    C=Conta();A,B=GOOGLE['uid'],BIA['uid']
    async with async_playwright() as pw:
        nav=await navegador(pw)
        # 1. tudo no backup; a segunda pessoa começa do zero e a primeira volta
        b=Banco(regra_de());a,D=await ana(nav,b,{'cig-ct-r':'{"t":"rascunho da carta","d":"2026-12-26"}'});C.ok('dona marcada',await a.js("localStorage.getItem('cig-dono')")==A)
        await sai(a);C.ok('entrada aberta',not await a.js("document.getElementById('gate').hidden"));C.ok('tudo enviado ao sair',await a.js("localStorage.getItem('cig-cloud-suj')")=='0')
        ant=json.dumps(b.d['backups/'+A]);B=await entra(a,BIA);C.ok('pergunta aparece',await dn(a));await a.foto('dn1');C.ok('entrada tapada por trás',await a.js("document.elementFromPoint(20,20).closest('#dn')!==null"))
        await a.passa(30000,6);C.ok('nada da Ana na conta da Bia',not do(b,B),do(b,B));C.ok('Continuar travado sem escolha',await a.js("document.getElementById('dn-ok').disabled"))
        await escolhe(a,'zero');S=await a.S() or {};C.ok('app vazio',not S.get('read') and not S.get('notes') and not S.get('sermons') and not S.get('prof',{}).get('name'),list(S)[:5]);C.ok('pede o cadastro','Bem-vindo' in await m(a),await m(a));C.ok('nome do Google sugerido','Bia' in await a.js("document.getElementById('m-full').value"));await a.foto('dn2')
        C.ok('sem texto da Ana no celular',D['prof']['full'] not in await a.js("JSON.stringify(localStorage)"));C.ok('janela fechada',not await dn(a))
        await a.js("()=>{document.getElementById('m-full').value='Bia Souza';document.getElementById('m-in').value='Bia';document.getElementById('m-user').value='biasouza';document.getElementById('m-nasc').value='2004-03-02';document.querySelector('#m-gn [data-gn=F]').click();document.getElementById('m-ok').click()}");await a.passa(6000,5);await a.x("(S.read=[0,1],S.notes={0:'nota da bia'},save('progress'),1)");await a.passa(9000,5)
        C.ok('Bia gravada na conta dela','backups/'+B in b.d and b.d['members/'+B]['nome']=='Bia Souza',do(b,B));C.ok('backup da Ana intacto',json.dumps(b.d['backups/'+A])==ant)
        await a.js("document.querySelectorAll('#tour.on').forEach(e=>e.classList.remove('on'))");await sai(a);await entra(a,GOOGLE);C.ok('Ana volta: pergunta',await dn(a));await escolhe(a,'zero');S=await a.S();C.ok('dados da Ana de volta',S['prof']['full']==D['prof']['full'] and len(S['read'])==len(D['read']) and S['notes']==D['notes'] and len(S['sermons'])==len(D['sermons']),S['prof'].get('full'))
        C.ok('rascunho da carta voltou','rascunho' in (await a.js("localStorage.getItem('cig-ct-r')") or ''));C.ok('passo a passo não repete',not await a.js("document.getElementById('tour').classList.contains('on')"));C.ok('nada da Bia na Ana','nota da bia' not in json.dumps(S))
        C.ok('guarda vazia',not (await a.x('dnG()')).get(A));C.ok('sem recusa',not b.negados,b.negados[:3]);C.ok('sem erro',not a.erros,a.erros[:3]);await a.c.close()
        # 2. a primeira saiu com novidade que não foi ao backup
        b=Banco(regra_de());a,D=await ana(nav,b);await a.js("document.body.dispatchEvent(new PointerEvent('pointerdown',{bubbles:true}))");await a.p.evaluate("Object.defineProperty(navigator,'onLine',{get:()=>false,configurable:true})");b.fora=True
        await a.x("(S.notes={...S.notes,5:'só no celular'},saveLocal(),1)");await sai(a);b.fora=False;B=await entra(a,BIA);await a.foto('dn3');C.ok('texto diz neste celular','neste celular e voltam' in await a.js("document.getElementById('dn-z').textContent"));await escolhe(a,'zero');C.ok('guardado neste celular',A in await a.x('dnG()'))
        C.ok('Bia não vê',not (await a.S() or {}).get('notes'));await a.limpa();a.conta=None;await a.js("document.getElementById('ac-out')");await sai(a);await entra(a,GOOGLE);p=await dn(a)
        if p:await escolhe(a,'zero')
        await a.passa(9000,4);S=await a.S();C.ok('a anotação que faltava voltou',S.get('notes',{}).get('5')=='só no celular',(p,await m(a)));C.ok('guarda usada',A not in await a.x('dnG()'));C.ok('e foi ao backup',(await a.x("(async()=>{const s=await FBX.getDoc(FBX.doc(FBX.fs,'backups',fbUser.uid));return (await bkRead(s.data().data)).notes})()")).get('5')=='só no celular');C.ok('sem erro 2',not a.erros,a.erros[:3]);await a.c.close()
        # 3. trazer para a minha conta
        b=Banco(regra_de());a,D=await ana(nav,b);await sai(a);B=await entra(a,BIA);await escolhe(a,'meu');S=await a.S();C.ok('dados ficam',len(S['read'])==len(D['read']) and S['notes']==D['notes']);C.ok('backup na conta nova','backups/'+B in b.d,do(b,B));C.ok('backup antigo fica','backups/'+A in b.d);await a.passa(12000,6);t=await m(a);C.ok('pede outro @','usuário' in t or 'perfil' in t,t);C.ok('@ antigo é da Ana',b.d['usuarios/'+D['prof']['user']]['uid']==A);C.ok('sem erro 3',not a.erros,a.erros[:3]);await a.c.close()
        # 4. fechou o app com a pergunta aberta
        b=Banco(regra_de());a,D=await ana(nav,b);await sai(a);B=await entra(a,BIA);await a.p.goto(U);await a.passa(12000,8);C.ok('pergunta de novo ao abrir',await dn(a));await a.passa(60000,6);C.ok('nada enviado antes da resposta',not do(b,B),do(b,B));await escolhe(a,'meu');await a.passa(9000,5);C.ok('trazer depois de reabrir','backups/'+B in b.d,await m(a));C.ok('sem erro 4',not a.erros,a.erros[:3]);await a.c.close()
        # 5. entrar com outra conta
        b=Banco(regra_de());a,D=await ana(nav,b);await sai(a);B=await entra(a,BIA);await a.js("document.getElementById('dn-sai').click()");await a.passa(6000,4);C.ok('volta à entrada',not await a.js("document.getElementById('gate').hidden") and not await dn(a));await entra(a,GOOGLE);C.ok('a dona entra sem pergunta',not await dn(a) and await a.js("document.getElementById('gate').hidden"));S=await a.S();C.ok('dados dela',len(S['read'])==len(D['read']));C.ok('nada na Bia',not do(b,B),do(b,B));C.ok('sem erro 5',not a.erros,a.erros[:3]);await a.c.close()
        # 6. quem saiu antes desta versão (sem cig-dono), e a segunda conta já tem backup
        B=BIA['uid'];b=Banco(regra_de());DB=dados.rico(H,3,1);DB['prof'].update(full='Bia Souza',name='Bia',user='biasouza');b.contas[B]=dict(BIA);b.d['usuarios/biasouza']={'uid':B,'at':1};x=await celular(nav,Q,DB,b,conta=BIA);await x.x('clPush()');await x.passa(1500);await x.c.close();ant=json.dumps(b.d['backups/'+B])
        a,D=await ana(nav,b);await sai(a);await a.js("localStorage.removeItem('cig-dono')");B=await entra(a,BIA);C.ok('reconhece pelo @',await dn(a));C.ok('backup da Bia intacto',json.dumps(b.d['backups/'+B])==ant);await escolhe(a,'zero');S=await a.S();C.ok('backup da Bia restaurado sozinho',S['prof'].get('full')=='Bia Souza' and len(S['read'])==len(DB['read']),S['prof'].get('full'));C.ok('sem recusa 6',not b.negados,b.negados[:3]);C.ok('sem erro 6',not a.erros,a.erros[:3]);await a.c.close()
        # 7. celular já conectado, atualizando o app: não pergunta. Tela pequena, escuro e Android
        b=Banco(regra_de());a,D=await ana(nav,b);C.ok('conectada não vê pergunta',not await dn(a));await a.c.close()
        for w,h,t,n in [(320,568,'light','dn4'),(320,568,'dark','dn5'),(844,390,'light','dn6')]:
            b=Banco(regra_de());a,D=await ana(nav,b,w=w,h=h,tema=t);await sai(a);B=await entra(a,BIA);await a.js("document.querySelector('[data-dn=zero]').click()");await a.foto(n);r=await a.js("(()=>{const e=document.getElementById('dn');return [e.scrollWidth<=e.clientWidth,e.scrollHeight,e.clientHeight]})()");C.ok(f'{n} cabe na largura',r[0],r);await a.js("document.getElementById('dn-sai').scrollIntoView()");C.ok(f'{n} alcança o fim',await a.js("(()=>{const q=document.getElementById('dn-sai').getBoundingClientRect();return q.bottom<=innerHeight+1&&q.top>=0})()"));await a.c.close()
        # 8. sem espaço para guardar, e o botão voltar do Android com a pergunta aberta
        b=Banco(regra_de());a=Aparelho(nav,b,dict(GOOGLE));a.ua='Mozilla/5.0 (Linux; Android 14; Pixel 7) AppleWebKit/537.36 Chrome/126.0 Mobile Safari/537.36';b.contas[A]=dict(GOOGLE);D=dados.rico(H,20,5);b.d['usuarios/'+D['prof']['user']]={'uid':A,'at':1};await a.liga(Q,D,BASE_LS(H));await a.limpa();await a.x('clPush()');await sai(a);await a.js("localStorage.setItem('cig-cloud-suj','1')");await entra(a,BIA)
        await a.js("document.getElementById('dn-t').click()");await a.p.evaluate("history.back()");await a.passa(800);C.ok('voltar não fecha a pergunta',await dn(a))
        await a.js("()=>{const o=Storage.prototype.setItem;Storage.prototype.setItem=function(k,v){if(k==='cig-guarda')throw new Error('cheio');return o.call(this,k,v)}}");await escolhe(a,'zero',1500);C.ok('avisa que falta espaço',await dn(a) and 'sem espaço' in await a.js("document.getElementById('dn-m').textContent"));S=await a.S();C.ok('nada se perde sem espaço',len(S['read'])==20 and await a.js("localStorage.getItem('cig-dono')")==A);await a.c.close()
        await nav.close()
    C.fim()
asyncio.run(main())
