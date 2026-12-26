/* Temas da Pesquisa: todo versículo citado existe nas duas traduções, sem repetição dentro do tema. */
const fs=require('fs'),R=process.env.RAIZ||__dirname+'/../..',s=fs.readFileSync(R+'/index.html','utf8');
const i=s.indexOf('const TEMAS=')+12;let n=0,j=i;for(;;j++){if(s[j]==='[')n++;if(s[j]===']'&&!--n)break}
const T=eval(s.slice(i,j+1)),L={},le=(d,b)=>L[d+b]||(L[d+b]=JSON.parse(fs.readFileSync(`${R}/${d}/${b}.json`,'utf8')));let f=0,c=0;

const pega=(d,b,k,v)=>{const x=le(d,b+1),y=((x.v||x)[k]||[])[v];return y==null?null:String(y)}; /* na lista, livro, capítulo e versículo contam a partir de zero */
for(const [nome,ref] of T){const vis=new Set();for(const r of ref){const [b,k,...vs]=r;for(const v of vs){c++;const h=b+'.'+k+'.'+v;if(vis.has(h)){f++;console.log('repetido',nome,h)}vis.add(h);for(const d of['books','books-kja']){const t=pega(d,b,k,v);if(!t||String(t).trim().length<8){f++;console.log('sem texto',nome,d,h,t)}}}}}
const nomes=T.map(t=>t[0]);console.log(T.length,'temas,',c,'versículos,',f,'falhas; ordem alfabética:',nomes.join()===[...nomes].sort((a,b)=>a.localeCompare(b,'pt')).join());
