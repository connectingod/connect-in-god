# volta.py id:prop:dur ... : compara o descanso (x = 0) com o último instante da cena, e roda a cena inteira com Reduzir movimento, à procura de erros
import sys,io
from playwright.sync_api import sync_playwright
from PIL import Image,ImageChops
I=[]
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    for a in sys.argv[1:]:
        q,pr,du=a.split(':');du=float(du)
        for rm in('no-preference','reduce'):
            g=b.new_page(viewport={'width':360,'height':560},reduced_motion=rm);E=[];g.on('pageerror',lambda e:E.append(str(e)[:200]));g.goto(f'http://localhost:8790/previa.html?q={q}');g.wait_for_function('window.ok',timeout=90000)
            r=g.evaluate("""async([p,du])=>{P.alto=0;P.mede();const f=P.passo.bind(P);P.passo=()=>{};P.camPara(P.az0,1.42,P.dist);let t=5000;P.tu=t;const ren=P.r.render.bind(P.r),foto=()=>{P.pede();P.pisca=t+9;f(t+=.0001);return P.r.domElement.toDataURL('image/png')};
              const pr=P.r.render;const F=[];P[p]=0;f(t+=.01);f(t+=.01);F.push(foto());P.r.render=()=>{};let x=.01,n=0;while(x<du-.02){x+=.05;t+=.05;P.pisca=t+9;P[p]=du-x+.05;f(t);n++}P.r.render=pr;F.push(foto());P[p]=.0001;f(t+=.05);f(t+=.05);F.push(foto());return F}""",[pr,du])
            import base64
            F=[Image.open(io.BytesIO(base64.b64decode(x.split(',')[1]))).convert('RGBA') for x in r];F=[(lambda m:(lambda c:(c.paste(m,(0,0),m),c)[1])(Image.new('RGB',m.size,'#dfe8ee')))(m) for m in F]
            d=[sum(ImageChops.difference(F[0],m).convert('L').histogram()[40:]) for m in F[1:]];print(q,rm,'pontos diferentes do descanso: fim da cena',d[0],', depois',d[1],'de',F[0].size[0]*F[0].size[1],'erros',E)
            if rm=='no-preference':I+=F
            g.close()
    b.close()
w,h=I[0].size;o=Image.new('RGB',(len(I)//5*0+w*6,h*((len(I)+5)//6)))
for i,m in enumerate(I):o.paste(m,(i%6*w,i//6*h))
o.save('volta.png')
