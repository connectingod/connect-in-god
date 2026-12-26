# Virada de 1º/1/2027 sem internet: abrir de manhã e ficar com o app aberto na meia-noite (26/12/2026). Mesmo preparo do off.py.
import os,sys,asyncio,datetime
sys.argv=['x'];sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../email'))
import conta as C
from conta import *
from cruza import ARG
D=lambda q:datetime.datetime.fromisoformat(q+'-03:00')
SEED={'read':[0,1,2,3],'days':['2026-12-28','2026-12-29','2026-12-30'],'notes':{'0':'nota de dezembro'},'prof':{'name':'Maria','full':'Maria Exemplo Silva','photo':'','user':'maria.exemplo','genero':'F','nasc':'2000-05-10','pers':'ester'}}
async def abre(b,quando):
    c=await b.new_context(viewport={'width':390,'height':844},is_mobile=True,has_touch=True,locale='pt-BR',timezone_id='America/Sao_Paulo',ignore_https_errors=True);g=await c.new_page();g.c=c;g.erros=[];g.on('pageerror',lambda e:g.erros.append(str(e)[:200]))
    await g.clock.install(time=D(quando))
    await g.add_init_script("if(!localStorage.getItem('t0')){for(const k of ['t0','cig-sw-teste','cig-cloud','cig-cons','cig-tour','cig-tour27','cig-ou-sil','cig-an-periodo-de-teste-2026-12-31'])localStorage.setItem(k,'1');localStorage.setItem('cig-v1',JSON.stringify(%s));localStorage.setItem('cig-acc','{\"e\":\"pessoa@exemplo.com\",\"at\":1}')}"%json.dumps(SEED))
    await g.goto(C.U);await g.wait_for_timeout(1200);await g.mouse.click(190,300);await g.clock.run_for(9000);await g.wait_for_timeout(4000)
    for _ in range(8):
        await g.clock.run_for(8000);await g.wait_for_timeout(400)
    return g
async def fecha(g):
    L=[]
    for _ in range(10):
        r=await g.evaluate("()=>{const q=s=>document.querySelector(s);if(q('#tour.on')){(q('#tr-ok')||q('#tour .btn')).click();return 'tour'}if(q('#modal.on')){const t=document.getElementById('m-t').textContent;document.getElementById('m-ok').click();return t}if(q('#an.on')){document.getElementById('an-x').click();return 'anúncio'}return ''}")
        if r and (not L or L[-1]!=r):L.append(r)
        await g.clock.run_for(900);await g.wait_for_timeout(150)
    return L
async def main():
    sv=subprocess.Popen([sys.executable,C.AQ+'/../offline/srv.py',C.R,'stub'],stderr=subprocess.DEVNULL,env={**os.environ,'GANCHO':'1'});time.sleep(1)
    try:
        async with async_playwright() as pw:
            b=await pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=ARG)
            print('1. abre sem internet na manhã de 1º/1');g=await abre(b,'2026-12-31T20:00');T('sw no controle',await g.evaluate('!!navigator.serviceWorker.controller'));await fecha(g)
            await g.c.set_offline(True);await g.clock.set_system_time(D('2027-01-01T08:00')) if False else await g.clock.fast_forward(12*3600*1000);await g.wait_for_timeout(1500);await g.reload();await g.wait_for_timeout(1000);await g.mouse.click(190,300);await g.clock.run_for(9000);await g.wait_for_timeout(800)
            L=await fecha(g);T('aviso da virada',any('2027' in x for x in L),L);T('leituras zeradas, nota mantida',(await x(g,'S.read'))==[] and (await x(g,'S.notes')).get('0')=='nota de dezembro',[await x(g,'S.read'),await x(g,'todayS')]);T('dia do plano',await x(g,'TI')==0,await x(g,'TI'));T('leitura abre sem internet',await g.evaluate("(()=>{const b=[...document.querySelectorAll('#v-hoje .hero button')].find(x=>/Ler/i.test(x.textContent));b.click();return 1})()")==1);await g.wait_for_timeout(1500);T('texto de Gênesis','céus' in await g.evaluate("document.getElementById('sh-text').innerText"));print('  erros',g.erros);await g.c.close()
            print('2. app aberto, sem internet, na meia-noite');g=await abre(b,'2026-12-31T22:00');await fecha(g);await g.evaluate("document.getElementById('sh-x')&&document.getElementById('sh-x').click()");await g.evaluate("document.querySelectorAll('.sheet.on,.modal.on').forEach(m=>m.classList.remove('on'))");await g.c.set_offline(True);t0=await x(g,'todayS');await g.clock.fast_forward(2*3600*1000+60000)
            for _ in range(8):await g.clock.run_for(30000);await g.wait_for_timeout(400)
            await g.wait_for_timeout(1500);print('  motivo',await g.evaluate("()=>[document.hidden,(document.activeElement||{}).tagName,[...document.querySelectorAll('.sheet.on,.modal.on,#tour.on')].map(e=>e.id+' '+e.innerText.slice(0,80)),navigator.onLine,!!navigator.serviceWorker.controller,new Date().toString(),[...document.querySelectorAll('textarea')].filter(t=>t.offsetParent&&t.value.trim()).map(t=>t.id)]"));print('  antes',t0,'depois',await x(g,'todayS'));T('virou sozinho',await x(g,'todayS')=='2027-01-01',await g.evaluate('location.href'));print('  erros',g.erros);await g.c.close()
            await b.close()
    finally:sv.kill()
    print(C.ok,'certas',C.ruim,'falhas')
if __name__=='__main__':asyncio.run(main())
