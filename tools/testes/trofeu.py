"""Troféu da Bíblia completa (1º/1/2027): cartão em Conquistas, conclusão no dia 31/12, desmarcar e marcar de novo, leitura seguinte, exemplo do administrador, janela e backup."""
from base import *;import dados,sys
from regras import regra_de
def pessoa(lidas,hoje,**k):
    D=dados.novo();D['prof'].update(name='Ana',full='Ana Souza',user='anasouza',genero='F');D.update(read=list(range(lidas)),days=dados.dias(hoje,min(lidas,365)),best=min(lidas,365),r27=True,ini27=0,**k);return D
TX="s=>{const e=document.querySelector(s);return e?e.innerText.replace(/\\s+/g,' ').trim():'(nada)'}"
CABE="()=>document.documentElement.scrollWidth<=innerWidth"
FORA_TELA="s=>[...document.querySelectorAll(s+' *')].filter(e=>e.offsetParent&&!e.closest('svg')&&e.scrollWidth>e.clientWidth+1&&getComputedStyle(e).overflowX!=='auto'&&getComputedStyle(e).display!=='inline').map(e=>e.className+' '+e.innerText.slice(0,30))"
async def main():
    C=Conta();fotos='fotos' in sys.argv
    async with async_playwright() as pw:
        nav=await navegador(pw);b=Banco(regra_de())
        for w,h,tema in((390,844,'light'),(320,568,'dark')):
            s=str(w)+' ';a=await celular(nav,'2027-01-10T16:00:00-03:00',pessoa(10,'2027-01-10'),b,GOOGLE,w=w,h=h,tema=tema);await a.limpa();await a.passa(600)
            # Meu 2027, na Hoje (2/1/2027): o troféu inteiro dentro do cartão, da taça à base
            q=await a.js("(()=>{const q=e=>{const r=e.getBoundingClientRect();return [r.left,r.top,r.right,r.bottom]};const c=q(document.querySelector('#k-bib')),t=q(document.querySelector('#k-bib .bb-mi'));return [t[0]-c[0],t[1]-c[1],c[2]-t[2],c[3]-t[3]].map(x=>+x.toFixed(1))})()");C.ok(s+'troféu inteiro no Meu 2027',min(q)>=2,q)
            await a.vai('conq');await a.passa(1200,2)
            t=await a.js(TX,'#c-bib');C.ok(s+'cartão antes da conclusão','Bíblia completa' in t and '0 de 66 livros' in t and 'Exemplo' not in t and 'Só você vê' not in t,t);C.ok(s+'imagens carregadas',await a.js("[...document.querySelectorAll('#c-bib image')].length>=3&&!performance.getEntriesByType('resource').some(r=>/trofeu/.test(r.name)&&r.responseStatus>=400)"));C.ok(s+'cabe',await a.js(CABE))
            await a.js("document.querySelector('#c-bib').scrollIntoView({block:'start'});scrollBy(0,-70)");await a.foto('bb-cartao-'+str(w));await a.p.tap('#c-bib .btn');await a.passa(700);t=await a.js(TX,'#bb-b');C.ok(s+'janela: 66 livros e progresso','Faltam 66 livros' in t and t.count(' de 5')>=3 and await a.js("document.querySelectorAll('#bb-b .bb-s>div').length")==66,t[:200])
            p=await a.js("[...document.querySelectorAll('#bb-b .bb-s small')].map(e=>e.innerText)");C.ok(s+'livro em andamento com a porcentagem',any('%' in x for x in p),p);C.ok(s+'nada sai do lugar',not await a.js(FORA_TELA,'#bib-sh'),await a.js(FORA_TELA,'#bib-sh'));await a.foto('bb-janela0-'+str(w));await a.p.tap('#bb-fx');await a.passa(300);C.ok(s+'fecha',not await a.js("document.getElementById('bib-sh').classList.contains('on')"));C.ok(s+'sem erro',not a.erros,a.erros);await a.c.close()
        # o dia 31/12: falta a última leitura
        bk={str(i):'2027-%02d-15'%(1+i*11//65) for i in range(65)};a=await celular(nav,'2027-12-31T20:00:00-03:00',pessoa(364,'2027-12-30',bkd=bk),b,GOOGLE);await a.limpa();await a.x('setReadL([364],true)');await a.passa(900,2);T=[]
        for _ in range(8):
            if not await a.js("document.getElementById('modal').classList.contains('on')"):break
            T.append(await a.js("document.getElementById('m-t').innerText"))
            if 'Bíblia inteira' in T[-1]:await a.foto('bb-festa');C.ok('comemoração com o troféu',await a.js("!!document.querySelector('#m-ico .bb-svg')&&!!document.querySelector('.an-f')"))
            await a.js("document.getElementById('m-ok').click()");await a.passa(700)
        C.ok('a comemoração do troféu é a última',T and 'Bíblia inteira' in T[-1] and sum('Bíblia inteira' in x for x in T)==1,T)
        S=await a.S();t=S['bib'];C.ok('troféu guardado com a data',len(t)==1 and t[0]['n']==1 and t[0]['d']=='2027-12-31' and t[0]['ini']=='2027-01-01' and t[0]['dl']==365 and len(t[0]['b'])==66 and t[0]['b']['65']=='2027-12-31',t)
        await a.vai('conq');await a.passa(900,2);t=await a.js(TX,'#c-bib');C.ok('cartão depois da conclusão','Você leu a Bíblia inteira' in t and '31/12/2027' in await a.js("document.querySelector('#c-bib').textContent"),t);await a.js("document.querySelector('#c-bib').scrollIntoView({block:'start'});scrollBy(0,-70)");await a.foto('bb-um')
        await a.p.tap('#c-bib g[data-bibt]');await a.passa(600);t=await a.js(TX,'#bb-b');C.ok('janela do troféu',all(x in t for x in('1ª leitura completa','Concluída em 31 de dezembro de 2027','66 livros','1.189 capítulos','365 dias')),t[:300]);C.ok('66 selos acesos e com data',await a.js("document.querySelectorAll('#bb-b .bb-s>div.on').length")==66 and await a.js("document.querySelectorAll('#bb-b .bb-s small').length")==66);await a.foto('bb-janela1');await a.js("document.getElementById('bb-fx').click()")
        # desmarcar recolhe; marcar de novo devolve, sem duplicar
        await a.x('setReadL([364],false)');await a.passa(600);S=await a.S();C.ok('desmarcou: recolhe o troféu e a data do livro',not S['bib'] and '65' not in S['bkd'],S['bib'])
        await a.x('setReadL([364],true)');await a.passa(900,2);S=await a.S();C.ok('marcou de novo: um troféu só',len(S['bib'])==1)
        C.ok('backup do outro celular sem o troféu não cobre este',await a.x('clCobre({...S,bib:[]},S)') is False and await a.x('clCobre(S,{...S,bib:[]})') is True)
        # leitura seguinte: selos do zero, troféu guardado (o app de 2028 fará isto)
        while await a.js("document.getElementById('modal').classList.contains('on')"):await a.js("document.getElementById('m-ok').click()");await a.passa(500)
        await a.x("S.volta=2;S.read=[];S.bkd={};save('progress');setReadL([0,1,2,3],true)");await a.passa(700);await a.vai('conq');await a.passa(700);t=await a.js(TX,'#c-bib');C.ok('segunda leitura em andamento','2ª leitura' in t and '0 de 66 livros' in t and await a.js("document.querySelectorAll('#c-bib g[data-bibt]').length")==2,t);C.ok('selos da leitura nova apagados','0 de 66' in await a.js("document.getElementById('c-sn').innerText"))
        await a.js("document.querySelector('#c-bib').scrollIntoView({block:'start'});scrollBy(0,-70)");await a.foto('bb-dois');await a.x('bibAbre(1)');await a.passa(400);C.ok('troféu da primeira continua com os 66',await a.js("document.querySelectorAll('#bb-b .bb-s>div.on').length")==66);await a.js("document.querySelector('[data-bbn=\"2\"]').click()");await a.passa(300);t=await a.js(TX,'#bb-b');C.ok('troca para a segunda','mais este troféu' in t,t[:200]);C.ok('sem erro na conclusão',not a.erros,a.erros);await a.c.close()
        # quem está no plano ajustado e termina no dia 31
        a=await celular(nav,'2027-12-31T20:00:00-03:00',pessoa(360,'2027-12-30',aj={'on':True,'por':'inicio','de':40,'rc':[]}),b,GOOGLE);await a.limpa();await a.x('ajHoje()');await a.x('ajMark(true)');await a.passa(900,2);S=await a.S();C.ok('plano ajustado também ganha',len(S.get('bib') or [])==1 and len(S['read'])==365,[len(S['read']),S.get('bib')]);await a.c.close()
        # período de teste: dezembro não dá troféu
        a=await celular(nav,'2026-12-30T20:00:00-03:00',{**pessoa(364,'2026-12-30'),'r27':False,'ini27':None},b,GOOGLE);await a.limpa();await a.x('setReadL([364],true)');await a.passa(700);C.ok('dezembro de 2026 não dá troféu',not (await a.S()).get('bib'));await a.c.close()
        # administrador: exemplo
        for w,h,tema in((390,844,'dark'),(320,568,'light')):
            s='adm '+str(w)+' ';r=await celular(nav,'2027-01-20T16:00:00-03:00',pessoa(20,'2027-01-20'),b,ADMIN,w=w,h=h,tema=tema);await r.limpa();await r.vai('conq');await r.passa(900,2);C.ok(s+'botões do exemplo','Só você vê' in await r.js(TX,'#c-bib'))
            for k in(1,3):
                await r.js(f"document.querySelector('[data-bbex=\"{k}\"]').click()");await r.passa(400);t=await r.js(TX,'#c-bib');C.ok(s+f'exemplo com {k}','Exemplo' in t and await r.js("document.querySelectorAll('#c-bib g[data-bibt]').length")==k,t);await r.js("document.querySelector('#c-bib').scrollIntoView({block:'start'});scrollBy(0,-70)");await r.foto(f'bb-ex{k}-{w}');C.ok(s+'cabe',await r.js(CABE))
            await r.js("document.querySelectorAll('#c-bib g[data-bibt]')[2].focus()");await r.p.keyboard.press('Enter');await r.passa(500);t=await r.js(TX,'#bb-b');C.ok(s+'teclado abre o 3º','3ª leitura completa' in t and '31 de dezembro de 2029' in t,t[:200]);await r.js("document.getElementById('bib-sh').scrollTop=document.querySelector('.bb-g').offsetTop-80");await r.foto(f'bb-selos-{w}');C.ok(s+'nada sai do lugar',not await r.js(FORA_TELA,'#bib-sh'),await r.js(FORA_TELA,'#bib-sh'))
            C.ok(s+'o exemplo não grava nada',not (await r.S()).get('bib'));C.ok(s+'sem erro',not r.erros,r.erros);await r.c.close()
        await nav.close()
    C.fim()
if __name__=='__main__':asyncio.run(main())
