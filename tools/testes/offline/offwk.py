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
    go(U+'version.json');w('POST',S+'/execute/sync',{'script':"localStorage.setItem('cig-v1',JSON.stringify(arguments[0]));localStorage.setItem('cig-acc','{\"e\":\"pessoa@exemplo.com\",\"at\":1}');for(const k of ['cig-cloud','cig-cons','cig-tour','cig-sw-teste','cig-nov'])localStorage.setItem(k,'1')",'args':[SEED]})
    go(U);time.sleep(9);conf('sw no controle',ex('!!navigator.serviceWorker&&!!navigator.serviceWorker.controller'))
    k=asy("(await (await caches.open('cig-app-v1')).keys()).map(r=>r.url)");print(len(k),[x[-30:] for x in k])
    time.sleep(42);print(ex("document.getElementById('bb-of').textContent"))
    sv.off();t=time.time();print('aberto',go(U),time.time()-t);time.sleep(16)
    conf('abre com o servidor fora',ex("!!document.getElementById('v-hoje')") is True)
    conf('sem tela de entrada',ex("document.getElementById('gate').hidden") is True);conf('Firebase',ex('!!window.FBX') is True)
    conf('letra',ex("[...document.fonts].some(f=>/Outfit/.test(f.family)&&f.status==='loaded')") is True)
    ex("document.querySelectorAll('.modal.on').forEach(m=>m.classList.remove('on'))");ex("[...document.querySelectorAll('#v-hoje .hero button')].find(x=>/Ler/i.test(x.textContent)).click()");time.sleep(2);n=ex("document.getElementById('sh-text').innerText.length");conf('leitura abre',isinstance(n,int) and n>1500,n)
    w('POST',S+'/refresh',{});time.sleep(3);conf('recarregar',ex("!!document.getElementById('v-hoje')") is True)
    sv.on();sv.set('v=20270101120000&atraso=0');go(U);time.sleep(4);conf('versão nova chega',asy("(await (await caches.open('cig-app-v1')).match(location.href.split('?')[0])).headers.get('x-cig-v')")=='20270101120000')
    import base64;open('/tmp/wk.png','wb').write(base64.b64decode(w('GET',S+'/screenshot')))
    w('DELETE',S)
finally:
    for q in(X,PX,D,sv.p):q.kill()
print(ok,'certas',ruim)
