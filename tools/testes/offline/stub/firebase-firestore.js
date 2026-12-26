/* banco de mentira guardado no localStorage 'bd'; sem internet, como o Firestore: ler falha, gravar fica esperando */
const L=()=>JSON.parse(localStorage.getItem('bd')||'{}'),G=d=>localStorage.setItem('bd',JSON.stringify(d));
const off=()=>!navigator.onLine;
const espera=()=>new Promise(r=>{if(!off())return r();addEventListener('online',()=>r(),{once:true})});
export const getFirestore=()=>({});
export const doc=(b,...p)=>({p:(b.p?[b.p,...p]:p).join('/'),id:p[p.length-1]||'x'+Math.random().toString(36).slice(2)}),collection=(b,...p)=>({p:p.join('/')});
const nega=p=>{const n=localStorage.getItem('negar');if(n&&p.startsWith(n))throw Object.assign(new Error('regra'),{code:'permission-denied'})};
export const getDoc=async r=>{(window.__lei=window.__lei||[]).push(r.p);nega(r.p);if(off())throw Object.assign(new Error('offline'),{code:'unavailable'});const d=L()[r.p];return {exists:()=>!!d,data:()=>d,id:r.id}};
export const setDoc=async(r,d,o)=>{nega(r.p);if(localStorage.getItem('lento')&&r.p.startsWith('mural'))await new Promise(z=>setTimeout(z,14000));await espera();const a=L();a[r.p]=o&&o.merge?{...a[r.p],...d}:d;G(a);(window.__grav=window.__grav||[]).push(r.p)};
export const deleteDoc=async r=>{await espera();const a=L();delete a[r.p];G(a)};
export const getDocsFromServer=async()=>{if(off())throw Object.assign(new Error('offline'),{code:'unavailable'});return {docs:[],size:0,empty:true,forEach(){}}};
export const getCountFromServer=async()=>{if(off())throw Object.assign(new Error('offline'),{code:'unavailable'});return {data:()=>({count:0})}};
const n=(...a)=>a[0]||{};export const query=n,where=n,orderBy=n,limit=n,startAfter=n,endBefore=n,limitToLast=n;
