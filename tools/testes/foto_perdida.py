"""Foto do Púlpito que não está no celular nem na conta: aparece como perdida, dá para tirar, e o aviso sai (26/12/2026).
Servidor na porta 8131 e fontes em /tmp/ft (npm i @fontsource/outfit). Conta e banco de mentira, dentro da própria página."""
import asyncio,os
from playwright.async_api import async_playwright
RAIZ=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..');FORA=os.environ.get('FORA','/tmp/t');os.makedirs(FORA,exist_ok=True)
FT='/tmp/ft/node_modules/@fontsource/outfit/files/outfit-latin-%s-normal.woff2'
ok=fal=0
def C(n,v,e=''):
    global ok,fal
    if v:ok+=1
    else:fal+=1;print('FALHOU',n,str(e)[:500])
PERD,AQUI,CONTA,PREG='fperdida000001','faqui000000001','fconta00000001','fpregacao00001'
# banco de mentira: DB guarda os documentos; REDE='cai' simula conta que não responde
FBX="""window.DB={};window.REDE='ok';window.APAG=[];const R=x=>REDE==='ok'?Promise.resolve(x):Promise.reject({code:'unavailable'});
const snap=k=>({exists:()=>k in DB,data:()=>DB[k]});
window.FBX={fs:{},auth:{},doc:(f,...p)=>p.join('/'),collection:(f,...p)=>p.join('/'),query:c=>c,where:()=>0,limit:()=>0,orderBy:()=>0,
 getDoc:k=>R(0).then(()=>snap(k)),setDoc:(k,d)=>R(0).then(()=>{DB[k]=d}),deleteDoc:k=>R(0).then(()=>{APAG.push(k);delete DB[k]}),
 count:c=>R(0).then(()=>({data:()=>({count:Object.keys(DB).filter(k=>k.startsWith(c+'/')).length})})),getDocs:()=>R({docs:[]})};"""
async def abre(b,w=390,h=844,tema='light',conta=True,rede='ok',lig='1'):
    c=await b.new_context(viewport={'width':w,'height':h},device_scale_factor=2,color_scheme=tema,timezone_id='America/Sao_Paulo',locale='pt-BR',has_touch=True,is_mobile=True,service_workers='block')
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
    await p.route('**/*',rota);await p.goto('http://localhost:8131/index.html',wait_until='domcontentloaded');await p.wait_for_timeout(900)
    await p.evaluate("()=>{"+FBX+"}")
    await p.evaluate("""async a=>{__x("$('gate').hidden=true;gatePassed=true;ANUNCIOS.length=0");document.querySelectorAll('#intro').forEach(e=>e.remove());REDE=a.rede;
      const cv=document.createElement('canvas');cv.width=300;cv.height=300;const g=cv.getContext('2d');g.fillStyle='#39a';g.fillRect(0,0,300,300);window.BL=await new Promise(r=>cv.toBlob(r,'image/jpeg',.8));
      window.A=a;await __x("(async()=>{await FDB.put(A.aqui,BL);DB['backups/uPESSOA/fotos/'+A.conta]={d:await ftB64(BL),at:1};})()");
      if(a.co){localStorage.setItem('cig-cloud','1');localStorage.setItem('cig-dono','uPESSOA');localStorage.setItem('cig-ft',JSON.stringify({uPESSOA:{ok:{[a.aqui]:1},no:{},v:{},c:''}}));__x("fbUser={uid:'uPESSOA',isAnonymous:false};clOk=true")}
      __x("S.prof.full='Pessoa de Teste';S.prof.name='Pessoa';S.prof.user='pessoateste';S.prof.genero='M';S.prof.nasc='1995-05-05';S.prefs={...(S.prefs||{}),ftBk:A.lig};S.sermons=[{id:'s1',t:'Fé que move montanhas',b:'Mateus 17:20',tp:['Um'],n:'',up:1,fo:[A.aqui,A.perd,A.conta]}];S.preg=[{id:'p1',ser:'s1',msg:'Fé que move montanhas',txt:'',data:'2026-12-12',igreja:'Igreja Teste',culto:'Jovens',fo:A.pr}]")}""",{'perd':PERD,'aqui':AQUI,'conta':CONTA,'pr':PREG,'rede':rede,'co':conta,'lig':lig})
    return c,p
async def limpa(p):await p.evaluate("document.querySelectorAll('#tour.on,#an.on').forEach(e=>e.classList.remove('on'));if(!/perdida/.test(document.getElementById('m-t').textContent))document.getElementById('modal').classList.remove('on')")
async def sermao(p):
    await p.evaluate("__x(\"show('pulpito')\")");await p.evaluate("__x(\"rSerm()\")");await p.evaluate("document.querySelector('#s-list [data-sr]').click()");await p.wait_for_timeout(900);await limpa(p)
vis=lambda p,s:p.evaluate("s=>[...document.querySelectorAll(s)].filter(e=>e.offsetWidth>0).length",s)
async def main():
    async with async_playwright() as pw:
        b=await pw.chromium.launch(executable_path='/usr/bin/google-chrome')
        for w,h,t in((390,844,'light'),(320,568,'dark')):
            c,p=await abre(b,w,h,t);s=str(w)
            await sermao(p);C(s+' três quadros no sermão',await vis(p,'#se-fo .fth')==3,await p.evaluate("document.getElementById('se-fo').innerHTML"))
            C(s+' só uma perdida',await vis(p,'#se-fo .fpd')==1 and await p.evaluate("document.querySelector('#se-fo .fpd').dataset.fpd")==PERD)
            x=await p.evaluate("document.getElementById('se-fs').innerText");C(s+' aviso ensina a tirar','Toque nela para tirar' in x,x)
            await p.evaluate("document.getElementById('se-fo').scrollIntoView({block:'center'})");await p.wait_for_timeout(300);await p.screenshot(path=f'{FORA}/perdida-{s}.png')
            C(s+' texto cabe no quadro',await p.evaluate("(e=>e.scrollWidth<=e.clientWidth+1&&e.scrollHeight<=e.clientHeight+1)(document.querySelector('#se-fo .fpd'))"))
            await p.evaluate("__x(\"show('cfg')\")");await p.wait_for_timeout(400);x=await p.evaluate("document.getElementById('ft-txt').textContent");C(s+' Configurações continua com a chave',await p.evaluate("!document.getElementById('ft-card').hidden&&document.getElementById('ft-sw').checked"))
            C(s+' Configurações: frase curta',0<len(x)<=70,x)
            C(s+' cartão compacto',await p.evaluate("document.getElementById('ft-txt').getBoundingClientRect().height<=(innerWidth<360?46:24)"),await p.evaluate("document.getElementById('ft-txt').getBoundingClientRect().height"))
            await p.evaluate("document.getElementById('ft-card').scrollIntoView({block:'center'})");await p.wait_for_timeout(300);await p.screenshot(path=f'{FORA}/perdida-{s}-cfg.png')
            await sermao(p);await p.tap('#se-fo .fpd');await p.wait_for_timeout(300);C(s+' pergunta antes',await p.evaluate("document.getElementById('modal').classList.contains('on')&&/perdida/.test(document.getElementById('m-t').textContent)"));await p.screenshot(path=f'{FORA}/perdida-{s}-m.png')
            await p.tap('#m-no');C(s+' cancelar não tira',await p.evaluate("__x('S.sermons[0].fo.length')")==3)
            await p.wait_for_timeout(350);await p.tap('#se-fo .fpd');await p.wait_for_timeout(300);await p.tap('#m-ok');await p.wait_for_timeout(900)
            C(s+' tirou só a perdida',await p.evaluate("__x('S.sermons[0].fo.join()')")==AQUI+','+CONTA,await p.evaluate("__x('S.sermons[0].fo.join()')"));C(s+' as outras continuam',await vis(p,'#se-fo .fth')==2 and await vis(p,'#se-fo .fpd')==0)
            C(s+' foto boa continua no celular',await p.evaluate("async()=>(await __x('FDB.keys()')).includes('"+AQUI+"')"));await p.tap('#se-fo .fth');await p.wait_for_timeout(300);C(s+' foto boa ainda abre',await p.evaluate("document.getElementById('fv').classList.contains('on')"));await p.evaluate("__x('fvClose()')")
            # pregação
            await p.evaluate("document.querySelectorAll('.sheet.on').forEach(e=>e.classList.remove('on'));__x(\"serId=null;show('pulpito')\");document.querySelectorAll('#v-pulpito [hidden]').forEach(e=>{if(e.id==='a-preg')e.hidden=false});__x('rPreg()')");await p.wait_for_timeout(700)
            C(s+' perdida na lista de pregações',await p.evaluate("!!document.querySelector('#pr-list .fpd:not([hidden])')"));x=await p.evaluate("(async()=>{await __x('ftUi()');return document.getElementById('ft-txt').textContent})()");C(s+' aviso diz de qual pregação','pregação de 12/12' in x,x)
            await p.evaluate("document.querySelector('#pr-list .fpd').scrollIntoView({block:'center'})");await p.wait_for_timeout(300);await p.screenshot(path=f'{FORA}/perdida-{s}-p.png')
            await p.evaluate("document.querySelector('#pr-list .fpd').click()");await p.tap('#m-ok');await p.wait_for_timeout(700);C(s+' tirou da pregação, que continua',await p.evaluate("__x('S.preg.length===1&&!S.preg[0].fo')"));x=await p.evaluate("document.getElementById('ft-txt').textContent");C(s+' o aviso saiu','não est' not in x,x)
            C(s+' sem erro de código',not p.erros,p.erros);await c.close()
        # aviso com o nome do sermão
        c,p=await abre(b);await p.evaluate("__x('delete S.preg[0].fo')");await sermao(p);await p.evaluate("__x(\"show('cfg')\")");await p.wait_for_timeout(500);x=await p.evaluate("document.getElementById('ft-txt').textContent");L=await p.evaluate("(()=>{const e=document.getElementById('ft-txt'),o=e.textContent,r=[];for(const t of ['Foto perdida em “Amor de Deus”','Foto perdida em um rascunho','Foto perdida: pregação de 28/12','12 fotos perdidas no Púlpito','12 fotos aguardando envio','12 fotos a caminho deste celular','150 no backup · 12 só aqui','120 fotos guardadas na conta','Entram no backup da sua conta.']){e.textContent=t;if(e.getBoundingClientRect().height>24||e.scrollWidth>e.clientWidth)r.push(t)}e.textContent=o;return r})()");C('todas as frases em uma linha',not L,L);C('uma linha só em Configurações',await p.evaluate("document.getElementById('ft-txt').getBoundingClientRect().height<=24"));C('aviso com o nome do sermão',x=='Foto perdida em “Fé que move montanhas”',x);await p.evaluate("document.querySelectorAll('.sheet.on').forEach(e=>e.classList.remove('on'));scrollTo(0,0)");await p.wait_for_timeout(300);await p.screenshot(path=f'{FORA}/perdida-cfg.png');await c.close()
        # a conta não respondeu: não pode dizer que se perdeu
        c,p=await abre(b,rede='cai');await sermao(p);C('sem resposta da conta, não é perdida',await vis(p,'#se-fo .fpd')==0);C('sem erro',not p.erros,p.erros);await c.close()
        # regra recusada pelo banco
        c,p=await abre(b);await p.evaluate("__x('ftNao=true')");await sermao(p);C('banco recusou: não é perdida',await vis(p,'#se-fo .fpd')==0);await c.close()
        # sem backup: só existe o celular
        c,p=await abre(b,conta=False);await sermao(p);C('sem backup: perdida aparece',await vis(p,'#se-fo .fpd')==2,await vis(p,'#se-fo .fpd'));await p.tap('#se-fo .fpd');await p.wait_for_timeout(300);x=await p.evaluate("document.getElementById('m-p').textContent");C('sem backup: texto não fala da conta','backup' not in x and 'outro aparelho' in x,x);await c.close()
        # modo pregação: a perdida continua fora
        c,p=await abre(b);await sermao(p);await p.evaluate("document.getElementById('se-prg').click()");await p.wait_for_timeout(800);C('modo pregação sem quadro perdido',await vis(p,'#prg-b .fth')==2 and await vis(p,'#prg-b .fpd')==0,await vis(p,'#prg-b .fth'));C('sem erro no modo pregação',not p.erros,p.erros);await c.close()
        await b.close()
    print(ok+fal,'conferências',fal,'falhas')
asyncio.run(main())
