import asyncio;from testa import *
async def m():
    async with async_playwright() as pw:
        b=await pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        for k in('jogos','ranking','conquistas','loja'):
            p=await abre(b,hash='#'+k);await p.screenshot(path=F+'n-'+k+'.png');await p.screenshot(path=F+'t-'+k+'.png',full_page=True);print(k,p.erros,await p.evaluate(LARGO),await p.evaluate('document.documentElement.scrollWidth'));await p.context.close()
        await b.close()
asyncio.run(m())
