import asyncio;from testa import *
ok=fal=0
def C(n,v,e=''):
    global ok,fal
    if v:ok+=1
    else:fal+=1;print('FALHOU',n,str(e)[:300])
S="JSON.parse(localStorage.getItem('cp-previa-2')||'{}')"
async def t(p,s,ms=420):await p.evaluate("s=>document.querySelector(s).scrollIntoView({block:'center'})",s);await p.wait_for_timeout(70);await p.locator(s).first.click();await p.wait_for_timeout(ms)
async def m():
    async with async_playwright() as pw:
        b=await pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        for w,h in((390,844),(320,568),(1280,860)):
            s=f'{w}';p=await abre(b,w,h);foto=lambda n:p.screenshot(path=F+f's-{n}-{s}.png');txt=lambda q:p.inner_text(q);q=lambda:p.evaluate(S)
            aberta=lambda:p.evaluate("document.getElementById('fo').classList.contains('on')")
            async def largo(n):
                v=await p.evaluate(LARGO);C(s+' largura '+n,not v and await p.evaluate('document.documentElement.scrollWidth<=innerWidth'),v)
                v=await p.evaluate("[...document.images].filter(i=>i.complete&&!i.naturalWidth).map(i=>i.src)");C(s+' imagens '+n,not v,v)
            async def fecha():
                await p.keyboard.press('Escape');await p.wait_for_timeout(330);C(s+' fechou',not await aberta())
            # alto e jogos
            await largo('jogos');await foto('jogos');C(s+' jogos sem loja',await p.locator('#v-jog [data-aba=lj],#v-jog .qt').count()==0);C(s+' trajetória baixa',(await p.locator('.tr').bounding_box())['height']<170)
            v=await p.evaluate("[...document.querySelectorAll('#ab button')].map(b=>{const r=b.getBoundingClientRect();return [Math.round(r.left),Math.round(r.right),b.scrollWidth-b.clientWidth]})");C(s+' botões cabem',all(x[2]<=0 for x in v) and v[-1][1]<=w,v)
            await t(p,'[data-fo=nota]');await foto('nota');x=await txt('#fc');C(s+' nota','Medalha automática' in x and 'undefined' not in x,x);await largo('nota');await fecha()
            # perfil e quarto
            await t(p,'#ab [data-aba=pf]');x=await txt('#v-pf');C(s+' perfil','12.310' in x and '5 de junho de 2027' in x and 'Arena 3' in x,x);await largo('perfil');await foto('perfil')
            await t(p,'[data-exq=comeco]');C(s+' começo',await p.locator('.qt img[src*="tv-tubo"]').count()==1);await foto('comeco');await t(p,'[data-exq=cheio]');C(s+' completo',await p.locator('.qt img[src*="luz-neon"]').count()>=1);await foto('cheio');await largo('cheio');await t(p,'[data-exq=hoje]')
            await t(p,'.b2 [data-arr]');C(s+' arrumando',await p.locator('.pt').count()>=12,await p.locator('.pt').count());await largo('arrumar');await foto('arrumar')
            await t(p,'.vz');C(s+' escolher',await aberta());await largo('escolher');await t(p,'[data-poe="c:alvo"]');C(s+' pôs na estante','c:alvo' in (await q())['uso']['es'],await q());C(s+' continua arrumando',await p.locator('.ba').count()==1)
            await t(p,'.pt.m[data-ponto=pa]');await t(p,'[data-poe="c:alvo"]');u=(await q())['uso'];C(s+' mudou de lugar',u['pa'][0]=='c:alvo' and 'c:alvo' not in u['es'],u)
            await t(p,'.pt.m[data-ponto=pa]');await t(p,'#fc .ac [data-poe=""]');C(s+' vazio',(await q())['uso']['pa'][0]=='')
            await t(p,'.bj [data-ponto=tv]');C(s+' cinco televisões',await p.locator('#fc .gd .it').count()==5);await t(p,'#fc [data-it="tv-grande"]',600);await foto('compra-tv');await t(p,'#fc [data-comp]');u=await q();C(s+' comprou a TV',u['mo']==890 and u['uso']['tv']=='tv-grande',u);C(s+' na tela',await p.locator('#v-pf .qt img[src*="tv-grande"]').count()==1);C(s+' ainda arrumando',await p.locator('.ba').count()==1)
            for g in('pos','cena','cad','luz','tap','comp','fes'):await t(p,f'.qt .pt[data-ponto={g}]');C(s+' ponto '+g,await aberta());await largo('ponto '+g);await fecha()
            await t(p,'.ba [data-arr]');C(s+' pronto',await p.locator('.pt').count()==0)
            # ranking e painel de cada um
            await t(p,'#ab [data-aba=rk]');await largo('ranking');await foto('ranking')
            for k in('maria','lucas','bia','ana','joao','rute','davi','pedro','sarah'):
                await t(p,f'#v-rk [data-jog={k}]',520);x=await txt('#fc');C(s+' painel '+k,await aberta() and 'lugar em setembro' in x and 'undefined' not in x and 'NaN' not in x,x[:200]);await largo('painel '+k);await foto('p-'+k);await fecha()
            await t(p,'#v-rk [data-jog=bia]');await t(p,'#fc [data-jog=lucas]');C(s+' anterior','lucas' in (await txt('#fc')));await t(p,'#fc [data-jog=eu]',500);C(s+' eu no painel','Abrir o meu perfil' in await txt('#fc'));await t(p,'#fc [data-aba=pf]',500);C(s+' foi ao perfil',await p.is_visible('#v-pf') and not await aberta())
            await t(p,'#ab [data-aba=rk]');await t(p,'[data-mes="-1"]');C(s+' agosto','Agosto' in await txt('.me'));C(s+' 5º em agosto','5º' in await txt('.li .eu'));await t(p,'[data-mes="-1"]');C(s+' julho','rogeroliveira' in await txt('.no button:nth-child(2)'))
            await t(p,'[data-per=ano]');await largo('ano');C(s+' ano','37.810' in await txt('.po'));await t(p,'#v-rk [data-jog=maria]');C(s+' painel no ano','em 2027' in await txt('#fc'));await fecha();await t(p,'[data-per=mes]');await t(p,'[data-mes="1"]');await t(p,'[data-mes="1"]')
            await t(p,'[data-sim=mes]',300);C(s+' começa em 1',(await txt('#ce-n'))=='1');await p.wait_for_timeout(1700);C(s+' vira 2',(await txt('#ce-n'))=='2');await foto('entrega');await p.click('#ce-q');await p.wait_for_timeout(500);C(s+' medalha no quarto','m:ouro' in (await q())['uso']['pa'],await q());C(s+' perfil depois',await p.is_visible('#v-pf'))
            # conquistas
            await t(p,'#ab [data-aba=cq]');await largo('conquistas');await foto('sala');C(s+' sala com 2',await p.evaluate("document.querySelector('[data-med=ouro] b').textContent")=='2');C(s+' oito escudos',await p.locator('.es8>div').count()==8)
            a=await q();await t(p,'[data-cq=ampulheta]');C(s+' cinco faixas',await p.locator('#fc .nq li').count()==5);await foto('cq');await largo('conquista');await t(p,'[data-rec]');d=await q();C(s+' recebeu',d['mo']-a['mo']==150 and d['ge']-a['ge']==2,(a['mo'],d['mo']))
            await t(p,'#v-cq [data-arr]');C(s+' pôr no quarto',await p.locator('.ba').count()==1)
            # loja
            await t(p,'#ab [data-aba=lj]',700);await largo('loja');await foto('loja');await p.evaluate("(e=>{e.value=80;e.dispatchEvent(new Event('input'))})(document.querySelector('.ad input'))");C(s+' compara','80%' in await p.evaluate("document.querySelector('.ad').getAttribute('style')"))
            for gp,cs in(('des',(('tv',5),('vg',4),('cad',5),('rack',4),('est',4),('luz',4),('pos',9),('tap',4),('par',5),('pis',4),('cena',6),('obj',11),('comp',7))),('roupa',(('roupa',0),('fes',6),('ras',6))),('fx',(('fx',8),('ctl',6),('som',4)))):
                await t(p,f'#v-lj .sg [data-cat={gp}]',500)
                for g,n in cs:
                    await t(p,f'.ch [data-cat={g}]',500);C(f'{s} {g}',await p.locator('#v-lj .gd .it').count()==n,await p.locator('#v-lj .gd .it').count());await largo(g);await foto('g-'+g)
                    for i in await p.evaluate("[...document.querySelectorAll('#v-lj .gd .it')].map(e=>e.dataset.it)"):
                        await t(p,f'#v-lj .gd [data-it="{i}"]',240);C(f'{s} abre {i}',await aberta());await largo('folha '+i);x=await p.evaluate("(()=>{const a=document.querySelector('#fc .ac');return a?a.getBoundingClientRect().bottom:9999})()")
                        if w==390:C('botão à vista '+i,x<=h+1,x)
                        await p.keyboard.press('Escape');await p.wait_for_timeout(300)
            await p.reload();await p.wait_for_timeout(700);C(s+' guardou',(await q())['uso']['tv']=='tv-grande')
            await t(p,'[data-fo=nota]');await t(p,'[data-cheia]');await t(p,'#ab [data-aba=lj]');await t(p,'.ch [data-cat=est]');await t(p,'[data-it=est-vitrine]');await t(p,'#fc [data-comp]');C(s+' vitrine',(await q())['uso']['est']=='est-vitrine');await t(p,'.ch [data-cat=obj]');await t(p,'[data-it=barco]');await t(p,'#fc [data-comp]');C(s+' enfeite na estante','o:barco' in (await q())['uso']['es'],(await q())['uso']);await t(p,'[data-it=barco]');await t(p,'#fc [data-tira]');C(s+' tirou','o:barco' not in (await q())['uso']['es'])
            await t(p,'[data-fo=nota]');await t(p,'[data-zera]');d=await q();C(s+' recomeça',d['mo']==1240 and d['uso']['tv']=='tv-fina',d);C(s+' sem erro',not p.erros,p.erros[:5]);await p.context.close()
        p=await abre(b,390,844,'#ranking','reduce');await p.locator('[data-sim=mes]').click();await p.wait_for_timeout(400);C('calmo',await p.inner_text('#ce-n')=='2' and not p.erros,p.erros)
        await b.close();print(ok,'certas',fal,'falhas')
asyncio.run(m())
