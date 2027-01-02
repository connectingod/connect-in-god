"""Versículo embaralhado, terceiro jogo do Connect Play (2/1/2027): partidas inteiras em cada modo de cada tema, peças, erros, palavras a mais, pontos no zero, continuar, lista do tema, prêmios e a soma com os outros jogos.
Servidor na porta 8131 e fontes em /tmp/ft, como em jogos.py. Fotos em /tmp/tj."""
import os
_=os.path.join(os.path.dirname(os.path.abspath(__file__)),'jogos.py');exec(open(_,encoding='utf-8').read().split('async def main')[0])
TM=('com','pat','jac','egi','jui','rei','div','ter','pro','fe','jes','doz','igr','via');VL={'f':60,'m':80,'d':100};G=lambda p:p.evaluate("JSON.parse(localStorage.getItem('cig-jogos'))");X=lambda p,e:p.evaluate("e=>__x(e)",e)
CORTV="""()=>{const o=[];document.querySelectorAll('.t.on button:not(.us),.t.on p:not(.so),.t.on h1,.t.on h2,.t.on b,.t.on small,.t.on .ev,.t.on q').forEach(e=>{const r=e.getBoundingClientRect();if(r.width&&(r.left<-1||r.right>innerWidth+1||e.scrollWidth>e.clientWidth+1&&getComputedStyle(e).display!=='inline'))o.push((e.className||e.tagName)+' '+e.innerText.slice(0,30)+' '+Math.round(r.left)+'-'+Math.round(r.right))});return o.slice(0,4)}"""
# peça certa da vez, uma errada que é do versículo e uma que não é
CERTA="(()=>{const p=pecas(R.t,R.L[R.i],R.m);return R.b.findIndex((x,i)=>typeof x==='number'&&!R.u.includes(i)&&!R.x.includes(i)&&chave(p[x])===chave(p[R.f]))})()"
ERRADA="(()=>{const p=pecas(R.t,R.L[R.i],R.m);return R.b.findIndex((x,i)=>typeof x==='number'&&!R.u.includes(i)&&!R.x.includes(i)&&chave(p[x])!==chave(p[R.f]))})()"
FALSA="R.b.findIndex((x,i)=>typeof x!=='number'&&!R.x.includes(i))"
async def abrejogo(p):
    p.a=await area(p);await entra(p,p.a,'versiculo-embaralhado');return await jogo(p)
async def toca(f,i):await f.tap(f'[data-p="{i}"]')
async def monta(f,dedo=False):
    """monta o versículo da vez sem erro"""
    if not await f.evaluate("R.li"):await f.tap('[data-emb]')
    while not await f.evaluate("R.ok"):
        i=await f.evaluate(CERTA)
        if dedo:await toca(f,i)
        else:await f.evaluate("i=>toca(i)",i)
async def partida(f,t,m):
    await f.evaluate("inicio()");await f.tap(f'#t-i [data-m={m}]');await f.tap(f'#t-i [data-t="{t}"]')
async def main():
    async with async_playwright() as pw:
        b=await pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--autoplay-policy=no-user-gesture-required'])
        c,p=await abre(b,False);await X(p,"jgAbre('versiculo-embaralhado')");C('comum: não abre',not await p.evaluate("document.getElementById('jg-sh').classList.contains('on')") and not any('versiculo-emb' in u or 'comum.js' in u for u in p.ped));await c.close()
        for w,h,t in((390,844,'light'),(320,568,'dark')):
            c,p=await abre(b,True,w,h,t,guarda={'qse':{'des':['noe'],'best':{'pat':300},'n':1,'r':None},'cp':{'rk':1}},mov='reduce');a=await area(p);C(f'{w} cartão','336 versículos para montar' in await a.inner_text('[data-jogo="versiculo-embaralhado"]'));p.a=a;await entra(p,a,'versiculo-embaralhado');f=await jogo(p);C(f'{w} abre',bool(f) and not await p.inner_text('#jg-w'));C(f'{w} início cabe',not await f.evaluate(CORTV),await f.evaluate(CORTV));await foto(p,f'ver-ini-{w}')
            z=await f.evaluate("""()=>{const o=[];for(const t in T)for(const e of T[t].E)for(const m in MOD){const p=pecas(t,e[0],m),n=p.length,id=t+e[0]+m;if(p.join(' ')!==e[2])o.push('texto '+id);if(m==='f'?n<3||n>5:m==='m'?n<6||n>11:n<6||n>16)o.push('quantas '+id+n);if(m==='d'){const x=falsas(t,e[0]),W=new Set(e[2].split(' ').map(chave));if(new Set(x).size!==3||x.some(y=>W.has(chave(y))))o.push('a mais '+id+x)}}return o.slice(0,5)}""");C(f'{w} peças de todos os versículos',not z,z);sobra=0
            for tm in TM:
                for md in 'fmd':
                    s=f'{w} {tm} {md}';await partida(f,tm,md);C(s+' modo',await V(f,'#j-v')==f'{VL[md]} pts')
                    for i in range(5):
                        e=await f.evaluate("ver(R.t,R.L[R.i])")
                        if md=='f':C(f'{s} {i} lê antes',e[2]==await V(f,'#j-q') and await f.evaluate("!document.querySelector('.pc:not(.arte .pc)')||!document.querySelector('#j-b .pc')"));await f.tap('[data-emb]')
                        C(f'{s} {i} quem fala',await V(f,'#j-c')==e[3]);C(f'{s} {i} referência',bool(await V(f,'#j-r'))==(md!='d'));C(f'{s} {i} fora de ordem',await f.evaluate("(()=>{const p=pecas(R.t,R.L[R.i],R.m),x=R.b.map(y=>typeof y==='number'?chave(p[y]):'#');return x.join()!==p.map(chave).join()})()"));C(f'{s} {i} cabe',not await f.evaluate(CORTV),await f.evaluate(CORTV))
                        y=await f.evaluate("[$('j-b').getBoundingClientRect().bottom-innerHeight,$('j-a').getBoundingClientRect().height]");sobra=max(sobra,y[0]);C(f'{s} {i} papel à vista',y[1]>=100,y)
                        await monta(f,i==0 and tm in('com','rei'));C(f'{s} {i} montado',await V(f,'#j-q')==e[2] and await V(f,'#j-r')!='' and f'+{VL[md]} pontos' in await V(f,'#j-m'),await V(f,'#j-m'));C(f'{s} {i} fim cabe',not await f.evaluate(CORTV) and await f.evaluate("$('j-b').getBoundingClientRect().bottom<=innerHeight+1"),await f.evaluate(CORTV))
                        if tm=='via' and i==4 and w==390:await foto(p,'ver-ok-'+md)
                        await f.tap('[data-prox]')
                    await p.wait_for_timeout(40);C(s+' total',await V(f,'#f-n')==str(VL[md]*5) and len(await f.query_selector_all('#t-f .lf li'))==5);C(s+' resultado cabe',not await f.evaluate(CORTV),await f.evaluate(CORTV))
            C(f'{w} a mesa cabe na tela',sobra<=1,sobra);g=await G(p);q=g['ver'];C(f'{w} recordes',all(q['best'][k]==500 and q['bd'][k]=='d' for k in TM),q['best']);C(f'{w} não mexe nos outros',g['qse']['best']=={'pat':300} and g['cp']['rk']==1 and g['cp']['par']['p'].get('ver-pat')==500)
            await f.evaluate("inicio()");await f.tap('[data-l=via]');vi=await f.evaluate("T.via.E.filter(e=>!tem('via',e[0])).map(e=>e[2])");tx=await V(f,'#t-l');C(f'{w} lista esconde os que faltam',all(x not in tx for x in vi) and tx.count('Ainda não montado')==len(vi) and len(await f.query_selector_all('#t-l li'))==28);C(f'{w} lista cabe',not await f.evaluate(CORTV),await f.evaluate(CORTV));await foto(p,f'ver-lista-{w}')
            await f.tap('.lf [data-r]');await p.wait_for_timeout(900);C(f'{w} abre a leitura',await p.evaluate("document.getElementById('sheet').classList.contains('on')&&!document.getElementById('jg-sh').classList.contains('on')"));await p.evaluate("document.getElementById('sheet').classList.remove('on')");a=await area(p);tt=7325+10*len(q['des']);C(f'{w} total soma os jogos e os versículos',await Y(a,'D.nv.tot')==tt,(tt,await Y(a,'D.nv.tot')));await parte(p,a,'pf');C(f'{w} perfil conta os versículos',f"{len(q['des'])}\nversículos" in (await a.inner_text('.nm')),await a.inner_text('.nm'));await a.evaluate("document.querySelector('.nm').scrollIntoView({block:'center'})");await foto(p,f'ver-perfil-{w}');C(f'{w} sem XP',await X(p,'xpTot()')==0);C(f'{w} sem erro',not p.erros,p.erros);await c.close()
        # erros: dez pontos a menos, a peça fecha até o próximo acerto, e a palavra a mais fica fechada até o fim
        c,p=await abre(b,True);f=await abrejogo(p);await partida(f,'jes','d');i=await f.evaluate(ERRADA);await toca(f,i);C('erro tira 10',await V(f,'#j-v')=='90 pts' and 'Ainda não é essa' in await V(f,'#j-m'));C('peça errada fecha',await f.get_attribute(f'[data-p="{i}"]','disabled') is not None);z=await f.evaluate(FALSA);await toca(f,z);C('palavra a mais',await V(f,'#j-v')=='80 pts' and 'não está neste versículo' in await V(f,'#j-m'));await foto(p,'ver-erros')
        await toca(f,await f.evaluate(CERTA));C('acerto abre a errada e deixa a outra fechada',await f.evaluate("([i,z])=>!R.x.includes(i)&&R.x.includes(z)",[i,z]) and await f.evaluate("R.f")==1)
        await p.tap('#jg-x');await p.wait_for_timeout(300);C('área diz Continuar','Continuar' in await p.a.inner_text('.jg.c'));await entra(p,p.a,'versiculo-embaralhado');f=await jogo(p);await f.tap('[data-cont]');C('continua com os erros gastos',await V(f,'#j-v')=='80 pts' and await f.evaluate("R.f")==1 and len(await f.query_selector_all('.pc.us'))==1)
        while await f.evaluate("vale()")>0:
            k=await f.evaluate(ERRADA)
            if k<0:k=await f.evaluate(FALSA)
            if k<0:await f.evaluate("i=>toca(i)",await f.evaluate(CERTA));continue
            await f.evaluate("i=>toca(i)",k)
        C('no zero, a certa brilha','pontos deste acabaram' in await V(f,'#j-m') and await f.evaluate("document.querySelectorAll('.pc.di').length")>=1);await foto(p,'ver-zero');id_=await f.evaluate("R.L[R.i]");await monta(f);C('sem pontos não conta como montado','sem pontos' in await V(f,'#j-m') and 'jes-'+id_ not in (await G(p))['ver']['des']);await f.tap('[data-prox]')
        for k in range(4):await monta(f);await f.tap('[data-prox]')
        x=await V(f,'#t-f');C('fim com um zerado',await V(f,'#f-n')=='400' and 'Sem pontos' in x and x.count('Novo: +10')==4 and '+440 no total, 40 deles por versículos novos' in x,x[:400]);C('sobe de nível','nível 2' in x);await foto(p,'ver-fim');C('erros sem erro',not p.erros,p.erros);await c.close()
        # fácil e médio: o texto da peça; letra maiúscula e palavra repetida
        c,p=await abre(b,True);f=await abrejogo(p);await f.evaluate("R={t:'jes',m:'m',L:['palavra','verdade','pastor','limpos','vinde'],i:0,res:[]};mesa();partida()");rep=await f.evaluate("R.b.map((x,i)=>[i,chave(pecas('jes','palavra','m')[x])]).filter(x=>x[1]==='e a palavra').map(x=>x[0])");C('peças iguais no médio',len(rep)==2,rep)
        for k in range(3):await f.evaluate("i=>toca(i)",await f.evaluate(CERTA))
        await toca(f,rep[1]);C('qualquer das iguais serve',await f.evaluate("R.er")==0 and await f.evaluate("R.f")==4);await monta(f);C('texto certo com a outra peça',await V(f,'#j-q')==await f.evaluate("ver('jes','palavra')[2]") and await V(f,'#j-v')=='80 pts');await c.close()
        # prêmio: completar aqui dá o emblema; completar também em outro jogo acende mais uma estrela
        c,p=await abre(b,True,guarda={'ver':{'des':[],'best':{},'n':0,'r':None}});f=await abrejogo(p);await f.evaluate("Q.des=T.com.E.slice(3).map(e=>'com-'+e[0]);salva()");await partida(f,'com','f')
        for k in range(5):await monta(f);await f.tap('[data-prox]')
        await p.wait_for_timeout(150);x=await V(f,'#t-f');C('completou: emblema','Tema completo' in x and 'O começo' in x and '30 deles por versículos novos' in x,x[:400]);C('três estrelas pedem o médio','Tentar no médio' in x);await f.tap('[data-ab=pre]');await p.wait_for_timeout(300);await Y(p.a,"fTema('com')");C('uma estrela de três',await p.a.evaluate("document.querySelectorAll('#fc .nq li:not(.z_)').length")==1 and await p.a.evaluate("document.querySelectorAll('#fc .nq li').length")==3);await foto(p,'ver-premio');await Y(p.a,'fecha()')
        t0=await X(p,'cpTot()');await parte(p,p.a,'jog');await entra(p,p.a,'versiculo-embaralhado');f=await jogo(p);await partida(f,'com','f')
        for k in range(5):await monta(f);await f.tap('[data-prox]')
        await p.wait_for_timeout(100);x=await V(f,'#t-f');C('repetir não soma de novo',await X(p,'cpTot()')==t0 and 'continua 300' in x and 'Novo: +10' not in x,x[:300]);C('prêmio sem erro',not p.erros,p.erros);await c.close()
        # partida ou dado estragado, voltar do Android
        for g in ({'ver':{'r':{'t':'pat','m':'m','L':['x'],'b':[],'u':[],'x':[],'res':[]}}},{'ver':{'des':5,'best':[],'m':'z','r':7}},{'ver':'x'},{'ver':{'r':{'t':'com','m':'m','L':['luz','bom','so','eva','arco'],'i':0,'b':[0,1],'u':[],'x':[],'f':0,'er':0,'li':1,'ok':0,'res':[]}}}):
            c,p=await abre(b,True,guarda=g,ua='Mozilla/5.0 (Linux; Android 14; Pixel 8) AppleWebKit/537.36 Chrome/126.0 Mobile Safari/537.36');f=await abrejogo(p);C('dado estragado: abre',bool(f) and not await f.query_selector('[data-cont]') and not p.erros,p.erros);await f.tap('#t-i [data-t="fe"]');await toca(f,await f.evaluate(CERTA));await p.go_back();await p.wait_for_timeout(300);C('voltar fecha o jogo',not await p.evaluate("document.getElementById('jg-sh').classList.contains('on')"));await c.close()
        # teclado: o foco passa para a próxima peça
        c,p=await abre(b,True);f=await abrejogo(p);await partida(f,'igr','m');await f.focus(f'[data-p="{await f.evaluate(CERTA)}"]');await p.keyboard.press('Enter');C('teclado: foco na próxima',await f.evaluate("document.activeElement.classList.contains('pc')") and await f.evaluate("R.f")==1);await c.close()
        await b.close()
    print(ok,'conferências',fal,'falhas')
asyncio.run(main());sys.exit(bool(fal))
