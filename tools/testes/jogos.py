"""Connect Play na prévia do administrador (27/12/2026): cartão do menu, janela, partida inteira do Quem sou eu?, continuar depois de fechar, 3D por cima, leitura e o que as outras pessoas veem.
Servidor na porta 8131 e fontes em /tmp/ft (npm i @fontsource/outfit). Fotos em /tmp/tj."""
import asyncio,os,json,sys
os.makedirs("/tmp/tj",exist_ok=True)
from playwright.async_api import async_playwright
FT='/tmp/ft/node_modules/@fontsource/%s/files/%s-latin-%s-normal.woff2';RZ=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..')
CSS=''.join("@font-face{font-family:Outfit;font-weight:%s;src:url(/_f/%s)}"%(k,k) for k in('400','500','600','700','800'))
ok=fal=0
def C(n,v,e=''):
    global ok,fal
    if v:ok+=1
    else:fal+=1;print('FALHOU',n,str(e)[:500])
async def abre(b,adm,w=390,h=844,tema='light',guarda=None,ua=None,mov='no-preference'):
    c=await b.new_context(viewport={'width':w,'height':h},device_scale_factor=2,color_scheme=tema,timezone_id='America/Sao_Paulo',locale='pt-BR',has_touch=True,is_mobile=True,service_workers='block',reduced_motion=mov,**({'user_agent':ua} if ua else {}))
    p=await c.new_page();p.erros=[];p.on('pageerror',lambda e:p.erros.append(str(e)));p.ped=[];p.on('request',lambda r:p.ped.append(r.url))
    async def rota(r):
        u=r.request.url
        if 'localhost:8131' not in u:return await r.abort()
        k=u.split('?')[0].split('8131')[1]
        if '/_f/' in u:return await r.fulfill(path=FT%('outfit','outfit',k.split('/')[-1]),content_type='font/woff2')
        if k in('/','/index.html') or k.startswith('/jogos/') and k.endswith('.html'):
            if getattr(p,'sem',False) and k.startswith('/jogos/'):return await r.abort()
            t=open(RZ+('/index.html' if k in('/','/index.html') else k),encoding='utf-8').read().replace('function vdMuda(){','window.__x=c=>eval(c);function vdMuda(){',1)
            return await r.fulfill(body=t.replace('</head>','<style>'+CSS+'</style></head>',1),content_type='text/html; charset=utf-8')
        await r.continue_()
    await p.route('**/*',rota)
    if guarda:await p.add_init_script("try{if(!localStorage.getItem('cig-jogos'))localStorage.setItem('cig-jogos',%s)}catch(e){}"%json.dumps(json.dumps(guarda)))
    await p.goto('http://localhost:8131/index.html',wait_until='domcontentloaded');await p.wait_for_timeout(900);assert await p.evaluate('typeof window.__x')=='function',p.erros
    await p.evaluate("""a=>{__x("try{$('gate').hidden=true;gatePassed=true}catch(e){}");document.querySelectorAll('#intro').forEach(e=>e.remove());__x("S.prof.full='Pessoa de Teste';S.prof.name='Pessoa';");if(a)__x("isAdm=true;vdMuda()")}""",adm)
    await p.wait_for_timeout(1400);await p.evaluate("document.querySelectorAll('.modal.on,.sheet.on,#tour.on,#an.on').forEach(e=>e.classList.remove('on'))");return c,p
async def foto(p,n,cheia=False):await p.wait_for_timeout(800);await p.screenshot(path=f'/tmp/tj/{n}.png',full_page=cheia)
async def jogo(p):
    for _ in range(40):
        f=next((f for f in p.frames if '/jogos/' in f.url),None)
        if f and await f.evaluate("!!document.querySelector('.t.on')"):return f
        await p.wait_for_timeout(100)
V=lambda f,s:f.evaluate("s=>{const e=document.querySelector(s);return e?e.innerText:null}",s)
ST=lambda f:f.evaluate("JSON.parse(localStorage.getItem('cig-jogos')).qse")
CORTE="""()=>{const o=[];document.querySelectorAll('.t.on button,.t.on p,.t.on h1,.t.on h2').forEach(e=>{const r=e.getBoundingClientRect();if(r.width&&(r.left<-1||r.right>innerWidth+1||e.scrollWidth>e.clientWidth+1))o.push(e.innerText.slice(0,30)+' '+Math.round(r.left)+'-'+Math.round(r.right))});return o}"""
async def main():
    async with async_playwright() as pw:
        b=await pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--autoplay-policy=no-user-gesture-required'])
        # quem não é administrador
        c,p=await abre(b,False);await p.evaluate("__x(\"show('mais')\")");await p.evaluate("document.getElementById('cpl-b').scrollIntoView({block:'center'})")
        C('comum: cartão fechado',not await p.evaluate("document.getElementById('cpl-b').classList.contains('cor')") and 'Em breve' in await p.inner_text('#cpl-b'))
        await p.tap('#cpl-b');await p.wait_for_timeout(300);C('comum: só o aviso','Projeto em desenvolvimento' in await p.inner_text('#modal'));await p.evaluate("document.querySelector('#modal').classList.remove('on')")
        await p.evaluate("__x(\"show('play')\")");await p.wait_for_timeout(200);C('comum: janela não abre',await p.evaluate("__x('curV')")=='hoje' and not await p.inner_text('#cp-c'))
        await p.evaluate("__x(\"jgAbre('quem-sou-eu')\")");C('comum: jogo não abre',not await p.evaluate("document.getElementById('jg-sh').classList.contains('on')"));C('comum: nada do jogo baixado',not any('quem-sou-eu' in u or 'controle-cor' in u for u in p.ped));C('comum: sem erro',not p.erros,p.erros)
        await p.goto('http://localhost:8131/jogos/quem-sou-eu.html');C('página solta não joga','ainda não está aberto' in await p.inner_text('#fo') and not await p.evaluate("!!document.querySelector('.t.on')"));await c.close()
        for w,h,t in((390,844,'light'),(320,568,'dark'),(390,664,'dark'),(393,759,'dark'),(768,1024,'light')):
            s=f'{w}x{h}';c,p=await abre(b,True,w,h,t);await p.evaluate("__x(\"show('mais')\")");await p.evaluate("document.getElementById('cpl-b').scrollIntoView({block:'center'})")
            C(s+' cartão em cores',await p.evaluate("document.getElementById('cpl-b').classList.contains('cor')") and 'Prévia' in await p.inner_text('#cpl-b'));await foto(p,'menu-'+s)
            await p.tap('#cpl-b');await p.wait_for_timeout(400);x=await p.inner_text('#v-play');C(s+' janela abre','Quem sou eu?' in x and 'Mapa bíblico' in x and 'Mímica bíblica' in x,x);C(s+' janela cabe',await p.evaluate("document.documentElement.scrollWidth<=innerWidth"));await foto(p,'play-'+s);await foto(p,'play-toda-'+s,True)
            await p.tap('[data-jogo]');f=await jogo(p);C(s+' jogo abre',bool(f) and not await p.inner_text('#jg-w'));await foto(p,'ini-'+s);C(s+' início cabe',not await f.evaluate(CORTE),await f.evaluate(CORTE))
            await f.tap('#t-i [data-t="pat"]');await p.wait_for_timeout(500);await foto(p,'p1-'+s)
            soma=0
            for i in range(5):
                R=(await ST(f))['r'];nome=await f.evaluate("k=>P[k].n",R['L'][i]);C(f'{s} {i} opções',len(set(R['op']))==6 and nome in R['op'],R['op'])
                C(f'{s} {i} cabe',not await f.evaluate(CORTE),await f.evaluate(CORTE));C(f'{s} {i} não entrega o nome',nome not in await f.evaluate("document.getElementById('t-j').innerHTML.replace(/<div class=\"op\"[^]*?<\\/div>/,'')"))
                if i==0:C(s+' botões à vista',await f.evaluate("(()=>{const r=document.getElementById('j-x').getBoundingClientRect();return r.bottom<=innerHeight+1})()") or h<600,await f.evaluate("document.getElementById('j-x').getBoundingClientRect().bottom+'/'+innerHeight"))
                pede=i%3
                for _ in range(pede):await f.tap('#j-x');await p.wait_for_timeout(120)
                er=0
                if i==1:
                    e=next(n for n in R['op'] if n!=nome);await f.locator(f'#j-o button[data-n="{e}"]').tap();await p.wait_for_timeout(600);er=1;C(s+' erro risca e abre pista',await f.evaluate("n=>document.querySelector(`#j-o [data-n=\"${n}\"]`).disabled",e) and (await V(f,'#j-q'))=='Pista 3 de 5',await V(f,'#j-q'));await foto(p,'erro-'+s)
                if i==2 :
                    await foto(p,'p3-'+s);await p.tap('#jg-x');await p.wait_for_timeout(300);C(s+' fechou',not await p.evaluate("document.getElementById('jg-sh').classList.contains('on')"));C(s+' janela diz Continuar','Continuar' in await p.inner_text('.cp-j'))
                    await p.tap('[data-jogo]');f=await jogo(p);await p.wait_for_timeout(300);await f.tap('[data-cont]');await p.wait_for_timeout(300);C(s+' continua de onde parou',(await V(f,'#j-q'))=='Pista 3 de 5' and (await V(f,'#j-n'))=='3 de 5')
                await f.locator(f'#j-o button[data-n="{nome}"]').tap();await p.wait_for_timeout(150);pt=100-20*(pede+er);soma+=pt
                C(f'{s} {i} pontos',f'+{pt} pontos' in (await V(f,'#j-r') or ''),await V(f,'#j-r'));C(f'{s} {i} nome',nome in await V(f,'#j-h'));C(f'{s} {i} resposta cabe',not await f.evaluate(CORTE))
                if i==0:await p.wait_for_timeout(1300);await foto(p,'certo-'+s)
                if i==0 and w==390 and h==844:
                    await f.tap('#j-r [data-3d]');await p.wait_for_timeout(600);C('3D abre por cima',await p.evaluate("document.elementFromPoint(195,500).closest('#il-3d')!==null"));await p.evaluate("__x('il3dFecha()')");C('volta para o jogo',await p.evaluate("document.elementFromPoint(195,500).closest('#jg-sh')!==null"))
                await f.tap('[data-pr]');await p.wait_for_timeout(250)
            C(s+' total',(await V(f,'#f-n'))==str(soma),(await V(f,'#f-n'),soma));q=await ST(f);C(s+' guardou',q['r'] is None and len(q['des'])==5 and q['best']=={'pat':soma} and q['n']==1,q);C(s+' fim cabe',not await f.evaluate(CORTE),await f.evaluate(CORTE));await p.wait_for_timeout(700);await foto(p,'fim-'+s)
            await f.tap('#t-f [data-t]');await p.wait_for_timeout(300);R=(await ST(f))['r'];C(s+' segunda partida traz os que faltam',set(R['L'])>=set(['noe','abraao','sara','rebeca','raquel','lia','jose'])-set(q['des']),R['L'])
            # errar tudo num personagem
            nome=await f.evaluate("k=>P[k].n",R['L'][0])
            for e in [n for n in R['op'] if n!=nome]:await f.locator(f'#j-o button[data-n="{e}"]').tap();await p.wait_for_timeout(560)
            C(s+' cinco erros mostram a resposta','Não foi desta vez' in await V(f,'#j-r') and nome in await V(f,'#j-h'),await V(f,'#j-r'));await foto(p,'errou-'+s)
            for i in range(5):
                if i:R=(await ST(f))['r'];nome=await f.evaluate("k=>P[k].n",R['L'][i]);await f.locator(f'#j-o button[data-n="{nome}"]').tap();await p.wait_for_timeout(150)
                await f.tap('[data-pr]');await p.wait_for_timeout(200)
            C(s+' recorde',str(max(400,soma)) in str((await ST(f))['best']['pat']),(await ST(f))['best']);C(s+' três estrelas',await f.evaluate("document.querySelectorAll('.es .on').length")==3);C(s+' descobertos',len((await ST(f))['des'])>=6)
            await f.tap('[data-ini]');await foto(p,'ini2-'+s);await f.tap('#t-i [data-t="rei"]');await p.wait_for_timeout(300);C(s+' segundo tema',(await ST(f))['r']['t']=='rei')
            # ler o capítulo a partir do resultado
            for i in range(5):R=(await ST(f))['r'];nome=await f.evaluate("k=>P[k].n",R['L'][i]);await f.locator(f'#j-o button[data-n="{nome}"]').tap();await p.wait_for_timeout(120);await f.tap('[data-pr]');await p.wait_for_timeout(200)
            alvo=await f.evaluate("document.querySelector('[data-l]').dataset.l");await f.tap('#t-f [data-l]');await p.wait_for_timeout(1200);C(s+' abre a leitura',await p.evaluate("document.getElementById('sheet').classList.contains('on')&&!document.getElementById('jg-sh').classList.contains('on')"),alvo)
            xp=await p.evaluate("__x('xpTot()')");C(s+' sem XP',xp==0,xp);C(s+' sem erro',not p.erros,p.erros)
            await p.evaluate("document.getElementById('sheet').classList.remove('on')");await p.evaluate("__x(\"show('play')\")");await p.tap('[data-jogo]');await jogo(p);await p.evaluate("__x('isAdm=false;vdMuda()')");C(s+' saiu da conta: fecha tudo',await p.evaluate("__x('curV')")=='hoje' and not await p.evaluate("document.getElementById('jg-sh').classList.contains('on')") and not await p.evaluate("document.getElementById('cpl-b').classList.contains('cor')"));await c.close()
        # sem internet na hora de abrir o jogo, botão voltar do Android, dado estragado e movimento reduzido
        c,p=await abre(b,True,ua='Mozilla/5.0 (Linux; Android 14; Pixel 8) AppleWebKit/537.36 Chrome/126.0 Mobile Safari/537.36',guarda={'qse':{'des':['noe'],'best':{},'n':0,'r':{'t':'pat','L':['x'],'i':0}}},mov='reduce')
        await p.evaluate("__x(\"show('mais')\")");await p.tap('#cpl-b');await p.wait_for_timeout(200);p.sem=True;await p.tap('[data-jogo]');await p.wait_for_timeout(3000);C('sem rede: aviso','Tentar de novo' in await p.inner_text('#jg-w'),await p.inner_text('#jg-w'));p.sem=False;await p.tap('[data-jgre]');f=await jogo(p);C('tentou de novo e abriu',bool(f));C('partida estragada ignorada',not await f.evaluate("!!document.querySelector('[data-cont]')"))
        await p.go_back();await p.wait_for_timeout(400);C('voltar fecha o jogo',not await p.evaluate("document.getElementById('jg-sh').classList.contains('on')") and await p.evaluate("__x('curV')")=='play',await p.evaluate("__x('curV')"));await p.go_back();await p.wait_for_timeout(300);C('voltar sai da janela',await p.evaluate("__x('curV')")=='mais',await p.evaluate("__x('curV')"));C('sem erro no Android',not p.erros,p.erros);await c.close()
        await b.close()
    print(ok,'conferências',fal,'falhas')
asyncio.run(main());sys.exit(bool(fal))
