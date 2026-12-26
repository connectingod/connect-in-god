"""Jesus ao lado de Pedro, Mateus, Maria Madalena, Marta e Lázaro, e o menino na manjedoura de Maria (personagens/ver.html): cada ação do começo ao fim, duas vezes, sem o arquivo dele e com Reduzir movimento.
Uso: python3 -m http.server 8791 na raiz do repositório; python3 tools/testes/jesus_pers.py"""
import asyncio,sys
from playwright.async_api import async_playwright
P={'pedro':('anda',13.6,7.4),'mateus':('segue',13,7),'madalena':('anuncia',13,6),'marta':('ouve',11,5),'lazaro':('desata',12.6,6)}
RODA="""async([k,d,meio,n])=>{const q=palco;q.ativo=false;const pinta=q.r.render.bind(q.r);q.r.render=()=>{};const R=[];let T=performance.now()/1000+5;const cam=()=>q.cam.position.toArray().concat(q.o.target.toArray());q.tu=T;for(let i=0;i<120;i++)q.passo(T+=.05);const c0=cam();
 for(let v=0;v<n;v++){q[k]=d;let visto=0,lado=0,nan=0,pas=0;for(;;){if(!q.je&&!q.jeF)await new Promise(r=>setTimeout(r,50));q.passo(T+=.05);pas++;if(q.je&&q.je.corpo.visible)visto++;q.s.updateMatrixWorld();if(q.je)q.je.corpo.traverse(o=>{if(o.matrixWorld.elements.some(e=>!isFinite(e)))nan++});if(cam().some(e=>!isFinite(e)))nan++;
   if(q[k]&&Math.abs(d-q[k]-meio)<.06&&q.je){const b=new THREE.Box3().setFromObject(q.je.corpo),u=[b.min,b.max].map(p=>p.clone());let fora=0;for(const x of[b.min.x,b.max.x])for(const y of[b.min.y,b.max.y])for(const z of[b.min.z,b.max.z]){const p=new THREE.Vector3(x,y,z).project(q.cam);if(Math.abs(p.x)>1.02||Math.abs(p.y)>1.02)fora++}lado=fora}
   if(!q[k]||pas>900)break}for(let i=0;i<30;i++)q.passo(T+=.05);const c1=cam();R.push({visto,nan,fora:lado,pas,cam:Math.max(...c1.map((x,i)=>Math.abs(x-c0[i]))),solto:!q.je||(!q.je.corpo.visible&&!q.je.ch.visible&&q.je.pl[0].constant===9),area:q.areaC})}
 pinta(q.s,q.cam);return R}"""
MARIA="""async()=>{const q=palco;q.ativo=false;const pinta=q.r.render.bind(q.r);q.r.render=()=>{};let T=performance.now()/1000+5;const cam=()=>q.cam.position.toArray().concat(q.o.target.toArray());q.tu=T;for(let i=0;i<120;i++)q.passo(T+=.05);const c0=cam(),R=[];
 for(let v=0;v<2;v++){q.prepara=12.6;let com=0,troca=0,claro=1,ant=false,nan=0;while(q.prepara){q.passo(T+=.05);const n=q.belem.n.visible,e=q.r.toneMappingExposure;if(n)com++;if(n===q.belem.d.visible)nan++;if(n!==ant){troca++;claro=Math.max(claro===1?0:claro,e);ant=n}if(cam().some(x=>!isFinite(x))||q.belem.p.position.toArray().some(x=>!isFinite(x)))nan++}for(let i=0;i<60;i++)q.passo(T+=.05);R.push({com,troca,claro,nan,exp:q.r.toneMappingExposure,panos:q.belem.d.visible&&!q.belem.n.visible,brilhos:q.brs.every(l=>l.visible),noite:q.noiteV,cam:Math.max(...cam().map((x,i)=>Math.abs(x-c0[i])))})}pinta(q.s,q.cam);return R}"""
async def main():
  mal=0
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    for jeito in sys.argv[1:] or ['normal','sem','reduz']:
      for i,(k,d,m) in P.items():
        c=await b.new_context(viewport={'width':300,'height':470},reduced_motion='reduce' if jeito=='reduz' else 'no-preference');g=await c.new_page();er=[];g.on('pageerror',lambda e:er.append(str(e)[:200]))
        async def bl(r):await r.abort()
        await g.route('**/fonts.g*',bl)
        if jeito=='sem':await g.route('**/jesus.bin*',bl)
        await g.goto(f'http://127.0.0.1:8791/personagens/ver.html?id={i}',wait_until='domcontentloaded',timeout=90000);await g.wait_for_function("typeof palco!=='undefined'&&palco&&palco.g",timeout=60000)
        r=await g.evaluate(RODA,[k,d,m,2 if jeito=='normal' else 1]);ok=not er and all(x['nan']==0 and x['pas']<900 and x['cam']<.05 and x['solto'] and x['area'] is None and x['fora']==0 and (x['visto']==0 if jeito=='sem' else x['visto']>60) for x in r);mal+=not ok;print('OK ' if ok else 'MAL',jeito,i,er or '',r if not ok else [(x['visto'],x['pas'],round(x['cam'],3)) for x in r],flush=True);await c.close()
    for mov in ['no-preference','reduce']:
      c=await b.new_context(viewport={'width':300,'height':470},reduced_motion=mov);g=await c.new_page();er=[];g.on('pageerror',lambda e:er.append(str(e)[:200]));await g.route('**/fonts.g*',lambda r:r.abort());await g.goto('http://127.0.0.1:8791/personagens/ver.html?id=maria',wait_until='domcontentloaded',timeout=90000);await g.wait_for_function("typeof palco!=='undefined'&&palco&&palco.g",timeout=60000)
      r=await g.evaluate(MARIA);ok=not er and all(x['com']>200 and x['troca']==2 and x['claro']<.12 and x['nan']==0 and abs(x['exp']-1.02)<1e-6 and x['panos'] and x['brilhos'] and x['noite']<.05 and x['cam']<.05 for x in r);mal+=not ok;print('OK ' if ok else 'MAL','maria',mov,er or '',r,flush=True);await c.close()
    await b.close()
  print('com problema:',mal)
asyncio.run(main())
