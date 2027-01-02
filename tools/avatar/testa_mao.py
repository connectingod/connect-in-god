# testa_mao.py <foto> <vistas> <peça> <json de MAO> ... : experimenta poses da mão sem mudar o arquivo
import asyncio,sys,json
sys.path.insert(0,'/tmp/av')
from visual import VI
from playwright.async_api import async_playwright
from PIL import Image
B={"sx":0,"pele":"#a86a42","cab":"c_degrade","cabc":"#1c1412","bar":"b_cavanhaque","cima":"cm_coral","baixo":"jo_preta","pe":"tn_branco","ocu":"oc_grau","pes":"pg_cruz"}
async def m():
    nome,vis=sys.argv[1],sys.argv[2].split(',');W,H=440,560;F=[]
    async with async_playwright() as pw:
        b=await pw.chromium.launch();p=await b.new_page(viewport={'width':W,'height':H});p.on('pageerror',lambda e:print('ERRO',str(e)[:900]))
        await p.goto('http://localhost:8140/web/prova.html');await p.wait_for_function('window.ok')
        A=sys.argv[3:]
        for it,js in zip(A[::2],A[1::2]):
            l=dict(B);
            if '|' in it:
                it,x=it.split('|',1);l.update(json.loads(x))
            l['mao']=it
            if js!='-':await p.evaluate("([i,j])=>{AVATAR.MAO[AVATAR.ITENS[i].p]=eval('('+j+')')}",[it,js])
            await p.evaluate("l=>veste(l)",l)
            for v in vis:
                await p.evaluate("a=>vista(...a)",[W,H,*VI[v]]);f=f'/tmp/av/w_{len(F)}.png';await p.screenshot(path=f);F.append(f)
        await b.close()
    n=len(vis);R=len(F)//n;o=Image.new('RGB',(W*n,H*R))
    for k,f in enumerate(F):o.paste(Image.open(f).convert('RGB'),((k%n)*W,(k//n)*H))
    o.save(f'/tmp/av/{nome}.png');print(o.size)
asyncio.run(m())
