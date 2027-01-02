# mao_roupas.py <foto> <json de MAO.m_biblia ou -> <pose ou -> '<json do visual>' ... : o que está na mão, com muitas roupas, em três ângulos (a porta 8140, como no testa_mao.py). Pose: "b.pose(A.festa(b,1,.5))"
import asyncio,sys,json
sys.path.insert(0,'/tmp/av')
from playwright.async_api import async_playwright
from PIL import Image
B={"sx":0,"pele":"#a86a42","cab":"c_degrade","cabc":"#1c1412","bar":"b_cavanhaque","cima":"cm_coral","baixo":"jo_preta","pe":"tn_branco","mao":"bb_vinho"}
async def m():
    nome,js,pose=sys.argv[1:4];W,H=300,330;F=[]
    async with async_playwright() as pw:
        b=await pw.chromium.launch();p=await b.new_page(viewport={'width':W,'height':H},device_scale_factor=1.3);p.on('pageerror',lambda e:print('ERRO',str(e)[:600]))
        await p.goto('http://localhost:8140/web/prova.html');await p.wait_for_function('window.ok')
        if js!='-':await p.evaluate("j=>{AVATAR.MAO.m_biblia=eval('('+j+')')}",js)
        for x in sys.argv[4:]:
            l=dict(B);l.update(json.loads(x));await p.evaluate("l=>veste(l)",l)
            if pose!='-':await p.evaluate("()=>{%s}"%pose)
            for v in((0,.05,1.7,[.18,.85,0]),(.75,.08,1.7,[.18,.85,0]),(-.36,.08,1.7,[.18,.85,0])):
                await p.evaluate("a=>vista(...a)",[W,H,*v]);f=f'/tmp/av/y_{len(F)}.png';await p.screenshot(path=f);F.append(f)
        await b.close()
    I=[Image.open(f).convert('RGB') for f in F];w,h=I[0].size;c=6;o=Image.new('RGB',(w*c,h*((len(I)+c-1)//c)))
    for k,i in enumerate(I):o.paste(i,(k%c*w,k//c*h))
    o.save(f'/tmp/av/{nome}.png');print(o.size)
asyncio.run(m())
