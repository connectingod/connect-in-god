/* Base comum das ilustrações em 3D do Connect in God.
   A página define o modelo e chama, nesta ordem: B3.inicia({...}) e B3.monta({...}).
   Aberta dentro do app por il3dAbre (index.html), que passa window.CIG3D: tema, versículos e crédito da KJA e avisos de pronto ou falha.
   Sem o app em volta, funciona sozinha na Bíblia Livre. */
let APP=null;try{if(parent!==window&&parent.CIG3D)APP=parent.CIG3D}catch(e){}
if(APP){document.documentElement.classList.add('emb');if(APP.tema)document.documentElement.dataset.theme=APP.tema}
const $=i=>document.getElementById(i);
const falhou=m=>{if(APP)APP.falhou(m);else{const a=$('aviso');if(a)a.textContent=m==='3d'?'Este aparelho não consegue mostrar em 3D.':'Não deu para carregar. Confira a internet e abra de novo.'}};
const KJA=!!(APP&&APP.versos),TRAD=KJA?'KJA':'Bíblia Livre';
const C=.445,c=n=>n*C; /* côvado comum, em metros */

const B3={
/* cfg: nevoa [perto,longe], perto e longe (alcance da câmera), sol [x,y,z], sombra (meia largura da área com sombra) */
inicia(cfg){
 const T=window.THREE,cena=$('cena');let ren;
 try{ren=new T.WebGLRenderer({antialias:true,powerPreference:'high-performance'})}catch(e){falhou('3d');throw e}
 cena.prepend(ren.domElement);
 ren.setPixelRatio(Math.min(devicePixelRatio||1,2));ren.shadowMap.enabled=true;ren.shadowMap.type=T.PCFShadowMap;ren.shadowMap.autoUpdate=false;ren.toneMapping=T.ACESFilmicToneMapping;
 const S=new T.Scene(),cam=new T.PerspectiveCamera(46,1,cfg.perto||.12,cfg.longe||900);
 {const pm=new T.PMREMGenerator(ren);S.environment=pm.fromScene(new T.RoomEnvironment(),.04).texture;pm.dispose()}
 const s=cfg.sombra||30,sol=new T.DirectionalLight(0xfff0d2,3);sol.castShadow=true;sol.shadow.mapSize.set(2048,2048);
 Object.assign(sol.shadow.camera,{left:-s,right:s,top:s,bottom:-s,near:5,far:s*5});sol.shadow.bias=-.0006;sol.shadow.normalBias=.03*s/30;S.add(sol);
 const hemi=new T.HemisphereLight(0xdcecff,0xc9a36b,.75);S.add(hemi);S.fog=new T.Fog(0xcfe0ee,...cfg.nevoa);
 /* céu em degradê: a cor de baixo é a mesma da névoa, para o horizonte sumir */
 const gd=new T.SphereGeometry((cfg.longe||900)*.5,32,24),cor=new Float32Array(gd.attributes.position.count*3);gd.setAttribute('color',new T.Float32BufferAttribute(cor,3));
 const domo=new T.Mesh(gd,new T.MeshBasicMaterial({vertexColors:true,side:T.BackSide,fog:false,depthWrite:false}));domo.renderOrder=-1;domo.userData.passa=1;S.add(domo);domo.onBeforeRender=()=>{};this.domo=domo;
 const a=new T.Color(),b=new T.Color(),m=new T.Color();
 const pintaCeu=(h,z)=>{a.set(h);b.set(z);const p=gd.attributes.position,k=gd.attributes.color,R=gd.parameters.radius;for(let i=0;i<p.count;i++){const t=Math.min(1,Math.max(0,(p.getY(i)/R-.02)*1.7))**.7;m.copy(a).lerp(b,t);k.setXYZ(i,m.r,m.g,m.b)}k.needsUpdate=true;S.fog.color.copy(a)};

 /* ---- ajudantes ---- */
 const tela=(w,h,f,rx=1,ry=1)=>{const k=document.createElement('canvas');k.width=w;k.height=h;f(k.getContext('2d'),w,h);const t=new T.CanvasTexture(k);t.colorSpace=T.SRGBColorSpace;t.wrapS=t.wrapT=T.RepeatWrapping;t.repeat.set(rx,ry);t.anisotropy=8;return t};
 let semente=7;const ale=()=>(semente=(semente*16807)%2147483647)/2147483647;
 const graos=(g,w,h,n,cs,op)=>{for(let i=0;i<n;i++){g.globalAlpha=op*ale();g.fillStyle=cs[i%cs.length];g.fillRect(ale()*w,ale()*h,1+ale()*2.5,1+ale()*2.5)}g.globalAlpha=1};
 /* tecido listrado azul, púrpura, carmesim e linho, com querubins bordados quando q é verdadeiro */
 const querubim=(g,x,y,s,cr)=>{g.save();g.translate(x,y);g.scale(s,s);g.fillStyle=cr;g.beginPath();g.arc(0,-26,7,0,7);g.fill();g.beginPath();g.moveTo(-7,-17);g.lineTo(7,-17);g.lineTo(13,26);g.lineTo(-13,26);g.fill();for(const f of[-1,1]){g.beginPath();g.moveTo(f*5,-14);g.quadraticCurveTo(f*24,-44,f*42,-30);g.quadraticCurveTo(f*40,-6,f*16,10);g.quadraticCurveTo(f*14,-4,f*5,-6);g.fill()}g.restore()};
 const tecido=q=>(g,w,h)=>{const cs=['#23408e','#6b2a86','#b3202c','#efe6d2'],b=w/8;for(let i=0;i<8;i++){g.fillStyle=cs[i%4];g.fillRect(i*b,0,b+1,h)}g.fillStyle='rgba(226,178,72,.95)';for(let i=0;i<=8;i++)g.fillRect(i*b-1.5,0,3,h);for(const y of[10,h-16])g.fillRect(0,y,w,5);if(q)for(let i=0;i<4;i++)for(let j=0;j<2;j++)querubim(g,(i+.5)*w/4,h*(j?.74:.3),w/420*1.25,'#efc55f');graos(g,w,h,2600,['#000','#fff'],.09)};
 /* relevo de metal batido a martelo, para bumpMap */
 const martelo=(rx=1,ry=1)=>{const t=tela(256,256,(g,w,h)=>{g.fillStyle='#808080';g.fillRect(0,0,w,h);for(let i=0;i<420;i++){const x=ale()*w,y=ale()*h,r=7+ale()*11;for(const dx of[-w,0,w])for(const dy of[-h,0,h]){const q=g.createRadialGradient(x+dx,y+dy,0,x+dx,y+dy,r);q.addColorStop(0,'rgba(40,40,40,.34)');q.addColorStop(.75,'rgba(150,150,150,.16)');q.addColorStop(1,'rgba(128,128,128,0)');g.fillStyle=q;g.fillRect(x+dx-r,y+dy-r,2*r,2*r)}}},rx,ry);t.colorSpace='';return t};
 const mat=o=>new T.MeshStandardMaterial(o);
 const malha=(g,mt,x=0,y=0,z=0,pai)=>{const o=new T.Mesh(g,mt);o.position.set(x,y,z);if(pai)pai.add(o);return o};
 const caixa=(w,h,d)=>new T.BoxGeometry(w,h,d),cil=(r1,r2,h,n=14)=>new T.CylinderGeometry(r1,r2,h,n);
 const somb=(o,cs=1,rs=1)=>{o.traverse(x=>{if(x.isMesh){x.castShadow=!!cs;x.receiveShadow=!!rs}});return o};
 /* muitas cópias da mesma peça: L = [x,y,z,ry,escala,rx,rz] */
 const inst=(g,mt,L,pai)=>{const o=new T.InstancedMesh(g,mt,L.length),d=new T.Object3D();L.forEach(([x,y,z,ry=0,e=1,rx=0,rz=0],i)=>{d.position.set(x,y,z);d.rotation.set(rx,ry,rz);d.scale.setScalar(e);d.updateMatrix();o.setMatrixAt(i,d.matrix)});o.computeBoundingSphere();pai.add(o);return o};
 const grupo=(id,pai=S)=>{const g=new T.Group();if(id)g.userData.id=id;pai.add(g);return g};
 /* textura no tamanho real: cada repetição cobre u x v metros, seja qual for o tamanho da peça */
 const uv=(g,u,v,ox=0,oy=0,vert)=>{const p=g.attributes.position,n=g.attributes.normal,t=g.attributes.uv;for(let i=0;i<p.count;i++){const nx=Math.abs(n.getX(i)),ny=Math.abs(n.getY(i)),nz=Math.abs(n.getZ(i));let a,b;if(ny>nx&&ny>nz){a=p.getX(i);b=p.getZ(i)}else if(nx>nz){a=p.getZ(i);b=p.getY(i)}else{a=p.getX(i);b=p.getY(i)}a+=ox;b+=oy;t.setXY(i,(vert?b:a)/u,(vert?a:b)/v)}return g};
 /* junta várias formas numa só, com cor por vértice: [forma, cor, [x,y,z], [rx,ry,rz], [sx,sy,sz]] */
 const junta=L=>{const P=[],N=[],K=[],I=[];let base=0;const v=new T.Vector3(),k=new T.Color(),d=new T.Object3D(),nm=new T.Matrix4();
  for(const [g,cr,p=[0,0,0],r=[0,0,0],e=[1,1,1],q] of L){d.position.set(...p);if(q)d.quaternion.copy(q);else d.rotation.set(...(r||[0,0,0]));d.scale.set(...(typeof e==='number'?[e,e,e]:e));d.updateMatrix();nm.copy(d.matrix).invert().transpose();k.set(cr);const gp=g.attributes.position,gn=g.attributes.normal;
   for(let i=0;i<gp.count;i++){v.fromBufferAttribute(gp,i).applyMatrix4(d.matrix);P.push(v.x,v.y,v.z);v.fromBufferAttribute(gn,i).transformDirection(nm);N.push(v.x,v.y,v.z);K.push(k.r,k.g,k.b)}
   if(g.index)for(let i=0;i<g.index.count;i++)I.push(g.index.getX(i)+base);else for(let i=0;i<gp.count;i++)I.push(i+base);base+=gp.count}
  const o=new T.BufferGeometry();o.setAttribute('position',new T.Float32BufferAttribute(P,3));o.setAttribute('normal',new T.Float32BufferAttribute(N,3));o.setAttribute('color',new T.Float32BufferAttribute(K,3));o.setIndex(I);return o};
 /* peça para junta(): cilindro de um ponto a outro */
 const eixoY=new T.Vector3(0,1,0);
 const liga=(p,q,r1,r2,cr,n=8)=>{const A=new T.Vector3(...p),D=new T.Vector3(...q).sub(A),h=D.length();return [cil(r2,r1,h,n),cr,A.clone().addScaledVector(D,.5).toArray(),0,1,new T.Quaternion().setFromUnitVectors(eixoY,D.normalize())]};
 /* entalhes em tons de cinza, para map e bumpMap: petala, palmeta, roseta e palmeira */
 const petala=(g,x,y,a,l,w)=>{g.save();g.translate(x,y);g.rotate(a);g.beginPath();g.moveTo(0,0);g.quadraticCurveTo(w,-l*.55,0,-l);g.quadraticCurveTo(-w,-l*.55,0,0);g.fill();g.stroke();g.restore()};
 const pinc=(g,e)=>{g.fillStyle='#fff';g.strokeStyle='#4a4a4a';g.lineWidth=e;g.lineJoin='round'};
 const palmeta=(g,x,y,s,n=9)=>{pinc(g,s*.035);for(const k of[...Array(n).keys()].sort((a,b)=>Math.abs(b-(n-1)/2)-Math.abs(a-(n-1)/2))){const a=(k/(n-1)-.5)*2.7;petala(g,x,y,a,s*(1-.22*Math.abs(a)/1.35),s*.17)}for(const f of[-1,1]){g.beginPath();g.arc(x+f*s*.2,y+s*.07,s*.13,0,7);g.fill();g.stroke()}};
 const roseta=(g,x,y,r)=>{pinc(g,r*.07);for(let k=0;k<10;k++)petala(g,x,y,k*.6283,r,r*.24);g.beginPath();g.arc(x,y,r*.24,0,7);g.fill();g.stroke()};
 const palmeira=(g,x,y,h)=>{pinc(g,h*.012);const t=h*.055;g.beginPath();g.moveTo(x-t*1.25,y);g.lineTo(x-t*.8,y-h*.62);g.lineTo(x+t*.8,y-h*.62);g.lineTo(x+t*1.25,y);g.closePath();g.fill();g.stroke();for(let i=1;i<9;i++){g.beginPath();g.moveTo(x-t*1.2,y-h*.069*i);g.quadraticCurveTo(x,y-h*.069*i+t*.8,x+t*1.2,y-h*.069*i);g.stroke()}for(const k of[-4,4,-3,3,-2,2,-1,1,0]){const a=k*.44;petala(g,x,y-h*.62,a,h*(.38-.02*Math.abs(k)),h*.05)}for(const f of[-1,1]){g.beginPath();g.arc(x+f*t*1.7,y-h*.58,t*.9,0,7);g.fill();g.stroke()}};
 const fundoE=(g,w,h,c='#a9a9a9')=>{g.fillStyle=c;g.fillRect(0,0,w,h);graos(g,w,h,w*h/90,['#8d8d8d','#c4c4c4'],.3)};
 const moldura=(g,w,h,e)=>{g.lineWidth=e;g.strokeStyle='#fff';g.strokeRect(e*.6,e*.6,w-e*1.2,h-e*1.2);g.lineWidth=e*.22;g.strokeStyle='#4a4a4a';g.strokeRect(e*1.25,e*1.25,w-e*2.5,h-e*2.5)};
 /* corpo liso por seções: [x,y,z,raio vertical,raio lateral] ao longo de uma curva */
 const loft=(P,n=18,m=16)=>{const V=T.Vector3,c=new T.CatmullRomCurve3(P.map(p=>new V(p[0],p[1],p[2]))),R=new T.CatmullRomCurve3(P.map(p=>new V(p[3],p[4],0))),Q=[],I=[],Z=new V(0,0,1),N=new V(),L=new V();
  for(let j=0;j<=n;j++){const u=j/n,p=c.getPoint(u),t=c.getTangent(u),r=R.getPoint(u);N.crossVectors(Z,t).normalize();L.crossVectors(t,N).normalize();for(let i=0;i<m;i++){const a=i/m*6.28319,q=p.clone().addScaledVector(N,Math.cos(a)*r.x).addScaledVector(L,Math.sin(a)*r.y);Q.push(q.x,q.y,q.z)}}
  for(let j=0;j<n;j++)for(let i=0;i<m;i++){const a=j*m+i,b=j*m+(i+1)%m;I.push(a,b,a+m,b,b+m,a+m)}
  const pt=[c.getPoint(0),c.getPoint(1)],k=Q.length/3;for(const p of pt)Q.push(p.x,p.y,p.z);for(let i=0;i<m;i++){const b=(i+1)%m;I.push(k,b,i,k+1,n*m+i,n*m+b)}
  const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(Q,3));g.setIndex(I);g.computeVertexNormals();
  /* vira as faces se tiverem saído para dentro */
  const nn=g.attributes.normal,meio=Math.floor(n/2),p=c.getPoint(meio/n),i0=meio*m;if((Q[i0*3]-p.x)*nn.getX(i0)+(Q[i0*3+1]-p.y)*nn.getY(i0)+(Q[i0*3+2]-p.z)*nn.getZ(i0)<0){for(let i=0;i<I.length;i+=3){const a=I[i];I[i]=I[i+1];I[i+1]=a}g.setIndex(I);g.computeVertexNormals()}
  return g};
 /* junta várias formas do mesmo material, guardando a textura (uv) */
 const une=L=>{const P=[],N=[],U=[],I=[];let b=0;for(const g of L){P.push(...g.attributes.position.array);N.push(...g.attributes.normal.array);U.push(...g.attributes.uv.array);const n=g.attributes.position.count;if(g.index)for(const i of g.index.array)I.push(i+b);else for(let i=0;i<n;i++)I.push(i+b);b+=n}
  const o=new T.BufferGeometry();o.setAttribute('position',new T.Float32BufferAttribute(P,3));o.setAttribute('normal',new T.Float32BufferAttribute(N,3));o.setAttribute('uv',new T.Float32BufferAttribute(U,2));o.setIndex(I);return o};
 return Object.assign(this,{T,cena,ren,S,cam,sol,hemi,pintaCeu,cfg,tela,tecido,martelo,ale,graos,mat,malha,caixa,cil,somb,inst,grupo,uv,junta,liga,loft,une,entalhes:{petala,pinc,palmeta,roseta,palmeira,fundo:fundoE,moldura}})
},

/* cfg: titulo, ref, livro, versos, pecas {id:{n,m,v,r,p,de,pa,...}} (v de outro livro: '58/9:4' com ref:'Hebreus 9:4'), cotas {id:{t,p,on()}}, vistas {id:{t,dentro,vai()}}, inicio (vista),
   botoes [{id,t,on,f}], barra {t,nomes,muda(n),inicio}, intro(vista) -> {h,l:[...]}, texto(vista) -> peça {n,m,v,r} para mostrar quando nenhuma está escolhida (opcional), passo(dt,t) -> 0 parado, 1 mudou (refaz a sombra), 3 mudou (sem refazer a sombra), 2 só animação contínua,
   antes(peca) para preparar a cena, tema(escuro), toca(ponto) -> false para ignorar um toque em parte escondida */
monta(cfg){
 const this_=this,{T,cena,ren,S,cam,sol,hemi}=this,P=cfg.pecas,versos=KJA?APP.versos:cfg.versos,V=a=>new T.Vector3(...a);
 const el=(t,k,x)=>{const o=document.createElement(t);if(k)o.className=k;if(x!=null)o.textContent=x;return o};
 /* partes da tela */
 cena.insertAdjacentHTML('beforeend','<div id="nomes"></div><h1></h1><div class="lig"></div><div class="vis" role="group" aria-label="Ponto de vista"></div>');cena.append($('aviso'));
 cena.querySelector('h1').append(cfg.titulo,el('small','',cfg.ref));
 const bt=(t,d,k)=>{const b=el('button','',t);if(d)b.dataset[d]=k;b.setAttribute('aria-pressed','false');return b};
 const vis=cena.querySelector('.vis'),lig=cena.querySelector('.lig'),nomesEl=$('nomes');
 Object.entries(cfg.vistas).forEach(([k,v])=>vis.append(bt(v.t,'v',k)));
 let nomes=true;const bn=bt('Nomes');bn.setAttribute('aria-pressed','true');bn.onclick=()=>{nomes=!nomes;bn.setAttribute('aria-pressed',nomes);pede()};lig.append(bn);
 cfg.botoes.forEach(b=>{const o=bt(b.t);o.id=b.id;o.onclick=()=>b.f(o);if(b.dentro)o.hidden=true;lig.append(o)});
 const painel=el('section');painel.id='painel';painel.setAttribute('aria-label','Controles');
 painel.innerHTML='<div class="cob"><label for="cob"></label><output id="cob-t" for="cob"></output><input id="cob" type="range" min="0" step="1" value="0"></div><div id="pecas" role="group" aria-label="Peças"></div><div id="info" aria-live="polite"></div>';
 cena.after(painel);painel.querySelector('label').textContent=cfg.barra.t;$('cob').max=cfg.barra.nomes.length-1;
 Object.entries(P).forEach(([k,q])=>{if(!q.solta)$('pecas').append(bt(q.n,'p',k));if(q.p){const b=bt(q.n,'p',k);b.tabIndex=-1;b.removeAttribute('aria-pressed');nomesEl.append(b)}});
 Object.entries(cfg.cotas||{}).forEach(([k,q])=>{const o=el('span','cota',q.t);o.dataset.c=k;nomesEl.append(o)});

 /* câmera */
 const ctl=new T.OrbitControls(cam,ren.domElement);ctl.enableDamping=true;ctl.dampingFactor=.09;ctl.zoomSpeed=.9;
 let vista='',peca='',sujo=6,voo=null,girando=!matchMedia('(prefers-reduced-motion:reduce)').matches,fechado=false;
 const pede=(n=2)=>{sujo=Math.max(sujo,n)},para=()=>{girando=false};
 const lim=cfg.zoom||[.9,78];
 const modo=d=>{ctl.enablePan=!d;ctl.enableZoom=!d;ctl.rotateSpeed=d?-.32:.75;ctl.minDistance=d?.01:lim[0];ctl.maxDistance=d?1:lim[1];ctl.maxPolarAngle=d?2.5:(cfg.polar||1.53)};
 const voa=(p,t,ms=1000)=>{voo={p0:cam.position.clone(),t0:ctl.target.clone(),p1:p,t1:t,i:performance.now(),ms};pede()};
 const olha=(p,dir,ms)=>{const a=V(p);voa(a,a.clone().add(V(dir).normalize().multiplyScalar(.3)),ms)};
 const emPe=()=>cam.aspect<1.15,folga=(a=1.35)=>cam.aspect<a?Math.min(2.2,(a/cam.aspect)**.9):1;
 const ver=(v,ms)=>{vista=v;peca='';para();const q=cfg.vistas[v];modo(!!q.dentro);q.vai(ms);marca();mostra()};
 const escolhe=id=>{const q=P[id];if(!q)return;para();peca=id;if(cfg.antes)cfg.antes(id,q);vista='';modo(false);
  const t=V(q.pa),p=V(q.de),k=q.perto?1:Math.min(q.k||9,folga());voa(t.clone().add(p.sub(t).multiplyScalar(k)),t);marca();mostra()};
 let nBarra=0;const barra=n=>{nBarra=n;const i=$('cob');i.value=n;i.style.setProperty('--p',n/(cfg.barra.nomes.length-1)*100+'%');i.setAttribute('aria-valuetext',cfg.barra.nomes[n]);$('cob-t').textContent=cfg.barra.nomes[n];cfg.barra.muda(n);pede()};
 function marca(){document.querySelectorAll('[data-v]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.v===vista));
  $('pecas').querySelectorAll('button').forEach(b=>{const s=b.dataset.p===peca;b.setAttribute('aria-pressed',s);if(s)b.parentElement.scrollTo({left:b.offsetLeft-b.parentElement.offsetLeft-60,behavior:'smooth'})});
  const d=!!(cfg.vistas[vista]||{}).dentro;cfg.botoes.forEach(b=>{$(b.id).hidden=b.dentro?!d:b.fora?d:false})}
 function mostra(){const q=P[peca]||(cfg.texto?cfg.texto(vista):null),i=$('info');i.replaceChildren();i.scrollTop=0;
  if(!q){const x=cfg.intro(vista);i.append(el('h2','',x.h),...x.l.map(t=>el('p','rec',t)));return}
  i.append(el('h2','',q.n),el('p','md',q.m));if(q.v)i.append(el('cite','',(q.ref||cfg.livro+' '+q.v)+' · '+TRAD),el('blockquote','',versos[q.v]));i.append(el('p','rec',q.r));if(KJA&&q.v&&APP.credito)i.append(el('p','kcr',APP.credito))}
 document.addEventListener('click',e=>{const p=e.target.closest('[data-p]'),v=e.target.closest('[data-v]');if(p)escolhe(p.dataset.p);if(v)ver(v.dataset.v)});
 $('cob').addEventListener('input',e=>{para();if(cfg.barra.toque)cfg.barra.toque(+e.target.value);barra(+e.target.value)});

 /* tocar numa peça da cena */
 const raio=new T.Raycaster();let toque=null;
 ren.domElement.addEventListener('pointerdown',e=>{para();voo=null;toque=toque?{x:1e9,y:0}:{x:e.clientX,y:e.clientY};pede()});
 addEventListener('pointerup',e=>{const t=toque;toque=null;if(!t||e.target!==ren.domElement||Math.hypot(e.clientX-t.x,e.clientY-t.y)>7)return;
  const r=ren.domElement.getBoundingClientRect();raio.setFromCamera(new T.Vector2((e.clientX-r.left)/r.width*2-1,1-(e.clientY-r.top)/r.height*2),cam);
  for(const h of raio.intersectObjects(S.children,true)){let o=h.object,vi=true;for(let k=o;k;k=k.parent)if(!k.visible)vi=false;if(!vi||o.userData.passa||cfg.toca&&!cfg.toca(h))continue;while(o&&!o.userData.id)o=o.parent;if(o)escolhe(o.userData.id);break}});
 addEventListener('pointercancel',()=>{toque=null});ctl.addEventListener('change',()=>pede(3));

 /* tema: dia no claro, fim de tarde no escuro */
 const escuro=()=>(document.documentElement.dataset.theme||(matchMedia('(prefers-color-scheme:dark)').matches?'dark':'light'))==='dark';
 const tema=()=>{cfg.tema(escuro());ren.shadowMap.needsUpdate=true;pede()};
 new MutationObserver(tema).observe(document.documentElement,{attributes:true,attributeFilter:['data-theme']});matchMedia('(prefers-color-scheme:dark)').addEventListener('change',tema);
 const tam=()=>{const w=cena.clientWidth,h=cena.clientHeight;if(!w||!h)return;ren.setSize(w,h,false);cam.aspect=w/h;cam.fov=w<h*1.15?56:46;cam.updateProjectionMatrix();pede(3)};
 new ResizeObserver(tam).observe(cena);

 /* nomes por cima da cena, sem um cobrir o outro */
 const pv=new T.Vector3(),et=[...nomesEl.children];
 function rotula(){const w=cena.clientWidth,h=cena.clientHeight,U=[],dentro=!!(cfg.vistas[vista]||{}).dentro,lg=lig.getBoundingClientRect(),vs=vis.getBoundingClientRect(),cx=cena.getBoundingClientRect();
  const L=et.map(b=>{const id=b.dataset.p,q=id?P[id]:cfg.cotas[b.dataset.c],pos=typeof q.p==='function'?q.p():q.p;let on=!voo&&(id?nomes&&(q.on?q.on(dentro,id===peca):!dentro):q.on(peca));pv.set(...pos).project(cam);if(pv.z>1)on=false;return {b,on,x:(pv.x+1)/2*w,y:(1-pv.y)/2*h,z:pv.z,s:id?id===peca?2:q.pr?1:0:3}}).sort((a,b)=>b.s-a.s||a.z-b.z);
  for(const l of L){if(l.on){const lw=l.b.offsetWidth||80,lh=l.b.offsetHeight||30,seta=l.s===3?0:8,R=[l.x-lw/2,l.y-lh-seta,l.x+lw/2,l.y];
    const bate=(q)=>R[0]<q[2]+4&&R[2]>q[0]-4&&R[1]<q[3]+4&&R[3]>q[1]-4;
    if(R[0]<4||R[2]>w-4||R[1]<4||R[3]>h-4||(!APP&&R[1]<62&&R[0]<175)||bate([lg.left-cx.left,lg.top-cx.top,lg.right-cx.left,lg.bottom-cx.top])||bate([vs.left-cx.left,vs.top-cx.top,vs.right-cx.left,vs.bottom-cx.top])||U.some(bate))l.on=false;
    else{U.push(R);l.b.style.transform=`translate(${Math.round(R[0])}px,${Math.round(R[1])}px)`}}
   l.b.style.visibility=l.on?'visible':'hidden'}}

 /* celular simples: se os quadros seguidos demoram, baixa a nitidez e depois as sombras */
 let nivel=0,soma=0,conta=0,seguido=false,ultimo=0;
 const ritmo=ms=>{if(ms>400){soma=conta=0;return}soma+=ms;if(++conta<20)return;const m=soma/conta;soma=conta=0;if(m<42||nivel>2)return;nivel++;if(nivel<3)ren.setPixelRatio(Math.min(devicePixelRatio||1,nivel===1?1.4:1));else sol.castShadow=false;tam()};
 ren.domElement.addEventListener('webglcontextrestored',()=>location.reload());
 window.fim3d=()=>{fechado=true;ren.dispose();ren.forceContextLoss()};
 let ant=performance.now();
 function quadro(t){if(fechado)return;requestAnimationFrame(quadro);const real=t-ant,dt=Math.min(.05,real/1000);ant=t;
  if(girando&&!voo){const a=dt*(cfg.giro||.13),x=cam.position.x-ctl.target.x,z=cam.position.z-ctl.target.z;cam.position.x=ctl.target.x+x*Math.cos(a)-z*Math.sin(a);cam.position.z=ctl.target.z+x*Math.sin(a)+z*Math.cos(a);pede()}
  if(voo){const k=Math.min(1,(t-voo.i)/voo.ms),e=k<.5?4*k*k*k:1-(-2*k+2)**3/2;cam.position.lerpVectors(voo.p0,voo.p1,e);ctl.target.lerpVectors(voo.t0,voo.t1,e);if(k===1)voo=null;pede(3)}
  const r=cfg.passo?cfg.passo(dt,t):0;if(r===1)ren.shadowMap.needsUpdate=true;if(r===1||r===3)pede(3);
  if(ctl.update())pede(3);
  /* só desenha quando algo muda; animação contínua (água) vai a uns 30 quadros por segundo, para poupar bateria */
  if(sujo>0||(r===2&&t-ultimo>30)){if(sujo>0)sujo--;if(seguido)ritmo(real);seguido=true;ultimo=t;this_.domo.position.copy(cam.position);ren.render(S,cam);rotula()}else if(r!==2){seguido=false;soma=conta=0}}

 Object.assign(this,{ctl,voo:()=>voo,pede,para,voa,olha,ver,escolhe,barra,mostra,marca,folga,emPe,V,tema,vista:()=>vista,peca:()=>peca,nBarra:()=>nBarra,limpaPeca(){peca='';vista='';marca();mostra()}});
 tam();tema();barra(cfg.barra.inicio||0);const v0=cfg.inicio;cfg.vistas[v0].vai();cam.position.copy(voo.p1);ctl.target.copy(voo.t1);voo=null;vista=v0;modo(false);marca();mostra();
 $('aviso').remove();ren.shadowMap.needsUpdate=true;requestAnimationFrame(quadro);
 if(APP)requestAnimationFrame(()=>requestAnimationFrame(()=>APP.pronto()));
 addEventListener('keydown',e=>{if(e.key==='Escape'&&APP)APP.fecha()});
 for(const g of['gesturestart','gesturechange'])document.addEventListener(g,e=>e.preventDefault(),{passive:false});
 if(APP&&APP.peca)escolhe(APP.peca);
}};
