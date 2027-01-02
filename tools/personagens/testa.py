# testa.py : fotos da página em celular e computador e de cada movimento (rodar na pasta de trabalho, com python3 -m http.server 8790 ligado nela)
import os,sys,glob
from playwright.sync_api import sync_playwright
from PIL import Image
NM=os.getcwd()+'/web/node_modules/three/'
def rota(r):
    u=r.request.url
    if 'localhost' in u or u.startswith(('data:','blob:')):return r.continue_()
    if 'cdn.jsdelivr.net/npm/three@0.188.0/' in u:return r.fulfill(path=NM+u.split('three@0.188.0/')[1],content_type='text/javascript')
    return r.abort()
ff=''.join("@font-face{font-family:Outfit;font-weight:%d;src:url(/f/outfit-latin-%d-normal.woff2)}"%(w,w) for w in(400,500,600,700,800))+"@font-face{font-family:Literata;src:url(/f/literata-latin-400-normal.woff2)}@font-face{font-family:Literata;font-style:italic;src:url(/f/literata-latin-400-italic.woff2)}"
os.makedirs('f',exist_ok=True)
for x in glob.glob('web/node_modules/@fontsource/*/files/*-latin-[4-8]00-*.woff2'):
    if 'ext' not in x:os.system(f'cp {x} f/')
IDS=sys.argv[1].split(',') if len(sys.argv)>1 else ['noe','adao','eva','caim','abel','sete','abraao','sara','isaque','ismael','rebeca','jaco','esau','raquel','lia','ruben','simeao','levi','juda','issacar','zebulom','da','naftali','gade','aser','benjamim','jose','jo','moises','arao','miria','josue','raabe','debora','gideao','rute','noemi','ana','samuel','abigail','saul','davi','salomao','elias','eliseu','jonas','daniel','ester','joaobatista','isabel','maria','pedro','joao','mateus','marta','madalena','barnabe','filipe','paulo','lidia','priscila','timoteo','lazaro','estevao','joquebede']
MOV={'adao':(1500,1900,2500,2200,2400,2600),'eva':(1500,2400,1800,2000,2600,2400),'caim':(1500,1700,2200,2200,2400,2500),'abel':(1500,1700,2000,2400,2600,2300),'sete':(1500,1900,2600,2200,2600,2300),'da':(1500,2000,2400,2300,1500,2600),'naftali':(1200,1500,1400,1600,2600,2500),'gade':(1600,1800,2400,2000,1800,2200),'aser':(1500,1600,1800,1800,2600,2600),'benjamim':(1200,2400,1500,1900,2600,2300),'ruben':(1500,1900,1800,1900,2600,2600),'simeao':(1000,2800,1500,2200,1600,1700),'levi':(1500,1500,1900,2200,2300,2200),'juda':(1600,1500,2200,2500,2000,2000),'issacar':(1500,1500,2600,2500,1900,2000),'zebulom':(1600,2400,2900,1700,1700,2000),'arao':(1200,1400,2000,2200,2200,2600),'saul':(1500,1500,2000,2200,2200,2200),'barnabe':(1500,2200,1500,2200,2000,2500),'filipe':(1500,1800,2200,2000,2200,2400),'isaque':(1500,1800,1600,1700,1500,2000),'ismael':(1500,1500,1500,1500,1800,1500),'jaco':(1200,1500,2000,2000,2500,2500),'esau':(1500,1700,1800,1800,1800,1800),'noe':(700,900,900,900,1500,2500,1500),'raquel':(900,1500,1800,2200,2500),'lia':(2200,1800,1900,2600,2000),'rebeca':(900,900,1000,1400,1500),'jose':(700,900,900,2300),'miria':(500,900,900,600,1500),'josue':(500,500,700,2200,2200),'raabe':(300,600,500,900),'debora':(700,900,900,2000),'gideao':(900,700,1200,3200,1500),'rute':(900,900,900,1500,3000),'ana':(900,900,1500,3500),'samuel':(2500,2500,2500,2500),'abigail':(900,900,1500),'salomao':(900,900,1200,3000),'elias':(700,700,1500,1500,1700,2300),'eliseu':(700,700,900,2500,3000),'jonas':(700,700,700,1500,3500,1500),'daniel':(900,1200,1500,1500),'joaobatista':(1500,2500,2500,2500),'isabel':(900,1500,1500),'maria':(900,1100,1400,2500,3500),'pedro':(900,1500,2500,2500,2500),'joao':(1500,2500,3500),'mateus':(1500,2500,3500,3000),'marta':(1500,2500,3500),'madalena':(1500,2000,2000,2000,2000),'paulo':(1500,2500,2000,2000,2500),'lidia':(1500,2500,3000,2000),'priscila':(1500,2000,2000,2500,2000),'timoteo':(1500,2000,2500,2500),'noemi':(1500,2000,2000,2500),'lazaro':(1500,1500,1500,2500,2500),'estevao':(1500,2000,2500,2500),'joquebede':(1200,2000,2500,3000),'jo':(1500,1500),'abraao':(3500,),'sara':(1100,),'moises':(3500,),'davi':(1500,),'ester':(1500,)}
def pronto(g):g.wait_for_selector('#acao:not([hidden])',timeout=90000);g.wait_for_timeout(5000)
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    for W,H,t in ([(390,844,'light')] if len(sys.argv)>2 else [(390,844,'light'),(390,844,'dark'),(320,568,'light'),(1280,800,'light')]):
        c=b.new_context(viewport={'width':W,'height':H},device_scale_factor=1.5 if W<500 else 1,has_touch=W<500,is_mobile=W<500);g=c.new_page();er=[];g.on('pageerror',lambda e:er.append(str(e)));g.on('console',lambda m:er.append(m.text) if m.type=='error' and 'ERR_FAILED' not in m.text else None);g.route('**/*',rota)
        g.goto('http://localhost:8790/site/index.html');g.evaluate("t=>document.documentElement.dataset.theme=t",t);g.add_style_tag(content=ff);pronto(g);F=[]
        for q in (IDS if W==390 else IDS[:1]):
            if g.evaluate('document.body.dataset.p')!=q:g.click(f'[data-id={q}]');g.wait_for_function("q=>document.querySelector('#acao').offsetParent&&document.body.dataset.p===q",arg=q);pronto(g)
            def f(n):x=f'pg_{W}_{t}_{q}_{n}.png';g.screenshot(path=x);F.append(x)
            f(0)
            if W==390 and t=='light':
                g.click('#acao')
                for k,ms in enumerate(MOV[q]):g.wait_for_timeout(ms);f(k+1)
        g.screenshot(path=f'pg_{W}_{t}_tudo.png',full_page=True)
        I=[Image.open(f).convert('RGB') for f in F];h=900;I=[i.resize((i.width*h//i.height,h)) for i in I];n=6;L=(len(I)+n-1)//n;w=I[0].width;o=Image.new('RGB',(min(n,len(I))*(w+12),L*(h+12)),'#777')
        for i,im in enumerate(I):o.paste(im,(i%n*(w+12),i//n*(h+12)))
        o.save(f'v_{W}_{t}.png')
        print(W,t,'largura',g.evaluate('document.documentElement.scrollWidth'),'erros',er);c.close()
    b.close()
