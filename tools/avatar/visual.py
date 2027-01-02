# visual.py <foto> <vistas> <w> <h> <cols> '<json do visual>' ... : visuais completos do catálogo
import asyncio,sys,json
from playwright.async_api import async_playwright
from PIL import Image
VI={'mf':(0,.03,.95,[.27,.62,0]),'mo':(.6,.05,.95,[.27,.62,0]),'ml':(1.45,.05,.95,[.27,.62,0]),'h':(.0,.07,1.5,[.5,1.03,0]),'h3':(.55,.09,1.5,[.45,1.03,0]),'hl':(1.2,.07,1.5,[.45,1.03,0]),'hb':(.35,.07,1.5,[.27,.70,0]),'q':(0,.07,3.2,[.12,.85,0]),'q3':(.55,.09,3.2,[.12,.85,0]),'qm':(-.55,.09,3.2,[.12,.85,0]),'ql':(1.57,.07,3.2,[.0,.85,0]),'qk':(3.14,.07,3.2,[.12,.85,0]),'b0':(0,.0,1.15,[0,1.60,.05]),'b1':(.35,.0,1.15,[0,1.60,.05]),'b2':(.8,.02,1.15,[0,1.60,.05]),'b3':(1.3,.02,1.25,[0,1.60,.05]),'b4':(.35,-.25,1.15,[0,1.60,.05]),'b5':(.5,.5,1.3,[0,1.60,.05]),'b6':(3.14,.05,1.3,[0,1.60,-.05]),'b7':(2.3,.0,1.3,[0,1.60,-.05]),'eo':(.75,.03,.62,[.12,1.49,.12]),'eq':(.35,.03,.62,[.09,1.49,.15]),'jz':(.0,.02,.62,[0,.98,0]),'hz':(.25,.02,.9,[0,.74,0]),'tk':(3.14,.08,2.0,[0,1.0,0]),'w':(.25,.05,1.0,[0,.84,0]),'wk':(3.0,.05,1.0,[0,.84,0]),'c':(.0,.07,5.0,[0,.90,0]),'c3':(.55,.09,5.0,[0,.90,0]),'k':(3.14,.07,5.0,[0,.90,0]),'l':(1.57,.07,5.0,[0,.90,0]),'m':(-.55,.09,5.0,[0,.90,0]),'r':(.0,.02,2.15,[0,1.44,0]),'r3':(.6,.05,2.2,[0,1.44,0]),'t':(.0,.05,2.4,[0,1.0,0]),'t3':(.6,.10,2.4,[0,1.0,0]),'p':(.3,.12,2.4,[0,.45,0]),'f':(.5,.30,1.25,[0,.10,.05]),'z':(.25,.10,5.8,[.1,.92,0])}
async def m(nome,vis,w,h,cols,L,pose=None):
    async with async_playwright() as pw:
        b=await pw.chromium.launch();p=await b.new_page(viewport={'width':w,'height':h});p.on('pageerror',lambda e:print('ERRO',str(e)[:900]));p.on('console',lambda m:print('CON',m.text[:900]) if m.type in('error','warning') and 'GPU' not in m.text else None)
        await p.goto('http://localhost:8140/web/prova.html');await p.wait_for_function('window.ok');F=[]
        for j in L:
            await p.evaluate("l=>veste(l)",json.loads(j))
            if pose:await p.evaluate("()=>{%s}"%pose)
            for v in vis:
                q=VI[v];await p.evaluate("a=>vista(...a)",[w,h,*q]);f=f'/tmp/av/w_{len(F)}.png';await p.screenshot(path=f);F.append(f)
        await b.close()
    n=len(vis);R=(len(F)+n*cols-1)//(n*cols);o=Image.new('RGB',(w*n*cols,h*R),(255,255,255))
    for k,f in enumerate(F):o.paste(Image.open(f).convert('RGB'),((k%(n*cols))*w,(k//(n*cols))*h))
    o.save(f'/tmp/av/{nome}.png');print(o.size)
if __name__=='__main__':
    a=sys.argv;po=None
    if a[-1].startswith('pose:'):po=a.pop()[5:]
    asyncio.run(m(a[1],a[2].split(','),int(a[3]),int(a[4]),int(a[5]),a[6:],po))
