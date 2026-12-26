import asyncio,subprocess,sys,json,urllib.request,time,shutil,os
from playwright.async_api import async_playwright
AQ=os.path.dirname(os.path.abspath(__file__)) if '__file__' in globals() else os.getcwd()
R=os.path.abspath(AQ+'/../../..');U='http://localhost:8200/connect-in-god/'
FB=os.environ.get('FB','stub')
class Srv:
    def __init__(s):s.p=None
    def on(s):
        s.p=subprocess.Popen([sys.executable,AQ+'/srv.py',R,FB]);
        for _ in range(50):
            try:urllib.request.urlopen('http://localhost:8200/_set?atraso=0');break
            except Exception:time.sleep(.1)
    def off(s):s.p.kill();s.p.wait()
    def set(s,q):return json.loads(urllib.request.urlopen('http://localhost:8200/_set?'+q).read())
SEED={'read':[0,1,2],'days':['2026-12-24','2026-12-25'],'notes':{'0':'Anotação de exemplo'},'prof':{'name':'Maria','full':'Maria Exemplo Silva','photo':'','user':'maria.exemplo','genero':'F','nasc':'2000-05-10','pers':'ester'}}
ok=0;ruim=[]
def conf(n,v,x=''):
    global ok
    print(('ok  ' if v else 'FALHA ')+n,x if not v else '',flush=True)
    if v:ok+=1
    else:ruim.append(n)
async def main():
    sv=Srv();sv.on();shutil.rmtree('/tmp/perfilcg',ignore_errors=True)
    async with async_playwright() as pw:
        c=await pw.chromium.launch_persistent_context('/tmp/perfilcg',executable_path='/usr/bin/google-chrome',headless=True,viewport={'width':390,'height':844},device_scale_factor=2,is_mobile=True,has_touch=True,locale='pt-BR',timezone_id='America/Sao_Paulo',ignore_https_errors=True,args=['--ignore-certificate-errors','--no-proxy-server','--host-resolver-rules=MAP www.gstatic.com 127.0.0.1:8443,MAP fonts.googleapis.com 127.0.0.1:8443,MAP fonts.gstatic.com 127.0.0.1:8443'])
        er=[]
        async def nova():
            g=await c.new_page();g.on('pageerror',lambda e:er.append(str(e)[:300]));return g
        g=await nova();await g.goto(U+'version.json')
        await g.evaluate("s=>{localStorage.setItem('cig-v1',JSON.stringify(s));localStorage.setItem('cig-acc',JSON.stringify({e:'pessoa@exemplo.com',at:Date.now()}));localStorage.setItem('cig-cloud','1');localStorage.setItem('cig-cons','1');localStorage.setItem('cig-tour','1');localStorage.setItem('cig-sw-teste','1');localStorage.setItem('cig-nov','x')}",SEED)
        await g.goto(U);await g.wait_for_timeout(9000)
        conf('sw registrado e no controle',await g.evaluate("!!navigator.serviceWorker.controller"))
        k=await g.evaluate("(async()=>{const c=await caches.open('cig-app-v1');return (await c.keys()).map(r=>r.url)})()");print('  guardados:',len(k),[x.split('/')[-1][:40] for x in k])
        conf('página, letras e Firebase guardados',any(x==U for x in k) and sum('firebase' in x for x in k)==3 and sum('woff2' in x for x in k)>=6)
        await g.wait_for_timeout(45000)
        n=await g.evaluate("(async()=>{const L=await caches.keys(),k=L.find(x=>/^cig-livros/.test(x));return (await (await caches.open(k)).keys()).length})()");conf('66 livros guardados sozinhos',n==66,n)
        print('  texto das configurações:',await g.evaluate("document.getElementById('bb-of').textContent"))
        await g.close()
        # sem internet: servidor fora e celular em modo avião
        sv.off();await c.set_offline(True);er.clear()
        g=await nova();t=time.time();await g.goto(U,wait_until='domcontentloaded');conf('abre sem internet',True);print('  %.2f s'%(time.time()-t))
        await g.wait_for_timeout(1000);await g.mouse.click(195,300);await g.wait_for_timeout(1500)
        print('  aviso:',await g.evaluate("document.getElementById('toast').textContent"))
        conf('sem tela de entrada',await g.evaluate("document.getElementById('gate').hidden"))
        conf('intro sai logo',await g.evaluate("document.getElementById('intro').hidden||document.getElementById('intro').classList.contains('out')"))
        await g.wait_for_timeout(1200);await g.screenshot(path='/tmp/off1.png')
        conf('letra Outfit carregada',await g.evaluate("document.fonts.check('700 16px Outfit')&&[...document.fonts].some(f=>f.family.includes('Outfit')&&f.status==='loaded')"))
        conf('Firebase disponível',await g.evaluate("!!window.FBX"))
        await g.evaluate("document.querySelectorAll('.modal.on').forEach(m=>m.classList.remove('on'))")
        await g.evaluate("(()=>{const b=[...document.querySelectorAll('#v-hoje .hero button')].find(x=>/Ler|leitura/i.test(x.textContent));b.click()})()")
        await g.wait_for_timeout(1500);tx=await g.evaluate("document.getElementById('sh-text').innerText.length");conf('leitura do dia abre',tx>1500,tx);await g.screenshot(path='/tmp/off2.png')
        await g.evaluate("(()=>{const n=document.getElementById('sh-note');n.value='Escrita sem internet';n.dispatchEvent(new Event('input',{bubbles:true}))})()");await g.wait_for_timeout(1500)
        await g.evaluate("document.getElementById('sh-x')?document.getElementById('sh-x').click():document.querySelector('#sheet .x').click()")
        await g.wait_for_timeout(800);conf('anotação guardada no celular',await g.evaluate("localStorage.getItem('cig-v1').includes('Escrita sem internet')"))
        await g.reload(wait_until='domcontentloaded');await g.wait_for_timeout(2500);conf('recarregar sem internet',await g.evaluate("!!document.getElementById('v-hoje')"))
        conf('sem erro de código',not er,er)
        # volta a internet com o app aberto: o backup vai
        await g.mouse.click(195,300);await g.wait_for_timeout(1500);sv.on();await c.set_offline(False);await g.wait_for_timeout(9000)
        gr=await g.evaluate("(window.__grav||[])");conf('ao voltar a internet, o backup é enviado',any('backups/' in x for x in gr),gr)
        await g.close()
        # versão nova chega
        sv.set('v=20270101120000&atraso=0');g=await nova();await g.goto(U);await g.wait_for_timeout(4000)
        conf('versão nova na primeira abertura com internet',await g.evaluate("(async()=>{const c=await caches.open('cig-app-v1');return (await c.match(location.href.split('?')[0])).headers.get('x-cig-v')})()")=='20270101120000')
        await g.close()
        # rede lenta: a página demora 8 s
        sv.set('v=20270102120000&atraso=8');g=await nova();t=time.time();await g.goto(U,wait_until='commit');d=time.time()-t;conf('rede lenta: cópia em uns 4 s',3.5<d<5.5,d)
        await g.wait_for_timeout(16000);v=await g.evaluate("fetch('version.json').then(r=>r.json()).then(j=>j.v)");cv=await g.evaluate("(async()=>{const c=await caches.open('cig-app-v1');return (await c.match(location.href.split('?')[0])).headers.get('x-cig-v')})()")
        conf('rede lenta: a nova entra sozinha',cv=='20270102120000' and '?v=' in g.url,(cv,g.url));await g.close()
        # versão antiga vinda do servidor não troca a nova
        sv.set('v=20270101120000&atraso=0');g=await nova();await g.goto(U);await g.wait_for_timeout(1500);cv=await g.evaluate("(async()=>{const c=await caches.open('cig-app-v1');return (await c.match(location.href.split('?')[0])).headers.get('x-cig-v')})()");conf('antiga não troca a nova',cv=='20270102120000',cv);await g.close()
        sv.set('erro=1');g=await nova();r=await g.goto(U);conf('servidor fora do ar: abre a cópia',r.status==200,r.status);await g.close()
        sv.set('erro=')
        g=await nova();r=await g.goto(U+'3d/arca-noe.html');conf('página 3D não passa pelo cofre',r.status==200 and 'arca' in g.url)
        await g.close();print('erros:',er);await c.close()
    sv.off();print(ok,'certas;',len(ruim),'falhas',ruim)
asyncio.run(main())
