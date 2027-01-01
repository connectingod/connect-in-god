import asyncio;from testa import *
ok=fal=0
def C(n,v,e=''):
    global ok,fal
    if v:ok+=1
    else:fal+=1;print('FALHOU',n,str(e)[:300])
S="JSON.parse(localStorage.getItem('cp-previa-1')||'{}')"
async def t(p,s,ms=450):await p.evaluate("s=>document.querySelector(s).scrollIntoView({block:'center'})",s);await p.wait_for_timeout(80);await p.locator(s).first.click();await p.wait_for_timeout(ms)
async def m():
    async with async_playwright() as pw:
        b=await pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        for w,h in((390,844),(320,568),(1280,860)):
            s=f'{w}';p=await abre(b,w,h);foto=lambda n:p.screenshot(path=F+f's-{n}-{s}.png')
            txt=lambda q:p.inner_text(q)
            async def largo(n):C(s+' largura '+n,not await p.evaluate(LARGO) and await p.evaluate('document.documentElement.scrollWidth<=innerWidth'),await p.evaluate(LARGO))
            await largo('jogos');await t(p,'[data-fo=nota]');await foto('nota');C(s+' nota','Quem abre o perfil' in await txt('#fc'));await largo('nota');await p.keyboard.press('Escape');await p.wait_for_timeout(400);C(s+' esc fecha',not await p.evaluate("document.getElementById('fo').classList.contains('on')"))
            await t(p,'#pb');await largo('perfil');x=await txt('#v-pf');C(s+' perfil','5 de junho de 2027' in x and '12.310' in x,x);await foto('perfil');await p.evaluate('scrollTo(0,520)');await p.wait_for_timeout(250);await foto('perfil2')
            await t(p,'#ab [data-aba=rk]');C(s+' volta a faixa do nível',await p.is_visible('#nv'));await largo('ranking');C(s+' lugar','@rogeroliveira' in (await txt('.no')).replace('\u200b','') or 'roger' in await txt('.no'),await txt('.no'))
            await t(p,'[data-mes="-1"]');C(s+' agosto','Agosto' in await txt('.me'));C(s+' 5º em agosto','5º' in await txt('.li .eu'),await txt('.li'));await foto('agosto')
            await t(p,'[data-mes="-1"]');C(s+' julho campeão','rogeroliveira' in (await txt('.no div:nth-child(2)')),await txt('.no'))
            await t(p,'[data-per=ano]');await p.evaluate('scrollTo(0,300)');await p.wait_for_timeout(200);await foto('ano');await largo('ano');C(s+' ano',"37.810" in await txt('.po'),await txt('.po'))
            await t(p,'[data-per=mes]');await t(p,'[data-mes="1"]');await t(p,'[data-mes="1"]');await t(p,'[data-sim=mes]',300);C(s+' começa em 1',(await txt('#ce-n'))=='1',await txt('#ce-n'));await p.wait_for_timeout(1700);C(s+' vira 2',(await txt('#ce-n'))=='2');await foto('entrega');await p.click('#ce-b');await p.wait_for_timeout(500)
            C(s+' sala com 2',await p.evaluate("document.querySelector('[data-med=ouro] b').textContent")=='2');q=await p.evaluate(S);C(s+' prêmio do mês',q['mo']==1540 and q['ge']==17,q);await largo('conquistas');await foto('sala')
            await t(p,'[data-med=ouro]');await foto('med');C(s+' vezes','Julho' in await txt('#fc') and 'simulação' in await txt('#fc'),await txt('#fc'));await p.click('#fx');await p.wait_for_timeout(400)
            await t(p,'[data-cq=ampulheta]');await foto('cq');await largo('conquista');await t(p,'[data-rec]');q=await p.evaluate(S);C(s+' recebeu',q['mo']==1620 and q['ge']==18,q);C(s+' aviso do botão','1' in await txt('#ab [data-aba=cq] u'))
            await t(p,'#ab [data-aba=lj]');await largo('loja');await t(p,'.ch [data-cat=comp]',900);await foto('comp');await largo('comp');C(s+' sete bichos',await p.locator('#v-lj .it').count()==7)
            await t(p,'[data-it=leao]',700);await foto('leao');await largo('leão');await t(p,'[data-comp=leao]',600);q=await p.evaluate(S);C(s+' comprou',q['ge']==8 and 'leao' in q['tem'] and q['uso']['comp']=='leao',q)
            for g,n in(('obj',13),('cena',6),('fes',6),('ras',6),('fx',8),('ctl',6),('som',4)):
                await t(p,f'.ch [data-cat={g}]',700);C(f'{s} {g}',await p.locator('#v-lj .gd .it').count()==n,await p.locator('#v-lj .gd .it').count());await largo(g);await foto('g-'+g)
                I=await p.evaluate("[...document.querySelectorAll('#v-lj .gd .it')].map(e=>e.dataset.it)")
                for i in I:
                    await t(p,f'#v-lj .gd [data-it="{i}"]',260);C(f'{s} abre {i}',await p.evaluate("document.getElementById('fo').classList.contains('on')"));await largo('folha '+i)
                    if i in('estante','trono','cedros','estrelas','purpura_','real','schifre'):await p.wait_for_timeout(900);await foto('i-'+i)
                    await p.keyboard.press('Escape');await p.wait_for_timeout(330)
            await t(p,'[data-it=schifre]');await t(p,'[data-comp]');q=await p.evaluate(S);C(s+' som em uso',q['uso']['som']=='schifre')
            await t(p,'.ch [data-cat=ctl]',700);await t(p,'[data-it=real]');C(s+' compra ou falta',await p.locator('#fc [data-comp=real]').count()==1);await t(p,'[data-comp=real]');await foto('ctl');await t(p,'.ch [data-cat=fx]');await t(p,'[data-it=ouro]');C(s+' sem gemas','Faltam' in await txt('#fc'),await txt('#fc'));await t(p,'#fc [data-fo=como]');C(s+' como ganhar','Trajetória' in await txt('#fc'));await p.keyboard.press('Escape');await p.wait_for_timeout(350)
            await t(p,'[data-meu]');C(s+' só o meu',await p.locator('#v-lj .gd .it').count()==2,await p.locator('#v-lj .gd .it').count());await t(p,'[data-meu]')
            await p.reload();await p.wait_for_timeout(700);C(s+' guardou',(await p.evaluate(S))['uso']['comp']=='leao')
            await t(p,'[data-fo=nota]');await t(p,'[data-zera]');q=await p.evaluate(S);C(s+' recomeça',q['mo']==1240 and q['med']['ouro']==1,q);C(s+' sem erro',not p.erros,p.erros);await p.context.close()
        p=await abre(b,390,844,'#ranking','reduce');await p.locator('[data-sim=mes]').click();await p.wait_for_timeout(400);C('calmo',await p.inner_text('#ce-n')=='2' and not p.erros,p.erros)
        await b.close();print(ok,'certas',fal,'falhas')
asyncio.run(m())
