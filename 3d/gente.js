/* Pessoas das ilustrações em 3D, com corpo, roupa e mãos na posição pedida (desde os objetos citados por Jesus).
   Uso: const G=gente(B3); G.figura({...}) devolve uma forma única em metros, virada para +x, com os pés (ou o chão) em y = 0 e a mão direita em +z.
   Opções: h (altura, 1.7), mulher, pose 'pe' | 'banco' | 'chao' | 'joelhos', ass (altura do banco), cor (túnica), manto, veu, cabelo, barba, faixa, pele,
   lean (tronco para a frente, em radianos), md e me ([x,y,z] das mãos direita e esquerda), yaw e pitch (cabeça), ry (tronco girado), anda (passo). */
function gente(X){
 const {T,junta,liga,loft}=X,V=(...a)=>new T.Vector3(...a),bo=new T.SphereGeometry(1,16,12),b2=new T.SphereGeometry(1,8,6),EY=V(0,1,0);
 const el=(c,x,y,z,a,b,d,r)=>[bo,c,[x,y,z],r||0,[a,b,d]],e2=(c,x,y,z,a,b,d,r)=>[b2,c,[x,y,z],r||0,[a,b,d]];
 const qE=(x,y,z)=>new T.Quaternion().setFromEuler(new T.Euler(x,y,z));
 /* leva uma lista de peças para outro lugar e giro */
 const poe=(L,p,q)=>L.map(([g,c,a=[0,0,0],r,e,k])=>{const v=V(...a).applyQuaternion(q).add(V(...p)),n=q.clone().multiply(k||qE(...(r||[0,0,0])));return [g,c,v.toArray(),0,e,n]});
 /* pano com pregas: linhas [y, raio x, raio z, força da prega, desvio em x] */
 const pano=(R,n=40,a0=0,a1=6.2832,pr=11,fase=0)=>{const P=[],I=[],ch=a1-a0>6.28;R.forEach(([y,rx,rz,f=0,dx=0])=>{for(let i=0;i<=n;i++){const a=a0+(a1-a0)*i/n,k=1+f*(Math.sin(a*pr+fase)*.7+Math.sin(a*pr*1.7+1+fase)*.3);P.push(dx+Math.cos(a)*rx*k,y,Math.sin(a)*rz*k)}});
  for(let j=0;j<R.length-1;j++)for(let i=0;i<n;i++){const a=j*(n+1)+i,b=a+n+1;I.push(a,b,a+1,a+1,b,b+1)}const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(P,3));g.setIndex(I);g.computeVertexNormals();
  if(ch){const N=g.attributes.normal;for(let j=0;j<R.length;j++){const a=j*(n+1),b=a+n,v=V(N.getX(a)+N.getX(b),N.getY(a)+N.getY(b),N.getZ(a)+N.getZ(b)).normalize();N.setXYZ(a,v.x,v.y,v.z);N.setXYZ(b,v.x,v.y,v.z)}}return g};
 const esc=(c,k)=>{const a=new T.Color(c);a.multiplyScalar(k);return a};
 const figura=(o={})=>{const {h=1.7,mulher,pose='pe',ass=.45,cor='#d9ccb0',manto,veu,cabelo='#2b1d14',barba,faixa='#7a4a28',pele='#b98459',lean=0,yaw=0,pitch=0,ry=0,anda=0}=o,L=[],cE=esc(cor,.86);
  /* quadril: ponto de onde sai o tronco */
  let Q=[0,.94,0];
  if(pose==='pe'){L.push([pano([[.035,.205,.225,.085],[.3,.178,.205,.075],[.6,.158,.19,.05],[.85,.145,.182,.025],[.99,.13,.172,.01],[1.03,.12,.16,0]]),cor]);
   for(const s of[-1,1]){const x=.1+s*anda*.5;L.push(el(pele,x+.03,.045,s*.085,.1,.042,.045),e2('#5d3d25',x+.02,.018,s*.085,.12,.018,.055),e2('#5d3d25',x+.05,.075,s*.085,.02,.02,.05))}}
  else if(pose==='banco'){Q=[-.04,ass+.1,0];for(const s of[-1,1]){L.push([loft([[-.08,ass+.09,s*.07,.1,.11],[.14,ass+.1,s*.1,.1,.105],[.34,ass+.09,s*.125,.09,.095],[.425,ass+.01,s*.13,.088,.09],[.42,ass*.55,s*.13,.085,.092],[.4,.1,s*.13,.09,.105]],22,14),cor],el(pele,.47,.045,s*.13,.1,.042,.045),e2('#5d3d25',.46,.018,s*.13,.12,.018,.055))}
   L.push(el(cor,.16,ass+.085,0,.26,.085,.15),[loft([[.4,ass+.03,0,.07,.13],[.445,ass*.72,0,.05,.16],[.44,ass*.4,0,.045,.17],[.42,.1,0,.05,.19]],12,14),cor],el(cor,-.07,ass+.07,0,.15,.12,.19))}
  else if(pose==='joelhos'){Q=[-.06,.42,0];L.push([loft([[.33,.1,0,.05,.12],[.26,.13,0,.115,.19],[.1,.2,0,.17,.225],[-.05,.31,0,.17,.21],[-.07,.42,0,.14,.185]],20,18),cor],el(cor,-.2,.1,0,.24,.1,.19),el(cE,-.02,.05,0,.38,.05,.23));for(const s of[-1,1])L.push(el(pele,-.42,.05,s*.08,.08,.04,.04))}
  else{Q=[-.1,.16,0];L.push(el(cor,.06,.12,0,.31,.13,.33),el(cor,.18,.15,.2,.2,.1,.13,[0,.5,0]),el(cor,.18,.15,-.2,.2,.1,.13,[0,-.5,0]),el(pele,.33,.06,.1,.06,.04,.05),el(pele,.33,.06,-.1,.06,.04,.05))}
  /* tronco: inclina no quadril */
  const qT=qE(0,ry,0).multiply(qE(0,0,-lean)),em=(x,y,z)=>V(x,y,z).applyQuaternion(qT).add(V(...Q)),aT=(x,y,z)=>em(x,y,z).toArray(),fm=mulher?.93:1;
  const tr=[loft([[0,-.06,0,.132,.172*fm],[.004,.06,0,.12,.158*fm],[.012,.2,0,.128,.172*fm],[.012,.34,0,.128,.195*fm],[0,.43,0,.105,.19*fm],[-.006,.475,0,.075,.12],[-.004,.5,0,.056,.062]],26,20),cor],be=[new T.TorusGeometry(.142*fm,.02,6,28),faixa,[0,.075,0],[Math.PI/2,0,0],[.9,1.18,1.3]];
  L.push(...poe([tr,be,el(pele,.012,.525,0,.052,.075,.052)],Q,qT));
  if(manto){const mt=[[-.04,.142,.19,.03,.0],[.12,.14,.182,.03,0],[.28,.146,.198,.02,0],[.4,.128,.205,.01,0],[.46,.095,.17,0,0],[.492,.072,.095,0,0]];L.push(...poe([[pano(mt,34,1.05,5.23,9,.6),manto]],Q,qT));
   if(pose==='pe')L.push([pano([[.2,.215,.235,.08,-.012],[.5,.19,.215,.06,-.008],[.8,.162,.2,.04,0],[.93,.146,.194,.03,0]],34,1.05,5.23,9,.6),manto]);
   else L.push(el(manto,Q[0]-.1,Q[1]-.02,0,.16,.12,.23));
   L.push(...poe([[loft([[.095,.47,-.1,.02,.05],[.135,.36,-.05,.022,.055],[.145,.22,.03,.022,.055],[.14,.08,.11,.02,.05]],14,10),manto]],Q,qT))}
  /* braços: dois ossos até a mão pedida */
  const md=o.md||(pose==='pe'?[.07,.79,.27]:[Q[0]+.3,Q[1]+.1,.12]),me=o.me||(pose==='pe'?[.07,.79,-.27]:[Q[0]+.3,Q[1]+.1,-.12]);
  for(const [s,t] of[[1,md],[-1,me]]){const S=em(0,.415,s*.17*fm),A=V(...t),D=A.clone().sub(S);let d=D.length();const a=.285,b=.265;if(d>a+b-.012){D.multiplyScalar((a+b-.012)/d);A.copy(S).add(D);d=D.length()}const u=D.clone().normalize(),m=(a*a-b*b+d*d)/(2*d),al=Math.sqrt(Math.max(0,a*a-m*m)),p=V(-.35,-1,s*.75);p.addScaledVector(u,-p.dot(u)).normalize();const C=S.clone().addScaledVector(u,m).addScaledVector(p,al),w=C.clone().lerp(A,.62),pu=C.clone().lerp(A,.94);
   L.push(el(cor,...S.toArray(),.076,.07,.072),liga(S.toArray(),C.toArray(),.07,.062,cor,12),el(cor,...C.toArray(),.063,.063,.063),liga(C.toArray(),w.toArray(),.061,.07,cor,12),liga(C.toArray(),pu.toArray(),.038,.027,pele,8));
   const f=A.clone().sub(C).normalize(),q=new T.Quaternion().setFromUnitVectors(EY,f);L.push([bo,pele,A.toArray(),0,[.026,.052,.042],q],[b2,pele,A.clone().add(V(0,.018,-s*.03)).toArray(),0,[.013,.034,.014],q])}
  /* cabeça */
  const H=[],esq='#1d130d';H.push(el(pele,.012,.1,0,.088,.112,.08),el(pele,.045,.045,0,.052,.05,.055),[new T.ConeGeometry(.0175,.052,8),pele,[.102,.092,0],[0,0,-.32],[1.1,1,.9]],e2(pele,.103,.072,0,.017,.0125,.019));
  for(const s of[-1,1])H.push(e2('#f5efe6',.081,.112,s*.034,.013,.0095,.0155),e2(esq,.0905,.111,s*.0345,.006,.0078,.0072),e2(cabelo,.087,.132,s*.035,.011,.0052,.022,[s*.12,0,0]),e2(pele,.0,.092,s*.081,.02,.03,.012));
  H.push(e2(mulher?'#a5554a':'#9a5f4a',.092,.044,0,.008,.0065,.021));
  if(barba)H.push(el(barba,.045,.018,0,.06,.055,.062),e2(barba,.082,.056,0,.018,.009,.034),el(barba,.05,-.02,0,.042,.05,.044),...[-1,1].map(s=>el(barba,.02,.05,s*.062,.04,.055,.022)));
  if(veu){const cv=esc(veu,.9);H.push(el(veu,-.012,.128,0,.108,.108,.1),[loft([[-.045,.17,0,.07,.1],[-.085,.09,0,.05,.118],[-.092,-.03,0,.045,.135],[-.105,-.16,0,.04,mulher?.17:.15],[-.115,mulher?-.3:-.23,0,.03,mulher?.18:.15]],16,14),veu]);for(const s of[-1,1])H.push([loft([[.0,.17,s*.075,.05,.02],[-.01,.08,s*.098,.05,.018],[-.005,-.03,s*.105,.055,.018],[.01,-.13,s*.11,.05,.018]],10,8),cv]);
   if(!mulher)H.push([new T.TorusGeometry(.103,.0095,6,26),faixa,[-.01,.158,0],[Math.PI/2,.16,0],[1.02,.96,1]])}
  else H.push(el(cabelo,-.014,.122,0,.098,.104,.09),el(cabelo,-.05,.06,0,.06,.085,.082),e2(cabelo,.05,.178,0,.045,.03,.07));
  L.push(...poe(H,em(.002,.55,0).toArray(),qE(0,ry-yaw,0).multiply(qE(0,0,-(lean*.55+pitch)))));
  const g=junta(L),k=h/1.7;if(k!==1)g.scale(k,k,k);return g};
 return {figura,pano,poe}}
