/* Olha a tela aberta e devolve o que parece errado. */
(raiz)=>{const R=[],vis=e=>{const s=getComputedStyle(e);if(s.visibility==='hidden'||s.display==='none'||+s.opacity===0)return false;const r=e.getBoundingClientRect();return r.width>0&&r.height>0},base=raiz?document.querySelector(raiz):document.body;if(!base)return R;
 const nome=e=>(e.id?'#'+e.id:'')+(e.className&&typeof e.className==='string'?'.'+e.className.trim().split(/\s+/).slice(0,2).join('.'):'')||e.tagName.toLowerCase(),txt=e=>(e.innerText||e.textContent||'').trim().replace(/\s+/g,' ').slice(0,50);
 const dentroRolavel=e=>{for(let p=e.parentElement;p&&p!==document.body;p=p.parentElement){const o=getComputedStyle(p);if(/auto|scroll|hidden|clip/.test(o.overflowX))return true}return false};
 const L=[...base.querySelectorAll('*')].filter(e=>!e.closest('svg')||e.tagName==='svg');
 if(document.documentElement.scrollWidth>innerWidth+1)R.push(['rola para o lado',document.documentElement.scrollWidth]);
 for(const e of L){if(!vis(e))continue;const r=e.getBoundingClientRect(),s=getComputedStyle(e);
  if((r.right>innerWidth+1.5||r.left<-1.5)&&!dentroRolavel(e)&&s.position!=='fixed')R.push(['sai da tela',nome(e),Math.round(r.left)+' a '+Math.round(r.right)]);
  if(e.tagName==='IMG'&&e.complete&&!e.naturalWidth&&e.getAttribute('src'))R.push(['imagem quebrada',nome(e),e.getAttribute('src').slice(0,60)]);
  if(/^(BUTTON|A|SELECT|INPUT|TEXTAREA)$/.test(e.tagName)||e.getAttribute('role')==='button'){
   if(!e.disabled&&s.pointerEvents!=='none'){const n=(e.getAttribute('aria-label')||e.getAttribute('title')||txt(e)||e.getAttribute('placeholder')||(e.getAttribute('aria-labelledby')?'x':'')||(e.labels&&e.labels.length?'x':'')||(e.querySelector&&e.querySelector('img[alt]:not([alt=""])')?'x':'')).trim();
    if(!n&&!/hidden|file/.test(e.type||''))R.push(['botão ou campo sem nome',nome(e)]);
    if((r.width<40||r.height<40)&&!/checkbox|radio|file|range|color/.test(e.type||'')&&s.position!=='absolute')R.push(['toque pequeno',nome(e),Math.round(r.width)+'x'+Math.round(r.height),txt(e)])}}
  if(e.childNodes.length&&[...e.childNodes].some(n=>n.nodeType===3&&n.textContent.trim())){
   if(s.textOverflow!=='ellipsis'&&/hidden|clip/.test(s.overflowX)&&e.scrollWidth>e.clientWidth+2&&s.webkitLineClamp==='none')R.push(['texto cortado',nome(e),txt(e)]);
   if(/undefined|NaN|\[object|null/.test(e.innerText||''))if(/\b(undefined|NaN|null)\b|\[object/.test([...e.childNodes].filter(n=>n.nodeType===3).map(n=>n.textContent).join(' ')))R.push(['texto estranho',nome(e),txt(e)]);
   const px=parseFloat(s.fontSize);if(px<11.5&&!e.closest('svg'))R.push(['letra pequena',nome(e),px,txt(e)])}}
 const ids={};document.querySelectorAll('[id]').forEach(e=>ids[e.id]=(ids[e.id]||0)+1);for(const k in ids)if(ids[k]>1)R.push(['código repetido na tela',k,ids[k]]);
 return R}
