"""Linha do tempo, segundo jogo do Connect Play (27/12/2026): partidas inteiras em cada modo de cada tema, erros, continuar, linha completa, prêmios e a soma com o Quem sou eu?.
Servidor na porta 8131 e fontes em /tmp/ft, como em jogos.py. Fotos em /tmp/tj."""
import os
_=os.path.join(os.path.dirname(os.path.abspath(__file__)),'jogos.py');exec(open(_,encoding='utf-8').read().split('async def main')[0])
TM=('com','pat','jac','egi','jui','rei','div','ter','pro','fe','jes','doz','igr','via');QT={'f':6,'m':9,'d':11};VL={'f':[60,30],'m':[50,25],'d':[50]}
SL=lambda f:f.evaluate("JSON.parse(localStorage.getItem('cig-jogos')).lin");X=lambda p,e:p.evaluate("e=>__x(e)",e)
CERTO="R.pos.filter(x=>ord(R.t,x)<ord(R.t,R.L[R.i])).length";ORD="(()=>{const o=R.pos.map(x=>ord(R.t,x));return o.every((x,i)=>!i||x>o[i-1])})()"
CORTL="""()=>{const o=[];document.querySelectorAll('.t.on button,.t.on p,.t.on h1,.t.on h2,.t.on b,.t.on small,.t.on .ev').forEach(e=>{const r=e.getBoundingClientRect();if(r.width&&(r.left<-1||r.right>innerWidth+1||e.scrollWidth>e.clientWidth+1&&getComputedStyle(e).display!=='inline'))o.push(e.className+' '+e.innerText.slice(0,30)+' '+Math.round(r.left)+'-'+Math.round(r.right))});return o.slice(0,4)}"""
async def abrejogo(p):
    p.a=await area(p);await entra(p,p.a,'linha-do-tempo');return await jogo(p)
async def poe(f,s):await f.tap(f'.sl[data-s="{s}"]')
async def joga(p,f,t,m,err=()):
    await f.evaluate("inicio()");await f.tap(f'#t-i [data-m={m}]');await f.tap(f'#t-i [data-t="{t}"]');soma=0
    for i in range(QT[m]-1):
        s=await f.evaluate(CERTO)
        for _ in range(err[i] if i<len(err) else 0):
            z=await f.evaluate("c=>{const l=[...document.querySelectorAll('.sl:not([disabled])')].map(x=>+x.dataset.s).filter(x=>x!==c);return l.length?l[0]:-1}",s)
            if z<0:break
            await poe(f,z);await p.wait_for_timeout(30)
        else:
            if (err[i] if i<len(err) else 0)<len(VL[m]):await poe(f,s);soma+=VL[m][err[i] if i<len(err) else 0]
            await p.wait_for_timeout(30);continue
        await poe(f,s);soma+=VL[m][await f.evaluate("0")]
    return soma
async def main():
    async with async_playwright() as pw:
        b=await pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--autoplay-policy=no-user-gesture-required'])
        c,p=await abre(b,False);await X(p,"jgAbre('linha-do-tempo')");C('comum: não abre',not await p.evaluate("document.getElementById('jg-sh').classList.contains('on')") and not any('linha-do-tempo' in u for u in p.ped));await c.close()
        for w,h,t in((390,844,'light'),(320,568,'dark')):
            c,p=await abre(b,True,w,h,t,guarda={'qse':{'des':['noe'],'best':{'pat':300},'n':1,'r':None},'cp':{'rk':1}},mov='reduce');f=await abrejogo(p);C(f'{w} abre',bool(f) and not await p.inner_text('#jg-w'));C(f'{w} início cabe',not await f.evaluate(CORTL),await f.evaluate(CORTL))
            z=await f.evaluate("""()=>{const o=[];for(const t in T)for(const m in MOD)for(let k=0;k<40;k++){Q.des=T[t].E.filter(()=>Math.random()<.4).map(e=>t+'-'+e[0]);const L=sorteia(t,m),N=T[t].E.length,q=MOD[m].q,i=L.map(x=>ord(t,x)).sort((a,b)=>a-b);if(L.length!==q||new Set(L).size!==q||i[0]<0)o.push(t+m+L);if(m==='f'&&i.some((x,j)=>x<Math.round(j*N/q)||x>=Math.round((j+1)*N/q)))o.push('longe '+t+i);if(m==='d'&&i[q-1]-i[0]>q+1)o.push('perto '+t+i)}Q.des=[];return o.slice(0,4)}""");C(f'{w} sorteio',not z,z)
            for tm in TM:
                for md in 'fmd':
                    s=f'{w} {tm} {md}';await f.evaluate("inicio()");await f.tap(f'#t-i [data-m={md}]');C(s+' modo',f'Até {VL[md][0]*(QT[md]-1)} pontos' in await V(f,'#i-md'));await f.tap(f'#t-i [data-t="{tm}"]');n=QT[md]
                    for i in range(1,n):
                        nm=await f.evaluate("fato(R.t,R.L[R.i])[1]");C(f'{s} {i} fato da vez',(await V(f,'#j-q'))==nm and len(await f.query_selector_all('.sl'))==i+1 and len(await f.query_selector_all('#j-t .ev'))==i);C(f'{s} {i} cabe',not await f.evaluate(CORTL),await f.evaluate(CORTL))
                        a=await f.evaluate("[document.querySelector('.ca').getBoundingClientRect().bottom,document.querySelector('.ca').getBoundingClientRect().top,innerHeight]");C(f'{s} {i} fato embaixo à vista',abs(a[0]-a[2])<1 and a[1]>a[2]*.5,a)
                        if i==1:C(s+' referência',bool(await f.query_selector('#j-t .ev small'))==(md!='d'))
                        await poe(f,await f.evaluate(CERTO));await p.wait_for_timeout(25);C(f'{s} {i} ordem',await f.evaluate(ORD))
                    C(s+' pronta','pronta' in await V(f,'#j-f') and not await f.query_selector('.sl') and len(await f.query_selector_all('#j-t .ev.f'))==n-1)
                    if tm=='igr' and w==390:await foto(p,'linha-'+md)
                    await f.tap('[data-fim]');await p.wait_for_timeout(60);mx=VL[md][0]*(n-1);C(s+' total',(await V(f,'#f-n'))==str(mx) and f'de {mx} pontos' in await V(f,'#t-f') and len(await f.query_selector_all('#t-f .lf li'))==n);C(s+' fim cabe',not await f.evaluate(CORTL),await f.evaluate(CORTL))
            q=await SL(f);C(f'{w} recordes',all(q['best'][k]==500 and q['bd'][k]=='d' for k in TM),q['best']);g=await p.evaluate("JSON.parse(localStorage.getItem('cig-jogos'))");C(f'{w} não mexe no outro jogo',g['qse']['best']=={'pat':300} and g['qse']['des']==['noe'] and g['cp']['rk']==1);C(f'{w} mês',g['cp']['par']['p'].get('lin-pat')==500)
            await f.evaluate("inicio()");await f.tap('[data-l=pat]');C(f'{w} linha do tema',len(await f.query_selector_all('#t-l .lf li'))==30 and not await f.evaluate(CORTL),await f.evaluate(CORTL));vi=await f.evaluate("T.pat.E.filter(e=>!tem('pat',e[0])).map(e=>e[1])");tx=await V(f,'#t-l');C(f'{w} esconde os que faltam',all(x not in tx for x in vi) and tx.count('Ainda não encaixado')==len(vi));await foto(p,f'linha-tema-{w}')
            await f.tap('.lf [data-r]');await p.wait_for_timeout(900);C(f'{w} abre a leitura',await p.evaluate("document.getElementById('sheet').classList.contains('on')&&!document.getElementById('jg-sh').classList.contains('on')"));await p.evaluate("document.getElementById('sheet').classList.remove('on')");a=await area(p);tt=7325+10*len(q['des']);C(f'{w} total soma os dois jogos e os fatos',await Y(a,'D.nv.tot')==tt,(tt,await Y(a,'D.nv.tot')));C(f'{w} sem XP',await X(p,'xpTot()')==0);C(f'{w} sem erro',not p.erros,p.erros);await c.close()
        # erros: a dica aponta o lado certo, a segunda tentativa vale metade, a última põe no lugar sem pontos
        for md in 'fmd':
            c,p=await abre(b,True);f=await abrejogo(p);await f.tap(f'#t-i [data-m={md}]');await f.tap('#t-i [data-t="rei"]');await poe(f,await f.evaluate(CERTO));await p.wait_for_timeout(40);s=await f.evaluate(CERTO);e=(s+1)%3;await poe(f,e);await p.wait_for_timeout(60);m=await V(f,'#j-m')
            if md=='d':C('difícil: um erro encerra o fato','Não era ali' in m and len(await f.query_selector_all('#j-t .ev.z'))==1 and await f.evaluate(ORD),m)
            else:
                C(md+' dica do lado',('antes' if s<e else 'depois') in m and f'{VL[md][1]} pontos' in m,m);liv=await f.evaluate("[...document.querySelectorAll('.sl:not([disabled])')].map(x=>+x.dataset.s)");C(md+' o certo continua aberto',s in liv and e not in liv and all((x<e)==(s<e) for x in liv),liv)
                await p.tap('#jg-x');await p.wait_for_timeout(300);C(md+' janela diz Continuar','Continuar' in await p.a.inner_text('.jg.b'));await entra(p,p.a,'linha-do-tempo');f=await jogo(p);await f.tap('[data-cont]');C(md+' continua com a tentativa gasta',f'{VL[md][1]} pontos' in await V(f,'#j-m') and len(await f.query_selector_all('.sl[disabled]'))>0,await V(f,'#j-m'));await poe(f,s);await p.wait_for_timeout(60);C(md+' metade dos pontos',f'+{VL[md][1]} pontos' in await V(f,'#j-m'),await V(f,'#j-m'))
                nd=len((await SL(f))['des']);so=await joga(p,f,'rei',md,(1,0,2,2,2,2,2,2));r=await f.evaluate("R.res");de=(await SL(f))['des'];C(md+' erro duplo vale zero e entra no lugar',any(x['pt']==0 for x in r) and await f.evaluate(ORD),r);C(md+' errado não conta como encaixado',all('rei-'+x['id'] in de or not x['pt'] for x in r));await foto(p,'linha-erros-'+md);await f.tap('[data-fim]');await p.wait_for_timeout(100);C(md+' soma',(await V(f,'#f-n'))==str(sum(x['pt'] for x in r)));C(md+' marca o que ficou fora','Fora do lugar' in await V(f,'#t-f'))
            C(md+' sem erro',not p.erros,p.erros);await c.close()
        # prêmio: completar aqui dá o emblema; completar também no outro jogo acende mais uma estrela
        c,p=await abre(b,True,guarda={'qse':{'des':['noe','sara','lia','jose','raquel'],'best':{},'n':0,'r':None}});f=await abrejogo(p);await f.evaluate("Q.des=T.pat.E.slice(2).map(e=>'pat-'+e[0]);salva()")
        for _ in range(6):
            await joga(p,f,'pat','d');await f.tap('[data-fim]');await p.wait_for_timeout(150)
            if len((await SL(f))['des'])==30:break
        x=await V(f,'#t-f');C('completou a linha: emblema','Tema completo' in x and 'Os Patriarcas' in x,x[:300]);await f.tap('[data-ab=pre]');await p.wait_for_timeout(300);C('Ver o prêmio abre nos Emblemas',await p.a.get_attribute('[data-cqp=emb]','aria-pressed')=='true');await Y(p.a,"fTema('pat')");C('uma estrela',await p.a.evaluate("document.querySelectorAll('#fc .nq li:not(.z_)').length")==1 and await p.a.evaluate("!document.querySelector('[data-tema=pat]').classList.contains('z')"));C('sem aviso repetido na aba',await Y(p.a,'D.novos.length')==0);await Y(p.a,'fecha()')
        await parte(p,p.a,'jog');await entra(p,p.a,'quem-sou-eu');f=await jogo(p);await f.tap('#t-i [data-t="pat"]')
        for i in range(5):
            R=(await ST(f))['r'];nome=await f.evaluate("k=>P[k].n",R['L'][i]);await f.locator(f'#j-o button[data-n="{nome}"]').tap();await p.wait_for_timeout(100);await f.tap('[data-pr]');await p.wait_for_timeout(100)
        x=await V(f,'#t-f');C('segundo jogo: mais uma estrela','Mais uma estrela' in x and 'Quem sou eu?' in x and 'Tema completo' not in x,x[:400]);await f.tap('[data-ab=pre]');await p.wait_for_timeout(300);await Y(p.a,"fTema('pat')");C('duas estrelas',await p.a.evaluate("document.querySelectorAll('#fc .nq li:not(.z_)').length")==2);await foto(p,'linha-estrelas');C('um emblema só',await Y(p.a,'D.emb.length')==1);C('prêmios sem erro',not p.erros,p.erros);await c.close()
        # 10 pontos por fato encaixado, uma vez só (28/12/2026)
        c,p=await abre(b,True,guarda={'lin':{'des':['com-luz','com-luz','xx-luz'],'best':{'com':400},'bd':{'com':'m'},'m':'m','n':1,'r':None}});f=await abrejogo(p);C('fato repetido ou de tema que não existe não soma',await X(p,'cpTot()')==410,await X(p,'cpTot()'))
        await joga(p,f,'com','m',(2,));C('soma na hora, fora de lugar não',await X(p,'cpTot()')==400+10*await f.evaluate("quant('com')"));await f.tap('[data-fim]');await p.wait_for_timeout(100);x=await V(f,'#t-f');de=(await SL(f))['des'];nn=x.count('Fato novo: +10');C('fatos novos no fim',nn>=6 and f'+{nn*10} no total, {nn*10} deles por fatos novos. Faltam' in x and nn==len([k for k in set(de) if k.startswith('com-')])-1,(nn,x[:300]));C('fim cabe',not await f.evaluate(CORTL),await f.evaluate(CORTL));await foto(p,'linha-novos')
        await f.evaluate("Q.des=Object.keys(T).flatMap(t=>T[t].E.map(e=>t+'-'+e[0]));salva()");t0=await X(p,'cpTot()');await joga(p,f,'com','m');await f.tap('[data-fim]');await p.wait_for_timeout(100);x=await V(f,'#t-f');C('repetir não soma de novo',t0==400+4510 and await X(p,'cpTot()')==t0 and 'Fato novo' not in x and 'continua 400' in x,(t0,x[:300]));C('10 pontos sem erro',not p.erros,p.erros);await c.close()
        # partida ou dado estragado, voltar do Android
        for g in ({'lin':{'r':{'t':'pat','m':'m','L':['x'],'pos':[],'res':[],'x':[]}}},{'lin':{'des':5,'best':[],'m':'z','r':7}},{'lin':'x'}):
            c,p=await abre(b,True,guarda=g,ua='Mozilla/5.0 (Linux; Android 14; Pixel 8) AppleWebKit/537.36 Chrome/126.0 Mobile Safari/537.36');f=await abrejogo(p);C('dado estragado: abre',bool(f) and not await f.query_selector('[data-cont]') and not p.erros,p.erros);await f.tap('#t-i [data-t="fe"]');await poe(f,0);await p.go_back();await p.wait_for_timeout(300);C('voltar fecha o jogo',not await p.evaluate("document.getElementById('jg-sh').classList.contains('on')"));await c.close()
        await b.close()
    print(ok,'conferências',fal,'falhas')
asyncio.run(main());sys.exit(bool(fal))
