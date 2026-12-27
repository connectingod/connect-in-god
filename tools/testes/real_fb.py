"""O app com a biblioteca oficial do Firebase (a mesma versão que ele usa), falando com os simuladores oficiais de contas e de banco do Google (26/12/2026).
Aqui não há Firebase de mentira nem relógio controlado: serve para confirmar o que os outros testes imitam. Precisa de:
  - emul.py funcionando (Java 25 e o simulador do Firestore);
  - npm i firebase@10.12.2 em uma pasta (caminho em FB_JS) e o simulador de contas no ar: npx firebase emulators:start --only auth --project connect-in-god (porta 9099).
python3 real_fb.py"""
import asyncio,json,os,re,time,urllib.request
from base import *
from emul import Emul,PROJ
from p5 import poe,cl,toast
import dados,videos_teste,random
FBJS=os.environ.get('FB_JS','/tmp/r/fb10/node_modules/firebase');G='https://www.gstatic.com/firebasejs/10.12.2/'
AUTH="""export * from '%sreal/firebase-auth.js';import * as A from '%sreal/firebase-auth.js';let a=null;
export const getAuth=app=>{if(!a){a=A.getAuth(app);A.connectAuthEmulator(a,'http://127.0.0.1:9099',{disableWarnings:true})}return a};
const cred=()=>{const q=JSON.parse(localStorage.getItem('__quem')||'null');if(!q){const e=new Error('x');e.code='auth/popup-closed-by-user';throw e}return A.GoogleAuthProvider.credential(JSON.stringify({sub:q.sub,email:q.email,email_verified:true,name:q.nome}))};
export const signInWithPopup=async au=>A.signInWithCredential(au,cred());export const linkWithPopup=async u=>A.linkWithCredential(u,cred());"""%(G,G)
FS="""export * from '%sreal/firebase-firestore.js';import * as S from '%sreal/firebase-firestore.js';let f=null;
export const getFirestore=app=>{if(!f){f=S.getFirestore(app);S.connectFirestoreEmulator(f,'127.0.0.1',PORTA_FS)}return f};
window.__neg=JSON.parse(sessionStorage.getItem('__neg')||'[]');const nota=(k,g)=>async(...a)=>{const p=a[0].path||(a[0]._query&&a[0]._query.path.toString());try{const r=await g(...a);(window.__pd=window.__pd||[]).push([k,p,r&&r.size!==undefined?Math.max(1,r.size):1]);return r}catch(e){window.__neg.push([k,p,e.code]);sessionStorage.setItem('__neg',JSON.stringify(window.__neg));throw e}};
export const setDoc=nota('grava',S.setDoc),deleteDoc=nota('apaga',S.deleteDoc),getDoc=nota('le',S.getDoc),getDocs=nota('lista',S.getDocs),getDocsFromServer=nota('lista',S.getDocsFromServer),getCountFromServer=nota('conta',S.getCountFromServer);"""%(G,G)
class Cel:
    """um celular com o relógio de verdade; as mesmas funções do Aparelho dos outros testes"""
    def __init__(s,nav,E,quem=None,w=390,h=844):s.nav=nav;s.E=E;s.quem=quem;s.w=w;s.h=h;s.erros=[]
    async def liga(s,ls=None,url=U,espera=9000):
        s.c=await s.nav.new_context(viewport={'width':s.w,'height':s.h},locale='pt-BR',timezone_id='America/Sao_Paulo',is_mobile=True,has_touch=True);p=s.p=await s.c.new_page();p.set_default_timeout(9000)
        p.on('pageerror',lambda e:s.erros.append('ERRO '+str(e)[:300]));p.on('console',lambda m:s.erros.append('CONSOLE '+m.text[:300]) if m.type=='error' and 'net::' not in m.text and '403' not in m.text and '400' not in m.text else None)
        async def fb(r):
            u=r.request.url;f=u.split('/')[-1];b=AUTH if u.endswith('10.12.2/firebase-auth.js') else FS.replace('PORTA_FS',str(s.E.porta)) if u.endswith('10.12.2/firebase-firestore.js') else open(f'{FBJS}/{f}',encoding='utf8').read()
            await r.fulfill(content_type='text/javascript',headers={'Access-Control-Allow-Origin':'*'},body=b)
        async def pag(r):
            if videos_teste.arquivo(r.request.url):return await r.fulfill(path=videos_teste.arquivo(r.request.url))
            if '/index.html' not in r.request.url:return await r.continue_()
            q=await r.fetch();t=videos_teste.poe((await q.text()).replace("const APP_V='","window.__X=__c=>eval(__c);const APP_V='",1));await r.fulfill(response=q,body=t)
        async def idp(r):  # a janela do Google pede de volta a credencial; sem isso, quem já tem conta não entra num celular novo
            d=json.loads(r.request.post_data or '{}');d['returnIdpCredential']=True;await r.continue_(post_data=json.dumps(d))
        await s.c.route('**/accounts:signInWithIdp*',lambda r:idp(r) if r.request.method=='POST' else r.continue_())
        await s.c.route('https://www.gstatic.com/firebasejs/**',fb);await s.c.route('https://fonts.googleapis.com/**',lambda r:r.fulfill(content_type='text/css',body=CSS));await s.c.route('http://localhost:*/**',pag)
        ini={**(ls or {}),'__quem':json.dumps(s.quem) if s.quem else ''};await p.add_init_script("if(!sessionStorage.getItem('__t')){sessionStorage.setItem('__t',1);const o=%s;for(const k in o)if(o[k])localStorage.setItem(k,o[k])}"%json.dumps(ini))
        await p.goto(url);await s.passa(espera);return s
    async def passa(s,ms=900,v=1):await s.p.wait_for_timeout(ms)
    async def js(s,x,a=None):return await s.p.evaluate(x,a) if a is not None else await s.p.evaluate(x)
    async def x(s,c):return await s.p.evaluate('c=>window.__X(c)',c)
    async def espera(s,cond,t=12000,arg=None):
        try:await s.p.wait_for_function(cond,arg=arg,timeout=t);return True
        except Exception:return False
    async def limpa(s):await s.js("document.querySelectorAll('.modal.on,.sheet.on,#an.on,#tour.on,#pvc-sh.on').forEach(e=>e.classList.remove('on'))")
    async def vai(s,k):await s.js("k=>{const b=document.createElement('button');b.dataset.go=k;document.body.append(b);b.click();b.remove()}",k);await s.passa(500)
    async def S(s):return await s.js("JSON.parse(localStorage.getItem('cig-v1')||'null')")
    async def foto(s,n,**k):await s.p.screenshot(path=f'{FORA}/{n}.png',**k)
async def segue(a,n=16):
    """fecha as janelas de boas-vindas"""
    for _ in range(n):
        e=await a.js("()=>({t:!!document.querySelector('#tour.on'),m:!!document.querySelector('#modal.on')&&document.getElementById('m-names').hidden,an:!!document.querySelector('#an.on'),c:!document.getElementById('cal-skip').hidden})")
        if e['t']:await a.js("(document.getElementById('tr-ok')||document.querySelector('#tour .btn')).click()")
        elif e['m']:await a.js("document.getElementById('m-ok').click()")
        elif e['an']:await a.js("document.getElementById('an-x').click()")
        elif e['c']:await a.js("(document.querySelector('#cal-skip button')||document.getElementById('cal-skip')).click()")
        await a.passa(500)
async def cadastra(a,full,nome,user,g,usado=None):
    """primeiro acesso inteiro, pela tela de entrada"""
    await a.js("document.getElementById('gt-new').click()");await a.passa(400);await a.js("document.getElementById('gt-ck').closest('label').click()");await a.passa(300);await a.js("document.getElementById('gt-go').click()")
    if not await a.espera("()=>document.querySelector('#modal.on')&&!document.getElementById('m-names').hidden",20000):return False
    await a.js("([f,n,u,g])=>{const S=(i,v)=>{const e=document.getElementById(i);e.value=v;e.dispatchEvent(new Event('input',{bubbles:true}))};S('m-full',f);S('m-in',n);S('m-user',u);S('m-nasc','2000-05-05');document.querySelector(`#m-gn [data-gn=${g}]`).click()}",[full,nome,usado or user,g]);await a.passa(2500)
    if usado:
        a.aviso=await a.espera("()=>/já existe/.test(document.getElementById('m-names').innerText)",6000);await a.js("u=>{const e=document.getElementById('m-user');e.value=u;e.dispatchEvent(new Event('input',{bubbles:true}))}",user);await a.passa(2500)
    await a.js("document.getElementById('m-ok').click()");await a.passa(4000);await segue(a);return True
async def entra(a):
    """Eu já tenho uma conta"""
    await a.js("document.getElementById('gt-have').click()");await a.passa(500);await a.js("document.getElementById('gt-ck').closest('label').click()");await a.passa(300);await a.js("document.getElementById('gt-go').click()")
LST="[...document.querySelectorAll('#pvc-b .pvc-it')].map(e=>[e.id.slice(4),+((e.querySelector(':scope>.pvc-bd>.pvc-a [data-pvl] span')||{}).textContent||0),(e.querySelector(':scope>.pvc-bd>.pvc-a [data-pvl]')||{getAttribute:()=>''}).getAttribute('aria-pressed')])"
async def comenta(a):
    await a.limpa();await a.vai('hoje');await a.espera("()=>document.querySelector('#pvso [data-pvs=cm]')&&!document.getElementById('pvso').hidden",15000);await cl(a,'#pvso [data-pvs=cm]',300);return await a.espera("()=>document.querySelectorAll('#pvc-b .pvc-it').length>0||/Ainda não/.test(document.getElementById('pvc-b').innerText)",15000)
async def main():
    C=Conta();E=Emul(porta=int(os.environ.get('PFS','8085')),generico=False)
    try:urllib.request.urlopen(urllib.request.Request(f'http://127.0.0.1:9099/emulator/v1/projects/{PROJ}/accounts',method='DELETE',headers={'Authorization':'Bearer owner'}))
    except Exception as e:raise SystemExit('o simulador de contas não está no ar (porta 9099): '+str(e))
    doc=lambda p:E.get(p,'dono')[1];col=lambda p,W=[]:E.lista(p,W,'dono')[1]
    ANA={'sub':'g-ana','email':'ana@exemplo.com','nome':'Ana Souza'};BRU={'sub':'g-bru','email':'bruno@exemplo.com','nome':'Bruno Lima'};ROG={'sub':'g-dono','email':ADMIN['email'],'nome':'Dono'}
    async with async_playwright() as pw:
        nav=await pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--disable-features=LocalNetworkAccessChecks,LocalNetworkAccessChecksWebRTC']);A=await Cel(nav,E,ANA).liga();C.ok('abre na tela de entrada',await A.js("!document.getElementById('gate').hidden"));C.ok('biblioteca oficial carregada',await A.js("!!window.FBX&&!!FBX.orderBy&&!!FBX.limit&&!!FBX.count"))
        C.ok('Ana faz o cadastro',await cadastra(A,'Ana Maria Souza','Ana','ana.souza','F'),await A.js("document.getElementById('gt-msg').textContent"));uA=await A.x('fbUser.uid');C.ok('entrou com a conta Google',await A.x("!fbUser.isAnonymous"))
        B=await Cel(nav,E,BRU).liga();C.ok('Bruno faz o cadastro (tentou antes o @ da Ana)',await cadastra(B,'Bruno Lima','Bruno','brunolima','M','ana.souza') and B.aviso,B.aviso);uB=await B.x('fbUser.uid')
        await A.passa(6000);C.ok('@ gravados',doc('usuarios/ana.souza')=={**(doc('usuarios/ana.souza') or {}),'uid':uA} and (doc('usuarios/brunolima') or {}).get('uid')==uB,[doc('usuarios/ana.souza'),doc('usuarios/brunolima')])
        m=doc('members/'+uA) or {};C.ok('registro do painel, sem a data de nascimento',m.get('nome')=='Ana Maria Souza' and m.get('faixa')=='25a34' and 'nasc' not in m and m.get('conta')=='google',m)
        await A.x("save('progress',100)");await A.x("S.notes[0]='Minha anotação';saveLocal();clPush()");await A.passa(3000);bk=doc('backups/'+uA);C.ok('backup gravado',bool(bk) and bk['data'].startswith('CIG2:'),bk and str(bk)[:80]);C.ok('estado do backup na tela',await A.js("document.getElementById('cl-txt').textContent.startsWith('Backup ativo')"),await A.js("document.getElementById('cl-txt').textContent"))
        # comentários: 70 já no banco, com respostas e curtidas
        VD='palavra-2026-12-14';P=f'palavras/{VD}/';t0=int(time.time()*1000)-9e6;r=random.Random(3);W=[];D={}
        for i in range(70):
            d={'uid':f'u{i%30}','nome':f'P{i%30}','user':f'pessoa{i%30}','texto':f'Comentário {i}','at':int(t0+i*60000)}
            if i>8 and r.random()<.35:pai=f'k{r.randrange(i):03d}';d.update(pai=pai,raiz=D[pai].get('raiz') or pai)
            D[f'k{i:03d}']=d;W.append((P+f'comentarios/k{i:03d}',d))
            for j in r.sample(range(30),r.randrange(0,5)):W.append((P+f'ccurtidas/k{i:03d}_u{j}',{'cid':f'k{i:03d}','at':1}))
        from emul import enc
        for i in range(0,len(W),200):E.pede('POST',E.BASE+':commit',{'writes':[{'update':{'name':E.NOME+'/'+p,'fields':{k:enc(v) for k,v in d.items()}}} for p,d in W[i:i+200]]},'dono')
        real=lambda c:sum(1 for p,d in W if p.startswith(P+'ccurtidas/') and d['cid']==c)
        C.ok('abre os comentários',await comenta(A));await A.passa(2500);L=await A.js(LST);C.ok('vêm os mais recentes, com o botão dos anteriores',25<=len(L)<70 and await A.js("!!document.getElementById('pvc-an')"),len(L));C.ok('curtidas certas',all(x[1]==real(x[0]) for x in L),[x for x in L if x[1]!=real(x[0])][:4]);await A.foto('real-1');n=0
        while await A.js("!!document.getElementById('pvc-an')") and n<9:q=len(L);await cl(A,'#pvc-an',200);await A.espera("q=>document.querySelectorAll('#pvc-b .pvc-it').length>q||!document.getElementById('pvc-an')",9000,q);await A.passa(1200);L=await A.js(LST);n+=1
        C.ok(f'anteriores até o começo ({n} vezes)',sorted(x[0] for x in L)==sorted(D),[len(L),len(D)]);C.ok('todas as curtidas certas',all(x[1]==real(x[0]) for x in L),[x for x in L if x[1]!=real(x[0])][:4])
        # Bruno abre antes; Ana comenta; Bruno reabre e vê (consulta só dos novos)
        await comenta(B);await B.passa(1500);await B.js("document.getElementById('pvc-x').click()");await poe(A,'#pvc-t','Palavra abençoada, irmãos! 🙏');await cl(A,'#pvc-go',2500);meu=[i for i,d in col(P+'comentarios') if d['uid']==uA];C.ok('comentário da Ana gravado',len(meu)==1,[len(meu),await toast(A)]);cid=meu[0]
        await B.x('PVS.jt=0;PVS.at=0');await comenta(B);await B.passa(1500);C.ok('Bruno vê o comentário novo',cid in [x[0] for x in await B.js(LST)]);await cl(B,f'[data-pvl="{cid}"]',2000);C.ok('Bruno curte',doc(P+f'ccurtidas/{cid}_{uB}') is not None and [x for x in await B.js(LST) if x[0]==cid][0][1:]==[1,'true'],await toast(B))
        await cl(B,f'[data-pvp="{cid}"]',500);await poe(B,'#pvc-rt','@ana.souza amém!');await cl(B,'#pvc-rgo',2500);rp=[(i,d) for i,d in col(P+'comentarios') if d['uid']==uB];C.ok('Bruno responde',len(rp)==1 and rp[0][1]['pai']==cid,[rp,await toast(B)]);await A.x("clLs('cig-nt-f','');ntFetch()");await A.passa(2000);C.ok('Ana recebe os dois avisos',sorted(await A.x("NT.map(n=>n.tipo)"))==['curtida','resposta'],await A.x('NT'))
        await cl(B,f'[data-pvl="{cid}"]',2000);C.ok('descurtir apaga a curtida e o aviso',doc(P+f'ccurtidas/{cid}_{uB}') is None and doc(f'notificacoes/{uA}/itens/c_{cid}_{uB}') is None)
        # curtida que já existia na conta (lista do aparelho apagada): a regra recusa e o app acerta
        await cl(B,f'[data-pvl="{cid}"]',2000);await B.x("S.ccl=[];saveLocal();PVS.ce=new Set();PVS.cn['%s']=[1,Date.now()];rPvc()"%cid);await cl(B,f'[data-pvl="{cid}"]',3000);C.ok('curtir de novo em outro celular',[x for x in await B.js(LST) if x[0]==cid][0][1:]==[1,'true'],[[x for x in await B.js(LST) if x[0]==cid],await toast(B)])
        await cl(A,'#pvso [data-pvs=lk]',1800) if await A.js("(()=>{document.getElementById('pvc-x').click();return true})()") else 0;C.ok('Ana curte o vídeo',doc(P+'curtidas/'+uA) is not None)
        # painel do dono
        R=await Cel(nav,E,ROG).liga(url=U+'#painel');await R.passa(1500);await entra(R);C.ok('dono entra no painel',await R.espera("()=>/pessoas? registradas?/.test(document.getElementById('ad-k').innerText)",20000),[await R.js("document.getElementById('gate').hidden"),await R.js("document.getElementById('gt-msg').textContent"),await R.x('fbUser&&fbUser.email===ADMIN_EMAIL'),(await R.js("document.getElementById('v-adm').innerText"))[:200]]);C.ok('vê as duas pessoas','2' in await R.js("document.querySelector('#ad-k b').textContent"));await R.foto('real-2')
        # suporte, com resposta
        await A.limpa();await A.vai('sug');await cl(A,'[data-st=problema]');await poe(A,'#sg-x','O som não toca no meu celular.');await cl(A,'#sg-go',3000);F=col('feedback');C.ok('mensagem ao suporte',len(F)==1 and F[0][1]['uid']==uA,[F,await toast(A)]);sid=F[0][0]
        await R.vai('admsg');await R.espera("i=>!!document.querySelector(`[data-mgr=\"${i}\"]`)",12000,sid);await cl(R,f'[data-mgr="{sid}"]',500);await poe(R,f'[data-mgw="{sid}"] textarea','Tire o celular do silencioso.');await cl(R,f'[data-mgs="{sid}"]',2000);C.ok('dono responde',(doc('feedback/'+sid) or {}).get('resp')=='Tire o celular do silencioso.',doc('feedback/'+sid));await A.x('sgFetch(true)');await A.passa(2000);await A.vai('sug');await A.passa(700);C.ok('Ana lê a resposta','silencioso' in await A.js("document.getElementById('v-sug').innerText"))
        # oração anônima, lida pelo dono, com aviso
        async def pede(tema,tx,anon):
            await A.limpa();await A.vai('hoje');await A.js("document.querySelector('#h-po button,#h-po').click()");await A.passa(700);await A.js("t=>[...document.querySelectorAll('#po-sh button')].find(e=>e.innerText.trim().startsWith(t)).click()",tema);await poe(A,'#po-tx',tx);await cl(A,f'#po-sh [data-poan="{1 if anon else 0}"]',200);await A.js("(()=>{const c=document.getElementById('po-cs');if(c&&!c.checked)c.click()})()");await cl(A,'#po-go',3000)
        await pede('Saúde','Pela saúde da minha avó.',True);O=col('oracoes');C.ok('pedido anônimo sem nada de quem pediu',len(O)==1 and not({'uid','nome','apelido','user'}&set(O[0][1])),[O,await toast(A)]);await R.vai('adpo');await R.passa(3000);oid=O[0][0];await cl(R,f'[data-poa=lido][data-pid="{oid}"]',2000);C.ok('dono marca como lido',doc('oracoes/'+oid)['status']=='lido',doc('oracoes/'+oid));await A.x('poSyncAt=0;poSync()');await A.passa(2500);C.ok('Ana vê que foi lido',(await A.x('S.po.map(p=>p.st)'))==['lido'],await A.x('S.po'))
        await A.limpa();await A.vai('hoje');await A.js("document.querySelector('#h-po button,#h-po').click()");await A.passa(700);await A.js("[...document.querySelectorAll('#po-sh button')].find(e=>/meus pedidos/i.test(e.innerText)).click()");await A.passa(500);await A.js("[...document.querySelectorAll('#po-sh button')].find(e=>/situação/i.test(e.innerText)).click()");await A.passa(400);await cl(A,'[data-posk=melhora]',300);await cl(A,'#ps-go',2500);C.ok('situação do pedido anônimo',doc('oracoes/'+oid).get('sit')=='melhora' and 'uid' not in doc('oracoes/'+oid),[doc('oracoes/'+oid),await toast(A)])
        await R.x('loadPo()');await R.passa(2500);await R.js("(()=>{const b=[...document.querySelectorAll('#v-adpo button')].find(e=>/^Situação/.test(e.innerText.trim()));if(b)b.click()})()");await R.passa(500);await cl(R,f'[data-poa=visto][data-pid="{oid}"]',2000);await A.x('poSyncAt=0;poSync()');await A.passa(2500);C.ok('Ana vê a mensagem vista',(await A.x('S.po.map(p=>p.sitV)'))==[1],await A.x('S.po'))
        # silenciar: a Ana deixa de comentar
        await R.x(f"mdAbrir('silencio','{uA}','Ana Maria Souza')");await R.passa(500);await poe(R,'#md-sh textarea','Teste de silenciamento');await cl(R,'#md-go',1200);await R.js("document.querySelector('#modal.on')&&document.getElementById('m-ok').click()");await R.passa(2000);C.ok('silenciamento gravado',(doc('moderacao/'+uA) or {}).get('tipo')=='silencio',doc('moderacao/'+uA));await A.x('modFetch(true)');await A.passa(2500);await A.limpa();await comenta(A);C.ok('campo de comentar some',await A.js("!(document.getElementById('pvc-t')&&document.getElementById('pvc-t').offsetParent)"))
        # celular novo, mesma conta
        await A.x('clPush()');await A.passa(2500);D2=await Cel(nav,E,ANA).liga();await entra(D2);C.ok('celular novo recebe os dados',await D2.espera("()=>/Minha anotação/.test(localStorage.getItem('cig-v1')||'')",25000),await D2.js("(localStorage.getItem('cig-v1')||'').slice(0,200)"));C.ok('é a mesma conta',await D2.x('fbUser.uid')==uA);await segue(D2,6);await comenta(D2);await D2.passa(2000);C.ok('celular novo: comentário dela aparece como dela',await D2.js("c=>!!document.querySelector(`[data-pvd=\"${c}\"]`)",cid));C.ok('celular novo: vídeo curtido',await D2.x('PVS.eu')==True,await D2.x('PVS.eu'))
        # os dois celulares da Ana: o que um grava chega ao outro na próxima abertura
        await D2.x("S.notes[1]='Do celular novo';clSujo();saveLocal();clPush()");await D2.passa(3000);await A.p.reload();await A.passa(12000);C.ok('o outro celular recebe a novidade',(await A.S())['notes'].get('1')=='Do celular novo' and (await A.S())['notes'].get('0')=='Minha anotação',(await A.S())['notes']);await segue(A,6)
        # fotos do Púlpito no backup (26/12/2026): envio, outro celular, remoção e fim do backup
        from PIL import Image;im=Image.frombytes('RGB',(1500,1100),os.urandom(1500*1100*3));im.save('/tmp/w_foto.jpg',quality=90)
        await A.limpa();await A.x("(S.sermons=[{id:'sft',t:'Sermão com foto',b:'João 3:16',tp:['Um'],n:'',at:Date.now(),up:Date.now()}],saveLocal(),openSer('sft'),1)");await A.passa(700);await A.p.set_input_files('#se-ff','/tmp/w_foto.jpg');C.ok('foto do Púlpito vai para a conta',await A.espera("()=>/Guardada no backup/.test(document.getElementById('se-fs').innerText)",40000),await A.js("document.getElementById('se-fs').innerText"));FT=(await A.S())['sermons'][0]['fo'][0];X=doc(f'backups/{uA}/fotos/{FT}');C.ok('com até 300 KB',X is not None and 1000<len(X['d'])<=400000,X and len(X['d']))
        await D2.p.reload();await D2.passa(12000);await D2.limpa();await segue(D2,6);C.ok('a foto chega ao outro celular',await D2.espera("()=>/Sermão com foto/.test(localStorage.getItem('cig-v1')||'')",25000) and await D2.x("(async()=>{for(let k=0;k<25;k++){if(await FDB.get('%s'))return true;await new Promise(r=>setTimeout(r,1000))}return false})()"%FT))
        await A.x("(S.sermons=S.sermons.filter(x=>{x.fo.forEach(f=>fotoDel(f));return false}),clSujo(),saveLocal(),clPush())")
        for _ in range(20):
            if doc(f'backups/{uA}/fotos/{FT}') is None:break
            await A.passa(1000)
        C.ok('apagada do Púlpito, sai da conta',doc(f'backups/{uA}/fotos/{FT}') is None);await A.x("document.getElementById('ser').classList.remove('on')")
        # sem internet: avisa e volta sozinho
        await B.limpa();await B.c.set_offline(True);await B.x("PVS.id=null;pvTroca('"+VD+"');PVS.ok=true;rPvc();pvcAbre();pvSoLoad('"+VD+"',true)");C.ok('sem internet: diz que não há conexão',await B.espera("()=>/Sem conexão/.test(document.getElementById('pvc-b').innerText)||document.querySelectorAll('#pvc-b .pvc-it').length>0",25000),(await B.js("document.getElementById('pvc-b').innerText"))[:200]);await B.c.set_offline(False);await B.passa(1500);await B.js("(document.querySelector('[data-pvre]')||{click(){}}).click()");C.ok('volta com a internet',await B.espera("()=>document.querySelectorAll('#pvc-b .pvc-it').length>=25",45000),await B.js("document.getElementById('pvc-b').innerText.slice(0,200)"))
        # sinal que cai no meio do envio: o app desiste, a pessoa tenta de novo e o comentário não duplica
        FR='Enviado com a internet fraca';corta=lambda r:r.abort();await B.c.route(f'http://127.0.0.1:{E.porta}/**',corta);await poe(B,'#pvc-t',FR);await cl(B,'#pvc-go',15000);C.ok('sinal fraco: avisa e guarda o texto',await B.js("document.getElementById('pvc-t').value")==FR and not[1 for i,d in col(P+'comentarios') if d['texto']==FR],[await B.js("document.getElementById('pvc-t').value"),await toast(B)]);await B.foto('real-3')
        await B.c.unroute(f'http://127.0.0.1:{E.porta}/**',corta);await cl(B,'#pvc-go',30000);L=[i for i,d in col(P+'comentarios') if d['texto']==FR];C.ok('sinal de volta: um comentário só',len(L)==1 and await B.js("document.getElementById('pvc-t').value")=='',[L,await B.js("document.getElementById('pvc-t').value")]);C.ok('e aparece uma vez na lista, sem aviso de erro',await B.js("t=>[...document.querySelectorAll('#pvc-b .pvc-it')].filter(e=>e.innerText.includes(t)).length",FR)==1 and 'possível' not in(await toast(B) or ''),await toast(B))
        # apagar o comentário tira da barra
        await A.limpa();await A.x("PVS.jt=0;PVS.at=0");await comenta(A);await A.passa(1500);await cl(A,f'[data-pvd="{cid}"]',700);await A.js("document.getElementById('m-ok').click()");await A.passa(2500);C.ok('Ana apaga o próprio comentário',doc(P+'comentarios/'+cid) is None,await toast(A))
        # bloqueio: tela própria e nada mais é gravado; sair volta para a entrada, sem registrar ninguém
        await R.x(f"mdAbrir('bloqueio','{uB}','Bruno Lima')");await R.passa(500);await poe(R,'#md-sh textarea','Teste de bloqueio');await cl(R,'#md-go',1200);await R.js("document.querySelector('#modal.on')&&document.getElementById('m-ok').click()");await R.passa(2000);await B.x('modFetch(true)');await B.passa(2500);C.ok('Bruno vê a tela de bloqueio',await B.js("(()=>{const e=document.getElementById('blq');return !!e&&!!e.offsetHeight})()"));C.ok('bloqueado não grava comentário',await B.x("FBX.setDoc(FBX.doc(FBX.fs,'palavras','%s','comentarios','zz'),{uid:fbUser.uid,nome:'Bruno',user:'brunolima',texto:'Oi, gente',at:Date.now()}).then(()=>'gravou').catch(e=>e.code)"%VD)=='permission-denied');n0=len(col('members'))
        await D2.limpa();await D2.x('ctSai()');await D2.passa(9000);C.ok('sair volta para a tela de entrada',await D2.js("!document.getElementById('gate').hidden"));C.ok('sair não cria registro novo',len(col('members'))==n0,[m[0] for m in col('members')])
        # pedidos recusados: só os que o teste provocou
        PV=[];PROV=[(P+f'ccurtidas/{cid}_{uB}','permission-denied'),(P+'comentarios/zz','permission-denied')]
        for n,a in(('Ana',A),('Bruno',B),('dono',R),('celular novo',D2)):
            N=[x for x in(await a.js('window.__neg||[]')) if (x[1],x[2]) not in PROV and x[2]!='unavailable' and not(x[2]=='permission-denied' and x[1].split('/')[-1] in L)];C.ok('nenhum pedido recusado sem querer: '+n,not N,N[:6]);PV+=[x[1] for x in(await a.js('window.__neg||[]')) if (x[1],x[2]) in PROV]
        C.ok('e as provocadas foram anotadas',set(PV)=={x[0] for x in PROV},PV)
        for n,a in(('Ana',A),('Bruno',B),('dono',R),('celular novo',D2)):C.ok('sem erro de código: '+n,not a.erros,a.erros[:4])
        await nav.close()
    E.fecha();C.fim()
if __name__=='__main__':asyncio.run(main())
