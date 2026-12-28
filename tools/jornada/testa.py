# Confere a loja da prévia: peças que faltam nas folhas, preços, e 700 toques sorteados no criador.
# Antes: servir a pasta da página em localhost:8199 (python3 -m http.server 8199).
import asyncio
from playwright.async_api import async_playwright
async def m():
    async with async_playwright() as pw:
        b=await pw.chromium.launch(executable_path='/usr/bin/google-chrome');p=await b.new_page();er=[];p.on('pageerror',lambda e:er.append(str(e)))
        await p.route('**/*googleapis*/**',lambda r:r.abort());
        def gancho(t):
            i=t.rindex('}\n</script>');return t[:i]+'window.T_={cria,st:()=>st,faltam,look,premio,IT,PC};\n'+t[i:]
        async def pag(r):x=await r.fetch();await r.fulfill(response=x,body=gancho(await x.text()))
        await p.route('**/index.html',pag);await p.goto('http://localhost:8199/index.html');await p.wait_for_timeout(1500)
        print(await p.evaluate('''async()=>{const T=T_,r={};let m=0,g=0;r.tab=[];for(let n=1;n<=40;n++){const p=T.premio(n);m+=p.m||0;g+=p.g||0;if([5,17,20,40].includes(n))r.tab.push([n,m,g])}
 r.precoM=Object.values(T.IT).reduce((s,i)=>s+(i.m||0),0);r.precoG=Object.values(T.IT).reduce((s,i)=>s+(i.g||0),0);
 // toda peça citada existe nas folhas, para todos os visuais possíveis
 const falt=new Set;const H=[['curto','degrade','topete','cachos','black','longo','nenhum'],['liso','cachos','chanel','rabo','coques','trancas','black','nenhum']];let N=0;
 for(const sx of[0,1])for(const po of[0,1]){const P=T.PC[''+sx+po].p;const quer=['b_pele','b_olhos','b_pes','t_sobr','m_bone','m_chapeu',...['camiseta','regata','social','moletom','jaqueta','casaco','terno','gravata','calca','calcas','bermuda','short','tenis','sapato','sandalia','bota','bone','chapeu'].map(k=>'t_'+k),...['cordao','brinco','oculos','coroa'].map(k=>'f_'+k),...['camiseta','regata'].flatMap(k=>['joao316','cruz','peixe','coracao','jesus','salmo23','coroa'].map(e=>`e_${k}_${e}`)),...H[sx].filter(k=>k!=='nenhum').map(k=>'t_c_'+k),...(sx?['t_saia','t_vestido','t_vestidol','t_macacao','t_sapatilha','t_laco','m_macacao']:[])];quer.forEach(q=>{N++;if(!P[q])falt.add(sx+''+po+q)})}
 r.N=N;r.falt=[...falt];
 // sorteio de toques no criador: nunca salva com peça que não é da pessoa
 T.cria();await new Promise(r=>setTimeout(r,300));let sv=0,erro=0,comp=0;const rnd=a=>a[Math.random()*a.length|0];T.st().moedas=900;T.st().gemas=14;
 for(let i=0;i<700;i++){if(!document.getElementById('cr').classList.contains('on')){T.cria()}const B=[...document.querySelectorAll('#cr button')].filter(b=>!b.disabled&&!b.hidden&&b.id!=='cx'&&(b.id!=='cs'||Math.random()<.5));const b=rnd(B),m0=T.st().moedas,g0=T.st().gemas,txt=b.textContent;b.click();if(b.id==='cs'){if(txt.startsWith('Salvar')){sv++;if(T.faltam(T.look(T.st().av)).length)erro++}else{comp++;if(T.st().moedas>m0||T.st().gemas>g0)erro++}}if(T.st().moedas<0||T.st().gemas<0)erro++;if(i%40===0)await new Promise(r=>setTimeout(r,60))}
 r.sv=sv;r.comp=comp;r.erro=erro;r.fim=[T.st().moedas,T.st().gemas,T.st().tem];return r}'''))
        print('erros',er);await b.close()
asyncio.run(m())
