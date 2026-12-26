from tela import *
import re,sys
OK=0;RU=[]
def conf(n,v,x=''):
    global OK
    print(('ok  ' if v else 'FALHA ')+n,x if not v else '',flush=True)
    if v:OK+=1
    else:RU.append(n)
async def abre(b,lider,when,tema='light',bd=None,**k):
    c=await b.new_context(viewport={'width':k.get('w',390),'height':k.get('h',844)},device_scale_factor=2,is_mobile=True,has_touch=True,locale='pt-BR',timezone_id='America/Sao_Paulo',ignore_https_errors=True,color_scheme=tema)
    g=await c.new_page();g.er=[];g.on('pageerror',lambda e:g.er.append(str(e)[:200]))
    src=open(R+'/index.html',encoding='utf-8').read();src=src.replace('\nboot();\n','\nwindow.__x=c=>eval(c);boot();\n');src,n=re.subn(r"ADMIN_EMAIL='[^']*'","ADMIN_EMAIL='lider@exemplo.com'",src);assert n==1
    async def rt(r):
        if r.request.resource_type=='document' and r.request.url.split('?')[0].split('#')[0]==U:await r.fulfill(body=src,content_type='text/html; charset=utf-8')
        elif 'version.json' in r.request.url:await r.abort()
        else:await r.continue_()
    await g.route('**/connect-in-god/**',rt);await g.clock.install(time=when)
    s={**S,'cartas':[]}
    await g.add_init_script("if(!localStorage.getItem('cig-v1')){localStorage.setItem('cig-v1',%s);localStorage.setItem('cig-acc','{\"e\":\"x@exemplo.com\",\"at\":1}');%s%sfor(const k of ['cig-cloud','cig-cons','cig-tour','cig-tour27','cig-ou-sil','cig-msg-2027-03-17','cig-msg-2027-03-18','cig-msg-2027-04-02'])localStorage.setItem(k,'1')}"%(json.dumps(json.dumps(s)),"localStorage.setItem('quem','lider');" if lider else '',"localStorage.setItem('bd',%s);"%json.dumps(json.dumps(bd)) if bd else ''))
    await g.goto(U);await g.wait_for_timeout(1200);await g.mouse.click(190,300);await g.wait_for_timeout(6500);await limpa(g);return g
bdd=lambda g:g.evaluate("JSON.parse(localStorage.getItem('bd')||'{}')")
txt=lambda g,q:g.evaluate("q=>{const e=document.querySelector(q);return e?e.innerText:null}",q)
async def main():
    p=srv()
    try:
        async with async_playwright() as pw:
            b=await pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=ARGS)
            g=await abre(b,True,AGORA);await x(g,"show('adm')");await g.wait_for_timeout(1500)
            conf('botão no painel',await g.evaluate("!document.getElementById('ad-av').hidden"));await g.evaluate('scrollTo(0,0)');await foto(g,'av1')
            await g.tap('#ad-av');await g.wait_for_timeout(700);conf('abre a tela',await x(g,'curV')=='adav');conf('lista vazia',"Nenhum aviso" in await txt(g,'#mu-l'))
            conf('enviar travado',await g.evaluate("document.getElementById('mu-go').disabled"))
            await g.fill('#mu-t','Vigília de oração <b>sexta</b>');await g.fill('#mu-p','Começa às 22h, na sede.\nTragam Bíblia e caderno.\n\nInscrição: https://exemplo.com/vigilia?a=1&b=2.')
            conf('prévia escapa e tem link',await g.evaluate("(()=>{const v=document.getElementById('mu-vx'),a=v.querySelector('a');return v.querySelector('h3').textContent.includes('<b>')&&a.getAttribute('href')==='https://exemplo.com/vigilia?a=1&b=2'&&!v.querySelector('b')})()"))
            await g.fill('#mu-t','Vigília de oração na sexta');await g.evaluate('scrollTo(0,0)');await foto(g,'av2');await g.evaluate('scrollTo(0,9999)');await foto(g,'av2b')
            # regra não colada
            await g.evaluate("localStorage.setItem('negar','mural')");await g.tap('#mu-go');await g.wait_for_timeout(500);await foto(g,'av3');conf('pergunta antes',await txt(g,'#m-t')=='Enviar para todos?');await g.tap('#m-ok');await g.wait_for_timeout(900)
            conf('sem as regras avisa e guarda o texto','regras novas' in await txt(g,'#toast') and (await g.input_value('#mu-t')).startswith('Vig'))
            await g.evaluate("localStorage.removeItem('negar')")
            # rede lenta: desiste, chega depois; repetir não duplica
            await g.evaluate("localStorage.setItem('lento','1')");await g.tap('#mu-go');await g.wait_for_timeout(300);await g.tap('#m-ok');await g.wait_for_timeout(13000);conf('rede lenta avisa','confirmar o envio' in await txt(g,'#toast'));await g.wait_for_timeout(3000);await g.evaluate("localStorage.removeItem('lento')")
            conf('chegou atrasado',len((await bdd(g)).get('mural/avisos',{}).get('L',[]))==1)
            await g.tap('#mu-go');await g.wait_for_timeout(300);await g.tap('#m-ok');await g.wait_for_timeout(1200);D1=(await bdd(g))['mural/avisos'];conf('repetir não duplica',len(D1['L'])==1,D1);conf('campos limpos',await g.input_value('#mu-t')=='' and 'enviado' in await txt(g,'#toast'));conf('sininho do líder não conta o dele',await x(g,'muNovos().length')==0)
            await g.evaluate("document.getElementById('mu-lh').scrollIntoView()");await foto(g,'av4')
            # corrigir
            await g.fill('#mu-t','Rascunho guardado');await g.tap('[data-mue]');await g.wait_for_timeout(600);conf('corrigir traz o texto',await g.input_value('#mu-t')=='Vigília de oração na sexta');await g.fill('#mu-t','Vigília de oração no sábado');await g.tap('#mu-go');await g.wait_for_timeout(300);await g.tap('#m-ok');await g.wait_for_timeout(1000)
            D2=(await bdd(g))['mural/avisos'];conf('correção mantém id e data',D2['L'][0]['id']==D1['L'][0]['id'] and D2['L'][0]['at']==D1['L'][0]['at'] and D2['L'][0]['t'].endswith('sábado'));conf('rascunho volta',await g.input_value('#mu-t')=='Rascunho guardado')
            # outro aparelho enviou no meio: não some
            await g.evaluate("(()=>{const d=JSON.parse(localStorage.getItem('bd'));d['mural/avisos'].L.push({id:'mX',t:'De outro aparelho',p:'',at:Date.now()});localStorage.setItem('bd',JSON.stringify(d))})()")
            await g.fill('#mu-t','Segundo aviso');await g.tap('#mu-go');await g.wait_for_timeout(300);await g.tap('#m-ok');await g.wait_for_timeout(1000);conf('não apaga o do outro aparelho',len((await bdd(g))['mural/avisos']['L'])==3)
            await g.tap('[data-mud]');await g.wait_for_timeout(300);await g.tap('#m-ok');await g.wait_for_timeout(900);D3=(await bdd(g))['mural/avisos'];conf('excluir',len(D3['L'])==2)
            conf('sem erro (líder)',not g.er,g.er);await g.context.close()
            # pessoa
            BD={'mural/avisos':D3};n=len(D3['L'])
            g=await abre(b,False,AGORA+D.timedelta(minutes=5),bd=BD);await g.wait_for_timeout(500)
            conf('uma leitura do mural na abertura',await g.evaluate("window.__lei.filter(p=>p.startsWith('mural')).length")==1);conf('sininho conta',await txt(g,'#nv-b')==str(n),await txt(g,'#nv-b'))
            await g.evaluate('scrollTo(0,0)');await foto(g,'av5');await g.tap('#nv');await g.wait_for_timeout(700);conf('abre em Avisos',await x(g,'nvTab')=='av');await foto(g,'av6');conf('texto com quebra de linha',await g.evaluate("getComputedStyle(document.querySelector('.mu-i p')).whiteSpace")=='pre-line')
            conf('contador zera',await g.evaluate("document.getElementById('nv-b').hidden"))
            conf('pessoa não tem a tela do painel','conta Google autorizada' in ((await x(g,"show('adav')")) or '') or 'autorizada' in await txt(g,'#mu-l'))
            await g.evaluate("(()=>{const d=JSON.parse(localStorage.getItem('bd'));d['mural/avisos'].L.push({id:'m9',t:'Chegou agora',p:'',at:Date.now()+6e5});localStorage.setItem('bd',JSON.stringify(d))})()");await x(g,"show('hoje')");await g.clock.run_for(601000);await g.wait_for_timeout(500);conf('chega com o app aberto',await x(g,'muNovos().length')==1);conf('sem erro (pessoa)',not g.er,g.er);await g.context.close()
            # 11 dias depois some; sem regra, nada quebra
            g=await abre(b,False,AGORA+D.timedelta(days=11),bd=BD);conf('some depois de 10 dias',await x(g,'muAr().length')==0);await g.context.close()
            g=await abre(b,False,AGORA,bd=BD);await g.evaluate("localStorage.setItem('negar','mural');localStorage.removeItem('cig-mural')");await g.reload();await g.wait_for_timeout(1200);await g.mouse.click(190,300);await g.wait_for_timeout(5000);conf('sem as regras, o app segue normal',await x(g,'muAr().length')==0 and not g.er,g.er);await g.context.close()
            # escuro e estreito
            g=await abre(b,True,AGORA,tema='dark',bd=BD,w=320,h=568);await x(g,"show('adm')");await foto(g,'av7');await x(g,"show('adav')");await g.wait_for_timeout(500);await g.fill('#mu-t','Retiro');await g.fill('#mu-p','kkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkk https://exemplo.com/umenderecomuitolongosemquebra/aaaaaaaaaaaaaaaaaaaaaaaaaaa');await foto(g,'av8');conf('nada sai da tela em 320',await g.evaluate("document.documentElement.scrollWidth<=320&&[...document.querySelectorAll('#v-adav *')].every(e=>e.getBoundingClientRect().right<=321)"));await x(g,"nvTab='av';show('nov')");await foto(g,'av9')
            await b.close()
    finally:p.kill()
    print(OK,'certas',RU)
asyncio.run(main())
