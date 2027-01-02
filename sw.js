/* Connect in God: abrir sem internet pelo ícone (26/12/2026, pedido do Roger).
   Guarda no celular a última versão do app, as letras, a biblioteca do Firebase e as imagens dos personagens já vistas.
   Regra principal: a rede vem primeiro. A cópia guardada só entra sem internet, com servidor fora do ar ou quando a rede não responde em 4 s.
   Não passa por aqui: version.json (atualização automática), textos da Bíblia (o próprio app guarda em BOOK_CACHE), vídeos, músicas, 3D e o banco.
   Para desligar em todos os celulares: SW_ON=false no index.html e publicar. */
const COFRE='cig-app-v1';
const RAIZ=new URL('./',self.location).href,CAM=new URL(RAIZ).pathname;
const espera=ms=>new Promise(r=>setTimeout(()=>r(null),ms));
const versao=t=>{const m=/const APP_V='([^']*)'/.exec(t);return m?m[1]:''};

/* guarda a página só se ela chegou inteira, e nunca troca uma versão mais nova por uma mais antiga (o GitHub pode mandar a anterior por uns minutos) */
async function guardaPagina(r){
  if(!r||!r.ok||r.type==='opaqueredirect')return '';
  const t=await r.text(),v=versao(t);
  if(!v||!/<\/html>\s*$/.test(t))return '';
  const c=await caches.open(COFRE),a=await c.match(RAIZ),va=a&&a.headers.get('x-cig-v')||'';
  if(va>=v)return t;
  await c.put(RAIZ,new Response(t,{headers:{'content-type':'text/html; charset=utf-8','x-cig-v':v}}));
  return t}
async function guarda(url){const c=await caches.open(COFRE);if(await c.match(url))return;
  const r=await fetch(url,{mode:'cors',credentials:'omit'});if(r.ok)await c.put(url,r);return r}

/* o que a página usa de fora: as letras (só o alfabeto latino) e o Firebase, com os endereços lidos da própria página */
async function guardaExtras(t){
  const L=[],f=/<link href="(https:\/\/fonts\.googleapis\.com\/css2[^"]+)"/.exec(t),b=/const V='([\d.]+)',B='(https:\/\/www\.gstatic\.com\/firebasejs\/)'/.exec(t);
  ['icon.png','icon-192.png?v=2','jogos/controle.webp'].forEach(u=>L.push(guarda(RAIZ+u)));
  if(b)['app','auth','firestore'].forEach(n=>L.push(guarda(b[2]+b[1]+'/firebase-'+n+'.js')));
  if(f)L.push((async()=>{const u=f[1].replace(/&amp;/g,'&'),c=await caches.open(COFRE);let r=await c.match(u);
    if(!r){r=await fetch(u,{mode:'cors',credentials:'omit'});if(!r.ok)return;await c.put(u,r.clone())}
    const css=await r.text(),re=/\/\* latin \*\/[^}]*?url\((https:[^)]+)\)/g,U=new Set();let m;while(m=re.exec(css))U.add(m[1]);
    await Promise.all([...U].map(guarda))})());
  await Promise.all(L.map(p=>p.catch(()=>{})))}

self.addEventListener('install',e=>{self.skipWaiting();
  e.waitUntil((async()=>{const t=await guardaPagina(await fetch(RAIZ));if(!t)throw new Error('página incompleta');await guardaExtras(t)})())});
self.addEventListener('activate',e=>e.waitUntil((async()=>{
  for(const k of await caches.keys())if(/^cig-app-/.test(k)&&k!==COFRE)await caches.delete(k);
  await self.clients.claim()})()));

async function pagina(ev,novo){
  const rede=fetch(ev.request);
  ev.waitUntil(rede.then(r=>guardaPagina(r.clone())).catch(()=>{}));
  const r=await Promise.race([rede.catch(()=>null),espera(novo?12000:4000)]);
  if(r&&(r.ok||r.type==='opaqueredirect'))return r;
  const a=await caches.match(RAIZ,{cacheName:COFRE}).catch(()=>null);
  return a||r||rede}

/* primeiro o que está guardado: endereços com número de versão, que não mudam de conteúdo */
async function guardado(ev,url){
  const c=await caches.open(COFRE),a=await c.match(url);if(a)return a;
  const fora=!url.startsWith(RAIZ),r=await fetch(fora?new Request(url,{mode:'cors',credentials:'omit'}):ev.request);
  if(r.ok&&r.status===200){const k=r.clone();
    ev.waitUntil((async()=>{if(!fora){const p=new URL(url).pathname;for(const q of await c.keys())if(q.url!==url&&new URL(q.url).pathname===p)await c.delete(q)}await c.put(url,k)})().catch(()=>{}))}
  return r}

self.addEventListener('fetch',ev=>{const q=ev.request;if(q.method!=='GET')return;
  const u=new URL(q.url);
  if(u.origin===self.location.origin){
    if(q.mode==='navigate'){if(u.pathname===CAM||u.pathname===CAM+'index.html')ev.respondWith(pagina(ev,u.searchParams.has('v')));return}
    if(!u.pathname.startsWith(CAM))return;
    const p=u.pathname.slice(CAM.length);
    if(/^icon(-192)?\.png$|^jogos\/[\w-]+\.webp$|^(personagens\/(m\/)?|trofeu\/)[\w-]+\.webp$/.test(p))ev.respondWith(guardado(ev,q.url));
    return}
  if(u.origin==='https://fonts.googleapis.com'||u.origin==='https://fonts.gstatic.com'||(u.origin==='https://www.gstatic.com'&&u.pathname.startsWith('/firebasejs/')))ev.respondWith(guardado(ev,q.url).catch(()=>fetch(q)))});
