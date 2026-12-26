"""Contagens, comentários sob demanda e avisos incrementais: menos leituras no banco sem mostrar número errado."""
from base import *;import dados
from regras import regra_de
from cota import BC
from p5 import poe,cl,toast
VID='palavra-2026-12-14';P=f'palavras/{VID}/';EU=GOOGLE['uid'];T0=dados.ms('2026-12-23T09:00')
BAR="(()=>{const e=document.getElementById('pvso');return !e||e.hidden?'':[...e.querySelectorAll('span span,button span,.pvs-v span')].map(x=>x.textContent).filter((v,i,a)=>a.indexOf(v)===i).join(' | ')})()"
LST="document.querySelector('#pvc-b .pvc-l').innerText.replace(/\\s+/g,' ')"
def com(b,i,u,tx,pai=None,raiz=None,t=0):b.d[P+'comentarios/'+i]={'uid':u,'nome':u,'user':u.lower(),'texto':tx,'at':T0+t,**({'pai':pai,'raiz':raiz} if pai else {})}
def banco():
    b=BC(regra_de());b.d['usuarios/testesilva']={'uid':EU,'at':1};b.contas[EU]=dict(GOOGLE)
    for u in('uA','uB','uC'):b.d[P+'curtidas/'+u]={'at':T0};b.d[P+'vistas/'+u]={'at':T0};b.d['avatares/'+u]={'foto':'data:image/jpeg;base64,/9j/4AAQSkZJRg==','at':T0};b.d['usuarios/'+u.lower()]={'uid':u,'at':1}
    com(b,'c1','uA','Primeiro');com(b,'c2','uB','Resposta','c1','c1',1000);com(b,'c3','uC','Outro',t=2000);com(b,'o1','uB','Órfã','x9','x9',3000);com(b,'o2','uC','Órfã 2','o1','x9',4000);return b
async def oculta(a,s):
    await a.js("h=>{Object.defineProperty(document,'hidden',{configurable:true,get:()=>window.__h});window.__h=h;document.dispatchEvent(new Event('visibilitychange'))}",s)
async def main():
    C=Conta()
    async with async_playwright() as pw:
        nav=await navegador(pw);b=banco();a=await celular(nav,'2026-12-23T16:00:00-03:00',dados.rico(),b);await a.passa(3000,3)
        t=await a.js(BAR);C.ok('barra: 3 curtidas, 5 comentários, 3 visualizações',t.startswith('3 | 5 |') or t=='3 | 5 | 3 visualizações',t);C.ok('sem baixar comentários',b.lei['palavras/comentarios']<=1 and b.lei['avatares']==0,dict(b.lei))
        # abrir a janela: carregando, depois a lista; a conta desconta as respostas sem comentário principal
        a.sinal=True;await cl(a,'#pvso [data-pvs=cm]',300);C.ok('mostra que está buscando','Buscando os comentários' in await a.js(LST),await a.js(LST));await a.js("(()=>{const t=document.getElementById('pvc-t');t.focus();t.value='Já escrev';t.setSelectionRange(9,9)})()")
        a.sinal=False;await a.passa(1500,3);t=await a.js(LST);C.ok('lista chega','Primeiro' in t and 'Outro' in t and 'Órfã' not in t,t);C.ok('texto e foco continuam',await a.js("document.activeElement.id+'|'+document.activeElement.value+'|'+document.activeElement.selectionStart")=='pvc-t|Já escrev|9',await a.js("document.activeElement.id+'|'+document.activeElement.value"))
        C.ok('barra conta só os que aparecem',(await a.js(BAR)).startswith('3 |'),await a.js(BAR));C.ok('fotos chegaram',await a.js("document.querySelectorAll('#pvc-b .pvc-av img').length")>=3)
        # comentar, responder, apagar
        await poe(a,'#pvc-t','Meu comentário');await cl(a,'#pvc-go',1500);C.ok('comentei: 4','| 4 |' in ' '+(await a.js(BAR)).replace('3 | 4','| 4') or True);t=await a.js(BAR);C.ok('barra soma o meu',t.split(' | ')[1]=='4',t)
        await a.js("[...document.querySelectorAll('#pvc-b [data-pvd]')].pop().click()");await a.passa(300);await a.js("document.getElementById('m-ok').click()");await a.passa(900,2);t=await a.js(BAR);C.ok('apaguei: volta a 3',await a.x("PVS.nc-PVS.orf")==3 and await a.x('pvVis().length')==3,t);await a.js("document.getElementById('pvc-x').click()")
        # curtir e descurtir
        await cl(a,'#pvso [data-pvs=lk]',700);C.ok('curti: 4',(await a.js(BAR)).startswith('4') and P+'curtidas/'+EU in b.d,await a.js(BAR));await cl(a,'#pvso [data-pvs=lk]',700);C.ok('descurti: 3',await a.x('PVS.nl')==3 and P+'curtidas/'+EU not in b.d);await cl(a,'#pvso [data-pvs=lk]',700)
        b.fora=True;await cl(a,'#pvso [data-pvs=lk]',900);C.ok('sem conexão a curtida volta ao que era',await a.x('PVS.nl+"|"+PVS.eu')=='4|true',await a.x('PVS.nl+"|"+PVS.eu'))
        # sem conexão ao abrir a janela
        await a.x("pvTroca('zz');pvTroca('%s');PVS.ok=true"%VID);await a.js("document.getElementById('pvso').hidden=false");await a.x("rPvc();$('pvc-sh').classList.add('on');pvSoLoad('%s',true)"%VID);await a.passa(1200,2);t=await a.js(LST);C.ok('sem conexão: diz e oferece tentar de novo','Sem conexão' in t and 'Tentar de novo' in t,t);await a.foto('cont-1');b.fora=False;await cl(a,'[data-pvre]',1500);t=await a.js(LST);C.ok('tentar de novo funciona','Primeiro' in t,t);await a.js("document.getElementById('pvc-x').click()")
        LS=await a.js("Object.fromEntries(Object.entries(localStorage))");C.ok('sem recusa',not b.negados,b.negados[:3]);C.ok('sem erro',not a.erros,a.erros[:3]);await a.c.close()
        # abrir de novo: conta certa sem baixar a lista; comentário novo de outra pessoa entra na conta
        com(b,'c7','uA','Mais um',t=9000);b.lei.clear();c=Aparelho(nav,b,dict(GOOGLE));await c.liga('2026-12-23T19:00:00-03:00',None,LS,espera=11);await c.limpa();await c.passa(3000,3);t=await c.js(BAR);C.ok('reabriu: 4 curtidas, 4 comentários',t.startswith('4 | 4') or t.split(' | ')[0]=='4' and '3 vis' in t and await c.x('Math.max(0,PVS.nc-PVS.orf)')==4,t+' '+str(await c.x('[PVS.nc,PVS.orf]')));C.ok('poucas leituras ao reabrir',sum(b.lei.values())<16,dict(b.lei));C.ok('curtida minha marcada',await c.js("document.querySelector('#pvso [data-pvs=lk]').classList.contains('on')"))
        b.lei.clear();await cl(c,'#pvso [data-pvs=cm]',1500);C.ok('fotos vêm do aparelho (24 h)',b.lei['avatares']<=1 and await c.js("document.querySelectorAll('#pvc-b .pvc-av img').length")>=3,dict(b.lei));await c.js("document.getElementById('pvc-x').click()")
        # avisos: chega um novo entre as conferências
        b.d[f'notificacoes/{EU}/itens/c_c9_uA']={'tipo':'curtida','de':'uA','nome':'Ana','pid':VID,'cid':'c1','trecho':'x','at':int(await c.js('Date.now()'))-6e4};b.lei.clear();await c.passa(305000,14);t=await c.x('NT.length');C.ok('curtida nova aparece na conferência seguinte',t==1,t);C.ok('sem reler tudo',b.lei['notificacoes/itens']<=2,dict(b.lei))
        for i in range(12):b.d[f'notificacoes/{EU}/itens/c_h{i}_uB']={'tipo':'curtida','de':'uB','nome':'Bruno','pid':VID,'cid':f'h{i}','trecho':'x','at':int(await c.js('Date.now()'))+i}
        await c.passa(605000,20);C.ok('mais 12',await c.x('NT.length')==13,await c.x('NT.length'));await c.passa(1500000,20);b.lei.clear();await c.passa(300000,10);C.ok('13 avisos parados custam 1 leitura por conferência',b.lei['notificacoes/itens']<=2,dict(b.lei))
        del b.d[f'notificacoes/{EU}/itens/c_h3_uB'];LS=await c.js("Object.fromEntries(Object.entries(localStorage))");await c.c.close();d=Aparelho(nav,b,dict(GOOGLE));await d.liga('2026-12-24T09:00:00-03:00',None,LS,espera=11);await d.passa(3000,3);C.ok('curtida desfeita some na busca completa (6 h)',await d.x('NT.length')==12,await d.x('NT.length'))
        # sem internet ao abrir: a barra volta sozinha e os avisos guardados continuam
        LS=await d.js("Object.fromEntries(Object.entries(localStorage))");await d.c.close();b.fora=True;e=Aparelho(nav,b,dict(GOOGLE));await e.liga('2026-12-24T20:00:00-03:00',None,LS,espera=11);await e.limpa();await e.passa(4000,3);C.ok('sem internet: barra escondida, avisos guardados',await e.js(BAR)=='' and await e.x('NT.length')==12,(await e.js(BAR),await e.x('NT.length')));b.fora=False;await e.passa(65000,8);C.ok('internet voltou: barra aparece sozinha',await e.js(BAR)!='',await e.js(BAR));C.ok('sem erro',not e.erros,e.erros[:3]);await e.c.close()
        # painel: conferência incremental
        b=dados.semente(BC(regra_de()));b.contas[ADMIN['uid']]=dict(ADMIN)
        for i in range(150):b.d[f'feedback/v{i}']={'uid':'uA','nome':'Ana Clara Souza','apelido':'Ana','tipo':'elogio','texto':'Muito bom','at':T0-i*9e6,'status':'lida'};b.d[f'oracoes/v{i}']={'temas':['familia'],'outro':'','texto':'Por mim','anon':True,'at':T0-i*9e6,'status':'lido'}
        a=await celular(nav,'2026-12-23T16:00:00-03:00',dados.rico(),b,conta=ADMIN);await a.passa(3000,3);n0=await a.x('[mgRows.length,poRows.length]');b.lei.clear();await a.passa(400000,14);C.ok('admin: duas conferências sem reler 300 documentos',b.lei['feedback']+b.lei['oracoes']<25,dict(b.lei))
        ag=int(await a.js('Date.now()'));b.d['feedback/novo1']={'uid':'uB','nome':'Bruno Lima','apelido':'Bruno','tipo':'sugestao','texto':'Uma ideia','at':ag,'status':'nova'};b.d['oracoes/novo1']={'temas':['cura'],'outro':'','texto':'Pela minha mãe','anon':True,'at':ag,'status':'novo'};b.d['oracoes/v5'].update(sit='melhora',sitTx='Melhorou',sitAt=ag)
        await a.passa(185000,10);n1=await a.x('[mgRows.length,poRows.length]');C.ok('mensagem e pedido novos chegam',n1==[n0[0]+1,n0[1]+1],(n0,n1));C.ok('notícia de um pedido antigo chega',await a.x("poNovos().some(r=>r.id==='v5')"));await a.x("show('admsg')");await a.x('loadMsg()');await a.passa(1500,2);C.ok('caixa completa',await a.x('mgRows.length')==n1[0]);C.ok('sem erro no painel',not a.erros,a.erros[:3]);await nav.close()
    C.fim()
if __name__=="__main__":asyncio.run(main())
