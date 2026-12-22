import fs from 'fs';import {MeshoptSimplifier as S} from 'meshoptimizer';await S.ready;
const [,,ent,sai,err0,json]=process.argv;const b=fs.readFileSync(ent);let i=0,out=[],T=0,N=0;const E=JSON.parse(json||'{}');
while(i<b.length){const cab=b.subarray(i,i+32);const nome=cab.subarray(0,16).toString().split('\0')[0];const nv=b.readUInt32LE(i+32),nt=b.readUInt32LE(i+36);i+=40;const f=n=>{const a=new Float32Array(b.buffer.slice(b.byteOffset+i,b.byteOffset+i+n*4));i+=n*4;return a};const p=f(nv*3),nn=f(nv*3),c=f(nv*3);const t=new Uint32Array(b.buffer.slice(b.byteOffset+i,b.byteOffset+i+nt*12));i+=nt*12;
 const at=new Float32Array(nv*6);for(let k=0;k<nv;k++){for(let j=0;j<3;j++){at[k*6+j]=nn[k*3+j];at[k*6+3+j]=Math.sqrt(Math.max(0,c[k*3+j]))}}
 const e=(E[nome]||1)*+err0;const [r]=S.simplifyWithAttributes(t,p,3,at,6,nome==='pele'||nome==='cabeca'?[.010,.010,.010,.14,.14,.14]:/^(tunica|blusa|calca|cinto|saiote|couraca|faixa|elmo|alca|lata|rodas)/.test(nome)?[.012,.012,.012,.16,.16,.16]:[.012,.012,.012,.03,.03,.03],null,300,e,['ErrorAbsolute','Prune']);
 const mp=new Int32Array(nv).fill(-1);let m=0;const P=[];const ix=new Uint32Array(r.length);for(let k=0;k<r.length;k++){const v=r[k];if(mp[v]<0){mp[v]=m++;P.push(p[v*3],p[v*3+1],p[v*3+2])}ix[k]=mp[v]}
 const h=Buffer.alloc(8);h.writeUInt32LE(m,0);h.writeUInt32LE(ix.length/3,4);out.push(cab,h,Buffer.from(new Float32Array(P).buffer),Buffer.from(ix.buffer));T+=ix.length/3;N+=m;console.log(nome.padEnd(10),nt,'->',ix.length/3)}
fs.writeFileSync(sai,Buffer.concat(out));console.log('total',N,'v',T,'t');
