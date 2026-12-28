# miniaturas.py <pasta de saída> [lugar...] : folhas de miniaturas do guarda-roupa (8 por linha) e as imagens grandes dos prêmios de nível
import asyncio,sys,io,base64,os
from playwright.async_api import async_playwright
from PIL import Image
SAI=sys.argv[1];os.makedirs(SAI,exist_ok=True);LUG=sys.argv[2:] or ['cima','sobre','baixo','int','pe','chap','ocu','pes','bri','rel','pul','cos','mao','cab','bar'];C=168
def grava(u,f,q=80):
    i=Image.open(io.BytesIO(base64.b64decode(u.split(',')[1]))).convert('RGBA');i.save(f,'WEBP',quality=q,method=6,alpha_quality=85);return os.path.getsize(f)
async def m():
    async with async_playwright() as pw:
        b=await pw.chromium.launch();p=await b.new_page(viewport={'width':800,'height':800});p.set_default_timeout(0);p.on('pageerror',lambda e:print('ERRO',str(e)[:500]));p.on('console',lambda m:print(m.text[:200]) if 'cortada' in m.text else None)
        await p.goto('http://localhost:8140/web/mini.html');await p.wait_for_function('window.ok');T=0
        for s in LUG:
            for sx in (0,1):
                if s=='bri' and sx==0 or s=='bar' and sx==1:continue
                r=await p.evaluate("a=>folha(a[0],a[1],a[2],8)",[s,sx,C]);z=grava(r['u'],f'{SAI}/t-{s}-{sx}.webp');T+=z;print(f'{s}-{sx}: {r["n"]} peças, {z//1024} KB',flush=True)
        if len(sys.argv)<3:
            for i in await p.evaluate("()=>Object.values(AVATAR.ITENS).filter(i=>i.nv).map(i=>i.id)"):
                for sx in (0,1):T+=grava(await p.evaluate("a=>grande(a[0],a[1],480)",[i,sx]),f'{SAI}/p-{i}-{sx}.webp',84)
        print('total',T//1024,'KB');await b.close()
asyncio.run(m())
