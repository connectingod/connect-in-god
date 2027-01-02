"""Connect Play: mede, em pixels da tela, quanto a tinta de cada número, letra ou ícone está longe do centro do selo, botão ou medalha que a contém (1º/1/2027, depois de o Roger ver o
número do nível torto no escudo). Mostra o que passa de 0,9 px. Normal: palavra com j, g ou ç (a tinta desce até 2,4 px) e preço com moeda do lado. Servidor na 8131, como em play.py."""
import os,io,json
_=os.path.join(os.path.dirname(os.path.abspath(__file__)),'play.py');exec(open(_,encoding='utf-8').read().split('async def main')[0])
from PIL import Image,ImageChops
ALVOS={ # seletor: (o que esconder dentro dele ('' = o texto dele), onde é o centro: fração x, y)
 '#ab button:not(.me1)':('.tx',.5,None),'#ab u':('',.5,.5),'.nv>.es':('b',.5,.49),'.nv>.es.k':('b',.5,.555),'.tr .bo>u':('',.5,.5),'.tr .bt u':('',.5,.5),'.bt':('',.5,.5),'.sg button':('',.5,.5),'.ch button':('',.5,.5),'.md:not(.no0)':('b',.5,.601),'.va .le span':('',.5,None),
 '.es8 .es':('b',.5,.49),'.pl .es':('b',.5,.49),'.vt':('svg',.5,.5),'.me button:not([disabled])':('svg',.5,.5),'#fx':('svg',.5,.5),'.it .c':('',.5,.5),'.it em':('',.5,.5),'.it s':('svg',.5,.5),'.tj i':('svg',.5,.5),'.jg .bt':('',.5,.5),'.gi .rc':None,'.nm div':('',.5,None),'.cg i':('img',.5,.5),'.gr':None,'.po .n':('',.5,None),'.no button':('',.5,None),'#pv .s':('span',.5,None),'.a3':('',.5,.5)}
async def mede(p,f,quem,dsf=3,lim=.9):
    o=[];off=await p.evaluate("(()=>{const r=document.querySelector('#pl-f iframe').getBoundingClientRect();return [r.left,r.top]})()")
    for s,c in ALVOS.items():
        if not c:continue
        n=await f.evaluate("s=>document.querySelectorAll(s).length",s)
        for i in range(min(n,16)):
            e=(await f.query_selector_all(s))[i]
            if not await e.is_visible():continue
            await e.scroll_into_view_if_needed();r=await e.evaluate("e=>{const r=e.getBoundingClientRect();return [r.left,r.top,r.width,r.height]}")
            if r[2]<4 or r[0]<0 or r[1]<60 and s not in('.vt',) or r[1]+r[3]>840 or r[0]+r[2]>p.viewport_size["width"]+1:continue
            clip={'x':r[0]+off[0]-2,'y':r[1]+off[1]-2,'width':r[2]+4,'height':r[3]+4}
            a=Image.open(io.BytesIO(await p.screenshot(clip=clip))).convert('RGB')
            await e.evaluate("(e,q)=>{const L=q?e.querySelectorAll(q):[e];e._q=[];L.forEach(x=>{e._q.push([x,x.getAttribute('style')]);if(q&&x.tagName.toLowerCase()==='svg')x.style.visibility='hidden';else{x.style.color='transparent';x.style.textShadow='none';x.style.webkitTextFillColor='transparent';x.querySelectorAll('*').forEach(y=>{e._q.push([y,y.getAttribute('style')]);y.style.color='transparent'})}})}",c[0])
            b=Image.open(io.BytesIO(await p.screenshot(clip=clip))).convert('RGB')
            await e.evaluate("e=>e._q.reverse().forEach(([x,s])=>s===null?x.removeAttribute('style'):x.setAttribute('style',s))")
            d=ImageChops.difference(a,b).convert('L').point(lambda x:255 if x>70 else 0).getbbox()
            if not d:continue
            k=a.width/(r[2]+4);x=(d[0]+d[2])/2/k-2;y=(d[1]+d[3])/2/k-2;dx=x-r[2]*c[1];dy=0 if c[2] is None else y-r[3]*c[2]
            if abs(dx)>lim or abs(dy)>lim+.5:o.append((quem,s,i,(await e.inner_text()).replace('\n',' ')[:24],round(dx,1),round(dy,1)))
    return o
async def m():
    async with async_playwright() as pw:
        b=await pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-angle=swiftshader','--enable-unsafe-swiftshader'])
        for w in(390,320):
            c,p=await abre(b,True,w,844,guarda={**BASE,'cp':{'ex':1}});f=await area(p);await p.wait_for_timeout(5000)
            for k in('jog','rk','cq','lj','pf'):
                await parte(p,f,k);await p.wait_for_timeout(500)
                for x in await mede(p,f,f'{w} {k}'):print(x)
                if k=='cq':
                    for q in('med','emb'):
                        await f.tap(f'.sg [data-cqp={q}]');await p.wait_for_timeout(500)
                        for x in await mede(p,f,f'{w} {k} {q}'):print(x)
            await c.close()
        await b.close()
asyncio.run(m())
