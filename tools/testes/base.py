"""Base dos testes do Connect in God: navegador simulado, relógio controlado e Firebase de mentira.
O app roda sem nenhuma alteração: só os endereços do Google (Firebase e fontes) são respondidos daqui."""
import asyncio,json,base64,datetime,copy,re,os,time
from playwright.async_api import async_playwright
import videos_teste
AQUI=os.path.dirname(os.path.abspath(__file__));RAIZ=os.environ.get('RAIZ') or os.path.abspath(AQUI+'/../..');FORA=os.environ.get('FORA','/tmp/t');os.makedirs(FORA,exist_ok=True)
PORTA=int(os.environ.get('PORTA','8131'));U=f'http://localhost:{PORTA}/index.html'
def _b64(f):
    try:return base64.b64encode(open(os.path.join(AQUI,'fontes',f),'rb').read()).decode()
    except FileNotFoundError:raise SystemExit('Rode antes: tools/testes/prepara.sh')
CSS=''.join("@font-face{font-family:Outfit;font-weight:%d;src:url(data:font/woff2;base64,%s)}"%(w,_b64(f'outfit-latin-{w}-normal.woff2')) for w in (400,500,600,700,800))
CSS+=''.join("@font-face{font-family:Literata;font-weight:%d;src:url(data:font/woff2;base64,%s)}"%(w,_b64(f'literata-latin-{w}-normal.woff2')) for w in (400,600))
CSS+="@font-face{font-family:Literata;font-weight:400;font-style:italic;src:url(data:font/woff2;base64,%s)}"%_b64('literata-latin-400-italic.woff2')
FB_APP="export const initializeApp=c=>({c});"
FB_AUTH="""const W=window,st=W.__FBA=W.__FBA||{u:null,cb:[],cur:null};
const pub=u=>u&&{uid:u.uid,email:u.email||null,displayName:u.displayName||null,isAnonymous:!!u.isAnonymous,photoURL:null,getIdToken:async()=>'x'};
const auth={get currentUser(){return st.cur}};let pronto=null;
const ini=()=>pronto=pronto||W.__fbAuth('quem').then(u=>{st.cur=pub(u)});
const troca=u=>{st.cur=pub(u);st.cb.forEach(f=>f(st.cur));return {user:st.cur}};
export const getAuth=()=>auth;
export const onAuthStateChanged=(a,f)=>{st.cb.push(f);ini().then(()=>f(st.cur));return()=>{st.cb=st.cb.filter(x=>x!==f)}};
const err=r=>{const e=new Error(r.code);e.code=r.code;if(r.cred)e.customData={cred:r.cred};throw e};
const vai=async m=>{const r=await W.__fbAuth(m);if(r&&r.code)err(r);return troca(r)};
export const signInAnonymously=()=>vai('anon'),signInWithPopup=()=>vai('google'),linkWithPopup=()=>vai('liga'),signInWithCredential=()=>vai('google'),signOut=()=>vai('sai');
export class GoogleAuthProvider{setCustomParameters(){}addScope(){}static credentialFromError(){return {ok:1}}static credentialFromResult(){return {ok:1}}}"""
FB_FS="""const W=window;let n=0;
const novo=()=>Array.from(crypto.getRandomValues(new Uint8Array(20)),b=>'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789'[b%62]).join('');
export const getFirestore=()=>({fs:1});
export const collection=(b,...p)=>({t:'c',path:(b.path?[b.path]:[]).concat(p).join('/')});
export const doc=(b,...p)=>{const path=(b.path?[b.path]:[]).concat(p.length?p:b.t==='c'?[novo()]:[]).join('/');return {t:'d',path,id:path.split('/').pop()}};
export const where=(f,op,v)=>({f,op,v}),orderBy=(f,d)=>({or:f,d:d||'asc'}),limit=n=>({lim:n});export const query=(c,...w)=>({t:'q',path:c.path,w:(c.w||[]).concat(w)});
const op=async(k,...a)=>{const r=await W.__fbDb(k,JSON.stringify(a),Date.now());if(r&&r.erro){const e=new Error('Missing or insufficient permissions.');e.code=r.erro;e.name='FirebaseError';throw e}return r};
const snap=(id,d,path)=>({id,exists:()=>d!==null&&d!==undefined,data:()=>d===null?undefined:JSON.parse(JSON.stringify(d)),ref:{t:'d',path,id},metadata:{fromCache:false}});
export const getDoc=async r=>snap(r.id,(await op('get',r.path)).d,r.path);
export const setDoc=async(r,d,o)=>{await op('set',r.path,d,!!(o&&o.merge),o&&o.mergeFields||null)};
export const deleteDoc=async r=>{await op('del',r.path)};
export const getDocs=async q=>{const L=(await op('lista',q.path,q.w||[])).L.map(([id,d])=>snap(id,d,q.path+'/'+id));return {docs:L,size:L.length,empty:!L.length,forEach:f=>L.forEach(f),metadata:{fromCache:false}}};
export const getDocsFromServer=getDocs,getCountFromServer=async q=>{const n=(await op('conta',q.path,q.w||[])).n;return {data:()=>({count:n})}};"""
class Banco:
    """Firestore de mentira, dividido entre vários aparelhos. regra(uid, usuario, op, caminho, novo, velho, banco) pode recusar."""
    def __init__(s,regra=None):s.d={};s.regra=regra;s.log=[];s.contas={};s.fora=False;s.negados=[];s._t=None
    def agora(s):return s._t if s._t else int(time.time()*1000)
    def _ok(s,u,o,p,novo=None):
        s.log.append((u and u['uid'],o,p))
        if s.regra is None:return True
        return s.regra(u,o,p,novo,s.d.get(p),s)
    def fala(s,u,k,a):
        if s.fora:return {'erro':'unavailable'}
        p=a[0]
        if k=='get':return {'d':s.d.get(p)} if s._ok(u,'get',p) else {'erro':'permission-denied'}
        if k=='set':
            novo=a[1]
            if a[2] and p in s.d:novo={**s.d[p],**novo}
            if not s._ok(u,'update' if p in s.d else 'create',p,novo):return {'erro':'permission-denied'}
            s.d[p]=json.loads(json.dumps(novo));return {'ok':1}
        if k=='del':
            if not s._ok(u,'delete',p):return {'erro':'permission-denied'}
            s.d.pop(p,None);return {'ok':1}
        if k in('lista','conta'):
            L=[];n=p.count('/')+1;OP={'==':lambda x,y:x==y,'>':lambda x,y:isinstance(x,(int,float)) and x>y,'<':lambda x,y:isinstance(x,(int,float)) and x<y}
            W=[w for w in a[1] if 'f' in w];O=[w for w in a[1] if 'or' in w];T=[w['lim'] for w in a[1] if 'lim' in w]
            for q,v in list(s.d.items()):
                if q.startswith(p+'/') and q.count('/')==n and all(OP[w['op']](v.get(w['f']),w['v']) for w in W):L.append([q.split('/')[-1],v])
            for w in O:L=sorted([x for x in L if w['or'] in x[1]],key=lambda x:x[1][w['or']],reverse=w['d']=='desc')
            if T:L=L[:T[0]]
            if s.regra is not None:
                if not s.regra(u,'list',p,{'where':W},None,s):return {'erro':'permission-denied'}
            s.log.append((u and u['uid'],'list',p));return {'n':len(L)} if k=='conta' else {'L':L}
GOOGLE={'uid':'uTESTE0000000000000000000001','email':'teste@gmail.com','displayName':'Teste Silva'}
ADMIN={'uid':'uADMIN0000000000000000000001','email':'rogeroliveira1243@gmail.com','displayName':'Roger Oliveira'}
class Aparelho:
    """Um celular: contexto próprio do navegador, com a sua conta e os seus dados guardados."""
    def __init__(s,nav,banco,conta=None,w=390,h=844,tema='light',google=GOOGLE,escala=2,movel=True):
        s.nav=nav;s.banco=banco;s.conta=conta;s.google=google;s.w=w;s.h=h;s.tema=tema;s.erros=[];s.faltou=[];s.escala=escala;s.movel=movel;s.sem_rede=False;s.gancho=True;s.sinal=False;s.versao=None;s.ua=None
    async def liga(s,quando,dados=None,extra=None,url=U,espera=9,antes=None):
        s.c=await s.nav.new_context(viewport={'width':s.w,'height':s.h},device_scale_factor=s.escala,color_scheme=s.tema,locale='pt-BR',timezone_id='America/Sao_Paulo',is_mobile=s.movel,has_touch=s.movel,**({'user_agent':s.ua} if s.ua else {}))
        p=s.p=await s.c.new_page();p.set_default_timeout(6000);p.set_default_navigation_timeout(25000)
        p.on('pageerror',lambda e:s.erros.append('ERRO '+str(e)[:300]));p.on('console',lambda m:s.erros.append('CONSOLE '+m.text[:300]) if m.type=='error' and 'net::' not in m.text and 'ERR_FAILED' not in m.text else None)
        await s.c.expose_function('__fbAuth',s._auth);await s.c.expose_function('__fbDb',s._db)
        await s.c.route('**/*',s._rota)
        await p.clock.install(time=datetime.datetime.fromisoformat(quando))
        ini={} if dados is None else {'cig-v1':json.dumps(dados)}
        ini.update({'cig-tour27':'1','cig-tour':'1','cig-intro':'1'} if dados is not None else {});ini.update(extra or {})
        await p.add_init_script("if(!sessionStorage.getItem('__t')){sessionStorage.setItem('__t',1);const o=%s;for(const k in o)localStorage.setItem(k,o[k])}"%json.dumps(ini))
        if antes:await p.add_init_script(antes)
        await p.goto(url);await s.passa(espera*1000,espera);return s
    async def _rota(s,r):
        u=r.request.url
        if s.sem_rede:return await r.abort()
        if 'fonts.googleapis' in u:return await r.fulfill(content_type='text/css',body=CSS)
        if 'firebase-app.js' in u:return await r.fulfill(content_type='text/javascript',headers={'Access-Control-Allow-Origin':'*'},body=FB_APP)
        if 'firebase-auth.js' in u:return await r.fulfill(content_type='text/javascript',headers={'Access-Control-Allow-Origin':'*'},body=FB_AUTH)
        if 'firebase-firestore.js' in u:return await r.fulfill(content_type='text/javascript',headers={'Access-Control-Allow-Origin':'*'},body=FB_FS)
        if s.versao and '/version.json' in u:return await r.fulfill(json={'v':s.versao})  # versão nova no site: o app recarrega sozinho
        if videos_teste.arquivo(u):return await r.fulfill(path=videos_teste.arquivo(u))
        if s.gancho and 'localhost' in u and '/index.html' in u:
            q=await r.fetch();t=videos_teste.poe((await q.text()).replace("const APP_V='","window.__X=__c=>eval(__c);const APP_V='",1));return await r.fulfill(response=q,body=t)
        if 'localhost' in u or u.startswith(('data:','blob:')):
            return await r.continue_()
        if 'fonts.gstatic' not in u:s.faltou.append(u[:120])
        await r.abort()
    async def _db(s,k,a,t=None):
        while s.sinal:await asyncio.sleep(.03)  # sem sinal: o pedido fica na fila, como no Firestore de verdade
        s.banco._t=t;return s.banco.fala(s.conta,k,json.loads(a))
    def _auth(s,m):
        if m=='quem':return s.conta
        if m=='anon':s.conta={'uid':'aANON%023d'%(int(time.time()*1000)%10**12),'isAnonymous':True};return s.conta
        if m=='sai':s.conta=None;return None
        if m=='liga':
            if s.google is None:return {'code':'auth/popup-closed-by-user'}
            if s.google['uid'] in s.banco.contas:return {'code':'auth/credential-already-in-use'}
            u={**s.google,'uid':s.conta['uid']} if s.conta else dict(s.google);s.banco.contas[u['uid']]=u;s.google=u;s.conta=u;return u
        if m=='google':
            if s.google is None:return {'code':'auth/popup-closed-by-user'}
            s.banco.contas[s.google['uid']]=s.google;s.conta=s.google;return s.conta
    async def passa(s,ms=900,vezes=1):
        for _ in range(vezes):
            await s.p.clock.run_for(int(ms//vezes));await s.p.wait_for_timeout(90)
    async def pula(s,ms):
        await s.p.clock.fast_forward(int(ms));await s.passa(1500,2)
    async def S(s):return await s.p.evaluate("JSON.parse(localStorage.getItem('cig-v1')||'null')")
    async def js(s,x,a=None):return await s.p.evaluate(x,a) if a is not None else await s.p.evaluate(x)
    async def x(s,c):return await s.p.evaluate('c=>window.__X(c)',c)
    async def limpa(s):await s.js("document.querySelectorAll('.modal.on,.sheet.on,#an.on,#tour.on,#pvc-sh.on,#il-3d.on').forEach(e=>e.classList.remove('on'))")
    async def vai(s,k):
        await s.js("k=>{const b=document.createElement('button');b.dataset.go=k;document.body.append(b);b.click();b.remove()}",k);await s.passa(500)
    async def foto(s,n,**k):await s.p.wait_for_timeout(150);await s.p.screenshot(path=f'{FORA}/{n}.png',**k)
def junta(fs,out,esc=.5):
    from PIL import Image
    i=[Image.open(f if f.startswith('/') else f'{FORA}/{f}.png').convert('RGB') for f in fs];w=Image.new('RGB',(sum(x.width for x in i)+20*(len(i)-1),max(x.height for x in i)),'#777');x=0
    for a in i:w.paste(a,(x,0));x+=a.width+20
    w.resize((int(w.width*esc),int(w.height*esc))).save(out if out.startswith('/') else f'{FORA}/{out}.png')
async def navegador(pw):return await pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-angle=swiftshader','--enable-unsafe-swiftshader'])

class Conta:
    def __init__(s):s.n=0;s.f=[]
    def ok(s,nome,c,x=None):
        s.n+=1
        if not c:s.f.append(nome)
        print(('  ok   ' if c else 'FALHOU ')+nome+('' if c else ' -> '+str(x)[:400]),flush=True)
    def fim(s):print(f'{s.n} conferências, {len(s.f)} falhas',s.f)
BASE_LS=lambda hoje:{'cig-acc':json.dumps({'e':'teste@gmail.com','at':1}),'cig-cloud':'1','cig-cloud-ask':'1','cig-an-periodo-de-teste-'+hoje:'1','cig-msg-'+hoje:'1','cig-ou-sil':'1'}
async def avisos(a,lim=8):
    L=[]
    for _ in range(lim):
        t=await a.js("document.querySelector('#modal.on')?document.getElementById('m-t').textContent:''")
        if not t:break
        L.append(t);await a.js("document.getElementById('m-ok').click()");await a.passa(700)
    return L
async def celular(nav,quando,D,banco=None,conta=None,ls=None,**k):
    esp=k.pop('espera',7);a=Aparelho(nav,banco or Banco(),dict(conta or GOOGLE),**k);await a.liga(quando,D,{**BASE_LS(quando[:10]),**(ls or {})},espera=esp);await a.limpa();return a
