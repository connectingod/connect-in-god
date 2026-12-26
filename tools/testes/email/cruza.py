# Cruzamentos (26/12/2026): conta com e-mail, sem internet, avisos do líder, suporte, backup e saída da conta. Mesmo preparo do conta.py.
import os,sys,asyncio
sys.argv=['x'];sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'.'))
import conta as C
from conta import *
ARG=['--disable-features=LocalNetworkAccessChecks,LocalNetworkAccessChecksWebSockets','--ignore-certificate-errors','--no-proxy-server','--host-resolver-rules=MAP www.gstatic.com 127.0.0.1:8443,MAP fonts.googleapis.com 127.0.0.1:8443,MAP fonts.gstatic.com 127.0.0.1:8443']
def poemural(L):
    f=lambda v:{'stringValue':v} if isinstance(v,str) else {'integerValue':str(v)}
    return http('PATCH',FS+'/mural/avisos',{'fields':{'at':f(1),'L':{'arrayValue':{'values':[{'mapValue':{'fields':{k:f(v) for k,v in m.items()}}} for m in L]}}}})
async def segue(g,n=14):
    for _ in range(n):
        await g.evaluate("()=>{const q=s=>document.querySelector(s);if(q('#tour.on'))(q('#tr-ok')||q('#tour .btn')).click();else if(q('#modal.on')&&document.getElementById('m-names').hidden)document.getElementById('m-ok').click();else if(q('#an.on'))document.getElementById('an-x').click();else if(!document.getElementById('cal-skip').hidden)(q('#cal-skip button')||document.getElementById('cal-skip')).click()}");await g.wait_for_timeout(400)
async def cad(g,f,n,u,gn='F'):
    await espera(g,'#m-full',15000);await g.fill('#m-full',f);await g.fill('#m-nasc','2000-05-10');await g.click(f'#m-gn [data-gn={gn}]');await g.fill('#m-in',n);await g.fill('#m-user',u);await g.wait_for_timeout(2500);await g.screenshot(path='/tmp/t/x_cad.png');await g.click('#m-ok');await g.wait_for_timeout(3500);await segue(g)
async def go(g,k):await g.evaluate("k=>{document.querySelectorAll('.modal.on,.sheet.on').forEach(m=>m.classList.remove('on'));const b=document.createElement('button');b.dataset.go=k;document.body.append(b);b.click();b.remove()}",k);await g.wait_for_timeout(700)
async def main():
    sv=subprocess.Popen([sys.executable,C.AQ+'/../offline/srv.py',C.R,os.path.relpath('/tmp/fbx',C.AQ+'/../offline')],stderr=subprocess.DEVNULL,env={**os.environ,'GANCHO':'1'});time.sleep(1)
    try:
        async with async_playwright() as pw:
            b=await pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=ARG)
            limpa();privac(True);agora=int(time.time()*1000)
            poemural([{'id':'m1','t':'Encontro de jovens','p':'Sábado, 19h. Detalhes: https://exemplo.com/x?a=1&b=2.','at':agora-3600000}])
            LS={'cig-sw-teste':'1'}
            a=await celular(b,LS);await form(a);await manda(a,'ana@exemplo.com','segredo123');T('espera',await espera(a,'#gt-v'));await a.wait_for_timeout(700)
            print('A. sem internet antes de confirmar');await a.wait_for_timeout(9000)
            #print('  controlado pelo sw',await a.evaluate('!!navigator.serviceWorker.controller'))
            if not await a.evaluate('!!navigator.serviceWorker.controller'):await a.reload();await a.wait_for_timeout(7000)
            await a.c.set_offline(True);await a.reload();await a.wait_for_timeout(1200);await a.mouse.click(190,300);await a.wait_for_timeout(11000)
            print('  tela:',[k for k in('gt-a','gt-b','gt-e','gt-v') if await vis(a,'#'+k)],'gate',await vis(a,'#gate'),await a.evaluate('!!window.FBX'));await a.screenshot(path='/tmp/t/x_off_pend.png')
            if await vis(a,'#gv-ok'):await a.click('#gv-ok');await a.wait_for_timeout(3500);print('  aviso:',await txt(a,'#gv-x') if await vis(a,'#gv-x') else '(nada)')
            await a.c.set_offline(False);abre('ana@exemplo.com');T('voltou e entrou sozinho',await espera(a,'#m-full',25000))
            await cad(a,'Ana Maria Souza','Ana','ana.souza');uid=conta('ana@exemplo.com')['localId'];T('@ gravado','fields' in doc('usuarios/ana.souza'));m=await ate(lambda:doc('members/'+uid).get('fields'),12);T('painel: registro com e-mail',m and m['conta']['stringValue']=='email' and m['faixa']['stringValue']=='25a34' and 'nasc' not in m,m)
            print('B. avisos com conta de e-mail');await go(a,'hoje');await a.click('#nv');await a.wait_for_timeout(900);T('aviso no sininho','Encontro de jovens' in await txt(a,'#v-nov'));T('link certo',await a.evaluate("(document.querySelector('#v-nov .mu-i a')||{}).href")=='https://exemplo.com/x?a=1&b=2');await a.screenshot(path='/tmp/t/x_nov.png')
            print('C. resto do app com conta de e-mail')
            await go(a,'sug');await a.evaluate("document.querySelector('[data-st=problema]').click()");await a.fill('#sg-x','Mensagem de teste');await a.click('#sg-go');await a.wait_for_timeout(2500);n=len(http('GET',FS+'/feedback').get('documents',[]));T('suporte',n==1,n)
            await go(a,'hoje');await a.evaluate("document.getElementById('po-sh')&&0");await x(a,"document.querySelector('#h-po button,#h-po').click()");await a.wait_for_timeout(700);await a.evaluate("document.querySelector('#po-sh [data-pot]')&&document.querySelector('#po-sh [data-pot]').click()");await a.screenshot(path='/tmp/t/x_po.png')
            await x(a,"(()=>{S.notes['0']='nota da ana';save('notes',50);S.read=[0,1];saveLocal();return 1})()");await a.wait_for_timeout(9000);bk=doc('backups/'+uid);T('backup','fields' in bk)
            await go(a,'cfg');T('Trocar a senha à vista',await vis(a,'#ac-pw'));T('status do backup',(await txt(a,'#cl-txt')).startswith('Backup ativo'),await txt(a,'#cl-txt'));await a.screenshot(path='/tmp/t/x_cfg.png')
            print('D. conta de e-mail sem internet');await a.c.set_offline(True);await a.reload();await a.wait_for_timeout(1200);await a.mouse.click(190,300);t=time.time();await a.wait_for_timeout(3000)
            T('abre sem porta de entrada',not await vis(a,'#gate'));T('com os dados',(await x(a,'S.notes')).get('0')=='nota da ana');await a.wait_for_timeout(9000);T('conta reconhecida sem internet',await x(a,'!!clUser()&&emSo(clUser())'));T('não é pendente',await x(a,'!emU'))
            await go(a,'cfg');print('  backup diz:',await txt(a,'#cl-txt'),'|',await txt(a,'#bb-of'));await a.click('#ac-pw');await a.wait_for_timeout(500);await a.click('#m-ok');await a.wait_for_timeout(2500);print('  trocar senha offline:',await txt(a,'#toast'))
            await x(a,"(()=>{S.notes['1']='feita sem internet';save('notes',50);return 1})()");await a.wait_for_timeout(6000);at0=int(doc('backups/'+uid)['fields']['at']['integerValue']);await a.c.set_offline(False);r=await ate(lambda:int(doc('backups/'+uid)['fields']['at']['integerValue'])>at0,80);T('backup vai quando a internet volta',bool(r))
            print('E. sair sem internet');await a.c.set_offline(True);await a.wait_for_timeout(500);await go(a,'cfg');await a.click('#ac-out');await a.wait_for_timeout(500);await a.click('#m-ok');await a.wait_for_timeout(7500);T('porta de entrada',await vis(a,'#gt-a'),[await vis(a,'#gate')]);print('  botões:',await txt(a,'#gt-new'),'|',await txt(a,'#gt-have'))
            await a.reload();await a.wait_for_timeout(1200);await a.mouse.click(190,300);await a.wait_for_timeout(13000);T('reabrir sem internet e sem conta: porta de entrada',await vis(a,'#gt-a'));await a.screenshot(path='/tmp/t/x_off_sai.png')
            await a.click('#gt-new');await a.wait_for_timeout(300)
            if not await a.evaluate("document.getElementById('gt-ck').checked"):await a.locator('.gt-ok i').click()
            await a.click('#gt-em');await manda(a,'ana@exemplo.com','segredo123');await a.wait_for_timeout(4000);T('avisa que falta internet','internet' in await txt(a,'#ge-x'),await txt(a,'#ge-x'))
            await a.c.set_offline(False);await a.wait_for_timeout(1500);await a.fill('#ge-w','segredo123');await a.click('#ge-go');await a.wait_for_timeout(5000);T('entra quando volta',not await vis(a,'#gate') and (await x(a,'S.notes')).get('1')=='feita sem internet')
            print('F. virada sem internet');print('  erros',a.erros);await a.c.close();await b.close()
    finally:sv.kill()
    print(C.ok,'certas',C.ruim,'falhas')
if __name__=='__main__':asyncio.run(main())
