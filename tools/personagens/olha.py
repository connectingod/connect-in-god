# olha.py <id> [vistas] : fotos rápidas do pacote site/<id>.bin no visor da página, sem Blender (precisa de python3 -m http.server 8790 ligado aqui)
import sys
from playwright.sync_api import sync_playwright
from PIL import Image
q=sys.argv[1];V=(sys.argv[2] if len(sys.argv)>2 else 'corpo,rosto,lado,costas').split(',')
E={'cub':(-.25,.10,1.6,(.50,.46,.26),640,640),'sim':(.1,.12,1.9,(0,1.0,.2),640,640),'md':(.07,.09,1.5,(-.47,1.27,.30),640,640),'f1':(-.62,.10,6.6,(.28,1.0,0),760,860),'f2':(-.5,.05,2.7,(0,1.60,.25),760,860),'f3':(1.5,.12,6.6,(.28,1.0,0),760,860),'f4':(-2.4,.15,6.6,(.28,1.0,0),760,860),'rede':(-.3,.30,2.2,(-.62,.15,.28),760,760),'brasa':(.3,.5,1.6,(.38,.08,.36),700,700),'barco':(-.9,.35,2.6,(-.45,.25,-.35),760,760),'lamp':(-.2,.0,1.4,(.36,1.52,-.18),600,700),'manj':(-.5,.45,2.0,(-.35,.60,.22),760,760),'berco':(.3,.35,1.8,(.45,.20,.22),700,700),'cestoi':(-.2,.4,1.6,(-.42,.10,.34),700,700),'leao':(.1,.12,2.0,(.36,.36,.40),700,700),'leoa':(-.1,.12,2.0,(-.44,.50,.25),700,700),'peixe':(-.35,.25,2.6,(-.55,.40,.0),760,760),'peixe2':(-1.3,.15,2.6,(-.55,.40,.0),760,760),'favo':(.0,.2,1.7,(-.50,.34,-.10),700,700),'pele':(.1,.12,2.4,(0,.95,.05),700,760),'hE':(-.3,.5,1.5,(-.30,1.12,.35),560,560),'hN':(-.2,.7,1.4,(-.47,1.32,.33),560,560),'hA':(-.1,.1,1.3,(-.50,1.62,.12),560,560),'hP':(.1,.1,1.4,(.12,1.14,.25),560,560),'jo':(.15,.10,6.2,(.0,1.02,0),700,860),'rjo':(.1,.05,2.5,(0,1.12,.05),760,860),'cot':(2.6,.1,1.6,(.38,1.02,.05),800,800),'cot2':(-2.2,.0,1.6,(-.36,1.05,.05),800,800),'dedo':(-.2,.1,1.3,(-.48,1.62,.12),700,800),'corpo':(.15,.10,6.2,(0,1.02,0),620,860),'rosto':(.1,.05,2.5,(0,1.62,.05),760,860),'busto':(.05,.07,3.3,(-.02,1.52,.03),760,860),'lado':(-1.1,.08,6.2,(0,1.02,0),620,860),'lado2':(1.1,.08,6.2,(0,1.02,0),620,860),'costas':(3.3,.12,6.2,(0,1.02,0),620,860),'colo':(.15,.18,2.6,(.02,.82,.10),760,760),'peito':(.1,.12,2.6,(0,1.12,.05),760,760),'pes':(.2,.45,3.0,(0,.12,.1),860,700),'mao':(-.3,.15,1.9,(-.42,1.42,.25),760,760),'mao2':(.4,.15,1.9,(.38,1.25,.15),760,760)}
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);F=[]
    for v in V:
        az,el,d,al,W,H=E[v];g=b.new_page(viewport={'width':W,'height':H});N=[];g.on('pageerror',lambda e:(N.append(1),print('ERRO',e)) if len(N)<3 else None);g.goto(f'http://localhost:8790/previa.html?q={q}');g.wait_for_function('window.ok',timeout=90000);g.evaluate('a=>vista(...a)',[az,el,d,al]);
        f=f'/tmp/p3/o_{q}_{v}.png';g.evaluate("a=>vista(...a)",[az,el,d,al]);g.screenshot(path=f);F.append(f);g.close()
    b.close()
I=[Image.open(f).convert('RGB') for f in F];h=max(i.height for i in I);c=Image.new('RGB',(sum(i.width for i in I),h));x=0
for i in I:c.paste(i,(x,0));x+=i.width
c.save(f'/tmp/p3/o_{q}.png')
