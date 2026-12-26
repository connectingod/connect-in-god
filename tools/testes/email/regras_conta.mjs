// Regras com a conta de e-mail e senha, no simulador oficial. Rodar numa pasta com @firebase/rules-unit-testing e firebase (npm) e com r2.rules (ver monta.sh). Porta do banco: 8085.
import {initializeTestEnvironment as I,assertSucceeds as S,assertFails as F} from '@firebase/rules-unit-testing';
import {doc,getDoc,getDocs,setDoc,deleteDoc,collection} from 'firebase/firestore';import {readFileSync} from 'fs';
const e=await I({projectId:'demo-conta',firestore:{rules:readFileSync('r2.rules','utf8'),host:'127.0.0.1',port:8085}});
const C=(u,p,m,v)=>e.authenticatedContext(u,{...(m?{email:m,email_verified:v}:{}),firebase:{sign_in_provider:p}}).firestore();
const goo=C('g1','google.com','caio@exemplo.com',true),gooSem=C('g2','google.com','duda@exemplo.com',false),ok_=C('e1','password','ana@exemplo.com',true),pend=C('e2','password','bia@exemplo.com',false),an=C('a1','anonymous'),ld=C('l1','google.com','lider@exemplo.com',true),ldS=C('l2','password','lider@exemplo.com',true),nada=e.unauthenticatedContext().firestore();
let ok=0,r=0;const T=async(t,p)=>{try{await p;ok++}catch(x){r++;console.log('FALHA',t,String(x).slice(0,160))}};
await setDoc(doc(ld,'mural/avisos'),{L:[],at:1});
for(const [n,d,u,pode] of [['Google',goo,'g1',1],['Google sem a marca de confirmado',gooSem,'g2',1],['e-mail confirmado',ok_,'e1',1],['e-mail por confirmar',pend,'e2',0],['sem conta',an,'a1',0]]){
  const A=pode?S:F,q=(t,p)=>T(n+': '+t,A(p));
  await q('grava o backup',setDoc(doc(d,'backups/'+u),{data:'CIG2:x',at:1,v:1}));await q('lê o backup',getDoc(doc(d,'backups/'+u)));await T(n+': backup alheio não',F(getDoc(doc(d,'backups/outro'))));await q('apaga o backup',deleteDoc(doc(d,'backups/'+u)));
  await q('lê os avisos',getDoc(doc(d,'mural/avisos')));await T(n+': não grava avisos',F(setDoc(doc(d,'mural/avisos'),{L:[],at:2})));
  await q('lê curtidas',getDocs(collection(d,'palavras/p1/curtidas')));await q('curte',setDoc(doc(d,'palavras/p1/curtidas/'+u),{at:1}));
  await T(n+': reserva o @',S(setDoc(doc(d,'usuarios/pessoa.'+u),{uid:u,at:1})));await q('comenta',setDoc(doc(d,'palavras/p1/comentarios/c'+u),{uid:u,nome:'Pessoa',user:'pessoa.'+u,texto:'Amém',at:1}));await q('lê comentários',getDocs(collection(d,'palavras/p1/comentarios')));
  await q('grava a foto',setDoc(doc(d,'avatares/'+u),{foto:'data:image/jpeg;base64,AAAA',at:1}));await T(n+': não lista pessoas',F(getDocs(collection(d,'members'))));await T(n+': não lista fotos',F(getDocs(collection(d,'avatares'))));
}
await T('registro com conta email',S(setDoc(doc(ok_,'members/e1'),{nome:'Ana Exemplo',apelido:'Ana',conta:'email',email:'ana@exemplo.com',leituras:1,genero:'F',faixa:'18a24'})));await T('registro com conta google',S(setDoc(doc(goo,'members/g1'),{nome:'Caio Exemplo',conta:'google'})));await T('conta inventada não',F(setDoc(doc(ok_,'members/e1'),{nome:'Ana Exemplo',conta:'outra'})));
await T('líder pelo Google lista',S(getDocs(collection(ld,'members'))));await T('líder pelo Google bloqueia',S(setDoc(doc(ld,'moderacao/e1'),{tipo:'bloqueio',alcance:'tudo',motivo:'teste de regra',at:1,ate:0,nome:'Ana'})));
await T('e-mail do líder com senha não lista',F(getDocs(collection(ldS,'members'))));await T('e-mail do líder com senha não modera',F(setDoc(doc(ldS,'moderacao/g1'),{tipo:'bloqueio',alcance:'tudo',motivo:'teste de regra',at:1,ate:0,nome:'Caio'})));await T('e-mail do líder com senha não grava avisos',F(setDoc(doc(ldS,'mural/avisos'),{L:[],at:3})));
await T('bloqueada não grava backup',F(setDoc(doc(ok_,'backups/e1'),{data:'CIG2:x',at:2,v:1})));await T('bloqueada pede revisão',S(setDoc(doc(ok_,'feedback/f1'),{uid:'e1',nome:'Ana Exemplo',tipo:'revisao',texto:'Pode rever?',at:1,status:'nova'})));
await T('sem entrar não lê avisos',F(getDoc(doc(nada,'mural/avisos'))));await T('sem entrar não lê backup',F(getDoc(doc(nada,'backups/e1'))));
console.log(ok,'certas',r,'falhas');await e.cleanup();process.exit(r?1:0);
