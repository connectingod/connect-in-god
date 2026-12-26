# A biblioteca do Firebase falha na abertura e a internet volta depois, no motor do Safari, que guarda a falha (26/12/2026): o app tem de recarregar sozinho, só com a pessoa parada.
import subprocess,sys,os,json,time,urllib.request,glob
sys.argv=['x'];src=open('off.py').read().split('async def main')[0];exec(src)
env={k:v for k,v in os.environ.items() if 'proxy' not in k.lower()};env.update(DISPLAY=':77',GDK_BACKEND='x11',WEBKIT_DISABLE_SANDBOX_THIS_IS_DANGEROUS='1',HOME='/tmp/wkh');os.makedirs('/tmp/wkh',exist_ok=True)
X=subprocess.Popen(['Xvfb',':77','-screen','0','500x950x24'],stderr=subprocess.DEVNULL);PX=subprocess.Popen([sys.executable,'px.py']);D=subprocess.Popen(['WebKitWebDriver','--port=4455'],env=env,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(2)
def w(m,p,b=None):
    r=urllib.request.Request('http://127.0.0.1:4455'+p,method=m,data=json.dumps(b).encode() if b is not None else None,headers={'Content-Type':'application/json'})
    try:return json.loads(urllib.request.build_opener(urllib.request.ProxyHandler({})).open(r,timeout=90).read())['value']
    except urllib.error.HTTPError as e:return {'erro':e.read().decode()[:300]}
sv=Srv();sv.on()
try:
    s=w('POST','/session',{'capabilities':{'alwaysMatch':{'acceptInsecureCerts':True,'webkitgtk:browserOptions':{'binary':AQ+'/mb.sh','args':['--automation']}}}});print(str(s)[:200]);S='/session/'+s['sessionId']
    w('POST',S+'/timeouts',{'script':60000,'pageLoad':60000})
    go=lambda u:w('POST',S+'/url',{'url':u});ex=lambda j,*a:w('POST',S+'/execute/sync',{'script':'return '+j,'args':list(a)})
    asy=lambda j:w('POST',S+'/execute/async',{'script':'const f=arguments[arguments.length-1];(async()=>'+j+')().then(f,e=>f("ERRO "+e))','args':[]})
    fb="!!window.FBX";porta="!document.getElementById('gate').hidden";url="performance.timeOrigin"
    def abre(d):
        sv.set('semfb=1&atraso=0');go(U+'version.json');w('POST',S+'/execute/sync',{'script':"localStorage.clear();sessionStorage.clear();if(arguments[0]){localStorage.setItem('cig-v1',JSON.stringify(arguments[0]));localStorage.setItem('cig-acc','{\"e\":\"pessoa@exemplo.com\",\"at\":1}');for(const k of ['cig-cloud','cig-cons','cig-tour','cig-nov'])localStorage.setItem(k,'1')}",'args':[d]});go(U);time.sleep(14)
    solta=lambda:ex("document.querySelectorAll('.modal.on,.sheet.on,#an.on,#tour.on').forEach(m=>m.classList.remove('on'))")
    def volta(seg):
        t=time.time()
        while time.time()-t<seg:
            if ex(fb) is True:return round(time.time()-t)
            time.sleep(1)
        return None
    abre(None);conf('pessoa nova: porta de entrada, sem Firebase',ex(porta) is True and ex(fb) is False);a=ex(url);sv.set('atraso=0');q=volta(45);conf('entrada: liga sozinho',q is not None);print('  em',q,'s; recarregou:',ex(url)!=a);time.sleep(9);conf('e a conta (fictícia, já conectada) entra',ex(porta) is False)
    abre(SEED);solta();conf('quem já usa: abre sem Firebase',ex(porta) is False and ex(fb) is False);ex("document.getElementById('mn').click()");time.sleep(1);a=ex(url);sv.set('atraso=0');time.sleep(30);conf('em outra tela, não recarrega',ex(url)==a)
    ex("document.querySelector('#tabs [data-v=hoje]').click()");solta();q=volta(60);conf('na Hoje, parada: liga sozinho',q is not None);print('  em',q,'s')
    abre(SEED);solta();a=ex(url);sv.set('semfb=1');time.sleep(40);conf('sem o servidor, não fica recarregando',ex(url)==a);sv.set('atraso=0');w('DELETE',S)
finally:
    for q in(X,PX,D,sv.p):q.kill()
print(ok,'certas',ruim)
