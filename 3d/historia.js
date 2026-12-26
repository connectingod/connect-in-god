/* Motor das ilustrações em 3D que contam uma história (desde 26/12/2026: sonhos de Faraó, travessia do mar e Jericó).
   Junta o que as páginas anteriores repetiam: modos com a sua barra, câmera por pontos, história que anda sozinha, sol que acompanha a cena, multidão e textos.
   Uso, depois de B3.inicia: const H=historia(X,{...}); ... H.monta({...}).
   cfg: modos {id:{t (botão), barra (título da barra), nomes, guia (um texto por ponto), kc:[[ponto,[câmera],[alvo]],...], vel (pontos por segundo na história; sem vel, não anda sozinho), passo (pontos por segundo ao tocar na barra), largo (proporção para afastar a câmera), dentro:[a,b] (trecho em que a câmera não se afasta)}},
   inicio, poe(modo,q) desenha a cena no ponto q, foco(modo,q) -> [x,y,z,raio] da sombra, sol {dia:[x,y,z],noite:[x,y,z]}, chao(x,z) altura mínima da câmera, anima(dt,t) -> 0, 1, 2 ou 3 (como em passo), ver (texto do botão da história).
   Nas peças: md (modo), q (ponto), de/pa (câmera própria; sem elas, usa a do ponto). */
const historia=(X,cfg)=>{
 const {T,S,cam,ren,sol}=X,V3=T.Vector3,PI=Math.PI,calmo=matchMedia('(prefers-reduced-motion:reduce)').matches;
 const lin=(a,b,x)=>Math.min(1,Math.max(0,(x-a)/(b-a))),sua=(a,b,x)=>{const t=lin(a,b,x);return t*t*(3-2*t)},mi=(a,b,t)=>a+(b-a)*t,mv=(a,b,t)=>a.map((v,i)=>mi(v,b[i],t)),nrm=a=>{const n=Math.hypot(...a);return a.map(v=>v/n)};
 const MD=cfg.modos,v={},st={modo:cfg.inicio,noite:false,relogio:0};let alvo=0,auto=false,segue=false,espera=0,troca=false;for(const k in MD)v[k]=MD[k].ini||0;
 /* sol e sombra acompanham o pedaço da cena que está em foco */
 let foco=null;const poeSol=()=>{const [x,y,z,r]=foco,d=cfg.solDir?cfg.solDir(st.modo,v[st.modo],st.noite):cfg.sol[st.noite?'noite':'dia'],n=Math.hypot(...d),e=r*3.2/n;sol.position.set(x+d[0]*e,y+d[1]*e,z+d[2]*e);sol.target.position.set(x,y,z);if(!sol.target.parent)S.add(sol.target);sol.target.updateMatrixWorld();const k=sol.shadow.camera;if(k.right!==r){k.left=k.bottom=-r;k.right=k.top=r;k.near=r*.2;k.far=r*7;k.updateProjectionMatrix()}sol.shadow.normalBias=.018*r/6;sol.shadow.bias=-.0004};
 const focar=ja=>{const f=cfg.foco(st.modo,v[st.modo]);if(ja||!foco||f.some((a,i)=>Math.abs(a-foco[i])>.05)){foco=f;poeSol()}};
 const poe=()=>{cfg.poe(st.modo,v[st.modo]);focar(!!cfg.solDir);ren.shadowMap.needsUpdate=true};
 /* câmera: curva que passa pelos pontos de kc; em tela em pé, afasta um pouco */
 const cr=(a,b,c,d,t0,t1,t2,t3,t)=>{const m1=(c-a)/(t2-t0),m2=(d-b)/(t3-t1),h=t2-t1,u=(t-t1)/h,u2=u*u,u3=u2*u;return(2*u3-3*u2+1)*b+(u3-2*u2+u)*h*m1+(-2*u3+3*u2)*c+(u3-u2)*h*m2};
 const estr=(a=.95)=>cam.aspect<a?Math.min(1.75,(a/cam.aspect)**.85):1;
 const chao=(d)=>{if(cfg.chao)d[1]=Math.max(d[1],cfg.chao(d[0],d[2])+.5);return d};
 const camQ=(x=v[st.modo],m=st.modo)=>{const o=MD[m],KC=typeof o.kc==='function'?o.kc():o.kc;if(KC.length<2)return amp(KC[0][1],KC[0][2],o.largo);let i=0;while(i<KC.length-2&&KC[i+1][0]<=x)i++;const g=k=>KC[Math.max(0,Math.min(KC.length-1,k))],[A,B,C_,D]=[g(i-1),g(i),g(i+1),g(i+2)],t0=A===B?B[0]-.3:A[0],t3=D===C_?C_[0]+.3:D[0],f=(k,j)=>cr(A[k][j],B[k][j],C_[k][j],D[k][j],t0,B[0],C_[0],t3,Math.min(C_[0],Math.max(B[0],x))),pa=[0,1,2].map(j=>f(2,j)),s=o.dentro&&x>o.dentro[0]&&x<o.dentro[1]?1:estr(o.largo);return{de:chao([0,1,2].map(j=>pa[j]+(f(1,j)-pa[j])*s)),pa}};
 const amp=(de,pa,a)=>{const e=estr(a);return{pa,de:chao(de.map((q,i)=>pa[i]+(q-pa[i])*e))}},voa=(c,ms)=>X.voa(X.V(c.de),X.V(c.pa),ms);
 /* cena que anda (fila, barco): leva junto a câmera, o alvo e o voo em andamento; f(ponto) muda o ponto no lugar */
 const leva=f=>{const v=X.voo();if(v)[v.p0,v.t0,v.p1,v.t1].forEach(f);f(cam.position);f(X.ctl.target)};
 const marcaB=()=>{const b=$('b-hist');if(b){b.setAttribute('aria-pressed',auto);b.hidden=!MD[st.modo].vel}if(cfg.marca)cfg.marca()};
 const poeBarra=(m,n)=>{st.modo=m;const o=MD[m];BAR.t=o.barra;BAR.nomes=o.nomes;document.querySelector('.cob label').textContent=o.barra;$('cob').max=o.nomes.length-1;troca=true;X.barra(n);troca=false;marcaB()};
 /* leva a cena ao ponto n do modo m; ja: sem passar pelo meio */
 const vai=(m,n,ja)=>{auto=segue=false;const mudou=m!==st.modo;poeBarra(m,Math.round(n));alvo=n;if(calmo||mudou||ja)v[m]=n;poe()};
 const BAR={t:MD[cfg.inicio].barra,nomes:MD[cfg.inicio].nomes,inicio:v[cfg.inicio],muda(n){if(troca)return;alvo=n;if(calmo){v[st.modo]=n;poe()}voa(camQ(n),MD[st.modo].voo||1500)},toque(){auto=segue=false;if(X.peca())X.limpaPeca();setTimeout(()=>{X.mostra();marcaB()},0)}};
 const VISTAS={};for(const m in MD)VISTAS[m]={t:MD[m].t,vai(ms){if(X.barra)vai(m,m===st.modo?Math.round(alvo):Math.round(v[m]),m!==st.modo);voa(camQ(alvo,m),ms)}};
 const toca=()=>{const m=MD[st.modo].vel?st.modo:Object.keys(MD).find(k=>MD[k].vel),fim=MD[m].nomes.length-1;if(auto){auto=segue=false;alvo=Math.round(v[st.modo]);troca=true;X.barra(alvo);troca=false;marcaB();return}
  X.ver(m);if(calmo){vai(m,fim);voa(camQ(fim),900)}else{vai(m,0,1);alvo=fim;poe();voa(camQ(0),1200);auto=segue=true;espera=2.2}marcaB();X.mostra()};
 $('cena').addEventListener('pointerdown',e=>{if(e.target.tagName==='CANVAS')segue=false});
 const H={T,st,v,calmo,sua,lin,mi,mv,nrm,vai,poe,camQ,amp,voa,leva,estr,marcaB,poeSol:()=>foco&&poeSol(),refoca:()=>focar(true),anda:()=>auto||Math.abs(alvo-v[st.modo])>1e-4,alvo:()=>alvo,
  monta(o){const {tema,antes,botoes=[],...r}=o,ant=()=>{};void ant;
   X.ponto=(m,x)=>{vai(m,x,1);const c=camQ(x);cam.position.set(...c.de);X.ctl.target.set(...c.pa);X.pede(4)};
   X.monta({vistas:VISTAS,inicio:cfg.inicio,barra:BAR,giro:.05,...r,
    botoes:[{id:'b-hist',t:cfg.ver||'Ver a história',f:toca},...botoes],
    antes(id,p){vai(p.md,p.q||0,1);if(!p.de_)p.de_=p.de||0,p.pa_=p.pa||0;if(!p.de_){const c=camQ(p.q||0);p.de=c.de;p.pa=c.pa;p.k=1}else p.k=p.k||1.35;if(antes)antes(id,p)},
    intro:()=>{const n=X.nBarra(),m=MD[st.modo],g=m.guia[n];return{h:(m.titulos||m.nomes)[n],l:Array.isArray(g)?g:[g]}},
    tema(n){st.noite=n;tema(n);focar(true)},
    passo(dt,t){let r=0;st.relogio+=dt;const m=st.modo,o=MD[m];
     /* com Reduzir movimento o povo não é redesenhado a cada quadro: ao mexer a câmera, escolhe de novo o detalhe de cada pessoa */
     if(calmo&&X.turmas){const c=cam.position;if(!X.cU||X.cU.distanceTo(c)>.8){X.cU=(X.cU||c.clone()).copy(c);X.turmas.forEach(u=>u.L&&u.g.visible&&u.desenha(u.L,u.sS));r=2}}
     if(cfg.chao){const y=cfg.chao(cam.position.x,cam.position.z)+.35;if(cam.position.y<y)cam.position.y=y}
     if(auto&&espera>0)espera-=dt;else{const q=v[m],d=alvo-q;if(Math.abs(d)>1e-4){const k=Math.min(o.nomes.length-2,Math.floor(q)),e=auto?(o.vel[k]||o.vel[o.vel.length-1]):(o.passo||.42)*(Math.abs(d)>1.5?3.6:1);v[m]=Math.abs(d)<dt*e?alvo:q+Math.sign(d)*dt*e;poe();r=1;if(auto){const n=Math.min(o.nomes.length-1,Math.floor(v[m]+.3));if(n!==X.nBarra()){troca=true;X.barra(n);troca=false;X.mostra()}}}else if(auto){auto=segue=false;marcaB()}}
     if(auto&&segue&&espera<=0){const c=camQ();cam.position.set(...c.de);X.ctl.target.set(...c.pa);r=r||3}
     const a=cfg.anima?cfg.anima(dt,t):0;return r===1||a===1?1:r||a}})}};
 return H};

/* Figura pronta numa forma só, para repetir muitas vezes: assa(FG, fig, {pose, escala, tinta:{nome da parte: cor}, sem, olhos:0|1|2, mais:[formas com cor, em metros], corta:(nome,x,y,z) -> true tira o pedaço escondido (posições em pé, na unidade da escultura)}) */
const assa=(X,FG,fig,o={})=>{
 const {T}=X,b=FG.boneco(fig,{escala:o.escala||.88,sem:o.sem,pose:o.pose,dorme:true}),P=[],N=[],K=[],I=[],e=o.escala||.88,co=o.corta===sobManto&&o.sem&&o.sem.includes('tunicap')?sobPano:o.corta,v=new T.Vector3(),k=new T.Color();let base=0;
 const poe=(g,m,tin,es,fora)=>{const p=g.attributes.position,n=g.attributes.normal,c=g.attributes.color,nm=m?new T.Matrix4().copy(m).setPosition(0,0,0):null;for(let i=0;i<p.count;i++){v.fromBufferAttribute(p,i);if(m)v.applyMatrix4(m);P.push(v.x*es,v.y*es,v.z*es);v.fromBufferAttribute(n,i);if(nm)v.applyMatrix4(nm).normalize();N.push(v.x,v.y,v.z);if(c)K.push(c.getX(i)*tin.r,c.getY(i)*tin.g,c.getZ(i)*tin.b);else K.push(tin.r,tin.g,tin.b)}const x=g.index;for(let i=0;i<x.count;i+=3){const a=x.getX(i),b=x.getX(i+1),c=x.getX(i+2);if(fora&&fora(a)&&fora(b)&&fora(c))continue;I.push(a+base,b+base,c+base)}base+=p.count};
 for(const m of b.todos){if(/^(pisca|cilios)/.test(m.name))continue;const t=o.tinta&&(o.tinta[m.name]||o.tinta[m.name.replace(/[DE]$/,'')]);k.set(t||'#fff');const p0=fig.L[m.name].P,n0=fig.L[m.name].N;poe(m.geometry,m.parent===b.hc?b.hc.matrix:null,k,e,co&&(i=>co(m.name,p0[i*3],p0[i*3+1],p0[i*3+2],n0[i*3]*p0[i*3]+n0[i*3+2]*p0[i*3+2])))}
 if(fig.ME.olhos&&o.olhos!==0){const z=new T.Vector3(...fig.ME.frente),u=new T.Vector3(...fig.ME.cima),w=new T.Vector3().crossVectors(u,z),d=z.clone().addScaledVector(w,fig.ME.olhar[0]).addScaledVector(u,fig.ME.olhar[1]).normalize(),r=fig.ME.r,bola=(cr,esc,av,s1,s2)=>{for(const c of fig.ME.olhos){const g=new T.SphereGeometry(r*esc,s1,s2);g.translate(c[0]+d.x*r*av,c[1]+d.y*r*av,c[2]+d.z*r*av);k.set(cr);poe(g,b.hc.matrix,k,e)}};if(o.olhos===1)bola('#1d130d',.98,.05,6,5);else{bola('#f3ece0',1,0,12,9);bola(fig.ME.iris||'#46301e',.66,.42,10,7);bola('#0d0806',.40,.70,8,6)}}
 if(o.mais)for(const g of o.mais)poe(g.toNonIndexed&&!g.index?(g.setIndex([...Array(g.attributes.position.count).keys()]),g):g,null,k.set('#fff'),1);
 const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(P,3));g.setAttribute('normal',new T.Float32BufferAttribute(N,3));g.setAttribute('color',new T.Float32BufferAttribute(K,3));g.setIndex(I);g.computeBoundingSphere();g.st=b.st;return g};
/* no povo com manto, a túnica e o cinto que ficam por baixo dele não aparecem */
/* pele sempre escondida pela roupa (braço dentro da manga e orelha debaixo do pano): sem ela, nada atravessa o tecido nas poses */
const sobPano=(n,x,y,z)=>/^braco/.test(n)&&Math.abs(x)<.40||n==='cabeca'&&y>1.5&&y<1.76&&Math.abs(x)>.135&&z<.08;
/* f: menor que zero é o avesso do tecido; o avesso do manto sai, porque nas versões simples ele fura o lado de fora */
const sobManto=(n,x,y,z,f)=>sobPano(n,x,y,z)||n==='tunicap'&&f<0&&y<1.3||(n==='cinto'||n==='tunica'&&y<1.36&&(y<.8||Math.abs(x)<.195))&&Math.abs(Math.atan2(x/.22,z/.19))>1.12;
/* pés de quem anda: fase em radianos, a de 0 a 1, A tamanho do passo, ab abertura */
const pesQueAndam=(fase,a=1,A=.17,ab=.108)=>{const s=Math.sin(fase),c=Math.cos(fase),f=(l,c_,s_)=>[l*ab,.085+.09*a*Math.max(0,-s_),-.012+a*A*c_];return{pD:f(-1,c,s),pE:f(1,-c,-s),qD:[a*.5*Math.max(0,-s),0,0],qE:[a*.5*Math.max(0,s),0,0]}};
/* Multidão: tipos = [{perto:[quadros], meio:[quadros], longe:[quadros], fundo:[quadros]}], cada quadro uma forma de assa(). desenha(L) com L = [{x,y,z,ry,t (tipo),f (quadro),e (escala)}]; escolhe o detalhe pela distância da câmera */
const multidao=(X,tipos,n,o={})=>{
 const {T,S,cam}=X,mt=o.mat||X.mat({vertexColors:true,roughness:.86,envMapIntensity:.5,side:T.DoubleSide}),NV=['perto','meio','longe','fundo'],D=[...(o.dist||[6,14,36]),1e9,1e9],g=new T.Group();(o.pai||S).add(g);
 const M=tipos.map(t=>NV.map((nv,i)=>(t[nv]||(i>2?t.longe||t.meio:t.meio)).map(ge=>{const m=new T.InstancedMesh(ge,mt,i===0?Math.min(n,o.maxPerto||60):n);m.count=0;m.frustumCulled=false;m.castShadow=i<2;m.receiveShadow=true;m.userData.passa=1;g.add(m);return m})));
 const so=new T.InstancedMesh(new T.CircleGeometry(.36,10).rotateX(-Math.PI/2),new T.MeshBasicMaterial({color:o.sombra||0x3a2c1a,transparent:true,opacity:.30,depthWrite:false}),n);so.frustumCulled=false;so.userData.passa=1;g.add(so);
 const d=new T.Object3D(),o_={g,M,so,desenha(L,semSombra){o_.L=L;o_.sS=semSombra;for(const a of M)for(const b of a)for(const m of b)m.count=0;let k=0;const c=cam.position;
   for(const p of L){const r=Math.hypot(p.x-c.x,(p.y||0)-c.y,p.z-c.z);let i=r<D[0]?0:r<D[1]?1:r<D[2]?2:3,q=M[p.t][i],m=q[p.f%q.length];if(i===0&&m.count>=m.instanceMatrix.count)q=M[p.t][1],m=q[p.f%q.length];d.position.set(p.x,p.y||0,p.z);d.rotation.set(0,p.ry||0,0);d.scale.setScalar(p.e||1);d.updateMatrix();m.setMatrixAt(m.count++,d.matrix);if(!semSombra&&k<n){d.position.y+=.02;d.updateMatrix();so.setMatrixAt(k++,d.matrix)}}
   so.count=k;so.instanceMatrix.needsUpdate=true;for(const a of M)for(const b of a)for(const m of b)if(m.count)m.instanceMatrix.needsUpdate=true}};(X.turmas=X.turmas||[]).push(o_);return o_};
