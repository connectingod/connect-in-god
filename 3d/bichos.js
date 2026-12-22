/* Animais e pessoas das ilustrações em 3D, feitos de formas simples, em metros, virados para +x, com os pés em y = 0.
   Uso: const B=bichos(B3); B.ovelha() devolve uma forma única, com cor por vértice (material com vertexColors). */
function bichos({T,junta,liga,caixa,cil}){
 const bola=new T.SphereGeometry(1,12,8),bolinha=new T.SphereGeometry(1,8,6),cone=new T.ConeGeometry(1,1,10),lata=new T.CylinderGeometry(1,1,1,10);
 const el=(cr,x,y,z,a,b,d,rz=0,ry=0,rx=0)=>[bola,cr,[x,y,z],[rx,ry,rz],[a,b,d]];
 const el2=(cr,x,y,z,a,b,d,rz=0,ry=0,rx=0)=>[bolinha,cr,[x,y,z],[rx,ry,rz],[a,b,d]];
 const co=(cr,x,y,z,r,h,rz=0,rx=0)=>[cone,cr,[x,y,z],[rx,0,rz],[r,h,r]];
 const PT='#17120f';
 /* quadrúpede: h altura no ombro, l comprimento do tronco, w largura, b altura do tronco; pc ponto do pescoço no corpo, cab ponto da cabeça */
 const quad=o=>{const {h,l,w,b,cor,perna=cor,casco='#2a211c',rp=.07*h,pe=.12*h,cab,rc,foc,ore=1,rabo=[.45,'fino'],barriga}=o,y=h-b/2,L=[];
  L.push(el(cor,0,y,0,l*.5,b*.5,w*.5),el(cor,l*.27,y+b*.05,0,l*.24,b*.53,w*.5),el(cor,-l*.29,y+b*.03,0,l*.23,b*.52,w*.51));
  if(barriga)L.push(el(barriga,0,y-b*.12,0,l*.43,b*.41,w*.47));
  for(const x of[l*.34,-l*.35])for(const z of[-w*.27,w*.27]){const jy=(h-b)*.55;L.push(liga([x,h-b*.55,z],[x+(x>0?0:-.04*h),jy,z],rp*1.35,rp*.95,perna),liga([x+(x>0?0:-.04*h),jy,z],[x,h*.05,z],rp*.92,rp*.72,perna),[lata,casco,[x+rp*.15,h*.03,z],0,[rp*1.02,h*.06,rp*1.02]])}
  const p0=[l*.36,h-b*.32,0];L.push(liga(p0,cab,pe*1.45,pe,cor,12),el2(cor,...p0,pe*1.5,pe*1.6,pe*1.35));
  const [cx,cy]=cab,rz=o.incl||-.35;L.push(el(cor,cx,cy,0,rc*1.12,rc,rc*.86,rz));
  if(foc){const fx=cx+Math.cos(rz)*rc*(.7+foc[0]*.5),fy=cy+Math.sin(rz)*rc*(.7+foc[0]*.5);L.push(el(foc[2]||cor,fx,fy,0,rc*foc[0],rc*foc[1],rc*foc[1]*.95,rz),el2(PT,fx+Math.cos(rz)*rc*foc[0]*.88,fy+Math.sin(rz)*rc*foc[0]*.88+rc*.08,0,rc*.16,rc*.13,rc*.22))}
  for(const s of[-1,1]){L.push(el2(PT,cx+rc*.55,cy+rc*.22,s*rc*.68,rc*.13,rc*.14,rc*.1));if(ore)L.push(el2(o.corOre||cor,cx-rc*.35,cy+rc*(.75+.35*ore),s*rc*.62,rc*.16,rc*.5*ore,rc*.24,.25,0,s*.45))}
  const r0=[-l*.5,h-b*.3,0];if(rabo){const [t,tp]=rabo,r1=[-l*.5-t*h*.18,h-b*.3-t*h*.75,0];if(tp==='fino')L.push(liga(r0,r1,h*.022,h*.016,cor,6),el2(o.tufo||perna,...r1,h*.035,h*.09,h*.035));if(tp==='cheio')L.push(el(cor,-l*.5-t*h*.35,h-b*.45,0,t*h*.5,h*.08,h*.08,.5));if(tp==='curto')L.push(el2(o.tufo||cor,-l*.52,h-b*.25,0,h*.06,h*.1,h*.06,-.4))}
  return L};
 const chifre=(cr,pts,r)=>pts.slice(1).map((p,i)=>liga(pts[i],p,r*(1-i/pts.length),r*(1-(i+1)/pts.length)+.002,cr,6));
 const par=(f)=>[-1,1].flatMap(s=>f(s));
 const Q={
  elefante(){const c='#8b8580',d='#76706c',h=2.7,L=[];L.push(el(c,-.1,1.85,0,1.42,.93,.85),el(c,.75,1.95,0,.7,.85,.78),el(c,-.95,1.85,0,.62,.86,.8));
   for(const x of[.85,-1.0])for(const z of[-.42,.42])L.push(liga([x,1.6,z],[x,.1,z],.3,.24,c,12),[lata,d,[x,.08,z],0,[.27,.16,.27]],...[-.12,0,.12].map(k=>el2('#cfc6b8',x+.24,.09,z+k,.05,.06,.05)));
   L.push(el(c,1.62,2.35,0,.56,.62,.5),el(c,1.5,2.75,0,.36,.26,.36));const t=[[2.05,2.2,0],[2.32,1.75,0],[2.4,1.2,0],[2.42,.7,0],[2.58,.4,0],[2.78,.42,0]];t.slice(1).forEach((p,i)=>L.push(liga(t[i],p,.22-i*.032,.19-i*.032,c,10),el2(c,...p,.19-i*.032,.19-i*.032,.19-i*.032)));
   for(const s of[-1,1])L.push(el(d,1.34,2.3,s*.72,.17,.68,.48,0,s*.5,s*.22),el2(PT,1.98,2.45,s*.36,.05,.06,.04),...chifre('#f3ead6',[[1.95,2.0,s*.27],[2.35,1.72,s*.36],[2.68,1.76,s*.36]],.075));
   L.push(liga([-1.5,2.2,0],[-1.72,1.35,0],.05,.03,c,6),el2(d,-1.73,1.3,0,.05,.14,.05));return junta(L)},
  girafa(){const c='#e3b565',m='#9a5a26',L=quad({h:2.55,l:1.75,w:.74,b:.98,cor:c,perna:'#ecc98a',rp:.09,pe:.15,cab:[1.95,3.72],rc:.17,foc:[1.15,.72,'#c99a55'],incl:-.45,rabo:[.4,'fino'],tufo:PT});
   L.push(liga([.75,2.5,0],[1.88,3.65,0],.25,.13,c,12));for(const s of[-1,1]){L.push(liga([1.86,3.85,s*.06],[1.84,4.02,s*.07],.025,.022,c,6),el2(PT,1.84,4.04,s*.07,.04,.04,.04));
    for(const [x,y,a,b] of[[-.62,2.25,.17,.16],[-.25,2.35,.16,.14],[.12,2.3,.17,.15],[.5,2.3,.16,.17],[-.45,1.98,.15,.13],[-.08,1.98,.16,.14],[.28,1.95,.16,.13],[.6,1.98,.12,.13],[-.75,1.95,.11,.13]]){const nx=x/.875,ny=(y-2.06)/.52,k=Math.sqrt(Math.max(.05,1-nx*nx*.75-ny*ny*.8));L.push(el2(m,x,y,s*.375*k,a,b,.035))}
    for(let i=0;i<5;i++){const t=.12+i*.18;L.push(el2(m,.75+1.13*t,2.5+1.15*t,s*(.235-.115*t),.1-.01*i,.11-.012*i,.03))}}return junta(L)},
  camelo(){const c='#c79a63',L=quad({h:1.75,l:1.65,w:.62,b:.8,cor:c,perna:'#b98a55',rp:.075,pe:.13,cab:[1.42,2.12],rc:.17,foc:[1.1,.78,'#b98a55'],incl:-.15,rabo:[.35,'fino'],ore:.45});
   L.push(el('#b5854e',-.08,1.83,0,.42,.4,.25),liga([.62,1.35,0],[1.08,1.38,0],.2,.16,c,10),liga([1.08,1.38,0],[1.36,2.06,0],.16,.11,c,10),el2(c,1.08,1.38,0,.17,.17,.16));return junta(L)},
  boi(c='#8a4f2b'){const L=quad({h:1.4,l:1.7,w:.68,b:.82,cor:c,rp:.08,pe:.19,cab:[1.12,1.32],rc:.21,foc:[1.0,.78,'#d9b48c'],incl:-.6,ore:.3,tufo:PT});L.push(...par(s=>[el2(c,1.02,1.42,s*.27,.05,.05,.13),...chifre('#efe3c6',[[1.1,1.5,s*.12],[1.14,1.6,s*.32],[1.2,1.78,s*.33]],.045)]));return junta(L)},
  jumento(){const c='#8f8a86',L=quad({h:1.15,l:1.2,w:.45,b:.52,cor:c,barriga:'#d8d2c8',rp:.05,pe:.11,cab:[.92,1.38],rc:.145,foc:[1.15,.72,'#e4ded4'],incl:-.7,ore:1.15,rabo:[.5,'fino'],tufo:PT});L.push(liga([.42,1.17,0],[.86,1.5,0],.04,.03,'#3a3431',6));return junta(L)},
  cavalo(){const c='#6b3d22',L=quad({h:1.5,l:1.55,w:.52,b:.66,cor:c,rp:.06,pe:.14,cab:[1.2,1.95],rc:.17,foc:[1.25,.7],incl:-.75,ore:.6,rabo:null});L.push(...[0,1,2,3,4].map(i=>el2(PT,.5+i*.15,1.62+i*.115,0,.12,.13,.05,.6)),el('#1c1512',-.86,1.0,0,.1,.42,.09,-.18));return junta(L)},
  leao(f){const c='#cf9a4e',L=quad({h:1.02,l:1.35,w:.44,b:.5,cor:c,perna:c,casco:c,rp:.062,pe:.14,cab:[.86,1.05],rc:.18,foc:[.75,.68,'#e9cfa2'],incl:-.12,ore:.28,rabo:[.75,'fino'],tufo:'#5d3517'});
   if(!f)L.push(el('#7a431b',.72,1.03,0,.2,.36,.33,.1),el('#8d5122',.6,.93,0,.26,.37,.3,.2));return junta(L)},
  urso(){const c='#4a3222',L=quad({h:1.02,l:1.4,w:.66,b:.72,cor:c,casco:PT,rp:.11,pe:.2,cab:[.9,1.0],rc:.22,foc:[.8,.55,'#7a5b40'],incl:-.2,ore:.25,rabo:null});return junta(L)},
  leopardo(){const c='#d6a24f',L=quad({h:.68,l:1.05,w:.32,b:.34,cor:c,casco:c,barriga:'#f0dcb4',rp:.045,pe:.09,cab:[.68,.76],rc:.125,foc:[.7,.62,'#f0dcb4'],incl:-.1,ore:.25,rabo:[1.0,'fino'],tufo:PT});for(const s of[-1,1])for(let i=0;i<13;i++){const x=-.42+(i*.37%.86),y=.44+(i*.23%.2);L.push(el2('#3a2413',x,y,s*.158*Math.sqrt(Math.max(.1,1-(x/.56)**2*.7-((y-.52)/.19)**2*.6)),.035,.03,.012))}return junta(L)},
  lobo(){const c='#7d7a77',L=quad({h:.72,l:.95,w:.28,b:.34,cor:c,barriga:'#cbc6bf',casco:c,rp:.04,pe:.09,cab:[.66,.86],rc:.12,foc:[1.1,.5,'#cbc6bf'],incl:-.12,ore:.7,rabo:[.6,'cheio']});return junta(L)},
  raposa(){const c='#c8602a',L=quad({h:.4,l:.6,w:.18,b:.2,cor:c,barriga:'#f1e4d6',perna:'#3a2219',casco:PT,rp:.024,pe:.055,cab:[.42,.5],rc:.08,foc:[1.15,.45,'#f1e4d6'],incl:-.12,ore:.9,rabo:[.9,'cheio']});return junta(L)},
  ovelha(){const l='#f2ead9',L=[el(l,0,.52,0,.42,.27,.25)];[[.28,.6,.1],[.25,.6,-.12],[-.28,.6,.1],[-.3,.58,-.1],[0,.7,0],[.12,.66,.14],[-.12,.66,-.14],[-.36,.5,0],[.36,.52,0],[.1,.42,.2],[-.15,.42,-.2],[-.12,.45,.2],[.14,.45,-.2]].forEach(([x,y,z])=>L.push(el2(l,x,y,z,.16,.15,.15)));
   for(const x of[.24,-.24])for(const z of[-.12,.12])L.push(liga([x,.36,z],[x,0,z],.038,.03,'#4d4139',6));L.push(liga([.34,.62,0],[.5,.74,0],.12,.09,l,8),el('#5a4c42',.56,.74,0,.13,.085,.075,-.5),el2(l,.49,.82,0,.08,.06,.08),...par(s=>[el2('#5a4c42',.48,.77,s*.11,.03,.03,.07),el2(PT,.6,.78,s*.06,.014,.016,.01)]));return junta(L)},
  cabra(c='#3b2f29'){const L=quad({h:.68,l:.78,w:.28,b:.34,cor:c,rp:.034,pe:.075,cab:[.56,.86],rc:.09,foc:[1.1,.62,'#a08a78'],incl:-.6,ore:.5,rabo:[.3,'curto']});L.push(...par(s=>chifre('#8d7a63',[[.54,.94,s*.035],[.46,1.1,s*.07],[.33,1.16,s*.1]],.024)),co('#cdbfae',.64,.68,0,.025,.12,Math.PI));return junta(L)},
  cervo(f){const c='#a8703c',L=quad({h:1.05,l:1.1,w:.36,b:.42,cor:c,barriga:'#e2c9a5',rp:.036,pe:.085,cab:[.86,1.4],rc:.11,foc:[1.15,.6,'#d9b98f'],incl:-.5,ore:.8,rabo:[.3,'curto'],tufo:'#f5ead9'});if(!f)L.push(...par(s=>[...chifre('#d8c3a0',[[.82,1.5,s*.05],[.74,1.72,s*.2],[.84,1.95,s*.3],[.86,2.1,s*.24]],.024),liga([.74,1.72,s*.2],[.9,1.82,s*.2],.014,.005,'#d8c3a0',5),liga([.84,1.95,s*.3],[.68,2.08,s*.34],.012,.004,'#d8c3a0',5)]));return junta(L)},
  gazela(){const c='#cf9352',L=quad({h:.68,l:.74,w:.24,b:.28,cor:c,barriga:'#fbf3e4',rp:.024,pe:.055,cab:[.58,.94],rc:.075,foc:[1.1,.55,'#f3e2c8'],incl:-.5,ore:.8,rabo:[.3,'curto'],tufo:PT});L.push(...par(s=>chifre('#4a3a2c',[[.56,1.0,s*.025],[.48,1.14,s*.06],[.5,1.28,s*.06]],.016)));return junta(L)},
  javali(){const c='#4b3d35',L=quad({h:.75,l:1.05,w:.42,b:.5,cor:c,casco:PT,rp:.045,pe:.17,cab:[.66,.56],rc:.17,foc:[1.0,.5,'#6d5a4e'],incl:-.15,ore:.5,rabo:[.3,'fino']});L.push(...par(s=>chifre('#f2ead6',[[.84,.47,s*.07],[.92,.5,s*.11],[.92,.58,s*.11]],.018)));return junta(L)},
  hipopotamo(){const c='#7b6a70',L=quad({h:1.4,l:2.5,w:1.1,b:1.08,cor:c,barriga:'#b38d8c',casco:'#5b4c50',rp:.17,pe:.38,cab:[1.55,1.05],rc:.4,foc:[1.05,.88,'#8d7779'],incl:-.12,ore:.18,rabo:[.2,'fino']});return junta(L)},
  rinoceronte(){const c='#8f8b87',L=quad({h:1.6,l:2.35,w:.98,b:1.02,cor:c,casco:'#5f5b58',rp:.15,pe:.34,cab:[1.5,1.15],rc:.32,foc:[1.15,.72],incl:-.35,ore:.4,rabo:[.3,'fino']});L.push(co('#d8cdb8',2.12,1.32,0,.09,.6,-.35),co('#d8cdb8',1.85,1.42,0,.07,.28,-.2));return junta(L)},
  coelho(){const c='#a58a70',L=[el(c,-.03,.12,0,.15,.11,.09),el(c,.12,.19,0,.075,.07,.06),el2('#fff',-.18,.13,0,.035,.035,.035)];for(const s of[-1,1])L.push(el2(c,.09,.31,s*.03,.016,.09,.026,.2),el2(c,-.08,.05,s*.07,.08,.05,.03),el2(c,.08,.04,s*.045,.04,.03,.02),el2(PT,.16,.21,s*.045,.01,.012,.008));return junta(L)},
  tartaruga(){const L=[el('#6b6a2e',0,.16,0,.3,.17,.24),el('#a89a56',0,.1,0,.28,.07,.22),el2('#8c8a4a',.36,.17,0,.08,.06,.055)];for(const x of[.18,-.18])for(const z of[-.17,.17])L.push(liga([x,.12,z],[x*1.15,0,z*1.1],.05,.05,'#8c8a4a',7));for(let i=0;i<6;i++){const a=i*Math.PI/3;L.push(el2('#8b8840',Math.cos(a)*.16,.27,Math.sin(a)*.12,.06,.02,.05))}L.push(el2('#8b8840',0,.32,0,.08,.02,.07));return junta(L)},
  lagarto(){const c='#5f7a3a',L=[el(c,0,.13,0,.42,.09,.13),el(c,.48,.16,0,.17,.075,.09),liga([-.35,.13,0],[-1.05,.05,.12],.09,.015,c,8)];for(const x of[.24,-.24])for(const s of[-1,1])L.push(liga([x,.12,s*.08],[x+.06,.09,s*.24],.035,.03,c,6),liga([x+.06,.09,s*.24],[x+.12,0,s*.25],.03,.025,c,6));for(let i=0;i<9;i++)L.push(co('#46602b',-.3+i*.085,.23-Math.abs(i-4)*.006,0,.02,.06));L.push(...par(s=>[el2(PT,.55,.21,s*.055,.014,.014,.01)]));return junta(L)},
  avestruz(f){const c=f?'#8a7762':'#1f1b1a',p='#d8b39a',L=[el(c,0,1.32,0,.5,.34,.32,.12),el('#f4efe6',-.5,1.4,0,.2,.2,.17),el('#f4efe6',-.12,1.22,.28,.24,.14,.06),el('#f4efe6',-.12,1.22,-.28,.24,.14,.06),liga([.38,1.4,0],[.55,1.75,0],.13,.06,p,8),liga([.55,1.75,0],[.62,2.3,0],.06,.045,p,8),el2(p,.68,2.34,0,.1,.065,.06),co('#c98a4a',.81,2.32,0,.035,.12,-1.57)];for(const s of[-1,1])L.push(liga([.02,1.15,s*.12],[.1,.6,s*.13],.1,.045,p,8),liga([.1,.6,s*.13],[-.02,.05,s*.13],.04,.035,p,7),el2(p,.06,.03,s*.13,.13,.035,.05),el2(PT,.7,2.38,s*.055,.014,.016,.01));return junta(L)},
  /* ave: asas abertas (voo) ou fechadas */
  ave(c='#f6f3ee',voo,folha){const b='#e0913a',L=[el(c,0,.1,0,.14,.075,.07,.15),el2(c,.12,.17,0,.055,.052,.048),co(b,.185,.165,0,.014,.045,-1.57),el(c,-.19,.07,0,.1,.018,.055,.1),...par(s=>[el2(PT,.145,.185,s*.036,.009,.009,.006)])];
   if(voo)L.push(...par(s=>[el(c,.0,.17,s*.2,.075,.015,.17,0,0,-s*.42),el(c,-.03,.255,s*.4,.055,.012,.13,0,0,-s*.25)]));else L.push(...par(s=>[el(c,-.03,.115,s*.06,.12,.055,.02,.15),liga([.0,.05,s*.025],[.01,0,s*.025],.007,.006,b,5)]));
   if(folha)L.push(liga([.2,.16,-.11],[.21,.15,.12],.006,.005,'#5b4a26',5),...[-.09,-.055,-.02,.015,.05,.085,.12].map((z,i)=>el2(i%2?'#5f8a34':'#7da345',.21+(i%2?.045:-.02),.155,z,.05,.008,.018,0,i%2?-.6:.6)));return junta(L)}
 };
 /* pessoa de 1,70 m (homem) ou 1,62 m (mulher), com véu, barba e faixa */
 const pessoa=({cor='#f6f0e2',mulher,barba,faixa='#7a4a28',veu,bracos=0,carrega=0,pele,h=1}={})=>{const v=(r,y)=>new T.Vector2(r,y),pl=pele||'#b98459',L=[[new T.LatheGeometry([v(0,.02),v(.25,.02),v(.23,.5),v(.165,1),v(.195,1.32),v(.155,1.42),v(.06,1.47),v(0,1.48)],16),cor]];
  L.push(el(pl,.012,1.585,0,.1,.12,.095),[lata,faixa,[0,1.02,0],0,[.182,.05,.182]]);
  if(mulher){const k=veu||'#d8c4b0';L.push(el(k,-.025,1.6,0,.125,.14,.122),el(k,-.07,1.4,0,.13,.26,.19))}else L.push(el(veu||cor,-.02,1.635,0,.128,.115,.126));
  if(barba)L.push(el(barba,.065,1.5,0,.055,.09,.07));L.push(...par(s=>[el2(PT,.1,1.6,s*.036,.012,.012,.01)]));
  for(const s of[-1,1]){const a=bracos&&s>0,cg=carrega===s,m=cg?[.24,1.2,s*.24]:a?[.3,1.28,s*.22]:[.05,1.06,s*.26],q=cg?[.2,1.44,s*.175]:a?[.5,1.42,s*.18]:[.2,.86,s*.22];L.push(liga([0,1.36,s*.17],m,.07,.062,cor),liga(m,q,.062,.055,cor),el2(pl,...q,.045,.05,.04))}
  const g=junta(L);if(h!==1)g.scale(h,h,h);return g};
 return Object.assign(Q,{pessoa})}
