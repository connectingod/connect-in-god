"""Abertura em celular lento e internet fraca (26/12/2026). Servidor próprio, compactado como o do GitHub Pages, com o Chrome limitando rede e processador.
Mede: primeira imagem na tela, fim da abertura, tela Hoje pronta para tocar e quanto o celular fica travado. python3 lenta.py [pasta do app]"""
import serve,base,gzip,sys,os,threading,time,json,asyncio,http.server,random,re
from base import *;import dados
if len(sys.argv)>1:serve.RAIZ=sys.argv[1]
ATR={'css':0};ENCHE='/*'+''.join(random.Random(1).choices('0123456789abcdefghijklmnopqrstuvwxyz',k=1))+'*/'
def enche(kb):return '\n/*'+base64_(kb)+'*/'
def base64_(kb):
    import base64;return base64.b64encode(random.Random(2).randbytes(int(kb*1024))).decode().replace('*/','xx')
PESO={'firebase-app.js':10,'firebase-auth.js':45,'firebase-firestore.js':95}
class H(serve.H):
    protocol_version='HTTP/1.1'
    def manda(s,b,t='text/html; charset=utf-8'):
        b=b.encode() if isinstance(b,str) else b;b=gzip.compress(b,6);s.send_response(200);s.send_header('Content-Type',t);s.send_header('Content-Encoding','gzip');s.send_header('Cache-Control','max-age=600' if '/__' in s.path and s.command=='GET' else 'no-cache');s.send_header('Content-Length',str(len(b)));s.end_headers();s.wfile.write(b)
    def do_GET(s):
        if s.path.startswith('/__css'):
            if ATR['css']<0:time.sleep(60);return
            time.sleep(ATR['css'])
        f=s.path.split('/')[-1].split('?')[0]
        if s.path.startswith('/__fb/') and f in PESO:return s.manda({'firebase-app.js':base.FB_APP,'firebase-auth.js':base.FB_AUTH,'firebase-firestore.js':base.FB_FS}[f]+enche(PESO[f]),'text/javascript')
        return super().do_GET()
REDE={'boa':(30e6,40),'3G':(1.6e6,150),'3G fraco':(4e5,400)}
JS="""(()=>{window.__m={longo:0,maior:0};try{new PerformanceObserver(l=>l.getEntries().forEach(e=>{__m.longo+=Math.max(0,e.duration-50);__m.maior=Math.max(__m.maior,e.duration)})).observe({type:'longtask',buffered:true})}catch(e){}
const t=setInterval(()=>{const I=document.getElementById('intro'),v=document.getElementById('v-hoje');if(I&&!__m.intro&&I.getBoundingClientRect().height>0)__m.intro=performance.now();if(I&&!__m.fim&&(I.hidden||I.classList.contains('out')))__m.fim=performance.now();
if(!__m.hoje&&v&&v.offsetHeight>200&&(!I||I.hidden)&&document.querySelector('#h-go,.hero')){__m.hoje=performance.now()}},30)})()"""
async def mede(pw,porta,rede,cpu,LS,rep=False):
    nav=await navegador(pw);c=await nav.new_context(viewport={'width':390,'height':844},device_scale_factor=2,is_mobile=True,has_touch=True);p=await c.new_page();s=await c.new_cdp_session(p);bps,lat=REDE[rede]
    serve.CFG.clear();serve.CFG.update({'ls':LS,'agora':dados.ms('2027-01-12T09:00'),'d':'a','conta':dict(GOOGLE)});serve.DEV['a']=dict(GOOGLE);serve.BANCO.d.clear();serve.BANCO.d['usuarios/testesilva']={'uid':GOOGLE['uid'],'at':1}
    await p.add_init_script(JS);await s.send('Network.enable');er=[];p.on('pageerror',lambda e:er.append(str(e)[:120]))
    async def vai():
        await s.send('Network.emulateNetworkConditions',{'offline':False,'latency':lat,'downloadThroughput':bps/8,'uploadThroughput':bps/16});await s.send('Emulation.setCPUThrottlingRate',{'rate':cpu})
        t=time.time()
        try:await p.goto(f'http://127.0.0.1:{porta}/',wait_until='commit',timeout=60000)
        except Exception as e:return {'erro':str(e)[:80]}
        for _ in range(240):
            await asyncio.sleep(.25);m=await p.evaluate("window.__m||{}")
            if m.get('hoje'):break
        await asyncio.sleep(2.5);m=await p.evaluate("(()=>{const f=performance.getEntriesByName('first-contentful-paint')[0],n=performance.getEntriesByType('navigation')[0];return {...__m,fcp:f&&f.startTime,html:n.responseEnd,fb:!!window.FBX}})()");return m
    m=await vai()
    if rep:m2=await vai();m={**m,'2ª vez':round(m2.get('fcp') or 0),'2ª Hoje':round(m2.get('hoje') or 0)}
    await nav.close();return m,er
async def main():
    porta=8160
    S=http.server.ThreadingHTTPServer(('127.0.0.1',porta),H);threading.Thread(target=S.serve_forever,daemon=True).start()
    D=dados.rico('2027-01-12',11,11);D['r27']=True;LS={**BASE_LS('2027-01-12'),'cig-tour27':'1','cig-v1':json.dumps(D),'cig-cloud-at':'1','cig-dono':GOOGLE['uid']}
    fm=lambda m:' | '.join(f'{k} {round(v)}' if isinstance(v,(int,float)) and not isinstance(v,bool) else f'{k} {v}' for k,v in m.items())
    async with async_playwright() as pw:
        for rede,cpu,css in(('boa',1,0),('boa',6,0),('3G',4,0),('3G fraco',6,0),('3G',4,8),('3G',4,-1)):
            ATR['css']=css;m,er=await mede(pw,porta,rede,cpu,LS,css==0);print(f"rede {rede:9} processador {cpu}x mais lento{' | letras do Google demoram '+(str(css)+' s' if css>0 else 'para sempre') if css else ''}\n    {fm(m)}",er or '')
if __name__=='__main__':asyncio.run(main())
