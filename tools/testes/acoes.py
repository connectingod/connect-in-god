"""Ações de Raquel, Lia e dos personagens do Quem sou eu? (personagens/ver.html): do começo ao fim, duas vezes e com Reduzir movimento; nada pode ficar fora do lugar depois.
No movimento normal sobra o balanço do descanso (folga de 0,40); com Reduzir movimento tudo tem de voltar ao ponto exato.
Uso: tools/testes/prepara.sh; python3 acoes.py [fotos] [um personagem, ou vários separados por vírgula]. Com "fotos", guarda também momentos de cada ação em /tmp/t"""
import asyncio,sys
from playwright.async_api import async_playwright
P={'raquel':('reune',14,(.6,2.6,4.6,7.4,9.2,12.2)),'lia':('louva',14,(1.0,2.3,5.6,7.4,10.0,12.4)),'isaque':('sobe',13.4,(1.8,3.9,5.4,7.4,9.0,11.8)),'ismael':('atira',12.4,(1.2,2.9,3.5,4.6,7.7,9.4)),'jaco':('unge',14.6,(1.9,4.2,6.5,9.6,10.7,13.3)),'esau':('come',13.2,(1.5,3.2,5.5,7.9,9.9,11.6)),'arao':('brota',14.4,(1.2,2.4,5.4,7.8,10.2,12.4)),'saul':('acalma',13.8,(1.4,3.6,5.6,7.8,10.6,12.4)),'barnabe':('reparte',14.6,(1.4,3.4,4.9,6.8,8.6,11.6)),'filipe':('alcancaC',14,(1.3,3.2,5.0,6.8,9.6,11.4)),'ruben':('arranca',13.6,(1.6,3.1,4.6,5.6,7.6,10.4)),'simeao':('liberta',13.8,(.9,3.9,7.4,8.7,10.9,13.2)),'levi':('entrega',14.4,(1.5,2.4,4.9,7.0,9.2,12.2)),'juda':('responde',14.2,(1.6,3.4,5.8,8.9,9.8,12.4)),'issacar':('descansa',14,(1.5,3.8,5.9,7.8,9.9,12.0)),'zebulom':('puxaB',14.2,(2.2,4.6,7.3,8.9,10.4,12.4)),'da':('julga',14.4,(2.2,4.6,7.2,8.3,9.8,11.4)),'naftali':('campeia',14.4,(1.0,2.6,4.0,5.6,8.6,10.8)),'gade':('resiste',14.2,(2.2,4.3,5.9,8.0,10.0,12.6)),'aser':('unta',14.6,(1.6,3.4,4.9,6.6,10.0,12.4)),'benjamim':('acha',14.8,(1.0,2.2,4.2,6.6,10.2,12.0))}
if len(sys.argv)>1 and set(sys.argv[-1].split(','))<=set(P):P={k:P[k] for k in sys.argv[-1].split(',')}
RODA="""async([k,d,n])=>{const q=palco;q.ativo=false;const pinta=q.r.render.bind(q.r);q.r.render=()=>{};const R=[];let T=performance.now()/1000+5;q.tu=T;for(let i=0;i<120;i++)q.passo(T+=.05);const foto=()=>{q.s.updateMatrixWorld();const L=[];q.g.traverse(o=>{if(!o.isMesh&&!o.isGroup||/^pisca/.test(o.name))return;let v=o;while(v&&v.visible)v=v.parent;L.push(v?null:o.matrixWorld.elements.slice())});return L},c0=foto(),base=Math.max;
 for(let v=0;v<n;v++){q[k]=d;let nan=0,pas=0,baixo=9,fora=0;for(;;){q.passo(T+=.05);pas++;q.s.updateMatrixWorld();q.g.traverse(o=>{if(o.matrixWorld.elements.some(e=>!isFinite(e)))nan++});if(q.reb)for(const o of q.reb){const r=Math.hypot(o.g.position.x,o.g.position.z);fora=Math.max(fora,r);for(const a of q.reb)if(a!==o)baixo=Math.min(baixo,Math.hypot(o.g.position.x-a.g.position.x,o.g.position.z-a.g.position.z))}if(!q[k]||pas>900)break}
  for(let i=0;i<60;i++)q.passo(T+=.05);const c1=foto();let dif=0;c1.forEach((m,i)=>{/* o que está escondido não conta, mas tem de estar escondido antes e depois */if(!m!==!c0[i])dif=99;else if(m)m.forEach((e,j)=>{dif=Math.max(dif,Math.abs(e-c0[i][j]))})});R.push({nan,pas,perto:+baixo.toFixed(3),longe:+fora.toFixed(3),dif:+dif.toFixed(3),noite:q.noiteV,feliz:!!q.feliz,ilum:q.alvoB})}
 pinta(q.s,q.cam);return R}"""
PARA="""([k,d,x])=>{const q=palco;q.ativo=false;/* o passo original fica guardado, para a página não andar sozinha entre as fotos */const pinta=q.pinta0??=q.r.render.bind(q.r),anda=q.anda0??=q.passo.bind(q);q.passo=()=>{};q.r.render=()=>{};let T=(q.tu||0)+50;q.tu=T;for(let i=0;i<60;i++)anda(T+=.05);q[k]=d;while(d-q[k]<x)anda(T+=.05);for(let i=0;i<14;i++){q[k]=d-x+.05;anda(T+=.05)}q[k]=d-x+.05;anda(T+=.05);q.r.shadowMap.needsUpdate=true;pinta(q.s,q.cam)}"""
async def main():
  mal=0;args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']
  async with async_playwright() as p:
    b=await p.chromium.launch(args=args)
    async def abre(i,w=300,h=470,extra='',**o):
      c=await b.new_context(viewport={'width':w,'height':h},**o);g=await c.new_page();er=[];g.on('pageerror',lambda e:er.append(str(e)[:200]));await g.route('**/fonts.g*',lambda r:r.abort())
      await g.goto(f'http://localhost:8131/personagens/ver.html?id={i}{extra}',wait_until='domcontentloaded',timeout=90000);await g.wait_for_function("typeof palco!=='undefined'&&palco&&palco.g",timeout=90000);return c,g,er
    for i,(k,d,F) in P.items():
      for mov in ['no-preference','reduce']:
        c,g,er=await abre(i,reduced_motion=mov);r=await g.evaluate(RODA,[k,d,2 if mov!='reduce' else 1])
        ok=not er and all(x['nan']==0 and x['pas']<900 and x['dif']<(.02 if mov=='reduce' else .40) and x['noite']<.05 and not x['feliz'] and not x['ilum'] and x['longe']<.90 and x['perto']>.22 for x in r);mal+=not ok;print('OK ' if ok else 'MAL',i,mov,er or '',r,flush=True);await c.close()
      if 'fotos' in sys.argv:
        for n,(tema,extra) in enumerate([('light',''),('dark','')]):
          c,g,er=await abre(i,390,844,extra,color_scheme=tema)
          for x in F:await g.evaluate(PARA,[k,d,x]);await g.wait_for_timeout(1300);await g.screenshot(path=f'/tmp/t/ac_{i}_{tema}_{x}.png')
          print(i,tema,'erros',er,flush=True);await c.close()
    await b.close()
  print('com problema:',mal)
asyncio.run(main())
