"""Plano, atrasados, distribuir, vidas e conquistas pela tela."""
from base import *;import dados
from p5 import poe,cl,toast
from regras import regra_de
async def main():
    C=Conta()
    async with async_playwright() as pw:
        nav=await navegador(pw);q='2027-02-10T10:00:00-03:00';ate=(datetime.date(2027,2,10)-datetime.date(2027,1,1)).days
        # 1. em dia, uma atrasada no meio
        D=dados.novo();D.update(read=[i for i in range(ate) if i not in(5,12)],days=dados.dias('2027-02-09',ate),best=ate,r27=True,ini27=0);b=Banco(regra_de());a=await celular(nav,q,D,b);X=a.x
        await a.vai('hoje');t=await a.js("document.getElementById('pend').innerText");C.ok('Hoje lista as duas atrasadas','Gênesis' in t and await a.js("document.querySelectorAll('#pend .pdr').length")==2,t[:200]);await a.foto('p5b-hoje',full_page=True)
        await a.vai('plano');C.ok('mês atual aberto',await a.js("document.querySelector('#p-months .on').innerText.trim().slice(0,3)")=='Fev',await a.js("document.querySelector('#p-months .on').innerText"));C.ok('só a semana de hoje aberta',await a.js("document.querySelectorAll('#v-plano .wk[open],#v-plano .wk.ab').length")<=1,await a.js("document.querySelectorAll('#v-plano .wk[open],#v-plano .wk.ab').length"))
        await a.js("document.querySelector('#p-months button').click()");await a.passa(400);t=await a.js("document.getElementById('p-mes').innerText");C.ok('janeiro mostra 29 de 31','29 de 31' in t.replace('\n',' '),t[:120])
        # abrir semana e marcar um atrasado pelo círculo abre a leitura; desmarcar um lido pede confirmação
        await a.js("[...document.querySelectorAll('#v-plano summary,#v-plano .wk>button')].forEach(e=>{const d=e.parentElement;if(d.tagName==='DETAILS'?!d.open:e.getAttribute('aria-expanded')==='false')e.click()})");await a.passa(500);n=await a.js("document.querySelectorAll('#v-plano [data-ck]').length");print('   dias na tela:',n,await a.js("[...new Set([...document.querySelectorAll('#v-plano button')].map(e=>Object.keys(e.dataset).join()+'.'+e.className.split(' ')[0]))].join(' | ')"))
        await a.foto('p5b-plano',full_page=True)
        await X("chkDia&&0");k=await a.js("(()=>{const b=[...document.querySelectorAll('#v-plano button')].filter(e=>e.dataset.c!==undefined||e.dataset.ck!==undefined);return b.length?JSON.stringify(b[0].dataset):''})()");print('   botão de marcar:',k)
        # 2. distribuir e voltar
        await a.vai('hoje');await a.js("[...document.querySelectorAll('#v-hoje button[data-aj],#v-plano button[data-aj]')][0]?.click()");await a.passa(400);t=await a.js("document.querySelector('#modal.on')?document.getElementById('m-t').textContent:''");print('   distribuir:',t or 'só aparece com mais atrasadas')
        if t:
            await cl(a,'#m-ok',700);C.ok('plano ajustado liga',await X('ajOn()'));C.ok('Hoje muda para capítulos','Plano ajustado' in await a.js("document.getElementById('h-date').textContent"));await a.foto('p5b-aj',full_page=True);await a.js("document.querySelector('[data-ajoff]').click()");await a.passa(400);await cl(a,'#m-ok',700);C.ok('volta ao plano normal',not await X('ajOn()'))
        C.ok('sem erro 1',not a.erros,a.erros);await a.c.close()
        # 3. vidas: ficou 2 dias sem ler
        D=dados.novo();rd=ate-2;D.update(read=list(range(rd)),days=dados.dias('2027-02-07',rd),best=rd,r27=True,ini27=0);a=Aparelho(nav,Banco(regra_de()),dict(GOOGLE));ls=BASE_LS('2027-02-10');ls.pop('cig-msg-2027-02-10');await a.liga(q,D,ls,espera=9);X=a.x;t=await a.js("document.querySelector('#modal.on')?document.getElementById('m-t').textContent+' | '+document.getElementById('m-p').textContent+' | '+document.getElementById('m-ok').textContent:''");C.ok('avisa que a sequência está em risco','em risco' in t and 'Usar 2 vidas' in t,t);print('  ',t[:420]);await a.foto('p5b-vida')
        await cl(a,'#m-ok',1500);C.ok('abre a leitura atrasada',await a.js("document.getElementById('sheet').classList.contains('on')"));C.ok('vida ainda não descontada',await X('vdN()')==3,await X('vdN()'))
        async def le():
            await a.js("document.getElementById('sheet').scrollTop=1e7");await a.passa(500);await a.pula(250000);await a.js("document.getElementById('sh-done').click()");await a.passa(1200,2);r=await avisos(a);await a.js("document.getElementById('sh-x').click()");await a.passa(700);return r
        print('   1ª leitura:',await le(),await toast(a));C.ok('com uma leitura ainda não vale',await X('vdN()')==3 and '2027-02-08' not in (await a.S())['days']);await a.vai('hoje');print('   card:',(await a.js("document.getElementById('h-vd').innerText"))[:200].replace('\n',' '));await a.foto('p5b-vida2',full_page=True);await a.js("(document.getElementById('vd-ler')||document.getElementById('h-open')).click()");await a.passa(1500,2);print('   2ª leitura:',await le());S=await a.S();C.ok('duas leituras salvam a sequência e gastam 2 vidas',await X('streak()')==rd+3 and await X('vdN()')==1 and '2027-02-08' in S['days'],[await X('streak()'),rd,await X('vdN()'),S['vd']]);C.ok('recuperação de 1 atrasada para amanhã',await X('vdRec()&&vdRecF(vdRec())')==1,await X('vdRec()'));C.ok('sem erro 2',not a.erros,a.erros);await a.c.close()
        # 4. conquistas
        D=dados.rico('2027-02-10',40,41);D['r27']=True;a=await celular(nav,q,D,Banco());await a.vai('conq');n=await a.js("document.querySelectorAll('#v-conq [data-cqm],#v-conq [data-cql],#v-conq [data-cqb]').length");R=[]
        for s in['cqm','cql','cqs','cqb','cqg']:
            for i in range(min(70,await a.js(f"document.querySelectorAll('#v-conq [data-{s}]').length"))):
                await a.js(f"document.querySelectorAll('#v-conq [data-{s}]')[{i}].click()");await a.passa(120);t=await a.js("document.querySelector('#modal.on')?document.getElementById('m-t').textContent+'|'+document.getElementById('m-p').textContent:''")
                if t and ('undefined' in t or 'NaN' in t or len(t)<12):R.append([s,i,t])
                await a.limpa()
        C.ok('todas as conquistas abrem com texto certo',not R and not a.erros,[R[:5],a.erros[:2]]);print('   conquistas tocadas:',n);await a.js("document.getElementById('c-xpb').click()");await a.passa(400);print('   Meu XP:',(await a.js("(document.querySelector('.modal.on,.sheet.on')||document.getElementById('v-conq')).innerText.slice(0,160)")).replace('\n',' '));await a.c.close()
        await nav.close()
    C.fim()
if __name__=='__main__':asyncio.run(main())
