/* Parte comum dos jogos do Connect Play, do terceiro em diante (2/1/2027): o que fala com o app (window.CIGJ), o progresso em cig-jogos, os sons, a tela de início e a do fim.
   A página carrega, nesta ordem: play/efeitos.js, figuras.js, este arquivo e o seu script. Guia: tools/jogos/LEIA.md */
'use strict';
const $=i=>document.getElementById(i),A=(()=>{try{return parent!==window&&parent.CIGJ||null}catch(e){return null}})(),CH='cig-jogos';
const calmo=()=>matchMedia('(prefers-reduced-motion:reduce)').matches;
const seta='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>',play='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5.200v13.600a.8.8 0 0 0 1.200.7l11-6.800a.8.8 0 0 0 0-1.400l-11-6.800A.8.8 0 0 0 8 5.200z"/></svg>',volta_='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M15 5l-7 7 7 7"/></svg>';
const mis=a=>{a=[...a];for(let i=a.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[a[i],a[j]]=[a[j],a[i]]}return a};
const diz=t=>{$('vz').textContent='';setTimeout(()=>{$('vz').textContent=t},60)},M_=n=>n.toLocaleString('pt-BR');
/* LV: livros pela sigla de dois ou três sinais (o número é a ordem na Bíblia, a partir do zero). r: 'gn 1:3' ou 'lc 1:46-47' */
const LV={gn:[0,'Gênesis','Gn'],ex:[1,'Êxodo','Êx'],nm:[3,'Números','Nm'],dt:[4,'Deuteronômio','Dt'],js:[5,'Josué','Js'],jz:[6,'Juízes','Jz'],rt:[7,'Rute','Rt'],s1:[8,'1 Samuel','1Sm'],s2:[9,'2 Samuel','2Sm'],r1:[10,'1 Reis','1Rs'],r2:[11,'2 Reis','2Rs'],c2:[13,'2 Crônicas','2Cr'],ed:[14,'Esdras','Ed'],ne:[15,'Neemias','Ne'],et:[16,'Ester','Et'],jb:[17,'Jó','Jó'],sl:[18,'Salmos','Sl'],pv:[19,'Provérbios','Pv'],is:[22,'Isaías','Is'],jr:[23,'Jeremias','Jr'],lm:[24,'Lamentações','Lm'],ez:[25,'Ezequiel','Ez'],dn:[26,'Daniel','Dn'],os:[27,'Oseias','Os'],jl:[28,'Joel','Jl'],am:[29,'Amós','Am'],jn:[31,'Jonas','Jn'],mq:[32,'Miqueias','Mq'],na:[33,'Naum','Na'],hc:[34,'Habacuque','Hc'],sf:[35,'Sofonias','Sf'],ag:[36,'Ageu','Ag'],zc:[37,'Zacarias','Zc'],ml:[38,'Malaquias','Ml'],mt:[39,'Mateus','Mt'],mc:[40,'Marcos','Mc'],lc:[41,'Lucas','Lc'],jo:[42,'João','Jo'],at:[43,'Atos','At'],rm:[44,'Romanos','Rm'],co1:[45,'1 Coríntios','1Co'],co2:[46,'2 Coríntios','2Co'],gl:[47,'Gálatas','Gl'],ef:[48,'Efésios','Ef'],fp:[49,'Filipenses','Fp'],cl:[50,'Colossenses','Cl'],tm1:[53,'1 Timóteo','1Tm'],tm2:[54,'2 Timóteo','2Tm'],hb:[57,'Hebreus','Hb'],tg:[58,'Tiago','Tg'],p1:[59,'1 Pedro','1Pe'],j1:[61,'1 João','1Jo'],ap:[65,'Apocalipse','Ap']};
/* t: por extenso; k: capítulo abreviado, para o botão Ler; a: capítulo por extenso */
const rf=r=>{const i=r.indexOf(' '),l=LV[r.slice(0,i)],n=r.slice(i+1),c=parseInt(n,10);return {b:l[0],c,t:`${l[1]==='Salmos'?'Salmo':l[1]} ${n}`,k:`${l[2]} ${c}`,a:`${l[1]==='Salmos'?'Salmo':l[1]} ${c}`}};
/* imagem: chave de um personagem ou *figura, de figuras.js */
const ret=(i,t)=>i[0]==='*'?`<span class="r s" style="--c:${SB[i.slice(1)][0]}"><svg viewBox="0 0 48 48" aria-hidden="true">${SB[i.slice(1)][1]}</svg></span>`:i?`<span class="r" style="--c:${COR[i]}"><img src="../personagens/m/${i}.webp?v=${A?A.persV:''}" alt=""></span>`:`<span class="r">${A.emb(t)}</span>`;
/* progresso: uma chave por jogo em cig-jogos. Relê antes de gravar, porque as outras chaves são dos outros jogos e da área */
const le=()=>{try{const g=JSON.parse(localStorage.getItem(CH));return g&&typeof g==='object'&&!Array.isArray(g)?g:{}}catch(e){return {}}};
const abreJogo=(k,modos)=>{const o=le()[k],Q=Object.assign({des:[],best:{},bd:{},m:'m',n:0,r:null},o&&typeof o==='object'&&!Array.isArray(o)?o:{});for(const x of ['best','bd'])if(!Q[x]||typeof Q[x]!=='object'||Array.isArray(Q[x]))Q[x]={};if(!Array.isArray(Q.des))Q.des=[];if(!modos[Q.m])Q.m='m';Q.n=+Q.n||0;return Q};
const gravaJogo=(k,Q)=>{const g=le();g[k]=Q;try{localStorage.setItem(CH,JSON.stringify(g))}catch(e){}};
/* sons feitos em código; seguem o interruptor Sons do app */
let ac=null;const liga=()=>{if(!ac||ac.state==='closed')ac=new (window.AudioContext||window.webkitAudioContext)();if(ac.state!=='running')ac.resume();return ac};
const nota=(f,t,d,v,tp)=>{const o=ac.createOscillator(),g=ac.createGain();o.type=tp||'sine';o.frequency.value=f;g.gain.setValueAtTime(0,t);g.gain.linearRampToValueAtTime(v,t+.012);g.gain.exponentialRampToValueAtTime(.0008,t+d);o.connect(g).connect(ac.destination);o.start(t);o.stop(t+d+.05)};
function ganhou(k){if(!A.som()||!window.CPFX)return !!window.CPFX;try{CPFX.toca(k,liga());return true}catch(x){return false}}
/* n: no toque certo, a nota sobe um pouco a cada peça */
function som(k,n){if(!A||!A.som())return;try{const t=liga().currentTime+.02;
  if(k==='pista'){nota(587,t,.22,.12,'triangle');nota(880,t+.07,.3,.09,'triangle')}
  else if(k==='toque'){const f=440*Math.pow(2,[0,2,4,7,9,12,14,16,19,21,24][Math.min(10,n||0)]/12);nota(f,t,.26,.12,'triangle');nota(f*2,t,.14,.03)}
  else if(k==='erro'){nota(233,t,.24,.14,'triangle');nota(185,t+.12,.36,.13,'triangle')}
  else if(k==='certo')[523,659,784,1047].forEach((f,i)=>{nota(f,t+i*.085,.5,.13,'triangle');nota(f*2,t+i*.085,.3,.03)});
  else if(k==='fim')[392,523,659,784].forEach((f,i)=>{nota(f,t+i*.12,.9,.11,'triangle');nota(f/2,t+i*.12,.9,.06)})}catch(e){}}
const calaSom=()=>{if(ac){try{ac.close()}catch(e){}ac=null}};
document.addEventListener('visibilitychange',()=>{if(document.hidden)calaSom()});
window.fim3d=calaSom;
/* telas: i início, j partida, l lista do tema, f fim */
const tela=k=>{for(const x of ['i','j','l','f'])$('t-'+x).classList.toggle('on',x===k);$('t-'+k).scrollTop=0};
const modosH=MOD=>`<div class="mo" role="radiogroup" aria-label="Dificuldade">${Object.keys(MOD).map(k=>`<button type="button" role="radio" data-m="${k}">${MOD[k].n}</button>`).join('')}</div><p class="md" id="i-md"></p>`;
const modoV=(MOD,m,mx)=>{document.querySelectorAll('#t-i [data-m]').forEach(b=>b.setAttribute('aria-checked',b.dataset.m===m));$('i-md').innerHTML=`${MOD[m].d} <b>Até ${mx} pontos.</b>`};
/* cartões dos temas: T (t nome, s subtítulo), Q progresso, conta(k) devolve [feitos, total], ver e oque completam "Ver ... de O começo: 3 de 20 ..." */
const temasH=(T,Q,MOD,conta,ver,oque)=>Object.keys(T).map(k=>{const t=T[k],[d,n]=conta(k),b=Q.best[k],bd=MOD[Q.bd[k]];return `${k==='com'?'<h2 class="te">Antigo Testamento</h2>':k==='jes'?'<h2 class="te">Novo Testamento</h2>':''}<section class="tm"><button type="button" class="tm-p" data-t="${k}"><span class="e">${A.emb(k)}</span><span class="n"><b>${t.t}</b><span>${t.s}</span>${b!==undefined?`<small>Recorde: ${b}${bd?', '+bd.no:''}</small>`:''}</span><i class="pl">${play}</i></button><button type="button" class="tm-l" data-l="${k}" aria-label="${ver} ${t.t}: ${d} de ${n} ${oque}"><i class="pt" aria-hidden="true"><u style="width:${d?Math.max(4,Math.round(d/n*100)):0}%"></u></i><span>${d} de ${n}<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 5l7 7-7 7"/></svg></span></button></section>`}).join('');
const topoH=(i,n,modo,res)=>{$('j-n').innerHTML=`${Math.min(i+1,n)} de ${n}<small>${modo}</small>`;$('j-p').innerHTML=Array.from({length:n},(_,x)=>`<i class="${x<res.length?(res[x].pt?'f':'z'):x===i?'a':''}"></i>`).join('')};
function papel(){const C=['#ffc83a','#ff5a3c','#3fd49a','#fff8f3','#8fb4ff'];let h='';for(let i=0;i<34;i++){const a=Math.random()*6.283,d=90+Math.random()*170;h+=`<i style="background:${C[i%5]};--x:${Math.round(Math.cos(a)*d)}px;--y:${Math.round(Math.sin(a)*d*.8+90)}px;--r:${Math.round(Math.random()*900-450)}deg;animation-delay:${(Math.random()*.12).toFixed(2)}s"></i>`}
  $('j-k').innerHTML=h;setTimeout(()=>{$('j-k').innerHTML=''},1500)}
const verMais=(r,o)=>{r=rf(r);return `<button type="button" class="l" data-r="${r.b},${r.c}" aria-label="Ler ${r.a}${o?': '+o:''}">Ler ${r.k}</button>`};
/* fim da partida. o: {t tema, s pontos, mx máximo, novos, x o que as conquistas contam}. Guarda o recorde (salva) e devolve as estrelas, o que mudou no Connect Play e a comemoração */
function fecha_(Q,o,m,salva){const an=Q.best[o.t],rec=an!==undefined&&o.s>an,e=o.s>=o.mx*.8?3:o.s>=o.mx*.5?2:o.s>=o.mx*.2?1:0,v=A&&A.fim?A.fim(o.t,o.s,o.novos,{e,...o.x}):null;if(an===undefined||o.s>an)Q.bd[o.t]=m;Q.best[o.t]=Math.max(an||0,o.s);Q.n++;salva();
  /* quem venceu ouve o som e vê a comemoração que escolheu na Connect Shop */const pm=e&&A&&A.premio?A.premio():null;if(!pm||!ganhou(pm.som))som('fim');return {e,rec,v,pm}}
const fimH=(h,s,mx,no,f)=>{const st=i=>`<svg viewBox="0 0 24 24" class="${i<f.e?'on':''}" aria-hidden="true"><path d="M12 2.600l2.900 6 6.600.900-4.800 4.600 1.200 6.500L12 17.500l-5.900 3.100 1.200-6.500L2.500 9.500l6.600-.900z" fill="${i<f.e?'#ffc83a':'rgba(255,255,255,.14)'}" stroke="${i<f.e?'#ffc83a':'rgba(255,255,255,.14)'}" stroke-width="1.600" stroke-linejoin="round"/></svg>`;
  return `<div class="c"><h1 tabindex="-1" id="f-h">${h}</h1><div class="es" role="img" aria-label="${f.e} de 3 estrelas">${st(0)}${st(1)}${st(2)}</div><div class="pf_">${f.pm&&f.pm.fes?`<span class="sp" aria-hidden="true" style="background-image:url(${f.pm.fes.u});--d:${f.pm.fes.d}s"></span>`:''}<div><div class="to" id="f-n">${s}</div><p>de ${mx} pontos, ${no}${f.rec?' · novo recorde':''}</p></div></div></div>`};
/* o que a partida mudou no Connect Play; as contas são do app (cpFim). P: pontos de cada coisa nova; um e mais: 'um versículo novo', 'versículos novos' */
function nivelH(v,P_,um,mais_){if(!v)return '';const sb=v.pa.n>v.de.n,P=v.pos;
  return `<section class="nl"><span class="k${sb?' sb':''}">${v.pa.n}</span><div><h2>${sb?`Você subiu para o nível ${v.pa.n}`:`Nível ${v.pa.n}`}</h2><span class="br"><u style="width:${sb?3:Math.max(3,v.de.w)}%"></u></span><p>${v.mais?`+${M_(v.mais)} no total${v.nd?`, ${v.nd} deles por ${v.nd>P_?mais_:um}`:''}. Faltam ${M_(v.pa.f)} para o nível ${v.pa.n+1}`:`Seu melhor neste tema continua ${v.melhor}. Faltam ${M_(v.pa.f)} para o nível ${v.pa.n+1}`}</p></div>${sb?`<button type="button" class="rk" data-ab="jor">Receber a recompensa na Jornada${seta}</button>`:''}${P?`<button type="button" class="rk" data-ab="rk">${P[0]&&P[1]<P[0]||!P[0]?`Você foi para o ${P[1]}º lugar do mês`:`Você está em ${P[1]}º lugar no mês`}${seta}</button>`:''}</section>
  ${v.pre.map(p=>`<section class="pr">${p.svg}<div><small>${p.t}</small><h2>${p.n}</h2><p>${p.d}</p></div><button type="button" class="b c" data-ab="pre">Ver o prêmio</button></section>`).join('')}`}
const deNovoH=(t,MOD,m,e)=>{const px=e===3?{f:'m',m:'d'}[m]:'';return `<div class="du">${px?`<button type="button" class="b h" data-t="${t}" data-mp="${px}">Tentar ${MOD[px].no}</button><button type="button" class="b g" data-t="${t}">Jogar de novo</button>`:`<button type="button" class="b h" data-t="${t}">Jogar de novo</button>`}<button type="button" class="b g" data-ini>Voltar ao início do jogo</button></div>`};
/* depois de pôr a tela do fim: a barra do nível anda, o foco vai para o título e o leitor de tela diz o resultado */
function fimV(s,mx,v){if(v){const b=document.querySelector('.nl u');setTimeout(()=>{if(b)b.style.width=Math.max(3,v.pa.w)+'%'},450)}
  $('f-h').focus({preventScroll:true});diz(`Fim da partida: ${s} de ${mx} pontos.${v?` Nível ${v.pa.n} no Connect Play.`:''}${v&&v.pre.length?` Você ganhou o emblema ${v.pre[0].n}.`:''}`)}
document.addEventListener('keydown',e=>{if(e.key==='Escape'&&A)A.fecha()});
/* último passo de cada jogo */
const comeca=f=>{if(!A)$('fo').style.display='grid';else{f();A.pronto()}};
