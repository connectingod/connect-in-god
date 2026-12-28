# atravessa.py [n] : procura, nas combinações de roupa, peça de baixo aparecendo por cima da de cima. Mostra as n piores de cada par; olhar com visual.py
import asyncio,json,sys
from playwright.async_api import async_playwright
JS=r'''async()=>{const A=AVATAR,T=THREE,W=200,H=300,R=new T.WebGLRenderer({antialias:false,preserveDrawingBuffer:true});R.setPixelRatio(1);R.setSize(W,H,false);R.setClearColor(0,0);const S=new T.Scene(),cam=new T.PerspectiveCamera(22,W/H,.1,30),b=new A.Boneco();S.add(b.g);const gl=R.getContext();
 const K=['nada','corpo','cab','bar','cima','baixo','int','sobre','pe','chap','ocu','bri','pes','rel','pul','cos','mao'];
 const troca=m=>{const s={uniforms:{},vertexShader:'#include <common>@@#include <uv_vertex>@@#include <begin_vertex>@@',fragmentShader:''},o=m.material;o.onBeforeCompile(s);const p=s.vertexShader.split('@@'),cb=o.defines&&o.defines.CABELO;const vs=(cb?'#define CABELO 1\n':'')+p[0]+'\n#include <skinning_pars_vertex>\nvarying float vD;void main(){vec3 objectNormal=normal;vA=aA;vR=position;vRn=normal;vC=aC;vM=uv;\n#include <skinbase_vertex>\n'+p[2]+'\n#include <skinning_vertex>\nvec4 mv=modelViewMatrix*vec4(transformed,1.);vD=-mv.z;gl_Position=projectionMatrix*mv;}',fs='varying float vD;centroid varying float vC;varying vec3 vR;uniform vec4 uCo;uniform vec4 uLd;uniform float uId;void main(){if(vC>9.9?vC-10.<uCo.x:(vC<1.45&&((vC>uCo.y&&vC<uCo.z)||vC<uCo.w)))discard;if(uLd.w>0.&&vC<9.9&&abs(vR.x)>uLd.x&&vR.y>uLd.y&&vR.y<uLd.z)discard;float d=clamp((vD-4.)/2.,0.,.9999)*255.;gl_FragColor=vec4(uId/255.,floor(d)/255.,fract(d),1.);}';
  const q=new T.MeshBasicMaterial({side:o.side,toneMapped:false}),U={...s.uniforms,uId:{value:K.indexOf(m.userData.k)}};q.userData.u=U;q.onBeforeCompile=x=>{Object.assign(x.uniforms,U);x.vertexShader=vs;x.fragmentShader=fs};q.customProgramCacheKey=()=>'prova'+(cb?1:0);o.dispose();m.material=q;};
 const tira=()=>{R.render(S,cam);const u=new Uint8Array(W*H*4);gl.readPixels(0,0,W,H,gl.RGBA,gl.UNSIGNED_BYTE,u);return u};
 const PO={parada:()=>A.parada(b),agacha:()=>A.pulo(b,.16,0),voa:()=>A.pulo(b,.52,0),festa:()=>A.festa(b,1,.5)};
 window.testa=async(l,poses,vistas)=>{await b.vestir({pele:'#c98f62',iris:'#4a2a18',cab:'',cabc:'#2c1b14',bar:'',...l});b.pecas.children.forEach(troca);b.cab.visible=false;const O=[];const tem=k=>b.pecas.children.some(m=>m.userData.k===k);
  const dentro=b.pecas.children.some(m=>m.userData.k==='cima'&&m.material.userData.u.uTk.value.z>0),jard=l.int&&A.ITENS[l.int].p==='jardineira',ordem=dentro?['corpo','cima','baixo','pe','int','sobre']:['corpo','pe','baixo','cima','int','sobre'];
  for(const po of poses){b.pose(PO[po]());for(const az of vistas){cam.position.set(Math.sin(az)*Math.cos(.08)*5,.9+Math.sin(.08)*5,Math.cos(az)*Math.cos(.08)*5);cam.lookAt(0,.9,0);const m=b.pecas.children;m.forEach(x=>x.visible=true);const C=tira();
   for(let i=1;i<ordem.length;i++){const fora=ordem[i];if(!tem(fora))continue;m.forEach(x=>x.visible=x.userData.k===fora);const F=tira(),n={};let tot=0;for(let q=0;q<F.length;q+=4){if(!F[q+3])continue;tot++;const k=K[C[q]];if(k===fora||ordem.indexOf(k)<0||ordem.indexOf(k)>=i)continue;const d=(F[q+1]+F[q+2]/255-C[q+1]-C[q+2]/255)/255*2;if(d>.0006&&d<.030)n[k]=(n[k]||0)+1;}for(const k in n)if(n[k]>5)O.push([fora,k,po,+az.toFixed(2),n[k],+(n[k]/tot*100).toFixed(2)]);}}}
  return O};window.pronto=1}'''
async def main():
    N=int(sys.argv[1]) if len(sys.argv)>1 else 12
    async with async_playwright() as pw:
        b=await pw.chromium.launch();P=[]
        for _ in range(2):
            p=await b.new_page(viewport={'width':300,'height':300});p.on('pageerror',lambda e:print('ERRO',str(e)[:400]));p.on('console',lambda m:print('CON',m.text[:400]) if m.type=='error' else None)
            await p.goto('http://localhost:8140/web/prova.html');await p.wait_for_function('window.ok');await p.evaluate(JS);P.append(p)
        F=await P[0].evaluate("()=>{const F={};for(const k in AVATAR.ITENS){const i=AVATAR.ITENS[k];for(const s of[0,1])if(i.x==null||i.x===s){const o=(F[i.s+s]=F[i.s+s]||{});o[i.p]=o[i.p]||k}}return F}")
        PO={'vestido':['aberta','cardiga','jeans_','couro_','college'],'vestidolongo':['aberta','cardiga','jeans_','couro_','college'],'tunica':['manto'],'armadura':['manto'],'jardineira':['aberta','cardiga','jeans_','couro_','college','vento','sobretudo','blazer']}
        L=[];q=['parada','agacha','voa','festa'];v=[-.55,.55,2.6,-2.6];fe=['moletom','sueter','golaalta']
        for s in(0,1):
            c,o,x,i,e=F[f'cima{s}'],F[f'sobre{s}'],F[f'baixo{s}'],F[f'int{s}'],F[f'pe{s}'];base={'sx':s,'cima':c['camiseta'],'baixo':x['calca'],'pe':e['tenis']}
            for so in o:
                for ci in(c if so not in fe else ['camiseta']):L.append(({**base,'cima':c[ci],'sobre':o[so]},q,v))
                for ba in x:L.append(({**base,'baixo':x[ba],'sobre':o[so]},q,v))
            for ci in c:
                for ba in x:L.append(({**base,'cima':c[ci],'baixo':x[ba]},q,v))
            for ii in i:
                for so in [None]+PO[ii]:
                    for ci in(c if ii=='jardineira' else ['camiseta']):L.append(({**base,'int':i[ii],'cima':c[ci],**({'sobre':o[so]} if so else {})},q,v))
            for pp in e:
                for ba in x:L.append(({**base,'baixo':x[ba],'pe':e[pp]},['parada','agacha'],[-.55,.55,2.6]))
        print(len(L),'combinações');R=[];fila=iter(enumerate(L))
        async def anda(p):
            for k,(l,po,vi) in fila:
                for r in await p.evaluate("([l,p,v])=>testa(l,p,v)",[l,po,vi]):R.append((l,r))
                if k%200==0:print(k,flush=True)
        await asyncio.gather(*[anda(p) for p in P]);await b.close()
    par={}
    for l,r in R:par.setdefault((r[0],r[1]),[]).append((r[5],r[4],r[2],r[3],l))
    json.dump([[*k,*x] for k,g in par.items() for x in g],open('/tmp/av/atravessa.json','w'))
    for k,g in sorted(par.items()):
        g.sort(key=lambda x:-x[0]);print('\n==',k[1],'por cima de',k[0],len(g),'casos');vis=set();n=0
        for x in g:
            ch=(x[4].get(k[0]),x[4].get(k[1],''),x[2]);
            if ch in vis:continue
            vis.add(ch);n+=1;print(f'  {x[0]:5.2f}% {x[1]:5d} px  {x[2]:7s} {x[3]:5.2f} ',' '.join(f'{a}={b}' for a,b in x[4].items()))
            if n>=N:break
asyncio.run(main())
