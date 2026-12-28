# grande.py <foto> <tam> <cols> item:sx ... : miniaturas em tamanho grande, para conferir
import asyncio,sys,io,base64
from playwright.async_api import async_playwright
from PIL import Image
async def m():
    a=sys.argv;T=int(a[2]);C=int(a[3]);F=[]
    async with async_playwright() as pw:
        b=await pw.chromium.launch();p=await b.new_page(viewport={'width':800,'height':800});p.on('pageerror',lambda e:print('ERRO',str(e)[:500]));p.on('console',lambda m:print(m.text[:200]) if 'cortada' in m.text else None)
        await p.goto('http://localhost:8140/web/mini.html');await p.wait_for_function('window.ok')
        for q in a[4:]:
            i,s=q.split(':');u=await p.evaluate("a=>grande(a[0],a[1],a[2])",[i,int(s),T]);F.append(Image.open(io.BytesIO(base64.b64decode(u.split(',')[1]))).convert('RGBA'))
        await b.close()
    R=(len(F)+C-1)//C;W=Image.new('RGB',(T*C,T*R),(255,240,226))
    for k,i in enumerate(F):W.paste(i,((k%C)*T,(k//C)*T),i)
    W.save(f'/tmp/av/{a[1]}.png');print(W.size)
asyncio.run(m())
