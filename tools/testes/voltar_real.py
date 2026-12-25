"""O mesmo botão voltar, mas apertado na interface do Chrome (Alt+Esquerda numa janela de verdade), com toques de verdade: confere se o Chrome não pula as entradas."""
import subprocess,os
from base import *;import dados
from voltar_and import UA,VE
async def main():
    C=Conta();os.environ['DISPLAY']=':97';x=subprocess.Popen(['Xvfb',':97','-screen','0','1000x1100x24','-nolisten','tcp'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);await asyncio.sleep(1.5)
    async with async_playwright() as pw:
        nav=await pw.chromium.launch(executable_path='/usr/bin/google-chrome',headless=False,args=['--no-first-run','--window-size=900,1050','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
        a=Aparelho(nav,dados.semente(Banco()),dict(GOOGLE),movel=False);a.ua=UA;await a.liga('2026-12-26T16:00:00-03:00',dados.rico('2026-12-26',78,12),BASE_LS('2026-12-26'),espera=9);await a.limpa();await a.p.clock.resume()
        async def tecla():
            j=subprocess.run(['xdotool','search','--name','Connect in God'],capture_output=True,text=True).stdout.split()
            for w in j[-1:]:subprocess.run(['xdotool','windowfocus',w],stderr=subprocess.DEVNULL)
            subprocess.run(['xdotool','key','--clearmodifiers','alt+Left']);await a.p.wait_for_timeout(900)
        async def clica(s):await a.p.locator(s).first.scroll_into_view_if_needed();await a.p.locator(s).first.click();await a.p.wait_for_timeout(700)
        ve=lambda:a.js(VE);url=lambda:a.p.url
        print('   ativação:',await a.js("[navigator.userActivation.hasBeenActive,history.length]"))
        await clica('#h-open');e=await ve();print('   abriu',e,await a.js('history.length'));await tecla();e=await ve();C.ok('leitura fecha com o voltar do Chrome',e['w']==[] and 'localhost' in url(),(e,url()))
        await clica('#h-open');await a.p.wait_for_timeout(800);await clica('#sh-text .vs');e0=await ve();await tecla();e1=await ve();await tecla();e2=await ve();C.ok('menu do versículo e leitura: dois voltares seguidos, sem tocar no meio','vsm' in e0['w'] and e1['w']==['sheet'] and e2['w']==[] and 'localhost' in url(),(e0,e1,e2,url()))
        await clica('#mn');await clica('#v-mais [data-go=obj]');await clica('#og-new');e0=await ve();await tecla();e1=await ve();await tecla();e2=await ve();await tecla();e3=await ve();C.ok('objetivo novo, Objetivos e menu: três voltares seguidos chegam à Hoje',e0['w']==['og'] and e1['w']==[] and e1['v']=='v-obj' and e2['v']=='v-mais' and e3['v']=='v-hoje' and 'localhost' in url(),(e0,e1,e2,e3))
        await clica('#tabs [data-v=plano]');await tecla();e=await ve();C.ok('Plano volta para a Hoje',e['v']=='v-hoje',e)
        await clica('#tabs [data-v=hoje]');await tecla();e=await ve();C.ok('Hoje: avisa','sair' in e['t'] and 'localhost' in url(),e);await tecla();C.ok('segundo voltar sai',"localhost" not in url(),url());await nav.close()
    x.terminate();C.fim()
if __name__=="__main__":asyncio.run(main())
