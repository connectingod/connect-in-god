# Conta com e-mail e senha no motor do Safari (WebKitGTK): criar, esperar, confirmar, entrar e as medidas da tela. Preparo em monta.sh; simuladores ligados; rodar dentro de tools/testes/offline (python3 ../email/contawk.py).
import subprocess,sys,os,json,time,urllib.request,base64
A=os.path.abspath('.');sys.path.insert(0,os.path.abspath('../email'));import conta as C
env={k:v for k,v in os.environ.items() if 'proxy' not in k.lower()};env.update(DISPLAY=':78',GDK_BACKEND='x11',WEBKIT_DISABLE_SANDBOX_THIS_IS_DANGEROUS='1',HOME='/tmp/wkh2');os.makedirs('/tmp/wkh2',exist_ok=True)
sv=subprocess.Popen([sys.executable,'srv.py',C.R,os.path.relpath('/tmp/fbx',A)],stderr=subprocess.DEVNULL)
X=subprocess.Popen(['Xvfb',':78','-screen','0','500x950x24'],stderr=subprocess.DEVNULL);PX=subprocess.Popen([sys.executable,'px.py']);D=subprocess.Popen(['WebKitWebDriver','--port=4456'],env=env,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(2)
def w(m,p,b=None):
    r=urllib.request.Request('http://127.0.0.1:4456'+p,method=m,data=json.dumps(b).encode() if b is not None else None,headers={'Content-Type':'application/json'})
    try:return json.loads(urllib.request.build_opener(urllib.request.ProxyHandler({})).open(r,timeout=90).read())['value']
    except urllib.error.HTTPError as e:return {'erro':e.read().decode()[:300]}
try:
    C.limpa();C.privac(True)
    s=w('POST','/session',{'capabilities':{'alwaysMatch':{'acceptInsecureCerts':True,'webkitgtk:browserOptions':{'binary':A+'/mb.sh','args':['--automation']}}}});S='/session/'+s['sessionId']
    ex=lambda j:w('POST',S+'/execute/sync',{'script':'return '+j,'args':[]});foto=lambda n:open(f'/tmp/t/wk_{n}.png','wb').write(base64.b64decode(w('GET',S+'/screenshot')))
    vis=lambda k:ex(f"(()=>{{const e=document.getElementById('{k}');return !!e&&e.getClientRects().length>0}})()")
    def esp(k,t=20):
        a=time.time()
        while time.time()-a<t:
            if vis(k) is True:return True
            time.sleep(.3)
        return False
    cl=lambda k:ex(f"document.getElementById('{k}').click()");por=lambda k,v:ex(f"(()=>{{const e=document.getElementById('{k}');e.focus();e.value='{v}';e.dispatchEvent(new Event('input',{{bubbles:true}}))}})()")
    w('POST',S+'/url',{'url':C.U});C.T('porta de entrada',esp('gt-a',25));cl('gt-new');C.T('botão do e-mail',esp('gt-em',10));foto('b');ex("(()=>{const c=document.getElementById('gt-ck');c.click()})()");cl('gt-em');C.T('formulário',esp('gt-e'))
    por('ge-m','wk@exemplo.com');por('ge-w','segredo123');time.sleep(.5);foto('e');cl('ge-go');C.T('espera',esp('gt-v'));time.sleep(1);foto('v');C.T('um e-mail',len(C.codigos('wk@exemplo.com','VERIFY_EMAIL'))>=1)
    C.abre('wk@exemplo.com');C.T('entra sozinho',esp('m-full',15));C.T('porta fechada',vis('gate') is False);foto('c')
    C.T('nada para fora da tela',ex('document.documentElement.scrollWidth<=innerWidth') is True);w('DELETE',S)
finally:
    for q in(X,PX,D,sv):q.kill()
print(C.ok,'certas',C.ruim,'falhas')
