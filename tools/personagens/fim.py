# fim.py <id> <propriedade> <duração> : fotografa o estado depois do fim do movimento, e no meio da repetição se pedir (4º argumento, tempo que falta)
import sys
from playwright.sync_api import sync_playwright
q,pr,T0=sys.argv[1:4];R=sys.argv[4:]
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);g=b.new_page(viewport={'width':480,'height':760});g.on('pageerror',lambda e:print('ERRO',e));g.goto(f'http://localhost:8790/previa.html?q={q}');g.wait_for_function('window.ok',timeout=90000)
    g.evaluate("""([p,d])=>{const f=P._f=P.passo.bind(P);P.passo=()=>{};P.camPara(P.az0,1.42,P.dist);const r0=P._r=P.r.render.bind(P.r);P.r.render=()=>{};let t=performance.now()/1000+1;P.tu=t-.02;P[p]=d;for(let i=0;i<d/.09+4;i++){t+=.09;P.pisca=t+9;f(t)}P._t=t;P.r.render=r0;P.pede();f(t+.02)}""",[pr,float(T0)]);g.screenshot(path=f'/tmp/p3/fim_{q}_0.png')
    for i,r in enumerate(R):
        g.evaluate("""([p,d,r])=>{P.r.render=()=>{};let t=P._t;P[p]=d;while(P[p]>r+.09){t+=.09;P.pisca=t+9;P._f(t)}P._t=t;P.r.render=P._r;P.pede();P._f(t+.02)}""",[pr,float(T0),float(r)]);g.screenshot(path=f'/tmp/p3/fim_{q}_{i+1}.png')
    b.close()
