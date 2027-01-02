# poster.py: os pôsteres do quarto, com a arte que já é do app
import asyncio,base64
from playwright.async_api import async_playwright
J='/home/claude/connect-in-god/';S='/home/claude/previa/site/img/'
b=lambda f:'data:image/webp;base64,'+base64.b64encode(open(f,'rb').read()).decode()
ar=lambda i:b(J+f'jogos/jornada/arena-{i}.webp');mi=lambda i:b(J+f'jogos/jornada/mini-{i}.webp');pe=lambda k:b(J+f'personagens/{k}.webp')
RAIO=lambda a,c:f'background:repeating-conic-gradient(from 4deg at 50% 62%,{a} 0 10deg,{c} 10deg 20deg)'
P={
'play':f'<div style="{RAIO("#e9452a","#c9301c")}"><i style="left:50%;top:46%;width:290px;height:290px;margin:-145px;border-radius:50%;background:radial-gradient(circle at 42% 30%,#ffe59a,#ffc83a 62%)"></i><img src="{b(S+"ctl-original.webp")}" style="left:15px;top:104px;width:330px"><h1 style="top:20px;font-size:69px">CONNECT</h1><h1 style="bottom:16px;font-size:112px;color:#ffc83a">PLAY</h1></div>',
'mar':f'<div style="background:#06304a"><img src="{mi(2)}" style="height:520px;left:-80px;top:52px"><u style="top:0;height:200px;background:linear-gradient(#06304a 30%,#06304a00)"></u><u style="bottom:0;height:130px;background:linear-gradient(#06304a00,#06304af2)"></u><h1 style="top:18px;font-size:64px">O MAR<br>SE ABRIU</h1><p style="bottom:20px">Êxodo 14:22</p></div>',
'davi':f'<div style="{RAIO("#ffb52e","#ff9a1f")}"><img src="{pe("davi")}" style="width:410px;left:-22px;bottom:-6px"><h1 style="top:20px;font-size:100px;color:#7a1d12;text-shadow:0 4px 0 #ffe7a8">DAVI</h1><u style="bottom:0;height:120px;background:linear-gradient(#7a1d1200,#7a1d12)"></u><p style="bottom:20px;font-size:25px">“Eu venho a ti no nome do SENHOR”</p></div>'.replace('“Eu venho a ti no nome do SENHOR”','1 Samuel 17:45'),
'ester':f'<div style="{RAIO("#7a3fd0","#6a30be")}"><img src="{pe("ester")}" style="width:400px;left:-20px;bottom:-6px"><h1 style="top:20px;font-size:86px;color:#ffd75a">ESTER</h1><u style="bottom:0;height:120px;background:linear-gradient(#2b0f5400,#2b0f54)"></u><p style="bottom:20px;font-size:25px">Ester 4:14</p></div>',
'leao':f'<div style="background:radial-gradient(circle at 50% 56%,#39b6a4,#0f5f66 70%)"><i style="left:50%;top:56%;width:330px;height:330px;margin:-165px;border-radius:50%;background:#ffc83a"></i><img src="{b(S+"it-leao.webp")}" style="left:10px;top:170px;width:340px"><h1 style="top:22px;font-size:70px">CORAGEM</h1><p style="bottom:22px;font-size:25px">Daniel 6:22</p></div>',
'galileia':f'<div><img src="{mi(5)}" style="height:640px;left:-150px;top:-60px"><u style="top:0;height:160px;background:linear-gradient(#053a6bf2,#053a6b00)"></u><h1 style="top:18px;font-size:50px">MAR DA<br>GALILEIA</h1></div>',
'casa':'<div style="background:linear-gradient(#fff3dc,#ffe2b4);color:#5a1d2e"><h1 style="top:52px;font-size:47px;line-height:1.04;text-shadow:none;color:#5a1d2e;padding:0 18px">eu e minha casa <b style="display:block;font-size:61px;color:#e0431f;margin:10px 0;letter-spacing:-.05em">serviremos</b> ao SENHOR</h1><svg viewBox="0 0 48 40" style="left:120px;bottom:72px;width:120px"><path d="M4 22L24 5l20 17" fill="none" stroke="#e0431f" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/><path d="M10 20v17h28V20L24 8z" fill="#5a1d2e"/><path d="M20 37V26h8v11z" fill="#ffc83a"/></svg><p style="bottom:22px;color:#5a1d2e;font-size:25px">Josué 24:15</p></div>',
'correi':f'<div style="background:linear-gradient(160deg,#2456e0,#1a1f86)"><i style="left:-70px;top:320px;width:520px;height:44px;background:#ff5a3c;rotate:-16deg"></i><i style="left:-70px;top:372px;width:520px;height:20px;background:#ffc83a;rotate:-16deg"></i><img src="{b(S+"trofeu.webp")}" style="left:96px;top:196px;width:168px"><h1 style="top:24px;font-size:44px;line-height:1.03">Correi de tal maneira, que o alcanceis</h1><p style="bottom:22px;font-size:25px">1 Coríntios 9:24</p></div>',
'nova':f'<div><img src="{mi(8)}" style="height:560px;left:-100px;top:-10px"><u style="top:0;height:170px;background:linear-gradient(#6a3c00f5,#6a3c0000)"></u><h1 style="top:18px;font-size:51px;color:#ffe27a">NOVA<br>JERUSALÉM</h1><u style="inset:12px;border:5px solid #ffd75a;border-radius:6px;width:auto;height:auto"></u></div>'}
CSS=''.join("@font-face{font-family:O;font-weight:%d;src:url(data:font/woff2;base64,%s)}"%(k,base64.b64encode(open(f'/tmp/ft/node_modules/@fontsource/outfit/files/outfit-latin-{k}-normal.woff2','rb').read()).decode()) for k in(700,900))+'*{box-sizing:border-box;margin:0}div{position:relative;width:360px;height:506px;overflow:hidden;font-family:O;color:#fff}div>*{position:absolute}u{left:0;width:100%}h1{left:0;right:0;text-align:center;font-weight:900;letter-spacing:-.035em;line-height:.92;text-shadow:0 4px 0 #0005}p{left:0;right:0;text-align:center;font:700 22px/1.2 O;text-shadow:0 2px 3px #0006}'
async def m():
    async with async_playwright() as w:
        n=await w.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);p=await n.new_page(viewport={'width':360,'height':506})
        for k,h in P.items():
            await p.set_content(f'<style>{CSS}body{{margin:0}}</style>{h}');await p.evaluate('document.fonts.ready');await p.wait_for_timeout(150);await p.screenshot(path=f'/tmp/pos-{k}.png')
            from PIL import Image;Image.open(f'/tmp/pos-{k}.png').convert('RGB').save(S+f'pos-{k}.webp',quality=84,method=6)
        await n.close()
asyncio.run(m())
from PIL import Image
o=Image.new('RGB',(9*260,366),'#333')
for i,k in enumerate(P):o.paste(Image.open(f'/tmp/pos-{k}.png').convert('RGB').resize((250,352)),(i*260+5,7))
o.save('/home/claude/previa/fotos/pos.png')
