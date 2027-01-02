/* Prévia do Connect Play: quarto e painel do jogador, ranking do mês e do ano, medalhas, conquistas e Connect Shop. Tudo em memória, com cópia em localStorage (cp-previa-2) */
{
const $=i=>document.getElementById(i),M=n=>n.toLocaleString('pt-BR'),I=(n,a='',c='')=>`<img src="img/${n}.webp" alt="${a}"${c?` class="${c}"`:''}>`,at=(u)=>'@'+u.replace(/([._])/g,'$1<wbr>'),calmo=matchMedia('(prefers-reduced-motion:reduce)').matches;
const INI={mo:1240,ge:14,tem:['ovelha','pomba','cantaro','paes','lira','lago','palmas','tenda','tv-fina','cad-pufe','rack-madeira','est-madeira','luz-fita','pos-davi','tap-tecido','par-azul','pis-tabuas'],uso:{tv:'tv-fina',vg:'vg-antigo',cad:'cad-pufe',rack:'rack-madeira',est:'est-madeira',luz:'luz-fita',pos:'pos-davi',tap:'tap-tecido',par:'par-azul',pis:'pis-tabuas',cena:'lago',comp:'ovelha',pa:['m:ouro','c:pergunta','m:bronze'],es:['c:livro','o:lira','e:rei','','',''],fes:'palmas',ras:'poeira',fx:'tenda',ctl:'original',som:'sino'},med:{ouro:1,prata:0,bronze:1},tro:0,rec:{}};
/* recompensas já recebidas no exemplo: todas as alcançadas, menos duas */
const copia=o=>JSON.parse(JSON.stringify(o));
let S=copia(INI),aba='jog',per='mes',mes=3,cat='des',meu=false,arr=false,exq='hoje';
const IT=Object.fromEntries(LOJA.map(i=>[i.id,i])),GQ=CATS.filter(c=>c[3]==='quarto').map(c=>c[0]),tem=i=>!i.m&&!i.ge||S.tem.includes(i.id),grana=(m,g)=>(m?`<span class="gr">${I('moeda','moedas')}${M(m)}</span>`:'')+(g?`<span class="gr">${I('gema','gemas')}${M(g)}</span>`:'');
const valor=c=>c[0]==='pata'?LOJA.filter(i=>i.g==='comp'&&tem(i)).length:c[0]==='quarto'?S.tem.filter(i=>GQ.includes(IT[i].g)&&IT[i].g!=='comp').length:c[3],grau=c=>c[4].filter(x=>valor(c)>=x).length;
for(const c of CONQ)INI.rec[c[0]]=0;S=copia(INI);for(const c of CONQ)INI.rec[c[0]]=Math.max(0,grau(c)-(c[0]==='ampulheta'||c[0]==='livro'?1:0));S=copia(INI);
try{const g=JSON.parse(localStorage.getItem('cp-previa-2'));if(g&&g.uso&&g.med)S={...copia(INI),...g,uso:{...INI.uso,...g.uso},rec:{...INI.rec,...g.rec}}}catch(e){}
const guarda=()=>{try{localStorage.setItem('cp-previa-2',JSON.stringify(S))}catch(e){}};
const aRec=()=>CONQ.filter(c=>grau(c)>(S.rec[c[0]]||0)).length;
let avT;const aviso=t=>{$('av').textContent=t;$('av').classList.add('on');clearTimeout(avT);avT=setTimeout(()=>$('av').classList.remove('on'),2600)};
const med=(q,n,z)=>`<span class="md ${q}${n?'':' no0'}" style="--z:${z>0?z+'px':z}" role="img" aria-label="Medalha de ${q}: ${n}">${I('med-'+q)}<b>${n||''}</b></span>`;
const sp=(a,on,d)=>`<span class="sp${on?' on':''}" style="background-image:url(img/a-${a}.webp)${d?`;--d:${d}s`:''}"></span>`;
/* escudo do nível: metal ou pedra da arena, com o número */
const nE=n=>Math.min(7,Math.floor((n-1)/5)),esc=(n,z,t)=>{const i=nE(n);return `<span class="es${i>5?' k':''}" style="--z:${z}px">${I('esc-'+(i+1))}${t===0?'':`<b>${n}</b>`}</span>`},ptN=n=>75*(n-1)*(n+2);
const TP={palmas:1.2,alegria:1.3,danca:1.5,louvor:2.6,reverencia:2.4,aceno:2,pulo:1.1};

/* ---------- ranking ---------- */
const soma=p=>p.reduce((a,b)=>a+b,0),lista=q=>GENTE.map(g=>({...g,t:q==='ano'?soma(g.p):g.p[q]})).sort((a,b)=>b.t-a.t);
/* medalhas de cada um, pelos meses já encerrados; as da pessoa vêm de S, para a simulação */
const medG=g=>{if(g.eu)return S.med;const o={ouro:0,prata:0,bronze:0};for(let m=0;m<3;m++){const i=lista(m).findIndex(x=>x.k===g.k);if(i<3)o[METAIS[2-i]]++}return o};
const chips=(g,z=25)=>{const o=medG(g),h=['ouro','prata','bronze'].filter(q=>o[q]).map(q=>med(q,o[q],z)).join('');return h?`<span class="ms">${h}</span>`:''};
const FXC=id=>id.replace(/_$/,'');
const linha=(x,i,pv)=>{const f=x.eu?FXC(S.uso.fx):x.fx,b=pv?'span':'button';return `<li class="${f&&f!=='lisa'?'fx-'+f:''}${x.eu?' eu':''}">${f&&f!=='lisa'?'<span class="fx"></span>':''}<${b} class="ln"${pv?'':` type="button" data-jog="${x.k}" aria-label="Ver o painel de @${x.u}"`}><span class="p">${i+1}º</span>${I('ro-'+x.k,'','r')}<span class="u">${at(x.u)}<small>${esc(x.n,26,0)}${x.eu?'Você, nível':'Nível'} ${x.n} ${chips(x,22)}</small></span><b>${M(x.t)}</b>${pv?'':'<i class="va1" aria-hidden="true"></i>'}</${b}></li>`};
const seta=d=>`<svg viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="3.6" stroke-linecap="round" stroke-linejoin="round"><path d="${d<0?'M15 5l-7 7 7 7':'M9 5l7 7-7 7'}"/></svg>`;
function rRk(){const ano=per==='ano',L=lista(ano?'ano':mes),ab=ano||mes===3,eu=L.findIndex(x=>x.eu),X=[[50,32.7,10],[17.2,24.3,5.6],[82.8,19.4,3.9]];
 $('v-rk').innerHTML=`<div class="sg"><button type="button" data-per="mes" aria-pressed="${!ano}">Ranking do mês</button><button type="button" data-per="ano" aria-pressed="${ano}">Ranking do ano</button></div>
 <section class="ar"><div class="me"><button type="button" data-mes="-1" aria-label="Mês anterior" ${ano||mes===0?'disabled':''}${ano?' style="visibility:hidden"':''}>${seta(-1)}</button><div><h2>${ano?'Ranking de 2027':MESES[mes]}</h2><p>${ano?'Soma dos meses, até 31 de dezembro':ab?`Faltam ${DIAS-HOJE} dias`:'Encerrado, medalhas entregues'}</p></div><button type="button" data-mes="1" aria-label="Mês seguinte" ${ano||mes===3?'disabled':''}${ano?' style="visibility:hidden"':''}>${seta(1)}</button></div>
 <div class="po">${[1,2,0].map(i=>`<button type="button" data-jog="${L[i].k}" aria-label="Ver o painel de @${L[i].u}" class="q${i?'':' g'}" style="left:${X[i][0]}%;bottom:${X[i][1]}%"><i>${I('av-'+L[i].k)}${i?'':`<img class="co" src="img/it-coroa.webp" alt="" style="height:auto;width:46px">`}</i></button>`).join('')}${I('podio')}${[0,1,2].map(i=>`<span class="n" style="left:${X[i][0]}%;bottom:${X[i][2]}%">${i+1}º<small>${M(L[i].t)}</small></span>`).join('')}</div></section>
 <div class="no">${[1,0,2].map(i=>`<button type="button" data-jog="${L[i].k}" class="${L[i].eu?'eu':''}">${at(L[i].u)}<small>${L[i].eu?'Você, nível':'Nível'} ${L[i].n}</small>${chips(L[i],30)}</button>`).join('')}</div>
 <p class="dica">${I('ro-'+L.find(x=>!x.eu).k)}<span>Toque em qualquer pessoa para ver o quarto e as conquistas dela.</span></p>
 <ol class="li" start="4">${L.slice(3,10).map((x,i)=>linha(x,i+3)).join('')}</ol>
 <button type="button" class="bt o l go" data-sim="${ano?'ano':'mes'}">${ano?'Ver a entrega do troféu':'Ver a entrega da medalha'}</button>
 <div class="sec"><h2>${ano?'O que o ano vale':`O que ${ab?'setembro':MESES[mes].toLowerCase()} vale`}</h2></div>
 <div class="pn"><ul class="pr">${(ano?PRA:PRM).map(([q,n,m,g],i)=>`<li><span class="ic">${ano?(i?I(i<3?'g-bau':'g-moedas'):I('trofeu')):q?med(q,1,40):I('g-moedas')}</span><span>${n}<small>${ano?(i?'Moedas e gemas':'Troféu com o ano gravado'):q?`Medalha de ${q}, que soma mais um`:'Conta para a conquista Entre os dez'}</small></span><span style="flex:none;display:grid;gap:3px">${grana(m,g)}</span></li>`).join('')}</ul></div>
 ${ano?`<div class="sec"><h2>Os seus meses</h2></div><div class="pn"><p class="sub">${M(soma(GENTE[2].p))} pontos desde junho, quando os jogos abriram neste exemplo.</p><div class="as" style="height:92px">${GENTE[2].p.map(v=>`<i style="height:${Math.round(v/12480*100)}%"></i>`).join('')}</div><div class="as" style="height:auto;font-size:14px;text-align:center">${GENTE[2].p.map((v,i)=>`<span style="flex:1">${MESES[i].slice(0,3)}<br><b>${M(v)}</b></span>`).join('')}</div></div>`:''}
 <details class="pn go"><summary>Como os pontos contam</summary><ul><li>O mês tem quatro partes: do dia 1 ao 7, do 8 ao 14, do 15 ao 21 e do 22 ao fim.</li><li>Em cada parte vale o seu melhor resultado de cada tema em cada jogo. Repetir a partida só ajuda se você melhorar.</li><li>O ano é a soma dos meses. Quem entra depois ainda pode ganhar qualquer mês.</li><li>Empate no primeiro lugar: os dois ganham a medalha.</li><li>Só aparece quem escolhe participar, com o @, o nível, o avatar, os pontos e o quarto.</li></ul></details>`}

/* ---------- conquistas ---------- */
function rCq(){const T=CONQ.reduce((a,c)=>a+grau(c),0),gs=[...new Set(CONQ.map(c=>c[5]))],n=S.med.ouro+S.med.prata+S.med.bronze;
 $('v-cq').innerHTML=`<section class="va"><h2>Sala de troféus</h2><p class="sub" style="color:#f6dfe9">O número da medalha é quantas vezes você ficou naquele lugar.</p>
 <div class="l t"><button type="button" data-med="prata">${med('prata',S.med.prata,92)}</button><button type="button" data-med="ouro">${med('ouro',S.med.ouro,122)}</button><button type="button" data-med="bronze">${med('bronze',S.med.bronze,92)}</button></div><img class="ta" src="img/prateleira.webp" alt=""><div class="le"><span>Prata<small>2º do mês</small></span><span>Ouro<small>1º do mês</small></span><span>Bronze<small>3º do mês</small></span></div>
 <div class="l" style="grid-template-columns:1fr"><button type="button" data-med="trofeu"><img class="tf${S.tro?'':' no0'}" src="img/trofeu.webp" alt="Troféu do ano de 2027"></button></div><img class="ta" src="img/prateleira.webp" alt="" style="margin-top:-6px"><div class="le" style="grid-template-columns:1fr"><span>Troféu de 2027<small>${S.tro?'Conquistado':'Para o 1º do ano. Um por ano, com a data gravada'}</small></span></div></section>
 <div class="rs"><div><b>${n}</b>${n===1?'medalha':'medalhas'} de ranking</div><div><b>${T}/${CONQ.length*5}</b>insígnias</div><div><b>${TEMAS_OK.length}/14</b>emblemas de tema</div></div>
 <button type="button" class="bt v l go" data-arr>Pôr no meu quarto</button>
 <div class="sec"><h2>Escudo do nível</h2><p class="sub">Muda a cada arena, de cinco em cinco níveis. Todos veem.</p></div><div class="es8">${ESC.map((e,i)=>`<div class="${i===nE(12)?'ag':i>nE(12)?'z':''}">${esc(i*5+1,84,0)}<b>${e}</b><small>${i*5+1} a ${i*5+5}</small></div>`).join('')}</div>
 ${gs.map(g=>`<div class="sec"><h2>${g}</h2></div><div class="gi n${CONQ.filter(c=>c[5]===g).length}">${CONQ.filter(c=>c[5]===g).map(c=>{const q=grau(c),v=valor(c),a=c[4][Math.min(q,4)],r=q>(S.rec[c[0]]||0);return `<button type="button" class="${q?'':'z'}${r?' rc':''}" data-cq="${c[0]}">${I(`ins-${c[0]}-${METAIS[Math.max(0,q-1)]}`)}<b>${c[1]}</b>${pip(q)}<span class="br"><i style="width:${Math.min(100,Math.max(4,v/a*100))}%"></i></span><small>${q===5?'Completa':`${M(v)} de ${M(a)}`}</small></button>`}).join('')}</div>`).join('')}
 <div class="sec"><h2>Emblemas dos temas</h2><p class="sub">Os que já existem na aba Prêmios. Passam para cá; a moldura vai para o perfil.</p></div>
 <div class="em">${Object.keys(CP_EM).sort((a,b)=>ORD.indexOf(a)-ORD.indexOf(b)).map(k=>`<div class="${TEMAS_OK.includes(k)?'':'z'}">${cpEmb(k)}${NT[k]}</div>`).join('')}</div>`}
const pip=q=>`<span class="pip" aria-label="Faixa ${q} de 5">${COME.map((c,i)=>`<i${i<q?` style="background:${c}"`:''}></i>`).join('')}</span>`;
const NT={com:'O começo',pat:'Os Patriarcas',jac:'Os filhos de Jacó',egi:'Do Egito a Canaã',jui:'Os juízes',rei:'Os Reis de Israel',div:'O reino dividido',ter:'Reis de outras terras',pro:'Os profetas',fe:'Provas de Fé',jes:'Perto de Jesus',doz:'Os doze',igr:'A Igreja Primitiva',via:'Viagens e cartas'},ORD=Object.keys(NT);
function fCq(k){const c=CONQ.find(x=>x[0]===k),q=grau(c),r=S.rec[k]||0,pend=q>r;let m=0,g=0;for(let i=r;i<q;i++){m+=PRC[i][0];g+=PRC[i][1]}
 abre(`<div class="ga">${I(`ins-${k}-${METAIS[Math.max(0,q-1)]}`)}<h2>${c[1]}</h2><p class="sub">${M(valor(c))} ${c[2]}</p></div><ul class="nq">${METAIS.map((t,i)=>`<li class="${i<q?'':'z'}">${I(`ins-${k}-${t}`)}<span>${t[0].toUpperCase()+t.slice(1)}<small>${M(c[4][i])} ${c[2]}</small></span>${i<r?'<span class="ok">Recebida</span>':`<span style="display:grid;gap:2px;flex:none">${grana(...PRC[i])}</span>`}</li>`).join('')}</ul>${pend?`<div class="ac"><button type="button" class="bt v l" data-rec="${k}">Receber ${grana(m,g)}</button></div>`:''}`,c[1])}
function fMed(q){if(q==='trofeu')return abre(`<div class="ga">${I('trofeu')}<h2>Troféu de 2027</h2><p class="sub">${S.tro?'Conquistado. Fica na sala de troféus para sempre.':'Quem terminar o ano em primeiro leva o troféu com o ano gravado.'}</p></div><div class="ac"><button type="button" class="bt o l" data-sim="ano">Ver a entrega</button></div>`,'Troféu');
 const i={ouro:0,prata:1,bronze:2}[q],V=[0,1,2].filter(m=>lista(m)[i].eu).map(m=>MESES[m]+' de 2027'),ex=S.med[q]-V.length;abre(`<div class="ga">${med(q,S.med[q],170)}<h2>${i+1}º lugar do mês</h2><p class="sub">${S.med[q]?`${S.med[q]} ${S.med[q]===1?'vez':'vezes'}: ${[...V,...(ex>0?[`${ex} na simulação`]:[])].join(', ')}`:'Ainda não. Cada mês em que você terminar nesse lugar soma um.'}</p></div><div class="ac"><button type="button" class="bt o l" data-sim="mes" data-q="${q}">Simular mais uma</button></div>`,'Medalha')}

/* ---------- entrega da medalha ou do troféu ---------- */
let ceF;
function entrega(tipo,q='ouro'){fecha();const ano=tipo==='ano',i={ouro:0,prata:1,bronze:2}[q],P=ano?PRA[0]:PRM[i],de=S.med[q],c=$('ce');ceF=document.activeElement;
 c.innerHTML=`<canvas></canvas>${ano?`<img class="pz" src="img/trofeu.webp" alt="Troféu de 2027" style="width:min(270px,66vw)">`:`<span class="pz md ${q}" style="--z:${Math.min(260,innerWidth*.62)}px">${I('med-'+q)}<b id="ce-n">${de||''}</b></span>`}<h2>${ano?'Campeão de 2027':i===0?'Campeão de setembro':`${i+1}º lugar em setembro`}</h2><p>${ano?'O primeiro ano do Connect Play leva o seu nome.':de?`Você já tinha ${de}. Agora são ${de+1}.`:'A sua primeira medalha neste lugar.'}</p><div class="gs">${grana(P[2],P[3])}</div><button type="button" class="bt v" id="ce-q" style="min-width:250px">Pôr no meu quarto</button><button type="button" class="bt c" id="ce-b" style="min-width:250px;margin-top:8px">Guardar na sala</button>`;c.hidden=false;document.body.style.overflow='hidden';
 if(ano)S.tro=1;else S.med[q]++;S.mo+=P[2];S.ge+=P[3];guarda();toca(S.uso.som);const n=$('ce-n');if(n)setTimeout(()=>{n.textContent=S.med[q];n.classList.add('tr2')},calmo?0:1150);chuva(c.querySelector('canvas'));$('ce-b').focus({preventScroll:true});
 const sai=k=>{c.hidden=true;c.innerHTML='';document.body.style.overflow='';vai(k);topo(true)};$('ce-b').onclick=()=>sai('cq');$('ce-q').onclick=()=>{const x=ano?'t:':'m:'+q;if(!S.uso.pa.includes(x)&&!S.uso.es.includes(x))ano?poeEm('es',0,x):poeEm('pa',0,x);guarda();exq='hoje';sai('pf')}}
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

/* ---------- o quarto: camadas com a mesma câmera (ren/quarto.py) ---------- */
const nq=(u,g)=>{const v=u[g]||'';return v.includes('-')||g==='cena'||g==='comp'||!v?v:g+'-'+v},cx4=(r,e='')=>`left:${r[0]}%;top:${r[1]}%;width:${r[2]}%;height:${r[3]}%${e}`,ESCU={'luz-fita':.74,'luz-hex':.5,'luz-neon':.5};
const ZO={vg:'60% 48%,1.9',pos:'22% 20%,1.8',est:'88% 46%,1.6',obj:'88% 46%,1.6',cena:'88% 16%,1.9',tv:'45% 38%,1.35',rack:'45% 56%,1.4',cad:'8% 60%,1.5',comp:'80% 82%,1.4'};
/* o que a pessoa põe na parede ou na estante: m: medalha, c: conquista, e: emblema, o: enfeite, t: troféu */
const peca=(x,P)=>{const [t,k]=x.split(':');if(t==='m')return med(k,P.med[k]||1,'var(--t)');if(t==='t')return I('trofeu','Troféu de 2027');if(t==='e')return cpEmb(k);if(t==='o')return I('it-'+k,IT[k]?IT[k].n:'');const g=P.ins[k]||1;return I(`ins-${k}-${METAIS[g-1]}`,(CONQ.find(c=>c[0]===k)||[])[1]||'')};
function quarto(P,o={}){const u=P.uso,g=k=>nq(u,k),q=(n,c='',a='')=>`<img src="img/q-${n}.webp" alt="" class="${c}" style="${cx4(QR[n])}"${a}>`,L=g('luz'),tl=QM[g('tv')],es=QM[g('est')],gr=!/tubo|fina/.test(g('tv')),b=(k,x,y,t,i)=>o.ed?`<button type="button" class="pt${i===undefined?'':' m'}" data-ponto="${k}"${i===undefined?'':` data-i="${i}"`} style="left:${x}%;top:${y}%" aria-label="Trocar: ${t}"></button>`:'',bi=g('comp');
 const V=(l,i,x,c,st,nm)=>x?`<span class="pc ${c}" style="${st}">${peca(x,P)}</span>${b(l,+st.match(/left:([\d.]+)/)[1],+st.match(/top:([\d.]+)/)[1]-(c==='e'?3.6:0),nm,i)}`:o.ed?`<button type="button" class="vz ${c}" data-ponto="${l}" data-i="${i}" style="${st}" aria-label="${nm}: vazio"></button>`:'';
 return `<div class="qt${ESCU[L]?' led':''}" role="${o.ed?'group':'img'}" aria-label="${o.al||'Quarto do jogador'}" style="--ax:${QM.avatar[0]}%;--ay:${QM.avatar[1]}%${o.z?`;--zo:${ZO[o.z].split(',')[0]};--ze:${ZO[o.z].split(',')[1]}`:''}"><div class="qi"><img class="qf" src="img/q-${g('par')}.webp" alt="">${g('pis')==='pis-cimento'?'':`<img class="qf" src="img/q-${g('pis')}.webp" alt="">`}${ESCU[L]?`<i class="qe" style="opacity:${ESCU[L]}"></i>${`<img class="qf qb" src="img/q-bri-${L.slice(4)}.webp" alt="">`}`:''}${g('rack')==='rack-led'?'<img class="qf qb" src="img/q-bri-rack.webp" alt="">':''}${g('tv')==='tv-telao'?'<img class="qf qb" src="img/q-bri-telao.webp" alt="">':''}
 <span class="qv" style="${cx4([QM.janela[0]-.4,QM.janela[1]-.3,QM.janela[2]-QM.janela[0]+.8,QM.janela[3]-QM.janela[1]+.6])}">${I('cena-'+g('cena'))}</span>${q('janela')}${q(L)}<img class="qp" src="img/${g('pos')}.webp" alt="" style="left:${QM.poster[0]}%;top:${QM.poster[1]}%;width:${QM.poster[2]-QM.poster[0]}%">
 ${q(g('tap'))}${QM.parede.map((c,i)=>V('pa',i,u.pa[i],'p',`left:${c[0]}%;top:${c[1]}%`,'parede')).join('')}${q(g('est'))}${es.map((c,i)=>V('es',i,u.es[i],'e',`left:${c[0]}%;top:${c[1]}%`,'estante')).join('')}
 ${q(g('rack'))}${q(g('tv'))}<span class="te ${g('tv').slice(3)}" style="${cx4([tl[0],tl[1],tl[2]-tl[0],tl[3]-tl[1]])}"><b>${gr?'Nível ':''}${P.n}</b>${gr?`<small>${M(P.pts)} pontos</small>`:''}</span>${q(g('vg'))}${q(g('cad'))}
 <i class="sm" style="left:${QM.avatar[0]}%;top:${QM.avatar[1]}%"></i>${P.eu?sp(o.anim||u.fes,1,TP[o.anim||u.fes]):`<img class="av" src="img/av-${P.k}.webp" alt="">`}${bi?`<i class="sm b" style="width:${IT[bi].w*.85}%;left:${QM.bicho[0]}%;top:${QM.bicho[1]}%"></i><img class="bh" src="img/it-${bi}.webp" alt="" style="width:${IT[bi].w*.95}%;left:${QM.bicho[0]}%;top:${QM.bicho[1]}%">`:''}${o.ras?`<canvas data-ras="${o.ras}"></canvas>`:''}
 ${b('tv',(tl[0]+tl[2])/2,(tl[1]+tl[3])/2,'televisão')}${b('pos',22,23,'pôster')}${b('cena',80.7,21,'vista da janela')}${b('cad',17,62,'cadeira')}${b('luz',46,7.5,'luz')}${b('tap',20,87,'tapete')}${b('comp',QM.bicho[0]+3,80,'companheiro')}${b('fes',QM.avatar[0],72,'avatar')}</div></div>`}
/* quem é quem: a própria pessoa vem de S; as outras, dos exemplos */
const INSG=g=>Object.fromEntries(CONQ.map((c,i)=>[c[0],g.eu?grau(c):Math.max(0,Math.min(5,Math.round(g.n*.27+((i*7+g.n*3)%5)*.6-2)))]));
const TEMG=g=>g.eu?TEMAS_OK:ORD.slice(0,Math.max(1,Math.round(g.n/2.6)));
function gente(k,u){const g=GENTE.find(x=>x.k===k),ins=INSG(g),m=medG(g),e=TEMG(g);if(g.eu)return {...g,uso:{...S.uso,...u},med:S.med,tro:S.tro,ins,emb:e,pts:12310,part:EU.part,pers:41,fatos:268,estr:34,desde:EU.desde,fx:FXC(S.uso.fx)};
 const T=Object.keys(ins).filter(c=>ins[c]).sort((a,b)=>ins[b]-ins[a]),M3=['ouro','prata','bronze'].filter(q=>m[q]).map(q=>'m:'+q),f=[...T.map(c=>'c:'+c)];const pa=[...M3,...f].slice(0,3),es=[...f.filter(x=>!pa.includes(x)).slice(0,2),'o:'+g.ob,'e:'+e[e.length-1],...f.filter(x=>!pa.includes(x)).slice(2,4)];
 const d=ptN(g.n+1)-ptN(g.n);return {...g,uso:{...g.q,pa,es},med:m,tro:0,ins,emb:e,pts:Math.round((ptN(g.n)+d*(.2+(g.n*37%60)/100))/5)*5,part:g.n*8+3,pers:Math.min(41,g.n*3+2),fatos:g.n*21,estr:g.n*2+5,desde:'junho de 2027',fx:g.fx||'lisa'}}
const EXQ={comeco:()=>({tv:'tv-tubo',vg:'vg-antigo',cad:'cad-banquinho',rack:'rack-caixote',est:'est-tabua',luz:'luz-lampada',pos:'pos-play',tap:'tap-simples',par:'par-caiada',pis:'pis-cimento',cena:'noite',comp:'',pa:['','',''],es:['','','','','','']}),hoje:()=>({}),cheio:()=>({tv:'tv-telao',vg:'vg-torre',cad:'cad-gamer',rack:'rack-led',est:'est-vitrine',luz:'luz-neon',pos:'pos-nova',tap:'tap-controle',par:'par-gamer',pis:'pis-luz',cena:'cidade',comp:'leao',pa:['m:ouro','t:','m:bronze'],es:['c:livro','c:pergunta','o:lira','e:rei','c:estrelas','c:ampulheta']})};
function poeEm(l,i,x){for(const k of['pa','es'])S.uso[k]=S.uso[k].map(y=>y===x?'':y);if(l)S.uso[l][i]=x}
const meuQ=(u,o)=>quarto(gente('eu',u),o),vida=r=>r.querySelectorAll('canvas[data-ras]').forEach(c=>c.closest('.qt')?rastro(c,c.dataset.ras,QM.avatar[0]/100,QM.avatar[1]/100-.01,1.25):rastro(c,c.dataset.ras,.5,.80,.95));

/* ---------- loja ---------- */
const PLAY='<s><svg viewBox="0 0 24 24"><path d="M7 4l13 8-13 8z" fill="#fff"/></svg></s>',SOMI={sino:'g-moedas',spandeiro:'it-pandeiro',sharpa:'it-lira',schifre:'it-chifre'};
const faixa=id=>`<span class="tt"><span class="fx fx-${FXC(id)}"></span>${I('ro-eu')}<b>2º</b><b>9.860</b></span>`;
const fig=i=>i.g==='cena'?I('cena-'+i.id,'','ce'):i.g==='fes'?sp(i.id,1,TP[i.id]):i.g==='ras'?`<canvas data-ras="${i.id}"></canvas>${sp('pulo',1,1.1)}`:i.g==='fx'?faixa(i.id):i.g==='ctl'?I('ctl-'+FXC(i.id)):i.g==='som'?I(SOMI[i.id])+PLAY:i.g==='pos'?I(i.id,'','ps'):'par pis luz'.includes(i.g)?I('mi-'+i.id,'','ce'):/^(tv|vg|cad|rack|est|tap)$/.test(i.g)?I('mi-'+i.id):I('it-'+i.id);
const emUso=i=>i.g==='obj'?S.uso.es.includes('o:'+i.id)||S.uso.pa.includes('o:'+i.id):S.uso[i.g]===i.id;
const card=i=>{const t=tem(i);return `<button type="button" class="it${t?' z':i.ge?' g':''}" data-it="${i.id}"><span class="f">${fig(i)}${t?`<em class="${emUso(i)?'us':''}">${emUso(i)?'Em uso':'É seu'}</em>`:''}</span><span class="n">${i.n}</span><span class="c">${t?emUso(i)?'Ver':'Usar':i.ge?I('gema','gemas')+i.ge:I('moeda','moedas')+M(i.m)}</span></button>`};
const DEST=['cad-gamer','tv-telao','luz-neon','leao','vg-torre','tap-controle'];
function rLj(){const gp=cat==='des'?'quarto':CATS.find(c=>c[0]===cat)[3],gr=g=>LOJA.filter(i=>i.g===g&&(!meu||tem(i)));let h='';
 const sec=([k,n,t])=>{if(k==='roupa')return `<div class="lh"><div><h2>${n}</h2><p class="sub">${t}</p></div></div><button type="button" class="jg" data-roupa style="margin-top:0"><span class="a" aria-hidden="true"><u></u><img src="img/camisa.webp" alt="" style="filter:none;opacity:1;bottom:8px"></span><span class="d"><b>303 peças</b><small>Roupas, cabelos, óculos e acessórios</small><span class="bt">Montar avatar</span></span></button>`;
  const L=gr(k);return `<div class="lh"><div><h2>${n}</h2><p class="sub">${t}</p></div></div>${L.length?`<div class="gd">${L.map(card).join('')}</div>`:'<p class="sub" style="margin:0 4px">Nada seu por aqui ainda.</p>'}`};
 if(cat==='des')h=`<div class="ad" style="--c:50%">${meuQ(EXQ.cheio(),{al:'Quarto completo'})}<div class="a1">${meuQ(EXQ.comeco(),{al:'Quarto do começo'})}</div><i class="a2" aria-hidden="true"></i><input type="range" min="0" max="100" value="50" aria-label="Comparar o quarto do começo com o completo"><span class="a3">Começo</span><span class="a3 d">Completo</span></div>
  <div class="lh"><div><h2>Destaques</h2></div></div><div class="de">${DEST.map(i=>card(IT[i])).join('')}</div>
  ${CATS.filter(c=>c[3]==='quarto').map(([k,n])=>{const L=LOJA.filter(i=>i.g===k),f=L.filter(i=>!tem(i)).slice(0,2);return f.length?`<div class="lh"><div><h2>${n}</h2></div><button type="button" data-cat="${k}" style="color:var(--ou);font-weight:800">Ver ${L.length}</button></div><div class="gd">${f.map(card).join('')}</div>`:''}).join('')}`;
 else{h=sec(CATS.find(c=>c[0]===cat));if(cat!=='roupa')h=h.replace('</p></div></div>',`</p></div><button type="button" role="switch" aria-checked="${meu}" data-meu>Só o meu <u></u></button></div>`)}
 $('v-lj').innerHTML=`<div class="bc"><img src="img/barraca.webp" alt="Barraca de feira com o letreiro Connect Shop"><p>Moedas e gemas vêm só do jogo. Nada aqui é vendido por dinheiro.</p></div><div class="sg t3">${GRU.map(([k,n])=>`<button type="button" data-cat="${k==='quarto'?'des':CATS.find(c=>c[3]===k)[0]}" aria-pressed="${gp===k}">${n}</button>`).join('')}</div><div class="ch" role="group" aria-label="Partes da loja">${gp==='quarto'?`<button type="button" data-cat="des" aria-pressed="${cat==='des'}">Destaques</button>`:''}${CATS.filter(c=>c[3]===gp).map(([k,n])=>`<button type="button" data-cat="${k}" aria-pressed="${cat===k}">${n}</button>`).join('')}</div>${h}`;
 const c=$('v-lj').querySelector('.ch'),b=c.querySelector('[aria-pressed=true]');c.scrollLeft=b.offsetLeft-c.clientWidth/2+b.offsetWidth/2;vida($('v-lj'));const n=$('v-lj').querySelector('.ad input');if(n)n.oninput=()=>n.parentNode.style.setProperty('--c',n.value+'%')}
function fIt(id){const i=IT[id],t=tem(i),us=emUso(i),fm=i.m-S.mo,fg=i.ge-S.ge,ok=fm<=0&&fg<=0;let v;
 v=i.g==='obj'?meuQ(us?{}:{es:S.uso.es.map((x,k)=>k===livre()?'o:'+id:x)},{z:'obj'}):GQ.includes(i.g)?meuQ({[i.g]:id},ZO[i.g]?{z:i.g}:{}):i.g==='fes'?meuQ({},{anim:id}):i.g==='ras'?meuQ({},{anim:'pulo',ras:id}):i.g==='fx'?`<ol class="li" style="margin-top:4px">${linha({...GENTE[1],t:10720},0,1)}<li class="fx-${FXC(id)} eu"><span class="fx"></span><span class="ln"><span class="p">2º</span>${I('ro-eu','','r')}<span class="u">${at('rogeroliveira')}<small>Você, nível 12 ${chips(GENTE[2],22)}</small></span><b>9.860</b></span></li>${linha({...GENTE[3],t:8140},2,1)}</ol>`:i.g==='ctl'?`<section class="nv" style="--c1:${CORC[id][0]};--c2:${CORC[id][1]}">${nivel(FXC(id))}</section>`:`<button type="button" class="it" data-toca="${id}" style="width:100%"><span class="f" style="height:190px">${fig(i).replace('<img','<img style="max-height:150px"')}</span><span class="c" style="margin:12px">Ouvir</span></button>`;
 abre(`<div class="h"><h2>${i.n}</h2><p class="sub">${i.t}</p></div>${v}${i.v?`<p class="vs">${i.v}<small>${i.r}, Bíblia Livre</small></p>`:''}<div class="ac">${t?us?(i.g==='comp'||i.g==='obj'?`<button type="button" class="bt c l" data-tira="${id}">Tirar do quarto</button>`:'<p class="fa">Em uso agora.</p>'):`<button type="button" class="bt v l" data-usa="${id}">Usar</button>`:ok?`<button type="button" class="bt v l" data-comp="${id}">Comprar ${grana(i.m,i.ge)}</button><p class="fa">Você fica com ${i.ge?`${M(S.ge-i.ge)} gemas`:`${M(S.mo-i.m)} moedas`}.</p>`:`<button type="button" class="bt c l" data-fo="como">Faltam ${grana(Math.max(0,fm),Math.max(0,fg))}</button><p class="fa">Toque para ver como ganhar.</p>`}</div>`,i.n);vida($('fc'));if(i.g==='som')toca(id)}
const nEs=()=>QM[S.uso.est].length,livre=()=>{const i=S.uso.es.slice(0,nEs()).indexOf('');return i<0?nEs()-1:i};
function usa(id,tira){const i=IT[id],u=S.uso;if(i.g==='obj'){if(tira)poeEm('',0,'o:'+id);else poeEm('es',livre(),'o:'+id)}else u[i.g]=tira?'':id;guarda()}

/* ---------- perfil do Connect Play: o quarto e as informações dos jogos (Roger, 1º/1/2027) ---------- */
const placa=P=>`<div class="pl"><span class="fx fx-${P.fx}"></span>${esc(P.n,74)}<div>${at(P.u)}<small>Escudo de ${ESC[nE(P.n)].toLowerCase()}, joga desde ${P.desde}</small></div></div>`;
function painel(P){const mm=(h,t)=>`<span class="k">${h}<span>${t}</span></span>`,q=CONQ.filter(c=>P.ins[c[0]]).sort((a,b)=>P.ins[b[0]]-P.ins[a[0]]),ar=nE(P.n);
 return `<div class="nm"><div><b>${M(P.pts)}</b>pontos</div><div><b>${P.part}</b>partidas</div><div><b>Arena ${ar+1}</b>${ARE[ar]}</div><div><b>${P.pers}</b>personagens</div><div><b>${P.fatos}</b>fatos no lugar</div><div><b>${P.estr}</b>com três estrelas</div></div>
 <div class="sec"><h2>Medalhas e troféus</h2></div><div class="pn mm">${mm(med('ouro',P.med.ouro,74),'1º do mês')}${mm(med('prata',P.med.prata,66),'2º')}${mm(med('bronze',P.med.bronze,66),'3º')}${mm(`<img class="tf${P.tro?'':' no0'}" src="img/trofeu.webp" alt="">`,'Ano')}</div>
 <div class="sec"><h2>Conquistas</h2><p class="sub">${q.length} de ${CONQ.length} começadas</p></div><div class="pn ig">${q.map(c=>I(`ins-${c[0]}-${METAIS[P.ins[c[0]]-1]}`,`${c[1]}, ${METAIS[P.ins[c[0]]-1]}`)).join('')}</div>
 <div class="sec"><h2>Emblemas e moldura</h2></div><div class="pn ml"><span class="q">${I('ro-'+P.k)}${cpMold(P.emb[P.emb.length-1])}</span><div><h3>${NT[P.emb[P.emb.length-1]]}</h3><p class="sub">Moldura em uso</p><span class="e">${P.emb.map(cpEmb).join('')}</span></div></div>`}
function rPf(){const ex=exq!=='hoje',P=gente('eu',EXQ[exq]()),b=(k,t)=>`<button type="button" data-exq="${k}" aria-pressed="${exq===k}">${t}</button>`;
 $('v-pf').innerHTML=`<section class="qw">${quarto(P,{ed:arr&&!ex,al:'Meu quarto'})}${placa(P)}</section>
 ${arr&&!ex?`<div class="ba"><p class="sub">Toque num ponto do quarto ou escolha aqui embaixo.</p><button type="button" class="bt v" data-arr>Pronto</button></div><div class="bj">${CATS.filter(c=>c[3]==='quarto').map(([k,n])=>{const i=k==='obj'?IT.lira:IT[S.uso[k]]||IT.ovelha;return `<button type="button" data-ponto="${k}"><span>${fig(i)}</span>${n}</button>`}).join('')}</div>`:`<div class="b2"><button type="button" class="bt v" data-arr>Arrumar quarto</button><button type="button" class="bt" data-roupa>Montar avatar</button></div>`}
 <div class="exq"><span>Só na prévia, para comparar:</span><div class="sg t3">${b('comeco','Começo')}${b('hoje','O seu')}${b('cheio','Completo')}</div></div>
 ${painel(P)}
 <button type="button" class="bt o l go" data-aba="cq">Ver todas as conquistas</button>
 <p class="sub" style="margin:20px 4px 0">Aqui só entra o que é dos jogos. Leitura, XP e sequência continuam no perfil do app.</p>`}
/* painel de outra pessoa, aberto pelo ranking */
function fJog(k){const L=lista(per==='ano'?'ano':mes),i=L.findIndex(x=>x.k===k),P=gente(k),v=(j,t)=>L[j]?`<button type="button" class="bt c" data-jog="${L[j].k}">${t} ${j+1}º</button>`:'<span></span>';
 abre(`<p class="lu">${i+1}º lugar ${per==='ano'?'em 2027':'em '+MESES[mes].toLowerCase()}, ${M(L[i].t)} pontos</p><section class="qw">${quarto(P,{al:'Quarto de @'+P.u})}${placa(P)}</section>${P.eu?'<button type="button" class="bt v l go" data-aba="pf">Abrir o meu perfil</button>':''}${painel(P)}<div class="b2 go">${v(i-1,'Ver o')}${v(i+1,'Ver o')}</div>`,'Painel de @'+P.u)}
/* o que trocar num ponto do quarto */
function fPonto(k,i){if(k==='pa'||k==='es'){const at_=S.uso[k][i],O=[...['ouro','prata','bronze'].filter(q=>S.med[q]).map(q=>['m:'+q,`Medalha de ${q}`]),...(S.tro?[['t:','Troféu de 2027']]:[]),...CONQ.filter(c=>grau(c)).map(c=>['c:'+c[0],c[1]]),...TEMAS_OK.map(t=>['e:'+t,NT[t]]),...LOJA.filter(x=>x.g==='obj'&&tem(x)).map(x=>['o:'+x.id,x.n])],P=gente('eu');
  return abre(`<div class="h"><h2>${k==='pa'?'Na parede':'Na estante'}</h2><p class="sub">Suas medalhas, conquistas, emblemas e enfeites.</p></div><div class="g3">${O.map(([x,n])=>`<button type="button" data-poe="${x}" data-l="${k}" data-i="${i}" aria-pressed="${x===at_}"><span>${peca(x,P)}</span>${n}</button>`).join('')}</div>${at_?`<div class="ac"><button type="button" class="bt c l" data-poe="" data-l="${k}" data-i="${i}">Deixar vazio</button></div>`:''}`,'Escolher conquista')}
 const c=CATS.find(x=>x[0]===k);abre(`<div class="h"><h2>${c[1]}</h2><p class="sub">${c[2]}</p></div><div class="gd">${LOJA.filter(x=>x.g===k).map(card).join('')}</div>`,c[1]);vida($('fc'))}

/* ---------- jogos e alto da página ---------- */
const nivel=k=>`${I('ctl-'+k)}<div><small>Temporada 1</small><p>Nível 12</p><span class="br"><i style="width:39%"></i></span><small>Faltam 1.190 pontos</small></div>${esc(12,78)}`;
function rJog(){const j=(b,a,n,t,p)=>`<button type="button" class="jg${b}" data-jogo><span class="a" aria-hidden="true">${a}</span><span class="d"><b>${n}</b><small>${t}</small><span class="bt">${p}</span></span></button>`;
 $('v-jog').innerHTML=`<button type="button" class="tr" data-jogo><span class="mp" aria-hidden="true">${I('arena')}<u style="left:63.5%;top:38.5%">12</u>${sp(S.uso.fes,1,TP[S.uso.fes])}</span><span class="t1"><i>Arena 3</i><b>Muros de Jericó</b><span class="bt">Ver trajetória</span></span></button>
 <div class="sec" style="margin-top:22px"><h2>Para jogar agora</h2></div>${j('',`<u></u>${I('p-abraao')}`,'Quem sou eu?','Descubra o personagem pelas pistas','Jogar')}${j(' b',`<i>${I('p-noe')}</i><i>${I('p-davi')}</i><i>${I('p-paulo')}</i>`,'Linha do tempo','Ponha os acontecimentos na ordem','Jogar')}`}
const AB=[['jog','Jogos','<path d="M8 8h16a8 8 0 0 1 7.800 9.700l-1.300 6A4.600 4.600 0 0 1 22.700 25.600L20.500 22h-9l-2.200 3.600A4.600 4.600 0 0 1 1.500 23.700l-1.300-6A8 8 0 0 1 8 8z" fill="currentColor"/><path d="M7 15h6M10 12v6" stroke="#28112f" stroke-width="2.600" stroke-linecap="round"/><circle cx="21" cy="17" r="1.900" fill="#28112f"/><circle cx="25" cy="13" r="1.900" fill="#28112f"/>'],['rk','Ranking','<path d="M1 18h9v11H1z" fill="currentColor" opacity=".72"/><path d="M22 21h9v8h-9z" fill="currentColor" opacity=".72"/><path d="M11 11h10v18H11z" fill="currentColor"/><path d="M16 1l1.500 3 3.400.500-2.500 2.400.600 3.300-3-1.600-3 1.600.600-3.300L11.100 4.500l3.400-.500z" fill="#ffc83a"/>'],['pf','Perfil',''],['cq','Conquistas','<path d="M7 2h7l3 9h-6zM25 2h-7l-3 9h6z" fill="currentColor" opacity=".72"/><circle cx="16" cy="20" r="10" fill="currentColor"/><path d="M16 13.500l2 4.200 4.500.600-3.300 3.200.800 4.500-4-2.200-4 2.200.800-4.500-3.300-3.200 4.500-.600z" fill="#ffc83a"/>'],['lj','Loja','<path d="M4 3h24l3 9H1z" fill="currentColor"/><path d="M1 12a5 5 0 0 0 10 0 5 5 0 0 0 10 0 5 5 0 0 0 10 0z" fill="currentColor" opacity=".72"/><path d="M4 18v11h24V18a7 7 0 0 1-7-1 7.500 7.500 0 0 1-10 0 7 7 0 0 1-7 1z" fill="currentColor"/><path d="M13 21h6v8h-6z" fill="#ffc83a"/>']];
function topo(pu){$('ca').innerHTML=`<span class="gr${pu?' pu':''}">${I('moeda','Moedas')}${M(S.mo)}</span><span class="gr${pu?' pu':''}">${I('gema','Gemas')}${M(S.ge)}</span>`;const c=S.uso.ctl||'original',n=$('nv');n.style.setProperty('--c1',CORC[c][0]);n.style.setProperty('--c2',CORC[c][1]);n.innerHTML=nivel(FXC(c));
 const r=aRec();$('ab').innerHTML=AB.map(([k,t,s])=>`<button type="button" role="tab" data-aba="${k}" aria-selected="${k===aba}"${k==='pf'?' class="me1"':''}>${s?`<svg viewBox="0 0 32 32" aria-hidden="true">${s}</svg>`:`<span class="ro">${I('ro-eu')}</span>`}${t}${k==='cq'&&r?`<u aria-label="${r} para receber">${r}</u>`:''}</button>`).join('')}
const DR={jog:rJog,rk:rRk,cq:rCq,lj:rLj,pf:rPf};
function mostra(){for(const k in DR){$('v-'+k).hidden=k!==aba;if(k!==aba)$('v-'+k).innerHTML=''}DR[aba]()}
function vai(k){const pf=k==='pf';if(!pf)arr=false;else if(aba!=='pf')exq='hoje';document.body.classList.toggle('pf',pf);aba=k;topo();mostra();if(pf)return scrollTo(0,0);const t=$('nv').getBoundingClientRect().bottom+scrollY-50;if(scrollY>t)scrollTo(0,t)}

/* ---------- folha que sobe ---------- */
let foA;
function abre(h,n){if(!$('fo').classList.contains('on'))foA=document.activeElement;$('fc').innerHTML=h;$('fo').setAttribute('aria-label',n);$('fo').classList.add('on');$('vu').classList.add('on');$('fo').scrollTop=0;document.body.style.overflow='hidden';$('fo').focus({preventScroll:true})}
function fecha(){if(!$('fo').classList.contains('on'))return;$('fo').classList.remove('on');$('vu').classList.remove('on');document.body.style.overflow='';setTimeout(()=>{if(!$('fo').classList.contains('on'))$('fc').innerHTML=''},300);if(foA&&foA.isConnected)foA.focus({preventScroll:true})}
$('fx').onclick=fecha;$('vu').onclick=fecha;
const TOT={m:LOJA.reduce((a,i)=>a+i.m,0),g:LOJA.reduce((a,i)=>a+i.ge,0),cm:CONQ.length*PRC.reduce((a,p)=>a+p[0],0),cg:CONQ.length*PRC.reduce((a,p)=>a+p[1],0)};
const FO={como:['Como ganhar',()=>`<div class="h"><h2>Como ganhar moedas e gemas</h2></div><ul class="nq"><li>${I('g-bau')}<span>Trajetória<small>Uma recompensa a cada nível, já como é hoje</small></span></li><li>${I('ins-estrelas-ouro')}<span>Conquistas<small>De 40 a 300 moedas; gemas da prata em diante</small></span></li><li>${med('ouro',1,44)}<span>Ranking do mês<small>Para os dez primeiros</small></span></li><li>${I('trofeu')}<span>Ranking do ano<small>Para os dez primeiros</small></span></li></ul>`],
nota:['O que falta decidir',()=>`<div class="nt"><div class="h"><h2>O que falta decidir antes de montar no app</h2></div>
<h3>O que mudou agora, a seu pedido</h3><ul>
<li><b>Quarto do jogador.</b> Substitui a tenda e vira o perfil do Connect Play. Todos começam com o mais simples.</li>
<li><b>Painel de cada um.</b> Toque em qualquer pessoa do ranking.</li>
<li><b>Metais e pedras.</b> Nas conquistas e no nível, cada um com a sua forma.</li>
<li><b>Aba Jogos mais curta.</b> Sem loja e sem tenda; a trajetória ficou com menos da metade da altura.</li></ul>
<h3>Perguntas para você</h3><ul>
<li><b>Preços do quarto.</b> Os itens novos são sugestão minha. Com eles, a loja soma ${M(TOT.m)} moedas e ${TOT.g} gemas, fora as roupas.</li>
<li><b>Prêmios das faixas novas.</b> Esmeralda, 200 moedas e 3 gemas; diamante, 300 e 4. Bronze, prata e ouro ficam como você aprovou.</li>
<li><b>Mês em quatro partes:</b> em cada uma vale o melhor resultado de cada tema. Sem isso, quem joga muito chega ao máximo cedo e o primeiro lugar vira empate. Pode ser assim?</li>
<li><b>Medalha só depois do seu sim:</b> os pontos são calculados no celular e podem ser burlados. No fim do mês, você confere e confirma no painel. Pode ser assim?</li></ul>
<h3>Já decidido por você</h3><ul>
<li>Nome Connect Shop, preços e prêmios de antes, e medalhas só no Connect Play.</li>
<li>Todos podem abrir o painel uns dos outros.</li></ul>
<h3>Riscos</h3><ul>
<li><b>Menores.</b> O painel passa a ser visto por todos. Por isso mostra só o @, o avatar e os jogos: sem nome completo, idade, foto, chat ou último acesso. Nada no quarto aceita foto nem texto escrito pela pessoa.</li>
<li><b>Quem não quer aparecer.</b> Sugiro que só entre no ranking quem escolher. Quem não entra não tem painel aberto.</li>
<li><b>Banco de dados.</b> O quarto de cada um precisa ir para o Firestore, com regras novas. Mando o texto completo na hora de montar. Para economizar, o quarto só é buscado quando alguém toca.</li>
<li><b>Lei 15.211/2025.</b> Sem sorteio, sem caixa surpresa, sem venda por dinheiro e sem oferta com hora para acabar.</li></ul>
<button type="button" class="bt c l" data-zera>Recomeçar o exemplo</button><button type="button" class="bt c l" data-cheia>Encher a carteira para testar</button></div>`]};

/* ---------- toques ---------- */
const volta=()=>{const y=scrollY;mostra();scrollTo(0,y)};
document.addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;const d=b.dataset;
 if(d.aba){fecha();vai(d.aba)}
 else if(d.jog){d.jog==='eu'&&!$('fo').classList.contains('on')?vai('pf'):fJog(d.jog)}
 else if('arr' in d){fecha();if(aba!=='pf'||exq!=='hoje'){exq='hoje';arr=true;vai('pf');exq='hoje';arr=true;rPf()}else{arr=!arr;rPf();if(!arr)aviso('Quarto arrumado')}}
 else if(d.exq){arr=false;exq=d.exq;const y=scrollY;rPf();scrollTo(0,y)}
 else if(d.ponto){if(d.ponto==='fes')return fPonto('fes');fPonto(d.ponto,+d.i)}
 else if('poe' in d){poeEm(d.l,+d.i,d.poe);guarda();fecha();const y=scrollY;rPf();scrollTo(0,y)}
 else if(d.fo){const [n,h]=FO[d.fo];abre(h(),n)}
 else if(d.per){per=d.per;rRk()}
 else if(d.mes&&!d.sim){mes=Math.min(3,Math.max(0,mes+ +d.mes));rRk()}
 else if(d.sim)entrega(d.sim,d.q)
 else if(d.med)fMed(d.med)
 else if(d.cq)fCq(d.cq)
 else if(d.rec){const c=CONQ.find(x=>x[0]===d.rec);for(let i=S.rec[d.rec]||0;i<grau(c);i++){S.mo+=PRC[i][0];S.ge+=PRC[i][1]}S.rec[d.rec]=grau(c);guarda();toca(S.uso.som);fecha();topo(true);rCq();aviso('Recompensa recebida')}
 else if(d.cat){cat=d.cat;rLj();const y=$('v-lj').querySelector('.sg').getBoundingClientRect().top+scrollY-150;if(b.closest('.ch,.sg')||scrollY>y)scrollTo({top:y,behavior:calmo?'auto':'smooth'})}
 else if('meu' in d){meu=!meu;rLj()}
 else if(d.it)fIt(d.it)
 else if(d.toca)toca(d.toca)
 else if(d.comp){const i=IT[d.comp];if(S.mo<i.m||S.ge<i.ge)return;S.mo-=i.m;S.ge-=i.ge;S.tem.push(i.id);usa(i.id);topo(true);fecha();volta();toca(i.g==='som'?i.id:S.uso.som);aviso(`${i.n}: é seu e já está em uso`)}
 else if(d.usa){usa(d.usa);topo();fecha();volta();aviso('Em uso')}
 else if(d.tira){usa(d.tira,1);topo();fecha();volta();aviso('Guardado')}
 else if('roupa' in d)aviso('No app, abre o criador do avatar, que já está pronto')
 else if('jogo' in d)aviso('Já funciona no app. Aqui é só a prévia das telas novas')
 else if('zera' in d){S=copia(INI);guarda();fecha();mes=3;per='mes';topo();mostra();aviso('Exemplo recomeçado')}
 else if('cheia' in d){S.mo=20000;S.ge=150;guarda();fecha();topo(true);mostra();aviso('Carteira cheia, só para testar')}});
addEventListener('hashchange',()=>{const h=location.hash.slice(1);const k={jogos:'jog',ranking:'rk',conquistas:'cq',loja:'lj',perfil:'pf'}[h];if(k)vai(k)});
{const k={jogos:'jog',ranking:'rk',conquistas:'cq',loja:'lj',perfil:'pf'}[location.hash.slice(1)];if(k){aba=k;document.body.classList.toggle('pf',k==='pf')}}
topo();mostra();
}
