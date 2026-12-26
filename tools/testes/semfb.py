# O Firebase não carrega na abertura e a internet volta depois: a entrada e o backup têm de voltar sozinhos (26/12/2026). No motor do Safari: offline/volta_wk.py.
import os,asyncio,sys
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'.'))
from base import *
import dados
async def main():
    async with async_playwright() as pw:
        nav=await navegador(pw)
        for quem in('nova','antiga'):
            b=Banco();a=Aparelho(nav,b,None if quem=='nova' else GOOGLE);falha={'v':True};rota=a._rota
            async def r2(r):
                if falha['v'] and 'firebasejs' in r.request.url:return await r.abort()
                return await rota(r)
            a._rota=r2
            D=None if quem=='nova' else dados.rico()
            if quem=='nova':await a.liga('2026-12-27T10:00:00-03:00',None)
            else:
                b.contas[GOOGLE['uid']]=GOOGLE;await a.liga('2026-12-27T10:00:00-03:00',D,BASE_LS('2026-12-27'))
            await a.passa(12000,8);print(quem,'FBX',await a.js('!!window.FBX'),'porta',await a.js("!document.getElementById('gate').hidden"))
            falha['v']=False;await a.js("window.dispatchEvent(new Event('online'))");await a.passa(20000,14);print('  voltou a internet: FBX',await a.js('!!window.FBX'),'url',a.p.url)
            if quem=='nova':
                await a.js("document.getElementById('gt-new').click()");await a.passa(300);await a.js("document.getElementById('gt-ck').closest('label').click()");await a.js("document.getElementById('gt-go').click()");await a.passa(2500,3);print('  toque em Continuar:',await a.js("document.getElementById('gate').hidden?'entrou':document.getElementById('gt-msg').textContent"))
            else:
                await a.x("(()=>{S.notes[5]='sem firebase';save('notes');return 1})()");await a.passa(15000,10);print('  backup gravado',any(p.startswith('backups/') for p in b.d),await a.js("document.getElementById('cl-txt').textContent"))
            # e se a página tentar de novo o import?
            print('  import de novo',await a.js("import('https://www.gstatic.com/firebasejs/10.12.2/firebase-app.js').then(()=>'ok',e=>String(e).slice(0,80))"))
            print(a.erros[:3]);await a.c.close()
        await nav.close()
if __name__=='__main__':asyncio.run(main())
