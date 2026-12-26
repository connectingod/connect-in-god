# Conta com e-mail e senha, do cadastro à troca de senha, com a biblioteca oficial e os simuladores do Google. Preparo em monta.sh.
import asyncio,sys,os,json,re,subprocess,time,urllib.request
from playwright.async_api import async_playwright
AQ=os.path.dirname(os.path.abspath(__file__));R=os.path.abspath(AQ+'/../../..');U='http://localhost:8200/connect-in-god/';P='connect-in-god'
EMU='http://127.0.0.1:9099';ID=EMU+'/identitytoolkit.googleapis.com';FS=f'http://127.0.0.1:8085/v1/projects/{P}/databases/(default)/documents'
def http(m,u,d=None):
    r=urllib.request.Request(u,method=m,data=json.dumps(d).encode() if d is not None else None,headers={'Authorization':'Bearer owner','Content-Type':'application/json'})
    try:return json.loads(urllib.request.urlopen(r,timeout=10).read() or b'{}')
    except urllib.error.HTTPError as e:return {'erro':e.code,'t':e.read().decode()[:300]}
def limpa():http('DELETE',f'{EMU}/emulator/v1/projects/{P}/accounts');http('DELETE',f'http://127.0.0.1:8085/emulator/v1/projects/{P}/databases/(default)/documents')
def privac(v):http('PATCH',f'{ID}/v2/projects/{P}/config?updateMask=emailPrivacyConfig',{'emailPrivacyConfig':{'enableImprovedEmailPrivacy':v}})
def codigos(m,t):return [c for c in http('GET',f'{EMU}/emulator/v1/projects/{P}/oobCodes').get('oobCodes',[]) if c['email']==m and c['requestType']==t]
def abre(m):c=codigos(m,'VERIFY_EMAIL')[-1];return urllib.request.urlopen(c['oobLink']).read()[:200]
def novasenha(m,w):c=codigos(m,'PASSWORD_RESET')[-1];return http('POST',f'{ID}/v1/accounts:resetPassword?key=x',{'oobCode':c['oobCode'],'newPassword':w})
def contas():return http('POST',f'{ID}/v1/projects/{P}/accounts:query',{}).get('userInfo',[])
def conta(m):return next((c for c in contas() if c.get('email')==m),None)
def doc(p):return http('GET',FS+'/'+p)
ok=ruim=0;sys.stdout.reconfigure(line_buffering=True)
def T(t,v,x=''):
    global ok,ruim
    if v:ok+=1;print('  ok   ',t)
    else:ruim+=1;print('  FALHA',t,x)
EXTRA={'desl':False,'rev':None}  # rev: o simulador não cancela os aparelhos antigos quando a senha muda; o Firebase de verdade cancela
async def celular(b,ls=None,w=390,h=844,tema='light'):
    c=await b.new_context(viewport={'width':w,'height':h},device_scale_factor=2,is_mobile=True,has_touch=True,locale='pt-BR',timezone_id='America/Sao_Paulo',ignore_https_errors=True,color_scheme=tema)
    g=await c.new_page();g.erros=[];g.on('pageerror',lambda e:(g.erros.append(str(e)[:200]),print('  ERRO',str(e)[:200])))
    src=open(R+'/index.html',encoding='utf-8').read();assert src.count('\nboot();\n')==1;src=src.replace('\nboot();\n','\nwindow.__x=c=>eval(c);boot();\n')
    async def rt(r):
        if r.request.resource_type=='document' and r.request.url.split('?')[0]==U:await r.fulfill(body=src,content_type='text/html; charset=utf-8')
        else:await r.continue_()
    await c.route('**/connect-in-god/**',rt)
    async def au(r):
        if EXTRA['desl'] and re.search('signInWithPassword|accounts:signUp',r.request.url) and 'email' in (r.request.post_data or ''):
            await r.fulfill(status=400,headers={'Access-Control-Allow-Origin':'*'},content_type='application/json',body='{"error":{"code":400,"message":"PASSWORD_LOGIN_DISABLED"}}')
        else:await r.continue_()
    await c.route('**/identitytoolkit.googleapis.com/**',au)
    async def tk(r):
        if EXTRA['rev'] is g:await r.fulfill(status=400,headers={'Access-Control-Allow-Origin':'*'},content_type='application/json',body='{"error":{"code":400,"message":"TOKEN_EXPIRED"}}')
        else:await r.continue_()
    await c.route('**/securetoken.googleapis.com/**',tk)
    if ls:await g.add_init_script("if(!localStorage.getItem('t0')){localStorage.setItem('t0','1');for(const[k,v]of Object.entries(%s))localStorage.setItem(k,v)}"%json.dumps(ls))
    g.c=c;await inicio(g);return g
async def inicio(g,recarrega=False):
    await (g.reload() if recarrega else g.goto(U));await g.wait_for_timeout(1200);await g.mouse.click(190,300);await g.wait_for_timeout(1500)
vis=lambda g,s:g.locator(s).is_visible()
txt=lambda g,s:g.locator(s).inner_text()
async def x(g,c):return await g.evaluate("c=>{const r=window.__x(c);return r&&r.then?r.then(v=>v&&typeof v==='object'?JSON.parse(JSON.stringify(v)):v):(r&&typeof r==='object'?JSON.parse(JSON.stringify(r)):r)}",c)
async def espera(g,s,ms=15000):
    try:await g.locator(s).wait_for(state='visible',timeout=ms);return True
    except Exception:return False
async def ate(f,s=12):
    t=time.time()
    while time.time()-t<s:
        v=f()
        if v:return v
        await asyncio.sleep(.3)
    return None
async def form(g,modo='#gt-new'):
    if await vis(g,'#gt-a'):await g.click(modo)
    if await vis(g,'#gt-b'):
        if not await g.evaluate("document.getElementById('gt-ck').checked"):await g.locator('.gt-ok i').click()
        await espera(g,'#gt-em',8000);await g.click('#gt-em')
    await espera(g,'#gt-e')
async def manda(g,m,w=None):
    await g.fill('#ge-m',m)
    if w is not None:await g.fill('#ge-w',w)
    await g.click('#ge-go')
async def cadastro(g,nome,ap,us):
    await espera(g,'#m-full',15000);await g.fill('#m-full',nome);await g.fill('#m-name',ap) if await g.locator('#m-name').count() else None
    await x(g,f"(()=>{{S.prof={{...S.prof,name:'{ap}',full:'{nome}',user:'{us}',genero:'F',nasc:'2000-05-10'}};save('perfil',50);$('modal').classList.remove('on');render();return 1}})()")
async def tudo(b,priv):
    limpa();privac(priv);na=len(codigos('ana@exemplo.com','VERIFY_EMAIL'));print('\n== consulta de e-mail protegida:',priv)
    print('1. pessoa nova')
    a=await celular(b);T('tela de entrada',await vis(a,'#gt-a'));await a.click('#gt-new');T('botão do e-mail aparece',await espera(a,'#gt-em',8000));T('sem concordar, os dois travados',await a.locator('#gt-em').is_disabled() and await a.locator('#gt-go').is_disabled());T('"Não tem Gmail?" sai',not await vis(a,'#gt-gm'))
    await form(a);T('formulário de criar',await txt(a,'#ge-h')=='Crie sua conta' and await vis(a,'#ge-n'))
    await manda(a,'ana@exemplo','segredo123');T('e-mail incompleto',"não parece certo" in await txt(a,'#ge-x'))
    await manda(a,'ana@exemplo.com','curta');T('senha curta','8 caracteres' in await txt(a,'#ge-x'));T('nenhuma conta criada ainda',not conta('ana@exemplo.com'))
    await a.click('#ge-v');T('mostra a senha',await a.get_attribute('#ge-w','type')=='text')
    await manda(a,'ana@exemplo.com','segredo123');T('espera da confirmação',await espera(a,'#gt-v') and 'ana@exemplo.com' in await txt(a,'#gv-p'))
    await a.wait_for_timeout(800);T('um e-mail enviado',len(codigos('ana@exemplo.com','VERIFY_EMAIL'))==na+1);T('reenviar com espera',await a.locator('#gv-re').is_disabled())
    T('sem sair do lugar: app fechado',await x(a,'fbUser')is None and await x(a,'gatePassed')==False);T('campo da senha limpo',await a.input_value('#ge-w')=='')
    uid=conta('ana@exemplo.com')['localId'];T('banco sem nada dela','erro' in doc('backups/'+uid) and 'erro' in doc('members/'+uid))
    r=await a.evaluate("async u=>{const F=window.FBX;try{await F.setDoc(F.doc(F.fs,'backups',u),{data:'x',at:1,v:1});return 'gravou'}catch(e){return e.code}}",uid);T('sem confirmar, o banco recusa o backup',r=='permission-denied',r)
    await a.click('#gv-ok');await a.wait_for_timeout(700);T('Já confirmei sem ter confirmado','ainda não chegou' in await txt(a,'#gv-x'))
    abre('ana@exemplo.com');T('entra sozinho depois do link',await espera(a,'#m-full',12000));T('porta fechada',not await vis(a,'#gate'))
    await cadastro(a,'Ana Exemplo Lima','Ana','ana.lima');await x(a,"(()=>{S.notes={'0':'anotação da Ana'};save('notes',50);uhClaim&&0;return 1})()")
    d=await ate(lambda:(lambda z:z if 'fields' in z else None)(doc('backups/'+uid)),15);T('backup gravado',bool(d))
    m=await ate(lambda:(lambda z:z if 'fields' in z else None)(doc('members/'+uid)),15);T('registro no painel com conta de e-mail',bool(m) and m['fields'].get('conta',{}).get('stringValue')=='email' and m['fields'].get('email',{}).get('stringValue')=='ana@exemplo.com',str(m)[:300])
    T('Configurações: Trocar a senha',await x(a,"!$('ac-pw').hidden&&$('ac-txt').textContent")=='ana@exemplo.com')
    await a.wait_for_timeout(5000)
    print('2. abrir de novo');await inicio(a,True);T('entra direto',not await vis(a,'#gate') and await x(a,'!!clUser()'));T('sem nova confirmação',len(codigos('ana@exemplo.com','VERIFY_EMAIL'))==na)
    print('3. outro celular');c=await celular(b);await form(c,'#gt-have');T('formulário de entrar',await txt(c,'#ge-h')=='Entre com e-mail' and await vis(c,'#ge-fg'))
    await manda(c,'ana@exemplo.com','errada123');await c.wait_for_timeout(900);T('senha errada','não conferem' in await txt(c,'#ge-x'))
    await manda(c,'ninguem@exemplo.com','errada123');await c.wait_for_timeout(900);T('conta que não existe: mesmo aviso','não conferem' in await txt(c,'#ge-x'))
    await c.click('#ge-tr');await manda(c,'ana@exemplo.com','outrasenha9');await c.wait_for_timeout(1200);T('criar com e-mail que já existe','Já existe' in await txt(c,'#ge-x') and await txt(c,'#ge-h')=='Entre com e-mail')
    await manda(c,'ana@exemplo.com','segredo123');await c.wait_for_timeout(5000);T('entrou e recuperou os dados',(await x(c,'S.notes')).get('0')=='anotação da Ana',str(await x(c,'S.notes')))
    print('4. esqueci a senha');d=await celular(b);await form(d,'#gt-have');await d.click('#ge-fg');T('só o e-mail',not await vis(d,'#ge-pc'));await manda(d,'ana@exemplo.com');T('tela do link',await espera(d,'#gt-v') and 'tem conta' in await txt(d,'#gv-p'));await d.wait_for_timeout(500)
    r=novasenha('ana@exemplo.com','novasenha77');T('senha trocada pelo link','erro' not in r,str(r));await d.click('#gv-ok');await manda(d,'ana@exemplo.com','segredo123');await d.wait_for_timeout(900);T('a antiga não entra','não conferem' in await txt(d,'#ge-x'))
    await manda(d,'ana@exemplo.com','novasenha77');await d.wait_for_timeout(5000);T('a nova entra com os dados',(await x(d,'S.notes')).get('0')=='anotação da Ana')
    e=await celular(b);await form(e,'#gt-have');await e.click('#ge-fg');await manda(e,'ninguem@exemplo.com');T('e-mail sem conta: mesma tela',await espera(e,'#gt-v'));await e.wait_for_timeout(400);T('e nenhum e-mail',not codigos('ninguem@exemplo.com','PASSWORD_RESET'))
    print('5. celular antigo depois da troca');EXTRA['rev']=a;await a.evaluate("window.__auth.currentUser.getIdToken(true).catch(e=>e.code)");EXTRA['rev']=None;await a.wait_for_timeout(2500);T('pede para entrar de novo',await vis(a,'#gate'));T('dados continuam no celular',(await x(a,'S.notes')).get('0')=='anotação da Ana');T('primeiro botão é Entrar',await txt(a,'#gt-new')=='Entrar na minha conta')
    await form(a);T('vai direto para entrar',await txt(a,'#ge-h')=='Entre com e-mail');await manda(a,'ana@exemplo.com','novasenha77');await a.wait_for_timeout(4000);T('volta ao app sem perguntas',not await vis(a,'#gate') and not await a.locator('#dn.on,#modal.on').count(),await txt(a,'#m-t'))
    await a.evaluate("localStorage.setItem('cig-em-t','0')");await x(a,"(document.querySelectorAll('.modal.on').forEach(m=>m.classList.remove('on')),show('cfg'),1)");await a.wait_for_timeout(500);n=len(codigos('ana@exemplo.com','PASSWORD_RESET'));await a.click('#ac-pw');await a.wait_for_timeout(300);await a.click('#m-ok');await a.wait_for_timeout(900);T('Trocar a senha manda o link',len(codigos('ana@exemplo.com','PASSWORD_RESET'))==n+1)
    for g in(c,d,e):await g.c.close()
    print('6. confirmou com o app fechado');f=await celular(b);await form(f);await manda(f,'bia@exemplo.com','segredo123');await espera(f,'#gt-v');await f.wait_for_timeout(600);ub=conta('bia@exemplo.com')['localId'];await f.goto('about:blank');abre('bia@exemplo.com');await inicio(f);await f.wait_for_timeout(2500);T('abre e já entra',await espera(f,'#m-full',9000));await cadastro(f,'Bia Exemplo Reis','Bia','bia.reis')
    T('backup aceito (crachá novo)',bool(await ate(lambda:'fields' in doc('backups/'+ub),15)));await f.c.close()
    print('7. fechou sem confirmar');ne=len(codigos('errado@exemplo.com','VERIFY_EMAIL'));g=await celular(b);await form(g);await manda(g,'errado@exemplo.com','segredo123');await espera(g,'#gt-v');await g.wait_for_timeout(600);await inicio(g,True);T('volta para a espera',await espera(g,'#gt-v',9000));T('sem segundo e-mail',len(codigos('errado@exemplo.com','VERIFY_EMAIL'))==ne+1)
    await g.click('#gv-tr');T('volta ao formulário',await espera(g,'#gt-e'));await g.wait_for_timeout(500);T('conta errada apagada',not conta('errado@exemplo.com'));T('e-mail à mão para corrigir',await g.input_value('#ge-m') in('','errado@exemplo.com'))
    await manda(g,'certo@exemplo.com','segredo123');T('outra espera','certo@exemplo.com' in (await txt(g,'#gv-p') if await espera(g,'#gt-v') else ''));await g.wait_for_timeout(500);abre('certo@exemplo.com');T('entra com o certo',await espera(g,'#m-full',12000));await g.c.close()
    print('8. Google');G=lambda s,m:json.dumps({'sub':s,'email':m,'email_verified':True,'name':'Caio Exemplo'})
    h=await celular(b,{'teste-google':G('g1','caio@gmail.com')});await h.click('#gt-new');await h.locator('.gt-ok i').click();await h.click('#gt-go');T('Google entra como antes',await espera(h,'#m-full',12000));uc=conta('caio@gmail.com')['localId'];await cadastro(h,'Caio Exemplo Dias','Caio','caio.dias');await x(h,"(()=>{S.notes={'0':'do Caio'};save('notes',50);return 1})()")
    T('backup do Google',bool(await ate(lambda:'fields' in doc('backups/'+uc),15)));m=await ate(lambda:(lambda z:z if 'fields' in z else None)(doc('members/'+uc)),15);T('registro com conta Google',m['fields']['conta']['stringValue']=='google');T('Trocar a senha não aparece',await x(h,"$('ac-pw').hidden"));await h.wait_for_timeout(4500)
    await x(h,'ctSai()');await h.wait_for_timeout(2500);T('saiu do Google: porta de entrada',await vis(h,'#gt-a'));await h.click('#gt-new');await h.click('#gt-go');await h.wait_for_timeout(1500);await h.click('#gt-go') if await vis(h,'#gate') else 0;await h.wait_for_timeout(4500);T('volta com o Google sem perguntas e com os dados',not await vis(h,'#gate') and not await h.locator('#modal.on,#dn.on').count() and (await x(h,'S.notes')).get('0')=='do Caio',await txt(h,'#m-t'));await x(h,"(()=>{S.notes['1']='depois de voltar';save('notes',50);return 1})()")
    T('e continua gravando',bool(await ate(lambda:doc('backups/'+uc)['fields']['at'].get('integerValue')!=None and int(doc('backups/'+uc)['fields']['at']['integerValue'])>int(time.time()*1000)-8000,14)))
    i=await celular(b);await form(i);await manda(i,'caio@gmail.com','segredo123');await i.wait_for_timeout(1500);T('criar com e-mail que é do Google','Se foi com o Google' in await txt(i,'#ge-x'));T('a conta do Google não ganhou senha',not any(p['providerId']=='password' for p in conta('caio@gmail.com')['providerUserInfo']))
    await i.click('#ge-fg');await manda(i,'caio@gmail.com');await espera(i,'#gt-v');await i.wait_for_timeout(500);novasenha('caio@gmail.com','senhadocaio1');await i.click('#gv-ok');await manda(i,'caio@gmail.com','senhadocaio1');await i.wait_for_timeout(5000);T('Esqueci a senha dá senha à conta do Google, com os mesmos dados',(await x(i,'S.notes')).get('0')=='do Caio' and conta('caio@gmail.com')['localId']==uc);await i.c.close()
    j=await celular(b,{'teste-google':G('g1','caio@gmail.com')});await j.click('#gt-have');await j.locator('.gt-ok i').click();await j.click('#gt-go');await j.wait_for_timeout(2500);T('sem o crachá, pede mais um toque','toque de novo' in await txt(j,'#gt-msg'));await j.click('#gt-go');await j.wait_for_timeout(5000);T('e o Google continua entrando na mesma conta',(await x(j,'S.notes')).get('0')=='do Caio' and conta('caio@gmail.com')['localId']==uc,str(await x(j,'fbUser&&fbUser.uid'))+' '+await txt(j,'#gt-msg'));await j.c.close();await h.c.close()
    k=await celular(b,{'teste-google':G('g9','ana@exemplo.com')});await k.click('#gt-have');await k.locator('.gt-ok i').click();await k.click('#gt-go');await k.wait_for_timeout(1500);await k.click('#gt-go') if await vis(k,'#gate') else 0;await k.wait_for_timeout(3500);r=await txt(k,'#gt-msg') if await vis(k,'#gate') else 'entrou';T('Google com e-mail que tem senha: avisa ou entra na mesma conta',('conta com senha' in r) or (r=='entrou' and await x(k,'fbUser.uid')==uid),r);await k.c.close()
    print('9. pendente que prefere o Google');l=await celular(b,{'teste-google':G('g5','duda@gmail.com')});await form(l);await manda(l,'duda@gmail.com','segredo123');await espera(l,'#gt-v');await l.wait_for_timeout(500);await l.click('#gv-tr');await espera(l,'#gt-e');await l.wait_for_timeout(400);await l.click('#ge-bk');await l.click('#gt-go');T('entra com o Google',await espera(l,'#m-full',12000));await l.c.close()
    print('10. duas pessoas no mesmo celular');await x(a,'ctSai()');await a.wait_for_timeout(1500);T('saiu',await vis(a,'#gt-a'));await a.click('#gt-have');await a.wait_for_timeout(300);await a.click('#gt-em');T('Usar outra conta abre Criar',await txt(a,'#ge-h')=='Crie sua conta');await a.click('#ge-tr');await manda(a,'certo@exemplo.com','segredo123');T('pergunta de quem são os dados',await espera(a,'#dn.on',9000));await a.c.close()
    print('11. líder');n=await celular(b);await form(n);await manda(n,'lider@exemplo.com','segredo123');await espera(n,'#gt-v');await n.wait_for_timeout(500);abre('lider@exemplo.com');await espera(n,'#m-full',12000)
    r=await n.evaluate("async()=>{const F=window.FBX;try{await F.getDocs(F.collection(F.fs,'members'));return 'leu'}catch(e){return e.code}}");T('conta com senha não abre o painel, nem com o e-mail do líder',r=='permission-denied',r);await n.c.close()
    print('12. e-mail desligado no console');EXTRA['desl']=True;o=await celular(b);await o.click('#gt-new');await o.wait_for_timeout(1500);T('sem botão do e-mail, com o "Não tem Gmail?"',not await vis(o,'#gt-em') and await vis(o,'#gt-gm'));await o.c.close();EXTRA['desl']=False
async def main():
    sv=subprocess.Popen([sys.executable,AQ+'/../offline/srv.py',R,os.path.relpath('/tmp/fbx',AQ+'/../offline')],stderr=subprocess.DEVNULL)
    time.sleep(1)
    try:
        async with async_playwright() as pw:
            b=await pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--disable-features=LocalNetworkAccessChecks,LocalNetworkAccessChecksWebSockets','--ignore-certificate-errors','--no-proxy-server','--host-resolver-rules=MAP www.gstatic.com 127.0.0.1:8443,MAP fonts.googleapis.com 127.0.0.1:8443,MAP fonts.gstatic.com 127.0.0.1:8443'])
            for v in([True,False] if len(sys.argv)<2 else [sys.argv[1]=='1']):await tudo(b,v)
            await b.close()
    finally:sv.kill()
    print(f'\n{ok} certas, {ruim} falhas')
if __name__=='__main__':asyncio.run(main())
