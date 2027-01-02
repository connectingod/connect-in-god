"""Painel (1º/1/2027): ranking do mês (leitura, XP e sequência), o que cada pessoa envia para ele, e quem viu cada vídeo."""
import os;os.environ['VIDEO']='0'  # os vídeos de verdade, como no app publicado
from base import *;import dados,sys,re
from regras import regra_de
from trofeu import TX,CABE,FORA_TELA
ANA={'uid':'uANA00000000000000000000001','email':'ana@gmail.com','displayName':'Ana Souza'}
def pessoa(lidas,hoje,**k):
    D=dados.novo();D['prof'].update(name='Ana',full='Ana Souza',user='anasouza',genero='F',nasc='2000-05-05');D.update(read=list(range(lidas)),days=dados.dias(hoje,min(lidas,12)) if lidas else [],best=min(lidas,12),r27=True,ini27=0);D.update(k);return D
NOMES=['Ana Beatriz Moura','Bruno Costa','Carla Dias de Albuquerque Vasconcelos','Davi Rocha','Elisa Prado','Fábio Nunes','Gabi Lima','Hugo Teles','MELISSA CAROLINE MONTEIRO DA SILVA','Ícaro Reis','João']
def gente(b,agora):
    for i,n in enumerate(NOMES):
        m={} if i>8 else {'1':{'l':20-i,'f':31,'e':20,'c':66-3*i,'d':20-i,'s':[20,3,18,17,2,15,14,5,1][i],'x':260-10*i,'k':[66,63,60,60,54,51,48,45,42][i]}}
        if i==8:m['1'].pop('x');m['1'].pop('k')                         # versão anterior do app: sem XP e capítulos do mês
        if i in(1,2):m['2']={'l':3,'f':28,'e':4,'c':9,'d':3,'s':3,'x':[0,40,90][i],'k':[0,12,9][i]}
        b.d[f'members/u{i}']={'nome':n,'apelido':'','user':f'pessoa{i}','genero':'F','ultimo':agora-i*4e6,'leituras':20-i,'dias':20,'seq':3,'xp':0 if i>8 else 300-10*i,'nivel':2,'aparelho':'iPhone','inicio':agora-9e8,'meses':m,'versao':'x','conta':'google'}
async def main():
    C=Conta()
    async with async_playwright() as pw:
        nav=await navegador(pw)
        # 1. o que a pessoa envia
        b=Banco(regra_de());b.d['usuarios/anasouza']={'uid':ANA['uid'],'at':1};M=lambda:b.d.get('members/'+ANA['uid'],{}).get('meses',{})
        a=await celular(nav,'2027-01-20T16:00:00-03:00',pessoa(19,'2027-01-19'),b,ANA);await a.limpa();await a.passa(4000,3);m=M();C.ok('janeiro: XP do mês é o XP todo e os capítulos lidos',m['1']['x']==b.d['members/'+ANA['uid']]['xp'] and m['1']['k']==await a.x('chSet().size'),m);C.ok('regras atuais aceitam',not b.negados,b.negados[:2])
        x0=m['1']['x'];k0=m['1']['k'];await a.x('setReadL([19],true)');await a.passa(5000,3);C.ok('leitura soma no mês',M()['1']['x']>=x0+10 and M()['1']['k']==k0+await a.x('PLAN[19].length'),M());D=await a.S();await a.c.close()
        # virou o mês: fevereiro começa do zero, e ler uma atrasada de janeiro conta em fevereiro
        b.d.pop('members/'+ANA['uid']);b.d.pop('backups/'+ANA['uid'],None);a=await celular(nav,'2027-02-02T16:00:00-03:00',D,b,ANA);await a.limpa();await a.passa(4000,3);m=M();C.ok('fevereiro sem leitura não entra',"2" not in m and m['1']['x']>0,m);j=m['1']['x'];await a.x('setReadL([20],true)');await a.passa(5000,3);m=M();C.ok('atrasada lida em fevereiro conta em fevereiro',m['2']['k']==await a.x('PLAN[20].length') and m['2']['x']>=10 and m['1']['x']==j,m)
        await a.x('setReadL([20],false);setReadL([3],false)');await a.passa(5000,3);m=M();C.ok('desmarcar não deixa número negativo',all(v.get('x',0)>=0 and v.get('k',0)>=0 for v in m.values()),m);C.ok('sem erro',not a.erros,a.erros);C.ok('nada recusado',not b.negados,b.negados[:2]);await a.c.close()
        # quem chega em março e quem só abre o app de 2027 em fevereiro, com dados de dezembro
        for nome,D in(('chegou em março',pessoa(0,'2027-03-10',ini27=None)),('dezembro aberto em março',{**pessoa(60,'2026-12-28',ini27=None),'r27':False})):
            b=Banco(regra_de());b.d['usuarios/anasouza']={'uid':ANA['uid'],'at':1};a=await celular(nav,'2027-03-10T16:00:00-03:00',D,b,ANA);await a.limpa();await a.passa(4000,3);C.ok(nome+': começa sem nada no mês','3' not in b.d.get('members/'+ANA['uid'],{}).get('meses',{}),b.d.get('members/'+ANA['uid']))
            await a.x('ajHoje();ajMark(true)');await a.passa(5000,3);m=b.d['members/'+ANA['uid']]['meses'];n=await a.x('chSet().size');C.ok(nome+': capítulos do plano ajustado contam',m.get('3',{}).get('k')==n>0,[m,n]);C.ok(nome+': sem erro',not a.erros and not b.negados,[a.erros,b.negados[:1]]);await a.c.close()
        # 2. painel
        q='2027-02-04T16:00:00-03:00';agora=dados.ms('2027-02-04T16:00')
        for w,h,tema in((390,844,'dark'),(320,568,'light'),(390,844,'light')):
            s=f'{w} {tema} ';b=Banco(regra_de());gente(b,agora);r=await celular(nav,q,pessoa(3,'2027-02-04'),b,ADMIN,w=w,h=h,tema=tema);await r.limpa();await r.vai('adm');await r.passa(1500,2);await r.p.tap('[data-adab=rk]');await r.passa(500);T=lambda:r.js(TX,'#ad-rk')
            t=await T();C.ok(s+'abre no mês atual','Fevereiro' in t and '2 de 11 pessoas' in t,t[:200]);C.ok(s+'mês que não chegou fica travado',await r.js("document.querySelector('[data-rkm=\"1\"]').disabled"))
            await r.p.tap('[data-rkm="-1"]');await r.passa(400);t=await T();C.ok(s+'janeiro','Janeiro' in t and '9 de 11 pessoas' in t,t[:200])
            L=await r.js("[...document.querySelectorAll('#ad-rk .rk-d,#ad-rk .rk-l')].map(e=>e.getAttribute('aria-label')||e.innerText.replace(/\\s+/g,' '))");print('   ',L)
            C.ok(s+'leitura em ordem','1º lugar: Ana Beatriz Moura, 66 capítulos' in ' '.join(L) and any(x.startswith('9º') and 'MELISSA' in x and '42 capítulos' in x for x in L),L);C.ok(s+'nada sai do lugar',not [x for x in await r.js(FORA_TELA,'#ad-rk') if not re.match('rk-d|au|^ |$',x)],await r.js(FORA_TELA,'#ad-rk'));C.ok(s+'cabe',await r.js(CABE));await r.js('scrollTo(0,0)');await r.foto(f'rk-k-{w}-{tema}',full_page=True)
            await r.p.tap('[data-rko=x]');await r.passa(300);L=await r.js("[...document.querySelectorAll('#ad-rk .rk-d')].map(e=>e.getAttribute('aria-label'))");C.ok(s+'XP; versão antiga usa o total em janeiro',any('Ana Beatriz Moura, 260 XP' in x for x in L) and '220 XP' in await r.js("[...document.querySelectorAll('.rk-l')].find(e=>/MELISSA/.test(e.innerText)).innerText.replace(/\\s+/g,' ')"),L)
            await r.p.tap('[data-rko=s]');await r.passa(300);L=await r.js("[...document.querySelectorAll('#ad-rk .rk-d')].map(e=>e.getAttribute('aria-label'))");C.ok(s+'sequência',any('1º lugar: Ana Beatriz Moura, 20 dias seguidos' in x for x in L) and any('3º lugar: Davi Rocha, 17' in x for x in L),L);await r.foto(f'rk-s-{w}-{tema}')
            await r.js("document.querySelector('[data-rkz]').click()");await r.passa(300);t=await T();C.ok(s+'quem não leu','Sem leitura em janeiro 2' in t and 'João' in t,t[-400:]);await r.js("document.querySelector('.rk-1').click()");await r.passa(400);C.ok(s+'tocar abre a pessoa','Ana Beatriz Moura' in await r.js(TX,'#adp-sh'));await r.js("document.querySelector('[data-adt=mes]').click()");C.ok(s+'XP do mês na folha da pessoa','XP ganho no mês 260' in await r.js(TX,'#adp-b'),await r.js(TX,'#adp-b'));await r.js("document.getElementById('adp-x').click()");C.ok(s+'sem erro',not r.erros,r.erros);await r.c.close()
        # empate e nomes perigosos
        b=Banco(regra_de());gente(b,agora)
        for i in range(11):b.d[f'members/u{i}']['meses']={'2':{'l':1,'f':28,'e':4,'c':3,'d':1,'s':1,'x':10,'k':3}}
        b.d['members/u4'].update(nome='<img src=x onerror=alert(1)> Silva',meses={'2':{'l':'9','f':28,'e':4,'c':'<b>','d':1,'s':None,'x':'abc','k':-5}});r=await celular(nav,q,pessoa(3,'2027-02-04'),b,ADMIN);await r.limpa();await r.vai('adm');await r.passa(1500,2);await r.p.tap('[data-adab=rk]');await r.passa(500);L=await r.js("[...document.querySelectorAll('.rk-m,.rk-l em')].map(e=>e.innerText)");C.ok('empate: todos em 1º',set(L)=={'1º'} and len(L)==10,L);C.ok('texto estranho não vira código',await r.js("!document.querySelector('#ad-rk img[src=x]')") and not r.erros,r.erros);await r.c.close()
        # 3. quem viu o vídeo. VQ_DE de mentira: 2/2/2027
        html=open(RAIZ+'/index.html',encoding='utf-8').read();corte=dados.ms('2027-01-03T00:00')
        for ant in('false','true'):
            b=Banco(regra_de());ag=dados.ms('2027-01-05T16:00');gente(b,ag);V='palavras/pal-2027-01-01/vistas/'
            for i,d in((0,'2027-01-01T10:00'),(1,'2027-01-02T10:00'),(2,'2027-01-04T10:00'),(8,'2027-01-05T09:12')):b.d[V+f'u{i}']={'at':dados.ms(d)}
            b.d[V+'uSEM']={'at':dados.ms('2027-01-04T11:00')};b.d[V+ADMIN['uid']]={'at':dados.ms('2027-01-05T08:00')}
            r=Aparelho(nav,b,ADMIN);r_=r._rota
            def faz(r_,ant):
              async def rota(rt):
                if 'localhost' in rt.request.url and '/index.html' in rt.request.url:
                    t=html.replace("const APP_V='","window.__X=__c=>eval(__c);const APP_V='",1);t,n=re.subn(r'/\*VQ\*/\d+/\*FIM\*/,VQ_ANT=\w+',f'{corte},VQ_ANT={ant}',t);assert n==1;return await rt.fulfill(content_type='text/html',body=t)
                return await r_(rt)
              return rota
            r._rota=faz(r_,ant);await r.liga('2027-01-05T16:00:00-03:00',pessoa(3,'2027-01-05'));await r.limpa();await r.vai('adm');await r.passa(1500,2);await r.p.tap('#ad-vq');await r.passa(1500,2);t=await r.js(TX,'#vq-b');s='anteriores '+('com nome ' if ant=='true' else 'sem nome ')
            C.ok(s+'total',re.search('6 ?pessoas assistiram',t),t[:300]);C.ok(s+'quem viu depois, com data','Carla Dias' in t and 'hoje às 09:12' in t and 'Você' in t and 'ontem às 10:00' in t,t[:500]);C.ok(s+'de fora da lista','1 visualização é de alguém que não está' in t,t)
            if ant=='false':C.ok(s+'nomes anteriores guardados','Ana Beatriz' not in t and '2 visualizações anteriores, sem nome' in t and 'Ainda não assistiram' not in t,t)
            else:
                C.ok(s+'todos','Ana Beatriz' in t and 'anteriores' not in t and 'Ainda não assistiram 7' in t,t);await r.js("document.getElementById('vq-z').click()");await r.passa(300);C.ok(s+'quem não viu','Davi Rocha' in await r.js(TX,'#vq-b'))
            await r.foto('vq-'+ant);await r.js("document.querySelector('#vq-b [data-adp]').click()");await r.passa(400);C.ok(s+'folha da pessoa por cima',await r.js("(()=>{const e=document.elementFromPoint(195,300);return !!e.closest('#adp-sh')})()"));await r.js("document.getElementById('adp-x').click()")
            await r.js("(()=>{const v=document.getElementById('vq-v');v.value='rec-2027-01';v.dispatchEvent(new Event('change',{bubbles:true}))})()");await r.passa(1200,2);t=await r.js(TX,'#vq-b');C.ok(s+'outro vídeo','Ninguém assistiu a este vídeo ainda' in t and re.search('0 ?pessoas',t),t[:300]);C.ok(s+'nada sai do lugar',await r.js(CABE));await r.js("document.getElementById('vq-x').click()")
            await r.vai('hoje');await r.passa(2500,2);C.ok(s+'contador do vídeo abre a lista',await r.js("(()=>{const e=document.querySelector('#pvso button.pvs-v');if(!e)return false;e.click();return document.getElementById('vq-sh').classList.contains('on')})()"));await r.passa(900);await r.js("document.getElementById('vq-x').click()");await r.js("document.querySelector('#pvso').scrollIntoView({block:'center'})");await r.foto('vq-hoje');C.ok(s+'sem erro',not r.erros and not b.negados,[r.erros,b.negados[:2]]);await r.c.close()
        # a pessoa comum não abre
        a=await celular(nav,'2027-01-05T16:00:00-03:00',pessoa(3,'2027-01-05'),b,ANA);await a.limpa();await a.vai('hoje');await a.passa(6000,5);C.ok('pessoa comum: contador sem toque',await a.js("!!document.querySelector('#pvso span.pvs-v')&&!document.querySelector('#pvso button.pvs-v')"));await a.x("vqAbre('pal-2027-01-01')");C.ok('pessoa comum não abre a lista',not await a.js("document.getElementById('vq-sh').classList.contains('on')"));t=await a.js("document.getElementById('v-priv').textContent");C.ok('privacidade atualizada','o líder vê, no painel, quem assistiu e quando' in t and 'vídeos assistidos' in t and 'sem mostrar quem foi' not in t);await a.c.close()
        await nav.close()
    C.fim()
if __name__=='__main__':asyncio.run(main())
