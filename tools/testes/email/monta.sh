#!/bin/bash
# Prepara os testes da conta com e-mail: biblioteca oficial do Firebase ligada aos simuladores do Google.
# Antes: npm i firebase@10.12.2 numa pasta (FB=pasta/node_modules/firebase) e o preparo de offline/off.py (certificado e fontes em /tmp/offline).
# Simuladores: pasta com firebase-tools e este firebase.json: {"firestore":{"rules":"r2.rules"},"emulators":{"auth":{"port":9099},"firestore":{"port":8085},"ui":{"enabled":false},"singleProjectMode":false}}
# r2.rules é uma cópia de tools/firestore.rules com o e-mail do líder trocado por lider@exemplo.com. Ligar com: npx firebase emulators:start --project connect-in-god
FB=${FB:-/tmp/fb/node_modules/firebase}; D=/tmp/fbx; mkdir -p $D
cp $FB/firebase-app.js $D/; cp $FB/firebase-auth.js $D/real-auth.js; cp $FB/firebase-firestore.js $D/real-fs.js
cat > $D/firebase-auth.js <<'J'
export * from './real-auth.js';
import * as A from './real-auth.js';
let a=null;
export function getAuth(app){if(!a){a=A.getAuth(app);A.connectAuthEmulator(a,'http://127.0.0.1:9099',{disableWarnings:true});window.__auth=a}return a}
/* a janela do Google vira uma conta escolhida pelo teste (localStorage teste-google) */
const G=()=>{const g=localStorage.getItem('teste-google');if(!g)throw Object.assign(new Error('fechou'),{code:'auth/popup-closed-by-user'});return A.GoogleAuthProvider.credential(g)};
export const signInWithPopup=async au=>A.signInWithCredential(au,G());
export const linkWithPopup=async u=>A.linkWithCredential(u,G());
J
cat > $D/firebase-firestore.js <<'J'
export * from './real-fs.js';
import * as S from './real-fs.js';
let f=null;
export function getFirestore(app){if(!f){f=S.getFirestore(app);S.connectFirestoreEmulator(f,'127.0.0.1',8085)}return f}
J
