# cena_t.py <id> <propriedade> <duração> x1 x2 ... : fotografa a cena nos segundos pedidos (previa.html na porta 8790)
import sys
from playwright.sync_api import sync_playwright
from PIL import Image
q,pr,du,*V=sys.argv[1:];du=float(du);W,H=[int(x) for x in __import__('os').environ.get('TAM','420x640').split('x')]
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);I=[]
    g=b.new_page(viewport={'width':W,'height':H});N=[];g.on('pageerror',lambda e:print('ERRO',str(e)[:300]));g.on('console',lambda m:print(m.type,m.text[:300]) if m.type in('error','warning') and 'GPU stall' not in m.text else None)
    g.goto(f'http://localhost:8790/previa.html?q={q}');g.wait_for_function('window.ok',timeout=90000)
    g.evaluate("""async()=>{P.alto=0;P.mede();window.f=P.passo.bind(P);P.passo=()=>{};P.camPara(P.az0,1.42,P.dist);window.tt=performance.now()/1000+1;P.tu=tt;if(P.fundaQ){await P.trazGolias()}}""")
    x0=0
    for v in V:
        v=float(v)
        g.evaluate("""([p,v,x0,du])=>{let x=x0||.01;P[p]=du-x;const d=.05;while(x<v-1e-6){x=Math.min(v,x+d);tt+=d;P.pisca=tt+9;P[p]=du-x+d;f(tt)}P.pede();f(tt+.0001)}""",[pr,v,x0,du]);x0=v
        g.screenshot(path='/tmp/p3/c.png',timeout=120000);I.append(Image.open('/tmp/p3/c.png').convert('RGB'))
    b.close()
n=min(6,len(I));L=(len(I)+n-1)//n;c=Image.new('RGB',((W+6)*n,(H+6)*L))
for i,m in enumerate(I):c.paste(m,((i%n)*(W+6),(i//n)*(H+6)))
c.save(f'/tmp/p3/c_{q}.png')
