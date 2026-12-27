"""Parabéns de aniversário (27/12/2026): dia certo, atraso, 29 de fevereiro, uma vez por ano, KJA e tamanhos de tela.
Servidor na porta 8131 e fontes em /tmp/ft (npm i @fontsource/outfit). Sem conta e sem banco."""
import asyncio,os,json
from playwright.async_api import async_playwright
RAIZ=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..');FORA=os.environ.get('FORA','/tmp/t');os.makedirs(FORA,exist_ok=True)
FT='/tmp/ft/node_modules/@fontsource/outfit/files/outfit-latin-%s-normal.woff2'
ok=fal=0
def C(n,v,e=''):
    global ok,fal
    if v:ok+=1
    else:fal+=1;print('FALHOU',n,str(e)[:500])
async def abre(b,dia,w=390,h=844,tema='light',calmo=False):
    c=await b.new_context(viewport={'width':w,'height':h},device_scale_factor=2,color_scheme=tema,timezone_id='America/Sao_Paulo',locale='pt-BR',has_touch=True,is_mobile=True,service_workers='block',reduced_motion='reduce' if calmo else 'no-preference')
    await c.add_init_script("(()=>{const D=Date,d=new D('%sT10:00:00-03:00').getTime()-D.now();window.Date=class extends D{constructor(...a){a.length?super(...a):super(D.now()+d)}static now(){return D.now()+d}}})()"%dia)
    p=await c.new_page();p.erros=[];p.on('pageerror',lambda e:p.erros.append(str(e)))
    async def rota(r):
        u=r.request.url
        if '/_f/' in u:return await r.fulfill(path=FT%u.split('/')[-1],content_type='font/woff2')
        if 'localhost:8131' not in u:return await r.abort()
        if u.split('?')[0].endswith('index.html'):
            t=open(RAIZ+'/index.html',encoding='utf-8').read().replace('function vdMuda(){','window.__x=c=>eval(c);function vdMuda(){',1)
            css=''.join("@font-face{font-family:Outfit;font-weight:%s;src:url(/_f/%s)}"%(k,k) for k in('400','600','700','800'))
            return await r.fulfill(body=t.replace('</head>','<style>'+css+'</style></head>',1),content_type='text/html; charset=utf-8')
        await r.continue_()
    await p.route('**/*',rota);await p.goto('http://localhost:8131/index.html',wait_until='domcontentloaded');await p.wait_for_timeout(900);await solta(p)
    return c,p
async def solta(p):await p.evaluate("""()=>{__x("$('gate').hidden=true;ANUNCIOS.length=0");document.querySelectorAll('#intro').forEach(e=>e.remove());document.querySelectorAll('#modal.on,#tour.on,#an.on').forEach(e=>e.classList.remove('on'))}""")
async def poe(p,nasc,dias=1,tr='blivre',anv='',nome='Pessoa'):
    await p.evaluate("""a=>{window.A=a;__x("S.prof={...S.prof,full:'Pessoa de Teste',name:A.nome,user:'pessoateste',genero:'M',nasc:A.nasc,tr:A.tr};S.days=A.dias?['2026-12-20']:[];S.anv=A.anv;$('modal').classList.remove('on');rHoje();greet2(true)")}""",{'nasc':nasc,'dias':dias,'tr':tr,'anv':anv,'nome':nome});await p.wait_for_timeout(500)
async def est(p):return await p.evaluate("({m:document.getElementById('modal').classList.contains('on')&&/Feliz aniversário/.test(document.getElementById('m-t').textContent)?document.getElementById('m-t').textContent:'',c:!document.getElementById('h-an').hidden,f:!!document.querySelector('.an-f')})")
async def main():
    async with async_playwright() as pw:
        b=await pw.chromium.launch(executable_path='/usr/bin/google-chrome')
        # dia de hoje, nascimento, já leu algo, S.anv, janela, cartão
        for dia,n,d,a,m,c_,nome in(('2027-05-05','1995-05-05',1,'',1,1,'no dia'),('2027-05-05','1995-05-05',0,'',1,1,'no dia, sem leitura'),('2027-05-04','1995-05-05',1,'',0,0,'véspera'),
          ('2027-05-08','1995-05-05',1,'',2,0,'3 dias depois'),('2027-05-12','1995-05-05',1,'',2,0,'7 dias depois'),('2027-05-13','1995-05-05',1,'',0,0,'8 dias depois'),('2027-05-08','1995-05-05',0,'',0,0,'atraso de quem acabou de chegar'),
          ('2027-05-08','1995-05-05',1,'2027-05-05',0,0,'já comemorado'),('2028-05-05','1995-05-05',1,'2027-05-05',1,1,'ano seguinte'),('2027-01-02','1995-12-30',1,'',2,0,'atraso na virada do ano'),('2027-01-02','1995-12-30',1,'2026-12-30',0,0,'virada, já comemorado'),
          ('2027-02-28','2004-02-29',1,'',1,1,'29/2 em ano comum'),('2027-03-01','2004-02-29',1,'2027-02-28',0,0,'29/2, 1º de março'),('2028-02-28','2004-02-29',1,'',0,0,'29/2 na véspera, bissexto'),('2028-02-29','2004-02-29',1,'',1,1,'29/2 em ano bissexto'),
          ('2027-05-05','',1,'',0,0,'sem data'),('2027-05-05','2027-05-05',1,'',0,0,'nasceu hoje, data errada')):
            c,p=await abre(b,dia);await poe(p,n,d,anv=a);e=await est(p)
            C(nome+' janela',bool(e['m'])==bool(m),e);C(nome+' cartão',e['c']==bool(c_),e)
            if m:C(nome+' texto de atraso',('atraso' in e['m'])==(m==2),e);C(nome+' papel picado',e['f'],e)
            C(nome+' sem erro',not p.erros,p.erros);await c.close()
        for w,h,t in((390,844,'light'),(320,568,'dark')):
            for tr in('blivre','kja'):
                c,p=await abre(b,'2027-05-05',w,h,t);s=f'{w} {tr}';await poe(p,'1995-05-05',tr=tr,nome='Maria Aparecida' if w==320 else 'Maria');await p.wait_for_timeout(700)
                await p.screenshot(path=f'{FORA}/niver-{w}-{tr}-m.png')
                C(s+' janela cabe',await p.evaluate("(r=>r.top>=0&&r.bottom<=innerHeight)(document.querySelector('#modal>*').getBoundingClientRect())&&(r=>r.bottom<=innerHeight)(document.getElementById('m-ok').getBoundingClientRect())"))
                # recarregar antes de tocar (atualização automática): aparece de novo
                C(s+' não marca antes do toque',await p.evaluate("__x('S.anv||\"\"')")=='')
                await p.tap('#m-ok');await p.wait_for_timeout(400);C(s+' marcou',await p.evaluate("__x('S.anv')")=='2027-05-05')
                await p.evaluate("__x(\"$('modal').classList.remove('on');greet2(true)\")");C(s+' não repete',not(await est(p))['m'])
                await p.evaluate("document.getElementById('modal').classList.remove('on')");await p.wait_for_timeout(5800);C(s+' papel picado sai',not(await est(p))['f'])
                x=await p.evaluate("document.getElementById('h-an').innerText");L=json.load(open(RAIZ+'/books/4.json',encoding='utf-8'))
                if tr=='blivre':C(s+' versículo exato',' '.join(L[5][23:26]) in x,x)
                else:C(s+' KJA com crédito','agracie' in x and 'King James Atualizada' in x and 'Abba Press' in x and not set('[]{}')&set(x),x)
                C(s+' nada sai da tela',await p.evaluate("document.documentElement.scrollWidth<=innerWidth"));await p.screenshot(path=f'{FORA}/niver-{w}-{tr}-h.png')
                await p.reload(wait_until='domcontentloaded');await p.wait_for_timeout(900);C(s+' guardado ao reabrir',await p.evaluate("__x('S.anv')")=='2027-05-05')
                C(s+' sem erro',not p.erros,p.erros);await c.close()
        c,p=await abre(b,'2027-05-05',calmo=True);await poe(p,'1995-05-05');e=await est(p);C('reduzir movimento',e['m'] and not e['f'],e);await c.close()
        # batismo no mesmo dia: os dois, um por abertura
        c,p=await abre(b,'2027-05-05');await poe(p,'1995-05-05');await p.tap('#m-ok');await p.evaluate("__x(\"S.prof.bat='2015-05-05';greet2(true)\")");C('batismo no mesmo dia',await p.evaluate("/batismo/.test(document.getElementById('m-t').textContent)"));await c.close()
        await b.close();print(ok,'conferências,',fal,'falhas')
if __name__=="__main__":asyncio.run(main())
