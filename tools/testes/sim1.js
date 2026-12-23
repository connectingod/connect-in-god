/* Um ano de uso com faltas ao acaso, comparado com um modelo independente da regra das vidas e da sequência. */
const {Celular}=require('./simapp.js');
const ini=+process.argv[2]||1,fim=+process.argv[3]||ini,DIAS=+process.argv[4]||365,AJ=process.argv[5]==='aj';
const pad=n=>String(n).padStart(2,'0'),ds=d=>`${d.getFullYear()}-${pad(d.getMonth()+1)}-${pad(d.getDate())}`,dia=i=>new Date(2027,0,1+i),soma=(s,k)=>{const [a,m,d]=s.split('-').map(Number);return ds(new Date(a,m-1,d+k))};
function rnd(s){return()=>{s|=0;s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}}
const seqAte=(D,s)=>{let n=0;while(D.has(s)){n++;s=soma(s,-1)}return n};
(async()=>{let dif=0;for(let sem=ini;sem<=fim;sem++){const R=rnd(sem*7919),pf=.08+R()*.25,p2=.15+R()*.3,ac=.5+R()*.5;
  let ls={'cig-v1':JSON.stringify({read:[],days:[],best:0,r27:true,prof:{name:'Ana',full:'Ana Lima',user:'analima',genero:'F'},...(AJ?{}:{ini27:0})}),'cig-tour27':'1'};
  /* modelo */ const D=new Set(),M={mes:'',v:3,rec:null,best:0};let xpAnt=0,erros=0;const de=AJ?20+Math.floor(R()*200):0;
  for(let i=de;i<Math.min(365,de+DIAS);i++){const hoje=ds(dia(i)),x=R(),quer=x<pf?0:x<pf+p2?2+(R()<.3?1:0)+(R()<.1?3:0):1;
    const abre=quer>0||R()<.4;if(!abre)continue;const aceita=R()<ac;
    const c=new Celular(ls).abre(hoje+'T'+pad(6+Math.floor(R()*16))+':10');if(c.erros.length){console.log('ERRO ao abrir',sem,hoje,c.erros[0]);process.exit(1)}
    if(M.mes!==hoje.slice(0,7)){M.mes=hoje.slice(0,7);M.v=3}
    /* conferência do modelo na primeira abertura do dia: o que aconteceu desde a última conferência */
    if(M.rec&&M.rec.d!==hoje){const r=M.rec;let g=0;while(g<5&&!D.has(soma(hoje,-1-g)))g++;
      if(!r.sus){const n=Math.max(r.d===M.ult?M.nh:0,D.has(r.d)?1:0);if(n>=2){r.falta-=n-1}else if(n===1){if(r.tol){[...r.perd].sort().slice(-r.falta).forEach(z=>D.delete(z));M.rec=null}else r.tol=1}
        if(M.rec&&(r.falta<=0||(n===0&&g===0)))M.rec=null}else if(g===0)M.rec=null;
      if(M.rec){if(g>3)M.rec=null;else{if(g>0)r.sus=true;r.d=hoje}}}
    let g=0;while(g<4&&!D.has(soma(hoje,-1-g)))g++;const sq=g>=1&&g<=3?seqAte(D,soma(hoje,-1-g)):0,pend0=()=>c.x(AJ?'ajPendC().length':'(()=>{let n=0;for(let i=0;i<=Math.min(TI,364);i++)if(!isRead(i))n++;return n})()');
    const pode=sq>=2&&M.v>=g&&pend0()>0;const pApp=c.x('vdPode()');if(pApp!==pode){console.log('DIFERE vdPode',sem,hoje,{app:pApp,modelo:pode,g,sq,v:M.v,vApp:c.x('vdN()')});dif++}
    let uso=false;if(quer&&pode&&aceita){c.x('vdUsar()');uso=true}
    let n=0;for(let k=0;k<quer;k++){
      if(AJ){const antes=c.x('chSet().size');if(c.x('ajFeito(ajHoje()||[])')){if(!uso&&!c.x('!!vdRec()'))break;if(c.x('vdRec()')){c.x('vdAbrir()')}else break}
        c.x('ajMark(true)');if(c.x('chSet().size')===antes)break;n=c.x('vdHjN()')}
      else{const L=c.x('(()=>{const L=[];for(let i=0;i<=Math.min(TI,364);i++)if(!isRead(i))L.push(i);return L})()');if(!L.length)break;const alvo=R()<.5&&L.includes(i)?i:L[0];c.x(`setRead(${alvo},true)`);n++}
    }
    /* modelo do dia */
    if(n){const falta=pend0()===0;
      if(uso){if(n>=2||falta){for(let k=1;k<=g;k++)D.add(soma(hoje,-k));M.v-=g;const o=M.rec&&M.rec.sus?M.rec:null,T=g+(o?o.falta:0),perd=[...(o?o.perd:[]),...Array.from({length:g},(_,k)=>soma(hoje,-(k+1)))];const resto=falta?0:T-(n-1);M.rec=resto>0?{d:hoje,falta:T,tol:o?o.tol:0,perd}:null}}
      else if(M.rec&&!M.rec.sus&&(M.rec.falta-(n-1)<=0||falta))M.rec=null;
      D.add(hoje);M.best=Math.max(M.best,seqAte(D,hoje))}
    M.ult=hoje;M.nh=n;
    await c.passa(3000);const q=c.x('({s:streak(),v:vdN(),d:[...S.days].sort().join(),b:S.best,r:vd().rec,x:xpTot(),l:S.read.length,u:new Set(S.read).size,h:vdHjN()})');
    const sm=D.has(hoje)?seqAte(D,hoje):D.has(soma(hoje,-1))?seqAte(D,soma(hoje,-1)):0,rm=M.rec?M.rec.falta:null,ra=q.r?q.r.falta:null;
    if(q.s!==sm||q.v!==M.v||q.d!==[...D].sort().join()||(rm===null)!==(ra===null)||rm!==ra||q.l!==q.u){dif++;erros++;console.log('DIFERE',sem,hoje,'leu',n,'uso',uso,{app:{s:q.s,v:q.v,rec:q.r&&{f:q.r.falta,t:q.r.tol,s:q.r.sus,d:q.r.d}},modelo:{s:sm,v:M.v,rec:M.rec&&{f:M.rec.falta,t:M.rec.tol,s:M.rec.sus}},dias:q.d===[...D].sort().join()?'iguais':'diferentes'});if(erros>2)break}
    if(q.b<q.s)console.log('RECORDE menor que a sequência',sem,hoje,q.b,q.s);if(q.x<xpAnt)console.log('XP caiu',sem,hoje,xpAnt,q.x);xpAnt=q.x;
    if(c.erros.length)console.log('ERRO',sem,hoje,c.erros[0]);ls=Object.fromEntries(c.ls)}
  const S=JSON.parse(ls['cig-v1']);console.log('cenário',sem,'dias lidos',S.read.length,'recorde',S.best,'modelo',M.best,'xp',xpAnt)}
 console.log('diferenças',dif,global.__un?.length||0);process.exit(0)})();
