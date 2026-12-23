"""Jejum, objetivos, livros, anotações e cartas: criar, mudar, apagar, limites e textos estranhos."""
from base import *;import dados
from regras import regra_de
RUIM='<img src=x onerror="window.__xss=1"> "aspas" & \'x\' 😀'
async def poe(a,sel,v):await a.js("([s,v])=>{const e=document.querySelector(s);e.value=v;e.dispatchEvent(new Event('input',{bubbles:true}));e.dispatchEvent(new Event('change',{bubbles:true}))}",[sel,v])
async def cl(a,sel,ms=500):
    r=await a.js("s=>{const e=document.querySelector(s);if(!e)return 'nao achou '+s;e.click();return ''}",sel);await a.passa(ms);
    if r:print('   ??',r)
async def toast(a):return await a.js("document.querySelector('#toast.on')?document.getElementById('toast').textContent:''")
async def main():
    C=Conta()
    async with async_playwright() as pw:
        nav=await navegador(pw);q='2027-03-10T14:00:00-03:00'
        D=dados.rico('2027-03-10',68,10);D['r27']=True;D['ini27']=0;D['jej']=[];D['goals']=[];D['books']=[];D['cartas']=[];D['notes']={}
        a=await celular(nav,q,D,Banco(regra_de()));X=a.x
        # ---- jejum
        await a.vai('jejum');await cl(a,'[data-js=Parcial]');S=await a.S();C.ok('jejum começa',S['live'] and S['live']['tipo']=='Parcial',S['live']);await a.pula(3*36e5);C.ok('relógio conta 3 h','3h' in await a.js("document.querySelector('#j-live .jclk').textContent"),await a.js("document.querySelector('#j-live .jclk').textContent"))
        await a.vai('hoje');C.ok('Hoje mostra o jejum em andamento',await a.js("!!document.querySelector('#h-jej .jh,#h-jej.jh,#h-jej *')"));await a.vai('jejum');x0=await X('xpTot()');await cl(a,'#j-stop',900);S=await a.S();C.ok('jejum encerra e entra no histórico',S['live'] is None and len(S['jej'])==1 and abs(S['jej'][0]['fim']-S['jej'][0]['ini']-108e5)<2e4,S['jej']);C.ok('jejum vale 25 XP',await X('xpTot()')-x0==25,await X('xpTot()')-x0);await avisos(a)
        async def reg(di,hi,df,hf,mot=''):
            await a.js("document.querySelector('#v-jejum details').open=true");
            for s,v in(('#j-di',di),('#j-hi',hi),('#j-df',df),('#j-hf',hf),('#j-mot',mot)):await poe(a,s,v)
            n=len((await a.S())['jej']);await a.js("document.querySelector('#f-j').requestSubmit()");await a.passa(500);t=await toast(a);await avisos(a);return len((await a.S())['jej'])-n,t
        C.ok('registra jejum passado',(await reg('2027-03-08','06:00','2027-03-08','18:00',RUIM))[0]==1);r=await reg('2027-03-08','18:00','2027-03-08','06:00');C.ok('término antes do início é recusado',r[0]==0 and r[1],r);r=await reg('2027-03-12','06:00','2027-03-12','18:00');C.ok('jejum no futuro é recusado',r[0]==0,r);r=await reg('','','','');C.ok('jejum sem datas é recusado',r[0]==0,r)
        r=await reg('2027-01-01','06:00','2027-03-09','18:00');print('   jejum de 67 dias:',r);r=await reg('2027-03-08','07:00','2027-03-08','12:00');print('   jejum dentro de outro já registrado:',r)
        n=len((await a.S())['jej']);await cl(a,'#j-list [data-dj]');C.ok('pede confirmação para excluir',await a.js("!!document.querySelector('#modal.on')"));await cl(a,'#m-ok');C.ok('exclui jejum',len((await a.S())['jej'])==n-1)
        # ---- objetivos
        await a.vai('obj');C.ok('objetivos vazio mostra convite',len(await a.js("document.querySelector('#v-obj').innerText"))>40)
        async def novo_obj(t,cat=None,pz=None):
            await cl(a,'#og-new');await poe(a,'#og-in',t)
            if cat:await cl(a,f'#og [data-oc={cat}]',100)
            if pz is not None:await poe(a,'#og-pz',str(pz))
            await cl(a,'#og-sv',700);r=await toast(a);ab=await a.js("document.getElementById('og').classList.contains('on')")
            if ab:await cl(a,'#og-x')
            return ab,r
        r=await novo_obj('   ');C.ok('objetivo vazio não entra',not (await a.S())['goals'],r);await novo_obj(RUIM,'est',5);await novo_obj('Orar cedo','esp');G=(await a.S())['goals'];C.ok('dois objetivos criados com tema e prazo',len(G)==2 and sorted([(g.get('cat'),g.get('pz')) for g in G],key=str)==sorted([('est',5),('esp',0)],key=str),G)
        x0=await X('xpTot()');g=G[-1]['id'];await cl(a,f'[data-gy="{g}"]',900);await avisos(a);C.ok('alcançar vale 30 XP e grava a data',await X('xpTot()')-x0==30 and [k for k in (await a.S())['goals'] if k['id']==g][0].get('at')=='2027-03-10',[(k['st'],k.get('at')) for k in (await a.S())['goals']]);await cl(a,f'[data-gy="{g}"]',700)
        if await a.js("!!document.querySelector('#modal.on')"):await cl(a,'#m-ok')
        C.ok('desmarcar tira o XP',await X('xpTot()')==x0,await X('xpTot()')-x0)
        await cl(a,f'[data-ge="{g}"]');await poe(a,'#og-in','Orar cedo, mudado');await cl(a,'#og-sv',600);C.ok('edita objetivo',any(k['t']=='Orar cedo, mudado' for k in (await a.S())['goals']) and len((await a.S())['goals'])==2)
        await cl(a,f'[data-gm="{g}"]');await a.foto('p5-ogm');b=await a.js("[...document.querySelectorAll('#ogm button')].map(e=>(e.id?'#'+e.id:'')+JSON.stringify(e.dataset)+e.innerText.trim()).join(' | ')");print('   menu do objetivo:',b)
        await a.js("[...document.querySelectorAll('#ogm button')].find(e=>/xcluir/.test(e.innerText)).click()");await a.passa(500);await cl(a,'#m-ok',600);C.ok('exclui objetivo',len((await a.S())['goals'])==1)
        # ---- livros
        await a.vai('livros')
        async def livro(m,t,au='',p=''):
            await a.js("""([m,t,au,p])=>{let b=document.querySelector(`#v-livros [data-ao="${m}"]`);if(!b){document.querySelector(`#v-livros [data-tlo="${m}"]`).click();b=document.querySelector(`#v-livros [data-ao="${m}"]`)}}""",[m,t,au,p]);await a.passa(300)
            await a.js("""([m,t,au,p])=>{const b=document.querySelector(`#v-livros [data-ao="${m}"]`);let f=b&&b.parentElement.querySelector('form')||[...document.querySelectorAll('#v-livros form')].find(f=>f.offsetParent);if(b&&!(f&&f.offsetParent))b.click();f=[...document.querySelectorAll('#v-livros form')].find(f=>f.offsetParent);const i=f.querySelectorAll('input');i[0].value=t;i[1].value=au;i[2].value=p;f.requestSubmit()}""",[m,t,au,p]);await a.passa(600);return await toast(a)
        await livro(2,RUIM,'Autor','250');B=(await a.S())['books'];C.ok('livro entra no mês certo',len(B)==1 and B[0]['m']==2 and B[0]['s']=='A ler',B);print('   sem título:',await livro(2,'  '),len((await a.S())['books']));await livro(6,'Livro de julho','','')
        B=(await a.S())['books'];C.ok('segundo livro em julho',any(b['m']==6 for b in B),B);i=B[0]['id'];x0=await X('xpTot()');await poe(a,f'select[data-s="{i}"]','Lido');await a.passa(900);S=await a.S();b0=[b for b in S['books'] if b['id']==i][0];C.ok('marcar Lido grava data e 30 XP',b0['s']=='Lido' and b0.get('fim')=='2027-03-10' and await X('xpTot()')-x0>=30,[b0,await X('xpTot()')-x0]);C.ok('abre a folha da estante',await a.js("document.getElementById('es-sh').classList.contains('on')"));await cl(a,'#es-sh .x');await avisos(a)
        await poe(a,f'select[data-s="{i}"]','A ler');await a.passa(500);b0=[b for b in (await a.S())['books'] if b['id']==i][0];C.ok('tirar Lido apaga a data',not b0.get('fim') and await X('xpTot()')==x0,[b0,await X('xpTot()')-x0]);await cl(a,f'[data-d="{i}"]');await cl(a,'#m-ok');C.ok('exclui livro',len((await a.S())['books'])==1)
        # ---- anotações
        await X("S.notes={3:'Fé de Noé',45:"+json.dumps(RUIM)+",60:'Coragem'};save('notes',0);show('notas')");await a.passa(400);C.ok('três anotações na tela',await a.js("document.querySelectorAll('#v-notas [data-ntd]').length")>=3,await a.js("document.querySelectorAll('#v-notas [data-ntd]').length"));await poe(a,'#nt-q','coragem');await a.passa(500);C.ok('busca acha sem diferenciar maiúscula',await a.js("document.querySelectorAll('#nt-l [data-ntd]').length")==1);await poe(a,'#nt-q','fe de noe');await a.passa(500);C.ok('busca ignora acento',await a.js("document.querySelectorAll('#nt-l [data-ntd]').length")==1,await a.js("document.querySelectorAll('#nt-l [data-ntd]').length"));await poe(a,'#nt-q','(.*[');await a.passa(400);C.ok('busca com símbolos não quebra','Nenhuma' in await a.js("document.querySelector('#nt-l').innerText"),await a.js("document.querySelector('#nt-l').innerText.slice(0,80)"))
        # ---- carta
        await a.vai('hoje');await cl(a,'#ct-new',900);C.ok('abre a carta em branco',await a.js("document.getElementById('ct-sh').classList.contains('on')"));print('   data padrão',await a.js("document.getElementById('ct-d').value"));await cl(a,'#ct-ok');C.ok('carta vazia não sela',not (await a.S())['cartas'],await toast(a));await poe(a,'#ct-t',RUIM+' Querido eu.');await a.passa(700);await cl(a,'#ct-x');await avisos(a);await a.passa(300)
        await cl(a,'#ct-new',700);C.ok('rascunho volta',(await a.js("document.getElementById('ct-t').value")).endswith('Querido eu.'),await a.js("document.getElementById('ct-t').value"));await cl(a,'#ct-ok',1500);await avisos(a);await a.passa(2500,3);L=(await a.S())['cartas'];C.ok('carta selada abre um mês depois',len(L)==1 and L[0]['escrita']=='2027-03-10' and L[0]['abre']=='2027-04-10',L);await cl(a,'#ct-ox');C.ok('rascunho apagado',not await a.js("localStorage.getItem('cig-ct-r')"),await a.js("localStorage.getItem('cig-ct-r')"))
        C.ok('nada de código estranho rodou',not await a.js("window.__xss"));C.ok('sem erro de código',not a.erros,a.erros);C.ok('nada recusado',not a.banco.negados,a.banco.negados[:3]);S=await a.S();await a.c.close()
        # no dia de abrir
        a=await celular(nav,'2027-04-10T08:00:00-03:00',S,Banco());await a.passa(500);C.ok('no dia, a carta fica pronta em cima',await a.js("!!document.querySelector('#ct-slot-a #ct-open')"),await a.js("document.querySelector('#ct-slot-a').innerText.slice(0,80)"));await cl(a,'#ct-open',1500);C.ok('abre e marca como lida',(await a.S())['cartas'][0].get('lida') and 'Querido eu' in await a.js("document.getElementById('cv-sh').innerText"),(await a.S())['cartas'][0]);await a.foto('p5-carta');C.ok('sem erro ao abrir a carta',not a.erros,a.erros);await a.c.close()
        # datas de carta no fim do mês
        a=await celular(nav,'2027-01-31T08:00:00-03:00',dados.novo(),Banco());print('   abre em:',await a.x("['2027-01-31','2027-01-29','2027-03-31','2027-08-31','2027-11-30','2027-12-01','2027-12-31','2027-05-15'].map(d=>d+' > '+abreEm(d))"));await a.c.close()
        await nav.close()
    C.fim()
if __name__=='__main__':asyncio.run(main())
