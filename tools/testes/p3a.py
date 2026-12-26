"""Entrada: pessoa nova, aparelho novo, com as regras reais do banco."""
from base import *;import dados,sys
from regras import regra_de
P=8131;URL=f'http://localhost:{P}/index.html'
async def est(a):return await a.js("()=>({w:[...document.querySelectorAll('.modal.on,.sheet.on,#an.on,#tour.on')].map(e=>e.id),v:(document.querySelector('.view.on')||{}).id,gate:document.getElementById('gate').hidden?'':[...document.querySelectorAll('#gate>*,#gate section,#gate div[id]')].filter(e=>/^gt-[abc]$/.test(e.id)&&!e.hidden).map(e=>e.id).join(),cal:!document.getElementById('cal-skip').hidden,m:document.querySelector('#modal.on')?document.getElementById('m-t').textContent+' | '+document.getElementById('m-ok').textContent:'',toast:document.querySelector('#toast.on')?document.getElementById('toast').textContent:'',blq:!document.getElementById('blq').hidden})")
async def main(quando='2026-12-26T19:00:00-03:00'):
    async with async_playwright() as pw:
        nav=await navegador(pw);b=Banco(regra_de());b.d['usuarios/anaclara']={'uid':'uA','at':1}
        a=Aparelho(nav,b,None);await a.liga(quando,None,url=URL,espera=12);print('1 abriu',await est(a),a.erros);await a.foto('e1')
        await a.js("document.getElementById('gt-new').click()");await a.passa(600);print('2',await est(a),'botão travado:',await a.js("document.getElementById('gt-go').disabled"));await a.foto('e2')
        await a.js("document.getElementById('gt-priv').click()");await a.passa(400);print('3 privacidade',await est(a),await a.js("document.querySelectorAll('#gt-pvc details[open]').length"));await a.foto('e3');await a.js("document.getElementById('gt-pvx').click()")
        await a.js("document.getElementById('gt-ck').closest('label').click()");await a.passa(200);print('4 marcou, travado:',await a.js("document.getElementById('gt-go').disabled"))
        a.google=None;await a.p.click('#gt-go');await a.passa(1500);print('5 fechou a janela do Google:',await a.js("document.getElementById('gt-msg').textContent"))
        a.google=dict(GOOGLE);await a.p.click('#gt-go');await a.passa(6000,4);print('6 entrou',await est(a),a.erros);await a.foto('e6')
        # validações do cadastro
        async def pre(f,g,n,u):
            await a.js("([f,g,n,u])=>{const S=(i,v)=>{const e=document.getElementById(i);e.value=v;e.dispatchEvent(new Event('input',{bubbles:true}))};S('m-full',f);S('m-in',n);S('m-user',u);S('m-nasc',f?'2000-05-05':'');if(g)document.querySelector(`#m-gn [data-gn=${g}]`).click()}",[f,g,n,u]);await a.passa(1500,3);await a.js("document.getElementById('m-ok').click()");await a.passa(2500,3)
            return await a.js("()=>({m:document.querySelector('#modal.on')?document.getElementById('m-t').textContent:'',dica:[...document.querySelectorAll('#m-names .err,#m-names [id$=-e],#m-names .uh-m,#m-names small')].filter(e=>e.offsetParent&&e.textContent.trim()).map(e=>e.textContent.trim()).slice(0,6),toast:document.querySelector('#toast.on')?document.getElementById('toast').textContent:''})")
        print('7 vazio',await pre('','','',''));print('8 só um nome',await pre('Ana','F','Ana','ana.nova'));print('9 @ inválido',await pre('Ana Maria Souza','F','Ana','a'));print('10 @ em uso',await pre('Ana Maria Souza','F','Ana','anaclara'));await a.foto('e10')
        print('11 certo',await pre('Ana Maria Souza','F','Ana','ana.nova'));await a.passa(3000,3);print('12',await est(a));await a.foto('e12')
        for i in range(14):
            e=await est(a)
            if 'tour' in e['w']:await a.js("(document.getElementById('tr-ok')||document.querySelector('#tour .btn')).click()")
            elif e['m']:print('   janela:',e['m']);await a.js("document.getElementById('m-ok').click()")
            elif e['cal']:print('   lembrete na entrada');await a.foto('e13');await a.js("(document.querySelector('#cal-skip button')||document.getElementById('cal-skip')).click()")
            elif 'an' in e['w']:print('   anúncio');await a.js("document.getElementById('an-x').click()")
            else:
                await a.passa(3000,2);e=await est(a)
                if not e['w'] and not e['cal']:break
            await a.passa(1200,2)
        print('13 pronto',await est(a),a.erros);await a.passa(9000,4);await a.foto('e14')
        S=await a.S();print('S.prof',{k:(v if k!='photo' else len(v or '')) for k,v in S['prof'].items()});print('banco',{k:(v if len(str(v))<330 else str(v)[:330]) for k,v in b.d.items() if not k.startswith('usuarios/anaclara')});print('negados',b.negados[:6])
        # segunda abertura
        ls=await a.js("Object.fromEntries(Object.entries(localStorage))");await a.c.close()
        c=Aparelho(nav,b,dict(a.google));await c.liga(quando.replace('T19','T20'),json.loads(ls['cig-v1']),{k:v for k,v in ls.items() if k!='cig-v1'},url=URL,espera=9);print('14 segunda abertura',await est(c),c.erros);await c.c.close()
        # aparelho novo, mesma conta
        S0=json.loads(ls['cig-v1']);d=Aparelho(nav,b,None,google=dict(a.google));await d.liga(quando.replace('T19','T21'),None,url=URL,espera=12);await d.js("document.getElementById('gt-have').click()");await d.passa(500);await d.js("document.getElementById('gt-ck').closest('label').click()");await d.p.click('#gt-go');await d.passa(8000,5);print('15 aparelho novo, mesma conta',await est(d),d.erros);S2=await d.S();print('   mesmo perfil:',S2['prof'].get('full')==S0['prof'].get('full'),S2['prof'].get('user'));print('negados',b.negados[:8])
        await nav.close()
if __name__=="__main__":asyncio.run(main(*sys.argv[1:]))
