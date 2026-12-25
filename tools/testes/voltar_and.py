"""Botão voltar do Android: fecha a janela de cima, depois a tela do menu, depois leva para a Hoje; só então avisa e sai. No iPhone, nada muda."""
from base import *;import dados
from regras import regra_de
UA='Mozilla/5.0 (Linux; Android 14; SM-A546E) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Mobile Safari/537.36'
IP='Mozilla/5.0 (iPhone; CPU iPhone OS 18_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.1 Mobile/15E148 Safari/604.1'
VE="(()=>{const W=[...document.querySelectorAll('.modal.on,.sheet.on,[role=\"dialog\"].on')].map(e=>e.id);return {w:W,v:(document.querySelector('.view.on')||{}).id,t:document.getElementById('toast').classList.contains('on')?document.getElementById('toast').textContent:''}})()"
async def main():
    C=Conta()
    async with async_playwright() as pw:
        nav=await navegador(pw)
        async def abre(ua=UA,D=None,quando='2026-12-26T16:00:00-03:00',conta=None,b=None,ls=None):
            a=Aparelho(nav,b or dados.semente(Banco()),dict(conta or GOOGLE));a.ua=ua;await a.liga(quando,D or dados.rico('2026-12-26',78,12),{**BASE_LS(quando[:10]),**(ls or {})},espera=8);await a.limpa();return a
        async def volta(a):
            try:await a.p.go_back(timeout=1500,wait_until='commit')
            except Exception:pass
            await a.passa(500,2)
        toca=lambda a:a.js("document.querySelector('.top .logo,.top').click()")
        # iPhone: nada no histórico
        i=await abre(IP);n0=await i.js('history.length');await toca(i);await i.x('openDay(4)');await i.passa(500);await i.js("document.getElementById('sh-x').click()");C.ok('iPhone: histórico igual',await i.js('history.length')==n0,(n0,await i.js('history.length')));await i.c.close()
        # telas do menu
        a=await abre();await toca(a);await volta(a);e=await a.js(VE);C.ok('Hoje sem nada aberto: avisa','voltar de novo para sair' in e['t'],e);await toca(a)
        for t in('plano','conq','jejum','perfil'):
            await a.js("t=>[...document.querySelectorAll('#tabs [data-v]')].find(e=>e.dataset.v===t).click()",t);await a.passa(200);await volta(a);e=await a.js(VE);C.ok(f'aba {t}: volta para a Hoje',e['v']=='v-hoje',e)
        ks=await a.js("[...document.querySelectorAll('#v-mais [data-go]')].map(e=>e.dataset.go)");R=[]
        for k in dict.fromkeys(ks):
            await a.js("document.getElementById('mn').click()");await a.passa(250);await a.js("k=>[...document.querySelectorAll('#v-mais [data-go]')].find(e=>e.dataset.go===k).click()",k);await a.passa(300);v=(await a.js(VE))['v'];await volta(a);e1=await a.js(VE);await volta(a);e2=await a.js(VE)
            if e1['v']!='v-mais' or e2['v']!='v-hoje':R.append((k,v,e1['v'],e2['v']))
            await toca(a);await a.vai('hoje')
        C.ok(f'{len(dict.fromkeys(ks))} telas do menu: menu e depois Hoje, sem tocar entre um e outro',not R,R)
        # janelas
        J=[('sheet','openDay(4)'),('vsm','openDay(4);await espera(900);document.querySelector("#sh-text .vs").click()'),('cm','document.getElementById("vv-card").click()'),('ser','openSer("s1")'),('prg-sh','openSer("s1");await espera(300);document.getElementById("se-prg").click()'),('pn-sh','pnAbre(null,"novo")'),('lvs','lvlsOpen()'),('pe-sh','peAbre(2)'),('pg-sh','pgAbre()'),('il-sh','openIl("arca-noe")'),('il-zm','openIl("arca-noe");await espera(500);document.getElementById("il-amp").click()'),('ea-sh','eaAbre()'),('ep-sh','epAbre()'),('es-sh','esAbre(S.books.find(b=>b.st==="lido"||b.s==="lido"||b.fim)?.id||S.books[0].id)'),('ct-sh','ctEscreve()'),('po-sh','poAbre()'),('og','ogAbre()'),('ogm','ogMenu(S.goals[0].id)'),('lp','lpOpen()'),('pvc-sh','document.querySelector("#pvso [data-pvs=cm]").click()'),('rv-sh','rvAbrir()'),('modal','modal("inicio","Teste","Texto","Entendi")'),('modal','modal("cf_lixo","Excluir?","Texto","Excluir",()=>{window.__apagou=1},true)')]
        for w,x in J:
            await a.limpa();await a.vai('hoje');await toca(a)
            try:await a.x("(async()=>{const espera=ms=>new Promise(r=>setTimeout(r,ms));"+x+"})()&&0")
            except Exception as er:C.ok(f'janela {w} abre',False,str(er)[:200]);continue
            await a.passa(1800,4);e0=await a.js(VE)
            if w not in e0['w']:C.ok(f'janela {w} abre',False,e0);continue
            await volta(a);e1=await a.js(VE);C.ok(f'janela {w}: fecha só ela',w not in e1['w'] and e1['v']==e0['v'] and set(e1['w'])<=set(e0['w'])|{'modal'} and '//localhost' in a.p.url,(e0,e1))
        C.ok('voltar numa confirmação cancela',not await a.js('window.__apagou||0'))
        await a.limpa();await a.vai('hoje');await toca(a);await a.x("(async()=>{const espera=ms=>new Promise(r=>setTimeout(r,ms));openDay(4);await espera(900);document.querySelector('#sh-text .vs').click()})()&&0");await a.passa(1500,3);await volta(a);await volta(a);e=await a.js(VE);C.ok('leitura com o menu do versículo: dois voltares fecham os dois',e['w']==[] and e['v']=='v-hoje',e)
        # 3D
        await toca(a);await a.x("openIl('candelabro')");await a.passa(700);await a.js("document.getElementById('il-3b').click()");await a.passa(900,2);await volta(a);e=await a.js(VE);C.ok('3D: fecha o 3D e fica no desenho',e['w']==['il-sh'] and not await a.js("!!document.querySelector('#il-3f iframe')"),e);await a.limpa()
        # sair do app
        await a.vai('hoje');await toca(a);await volta(a);e=await a.js(VE);await volta(a);C.ok('avisa e, no voltar seguinte, sai','sair' in e['t'] and 'localhost' not in a.p.url,(e['t'],a.p.url));E_=[x for x in a.erros if 'sessionStorage' not in x];C.ok('sem erro',not E_,E_[:4]);await a.c.close()
        # obrigatórias, passo a passo, recarga, painel
        D=dados.rico('2026-12-26',78,12);D['prof'].pop('user',None);a=Aparelho(nav,Banco(),dict(GOOGLE));a.ua=UA;await a.liga('2026-12-26T16:00:00-03:00',D,BASE_LS('2026-12-26'),espera=10);await a.passa(4000,3);e0=await a.js(VE);await toca(a);await volta(a);e=await a.js(VE);C.ok('cadastro obrigatório continua aberto','modal' in e0['w'] and 'modal' in e['w'],(e0,e));await a.c.close()
        a=await abre();await toca(a);await a.x('boasVindas()');await a.passa(700);await volta(a);e=await a.js(VE);p0=await a.js("document.getElementById('tr-t').textContent");await a.x('tourVai(1)');await a.x('tourVai(1)');await a.passa(400);await toca(a);await volta(a);e2=await a.js(VE);C.ok('passo a passo: volta um passo e não fecha','tour' in e['w'] and 'tour' in e2['w'],(e,e2));await a.x("document.getElementById('tour').classList.remove('on')")
        await toca(a);await a.p.reload();await a.passa(9000,5);await a.limpa();await a.x('lvlsOpen()');await a.passa(400);await volta(a);e=await a.js(VE);C.ok('depois de recarregar ainda fecha a janela','lvs' not in e['w'] and 'localhost' in a.p.url,(e,a.p.url));C.ok('sem erro',not a.erros,a.erros[:3]);await a.c.close()
        # entrada
        a=Aparelho(nav,Banco(),None);a.ua=UA;await a.liga('2026-12-26T16:00:00-03:00',None,{},espera=10);await a.js("document.getElementById('gt-new').click()");await a.passa(300);await volta(a);C.ok('entrada: volta para a primeira tela',await a.js("!document.getElementById('gt-a').hidden&&document.getElementById('gt-b').hidden"));C.ok('sem erro',not a.erros,a.erros[:3]);await nav.close()
    C.fim()
if __name__=="__main__":asyncio.run(main())
