# Confere o guarda-roupa da Jornada: arquivo de cada peça nos dois corpos, folhas de miniaturas, prêmios de nível, avatar antigo, preços, e 700 toques sorteados no criador.
# Antes: servir a raiz do repositório em localhost:8131. A Jornada dentro do app é conferida por tools/testes/jornada.py.
import asyncio,os,math
from PIL import Image
from playwright.async_api import async_playwright
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..');D=R+'/jogos/avatar/';fal=[]
def C(n,v,e=''):
    if not v:fal.append(n);print('FALHOU',n,str(e)[:300])
async def m():
    async with async_playwright() as pw:
        b=await pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);p=await b.new_page(viewport={'width':390,'height':844});er=[];p.on('pageerror',lambda e:er.append(str(e)))
        await p.route('**/*googleapis*/**',lambda r:r.abort());await p.goto('http://localhost:8131/jogos/jornada.html');await p.evaluate('avatar()')  # fora do app, a página não começa sozinha
        g=await p.evaluate("()=>({I:Object.values(A3.ITENS).map(i=>({id:i.id,n:i.n,s:i.s,p:i.p,m:i.m,g:i.g,nv:i.nv,x:i.x})),CAB:A3.ORD,BAR:A3.BAR.map(x=>x[0]),L:Object.fromEntries([...LUG,'cab','bar'].map(s=>[s,[0,1].map(x=>A3.lista(s,x).length)])),PV,V2:Object.values(V2),V2C:V2C.map(o=>Object.values(o)),SEC:Object.values(SEC).flat().flatMap(s=>s[1].split(' ')),NOVO:NOVO().L})")
        I=g['I'];ids={i['id'] for i in I};C('id repetido',len(ids)==len(I))
        tem=lambda q,sx:any(os.path.exists(f'{D}{k}-{q}.bin') for k in(sx,'x'))
        for i in I:
            for sx in(0,1):
                if i.get('x') in(None,sx):C(f"arquivo de {i['id']} no corpo {sx}",tem(i['p'],sx))
            C(f"forma {i['p']} aparece numa seção",i['p'] in g['SEC'])
            C(f"nome de {i['id']}",0<len(i['n'])<=26,i['n'])
        for sx in(0,1):
            for c in g['CAB'][sx]:C(f'cabelo {c}',not c or tem(c,sx))
        for c in g['BAR']:C(f'barba {c}',not c or tem(c,0))
        for s,L in g['L'].items():
            for sx in(0,1):
                if not L[sx] or s=='bri' and sx==0 or s=='bar' and sx==1:continue
                w,h=Image.open(f'{D}t-{s}-{sx}.webp').size;C(f'folha {s}-{sx}',(w,h)==(1344,168*math.ceil(L[sx]/8)),(w,h,L[sx]))
        for n,i in g['PV'].items():C(f'prêmio {i}',i in ids and next(x for x in I if x['id']==i).get('nv')==int(n) and all(os.path.exists(f'{D}p-{i}-{sx}.webp') for sx in(0,1)))
        for i in g['V2']:C(f'avatar antigo: {i}',i in ids)
        for sx in(0,1):
            for c in g['V2C'][sx]:C(f'cabelo antigo: {c}',c in g['CAB'][sx] or c in [x for y in g['CAB'] for x in y],c)
            for k,i in g['NOVO'][sx].items():C(f'começo: {i}',k in('cab','cabc','bar') or i in ids and not any(next(x for x in I if x['id']==i).get(q) for q in('m','g','nv')))
        print(len(I),'peças,',sum(not(i.get('m') or i.get('g') or i.get('nv')) for i in I),'de graça; na loja,',sum(i.get('m') or 0 for i in I),'moedas e',sum(i.get('g') or 0 for i in I),'gemas; corpos:',[sum(i.get('x') in(None,x) for i in I) for x in(0,1)])
        print(await p.evaluate("()=>{let m=0,g=0,o=[];for(let n=1;n<=40;n++){const r=premio(n);m+=r.m||0;g+=r.g||0;if([5,17,20,40].includes(n))o.push(`até o nível ${n}: ${m} moedas e ${g} gemas`)}return o.join('; ')}"))
        # sorteio de toques no criador: nunca salva com peça que não é da pessoa, nunca fica sem camisa, calça ou calçado
        r=await p.evaluate('''async()=>{const r={};await cria();let sv=0,erro=[],comp=0;const rnd=a=>a[Math.random()*a.length|0];st.moedas=900;st.gemas=14;
 for(let i=0;i<700;i++){if(!$('cr').classList.contains('on'))await cria();const B=[...document.querySelectorAll('#cr button')].filter(b=>!b.disabled&&!b.hidden&&(b.id!=='cs'||Math.random()<.5));const b=rnd(B),m0=st.moedas,g0=st.gemas,txt=b.textContent;b.click();if(b.id==='cs'){if(txt.startsWith('Salvar')){sv++;if(faltam(look(st.av)).length)erro.push('salvou o que falta')}else{comp++;if(st.moedas>m0||st.gemas>g0)erro.push('comprou e ganhou')}}if(st.moedas<0||st.gemas<0)erro.push('negativo');const l=ed.L[ed.sx];if(!l.cima||!l.baixo||!l.pe)erro.push('faltou roupa '+JSON.stringify(l));for(const k of LUG)if(l[k]){const q=A3.ITENS[l[k]];if(!q||q.s!==k||!(q.x==null||q.x===ed.sx))erro.push('peça trocada '+k+' '+l[k])}if(i%25===0)await new Promise(r=>setTimeout(r,120))}
 r.sv=sv;r.comp=comp;r.erro=erro.slice(0,5);r.fim=[st.moedas,st.gemas,st.tem.length];return r}''');print(r);C('toques',not r['erro'],r['erro'])
        await p.wait_for_timeout(3000);C('erros na página',not er,er);await b.close()
    print('falhas:',len(fal))
asyncio.run(m())
