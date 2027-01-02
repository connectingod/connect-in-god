"""Connect Play na prévia do administrador (1º/1/2027): a página jogos/connect-play.html dentro do app. Abrir e voltar, as cinco partes em quatro tamanhos, ranking do mês e do ano,
compra, quarto, conquistas, molduras, exemplo à parte, o que os jogos mudam, comemoração e som no fim da partida, companheiro na Jornada, sem internet, dado estragado, botão voltar do Android
e as outras contas. Servidor na porta 8131 e fontes em /tmp/ft. Fotos em /tmp/tj. Uns 4 minutos."""
import asyncio,os,json,sys,re
os.makedirs("/tmp/tj",exist_ok=True);sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from playwright.async_api import async_playwright
from cplay import *
FT='/tmp/ft/node_modules/@fontsource/outfit/files/outfit-latin-%s-normal.woff2';RZ=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..')
CSS=''.join("@font-face{font-family:Outfit;font-weight:%s;src:url(/_f/%s)}"%(k,k) for k in('400','500','600','700','800','900'))
ok=fal=0
def C(n,v,e=''):
    global ok,fal
    if v:ok+=1
    else:fal+=1;print('FALHOU',n,str(e)[:600])
async def abre(b,adm=True,w=390,h=844,tema='light',guarda=None,ua=None,mov='reduce',hora=None,dias=None):
    c=await b.new_context(viewport={'width':w,'height':h},device_scale_factor=2,color_scheme=tema,timezone_id='America/Sao_Paulo',locale='pt-BR',has_touch=True,is_mobile=True,service_workers='block',reduced_motion=mov,**({'user_agent':ua} if ua else {}))
    p=await c.new_page();p.erros=[];p.on('pageerror',lambda e:p.erros.append(str(e)));p.ped=[];p.falt=[];p.on('response',lambda r:p.falt.append(r.url) if r.status==404 else None)
    async def rota(r):
        u=r.request.url
        if u.startswith(('blob:','data:')):return await r.continue_()
        if 'localhost:8131' not in u:return await r.abort()
        k=u.split('?')[0].split('8131')[1];p.ped.append(k)
        if '/_f/' in u:return await r.fulfill(path=FT%k.split('/')[-1],content_type='font/woff2')
        if k in('/','/index.html') or k.startswith('/jogos/') and k.endswith('.html'):
            if getattr(p,'sem',False) and k.startswith('/jogos/'):return await r.abort()
            t=open(RZ+('/index.html' if k in('/','/index.html') else k),encoding='utf-8').read().replace('function vdMuda(){','window.__x=c=>eval(c);function vdMuda(){',1)
            return await r.fulfill(body=espia(k,t).replace('</head>','<style>'+CSS+'</style></head>',1),content_type='text/html; charset=utf-8')
        await r.continue_()
    await p.route('**/*',rota)
    if hora:await p.clock.install(time=hora)
    if guarda is not None:await p.add_init_script("try{if(!localStorage.getItem('cig-jogos'))localStorage.setItem('cig-jogos',%s)}catch(e){}"%json.dumps(json.dumps(guarda)))
    await p.goto('http://localhost:8131/index.html',wait_until='domcontentloaded')
    for _ in range(50):
        if await p.evaluate('typeof window.__x')=='function':break
        await (p.clock.run_for(100) if hora else p.wait_for_timeout(100))
    await p.evaluate("""a=>{__x("try{$('gate').hidden=true;gatePassed=true}catch(e){}");document.querySelectorAll('#intro').forEach(e=>e.remove());__x("S.prof.full='Pessoa de Teste';S.prof.name='Pessoa';S.prof.user='rogeroliveira';S.prof.gen='M';S.prof.nasc='1990-02-02'");if(a[1])__x("S.days="+JSON.stringify(a[1]));if(a[0])__x("isAdm=true;vdMuda()")}""",[adm,dias])
    await (p.clock.run_for(1500) if hora else p.wait_for_timeout(1300));await p.evaluate("document.querySelectorAll('.modal.on,.sheet.on,#tour.on,#an.on').forEach(e=>e.classList.remove('on'))");return c,p
foto=lambda p,n:p.screenshot(path=f'/tmp/tj/play-{n}.png')
X=lambda p,e:p.evaluate("e=>__x(e)",e);G=lambda p:p.evaluate("JSON.parse(localStorage.getItem('cig-jogos'))")
BASE={'qse':{'des':['noe','abraao','sara','rebeca','davi','ana'],'best':{'pat':320,'rei':140},'bd':{'pat':'m','rei':'f'},'n':3,'r':None},'lin':{'des':['com-luz'],'best':{'com':200},'bd':{'com':'m'},'n':1,'r':None},'jor':{'moedas':700,'gemas':12,'rec':[1],'salvo':False,'vn':3}}
async def jogo(p,q):
    for _ in range(60):
        f=next((f for f in p.frames if q in f.url),None)
        if f and await f.evaluate("!!document.querySelector('.t.on')"):return f
        await p.wait_for_timeout(100)
async def partida(p,j,tema,erra=0):
    if not await j.evaluate("!!document.querySelector('#t-i.on')"):await j.tap('[data-ini]')
    await j.tap(f'#t-i [data-t="{tema}"]')
    for i in range(5):
        R=await j.evaluate("JSON.parse(localStorage.getItem('cig-jogos')).qse.r");n=await j.evaluate("k=>P[k].n",R['L'][i])
        for _ in range(erra):await j.tap('#j-x');await p.wait_for_timeout(40)
        await j.locator(f'#j-o button[data-n="{n}"]').tap();await p.wait_for_timeout(90);await j.tap('[data-pr]');await p.wait_for_timeout(90)
    await p.wait_for_timeout(300)
async def main():
    async with async_playwright() as pw:
        b=await pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--autoplay-policy=no-user-gesture-required','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
        # quem não é administrador
        c,p=await abre(b,False,guarda=BASE);await X(p,"show('mais')");await p.evaluate("document.getElementById('cpl-b').scrollIntoView({block:'center'})");await p.tap('#cpl-b');await p.wait_for_timeout(300)
        C('comum: só o aviso','Projeto em desenvolvimento' in await p.inner_text('#modal'));await X(p,'plAbre()');C('comum: não abre pelo código',not await aberta(p));C('comum: nada baixado',not any('connect-play' in u or '/play/' in u for u in p.ped));C('comum: sem erro',not p.erros,p.erros)
        await p.goto('http://localhost:8131/jogos/connect-play.html');await p.wait_for_timeout(300);C('página solta só avisa','abre dentro do app' in await p.inner_text('body') and not await p.is_visible('#app'));await c.close()
        # as cinco partes, no progresso de verdade e no exemplo, em quatro tamanhos
        for w,h,t in((390,844,'light'),(320,568,'dark'),(360,740,'dark'),(768,1024,'light')):
            c,p=await abre(b,True,w,h,t,BASE);f=await area(p);s=f'{w}';C(s+' abre',bool(f));await p.wait_for_timeout(300)
            for ex in(0,1):
                if ex:await parte(p,f,'jog');await f.evaluate("document.getElementById('sc').scrollTo(0,0)");await f.tap('#pv .s');await p.wait_for_timeout(300);C(s+' exemplo ligado',await f.get_attribute('#pv .s','aria-checked')=='true' and 'Nível 18' in await f.inner_text('#nv'),await f.inner_text('#nv'))
                for k in('jog','rk','cq','lj','pf'):
                    if k=='cq':
                        await parte(p,f,k)
                        for q in('med','emb','ins'):await f.tap(f'.sg [data-cqp={q}]');await p.wait_for_timeout(200);x=await f.evaluate(LARG)+await f.evaluate(CORTE);C(f'{s} {ex} conquistas {q} cabe',not x and await f.get_attribute(f'.sg [data-cqp={q}]','aria-pressed')=='true',x);await foto(p,f'{w}-{ex}-cq-{q}')
                    await parte(p,f,k);e=f'{s} {"exemplo" if ex else "meu"} {k}';C(e+' marcada',await f.get_attribute(f'#ab [data-aba={k}]','aria-selected')=='true');x=await f.evaluate(LARG);C(e+' cabe',not x,x);x=await f.evaluate(CORTE);C(e+' sem texto cortado',not x,x);await foto(p,f'{w}-{ex}-{k}')
            g=await f.evaluate("(()=>{const m=s=>{const r=document.querySelector(s).getBoundingClientRect();return r.left+r.width/2};return [m('#ab'),m('#ab .ro'),m('#ab .me1 .tx'),m('#app')]})()");C(s+' rosto no meio',max(g)-min(g)<.6,g)
            # a barra fica embaixo e parada, a parte começa no alto, o fim da página não fica atrás dela e o escudo das Conquistas tem a logo
            BB="(()=>{const r=document.getElementById('ab').getBoundingClientRect();return [Math.round(r.top),Math.round(innerHeight-r.bottom)]})()";g0=await f.evaluate(BB);C(s+' barra embaixo',g0[1]==0 and g0[0]>h*.8,g0)
            for k in('rk','cq','lj','pf','jog'):
                await parte(p,f,k);C(f'{s} {k} começa no alto',await f.evaluate("SC.scrollTop")==0);await f.evaluate("SC.scrollTo(0,99999)");await p.wait_for_timeout(120);C(f'{s} {k} barra parada',await f.evaluate(BB)==g0)
                x=await f.evaluate("(()=>{const v=document.querySelector('main:not([hidden])').getBoundingClientRect(),r=document.querySelector('#ab .ro').getBoundingClientRect();return [v.bottom,r.top]})()");C(f'{s} {k} fim livre do rosto',x[0]<=x[1]+1,x)
                C(f'{s} {k} prévia e nível só em Jogos',await f.is_visible('#nv')==(k=='jog') and await f.is_visible('#pv')==(k=='jog'))
            x=await f.evaluate("[...document.querySelectorAll('.tj b')].filter(b=>{const r=document.createRange(),w=b.textContent.split(/\\s+/);let i=0;return w.some(p=>{i=b.textContent.indexOf(p,i);r.setStart(b.firstChild,i);r.setEnd(b.firstChild,i+=p.length);return new Set([...r.getClientRects()].map(q=>Math.round(q.top))).size>1})}).map(b=>b.textContent)");C(s+' nome de jogo sem palavra partida',not x and await f.evaluate("document.querySelectorAll('.tj').length")==14,x)
            await parte(p,f,'cq');await f.tap('.sg [data-cqp=med]');x=await f.evaluate("(async()=>{const L=[...document.querySelectorAll('.va .md img')];await Promise.all(L.map(i=>i.decode()));return L.length===3&&L.every(i=>/medl-/.test(i.src)===!i.nextElementSibling.textContent)})()");C(s+' medalha não ganha com a logo',x);x=await f.evaluate("(async()=>{const L=[...document.querySelectorAll('.es8 img')];await Promise.all(L.map(i=>i.decode()));return L.length===8&&L.every(i=>i.src.includes('/escl-')&&i.naturalWidth>0)})()");C(s+' escudos com a logo',x)
            await parte(p,f,'jog');g=await f.evaluate("(()=>{const m=s=>{const r=document.querySelector(s).getBoundingClientRect();return [r.left+r.width/2,r.top+r.height/2]},a=m('#nv .es img'),b=m('#nv .es b');return [a[0]-b[0]]})()");C(s+' número no meio do escudo',abs(g[0])<.6,g)
            g=await f.evaluate("(()=>{const c=document.querySelector('.tr').getBoundingClientRect(),u=document.querySelector('.tr .bo>u').getBoundingClientRect(),s=document.querySelector('.tr .sp').getBoundingClientRect();return [u.bottom<c.bottom-4,s.top+s.height*.12>c.top+4]})()");C(s+' boneco e número inteiros na trajetória',all(g),g)
            C(s+' sem erro',not p.erros and not p.falt,(p.erros,p.falt));await c.close()
        # progresso de verdade
        c,p=await abre(b,True,guarda=BASE,mov='no-preference',dias=[await hoje_(b)]);f=await area(p)
        C('nível e pontos',(await Y(f,'D.nv.n'))==3 and 'Faltam 530 pontos' in await f.inner_text('#nv'),await f.inner_text('#nv'));C('carteira é a da Jornada','700' in await f.inner_text('#ca') and '12' in await f.inner_text('#ca'));C('recompensas a receber','2' in await f.inner_text('.tr .bt u'));C('começou em 27/12','27 de dezembro de 2026' in await Y(f,'D.desde'))
        await f.tap('#nv');await p.wait_for_timeout(300);C('explica o nível','500 no difícil' in await f.inner_text('#fc'));await p.evaluate("document.getElementById('pl-x').click()");await p.wait_for_timeout(400);C('voltar fecha a folha primeiro',await aberta(p) and not await f.evaluate("document.getElementById('fo').classList.contains('on')"))
        await parte(p,f,'rk');x=await f.inner_text('#v-rk');C('convite do ranking','Quer aparecer' in x and '@rogeroliveira' not in x);C('um mês só, sem setas',await f.evaluate("getComputedStyle(document.querySelector('[data-mes]')).visibility")=='hidden' if await Y(f,'R.nomes.length')==1 else True)
        await f.tap('[data-rk="1"]');await p.wait_for_timeout(200);C('participa, sem pontos','Jogue uma partida' in await f.inner_text('#v-rk') and (await G(p))['cp']['rk']==1)
        await p.wait_for_timeout(6000);C('comemoração feita do avatar',await Y(f,'!!SPR.alegria'))
        await parte(p,f,'jog');await entra(p,f,'quem-sou-eu');j=await jogo(p,'quem-sou-eu');C('jogo abre por cima',bool(j) and await aberta(p));await partida(p,j,'egi');x=await j.inner_text('#t-f');C('lugar do mês','lugar do mês' in x,x[:300]);C('avatar comemora no fim',await j.evaluate("!!document.querySelector('.pf_ .sp')"));await foto(p,'fim')
        q=(await G(p))['cp'];C('pontos na parte do mês',sum(sum(v) for v in q['mes'].values())==400 and q['par']['p']=={'qse-egi':400},q);C('conquistas contam',q['cx']['est']==2 and len(q['cx']['lu'])==5 and q['liv']['n']==1,q)
        await partida(p,j,'egi',2);q=(await G(p))['cp'];C('pior não soma no mês',sum(sum(v) for v in q['mes'].values())==400)
        await j.tap('[data-ab=rk]');await p.wait_for_timeout(500);C('do jogo para o ranking',await f.get_attribute('#ab [data-aba=rk]','aria-selected')=='true' and not await p.evaluate("document.getElementById('jg-sh').classList.contains('on')") and '400' in await f.inner_text('#v-rk') and '@rogeroliveira' in await f.inner_text('#v-rk'))
        await f.tap('[data-per=ano]');await p.wait_for_timeout(200);C('ranking do ano','Ranking de 20' in await f.inner_text('.ar') and '400 pontos neste ano' in await f.inner_text('#v-rk'));await f.tap('[data-per=mes]')
        await f.tap('.li [data-jog]:not([data-jog=eu])');await p.wait_for_timeout(500);C('painel de outra pessoa',await f.evaluate("!!document.querySelector('#fc .qt')") and 'partidas' in await f.inner_text('#fc'));await f.tap('#fx');await p.wait_for_timeout(400)
        await f.evaluate("document.querySelector('[data-sim]').scrollIntoView({block:'center'})");await f.tap('[data-sim]');await p.wait_for_timeout(1400);C('entrega é só demonstração','Demonstração' in await f.inner_text('#ce') and (await G(p))['jor']['moedas']==700);await f.tap('#ce-b');C('nada somado',await Y(f,'S.med.ouro')==0)
        # loja
        await parte(p,f,'lj');await f.evaluate("window.__y(\"cat='cad';rLj()\")");await f.evaluate("document.querySelector('[data-it=cad-gamer]').scrollIntoView({block:'center'})");await f.tap('[data-it=cad-gamer]');await p.wait_for_timeout(300);await f.tap('[data-comp]');await p.wait_for_timeout(500);g=await G(p);C('comprou e está em uso',g['jor']['moedas']==200 and g['cp']['uso']['cad']=='cad-gamer' and 'cad-gamer' in g['cp']['tem'] and '200' in await f.inner_text('#ca'),g['cp'])
        await Y(f,"fIt('tv-telao')");await p.wait_for_timeout(300);C('sem moedas não compra',await f.query_selector('[data-comp]') is None and 'Faltam' in await f.inner_text('#fc'));await Y(f,'fecha()')
        for i in('ovelha','sharpa'):await Y(f,"S.mo=5000;guarda()");await Y(f,f"fIt('{i}')");await p.wait_for_timeout(250);await f.tap('[data-comp]');await p.wait_for_timeout(400)
        C('som e companheiro',(await G(p))['cp']['uso']['som']=='sharpa' and (await G(p))['cp']['uso']['comp']=='ovelha')
        # instrumento no quarto: compra, lugar do bicho, continua depois de ler de novo, e sai
        BX="(()=>{const b=document.querySelector('#v-pf .bh');return b?parseFloat(b.style.left):-1})()"
        await Y(f,"S.mo=5000;guarda();fIt('mus-violao')");await p.wait_for_timeout(250);await f.tap('[data-comp]');await p.wait_for_timeout(400);await f.evaluate('atualiza()');await parte(p,f,'pf');await p.wait_for_timeout(300)
        C('instrumento no quarto',(await G(p))['cp']['uso']['mus']=='mus-violao' and await f.evaluate("(()=>{const i=document.querySelector('#v-pf img[src*=q-mus-violao]');return !!i&&i.naturalWidth>0})()"),(await G(p))['cp']['uso']);C('bicho passa para a esquerda',0<await f.evaluate(BX)<20)
        await Y(f,"fIt('mus-violao')");await p.wait_for_timeout(250);await f.tap('[data-tira=mus-violao]');await p.wait_for_timeout(400);C('instrumento sai',(await G(p))['cp']['uso']['mus']=='' and 'mus-violao' in (await G(p))['cp']['tem'] and await f.query_selector('#v-pf img[src*=q-mus]') is None);C('bicho volta para a direita',await f.evaluate(BX)>70)
        await parte(p,f,'jog');C('jogo que ainda vem não abre',(lambda t:'Em dezembro' in t and 'Notas de louvor' in t)(await f.inner_text('#v-jog')) and await f.evaluate("[...document.querySelectorAll('.tj')].every(t=>t.tagName==='DIV')"))
        # quarto
        await Y(f,"S.mo=5000;S.tem.push('lira');guarda()");await parte(p,f,'pf');await f.tap('[data-arr]');await p.wait_for_timeout(200);await f.tap('.vz[data-ponto=es]');await p.wait_for_timeout(300);await f.tap('[data-poe="o:lira"]');await p.wait_for_timeout(500);C('enfeite na estante',(await G(p))['cp']['uso']['es'][0]=='o:lira');await f.tap('.ba [data-arr]');await foto(p,'quarto')
        C('rosto, quarto e números','400' in await f.inner_text('.nm') or 'pontos' in await f.inner_text('.nm'))
        # conquistas
        await parte(p,f,'cq');n0=(await G(p))['jor']['moedas'];await f.evaluate("document.querySelector('.gi .rc').scrollIntoView({block:'center'})");await f.tap('.gi .rc');await p.wait_for_timeout(300);await f.tap('#fc [data-rec]');await p.wait_for_timeout(300);C('recebeu a recompensa',(await G(p))['jor']['moedas']>n0);C('sem nada, sem o bloco',await Y(f,'aRec()')>0 or await f.query_selector('.rcb') is None);C('sem receber duas vezes',await Y(f,"CONQ.every(c=>(S.rec[c[0]]||0)<=grau(c))"))
        # Jornada com o companheiro
        await parte(p,f,'jog');await entra(p,f,'jornada');await p.wait_for_timeout(3500);jo=next(x for x in p.frames if 'jornada' in x.url);C('companheiro na Jornada',await jo.evaluate("(()=>{const c=document.getElementById('cb');return !c.hidden&&c.naturalWidth>0})()"));await foto(p,'jornada');await p.tap('#jg-x');await p.wait_for_timeout(400);C('volta para a área',await aberta(p) and 'Ver trajetória' in await f.inner_text('#v-jog'))
        # avatar: outro visual refaz os quadros
        v0=await Y(f,'SPR.alegria');await p.evaluate("(()=>{const g=JSON.parse(localStorage.getItem('cig-jogos'));g.jor.av={v:3,sx:1,pele:'#6a4128',iris:'#4a2a18',L:[{cab:'c_degrade',cabc:'#2c1b14',bar:'',cima:'cm_coral',baixo:'jn_azul',pe:'tn_branco'},{cab:'c_ondulado',cabc:'#4f311f',cima:'cm_amarela',baixo:'jn_claro',pe:'tn_rosa'}]};localStorage.setItem('cig-jogos',JSON.stringify(g))})()");await f.evaluate('atualiza()');await p.wait_for_timeout(16000);C('visual novo, quadros novos',await Y(f,'!!SPR.alegria') and await Y(f,'SPR.alegria')!=v0);C('guardados no celular, só os de agora',await f.evaluate("caches.open('cig-play').then(c=>c.keys()).then(k=>k.length)")<=2)
        # sair
        await f.tap('[data-sair]');await p.wait_for_timeout(300);C('seta volta para o menu',not await aberta(p) and await X(p,'curV')=='mais' and not await p.evaluate("!!document.querySelector('#pl-f iframe')"));C('sem erro no caminho',not p.erros and not p.falt,(p.erros,p.falt));C('sem XP',await X(p,'xpTot()')==0);await c.close()
        # exemplo à parte
        c,p=await abre(b,True,guarda=BASE);f=await area(p);a0=await G(p);await f.tap('#pv .s');await p.wait_for_timeout(300);C('exemplo: carteira própria','1.240' in await f.inner_text('#ca'));await Y(f,"fIt('luz-neon')");await p.wait_for_timeout(200);await f.tap('[data-comp]');await p.wait_for_timeout(400);await Y(f,"entrega('mes','prata')");await p.wait_for_timeout(200);C('exemplo soma medalha',await Y(f,'S.med.prata')==1);await f.tap('#ce-q');await p.wait_for_timeout(300);C('medalha na parede',"m:prata" in await Y(f,'S.uso.pa'))
        await Y(f,"vai('jog')");await f.evaluate("document.getElementById('sc').scrollTo(0,0)");await f.tap('#pv .s');await p.wait_for_timeout(300);g=await G(p);C('o meu não mudou',g['jor']==a0['jor'] and not g['cp'].get('med') and await Y(f,'S.med.prata')==0 and '700' in await f.inner_text('#ca'),g['cp']);await c.close()
        # receber tudo, abaixo do 10º lugar e o que as moedas pagam
        for w in(390,320):
            c,p=await abre(b,True,w,guarda=BASE);f=await area(p);await f.tap('#pv .s');await p.wait_for_timeout(300);await Y(f,"S.rec={};guarda()");await parte(p,f,'cq');n=await Y(f,'aRec()');so=await Y(f,'somaR(pRec())');a0=await Y(f,'[S.mo,S.ge]');x=await f.evaluate(LARG)+await f.evaluate(CORTE);C(f'{w} muitas para receber',n>3 and await f.locator('.rcb li').count()==3 and f'E mais {n-3}' in await f.inner_text('.rcb') and not x,(n,x));await foto(p,f'{w}-rcb')
            await f.tap('[data-rec="*"]');await p.wait_for_timeout(300);C(f'{w} recebeu tudo',await Y(f,'[S.mo,S.ge]')==[a0[0]+so[0],a0[1]+so[1]] and await Y(f,'aRec()')==0 and await f.query_selector('.rcb') is None and await f.query_selector('#ab u') is None,(so,a0))
            await Y(f,"(()=>{const B=[...OUT];for(let i=0;i<14;i++)OUT.push({...B[i%9],u:'pessoa'+i,p:[9,9,9,9000+i*60]});PX[3]=3000})()");await parte(p,f,'rk');x=await f.evaluate(LARG)+await f.evaluate(CORTE);v=await f.inner_text('.fo_');C(f'{w} a própria pessoa em 23º','23º' in v and 'Você' in v and 'Faltam 6.305 pontos' in await f.inner_text('.fo1') and await f.locator('.li:not(.fo_) li').count()==7 and not x,(v,x));await foto(p,f'{w}-rk23');await f.tap('[data-per=ano]');await p.wait_for_timeout(200);C(f'{w} no ano, entre os dez, sem linha à parte',await f.query_selector('.fo_') is None)
            await Y(f,'PX[3]=9860')
            for mo,ge in((20000,150),(700,12),(85,0),(3,0)):
                await Y(f,f"S.mo={mo};S.ge={ge};guarda()");await parte(p,f,'lj');x=await f.evaluate(LARG)+await f.evaluate(CORTE);I_=await f.evaluate("[...document.querySelectorAll('.pq [data-it]')].map(e=>e.dataset.it)");pg=await Y(f,f"(({json.dumps(I_)}).every(k=>!tem(IT[k])&&IT[k].m<=S.mo&&IT[k].ge<=S.ge))");t_=await f.inner_text('#v-lj')
                C(f'{w} loja com {mo} moedas',not x and 0<len(I_)<=6 and (pg and 'Dá para comprar agora' in t_ if mo>50 else not pg and 'Falta pouco' in t_),(x,I_,pg))
            await Y(f,"S.tem=LOJA.map(i=>i.id);guarda()");await parte(p,f,'lj');t_=await f.inner_text('#v-lj');C(f'{w} loja toda comprada','Falta pouco' not in t_ and 'Dá para' not in t_ and 'Todos seus' in t_ and not p.erros,p.erros);await f.tap('.cg [data-cat=vg]');await p.wait_for_timeout(300);C(f'{w} quadradinho abre a parte',await f.get_attribute('.ch [data-cat=vg]','aria-pressed')=='true');await c.close()
        # emblema novo, moldura e tema que cresceu
        T=tema('pat');c,p=await abre(b,True,guarda={**BASE,'qse':{'des':T,'best':{},'n':2,'r':None},'cp':{'vis':['com-lin']}});f=await area(p);C('aba avisa o emblema',int(await f.inner_text('#ab [data-aba=cq] u'))==await Y(f,'aRec()')+1 and await Y(f,'D.novos.join()')=='pat',await f.inner_text('#ab [data-aba=cq] u'));await parte(p,f,'cq');C('emblema novo espera no Para receber','Os Patriarcas' in await f.inner_text('.rcb') and await Y(f,'D.novos.join()')=='pat');await f.tap('.rcb [data-cqp=emb]');await p.wait_for_timeout(200);C('emblema novo','Novo' in await f.inner_text('.em') and (await G(p))['cp']['vis']==['com-lin','pat-qse'])
        await f.evaluate("document.querySelector('[data-tema=pat]').scrollIntoView({block:'center'})");await f.tap('[data-tema=pat]');await p.wait_for_timeout(300);await f.tap('[data-mold]');await p.wait_for_timeout(400);C('moldura em uso',(await G(p))['cp']['mold']=='pat');await parte(p,f,'pf');C('moldura no perfil','Os Patriarcas' in await f.inner_text('.ml'));await Y(f,"fTema('com')");C('tema que cresceu: o prêmio fica','são seus' in await f.inner_text('#fc') and await f.evaluate("document.querySelectorAll('#fc .nq li:not(.z_)').length")==1)
        await X(p,"plFecha();show('perfil')");C('perfil do app sem emblemas nem moldura dos jogos',not await p.query_selector('#pfh-cp') and not await p.query_selector('#pf-md'));C('sem erro nos emblemas',not p.erros,p.erros);await c.close()
        # meses e partes: 10 de março
        m3={**BASE,'cp':{'rk':1,'ini':'2027-01-05','mes':{'2027-01':[900,800,700,600],'2027-02':[2500,0,900,0],'2027-03':[500,0,0,0]},'par':{'i':'2027-03-0','p':{'qse-pat':500}}}}
        c,p=await abre(b,True,guarda=m3,hora='2027-03-10T15:00:00Z');await X(p,'plAbre()')
        for _ in range(60):
            await p.clock.run_for(100);f=next((f for f in p.frames if 'connect-play' in f.url),None)
            if f and await p.evaluate("document.getElementById('pl-sh').classList.contains('ok')"):break
        C('três meses',await Y(f,'R.nomes.join()')=='Janeiro,Fevereiro,Março' and await Y(f,'R.meus.join()')=='3000,3400,500' and await Y(f,'D.faltam')==21);C('mês completo e superação',await Y(f,'D.cx.mes')==1 and await Y(f,'D.cx.sobe')==1,await Y(f,'JSON.stringify(D.cx)'))
        await X(p,"cpFim('lin','pro',300,2,{e:2})");q=(await G(p))['cp'];C('segunda parte do mês',q['mes']['2027-03']==[500,300,0,0] and q['par']=={'i':'2027-03-1','p':{'lin-pro':300}},q);await c.close()
        # sem internet, Android e dado estragado
        c,p=await abre(b,True,guarda=BASE,ua='Mozilla/5.0 (Linux; Android 14; Pixel 8) AppleWebKit/537.36 Chrome/126.0 Mobile Safari/537.36');p.sem=True;await X(p,"show('mais')");await p.evaluate("document.getElementById('cpl-b').scrollIntoView({block:'center'})");await p.tap('#cpl-b');await p.wait_for_timeout(3000);C('sem rede: aviso e X',"Tentar de novo" in await p.inner_text('#pl-w') and await p.evaluate("getComputedStyle(document.getElementById('pl-x')).opacity")=='1');p.sem=False;await p.tap('[data-plre]');f=await area(p,False);C('tentar de novo abre',bool(f))
        await f.tap('#nv');await p.wait_for_timeout(300);await p.go_back();await p.wait_for_timeout(500);C('voltar do Android fecha a folha',await aberta(p) and not await f.evaluate("document.getElementById('fo').classList.contains('on')"))
        await entra(p,f,'quem-sou-eu');await jogo(p,'quem-sou-eu');await p.go_back();await p.wait_for_timeout(500);C('voltar fecha o jogo',await aberta(p) and not await p.evaluate("document.getElementById('jg-sh').classList.contains('on')"));await f.tap('#ab [data-aba=lj]');await p.go_back();await p.wait_for_timeout(500);C('voltar fecha a área',not await aberta(p) and await X(p,'curV')=='mais');C('sem erro no Android',not p.erros,p.erros);await c.close()
        for g in({'cp':'x','jor':3},{'cp':{'uso':{'tv':'zz','pa':'a','es':[1,2,'c:nada','m:ouro'],'comp':'leao'},'tem':['nada','leao',5],'med':[],'rec':7,'mes':{'2027-01':'x'},'par':4,'cx':9,'ini':'2027-01-01'},'jor':{'moedas':-4,'gemas':'a','av':{'v':3,'L':[{'cab':'c_nada'}]}}},[3],{'cp':{'ex':1},'cpx':{'uso':7}}):
            c,p=await abre(b,True,guarda=g);f=await area(p)
            for k in('rk','cq','lj','pf','jog'):await parte(p,f,k)
            C('dado estragado '+str(g)[:40],not p.erros and len(await f.inner_text('#v-jog'))>100,p.erros);await c.close()
        await b.close()
    print(ok,'conferências',fal,'falhas')
async def hoje_(b):
    c=await b.new_context(timezone_id='America/Sao_Paulo');p=await c.new_page();d=await p.evaluate("(()=>{const d=new Date();return d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0')})()");await c.close();return d
asyncio.run(main());sys.exit(bool(fal))
