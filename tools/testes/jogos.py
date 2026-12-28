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
async def abre(b,adm,w=390,h=844,tema='light',guarda=None,ua=None,mov='no-preference',script=None):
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
    if script:await p.add_init_script(script)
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
            await p.tap('[data-jogo="quem-sou-eu"]');f=await jogo(p);C(s+' jogo abre',bool(f) and not await p.inner_text('#jg-w'));await foto(p,'ini-'+s);C(s+' início cabe',not await f.evaluate(CORTE),await f.evaluate(CORTE))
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
                    await foto(p,'p3-'+s);await p.tap('#jg-x');await p.wait_for_timeout(300);C(s+' fechou',not await p.evaluate("document.getElementById('jg-sh').classList.contains('on')"));C(s+' janela diz Continuar','Continuar' in await p.inner_text('[data-jogo="quem-sou-eu"]'))
                    await p.tap('[data-jogo="quem-sou-eu"]');f=await jogo(p);await p.wait_for_timeout(300);await f.tap('[data-cont]');await p.wait_for_timeout(300);C(s+' continua de onde parou',(await V(f,'#j-q'))=='Pista 3 de 5' and (await V(f,'#j-n')).startswith('3 de 5'))
                await f.locator(f'#j-o button[data-n="{nome}"]').tap();await p.wait_for_timeout(150);pt=(80,65,50,35,20)[pede+er];soma+=pt
                C(f'{s} {i} pontos',f'+{pt} pontos' in (await V(f,'#j-r') or ''),await V(f,'#j-r'));C(f'{s} {i} nome',nome in await V(f,'#j-h'));C(f'{s} {i} resposta cabe',not await f.evaluate(CORTE))
                if i==0:await p.wait_for_timeout(1300);await foto(p,'certo-'+s)
                if i==0 and w==390 and h==844:
                    await f.tap('#j-r [data-3d]');await p.wait_for_timeout(600);C('3D abre por cima',await p.evaluate("document.elementFromPoint(195,500).closest('#il-3d')!==null"));await p.evaluate("__x('il3dFecha()')");C('volta para o jogo',await p.evaluate("document.elementFromPoint(195,500).closest('#jg-sh')!==null"))
                await f.tap('[data-pr]');await p.wait_for_timeout(250)
            C(s+' total',(await V(f,'#f-n'))==str(soma),(await V(f,'#f-n'),soma));q=await ST(f);C(s+' guardou',q['r'] is None and len(q['des'])==5 and q['best']=={'pat':soma} and q['n']==1,q);C(s+' fim cabe',not await f.evaluate(CORTE),await f.evaluate(CORTE));await p.wait_for_timeout(700);await foto(p,'fim-'+s)
            C(s+' três estrelas sugerem o difícil','Tentar no difícil' in await V(f,'#t-f'));await f.tap('#t-f [data-t]:not([data-mp])');await p.wait_for_timeout(300);R=(await ST(f))['r'];C(s+' segunda partida traz os que faltam',set(R['L'])>=set(['noe','abraao','sara','rebeca','raquel','lia','jose'])-set(q['des']),R['L'])
            # errar tudo num personagem
            nome=await f.evaluate("k=>P[k].n",R['L'][0])
            for e in [n for n in R['op'] if n!=nome]:await f.locator(f'#j-o button[data-n="{e}"]').tap();await p.wait_for_timeout(560)
            C(s+' cinco erros mostram a resposta','Não foi desta vez' in await V(f,'#j-r') and nome in await V(f,'#j-h'),await V(f,'#j-r'));await foto(p,'errou-'+s)
            for i in range(5):
                if i:R=(await ST(f))['r'];nome=await f.evaluate("k=>P[k].n",R['L'][i]);await f.locator(f'#j-o button[data-n="{nome}"]').tap();await p.wait_for_timeout(150)
                await f.tap('[data-pr]');await p.wait_for_timeout(200)
            C(s+' recorde',str(max(320,soma)) in str((await ST(f))['best']['pat']),(await ST(f))['best']);C(s+' três estrelas',await f.evaluate("document.querySelectorAll('.es .on').length")==3);C(s+' descobertos',len((await ST(f))['des'])>=6)
            await f.tap('[data-ini]');await foto(p,'ini2-'+s);await f.tap('#t-i [data-t="rei"]');await p.wait_for_timeout(300);C(s+' segundo tema',(await ST(f))['r']['t']=='rei')
            # ler o capítulo a partir do resultado
            for i in range(5):R=(await ST(f))['r'];nome=await f.evaluate("k=>P[k].n",R['L'][i]);await f.locator(f'#j-o button[data-n="{nome}"]').tap();await p.wait_for_timeout(120);await f.tap('[data-pr]');await p.wait_for_timeout(200)
            alvo=await f.evaluate("document.querySelector('[data-l]').dataset.l");await f.tap('#t-f [data-l]');await p.wait_for_timeout(1200);C(s+' abre a leitura',await p.evaluate("document.getElementById('sheet').classList.contains('on')&&!document.getElementById('jg-sh').classList.contains('on')"),alvo)
            xp=await p.evaluate("__x('xpTot()')");C(s+' sem XP',xp==0,xp);C(s+' sem erro',not p.erros,p.erros)
            await p.evaluate("document.getElementById('sheet').classList.remove('on')");await p.evaluate("__x(\"show('play')\")");await p.tap('[data-jogo="quem-sou-eu"]');await jogo(p);await p.evaluate("__x('isAdm=false;vdMuda()')");C(s+' saiu da conta: fecha tudo',await p.evaluate("__x('curV')")=='hoje' and not await p.evaluate("document.getElementById('jg-sh').classList.contains('on')") and not await p.evaluate("document.getElementById('cpl-b').classList.contains('cor')"));await c.close()
        # sem internet na hora de abrir o jogo, botão voltar do Android, dado estragado e movimento reduzido
        c,p=await abre(b,True,ua='Mozilla/5.0 (Linux; Android 14; Pixel 8) AppleWebKit/537.36 Chrome/126.0 Mobile Safari/537.36',guarda={'qse':{'des':['noe'],'best':{},'n':0,'r':{'t':'pat','L':['x'],'i':0}}},mov='reduce')
        await p.evaluate("__x(\"show('mais')\")");await p.tap('#cpl-b');await p.wait_for_timeout(200);p.sem=True;await p.tap('[data-jogo="quem-sou-eu"]');await p.wait_for_timeout(3000);C('sem rede: aviso','Tentar de novo' in await p.inner_text('#jg-w'),await p.inner_text('#jg-w'));p.sem=False;await p.tap('[data-jgre]');f=await jogo(p);C('tentou de novo e abriu',bool(f));C('partida estragada ignorada',not await f.evaluate("!!document.querySelector('[data-cont]')"))
        await p.go_back();await p.wait_for_timeout(400);C('voltar fecha o jogo',not await p.evaluate("document.getElementById('jg-sh').classList.contains('on')") and await p.evaluate("__x('curV')")=='play',await p.evaluate("__x('curV')"));await p.go_back();await p.wait_for_timeout(300);C('voltar sai da janela',await p.evaluate("__x('curV')")=='mais',await p.evaluate("__x('curV')"));C('sem erro no Android',not p.erros,p.erros);await c.close()
        # nível, prêmios e ranking (27/12/2026)
        X=lambda p,e:p.evaluate("e=>__x(e)",e);TODOS=['noe','abraao','sara','rebeca','raquel','lia','jose','ana','samuel','davi','abigail','salomao','elias','eliseu']
        LARG="""()=>{const o=document.documentElement.scrollWidth>innerWidth?['rola']:[];document.querySelectorAll('#v-play *,#v-perfil .ph *').forEach(e=>{const r=e.getBoundingClientRect();if(r.width&&(r.right>innerWidth+1||r.left<-1)&&!e.closest('.cp-tr .v,.cp-av .f,.cp-l .i,.cp-a,.ph-cv'))o.push(e.tagName+'.'+(e.className.baseVal??e.className)+' '+Math.round(r.right))});return o}"""
        cheio={'qse':{'des':TODOS,'best':{'pat':500,'rei':480},'n':9,'r':None},'cp':{'rk':1,'mold':'rei','vis':['pat','rei'],'ex':1}}
        c,p=await abre(b,False,guarda=cheio);await X(p,"show('perfil')");await p.wait_for_timeout(200);C('comum: perfil sem emblema nem moldura',not await p.is_visible('#pfh-cp') and not await p.inner_html('#pf-md'));await X(p,"show('play')");C('comum: ranking não abre',await X(p,'curV')=='hoje' and not await p.is_visible('#cp-ab'));C('comum: sem erro',not p.erros,p.erros);await c.close()
        for w,h,t in((390,844,'light'),(320,568,'dark'),(360,740,'light'),(768,1024,'dark')):
            s=f'{w} área';c,p=await abre(b,True,w,h,t,guarda={'qse':{'des':TODOS[:6],'best':{'pat':140,'rei':0},'n':1,'r':None},'cp':{'sem':{'i':'2026-12-06','p':{'qse-pat':140}}}});await X(p,"S.prof.user='usuario_de_vinte_letr'.slice(0,20);show('mais')");await p.tap('#cpl-b');await p.wait_for_timeout(300)
            if w==390:
                C('contas do nível',await X(p,"[0,299,300,749,750,1350,2100,3000,5249,5250,6000,24000].map(x=>cpNv(x).n).join()")=='1,1,2,2,3,4,5,6,7,8,8,17',await X(p,"[0,299,300,749,750,1350,2100,3000,5249,5250,6000,24000].map(x=>cpNv(x).n).join()"));C('semana de domingo a sábado',await X(p,"(()=>{const s=cpSem(),d=new Date(s.i+'T12:00');return d.getDay()===0&&(Date.now()-d)/864e5<7})()"))
            C(s+' nível no alto','Nível 1' in await p.inner_text('.cp-l') and 'Faltam 10 para o nível 2' in await p.inner_text('.cp-l'),await p.inner_text('.cp-l'));C(s+' cabe jogos',not await p.evaluate(LARG),await p.evaluate(LARG))
            await p.tap('.cp-l summary');C(s+' explica os pontos',await p.is_visible('.cp-l ul'));C(s+' controle compacto e acima das abas',await p.evaluate("(()=>{const c=document.querySelector('.cp-l summary').getBoundingClientRect(),a=document.getElementById('cp-ab').getBoundingClientRect();return c.height<=126&&c.bottom<a.top})()"))
            await p.tap('[data-cpab=pre]');C(s+' aba marcada',await p.get_attribute('[data-cpab=pre]','aria-selected')=='true' and await p.get_attribute('[data-cpab=jog]','aria-selected')=='false');C(s+' prêmios fechados','6 de 7' in await p.inner_text('#cp-c') and not await p.query_selector('[data-cpmo]'));C(s+' cabe prêmios',not await p.evaluate(LARG),await p.evaluate(LARG));await foto(p,'pre-'+str(w),True)
            await p.tap('[data-cpab=rk]');C(s+' convite do ranking','Quer aparecer' in await p.inner_text('#cp-c') and not await p.query_selector('#cp-c .eu'));C(s+' avisa que é invenção','inventadas' in await p.inner_text('#cp-c'));await p.tap('[data-cprk="1"]');C(s+' entrou sem pontos: semana antiga não conta','Jogue uma partida' in await p.inner_text('#cp-c') and not await p.query_selector('#cp-c .eu'));C(s+' cabe ranking',not await p.evaluate(LARG),await p.evaluate(LARG));await foto(p,'rk-'+str(w),True)
            async def joga(f,tema,pist):
                if not await f.evaluate("!!document.querySelector('#t-i.on')"):await f.tap('[data-ini]')
                await f.tap(f'#t-i [data-t="{tema}"]')
                for i in range(5):
                    R=(await ST(f))['r'];nome=await f.evaluate("k=>P[k].n",R['L'][i])
                    for _ in range(pist-1):await f.tap('#j-x');await p.wait_for_timeout(60)
                    await f.locator(f'#j-o button[data-n="{nome}"]').tap();await p.wait_for_timeout(120);await f.tap('[data-pr]');await p.wait_for_timeout(120)
                await p.wait_for_timeout(300)
            await p.tap('[data-cpab=jog]');await p.tap('[data-jogo="quem-sou-eu"]');f=await jogo(p);C(s+' temas iguais nos dois arquivos',await f.evaluate("JSON.stringify(Object.keys(T).map(k=>[k,T[k].t,T[k].L]))")==await X(p,"JSON.stringify(Object.keys(CP_T).filter(k=>CP_T[k].L.length).map(k=>[k,CP_T[k].n,CP_T[k].L]))"))
            await joga(f,'pat',3);x=await V(f,'#t-f');C(s+' subiu de nível','Você subiu para o nível 2' in x and '+135 no total, 25 deles por um personagem novo. Faltam 325 para o nível 3' in x and x.count('Personagem novo: +25')==1,x);C(s+' lugar da semana','Você foi para o 12º lugar da semana' in x,x);C(s+' prêmio no fim','Tema completo' in x and 'Os Patriarcas' in x);C(s+' fim cabe',not await f.evaluate(CORTE),await f.evaluate(CORTE));await p.wait_for_timeout(900);await foto(p,'nivel-'+str(w))
            await joga(f,'pat',5);x=await V(f,'#t-f');C(s+' pior não tira nem soma','continua 250' in x and 'Nível 2' in x and 'Tema completo' not in x and 'Você está em 12º lugar' in x,x)
            await f.tap('[data-ab=rk]');await p.wait_for_timeout(400);C(s+' do jogo para o ranking',await p.get_attribute('[data-cpab=rk]','aria-selected')=='true' and not await p.evaluate("document.getElementById('jg-sh').classList.contains('on')"));C(s+' minha linha','250' in await p.inner_text('.cp-q .eu') and '12º' in await p.inner_text('.cp-q .eu'),await p.inner_text('.cp-q .eu'));C(s+' com @ de 20 letras cabe',not await p.evaluate(LARG),await p.evaluate(LARG));await foto(p,'rk1-'+str(w),True)
            await X(p,"cpPoe({sem:{i:cpSem().i,p:{'qse-pat':20}}});rPlay()");C(s+' fora dos dez','13º' in await p.inner_text('.cp-q .eu') and len(await p.query_selector_all('.cp-q li:not(.r)'))==8,await p.inner_text('.cp-q'))
            await p.tap('[data-cprk="0"]');C(s+' saiu do ranking','Quer aparecer' in await p.inner_text('#cp-c') and not await p.query_selector('#cp-c .eu'))
            await p.tap('[data-cpab=pre]');await p.tap('[data-cpt=pat] [data-cpmo]');C(s+' moldura em uso','Tirar do perfil' in await p.inner_text('[data-cpt=pat]') and await X(p,'cpD().mold')=='pat')
            antes=await p.evaluate("JSON.stringify(JSON.parse(localStorage.getItem('cig-jogos')).qse)");await X(p,"show('perfil')");await p.wait_for_timeout(200);C(s+' perfil com emblema e moldura','1 emblema' in await p.inner_text('#pfh-cp') and 'nível 2' in await p.inner_text('#pfh-cp') and '<svg' in await p.inner_html('#pf-md'),await p.inner_text('#pfh-cp'));C(s+' cabe perfil',not await p.evaluate(LARG),await p.evaluate(LARG));await foto(p,'perfil-'+str(w))
            await p.evaluate("document.getElementById('pfh-cp').scrollIntoView({block:'center'})");await p.tap('#pfh-cp');await p.wait_for_timeout(300);C(s+' do perfil para os prêmios',await p.get_attribute('[data-cpab=pre]','aria-selected')=='true')
            await p.evaluate("scrollTo(0,0)");await p.tap('[data-cpex]');C(s+' exemplo libera tudo',len(await p.query_selector_all('.cp-p.ok'))==14 and await p.get_attribute('[data-cpex]','aria-checked')=='true');await p.tap('[data-cpt=rei] [data-cpmo]');await p.evaluate("scrollTo(0,0)");await p.tap('[data-cpab=jog]');C(s+' exemplo: nível 13','Nível 13' in await p.inner_text('.cp-l'));C(s+' jogo mostra o progresso real','7 de 41' in await p.inner_text('[data-jogo="quem-sou-eu"]'))
            await p.tap('[data-cpex]');C(s+' volta ao real','Nível 2' in await p.inner_text('.cp-l') and antes==await p.evaluate("JSON.stringify(JSON.parse(localStorage.getItem('cig-jogos')).qse)"));C(s+' moldura do exemplo sai do perfil',not await p.inner_html('#pf-md'));C(s+' sem XP',await X(p,'xpTot()')==0);C(s+' sem erro',not p.erros,p.erros);await c.close()
        # modos e temas (27/12/2026): partida inteira em cada um, conferindo pistas, nomes, pontos e silhueta
        MV={'f':[60,40,20],'m':[80,65,50,35,20],'d':[100,80,60,40,20]};MI={'f':3,'m':1,'d':0};MQ={'f':4,'m':6,'d':8}
        for w,h,t in((390,844,'light'),(320,568,'dark')):
            c,p=await abre(b,True,w,h,t,guarda={'qse':{'des':['noe'],'best':{'pat':500},'n':1,'r':{'t':'pat','L':['noe','sara','lia','jose','raquel'],'i':0,'p':2,'er':[],'op':['Noé','Eva','Caim','Abel','Ló','Agar'],'res':[],'fim':0,'ve':1}}});await X(p,"show('mais')");await p.tap('#cpl-b');await p.tap('[data-jogo="quem-sou-eu"]');f=await jogo(p)
            await f.tap('[data-cont]');await p.wait_for_timeout(200);C(f'{w} partida da versão anterior continua no médio',(await V(f,'#j-q'))=='Pista 2 de 5' and 'Médio' in await V(f,'#j-n'),await V(f,'#j-n'))
            r=await f.evaluate("""()=>{const o=[];for(const t in T)for(const m in MOD)for(let i=0;i<T[t].L.length;i++)for(let z=0;z<12;z++){R={t,m,L:[T[t].L[i]],i:0,res:[]};opcoes();const c=P[R.L[0]];if(R.op.length!==MOD[m].q||new Set(R.op).size!==R.op.length||!R.op.includes(c.n))o.push(t+m+c.n+R.op)}R=null;salva();return o.slice(0,5)}""");C(f'{w} nomes sorteados',not r,r)
            for tm in ('pat','egi','rei','fe','jes','igr'):
                for md in 'fmd':
                    s=f'{w} {tm} {md}';await f.evaluate("inicio()");await f.tap(f'#t-i [data-m={md}]');C(s+' modo marcado',await f.get_attribute(f'#t-i [data-m={md}]','aria-checked')=='true' and f'Até {MV[md][0]*5} pontos' in await V(f,'#i-md'))
                    if tm=='pat':C(s+' início cabe',not await f.evaluate(CORTE),await f.evaluate(CORTE))
                    await f.tap(f'#t-i [data-t="{tm}"]');await p.wait_for_timeout(120);soma=0
                    for i in range(5):
                        R=(await ST(f))['r'];k=R['L'][i];nome=await f.evaluate("k=>P[k].n",k);PP=await f.evaluate("k=>P[k].p.map(x=>x[0])",k);C(f'{s} {nome} nomes',len(await f.query_selector_all('#j-o button'))==MQ[md]);ab=min(i,len(MV[md])-1)
                        for z in range(ab+1):
                            C(f'{s} {nome} pista {z+1}',(await V(f,'#j-t'))==PP[MI[md]+z] and (await V(f,'#j-v'))==f'Vale {MV[md][z]} pontos',await V(f,'#j-t'))
                            esc=await f.evaluate("getComputedStyle(document.querySelector('.fig')).visibility")=='hidden';C(f'{s} {nome} silhueta {z+1}',esc==(md=='d' and z<2))
                            if z==ab:C(f'{s} {nome} cabe',not await f.evaluate(CORTE),await f.evaluate(CORTE));C(f'{s} {nome} não entrega',nome not in await f.evaluate("document.getElementById('t-j').innerHTML.replace(/<div class=\"op[^]*?<\\/div>/,'')"))
                            if z<ab:await f.tap('#j-x');await p.wait_for_timeout(40)
                        if w==390 and i==4 and tm=='igr':await foto(p,f'modo-{md}')
                        await f.locator(f'#j-o button[data-n="{nome}"]').tap();await p.wait_for_timeout(60);soma+=MV[md][ab];C(f'{s} {nome} resposta',nome in await V(f,'#j-h') and await f.evaluate("getComputedStyle(document.querySelector('.fig')).visibility")=='visible' and await f.evaluate("document.querySelectorAll('#j-r li:not(.ob)').length")==6);C(f'{s} {nome} resposta cabe',not await f.evaluate(CORTE),await f.evaluate(CORTE));await f.tap('[data-pr]');await p.wait_for_timeout(40)
                    C(s+' total',(await V(f,'#f-n'))==str(soma) and f'de {MV[md][0]*5} pontos' in await V(f,'#t-f'),(soma,await V(f,'#f-n')))
            q=await ST(f);C(f'{w} recordes e modos',all(k in q['bd'] and q['best'][k]>=300 for k in ('egi','rei','fe','jes','igr')) and q['best']['pat']==500 and 'pat' not in q['bd'],q);await f.evaluate("inicio()");C(f'{w} coleção',len(await f.query_selector_all('.co [data-3d]'))==len(q['des'])>=35,len(q['des']));C(f'{w} modo lembrado',q['m']=='d');await f.evaluate("document.querySelector('.co').scrollIntoView()");await foto(p,f'colecao-{w}');C(f'{w} sem erro nos modos',not p.erros,p.erros);await c.close()
        # 25 pontos por personagem descoberto, uma vez só, e o prêmio que fica quando o tema cresce (28/12/2026)
        c,p=await abre(b,True,guarda={'qse':{'des':['noe','noe','sara','xx'],'best':{'pat':100},'n':1,'r':None},'lin':{'des':['com-luz'],'best':{'com':50},'bd':{},'m':'m','n':1,'r':None},'cp':{'vis':['pat','com-lin'],'mold':'pat','rk':0}});await X(p,"show('mais')");await p.tap('#cpl-b')
        C('descobertas somam uma vez',await X(p,'cpTot()')==210 and '210 pontos' in await p.inner_text('.cp-l'),await X(p,'cpTot()'));await p.tap('[data-cpab=pre]');x=await p.inner_text('[data-cpt=pat]');C('tema que cresceu: o prêmio fica',await p.query_selector('[data-cpt=pat].ok') is not None and '2 de 7' in x and 'Tirar do perfil' in x and len(await p.query_selector_all('[data-cpt=pat] li.c'))==1,x);C('o da Linha do tempo também',await p.query_selector('[data-cpt=com].ok') is not None)
        C('tema só da Linha do tempo não mostra o outro jogo','Quem sou eu?' not in await p.inner_text('[data-cpt=jui]') and 'Linha do tempo' in await p.inner_text('[data-cpt=jui]'));C('sem aviso repetido de prêmio',not await p.is_visible('#cp-nv'));await X(p,"show('perfil')");C('emblemas no perfil','2 emblemas' in await p.inner_text('#pfh-cp') and '<svg' in await p.inner_html('#pf-md'));C('sem erro nos prêmios',not p.erros,p.erros);await c.close()
        # tema completado e jogo fechado antes do fim: o ponto na aba avisa uma vez
        c,p=await abre(b,True,guarda={'qse':{'des':TODOS[7:],'best':{},'n':0,'r':None}});await X(p,"show('mais')");await p.tap('#cpl-b');C('ponto de prêmio novo',await p.is_visible('#cp-nv'));await p.tap('[data-cpab=pre]');await p.tap('[data-cpab=jog]');C('ponto some depois de ver',not await p.is_visible('#cp-nv'));await c.close()
        for g in ({'qse':[1],'cp':'x'},{'qse':{'des':'x','best':[]},'cp':{'mold':'zz','sem':3,'vis':7,'rk':'a'}},[3],'x'):
            c,p=await abre(b,True,guarda=g);await X(p,"show('mais')");await p.tap('#cpl-b')
            for a in('pre','rk','jog'):await p.tap(f'[data-cpab={a}]');C(f'dado estragado {str(g)[:20]} {a}',len(await p.inner_text('#cp-c'))>50)
            await p.tap('[data-jogo="quem-sou-eu"]');f=await jogo(p);C(f'dado estragado {str(g)[:20]} jogo abre',bool(f) and not p.erros,p.erros);await c.close()
        await b.close()
    print(ok,'conferências',fal,'falhas')
asyncio.run(main());sys.exit(bool(fal))
