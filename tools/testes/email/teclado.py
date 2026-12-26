# Telas da conta com e-mail com o teclado aberto, em quatro tamanhos (26/12/2026). Mesmo preparo do conta.py.
import os,sys,asyncio,re
sys.argv=['x'];sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'.'))
import conta as C
from conta import *
from cruza import ARG
TEC=re.search(r'TEC="""(.*?)"""',open(C.AQ+'/../cadastro.py').read(),re.S).group(1)
async def main():
    sv=subprocess.Popen([sys.executable,C.AQ+'/../offline/srv.py',C.R,os.path.relpath('/tmp/fbx',C.AQ+'/../offline')],stderr=subprocess.DEVNULL,env={**os.environ,'GANCHO':'1'});time.sleep(1)
    try:
        async with async_playwright() as pw:
            b=await pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=ARG);limpa()
            for w,h,tec in((320,568,253),(375,667,260),(390,844,336),(430,932,346)):
                a=await celular(b,None,w,h);await a.add_init_script(TEC);await a.reload();await a.wait_for_timeout(1200);await a.mouse.click(190,300);await a.wait_for_timeout(1500);await a.click('#gt-new');await a.locator('.gt-ok i').click();await a.click('#gt-em')
                for m in('new','have','esq'):
                    await x(a,f"emForm('{m}')")
                    for i in('#ge-m','#ge-w'):
                        if m=='esq' and i=='#ge-w':continue
                        await a.tap(i);await a.evaluate('n=>__tec(n)',tec);await a.wait_for_timeout(700)
                        r=await a.evaluate("i=>{const q=k=>{const r=document.querySelector(k).getBoundingClientRect();return [Math.round(r.top),Math.round(r.bottom)]};return {campo:q(i),bt:q('#ge-go'),vh:visualViewport.height,kb:document.documentElement.classList.contains('kb')}}",i)
                        T(f'{w}x{h} {m} {i} à vista',r['campo'][0]>=0 and r['campo'][1]<=r['vh'],r)
                        if i=='#ge-w':T(f'{w}x{h} {m} botão à vista com a senha',r['bt'][1]<=r['vh'],r)
                        if w==320:await a.screenshot(path=f'/tmp/t/k_{m}{i[1:]}.png')
                        await a.evaluate("()=>{document.activeElement.blur();__tec(0)}");await a.wait_for_timeout(300)
                r=await a.evaluate("()=>{const g=document.getElementById('gate').getBoundingClientRect();return [g.top,g.height,innerHeight]}");T(f'{w}x{h} volta ao normal',r[0]==0 and r[1]==r[2],r);await a.c.close()
            await b.close()
    finally:sv.kill()
    print(C.ok,'certas',C.ruim,'falhas')
if __name__=='__main__':asyncio.run(main())
