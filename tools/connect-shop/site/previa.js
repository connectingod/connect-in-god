/* Prévia do Connect Play: ranking do mês e do ano, medalhas, conquistas e Connect Shop. Tudo em memória, com cópia em localStorage (cp-previa-1) */
{
const $=i=>document.getElementById(i),M=n=>n.toLocaleString('pt-BR'),I=(n,a='',c='')=>`<img src="img/${n}.webp" alt="${a}"${c?` class="${c}"`:''}>`,at=(u)=>'@'+u.replace(/([._])/g,'$1<wbr>'),calmo=matchMedia('(prefers-reduced-motion:reduce)').matches;
const INI={mo:1240,ge:14,tem:['ovelha','pomba','cantaro','paes','pandeiro','lago','palmas','tenda'],uso:{comp:'ovelha',obj:['cantaro','paes'],tap:'',cena:'lago',fes:'palmas',ras:'poeira',fx:'tenda',ctl:'original',som:'sino'},med:{ouro:1,prata:0,bronze:1},tro:0,rec:{}};
/* recompensas já recebidas no exemplo: todas as alcançadas, menos duas */
const copia=o=>JSON.parse(JSON.stringify(o));
let S=copia(INI),aba='jog',per='mes',mes=3,cat='des',meu=false;
const IT=Object.fromEntries(LOJA.map(i=>[i.id,i])),tem=i=>!i.m&&!i.ge||S.tem.includes(i.id),grana=(m,g)=>(m?`<span class="gr">${I('moeda','moedas')}${M(m)}</span>`:'')+(g?`<span class="gr">${I('gema','gemas')}${M(g)}</span>`:'');
const valor=c=>c[0]==='pata'?LOJA.filter(i=>i.g==='comp'&&tem(i)).length:c[0]==='tenda'?LOJA.filter(i=>i.g==='obj'&&tem(i)).length:c[3],grau=c=>c[4].filter(x=>valor(c)>=x).length;
for(const c of CONQ)INI.rec[c[0]]=0;S=copia(INI);for(const c of CONQ)INI.rec[c[0]]=Math.max(0,grau(c)-(c[0]==='ampulheta'||c[0]==='livro'?1:0));S=copia(INI);
try{const g=JSON.parse(localStorage.getItem('cp-previa-1'));if(g&&g.uso&&g.med)S={...copia(INI),...g,uso:{...INI.uso,...g.uso},rec:{...INI.rec,...g.rec}}}catch(e){}
const guarda=()=>{try{localStorage.setItem('cp-previa-1',JSON.stringify(S))}catch(e){}};
const aRec=()=>CONQ.filter(c=>grau(c)>(S.rec[c[0]]||0)).length;
let avT;const aviso=t=>{$('av').textContent=t;$('av').classList.add('on');clearTimeout(avT);avT=setTimeout(()=>$('av').classList.remove('on'),2600)};
const med=(q,n,z)=>`<span class="md ${q}${n?'':' no0'}" style="--z:${z}px" role="img" aria-label="Medalha de ${q}: ${n}">${I('med-'+q)}<b>${n||''}</b></span>`;
const sp=(a,on,d)=>`<span class="sp${on?' on':''}" style="background-image:url(img/a-${a}.webp)${d?`;--d:${d}s`:''}"></span>`;
const TP={palmas:1.2,alegria:1.3,danca:1.5,louvor:2.6,reverencia:2.4,aceno:2,pulo:1.1};

/* ---------- ranking ---------- */
const soma=p=>p.reduce((a,b)=>a+b,0),lista=q=>GENTE.map(g=>({...g,t:q==='ano'?soma(g.p):g.p[q]})).sort((a,b)=>b.t-a.t);
/* medalhas de cada um, pelos meses já encerrados; as da pessoa vêm de S, para a simulação */
const medG=g=>{if(g.eu)return S.med;const o={ouro:0,prata:0,bronze:0};for(let m=0;m<3;m++){const i=lista(m).findIndex(x=>x.k===g.k);if(i<3)o[METAIS[2-i]]++}return o};
const chips=(g,z=25)=>{const o=medG(g),h=['ouro','prata','bronze'].filter(q=>o[q]).map(q=>med(q,o[q],z)).join('');return h?`<span class="ms">${h}</span>`:''};
const FXC=id=>id.replace(/_$/,'');
const linha=(x,i)=>{const f=x.eu?FXC(S.uso.fx):x.fx;return `<li class="${f&&f!=='lisa'?'fx-'+f:''}${x.eu?' eu':''}">${f&&f!=='lisa'?'<span class="fx"></span>':''}<span class="p">${i+1}º</span>${I('ro-'+x.k,'','r')}<span class="u">${at(x.u)}<small>${x.eu?'Você, nível':'Nível'} ${x.n} ${chips(x,22)}</small></span><b>${M(x.t)}</b></li>`};
const seta=d=>`<svg viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="3.6" stroke-linecap="round" stroke-linejoin="round"><path d="${d<0?'M15 5l-7 7 7 7':'M9 5l7 7-7 7'}"/></svg>`;
function rRk(){const ano=per==='ano',L=lista(ano?'ano':mes),ab=ano||mes===3,eu=L.findIndex(x=>x.eu),X=[[50,32.7,10],[17.2,24.3,5.6],[82.8,19.4,3.9]];
 $('v-rk').innerHTML=`<div class="sg"><button type="button" data-per="mes" aria-pressed="${!ano}">Ranking do mês</button><button type="button" data-per="ano" aria-pressed="${ano}">Ranking do ano</button></div>
 <section class="ar"><div class="me"><button type="button" data-mes="-1" aria-label="Mês anterior" ${ano||mes===0?'disabled':''}${ano?' style="visibility:hidden"':''}>${seta(-1)}</button><div><h2>${ano?'Ranking de 2027':MESES[mes]}</h2><p>${ano?'Soma dos meses, até 31 de dezembro':ab?`Faltam ${DIAS-HOJE} dias`:'Encerrado, medalhas entregues'}</p></div><button type="button" data-mes="1" aria-label="Mês seguinte" ${ano||mes===3?'disabled':''}${ano?' style="visibility:hidden"':''}>${seta(1)}</button></div>
 <div class="po">${[1,2,0].map(i=>`<span class="q${i?'':' g'}" style="left:${X[i][0]}%;bottom:${X[i][1]}%"><i>${I('av-'+L[i].k)}${i?'':`<img class="co" src="img/it-coroa.webp" alt="" style="height:auto;width:46px">`}</i></span>`).join('')}${I('podio')}${[0,1,2].map(i=>`<span class="n" style="left:${X[i][0]}%;bottom:${X[i][2]}%">${i+1}º<small>${M(L[i].t)}</small></span>`).join('')}</div></section>
 <div class="no">${[1,0,2].map(i=>`<div class="${L[i].eu?'eu':''}">${at(L[i].u)}<small>${L[i].eu?'Você, nível':'Nível'} ${L[i].n}</small>${chips(L[i],30)}</div>`).join('')}</div>
 <ol class="li" start="4">${L.slice(3,10).map((x,i)=>linha(x,i+3)).join('')}</ol>
 <button type="button" class="bt o l go" data-sim="${ano?'ano':'mes'}">${ano?'Ver a entrega do troféu':'Ver a entrega da medalha'}</button>
 <div class="sec"><h2>${ano?'O que o ano vale':`O que ${ab?'setembro':MESES[mes].toLowerCase()} vale`}</h2></div>
 <div class="pn"><ul class="pr">${(ano?PRA:PRM).map(([q,n,m,g],i)=>`<li><span class="ic">${ano?(i?I(i<3?'g-bau':'g-moedas'):I('trofeu')):q?med(q,1,40):I('g-moedas')}</span><span>${n}<small>${ano?(i?'Moedas e gemas':'Troféu com o ano gravado'):q?`Medalha de ${q}, que soma mais um`:'Conta para a conquista Entre os dez'}</small></span><span style="flex:none;display:grid;gap:3px">${grana(m,g)}</span></li>`).join('')}</ul></div>
 ${ano?`<div class="sec"><h2>Os seus meses</h2></div><div class="pn"><p class="sub">${M(soma(GENTE[2].p))} pontos desde junho, quando os jogos abriram neste exemplo.</p><div class="as" style="height:92px">${GENTE[2].p.map(v=>`<i style="height:${Math.round(v/12480*100)}%"></i>`).join('')}</div><div class="as" style="height:auto;font-size:14px;text-align:center">${GENTE[2].p.map((v,i)=>`<span style="flex:1">${MESES[i].slice(0,3)}<br><b>${M(v)}</b></span>`).join('')}</div></div>`:''}
 <details class="pn go"><summary>Como os pontos contam</summary><ul><li>O mês tem quatro partes: do dia 1 ao 7, do 8 ao 14, do 15 ao 21 e do 22 ao fim.</li><li>Em cada parte vale o seu melhor resultado de cada tema em cada jogo. Repetir a partida só ajuda se você melhorar.</li><li>O ano é a soma dos meses. Quem entra depois ainda pode ganhar qualquer mês.</li><li>Empate no primeiro lugar: os dois ganham a medalha.</li><li>Só aparece quem escolhe participar, com o @, o nível, o avatar e os pontos.</li></ul></details>`}

/* ---------- conquistas ---------- */
function rCq(){const T=CONQ.reduce((a,c)=>a+grau(c),0),gs=[...new Set(CONQ.map(c=>c[5]))],n=S.med.ouro+S.med.prata+S.med.bronze;
 $('v-cq').innerHTML=`<section class="va"><h2>Sala de troféus</h2><p class="sub" style="color:#f6dfe9">O número da medalha é quantas vezes você ficou naquele lugar.</p>
 <div class="l t"><button type="button" data-med="prata">${med('prata',S.med.prata,92)}</button><button type="button" data-med="ouro">${med('ouro',S.med.ouro,122)}</button><button type="button" data-med="bronze">${med('bronze',S.med.bronze,92)}</button></div><img class="ta" src="img/prateleira.webp" alt=""><div class="le"><span>Prata<small>2º do mês</small></span><span>Ouro<small>1º do mês</small></span><span>Bronze<small>3º do mês</small></span></div>
 <div class="l" style="grid-template-columns:1fr"><button type="button" data-med="trofeu"><img class="tf${S.tro?'':' no0'}" src="img/trofeu.webp" alt="Troféu do ano de 2027"></button></div><img class="ta" src="img/prateleira.webp" alt="" style="margin-top:-6px"><div class="le" style="grid-template-columns:1fr"><span>Troféu de 2027<small>${S.tro?'Conquistado':'Para o 1º do ano. Um por ano, com a data gravada'}</small></span></div></section>
 <div class="rs"><div><b>${n}</b>${n===1?'medalha':'medalhas'} de ranking</div><div><b>${T}/${CONQ.length*3}</b>insígnias</div><div><b>${TEMAS_OK.length}/14</b>emblemas de tema</div></div>
 ${gs.map(g=>`<div class="sec"><h2>${g}</h2></div><div class="gi n${CONQ.filter(c=>c[5]===g).length}">${CONQ.filter(c=>c[5]===g).map(c=>{const q=grau(c),v=valor(c),a=c[4][Math.min(q,2)],r=q>(S.rec[c[0]]||0);return `<button type="button" class="${q?'':'z'}${r?' rc':''}" data-cq="${c[0]}">${I(`ins-${c[0]}-${METAIS[Math.max(0,q-1)]}`)}<b>${c[1]}</b><span class="br"><i style="width:${Math.min(100,Math.max(4,v/a*100))}%"></i></span><small>${q===3?'Completa':`${M(v)} de ${M(a)}`}</small></button>`}).join('')}</div>`).join('')}
 <div class="sec"><h2>Emblemas dos temas</h2><p class="sub">Os que já existem na aba Prêmios. Passam para cá; a moldura vai para o perfil do Connect Play.</p></div>
 <div class="em">${Object.keys(CP_EM).sort((a,b)=>ORD.indexOf(a)-ORD.indexOf(b)).map(k=>`<div class="${TEMAS_OK.includes(k)?'':'z'}">${cpEmb(k)}${NT[k]}</div>`).join('')}</div>`}
const NT={com:'O começo',pat:'Os Patriarcas',jac:'Os filhos de Jacó',egi:'Do Egito a Canaã',jui:'Os juízes',rei:'Os Reis de Israel',div:'O reino dividido',ter:'Reis de outras terras',pro:'Os profetas',fe:'Provas de Fé',jes:'Perto de Jesus',doz:'Os doze',igr:'A Igreja Primitiva',via:'Viagens e cartas'},ORD=Object.keys(NT);
function fCq(k){const c=CONQ.find(x=>x[0]===k),q=grau(c),r=S.rec[k]||0,pend=q>r;let m=0,g=0;for(let i=r;i<q;i++){m+=PRC[i][0];g+=PRC[i][1]}
 abre(`<div class="ga">${I(`ins-${k}-${METAIS[Math.max(0,q-1)]}`)}<h2>${c[1]}</h2><p class="sub">${M(valor(c))} ${c[2]}</p></div><ul class="nq">${METAIS.map((t,i)=>`<li class="${i<q?'':'z'}">${I(`ins-${k}-${t}`)}<span>${t[0].toUpperCase()+t.slice(1)}<small>${M(c[4][i])} ${c[2]}</small></span>${i<r?'<span class="ok">Recebida</span>':`<span style="display:grid;gap:2px;flex:none">${grana(...PRC[i])}</span>`}</li>`).join('')}</ul>${pend?`<div class="ac"><button type="button" class="bt v l" data-rec="${k}">Receber ${grana(m,g)}</button></div>`:''}`,c[1])}
function fMed(q){if(q==='trofeu')return abre(`<div class="ga">${I('trofeu')}<h2>Troféu de 2027</h2><p class="sub">${S.tro?'Conquistado. Fica na sala de troféus para sempre.':'Quem terminar o ano em primeiro leva o troféu com o ano gravado.'}</p></div><div class="ac"><button type="button" class="bt o l" data-sim="ano">Ver a entrega</button></div>`,'Troféu');
 const i={ouro:0,prata:1,bronze:2}[q],V=[0,1,2].filter(m=>lista(m)[i].eu).map(m=>MESES[m]+' de 2027'),ex=S.med[q]-V.length;abre(`<div class="ga">${med(q,S.med[q],170)}<h2>${i+1}º lugar do mês</h2><p class="sub">${S.med[q]?`${S.med[q]} ${S.med[q]===1?'vez':'vezes'}: ${[...V,...(ex>0?[`${ex} na simulação`]:[])].join(', ')}`:'Ainda não. Cada mês em que você terminar nesse lugar soma um.'}</p></div><div class="ac"><button type="button" class="bt o l" data-sim="mes" data-q="${q}">Simular mais uma</button></div>`,'Medalha')}

/* ---------- entrega da medalha ou do troféu ---------- */
let ceF;
function entrega(tipo,q='ouro'){fecha();const ano=tipo==='ano',i={ouro:0,prata:1,bronze:2}[q],P=ano?PRA[0]:PRM[i],de=S.med[q],c=$('ce');ceF=document.activeElement;
 c.innerHTML=`<canvas></canvas>${ano?`<img class="pz" src="img/trofeu.webp" alt="Troféu de 2027" style="width:min(270px,66vw)">`:`<span class="pz md ${q}" style="--z:${Math.min(260,innerWidth*.62)}px">${I('med-'+q)}<b id="ce-n">${de||''}</b></span>`}<h2>${ano?'Campeão de 2027':i===0?'Campeão de setembro':`${i+1}º lugar em setembro`}</h2><p>${ano?'O primeiro ano do Connect Play leva o seu nome.':de?`Você já tinha ${de}. Agora são ${de+1}.`:'A sua primeira medalha neste lugar.'}</p><div class="gs">${grana(P[2],P[3])}</div><button type="button" class="bt o" id="ce-b" style="min-width:230px">Guardar na sala</button>`;c.hidden=false;document.body.style.overflow='hidden';
 if(ano)S.tro=1;else S.med[q]++;S.mo+=P[2];S.ge+=P[3];guarda();toca(S.uso.som);const n=$('ce-n');if(n)setTimeout(()=>{n.textContent=S.med[q];n.classList.add('tr2')},calmo?0:1150);chuva(c.querySelector('canvas'));$('ce-b').focus({preventScroll:true});
 $('ce-b').onclick=()=>{c.hidden=true;c.innerHTML='';document.body.style.overflow='';vai('cq');topo(true)}}
document.addEventListener('keydown',e=>{if(e.key==='Escape'){if(!$('ce').hidden)$('ce-b').click();else fecha()}});

/* ---------- partículas ---------- */
const COR={folhas:['#8fc04a','#5f9a33','#b9dc78'],gotas:['#8be4ff','#3fb4ec','#e2f8ff'],petalas:['#fff','#ffc2d8','#ff8fb8'],estrelas:['#ffe27a','#fff6cf','#ffc02e'],faiscas:['#ffcf5a','#ff7a2a','#fff1b8'],poeira:['#ecd3a8','#d9b986','#f6e6c8'],chuva:['#ffc83a','#ff5a3c','#a274ff','#4bd98a','#5cc8ff','#fff']};
const rn=(a,b)=>a+Math.random()*(b-a);
function pinta(x,p){x.save();x.translate(p.x,p.y);x.rotate(p.r);x.globalAlpha=Math.max(0,Math.min(1,p.v*2.2));x.fillStyle=p.c;const s=p.s;x.beginPath();
 if(p.k==='folhas'){x.moveTo(0,-s);x.quadraticCurveTo(s*.75,0,0,s);x.quadraticCurveTo(-s*.75,0,0,-s)}else if(p.k==='petalas'){x.ellipse(0,0,s*.55,s*.95,0,0,7)}else if(p.k==='gotas'){x.rotate(-p.r);x.moveTo(0,-s*1.2);x.quadraticCurveTo(s*.9,s*.2,0,s*.8);x.quadraticCurveTo(-s*.9,s*.2,0,-s*1.2)}
 else if(p.k==='estrelas'){for(let i=0;i<10;i++){const a=i*Math.PI/5-Math.PI/2,q=i%2?s*.45:s*1.1;x.lineTo(Math.cos(a)*q,Math.sin(a)*q)}}else if(p.k==='chuva'){x.rect(-s*.5,-s*.8*Math.cos(p.r*3),s,s*1.6*Math.cos(p.r*3)||1)}
 else{if(p.k==='faiscas'){x.shadowColor='#ff7a1a';x.shadowBlur=s*2.4}if(p.k==='poeira')x.globalAlpha*=.62;x.arc(0,0,p.k==='faiscas'?s*.5:s*(1.5-p.v*.6),0,7)}x.fill();x.restore()}
const nasce=(k,x,y,e)=>{const a=rn(-Math.PI*.96,-Math.PI*.04),f=rn(.6,1.7)*e*(k==='poeira'?.55:1);return {k,x:x+rn(-.16,.16)*e*50,y,vx:Math.cos(a)*f*1.5,vy:Math.sin(a)*f*(k==='poeira'?.7:2.1),g:(k==='faiscas'?-.004:k==='poeira'?-.002:k==='folhas'||k==='petalas'?.022:.06)*e,r:rn(0,6),w:rn(-.09,.09),s:rn(4,8)*e*(k==='poeira'?1.3:1),v:1,d:rn(.010,.020),c:COR[k][Math.floor(Math.random()*3)]}};
function tela(c){const r=c.getBoundingClientRect(),d=Math.min(2,devicePixelRatio||1);c.width=r.width*d;c.height=r.height*d;const x=c.getContext('2d');x.scale(d,d);return [x,r.width,r.height]}
/* rajadas no ritmo do pulo, enquanto a tela existir */
function rastro(c,k,cx,cy,e=1){const [x,w,h]=tela(c);let P=[],t0=0,u=0;if(calmo){for(let i=0;i<26;i++){const p=nasce(k,w*cx,h*cy,e);for(let j=0;j<18;j++){p.x+=p.vx;p.y+=p.vy;p.vy+=p.g}p.v=.8;pinta(x,p)}return}
 const q=t=>{if(!c.isConnected)return;if(t-t0>1100){t0=t;u=9}if(u-->0)for(let i=0;i<4;i++)P.push(nasce(k,w*cx,h*cy,e));x.clearRect(0,0,w,h);P=P.filter(p=>{p.x+=p.vx;p.y+=p.vy;p.vy+=p.g;p.vx*=.985;p.r+=p.w;p.v-=p.d;if(p.v<=0)return false;pinta(x,p);return true});requestAnimationFrame(q)};requestAnimationFrame(q)}
function chuva(c){const [x,w,h]=tela(c);if(calmo)return;let P=Array.from({length:150},()=>({k:'chuva',x:rn(0,w),y:rn(-h*1.1,-10),vx:rn(-.7,.7),vy:rn(2,4.6),g:.012,r:rn(0,6),w:rn(-.08,.08),s:rn(5,10),v:1,d:0,c:COR.chuva[Math.floor(Math.random()*6)]}));const q=()=>{if(!c.isConnected)return;x.clearRect(0,0,w,h);P=P.filter(p=>{p.x+=p.vx+Math.sin(p.y*.02);p.y+=p.vy;p.vy+=p.g;p.r+=p.w;pinta(x,p);return p.y<h+20});if(P.length)requestAnimationFrame(q)};requestAnimationFrame(q)}

/* ---------- sons, feitos na hora ---------- */
let AC;function toca(id){try{AC=AC||new (window.AudioContext||window.webkitAudioContext)();AC.resume();const t=AC.currentTime+.03,G=(v,a,d,q=0)=>{const g=AC.createGain();g.gain.setValueAtTime(0,t+q);g.gain.linearRampToValueAtTime(v,t+q+a);g.gain.exponentialRampToValueAtTime(.0006,t+q+a+d);g.connect(AC.destination);return g},O=(f,tp,g,q,d)=>{const o=AC.createOscillator();o.type=tp;o.frequency.value=f;o.connect(g);o.start(t+q);o.stop(t+q+d);return o};
 if(id==='sino')[[880,.16],[1760,.07],[2637,.04]].forEach(([f,v])=>O(f,'sine',G(v,.004,1.5),0,1.6));
 else if(id==='sharpa')[392,440,493.9,587.3,659.3,784,987.8].forEach((f,i)=>{O(f,'triangle',G(.17,.004,1.3,i*.10),i*.10,1.5);O(f*2,'sine',G(.045,.004,.7,i*.10),i*.10,.9)});
 else if(id==='spandeiro')[0,.16,.32,.40,.56].forEach((q,i)=>{const n=AC.createBuffer(1,AC.sampleRate*.22,AC.sampleRate),d=n.getChannelData(0);for(let j=0;j<d.length;j++)d[j]=(Math.random()*2-1)*Math.exp(-j/d.length*6);const s=AC.createBufferSource(),f=AC.createBiquadFilter();s.buffer=n;f.type='highpass';f.frequency.value=5200;s.connect(f);f.connect(G(.34,.002,.2,q));s.start(t+q);const o=O(i%2?210:165,'sine',G(.3,.002,.13,q),q,.2);o.frequency.exponentialRampToValueAtTime(90,t+q+.12)});
 else if(id==='schifre'){const f=AC.createBiquadFilter();f.type='lowpass';f.frequency.setValueAtTime(420,t);f.frequency.linearRampToValueAtTime(1500,t+.35);f.Q.value=3;const g=AC.createGain();g.gain.setValueAtTime(0,t);g.gain.linearRampToValueAtTime(.2,t+.12);g.gain.setValueAtTime(.2,t+1.25);g.gain.linearRampToValueAtTime(0,t+1.6);f.connect(g);g.connect(AC.destination);for(const k of[1,1.004]){const o=AC.createOscillator();o.type='sawtooth';o.frequency.setValueAtTime(196*k,t);o.frequency.linearRampToValueAtTime(294*k,t+.28);o.connect(f);o.start(t);o.stop(t+1.7)}}}catch(e){}}

/* ---------- a tenda do avatar ---------- */
const LUG=[[15,84],[86,83],[31,97]];
function tenda(o={}){const u={...S.uso,...o},ps=(id,x,y,k=1)=>{const w=IT[id].w*k;return `<span class="sh" style="left:${x}%;top:${y-.6}%;width:${w*.86}%"></span><img class="o" src="img/it-${id}.webp" alt="" style="left:${x}%;top:${y}%;width:${w}%">`};
 return `<div class="st" role="img" aria-label="Tenda do avatar">${I('cena-'+u.cena,'','ce')}${I('tenda','','fr')}${u.tap?`<img class="tp" src="img/it-tapete.webp" alt="" style="left:50%;top:88%;width:58%">`:''}${u.obj.slice(0,2).map((x,i)=>ps(x,...LUG[i])).join('')}<span class="sh" style="left:50%;top:87.6%;width:20%"></span>${sp(o.anim||u.fes,1,TP[o.anim||u.fes])}${u.obj[2]?ps(u.obj[2],...LUG[2],1.12):''}${u.comp?ps(u.comp,70.5,97,1.05):''}${o.ras?`<canvas data-ras="${o.ras}"></canvas>`:''}</div>`}
const vida=r=>r.querySelectorAll('canvas[data-ras]').forEach(c=>rastro(c,c.dataset.ras,.5,c.closest('.st')?.86:.80,c.closest('.st')?1.25:.95));

/* ---------- loja ---------- */
const PLAY='<s><svg viewBox="0 0 24 24"><path d="M7 4l13 8-13 8z" fill="#fff"/></svg></s>',SOMI={sino:'g-moedas',spandeiro:'it-pandeiro',sharpa:'it-lira',schifre:'it-chifre'};
const faixa=id=>`<span class="tt"><span class="fx fx-${FXC(id)}"></span>${I('ro-eu')}<b>2º</b><b>9.860</b></span>`;
const fig=i=>i.g==='cena'?I('cena-'+i.id,'','ce'):i.g==='fes'?sp(i.id,1,TP[i.id]):i.g==='ras'?`<canvas data-ras="${i.id}"></canvas>${sp('pulo',1,1.1)}`:i.g==='fx'?faixa(i.id):i.g==='ctl'?I('ctl-'+FXC(i.id)):i.g==='som'?I(SOMI[i.id])+PLAY:I('it-'+i.id);
const emUso=i=>i.g==='obj'?i.id==='tapete'?S.uso.tap==='tapete':S.uso.obj.includes(i.id):S.uso[i.g]===i.id;
const card=i=>{const t=tem(i);return `<button type="button" class="it${t?' z':i.ge?' g':''}" data-it="${i.id}"><span class="f">${fig(i)}${t?`<em class="${emUso(i)?'us':''}">${emUso(i)?'Em uso':'É seu'}</em>`:''}</span><span class="n">${i.n}</span><span class="c">${t?emUso(i)?'Ver':'Usar':i.ge?I('gema','gemas')+i.ge:I('moeda','moedas')+M(i.m)}</span></button>`};
const DEST=['leao','cedros','danca','real','lira','purpura_'];
function rLj(){const gr=g=>LOJA.filter(i=>i.g===g&&(!meu||tem(i)));let h='';
 const sec=([k,n,t],todos)=>{if(k==='roupa')return `<div class="sec"><h2>${n}</h2><p class="sub">${t}</p></div><button type="button" class="jg" data-roupa style="margin-top:0"><span class="a" aria-hidden="true"><u></u><img src="img/camisa.webp" alt="" style="filter:none;opacity:1;bottom:8px"></span><span class="d"><b>303 peças</b><small>Roupas, cabelos, óculos e acessórios</small><span class="bt">Abrir o criador</span></span></button>`;
  const L=gr(k);return `<div class="lh"><div><h2>${n}</h2><p class="sub">${t}</p></div></div>${L.length?`<div class="gd">${L.map(card).join('')}</div>`:'<p class="sub" style="margin:0 4px">Nada seu por aqui ainda.</p>'}`};
 if(cat==='des')h=`<div class="lh"><div><h2>Destaques</h2></div></div><div class="de">${DEST.map(i=>card(IT[i])).join('')}</div>
  <div class="mt">${tenda()}<div class="x"><div><h3>Minha tenda</h3><p class="sub">Tudo o que você compra aparece aqui.</p></div><button type="button" class="bt v" data-cat="obj">Mobiliar</button></div></div>
  ${CATS.filter(c=>c[0]!=='roupa').map(([k,n])=>{const L=LOJA.filter(i=>i.g===k);return `<div class="lh"><div><h2>${n}</h2></div><button type="button" data-cat="${k}" style="color:var(--ou);font-weight:800">Ver ${L.length}</button></div><div class="gd">${L.filter(i=>!tem(i)).slice(0,2).map(card).join('')}</div>`}).join('')}${sec(CATS[8])}`;
 else{h=sec(CATS.find(c=>c[0]===cat));if(cat!=='roupa')h=h.replace('</p></div></div>',`</p></div><button type="button" role="switch" aria-checked="${meu}" data-meu>Só o meu <u></u></button></div>`)}
 $('v-lj').innerHTML=`<div class="bc"><img src="img/barraca.webp" alt="Barraca de feira com o letreiro Connect Shop"><p>Moedas e gemas vêm só do jogo. Nada aqui é vendido por dinheiro.</p></div><div class="ch" role="group" aria-label="Partes da loja"><button type="button" data-cat="des" aria-pressed="${cat==='des'}">Destaques</button>${CATS.map(([k,n])=>`<button type="button" data-cat="${k}" aria-pressed="${cat===k}">${n}</button>`).join('')}</div>${h}`;
 const c=$('v-lj').querySelector('.ch'),b=c.querySelector('[aria-pressed=true]');c.scrollLeft=b.offsetLeft-c.clientWidth/2+b.offsetWidth/2;vida($('v-lj'))}
function fIt(id){const i=IT[id],t=tem(i),us=emUso(i),fm=i.m-S.mo,fg=i.ge-S.ge,ok=fm<=0&&fg<=0;let v;
 const ob=i.id==='tapete'?{tap:'tapete'}:{obj:S.uso.obj.includes(id)?S.uso.obj:[...S.uso.obj,id].slice(-3)};
 v=i.g==='comp'?tenda({comp:id}):i.g==='obj'?tenda(ob):i.g==='cena'?tenda({cena:id}):i.g==='fes'?tenda({anim:id}):i.g==='ras'?tenda({anim:'pulo',ras:id}):i.g==='fx'?`<ol class="li" style="margin-top:4px">${linha(GENTE[1].k?{...GENTE[1],t:10720}:0,0)}<li class="fx-${FXC(id)} eu"><span class="fx"></span><span class="p">2º</span>${I('ro-eu','','r')}<span class="u">${at('rogeroliveira')}<small>Você, nível 12 ${chips(GENTE[2],22)}</small></span><b>9.860</b></li>${linha({...GENTE[3],t:8140},2)}</ol>`:i.g==='ctl'?`<section class="nv" style="--c1:${CORC[id][0]};--c2:${CORC[id][1]}">${nivel(FXC(id))}</section>`:`<button type="button" class="it" data-toca="${id}" style="width:100%"><span class="f" style="height:190px">${fig(i).replace('<img','<img style="max-height:150px"')}</span><span class="c" style="margin:12px">Ouvir</span></button>`;
 abre(`<div class="h"><h2>${i.n}</h2><p class="sub">${i.t}</p></div>${v}${i.v?`<p class="vs">${i.v}<small>${i.r}, Bíblia Livre</small></p>`:''}<div class="ac">${t?us?(i.g==='comp'||i.g==='obj'?`<button type="button" class="bt c l" data-tira="${id}">Tirar da tenda</button>`:'<p class="fa">Em uso agora.</p>'):`<button type="button" class="bt v l" data-usa="${id}">Usar</button>`:ok?`<button type="button" class="bt v l" data-comp="${id}">Comprar ${grana(i.m,i.ge)}</button><p class="fa">Você fica com ${i.ge?`${M(S.ge-i.ge)} gemas`:`${M(S.mo-i.m)} moedas`}.</p>`:`<button type="button" class="bt c l" data-fo="como">Faltam ${grana(Math.max(0,fm),Math.max(0,fg))}</button><p class="fa">Toque para ver como ganhar.</p>`}</div>`,i.n);vida($('fc'));if(i.g==='som')toca(id)}
function usa(id,tira){const i=IT[id],u=S.uso;if(i.g==='obj'){if(id==='tapete')u.tap=tira?'':'tapete';else{u.obj=u.obj.filter(x=>x!==id);if(!tira)u.obj=[...u.obj,id].slice(-3)}}else u[i.g]=tira?'':id;guarda()}

/* ---------- perfil do Connect Play: só o que é dos jogos (Roger, 1º/1/2027) ---------- */
function rPf(){const u=S.uso,me=GENTE.find(g=>g.eu),q=CONQ.filter(c=>grau(c)).sort((a,b)=>grau(b)-grau(a)),f=FXC(u.fx),V=k=>CONQ.find(c=>c[0]===k)[3],mm=(h,t)=>`<span class="k">${h}<span>${t}</span></span>`;
 $('v-pf').innerHTML=`<section class="ho">${I('cena-'+u.cena,'','ce')}<span class="sh"></span>${sp(u.fes,1,TP[u.fes])}${u.comp?`<img class="bi" src="img/it-${u.comp}.webp" alt="">`:''}<div class="id"><span class="fx fx-${f}" style="position:absolute"></span><div>${at(me.u)}<small>Joga desde ${EU.desde}</small></div><b aria-label="Nível ${me.n}">${me.n}</b></div></section>
 <div class="nm"><div><b>12.310</b>pontos</div><div><b>${EU.part}</b>partidas</div><div><b>Arena ${EU.arena}</b>Muros de Jericó</div><div><b>${V('pergunta')}</b>personagens</div><div><b>${V('ampulheta')}</b>fatos no lugar</div><div><b>${V('estrelas')}</b>com três estrelas</div></div>
 <div class="sec"><h2>Medalhas e troféus</h2></div><div class="pn mm">${mm(med('ouro',S.med.ouro,74),'1º do mês')}${mm(med('prata',S.med.prata,66),'2º')}${mm(med('bronze',S.med.bronze,66),'3º')}${mm(`<img class="tf${S.tro?'':' no0'}" src="img/trofeu.webp" alt="">`,'Ano')}</div>
 <div class="sec"><h2>Insígnias</h2><p class="sub">${q.length} de ${CONQ.length} conquistas começadas</p></div><div class="pn ig">${q.map(c=>I(`ins-${c[0]}-${METAIS[grau(c)-1]}`,`${c[1]}, ${METAIS[grau(c)-1]}`)).join('')}</div>
 <div class="sec"><h2>Emblemas e moldura</h2></div><div class="pn ml"><span class="q">${I('ro-eu')}${cpMold(EU.mold)}</span><div><h3>${NT[EU.mold]}</h3><p class="sub">Moldura em uso</p><span class="e">${TEMAS_OK.map(cpEmb).join('')}</span></div></div>
 <button type="button" class="bt o l go" data-aba="cq">Ver todas as conquistas</button>
 <p class="sub" style="margin:20px 4px 0">Aqui só entra o que é dos jogos. Leitura, XP e sequência continuam no perfil do app.</p>`}

/* ---------- jogos e alto da página ---------- */
const nivel=k=>`${I('ctl-'+k)}<div><small>Temporada 1</small><p>Nível 12 <span>12.310 pontos</span></p><span class="br"><i style="width:39%"></i></span><small>Faltam 1.190 para o nível 13</small></div>`;
function rJog(){const j=(b,a,n,t,p)=>`<button type="button" class="jg${b}" data-jogo><span class="a" aria-hidden="true">${a}</span><span class="d"><b>${n}</b><small>${t}</small><span class="bt">${p}</span></span></button>`;
 $('v-jog').innerHTML=`<button type="button" class="tr" data-jogo><span class="mp" aria-hidden="true">${I('arena')}<u style="left:63.5%;top:38.5%">12</u><u class="f" style="left:39.5%;top:29.75%">13</u>${S.uso.comp?`<img class="cm" src="img/it-${S.uso.comp}.webp" alt="">`:''}${sp(S.uso.fes,1,TP[S.uso.fes])}</span><span class="t1"><i>Sua trajetória, arena 3</i><b>Muros de Jericó</b></span><span class="t2"><span class="bt l">Ver a trajetória</span></span></button>
 <div class="mt">${tenda()}<div class="x"><div><h3>Minha tenda</h3><p class="sub">O avatar, o companheiro e o que você comprou.</p></div><button type="button" class="bt o" data-aba="lj">Loja</button></div></div>
 <div class="sec"><h2>Para jogar agora</h2></div>${j('',`<u></u>${I('p-abraao')}`,'Quem sou eu?','Descubra o personagem pelas pistas','Jogar')}${j(' b',`<i>${I('p-noe')}</i><i>${I('p-davi')}</i><i>${I('p-paulo')}</i>`,'Linha do tempo','Ponha os acontecimentos na ordem','Jogar')}
 <p class="sub" style="margin:20px 4px 0">Esta aba quase não muda: a trajetória e os jogos são os que já estão no app. Entra o cartão da tenda.</p>`}
const AB=[['jog','Jogos','<path d="M8 8h16a8 8 0 0 1 7.800 9.700l-1.300 6A4.600 4.600 0 0 1 22.700 25.600L20.500 22h-9l-2.200 3.600A4.600 4.600 0 0 1 1.500 23.700l-1.300-6A8 8 0 0 1 8 8z" fill="currentColor"/><path d="M7 15h6M10 12v6" stroke="#28112f" stroke-width="2.600" stroke-linecap="round"/><circle cx="21" cy="17" r="1.900" fill="#28112f"/><circle cx="25" cy="13" r="1.900" fill="#28112f"/>'],['rk','Ranking','<path d="M1 18h9v11H1z" fill="currentColor" opacity=".72"/><path d="M22 21h9v8h-9z" fill="currentColor" opacity=".72"/><path d="M11 11h10v18H11z" fill="currentColor"/><path d="M16 1l1.500 3 3.400.500-2.500 2.400.600 3.300-3-1.600-3 1.600.600-3.300L11.100 4.500l3.400-.500z" fill="#ffc83a"/>'],['cq','Conquistas','<path d="M7 2h7l3 9h-6zM25 2h-7l-3 9h6z" fill="currentColor" opacity=".72"/><circle cx="16" cy="20" r="10" fill="currentColor"/><path d="M16 13.500l2 4.200 4.500.600-3.300 3.200.800 4.500-4-2.200-4 2.200.800-4.500-3.300-3.200 4.500-.600z" fill="#ffc83a"/>'],['lj','Loja','<path d="M4 3h24l3 9H1z" fill="currentColor"/><path d="M1 12a5 5 0 0 0 10 0 5 5 0 0 0 10 0 5 5 0 0 0 10 0z" fill="currentColor" opacity=".72"/><path d="M4 18v11h24V18a7 7 0 0 1-7-1 7.500 7.500 0 0 1-10 0 7 7 0 0 1-7 1z" fill="currentColor"/><path d="M13 21h6v8h-6z" fill="#ffc83a"/>']];
function topo(pu){$('ca').innerHTML=`<span class="gr${pu?' pu':''}">${I('moeda','Moedas')}${M(S.mo)}</span><span class="gr${pu?' pu':''}">${I('gema','Gemas')}${M(S.ge)}</span>`;const c=S.uso.ctl||'original',n=$('nv');n.style.setProperty('--c1',CORC[c][0]);n.style.setProperty('--c2',CORC[c][1]);n.innerHTML=nivel(FXC(c));
 const r=aRec();$('ab').innerHTML=AB.map(([k,t,s])=>`<button type="button" role="tab" data-aba="${k}" aria-selected="${k===aba}"><svg viewBox="0 0 32 32" aria-hidden="true">${s}</svg>${t}${k==='cq'&&r?`<u aria-label="${r} para receber">${r}</u>`:''}</button>`).join('')}
const DR={jog:rJog,rk:rRk,cq:rCq,lj:rLj,pf:rPf};
function mostra(){for(const k in DR){$('v-'+k).hidden=k!==aba;if(k!==aba)$('v-'+k).innerHTML=''}DR[aba]()}
function vai(k){const pf=k==='pf';document.body.classList.toggle('pf',pf);aba=k;topo();mostra();if(pf)return scrollTo(0,0);const t=$('nv').getBoundingClientRect().bottom+scrollY-50;if(scrollY>t)scrollTo(0,t)}

/* ---------- folha que sobe ---------- */
let foA;
function abre(h,n){if(!$('fo').classList.contains('on'))foA=document.activeElement;$('fc').innerHTML=h;$('fo').setAttribute('aria-label',n);$('fo').classList.add('on');$('vu').classList.add('on');$('fo').scrollTop=0;document.body.style.overflow='hidden';$('fo').focus({preventScroll:true})}
function fecha(){if(!$('fo').classList.contains('on'))return;$('fo').classList.remove('on');$('vu').classList.remove('on');document.body.style.overflow='';setTimeout(()=>{if(!$('fo').classList.contains('on'))$('fc').innerHTML=''},300);if(foA&&foA.isConnected)foA.focus({preventScroll:true})}
$('fx').onclick=fecha;$('vu').onclick=fecha;
const TOT={m:LOJA.reduce((a,i)=>a+i.m,0),g:LOJA.reduce((a,i)=>a+i.ge,0),cm:CONQ.length*PRC.reduce((a,p)=>a+p[0],0),cg:CONQ.length*PRC.reduce((a,p)=>a+p[1],0)};
const FO={como:['Como ganhar',()=>`<div class="h"><h2>Como ganhar moedas e gemas</h2></div><ul class="nq"><li>${I('g-bau')}<span>Trajetória<small>Uma recompensa a cada nível, já como é hoje</small></span></li><li>${I('ins-estrelas-ouro')}<span>Conquistas<small>40, 80 e 150 moedas; gemas na prata e no ouro</small></span></li><li>${med('ouro',1,44)}<span>Ranking do mês<small>Para os dez primeiros</small></span></li><li>${I('trofeu')}<span>Ranking do ano<small>Para os dez primeiros</small></span></li></ul>`],
nota:['O que falta decidir',()=>`<div class="nt"><div class="h"><h2>O que falta decidir antes de montar no app</h2></div>
<h3>Decidido por você em 1º de janeiro</h3><ul>
<li><b>Nome:</b> Connect Shop.</li>
<li><b>Preços e prêmios:</b> ficam como estão aqui. A loja soma ${M(TOT.m)} moedas e ${TOT.g} gemas, fora as roupas.</li>
<li><b>Tenda do avatar:</b> separada do Meu secreto.</li>
<li><b>Medalhas:</b> só no Connect Play, no perfil próprio. Toque no rosto do avatar, no alto, para ver.</li></ul>
<h3>Perguntas para você</h3><ul>
<li><b>Quem abre o perfil?</b> Só a própria pessoa, como está aqui, ou também os outros, ao tocar em alguém no ranking? Se for aberto, sugiro mostrar só o que já está nesta tela, e só de quem escolheu participar do ranking.</li>
<li><b>Mês em quatro partes:</b> em cada uma vale o melhor resultado de cada tema. Sem isso, quem joga muito chegaria ao máximo cedo e o primeiro lugar viraria empate. Pode ser assim?</li>
<li><b>Medalha só depois do seu sim:</b> os pontos são calculados no celular e podem ser burlados. No fim do mês, você confere e confirma no painel. Pode ser assim?</li></ul>
<h3>Outras sugestões que entraram</h3><ul>
<li><b>Superação.</b> Uma conquista para quem fez mais que no mês anterior, porque a maioria nunca vai subir ao pódio.</li>
<li><b>Primeiro a Palavra.</b> Conta os dias em que a leitura veio antes do jogo. Não mexe no XP.</li>
<li><b>Nada sagrado à venda.</b> Arca, tábuas e sarça ficam de fora. Leitura, oração, vidas e XP também.</li>
<li><b>Sem ajudas à venda,</b> como pista extra: quem compra leva vantagem no ranking.</li></ul>
<h3>Riscos</h3><ul>
<li><b>Banco de dados.</b> O ranking de verdade pede regras novas no Firestore. Mando o texto completo na hora de montar.</li>
<li><b>Menores.</b> Sem chat, sem nome completo, sem idade. Só entra quem escolhe participar. O avatar de cada um passa a ser visto pelos outros no ranking.</li>
<li><b>Lei 15.211/2025.</b> Sem sorteio, sem caixa surpresa, sem venda por dinheiro e sem oferta com hora para acabar.</li></ul>
<button type="button" class="bt c l" data-zera>Recomeçar o exemplo</button><button type="button" class="bt c l" data-cheia>Encher a carteira para testar</button></div>`]};

/* ---------- toques ---------- */
document.addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;const d=b.dataset;
 if(d.aba){fecha();vai(d.aba)}
 else if(d.fo){const [n,h]=FO[d.fo];abre(h(),n)}
 else if(d.per){per=d.per;rRk()}
 else if(d.mes&&!d.sim){mes=Math.min(3,Math.max(0,mes+ +d.mes));rRk()}
 else if(d.sim)entrega(d.sim,d.q)
 else if(d.med)fMed(d.med)
 else if(d.cq)fCq(d.cq)
 else if(d.rec){const c=CONQ.find(x=>x[0]===d.rec);for(let i=S.rec[d.rec]||0;i<grau(c);i++){S.mo+=PRC[i][0];S.ge+=PRC[i][1]}S.rec[d.rec]=grau(c);guarda();toca(S.uso.som);fecha();topo(true);rCq();aviso('Recompensa recebida')}
 else if(d.cat){cat=d.cat;rLj();const y=$('v-lj').querySelector('.ch').getBoundingClientRect().top+scrollY-142;if(b.closest('.ch')||scrollY>y)scrollTo({top:y,behavior:calmo?'auto':'smooth'})}
 else if('meu' in d){meu=!meu;rLj()}
 else if(d.it)fIt(d.it)
 else if(d.toca)toca(d.toca)
 else if(d.comp){const i=IT[d.comp];if(S.mo<i.m||S.ge<i.ge)return;S.mo-=i.m;S.ge-=i.ge;S.tem.push(i.id);usa(i.id);topo(true);mostra();fecha();toca(i.g==='som'?i.id:S.uso.som);aviso(`${i.n}: é seu e já está em uso`)}
 else if(d.usa){usa(d.usa);topo();mostra();fecha();aviso('Em uso')}
 else if(d.tira){usa(d.tira,1);topo();mostra();fecha();aviso('Guardado')}
 else if('roupa' in d)aviso('Na versão do app, abre o criador do avatar, que já está pronto')
 else if('jogo' in d)aviso('Já funciona no app. Aqui é só a prévia das telas novas')
 else if('zera' in d){S=copia(INI);guarda();fecha();mes=3;per='mes';topo();mostra();aviso('Exemplo recomeçado')}
 else if('cheia' in d){S.mo=20000;S.ge=150;guarda();fecha();topo(true);mostra();aviso('Carteira cheia, só para testar')}});
addEventListener('hashchange',()=>{const h=location.hash.slice(1);const k={jogos:'jog',ranking:'rk',conquistas:'cq',loja:'lj',perfil:'pf'}[h];if(k)vai(k)});
{const k={jogos:'jog',ranking:'rk',conquistas:'cq',loja:'lj',perfil:'pf'}[location.hash.slice(1)];if(k){aba=k;document.body.classList.toggle('pf',k==='pf')}}
topo();mostra();
}
