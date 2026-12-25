"""Motor WebKit (o do Safari) por WebDriver. nova=True usa a versão atual; False usa a de 2024 (perto do iOS 17.4)."""
from base import FORA
import subprocess,os,time,json,urllib.request,datetime,base64,signal
B='http://127.0.0.1:%d'
def post(u,d,met='POST'):
    r=urllib.request.Request(u,data=json.dumps(d).encode() if d is not None else None,method=met,headers={'Content-Type':'application/json'})
    try:return json.loads(urllib.request.urlopen(r,timeout=120).read())
    except urllib.error.HTTPError as e:return {'erro':json.loads(e.read())}
class WK:
    def __init__(s,nova=True,porta=4450,tela=90,w=390,h=844):
        s.porta=porta;s.w=w;s.h=h;env={**os.environ,'DISPLAY':f':{tela}','GDK_BACKEND':'x11','LIBGL_ALWAYS_SOFTWARE':'1','WEBKIT_DISABLE_DMABUF_RENDERER':'1','WEBKIT_DISABLE_COMPOSITING_MODE':'0','NO_AT_BRIDGE':'1','LANG':'C.UTF-8','TZ':'America/Sao_Paulo','no_proxy':'127.0.0.1,localhost'}
        for k in('http_proxy','https_proxy','HTTP_PROXY','HTTPS_PROXY','ALL_PROXY','all_proxy'):env.pop(k,None)
        pre=[] if nova else ['chroot','/opt/wk/noble']
        s.x=subprocess.Popen(['Xvfb',f':{tela}','-screen','0','1400x1400x24','-nolisten','tcp'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(1.2)
        if not nova:os.makedirs('/opt/wk/noble/tmp/.X11-unix',exist_ok=True);subprocess.run(['mount','--bind','/tmp/.X11-unix','/opt/wk/noble/tmp/.X11-unix']);subprocess.run(['mount','-t','proc','proc','/opt/wk/noble/proc'],stderr=subprocess.DEVNULL);subprocess.run(['mount','--bind','/dev','/opt/wk/noble/dev'],stderr=subprocess.DEVNULL)
        s.d=subprocess.Popen(pre+['WebKitWebDriver',f'--port={porta}'],env=env,stdout=subprocess.DEVNULL,stderr=open(f'/tmp/wk{porta}.log','w'),preexec_fn=os.setsid);time.sleep(1.5 if nova else 8)
        r=post(B%porta+'/session',{'capabilities':{'alwaysMatch':{'webkitgtk:browserOptions':{'binary':'/usr/lib/x86_64-linux-gnu/webkit2gtk-4.1/MiniBrowser','args':['--automation']}}}})
        s.cap=r['value']['capabilities'];s.u=B%porta+'/session/'+r['value']['sessionId'];s.tam(w,h)
    def tam(s,w,h):
        post(s.u+'/window/rect',{'width':w,'height':h+60,'x':0,'y':0});time.sleep(.4)
        a,b=s.js('return [innerWidth,innerHeight]');post(s.u+'/window/rect',{'width':w+(w-a),'height':h+60+(h-b)});time.sleep(.4);return s.js('return [innerWidth,innerHeight]')
    def abre(s,url,espera=9):post(s.u+'/url',{'url':url});time.sleep(espera)
    def quadro(s,url='/index.html',w=390,h=844,espera=10):
        import urllib.parse as U;post(s.u+'/frame',{'id':None});post(s.u+'/url',{'url':f'http://127.0.0.1:8140/__quadro?w={w}&h={h}&u='+U.quote(url)});time.sleep(espera);post(s.u+'/frame',{'id':0});s.qw,s.qh=w,h
    def js(s,x,*a):
        r=post(s.u+'/execute/sync',{'script':x,'args':list(a)});return r.get('value') if 'erro' not in r else 'FALHA '+str(r['erro'])[:300]
    def foto(s,n):
        q=getattr(s,'qw',0)
        if q:post(s.u+'/frame',{'id':None})
        r=post(s.u+'/screenshot',None,'GET');open(f'{FORA}/{n}.png','wb').write(base64.b64decode(r['value']))
        if q:
            post(s.u+'/frame',{'id':0});from PIL import Image;Image.open(f'{FORA}/{n}.png').crop((0,0,s.qw,s.qh)).save(f'{FORA}/{n}.png')
    def fim(s):
        try:post(s.u,None,'DELETE')
        except Exception:pass
        for p in(s.d,s.x):
            try:p.terminate()
            except Exception:pass
def cfg(quando=None,ls=None,conta=None,d='a',porta=8140):
    c={'d':d,'ls':ls or {},'conta':conta};
    if quando:c['agora']=int(datetime.datetime.fromisoformat(quando).timestamp()*1000)
    post(f'http://127.0.0.1:{porta}/__cfg',c)
