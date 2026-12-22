# testa.py : fotos da página em celular e computador (rodar na pasta de trabalho, com python3 -m http.server 8790 ligado nela)
import os,sys,time
from playwright.sync_api import sync_playwright
NM=os.getcwd()+'/web/node_modules/three/'
def rota(r):
    u=r.request.url
    if 'localhost' in u or u.startswith(('data:','blob:')):return r.continue_()
    if 'cdn.jsdelivr.net/npm/three@0.188.0/' in u:
        f=NM+u.split('three@0.188.0/')[1];return r.fulfill(path=f,content_type='text/javascript')
    return r.abort()
import glob
ff=''.join("@font-face{font-family:Outfit;font-weight:%d;src:url(/f/outfit-latin-%d-normal.woff2)}"%(w,w) for w in(400,500,600,700,800))+"@font-face{font-family:Literata;src:url(/f/literata-latin-400-normal.woff2)}@font-face{font-family:Literata;font-style:italic;src:url(/f/literata-latin-400-italic.woff2)}"
os.makedirs('f',exist_ok=True)
for x in glob.glob('web/node_modules/@fontsource/*/files/*-latin-[4-8]00-*.woff2'):
    if 'ext' not in x:os.system(f'cp {x} f/')
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    for W,H,t in [(390,844,'light'),(390,844,'dark'),(320,568,'light'),(1280,800,'light')]:
        c=b.new_context(viewport={'width':W,'height':H},device_scale_factor=1.5 if W<500 else 1,has_touch=W<500,is_mobile=W<500);g=c.new_page();er=[];g.on('pageerror',lambda e:er.append(str(e)));g.on('console',lambda m:er.append(m.text) if m.type=='error' else None);g.route('**/*',rota)
        g.goto('http://localhost:8790/site/index.html');g.evaluate("t=>document.documentElement.dataset.theme=t",t);g.add_style_tag(content=ff);g.wait_for_selector('#acao:not([hidden])',timeout=90000);g.wait_for_timeout(6000)
        g.screenshot(path=f'pg_{W}_{t}_davi.png')
        if W==390:
            g.click('#acao');g.wait_for_timeout(1500);g.screenshot(path=f'pg_{W}_{t}_gira.png')
            for q in('moises','ester'):
                g.click(f'[data-id={q}]');g.wait_for_selector('#acao:not([hidden])',timeout=90000);g.wait_for_timeout(6500)
                if q=='moises':g.click('#acao');g.wait_for_timeout(3500)
                g.screenshot(path=f'pg_{W}_{t}_{q}.png')
            g.screenshot(path=f'pg_{W}_{t}_tudo.png',full_page=True)
        print(W,t,'larg',g.evaluate('document.documentElement.scrollWidth'),'fontes',g.evaluate("document.fonts.check('800 20px Outfit')"),er);c.close()
    b.close()
from PIL import Image
def j(fs,o,h=900):
    a=[Image.open(f).convert('RGB') for f in fs];a=[i.resize((i.width*h//i.height,h)) for i in a];c=Image.new('RGB',(sum(i.width for i in a)+20*len(a),h),'#777');x=0
    for i in a:c.paste(i,(x,0));x+=i.width+20
    c.save(o)
j(['pg_390_light_davi.png','pg_390_light_gira.png','pg_390_light_moises.png','pg_390_dark_moises.png','pg_390_dark_ester.png'],'v1.png');j(['pg_390_light_tudo.png','pg_390_dark_tudo.png','pg_320_light_davi.png','pg_1280_light_davi.png'],'v2.png',1300)
