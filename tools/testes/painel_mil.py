"""Painel do dono com centenas de pessoas (26/12/2026): números conferidos com uma conta à parte, busca, filtros, ordens, Mostrar mais, detalhes, caixa de mensagens e pedidos
de oração cheios, tempo de resposta num celular quatro vezes mais lento e leituras gastas. python3 painel_mil.py [300 1000]"""
from base import *;import dados,random,sys,unicodedata
from regras import regra_de
from dia1 import BC
NM='Ana Clara|João Pedro|Maria Eduarda|José|Letícia|Ítalo|Érica|Ângela|Çelso|Zuleica|Luís Otávio|Beatriz|Davi|Núbia|Ruth|Samuel|Uéslei|Wanderléia|Yasmin|Caio'.split('|');SB="Souza|Lima|D'Ávila|de Oliveira Santos|Rocha|Nogueira|Conceição|Araújo|Silva|Muniz da Costa Pereira|Sá|Guimarães".split('|')
norm=lambda x:' '.join(''.join(c for c in unicodedata.normalize('NFD',str(x or '')) if not unicodedata.combining(c)).lower().split())
HOJE='2027-03-17';AG=dados.ms(HOJE+'T20:00')
def gente(n,ver):
    r=random.Random(n);L=[]
    for i in range(n):
        nome=f'{r.choice(NM)} {r.choice(SB)}';d=r.choices([0,r.randrange(1,7),r.randrange(7,30),r.randrange(30,76)],[45,30,15,10])[0];lid=max(0,min(76,int(r.gauss(55,20))))
        m={'nome':nome,'apelido':nome.split()[0],'ultimo':AG-int(d*864e5)-r.randrange(0,18*3600)*1000 if d else AG-r.randrange(0,int(19.5*3600))*1000,'leituras':lid,'dias':lid,'seq':r.choice([0,0,1,5,lid]),'xp':lid*19+r.randrange(300),'nivel':r.randrange(1,8),'aparelho':r.choice(['iPhone','Android']),'inicio':AG-int(9e9),'meses':{'3':{'l':min(17,r.randrange(0,18)),'f':31,'e':17,'c':50,'d':9,'s':4}}}
        if r.random()<.9:m['user']=f'u{i}.'+norm(nome.split()[0]).replace(' ','')[:9];m['genero']=r.choice('MF')
        if r.random()<.8:m['faixa']=r.choice(FX)
        if r.random()<.85:m['conta']='google';m['email']=f'p{i}@exemplo.com'
        else:m['conta']='anonima'
        if r.random()<.7:m['versao']=ver
        elif r.random()<.9:m['versao']='20270101120000'
        if r.random()<.01:m.pop('meses')
        L.append((f'u{i:05d}',m))
    L.append(('uXSS',{'nome':'<img src=x onerror="window.__x=1"> Teste','apelido':'"><b>','ultimo':AG-5000,'leituras':1,'xp':5,'nivel':1,'seq':1,'user':'xss'}));L.append(('uVAZIO',{'ultimo':0}));L.append(('uLONGO',{'nome':'Wanderleiamariaaparecidadosanjos '+'Albuquerque'*3,'apelido':'W'*30,'user':'w'*20,'ultimo':AG-100,'leituras':76,'dias':76,'seq':76,'xp':123456,'nivel':12,'conta':'google','genero':'F'}));return L
FX=[]
class C:
    n=0;f=[]
    def ok(s,nome,v,x=''):
        s.n+=1
        if not v:s.f.append(nome);print('FALHOU',nome,'->',x)
async def main(*ns):
    async with async_playwright() as pw:
        nav=await navegador(pw);k=C()
        for n in map(int,ns or('300','1000')):
            b=BC(regra_de());b.contas[ADMIN['uid']]=dict(ADMIN);b.d['usuarios/rogeroliveira']={'uid':ADMIN['uid'],'at':1};a=Aparelho(nav,b,dict(ADMIN));await a.liga(HOJE+'T20:00:00-03:00',dados.rico(HOJE,70,20),{**BASE_LS(HOJE),'cig-tour27':'1'},espera=11);await a.limpa()
            ver=await a.x('APP_V');FX[:]=await a.x('FXE.map(x=>x[0])');G=gente(n,ver);r=random.Random(3);N=len(G)
            for u,m in G:
                b.d['members/'+u]=m
                if r.random()<.6:b.d['avatares/'+u]={'foto':'data:image/jpeg;base64,'+await a.x("(()=>{if(!window.__ft){const c=document.createElement('canvas');c.width=c.height=96;const x=c.getContext('2d');x.fillStyle='#c85';x.fillRect(0,0,96,96);window.__ft=c.toDataURL('image/jpeg',.7).split(',')[1]}return __ft})()"),'at':1}
            for i in range(250):u,m=r.choice(G);b.d[f'feedback/f{i:04d}']={'uid':u,'nome':m.get('nome','')[:60],'apelido':m.get('apelido',''),'tipo':r.choice(['sugestao','problema','elogio']),'texto':f'Mensagem {i} '+'texto '*r.randrange(1,90),'at':AG-i*4e6,'aparelho':'iPhone','versao':ver,'status':r.choice(['nova','lida','arquivada'])}
            for i in range(200):b.d[f'oracoes/o{i:04d}']={'temas':[r.choice(['familia','cura','financas'])],'outro':'','texto':f'Pedido {i}','anon':True,'at':AG-i*3e6,'status':r.choice(['novo','lido','orando'])}
            b.d['moderacao/'+G[3][0]]={'tipo':'silencio','alcance':'comentarios','motivo':'Teste de moderação','at':AG-1000,'ate':AG+9e8,'nome':G[3][1]['nome']}
            s=await a.c.new_cdp_session(a.p);await s.send('Emulation.setCPUThrottlingRate',{'rate':4 if n<500 else 1})
            b.zera();T={}
            async def mede(nome,js):T[nome]=await a.x("(async()=>{const t=performance.now();"+js+";document.body.offsetHeight;return Math.round(performance.now()-t)})()")
            await mede('abrir','show("adm")');await a.passa(3000,4);L=b.zera();await mede('desenhar','rAdm()');k.ok(f'{n}: leituras ao abrir',L[0]<=N+60,L);await a.foto(f'painel-{n}-0')
            t=await a.js("document.getElementById('ad-k').innerText");ini=dados.ms(HOJE+'T00:00');dd=lambda m:999 if not m.get('ultimo') else round((ini-dados.ms(dados.datetime.datetime.fromtimestamp(m['ultimo']/1000,dados.datetime.timezone(dados.datetime.timedelta(hours=-3))).strftime('%Y-%m-%dT00:00')))/864e5)
            M=[m for _,m in G];w=[int(x.rstrip('%')) for x in t.replace('\n',' ').replace('.','').split() if x.rstrip('%').isdigit()];ms=[m['meses']['3'] for m in M if m.get('meses') and m['meses']['3']['l']>0]
            k.ok(f'{n}: total, hoje e 7 dias',w[:3]==[N,sum(dd(m)<1 for m in M),sum(dd(m)<7 for m in M)],[w,N,sum(dd(m)<1 for m in M),sum(dd(m)<7 for m in M)])
            k.ok(f'{n}: média do mês',abs(w[3 if w[3]!=7 else 4]-round(sum(round(x['l']/x['e']*100+1e-9) for x in ms)/len(ms)))<=1,[w,sum(x['l']/x['e']*100 for x in ms)/len(ms)])
            at=sorted([m for m in M if 3<=dd(m)<120],key=lambda m:m.get('ultimo',0));k.ok(f'{n}: precisam de atenção',f'· {len(at)}' in await a.js("document.getElementById('ad-att').innerText"),len(at))
            await a.js("document.querySelector('[data-adab=pes]').click()");await a.passa(1500,2);await a.foto(f'painel-{n}-1')
            # grupos: abre todos e pede mais até o fim
            for g in range(4):
                if await a.js("g=>{const e=document.querySelector('[data-adg=\"'+g+'\"]');return e&&e.getAttribute('aria-expanded')==='false'}",g):await a.js("g=>document.querySelector('[data-adg=\"'+g+'\"]').click()",g);await a.passa(200)
            b.zera();await mede('mostrar tudo',"let i=0;while(document.querySelector('[data-adn]')&&i++<400)document.querySelector('[data-adn]').click()");await a.passa(4000,3);ids=await a.js("[...document.querySelectorAll('#ad-list [data-adp]')].map(e=>e.dataset.adp)");k.ok(f'{n}: a lista tem todo mundo, uma vez',sorted(ids)==sorted(u for u,_ in G),[len(ids),len(set(ids)),N]);T['fotos']=b.zera()[0]
            k.ok(f'{n}: em ordem de acesso',[dict(G)[i].get('ultimo',0) for i in ids]==sorted([m.get('ultimo',0) for m in M],reverse=True));await a.x("admN={};admGA=null;rAdm()")
            for q in('ana','ANA ','joão','joao',"d'avila",'conceicao','@u1','zzz','<img','silva'):
                await mede('busca '+q,"const e=$('ad-q');e.value=%s;e.dispatchEvent(new Event('input',{bubbles:true}))"%json.dumps(q));z=norm(q).lstrip('@');e=sum(any(z in norm(m.get(c)) for c in('nome','apelido','user')) for m in M);t=await a.js("document.getElementById('ad-cnt').textContent");k.ok(f'{n}: busca {q}',t.split()[0].replace('.','')==str(e),[t,e])
            await a.x("$('ad-q').value='';admQ='';rAdm()")
            for f,fn in(('afast',lambda u,m:3<=dd(m)<120),('semg',lambda u,m:m.get('conta')!='google'),('desat',lambda u,m:m.get('versao')!=ver),('mod',lambda u,m:u==G[3][0])):
                await a.js("f=>document.querySelector('#ad-f [data-adf='+f+']').click()",f);await a.passa(200);t=await a.js("document.getElementById('ad-cnt').textContent");e=sum(fn(u,m) for u,m in G);k.ok(f'{n}: filtro {f}',t.split()[0]==str(e),[t,e])
            await a.js("document.querySelector('#ad-f [data-adf=todos]').click()")
            for o,ch in(('xp','xp'),('seq','seq'),('nome',None)):
                await mede('ordem '+o,"const e=$('ad-o');e.value=%s;e.dispatchEvent(new Event('change',{bubbles:true}))"%json.dumps(o));ids=await a.js("[...document.querySelectorAll('#ad-list [data-adp]')].map(e=>e.dataset.adp)");v=[dict(G)[i] for i in ids]
                k.ok(f'{n}: ordem {o}',[x.get(ch,0) for x in v]==sorted([m.get(ch,0) for m in M],reverse=True)[:len(v)] if ch else len(v)==20 and [norm(x.get('nome','Sem nome')) for x in v]==sorted([norm(m.get('nome','Sem nome')) for m in M])[:20],[x.get(ch or 'nome') for x in v][:6])
            await a.x("$('ad-o').value='ult';admO='ult';rAdm()")
            for u in('uXSS','uVAZIO','uLONGO',G[3][0]):
                await a.x("(()=>{admP='%s';admTab='res';rAdp();$('adp-sh').classList.add('on')})()"%u);await a.passa(400)
                for t in('res','mes','conta','mod'):
                    await a.js("t=>document.querySelector('[data-adt='+t+']').click()",t);await a.passa(250);lg=await a.js("(()=>{const s=document.getElementById('adp-sh');return [s.scrollWidth,s.clientWidth]})()");k.ok(f'{n}: ficha {u} {t} cabe',lg[0]<=lg[1]+1,lg)
                if u=='uLONGO':await a.foto(f'painel-{n}-2')
                await a.js("document.getElementById('adp-x').click()")
            await a.js("document.querySelector('[data-adab=num]').click()");await a.passa(600);await a.foto(f'painel-{n}-3');t=await a.js("document.getElementById('ad-p-num').innerText");k.ok(f'{n}: homens e mulheres',str(sum(m.get('genero')=='M' for m in M)) in t and str(sum(m.get('genero')=='F' for m in M)) in t,t[:200])
            fx=await a.js("[...document.querySelectorAll('#ad-fx .r b')].map(e=>+e.textContent)");k.ok(f'{n}: faixas',fx==[sum(m.get('faixa')==f for m in M) for f in FX],fx);lg=await a.js("[document.documentElement.scrollWidth,innerWidth]");k.ok(f'{n}: sem rolagem para o lado',lg[0]<=lg[1],lg)
            b.zera();await mede('mensagens','show("admsg")');await a.passa(2500,3);T['mensagens lê']=b.zera()[0];await a.foto(f'painel-{n}-4');await mede('orações','show("adpo")');await a.passa(2500,3);T['orações lê']=b.zera()[0]
            k.ok(f'{n}: nome com código não roda',not await a.js('window.__x'));k.ok(f'{n}: sem erro',not a.erros,a.erros[:3]);print(n,'pessoas, tempos em ms'+(' num celular 4 vezes mais lento' if n<500 else ''),T);await a.c.close()
        await nav.close();print(k.n,'conferências,',len(k.f),'falhas',k.f)
if __name__=='__main__':asyncio.run(main(*sys.argv[1:]))
