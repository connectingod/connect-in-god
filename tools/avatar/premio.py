# refaz só as imagens grandes de alguns prêmios de nível: premio.py mini bn_cruz ...
import asyncio,sys
sys.argv,A=[sys.argv[0],sys.argv[1],'nenhum'],sys.argv
src=open('/tmp/av/miniaturas.py').read().split('asyncio.run')[0];exec(src)
async def g():
    async with async_playwright() as pw:
        b=await pw.chromium.launch();p=await b.new_page(viewport={'width':800,'height':800});await p.goto('http://localhost:8140/web/mini.html');await p.wait_for_function('window.ok')
        for i in A[2:]:
            for sx in (0,1):print(i,sx,grava(await p.evaluate("a=>grande(a[0],a[1],480)",[i,sx]),f'{A[1]}/p-{i}-{sx}.webp',84))
        await b.close()
asyncio.run(g())
