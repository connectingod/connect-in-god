const LD=localStorage.getItem('quem')==='lider';
const u={uid:LD?'uid-lider':'uid-exemplo-1',email:LD?'lider@exemplo.com':'pessoa@exemplo.com',emailVerified:true,isAnonymous:false,displayName:'Maria Exemplo',providerData:[]};
export const getAuth=()=>({currentUser:u});export const onAuthStateChanged=(a,f)=>{setTimeout(()=>f(u),150);return()=>{}};
export const signInAnonymously=async()=>({user:u}),signInWithPopup=async()=>({user:u}),linkWithPopup=async()=>({user:u}),signInWithCredential=async()=>({user:u}),signOut=async()=>{};
export class GoogleAuthProvider{setCustomParameters(){}static credentialFromError(){return null}}
