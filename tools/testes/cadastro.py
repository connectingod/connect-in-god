"""Primeiro acesso (26/12/2026): a janela de cadastro precisa rolar com o dedo e deixar o botão à vista em qualquer celular, com e sem teclado; o que falta preencher é mostrado."""
from base import *;import dados
from regras import regra_de
TEC="""(()=>{const E=new EventTarget();let vh=null;E.scale=1;E.offsetTop=0;Object.defineProperty(E,'height',{get:()=>vh||innerHeight});Object.defineProperty(E,'width',{get:()=>innerWidth});Object.defineProperty(window,'visualViewport',{get:()=>E,configurable:true});window.__tec=n=>{vh=n?innerHeight-n:null;E.dispatchEvent(new Event('resize'))}})()"""
MED="""()=>{const b=document.querySelector('#modal .mbox'),R=e=>e.getBoundingClientRect(),ok=R(document.getElementById('m-ok')),c=R(b);return {on:document.getElementById('modal').classList.contains('on'),t:document.getElementById('m-t').textContent,rola:b.scrollHeight-b.clientHeight,top:Math.round(b.scrollTop),ok:ok.top>=0&&ok.bottom<=innerHeight+1,dentro:c.top>=0&&c.bottom<=innerHeight+1,lado:document.documentElement.scrollWidth<=innerWidth&&b.scrollWidth<=b.clientWidth+1,h:innerHeight}}"""
VIS="""k=>{const e=document.querySelector(`#m-names [data-cp=${k}]`),r=e.getBoundingClientRect(),f=document.querySelector('#modal .row').getBoundingClientRect(),fixo=getComputedStyle(document.querySelector('#modal .row')).position==='sticky',fim=Math.min(window.visualViewport.height,fixo?f.top:1e9);return {ve:r.top>=-1&&r.bottom<=fim+1,r:[Math.round(r.top),Math.round(r.bottom)],fim:Math.round(fim),foco:(document.activeElement||{}).id,falta:e.classList.contains('cp-f')}}"""
def zero(**k):
    D=dados.novo();D['prof']={**D['prof'],'name':'','full':'','user':'','genero':'','nasc':'',**k};return D
async def dedo(a,dy):
    """arrasta de verdade com o dedo, no meio da janela"""
    c=await a.c.new_cdp_session(a.p);y=a.h*.55;x=a.w/2;await c.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':[{'x':x,'y':y}]})
    for i in range(1,11):await c.send('Input.dispatchTouchEvent',{'type':'touchMove','touchPoints':[{'x':x,'y':y-dy*i/10}]});await a.p.wait_for_timeout(16)
    await c.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]});await a.passa(400,2);await a.p.wait_for_timeout(300)
async def main():
    C=Conta()
    async with async_playwright() as pw:
        nav=await navegador(pw)
        for w,h in [(320,480),(320,568),(360,640),(375,553),(390,664),(390,844),(430,932),(844,390)]:
            a=Aparelho(nav,Banco(regra_de()),dict(GOOGLE),w=w,h=h);await a.liga('2026-12-26T16:00:00-03:00',zero(),BASE_LS('2026-12-26'),espera=8);r=await a.js(MED);C.ok(f'{w}x{h} abre no alto, com o botão à vista',r['on'] and r['t'].startswith('Bem-vindo') and r['top']==0 and r['ok'] and r['dentro'] and r['lado'],r)
            for _ in range(12):
                await dedo(a,h*.4);v=await a.js(VIS,'u')
                if v['ve']:break
            C.ok(f'{w}x{h} o dedo rola até o último campo',v['ve'],[v,await a.js(MED)])
            for _ in range(12):await dedo(a,h*.4)
            q=await a.js("()=>{const p=document.querySelector('#modal .req-n').getBoundingClientRect(),f=document.querySelector('#modal .row').getBoundingClientRect();return [p.bottom,f.top]}");C.ok(f'{w}x{h} no fim nada fica atrás do botão',q[0]<=q[1]+1,q);C.ok(f'{w}x{h} sem erro',not a.erros,a.erros);await a.c.close()
        # preencher com toques, com o teclado abrindo e fechando, e errando de propósito
        for w,h,tec in [(320,568,260),(390,844,336)]:
            b=Banco(regra_de());a=Aparelho(nav,b,dict(GOOGLE),w=w,h=h);await a.liga('2026-12-26T16:00:00-03:00',zero(),BASE_LS('2026-12-26'),espera=8,antes=TEC);n=f'{w}x{h}'
            async def falta(k,nome):
                await a.p.tap('#m-ok');await a.passa(1500,3);v=await a.js(VIS,k);C.ok(f'{n} avisa e vai até {nome}',v['ve'] and v['falta'],v)
            async def escreve(i,t):
                await a.p.tap(i);await a.js("n=>__tec(n)",tec);await a.passa(400);k=await a.js("i=>document.querySelector(i).closest('[data-cp]').dataset.cp",i);v=await a.js("i=>{const r=document.querySelector(i).getBoundingClientRect();return [r.top,r.bottom,visualViewport.height]}",i);C.ok(f'{n} com o teclado aberto, {i} fica à vista',v[0]>=0 and v[1]<=v[2],v);await a.p.keyboard.type(t);y=await a.js("document.querySelector('#modal .mbox').scrollTop");await a.js("()=>{document.activeElement.blur();__tec(0)}");await a.passa(1200,2);z=await a.js("document.querySelector('#modal .mbox').scrollTop");m=await a.js("()=>{const b=document.querySelector('#modal .mbox');return b.scrollHeight-b.clientHeight}");C.ok(f'{n} fechar o teclado não joga a tela para o alto',abs(z-min(y,m))<3,[y,z,m])
            await falta('f','o nome');await escreve('#m-full','Maria da Silva');await falta('g','o gênero');await a.foto(f'cad_falta_{w}')
            await a.p.tap('#m-gn [data-gn=F]');await falta('n','a data de nascimento');await a.p.fill('#m-nasc','2006-04-10');await falta('a','o apelido');await escreve('#m-in','Mari');await falta('u','o @');await escreve('#m-user','mari.silva');await a.foto(f'cad_fim_{w}')
            await a.p.tap('#m-ok');await a.passa(3000,4);p=(await a.S())['prof'];C.ok(f'{n} cadastro salvo',[p['full'],p['name'],p['genero'],p['nasc'],p['user']]==['Maria da Silva','Mari','F','2006-04-10','mari.silva'],p);C.ok(f'{n} segue para o passo a passo ou para a saudação',await a.js("!document.querySelector('#modal.on #m-names:not([hidden])')"));C.ok(f'{n} sem erro',not a.erros and not b.negados,[a.erros,b.negados[:2]]);await a.c.close()
        # quem já usa o app e só precisa completar
        for falta,q in [({'nasc':''},'n'),({'nasc':'','genero':''},'gn'),({'full':''},'tudo')]:
            D=dados.rico();D['prof'].update(falta);a=await celular(nav,'2026-12-26T16:00:00-03:00',D,Banco(regra_de()),w=320,h=568);await a.x("perfilGarante()" if q!='tudo' else "askName(()=>{},true)");await a.passa(2500,3);r=await a.js(MED);C.ok(f'completar ({q}) cabe ou rola, com o botão à vista',r['on'] and r['ok'] and r['dentro'] and r['lado'],r);await a.foto(f'cad_comp_{q}');await a.c.close()
        # as outras janelas do mesmo tipo: nenhuma pode ficar com o fim fora do alcance
        a=await celular(nav,'2026-12-26T16:00:00-03:00',dados.rico(),w=320,h=480)
        for n,x in [('texto longo',"modal('inicio','Título de teste',Array(60).fill('texto comprido').join(' '),'Certo',null,true)"),('objetivo','ogAbre()'),('versículo','openVs(0,1,1)'),('níveis','lvlsOpen()'),('aviso do Ouvir',"$('ou-av').classList.add('on')")]:
            await a.limpa();await a.x(x);await a.passa(900,2);r=await a.js("""()=>{const m=document.querySelector('.modal.on');if(!m)return null;let ruim=[];m.querySelectorAll('button,input,textarea').forEach(e=>{if(!e.offsetParent)return;const r=e.getBoundingClientRect();if(!r.height||r.bottom<=innerHeight+1&&r.top>=-1)return;for(let p=e.parentElement;p;p=p.parentElement){if(/auto|scroll/.test(getComputedStyle(p).overflowY)&&p.scrollHeight>p.clientHeight+1)return;if(p===m)break}ruim.push(e.id||e.className||e.textContent.slice(0,20))});return {id:m.id,ruim,lado:m.scrollWidth<=m.clientWidth+1}}""");C.ok(f'janela {n}: tudo ao alcance',r and not r['ruim'] and r['lado'],r)
        C.ok('sem erro',not a.erros,a.erros);await a.c.close();await nav.close()
    C.fim()
if __name__=='__main__':asyncio.run(main())
