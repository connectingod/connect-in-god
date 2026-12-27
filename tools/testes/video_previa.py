"""Vídeos na prévia do administrador, para quem não é, e nas datas de entrada e saída (26/12/2026). Servidor na porta 8131 e fontes em /tmp/ft (npm i @fontsource/outfit)."""
import asyncio,os
os.makedirs("/tmp/tv",exist_ok=True)
from playwright.async_api import async_playwright
FT='/tmp/ft/node_modules/@fontsource/%s/files/%s-latin-%s-normal.woff2'
ok=fal=0
def C(n,v,e=''):
    global ok,fal
    if v:ok+=1
    else:fal+=1;print('FALHOU',n,str(e)[:400])
async def abre(b,quando,adm,w=390,h=844,tema='light'):
    c=await b.new_context(viewport={'width':w,'height':h},device_scale_factor=2,color_scheme=tema,timezone_id='America/Sao_Paulo',locale='pt-BR',has_touch=True,is_mobile=True,service_workers='block')
    p=await c.new_page();p.erros=[];p.on('pageerror',lambda e:p.erros.append(str(e)))
    await p.clock.install(time=quando)
    async def rota(r):
        u=r.request.url
        if 'localhost:8131' not in u:
            return await r.abort()
        if u.split('?')[0].endswith('8131/') or 'index.html' in u:
            t=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','index.html'),encoding='utf-8').read()
            t=t.replace('function vdMuda(){','window.__x=c=>eval(c);function vdMuda(){',1)
            css=''.join("@font-face{font-family:Outfit;font-weight:%s;src:url(/_f/%s)}"%(k,k) for k in('400','600','700','800'))
            return await r.fulfill(body=t.replace('</head>','<style>'+css+'</style></head>',1),content_type='text/html; charset=utf-8')
        if '/_f/' in u:return await r.fulfill(path=FT%('outfit','outfit',u.split('/')[-1]),content_type='font/woff2')
        await r.continue_()
    await p.route('**/*',rota)
    await p.goto('http://localhost:8131/index.html',wait_until='domcontentloaded');await p.wait_for_timeout(800);assert await p.evaluate('typeof window.__x')=='function',p.erros
    await p.evaluate("""a=>{__x("try{$('gate').hidden=true;gatePassed=true}catch(e){}");document.querySelectorAll('#intro').forEach(e=>e.remove());
      __x("S.prof.full='Pessoa de Teste';S.prof.name='Pessoa';");if(a)__x("isAdm=true;vdMuda()");document.querySelectorAll('.modal.on,.sheet.on,#tour.on,#an.on').forEach(e=>e.classList.remove('on'));}""",adm)
    await p.clock.run_for(1500);return c,p
T=lambda p,s:p.evaluate("s=>{const e=document.querySelector(s);return e&&!e.hidden?e.innerText:null}",s)
async def limpa(p):await p.evaluate("document.querySelectorAll('.modal.on,#tour.on,#an.on').forEach(e=>e.classList.remove('on'));document.body.style.overflow=''")
async def foto(p,n,sel=None):
    await limpa(p)
    if sel:await p.evaluate("s=>document.querySelector(s).scrollIntoView({block:'start'})",sel);await p.evaluate("scrollBy(0,-90)")
    await p.clock.run_for(700);await p.wait_for_timeout(900);await p.screenshot(path=f'/tmp/tv/{n}.png')
async def main():
    async with async_playwright() as pw:
        b=await pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--autoplay-policy=no-user-gesture-required'])
        # pessoa comum, hoje
        c,p=await abre(b,'2026-12-26T23:30:00-03:00',False)
        C('comum hoje: Palavra escondida',await T(p,'#h-pv') is None,await T(p,'#h-pv'));C('comum hoje: livros escondidos',await T(p,'#h-rc') is None)
        await p.evaluate("__x(\"show('pvl')\")");x=await p.evaluate("document.getElementById('v-pvl').innerText");C('comum hoje: lista vazia','primeiro vídeo chega em 1º' in x and 'dominar' not in x,x)
        await p.evaluate("__x(\"show('rec')\")");x=await p.evaluate("document.getElementById('v-rec').innerText");C('comum hoje: recomendações vazias','primeira recomendação chega em 1º' in x and 'Líder' not in x,x);C('sem erro',not p.erros,p.erros);await c.close()
        for w,h,t in((390,844,'light'),(320,568,'dark')):
            c,p=await abre(b,'2026-12-26T23:30:00-03:00',True,w,h,t);s=f'{w}'
            x=await T(p,'#h-pv');C(s+' prévia: Palavra aparece',x and 'Prévia · entra em 1º de janeiro' in x,x);x=await T(p,'#h-rc');C(s+' prévia: livros aparecem',x and 'Prévia · entra em 1º de janeiro' in x,x)
            await p.wait_for_timeout(1500);await foto(p,f'hoje-{s}','#h-pv')
            C(s+' duração',(await T(p,'#pv-du')) =='1:56',await T(p,'#pv-du'));C(s+' nada sai da tela',await p.evaluate("document.documentElement.scrollWidth<=innerWidth"))
            await limpa(p);await p.tap('#pv-pl');await p.wait_for_timeout(1500);C(s+' toca',await p.evaluate("(v=>!v.paused&&v.currentTime>0)(document.querySelector('#h-pv video'))"))
            await p.evaluate("""()=>{const v=document.querySelector('#h-pv video');v.pause();v.dispatchEvent(new Event('play'));let t=0;Object.defineProperty(v,'currentTime',{get:()=>t,set:x=>t=x});for(let i=0;i<130;i++){t=i;v.dispatchEvent(new Event('timeupdate'))}}""")
            await p.evaluate("__x(\"show('pvl')\")");await foto(p,f'pvl-{s}');x=await p.evaluate("document.getElementById('v-pvl').innerText");C(s+' lista com prévia','Prévia · entra em 1º' in x and 'Deus nos fez para dominar, e não para sermos dominados' in x,x)
            await p.evaluate("__x(\"show('rec')\")");await foto(p,f'rec-{s}');x=await p.evaluate("document.getElementById('v-rec').innerText");C(s+' livros com prévia','Prévia · entra em 1º' in x and 'O Líder Acolhedor' in x,x)
            await limpa(p);await p.tap('#v-rec [data-rcp]');await p.wait_for_timeout(1500);await p.clock.run_for(300);C(s+' livros: player toca',await p.evaluate("(v=>v&&v.duration>60&&!v.error)(document.querySelector('#rcp-b video'))"));await p.evaluate("document.querySelector('#rcp-b video').dispatchEvent(new Event('ended'))")
            await p.evaluate("document.querySelector('#rcp-b video').pause()");await p.wait_for_timeout(200);await p.screenshot(path=f'/tmp/tv/player-{s}.png');await p.evaluate("__x('rcFecha()')")
            C(s+' prévia não marca nada',await p.evaluate("__x(\"!(S.pv||[]).length&&!(S.rcVis||[]).length&&!pvVisto('pal-2027-01-01')&&!rcVisto('rec-2027-01')\")"))
            await p.evaluate("__x(\"isAdm=false;vdMuda();show('hoje')\")");C(s+' saiu da conta: some',await T(p,'#h-pv') is None and await T(p,'#h-rc') is None);C(s+' sem erro',not p.erros,p.erros);await c.close()
        # virada e semana
        for q,pv,rc in(('2026-12-31T23:59:30-03:00',0,0),('2027-01-01T00:00:10-03:00',1,1),('2027-01-07T23:59:00-03:00',1,1),('2027-01-08T00:01:00-03:00',0,1),('2027-02-01T00:01:00-03:00',0,0)):
            c,p=await abre(b,q,False);C(q+' Palavra',bool(await T(p,'#h-pv'))==bool(pv),await T(p,'#h-pv'));C(q+' livros',bool(await T(p,'#h-rc'))==bool(rc),await T(p,'#h-rc'))
            if q.startswith('2027-01-01'):
                x=await T(p,'#h-pv');C('dia 1: sem aviso de prévia','Prévia' not in x and 'Semana de 1º de janeiro' in x,x);await foto(p,'dia1','#h-pv')
                await limpa(p);await p.tap('#pv-pl');await p.evaluate("""()=>{const v=document.querySelector('#h-pv video');v.pause();let t=0;Object.defineProperty(v,'currentTime',{get:()=>t,set:x=>t=x});for(let i=0;i<112;i++){t=i;v.dispatchEvent(new Event('timeupdate'))}}""");C('dia 1: assistir vale 5 XP',await p.evaluate("__x(\"(S.pv||[]).length===1\")"))
                await p.evaluate("__x(\"show('pvl')\")");x=await p.evaluate("document.getElementById('v-pvl').innerText");C('dia 1: lista','1º de janeiro' in x and '1 de 1' in x,x)
            if q.startswith('2027-01-08') or q.startswith('2027-02'):
                await p.evaluate("__x(\"show('pvl')\")");x=await p.evaluate("document.getElementById('v-pvl').innerText");C(q+' continua na lista','dominar' in x,x);await foto(p,'lista-'+q[:10])
            C(q+' sem erro',not p.erros,p.erros);await c.close()
        await b.close()
    print(ok+fal,'conferências',fal,'falhas')
asyncio.run(main())
