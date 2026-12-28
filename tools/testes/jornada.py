"""Jornada do Connect Play (27/12/2026; avatar em 3D desde 28/12/2026): arenas, avatar, loja e recompensas dentro do app, com o progresso de verdade e com o exemplo (Ver tudo liberado).
Servidor na porta 8131 e fontes em /tmp/ft, como em jogos.py. Fotos em /tmp/tj."""
import os
_=os.path.join(os.path.dirname(os.path.abspath(__file__)),'jogos.py');exec(open(_,encoding='utf-8').read().split('async def main')[0])
X=lambda p,e:p.evaluate("e=>__x(e)",e);V=lambda f,s:f.evaluate("s=>{const e=document.querySelector(s);return e?e.innerText.replace(/\\u00a0/g,' '):null}",s);JR=lambda f,k='jor':f.evaluate("k=>(JSON.parse(localStorage.getItem('cig-jogos'))||{})[k]",k)
async def quadro(p):
    for _ in range(80):
        f=next((f for f in p.frames if '/jogos/jornada' in f.url),None)
        if f and not await p.inner_text('#jg-w') and await f.evaluate("typeof volta==='function'&&(avatar.ok===1||!!document.getElementById('ai').naturalWidth)"):return f
        await p.wait_for_timeout(100)
async def pronto(f):
    for _ in range(150):
        if await f.evaluate('avatar.ok===1'):return True
        await f.page.wait_for_timeout(100)
    return False
async def abrej(p,tela=True):
    if tela:await X(p,"show('mais')");await p.tap('#cpl-b')
    await p.tap('[data-jogo="jornada"]');return await quadro(p)
CAB="()=>{const o=[];document.querySelectorAll('.top *,.bx *,.ro button,.ch *,.ab button[aria-selected=true]').forEach(e=>{const r=e.getBoundingClientRect();if(r.width&&(r.left<-1||r.right>innerWidth+1))o.push(e.className+' '+e.id+' '+Math.round(r.left)+'-'+Math.round(r.right))});return o}"
aberta=lambda p:p.evaluate("document.getElementById('jg-sh').classList.contains('on')")
PTS=lambda n:{'qse':{'des':['noe'],'best':dict(zip(('pat','egi','rei','fe','jes','igr'),[500]*(n//500)+([n%500] if n%500 else []))),'n':1,'r':None}}
async def main():
    async with async_playwright() as pw:
        b=await pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
        # quem não é administrador: nada abre e nada é baixado
        c,p=await abre(b,False);await X(p,"jgAbre('jornada')");await X(p,"show('mais')");await p.tap('#cpl-b');await p.wait_for_timeout(300)
        C('comum: não abre',not await aberta(p));C('comum: nada baixado',not any('jornada' in u for u in p.ped),[u for u in p.ped if 'jornada' in u]);await c.close()
        for w,h,t,mv in((390,844,'light','no-preference'),(320,568,'dark','reduce'),(1024,768,'light','reduce')):
            c,p=await abre(b,True,w,h,t,guarda=PTS(800),mov=mv);await X(p,"show('mais')");await p.tap('#cpl-b');await p.wait_for_timeout(500);x=await V(p,'.cp-j.jo');C(f'{w} cartão','Tendas de Abraão, nível 3' in x and '3 recompensas' in x,x);await p.evaluate("document.querySelector('.cp-j.jo').scrollIntoView({block:'center'})");await foto(p,f'jor-cartao-{w}')
            f=await abrej(p,False);C(f'{w} abre',bool(f));C(f'{w} avatar em 3D',await pronto(f) and await f.evaluate("!!document.querySelector('#ap canvas')"));await p.wait_for_timeout(900);C(f'{w} nada fora da tela',not await f.evaluate(CAB),await f.evaluate(CAB));await foto(p,f'jor-mapa-{w}')
            C(f'{w} nível de verdade',await f.evaluate('nv')==3 and 'Faltam 550 pontos para o nível 4' in await V(f,'#bj'),await V(f,'#bj'));C(f'{w} sem botões de teste',not await f.is_visible('#bs') and not await f.is_visible('#bd') and await f.evaluate("document.getElementById('mg').hidden"))
            C(f'{w} X do app livre',await f.evaluate("()=>[...document.querySelectorAll('.top>*,.bo>*')].every(e=>{const r=e.getBoundingClientRect();return r.right<=innerWidth-58||r.top>=52||e.classList.contains('bo')})"))
            # recompensas: 1 e 2 moedas, 3 camisa; a 4 ainda não
            for n in(1,2):await f.evaluate("n=>document.querySelector(`[data-r='${n}']`).click()",n);await p.wait_for_timeout(100)
            await f.evaluate("document.querySelector(\"[data-r='4']\").click()");s=await JR(f);C(f'{w} moedas',s['moedas']==180 and s['rec']==[1,2],s);await f.evaluate("document.getElementById('p1').click()");C(f'{w} nível 4 fechado','Libera no nível 4' in await V(f,'#ts'))
            await f.evaluate("document.querySelector(\"[data-r='3']\").click()");await p.wait_for_timeout(700);C(f'{w} prêmio',await f.is_visible('#pr') and 'João 3:16' in await V(f,'#ph'));await foto(p,f'jor-premio-{w}');await f.tap('#p2');await p.wait_for_timeout(1200);s=await JR(f);C(f'{w} vestiu',s['av']['L'][0]['cima']=='cm_joao' and s['tem']==['cm_joao'],s)
            await p.wait_for_timeout(900);await f.tap('#be');await p.wait_for_timeout(500);C(f'{w} criador cabe',not await f.evaluate(CAB),await f.evaluate(CAB));await foto(p,f'jor-criador-{w}')
            # experimenta blazer (130) e boné (60): faltam 10. Tira os dois, compra a camisa de abacaxis (70) e salva
            await f.evaluate("aba='sobre';painel()");await f.tap('[data-id=bl_marinho]');await f.evaluate("aba='chap';painel()");await f.tap('[data-id=bn_connect]');await p.wait_for_timeout(400);C(f'{w} faltam moedas',await f.is_disabled('#cs') and '10' in await V(f,'#cs'),await V(f,'#cs'));await foto(p,f'jor-faltam-{w}');await f.tap('#ct');C(f'{w} Tirar',await V(f,'#cs')=='Salvar avatar',await V(f,'#cs'))
            await f.evaluate("aba='cima';painel()");await f.tap('[data-id=bt_abacaxi]');C(f'{w} comprar','70' in await V(f,'#cs') and not await f.is_disabled('#cs'),await V(f,'#cs'));await f.tap('#cs');s=await JR(f);C(f'{w} comprou',s['moedas']==110 and 'bt_abacaxi' in s['tem'],s);await f.tap('#cs');await p.wait_for_timeout(500);s=await JR(f);C(f'{w} salvou',s['salvo'] and s['av']['L'][0]['cima']=='bt_abacaxi' and not await f.is_visible('#cr'),s)
            # figura do cartão e rosto guardados no aparelho, dentro do tamanho esperado
            C(f'{w} figura guardada',await f.evaluate("['fig','ro'].every(k=>{const v=localStorage.getItem('cig-jog-'+k)||'';return v.startsWith('data:image/png')&&v.length<160000})"))
            # X do app: primeiro o criador, depois a Jornada
            await p.wait_for_timeout(800);await f.tap('#be');await p.wait_for_timeout(200);await p.tap('#jg-x');C(f'{w} X fecha só o criador',await aberta(p) and not await f.is_visible('#cr'));await f.tap('#ba');await p.wait_for_timeout(500);await foto(p,f'jor-arenas-{w}');await p.tap('#jg-x');C(f'{w} X fecha as arenas',await aberta(p) and not await f.is_visible('#fa'));await p.tap('#jg-x');C(f'{w} X fecha tudo',not await aberta(p));await p.wait_for_timeout(300);x=await V(p,'.cp-j.jo');C(f'{w} cartão em dia','Tudo recebido' in x and await p.evaluate("document.querySelector('.cp-j.jo .cp-a img').src.startsWith('data:image/png')"),x);await foto(p,f'jor-cartao2-{w}');C(f'{w} sem erro',not p.erros,p.erros);await c.close()
        # subiu de nível desde a última vez: pula até a pedra nova e mostra a arena
        g=PTS(3000);g['jor']={'vn':4,'rec':[1,2,3,4],'moedas':10,'gemas':2,'tem':['cm_joao'],'salvo':True};c,p=await abre(b,True,guarda=g);f=await abrej(p);C('começa na pedra antiga',await f.evaluate('nv') in(4,5));await p.wait_for_timeout(4500);C('chega ao nível 6',await f.evaluate('nv')==6 and await f.is_visible('#no') and 'Travessia do mar' in await V(f,'#noh'),await f.evaluate('nv'));await foto(p,'jor-arena2');await p.tap('#jg-x');C('X fecha a chegada',await aberta(p) and not await f.is_visible('#no'));s=await JR(f);C('guarda onde parou',s['vn']==6);await f.evaluate("document.querySelector(\"[data-r='5']\").click()");await p.wait_for_timeout(2300);await foto(p,'jor-bau');s=await JR(f);C('baú',s['moedas']==210 and s['gemas']==5 and '200' in await V(f,'#pl_'),s);await f.tap('#p1');await f.tap('#bj');await p.wait_for_timeout(300);C('Jogar volta aos jogos',not await aberta(p) and await p.evaluate("__x('curV')")=='play');C('sem erro',not p.erros,p.erros);await c.close()
        # exemplo com tudo liberado: não mexe no progresso
        g=PTS(800);g['cp']={'ex':1};c,p=await abre(b,True,guarda=g);f=await abrej(p);C('exemplo: nível 7 e botões',await f.evaluate('nv')==7 and await f.is_visible('#bs') and not await f.is_visible('#bj'));await f.tap('#bs');await p.wait_for_timeout(2200);C('exemplo sobe',await f.evaluate('nv')==8);await f.evaluate("document.querySelector('#mt').click()");s=await JR(f,'jorx');C('exemplo à parte',s['moedas']==500 and s['nv']==8 and await JR(f) is None,s);await foto(p,'jor-exemplo');await p.tap('#jg-x');C('cartão do exemplo','nível 8' in await V(p,'.cp-j.jo'));await p.tap('[data-cpex]');await p.wait_for_timeout(200);C('volta ao de verdade','nível 3' in await V(p,'.cp-j.jo'),await V(p,'.cp-j.jo'));C('sem erro',not p.erros,p.erros);await c.close()
        # fim de partida com nível novo leva à Jornada
        c,p=await abre(b,True,guarda={'qse':{'des':['noe','sara','lia','jose','raquel'],'best':{},'n':0,'r':None}});await X(p,"show('mais')");await p.tap('#cpl-b');await p.tap('[data-jogo="quem-sou-eu"]');f=await jogo(p);await f.evaluate("inicio()");await f.tap('#t-i [data-m=d]');await f.tap('#t-i [data-t="pat"]')
        for i in range(5):
            R=(await ST(f))['r'];nome=await f.evaluate("k=>P[k].n",R['L'][i]);await f.locator(f'#j-o button[data-n="{nome}"]').tap();await p.wait_for_timeout(100);await f.tap('[data-pr]');await p.wait_for_timeout(100)
        x=await V(f,'#t-f');C('convite no fim da partida','Receber a recompensa na Jornada' in x,x[:300]);await f.tap('[data-ab=jor]');f=await quadro(p);C('abriu a Jornada',bool(f) and await f.evaluate('nv')==2);await p.tap('#jg-x');C('fecha no Connect Play',not await aberta(p) and await p.evaluate("__x('curV')")=='play');C('sem erro',not p.erros,p.erros);await c.close()
        # avatar antigo, em 2D (até 27/12/2026): vira as peças parecidas do guarda-roupa novo, sem perder o que a pessoa já tinha
        V2={'sx':1,'pele':'#8a5736','L':[{'cab':'curto','cabc':'#2c1b14','cima':{'id':'camiseta','c':'#ffffff','e':'peixe'},'baixo':{'id':'bermuda','c':'#c0a070'},'pe':{'id':'bota','c':'#5a3a20'}},{'cab':'cachos','cabc':'#4f311f','int':{'id':'macacao','c':'#3a5a8a'},'cima':{'id':'regata','c':'#ff0000'},'baixo':{'id':'saia','c':'#ff0000'},'pe':{'id':'sandalia','c':'#8a5a30'},'oculos':1,'brinco':1,'topo':{'id':'laco','c':'#ff0000'}}]}
        c,p=await abre(b,True,guarda={'qse':PTS(800)['qse'],'jor':{'vn':3,'moedas':40,'gemas':1,'tem':['e_joao316','macacao','moletom','e_peixe'],'rec':[1,2,3],'av':V2,'salvo':True}});await p.evaluate("localStorage.setItem('cig-jog-av','data:image/png;base64,AAAA')");f=await abrej(p);await pronto(f);l=await f.evaluate('look(st.av)');C('migração: visual',l['cab']=='c_cacheado' and l['int']=='jd_jeans' and l['cima']=='rg_branca' and l['pe']=='sa_couro' and l['ocu']=='oc_preto' and l['chap']=='lc_vermelho' and l['bri']=='bi_argola' and l['pele']=='#8a5736',l)
        C('migração: peças',await f.evaluate("JSON.stringify(st.tem)")=='["cm_joao","jd_jeans","mo_cinza","cm_peixe"]',await f.evaluate('st.tem'));C('migração: figura antiga apagada',await f.evaluate("localStorage.getItem('cig-jog-av')") is None);await foto(p,'jor-migra');C('migração sem erro',not p.erros,p.erros);await c.close()
        # sem internet para as peças: o mapa funciona, o app avisa e o criador não abre pela metade
        c,p=await abre(b,True,guarda=PTS(800));await p.route('**/jogos/avatar/*.bin*',lambda r:r.abort());f=await abrej(p);await p.wait_for_timeout(1500);C('sem peças: avisa','não carregou' in await V(f,'#ts'),await V(f,'#ts'));C('sem peças: figura parada',await f.evaluate("!document.getElementById('ai').hidden&&document.getElementById('ai').naturalWidth>0"));await p.unroute('**/jogos/avatar/*.bin*');await f.tap('#be');await p.wait_for_timeout(1500);C('sem peças: volta quando a rede volta',await f.is_visible('#cr') and await f.evaluate('!!bon.es'));await c.close()
        # celular sem WebGL: as peças são escolhidas pelas miniaturas
        c,p=await abre(b,True,guarda=PTS(800),script="HTMLCanvasElement.prototype.getContext=(g=>function(t,...a){return /webgl/.test(t)?null:g.call(this,t,...a)})(HTMLCanvasElement.prototype.getContext)");f=await abrej(p);await p.wait_for_timeout(1200);await f.tap('#be');await p.wait_for_timeout(700);C('sem 3D: explica','não mostra o avatar em 3D' in await V(f,'#pv'),await V(f,'#pv'));await foto(p,'jor-sem3d');await f.evaluate("aba='cima';painel()");await f.tap('[data-id=cm_preta]');await f.tap('#cs');s=await JR(f);C('sem 3D: salva',s['av']['L'][0]['cima']=='cm_preta');await c.close()
        # dado estragado, sem conexão com as peças e voltar do Android
        for g in({'jor':7},{'jor':{'av':{'L':[5],'sx':9,'pele':'javascript:'},'tem':'x','rec':[1,1,99,'a'],'moedas':-5,'gemas':'9','vn':80}},{'jor':{'av':{'L':[{'cima':{'id':'<img>','c':'red'},'topo':{'id':'laco','c':'#ffffff'},'cab':'liso'}]}}}):
            c,p=await abre(b,True,guarda=g,ua='Mozilla/5.0 (Linux; Android 14; Pixel 8) AppleWebKit/537.36 Chrome/126.0 Mobile Safari/537.36');f=await abrej(p);C('estragado: abre',bool(f) and not p.erros,p.erros);await f.tap('#be');await p.go_back();await p.wait_for_timeout(300);C('voltar fecha o criador',await aberta(p) and not await f.is_visible('#cr'));await p.go_back();await p.wait_for_timeout(300);C('voltar fecha a Jornada',not await aberta(p));await c.close()
        await b.close()
    print(ok,'conferências',fal,'falhas')
asyncio.run(main());sys.exit(bool(fal))
