"""Meu secreto (caderno de oração do começo ao fim, porta) e jejum encerrado pela Hoje e pela aba Jejum."""
from base import *;import dados
from regras import regra_de
T="(()=>{const m=document.querySelector('#modal.on');return m?document.getElementById('m-t').textContent:''})()"
async def main():
    C=Conta()
    async with async_playwright() as pw:
        nav=await navegador(pw);q='2027-03-10T14:00:00-03:00';D=dados.rico('2027-03-10',66,12);D['r27']=True;b=Banco(regra_de());b.d['usuarios/testesilva']={'uid':GOOGLE['uid'],'at':1};b.contas[GOOGLE['uid']]=dict(GOOGLE)
        a=await celular(nav,q,D,b);cl=lambda s:a.js("s=>{const e=document.querySelector(s);if(!e)throw Error('não achei '+s);e.click()}",s)
        async def toca(s,ms=500):
            await cl(s);await a.passa(ms)
        async def poe(s,v):
            await a.js("([s,v])=>{const e=document.querySelector(s);e.value=v;e.dispatchEvent(new Event('input',{bubbles:true}));e.dispatchEvent(new Event('change',{bubbles:true}))}",[s,v]);await a.passa(200)
        orc=lambda:a.x('JSON.stringify(ORL())');on=lambda i:a.js(f"document.getElementById('{i}').classList.contains('on')")
        await a.vai('perfil');await toca('#pf-sc');C.ok('Meu secreto abre pelo perfil',await a.js("document.getElementById('v-sec').classList.contains('on')"));C.ok('caderno em branco','em branco' in await a.js("document.getElementById('sc-l').innerText"))
        await toca('#sc-n');C.ok('oração vazia não guarda',await a.js("document.getElementById('or-ok').disabled"));await poe('#or-t','Senhor, <b>guia</b> & cuida "de nós"');await toca('#or-x');C.ok('fechar guarda o rascunho',json.loads(await orc())==[] and 'Continuar' in await a.js("document.getElementById('sc-n').textContent"))
        await toca('#sc-n');C.ok('rascunho volta',(await a.js("document.getElementById('or-t').value")).startswith('Senhor, <b>'));await poe('#or-d','2027-03-20');C.ok('data futura não guarda',await a.js("document.getElementById('or-ok').disabled"));await poe('#or-d','2027-02-28');await toca('#or-ok',900)
        L=json.loads(await orc());C.ok('oração guardada com a data',len(L)==1 and L[0]['d']=='2027-02-28',L);C.ok('símbolos aparecem como texto','<b>guia</b> & cuida "de nós"' in await a.js("document.getElementById('sc-l').innerText") and 'Fevereiro' in await a.js("document.getElementById('sc-l').innerText"))
        await toca('#sc-l [data-ord]');await toca('[data-ora=e]');await poe('#or-t','Texto mudado');await toca('#or-x');C.ok('sair de edição pergunta',await a.js(T)=='Sair sem salvar?',await a.js(T));await toca('#m-no');C.ok('continuar escrevendo mantém o texto',await a.js("document.getElementById('or-t').value")=='Texto mudado');await toca('#or-ok');C.ok('edição salva',json.loads(await orc())[0]['t']=='Texto mudado')
        await toca('#or-ok');await poe('#or-t','Ele abriu a porta.');await toca('#or-ok',900);L=json.loads(await orc());C.ok('resposta registrada',L[0]['rd']=='2027-03-10' and L[0]['rt']=='Ele abriu a porta.',L);await toca('#or-x');C.ok('filtros aparecem',await a.js("document.querySelectorAll('#sc-l [data-orf]').length")==3);await toca('[data-orf=o]');C.ok('filtro Orando vazio','Nenhuma oração aqui' in await a.js("document.getElementById('sc-l').innerText"));await toca("[data-orf='']")
        await toca('#sc-l [data-ord]');await toca('[data-ora=r]');await toca('[data-ora=d]',800)
        if await a.js(T):await toca('#m-ok',700)
        C.ok('volta para orando',json.loads(await orc())[0]['rd']=='',json.loads(await orc()));await a.passa(25000,6);d=b.d.get('backups/'+GOOGLE['uid']);C.ok('backup enviado',bool(d))
        c=Aparelho(nav,b,dict(GOOGLE));await c.liga('2027-03-10T16:00:00-03:00',None,{**BASE_LS('2027-03-10'),'cig-tour27':'1','cig-intro':'1'},espera=11);await c.passa(4000,4);C.ok('caderno chega ao celular novo','Texto mudado' in await c.x('JSON.stringify(S.orc||[])'),await c.js(T));await c.c.close()
        await a.limpa();await a.vai('sec');await toca('#sc-l [data-ord]');await toca('[data-ora=x]');C.ok('excluir pergunta',bool(await a.js(T)),await a.js(T));await toca('#m-ok',700);C.ok('oração excluída',json.loads(await orc())==[],await orc())
        await a.x('spAbre()');await a.passa(1500,3);C.ok('porta fecha',await on('sp'));await a.x('spFecha(true)');await a.passa(2000,4);C.ok('porta abre',not await on('sp'))
        # jejum: começa na aba, encerra pela Hoje; começa de novo, encerra pela aba
        await a.limpa();n0=len((await a.S())['jej'])
        for tela,sel in(('hoje','#h-jej #j-stop'),('jejum','#j-live #j-stop')):
            await a.vai('jejum');await a.js("[...document.querySelectorAll('#j-live button')].find(e=>/Iniciar jejum total/.test(e.innerText)).click()");await a.passa(600)
            if await a.js(T):await toca('#m-ok',500)
            C.ok('jejum começa',bool((await a.S())['live']),await a.js(T));await a.pula(26*36e5);await a.passa(9000,6);await avisos(a);await a.passa(5000,4);await avisos(a);await a.limpa();await a.vai(tela);r=await a.js("s=>{const e=document.querySelector(s);if(!e)return 'sem botão';e.scrollIntoView({block:'center'});const q=e.getBoundingClientRect();return [q.left+q.width/2,q.top+q.height/2]}",sel);C.ok('botão de encerrar em '+tela,isinstance(r,list),r)
            await a.p.touchscreen.tap(*r);await a.passa(700);print('   ',await a.js(T))
            for _ in range(3):
                if await a.js(T):await toca('#m-ok',600)
            S=await a.S();n0+=1;C.ok('encerrado por '+tela,not S['live'] and len(S['jej'])==n0,[S['live'],len(S['jej']),n0]);J_=max(S['jej'],key=lambda j:j['fim']);h=(J_['fim']-J_['ini'])/36e5;C.ok('duração certa',26<=h<26.3,h);await a.limpa()
        C.ok('sem erro',not a.erros,a.erros[:3]);C.ok('nada recusado',not b.negados,b.negados[:2]);await nav.close()
    C.fim()
if __name__=='__main__':asyncio.run(main())
