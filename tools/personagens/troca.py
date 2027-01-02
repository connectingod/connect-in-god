# troca.py id1:prop:dur:seg[,seg] ... : na página de teste, troca de personagem e fotografa a cena no segundo pedido (confere também o que sobra do personagem anterior)
import sys,os
from playwright.sync_api import sync_playwright
from PIL import Image
sys.argv,A=[sys.argv[0]],sys.argv[1:];TM=os.environ.get('TEMA','light')
NM=os.getcwd()+'/web/node_modules/three/'
def rota(r):
    u=r.request.url
    if 'localhost' in u or u.startswith(('data:','blob:')):return r.continue_()
    if 'cdn.jsdelivr.net/npm/three@0.188.0/' in u:return r.fulfill(path=NM+u.split('three@0.188.0/')[1],content_type='text/javascript')
    return r.abort()
ff=''.join("@font-face{font-family:Outfit;font-weight:%d;src:url(/f/outfit-latin-%d-normal.woff2)}"%(w,w) for w in(400,500,600,700,800))+"@font-face{font-family:Literata;src:url(/f/literata-latin-400-normal.woff2)}@font-face{font-family:Literata;font-style:italic;src:url(/f/literata-latin-400-italic.woff2)}"
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);g=b.new_page(viewport={'width':390,'height':760},color_scheme=TM);g.on('pageerror',lambda e:print('ERRO',str(e)[:300]));g.route('**/*',lambda r:r.fulfill(body=open('site/index.html').read().replace("palco = new mod.Palco($('palco'))","palco = window.P = new mod.Palco($('palco'))"),content_type='text/html') if r.request.url.endswith('site/index.html') else rota(r))
    g.goto('http://localhost:8790/site/index.html');g.evaluate("t=>document.documentElement.dataset.theme=t",TM);g.add_style_tag(content=ff);F=[]
    for a in A:
        q,pr,du,se=a.split(':');du=float(du);g.click(f'[data-id={q}]');g.wait_for_function("q=>document.querySelector('#acao').offsetParent&&document.body.dataset.p===q",arg=q);g.evaluate("scrollTo(0,0)");g.wait_for_timeout(1500)
        g.evaluate("()=>{window.f||=P.constructor.prototype.passo;P.passo=()=>{};P.entra=0;window.tt=performance.now()/1000+1;P.tu=tt;f.call(P,tt+=.05)}");x0=0
        for v in se.split(','):
            v=float(v);g.evaluate("([p,v,x0,du])=>{let x=x0||.01;while(x<v-1e-6){x=Math.min(v,x+.05);tt+=.05;P.pisca=tt+9;P[p]=du-x+.05;f.call(P,tt)}P.pede();f.call(P,tt+.0001)}",[pr,v,x0,du]);x0=v;n=f't_{len(F)}.png';g.screenshot(path=n,timeout=150000,animations='disabled');F.append(n)
        g.evaluate("()=>{delete P.passo}")
    b.close()
I=[Image.open(f).convert('RGB') for f in F];n=min(8,len(I));L=(len(I)+n-1)//n;w,h=I[0].size;o=Image.new('RGB',(n*(w+6),L*(h+6)),'#777')
for i,m in enumerate(I):o.paste(m,(i%n*(w+6),i//n*(h+6)))
o.save(f't_{TM}.png')
