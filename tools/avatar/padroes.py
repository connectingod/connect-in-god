# padroes.py <pasta de saída> : a figura do cartão e o rosto redondo de quem ainda não criou o avatar (o mesmo visual de NOVO, em jogos/jornada.html)
import asyncio,sys,io,base64
from playwright.async_api import async_playwright
from PIL import Image
SAI=sys.argv[1]
L=[{'cab':'c_degrade','cabc':'#2c1b14','bar':'','cima':'cm_coral','baixo':'jn_azul','pe':'tn_branco'},{'cab':'c_ondulado','cabc':'#4f311f','bar':'','cima':'cm_amarela','baixo':'jn_claro','pe':'tn_rosa'}]
async def m():
    async with async_playwright() as pw:
        b=await pw.chromium.launch();p=await b.new_page(viewport={'width':800,'height':800});p.on('pageerror',lambda e:print('ERRO',str(e)[:500]))
        await p.goto('http://localhost:8140/web/mini.html');await p.wait_for_function('window.ok')
        for sx in (0,1):
            l={**L[sx],'sx':sx,'pele':'#c98f62','iris':'#4a2a18'}
            r=await p.evaluate("""async l=>{await b.vestir(l);b.fecha(0);b.olhar=[0,0];b.pose(A.parada(b));P.luz(0);const c=P.foto(220,316,[.20,.13,5.46,[0,.94,0],24],3),r=P.foto(62,62,[.30,.03,1.98,[0,1.475,0],24],3);return [c.toDataURL(),r.toDataURL()]}""",l)
            for u,n,t in((r[0],'padrao',(440,632)),(r[1],'rosto',None)):
                i=Image.open(io.BytesIO(base64.b64decode(u.split(',')[1]))).convert('RGBA');i=i.resize(t,Image.LANCZOS) if t else i;i.save(f'{SAI}/{n}-{sx}.webp',quality=88,method=6);print(n,sx,i.size)
        await b.close()
asyncio.run(m())
