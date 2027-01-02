import asyncio,sys;from testa import *
from PIL import Image
# uso: ve.py saida largura alt  hash|seletores;...|rolagem ...
async def m():
    async with async_playwright() as pw:
        b=await pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);I=[];w,h=int(sys.argv[2]),int(sys.argv[3])
        for a in sys.argv[4:]:
            hs,cl,ro=a.split('|');p=await abre(b,w,h,hs)
            for c in [x for x in cl.split(';') if x]:
                await p.evaluate("s=>document.querySelector(s).scrollIntoView({block:'center'})",c);await p.wait_for_timeout(60);await p.locator(c).first.click();await p.wait_for_timeout(600)
            if ro:
                if ro[0]=='f':await p.evaluate(f"document.getElementById('fo').scrollTop={ro[1:]}")
                else:await p.evaluate(f"scrollTo(0,{ro})")
                await p.wait_for_timeout(250)
            f=F+f'v{len(I)}.png';await p.screenshot(path=f);I.append(Image.open(f).convert('RGB'));
            if p.erros:print(a,p.erros[:4])
            L=await p.evaluate(LARGO)
            if L:print('largo',a,L)
            await p.context.close()
        await b.close();o=Image.new('RGB',(sum(i.width+12 for i in I),I[0].height),'#fff');x=0
        for i in I:o.paste(i,(x,0));x+=i.width+12
        if o.width>2600:o=o.resize((2600,int(o.height*2600/o.width)),Image.LANCZOS)
        o.save(F+sys.argv[1])
asyncio.run(m())
