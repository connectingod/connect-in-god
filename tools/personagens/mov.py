# mov.py <id> <propriedade> valores... : para o movimento no ponto pedido e fotografa (ex.: mov.py miria danca .6 .45 .3)
import sys
from playwright.sync_api import sync_playwright
from PIL import Image
q,pr,*V=sys.argv[1:]
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);I=[]
    for v in V:
        g=b.new_page(viewport={'width':480,'height':760});N=[];g.on('pageerror',lambda e,N=N:(N.append(1),print('ERRO',e)) if len(N)<3 else None);g.goto(f'http://localhost:8790/previa.html?q={q}');g.wait_for_function('window.ok',timeout=90000)
        g.evaluate("""([p,v])=>{const f=P.passo.bind(P);P.passo=()=>{};P.camPara(P.az0,1.42,P.dist);let t=performance.now()/1000+1;P.tu=t-.02;P[p]=v+.02;for(let i=0;i<4;i++){P[p]=v+.004;t+=.02;P.pisca=t+9;f(t)}if((p==='quebra'&&v>1.6)||(p==='chamado'&&v>1.9)){P.noiteA=1;P.noite(1);f(t+.01)}/*NOITE*/if(p==='louva'){const x=14-v;P.noite(x>.4&&x<8.8?1:0);P[p]=v+.004;f(t+.01)}P.pede();P[p]=v+.004;f(t+.02)}""",[pr,float(v)])
        f=f'/tmp/p3/m_{v}.png';g.screenshot(path=f);I.append(Image.open(f).convert('RGB'));g.close()
    b.close()
c=Image.new('RGB',(488*len(I),760))
for i,m in enumerate(I):c.paste(m,(i*488,0))
c.save(f'/tmp/p3/m_{q}.png')
