import * as T from 'three';
import {OrbitControls} from 'three/addons/controls/OrbitControls.js';
import {RoomEnvironment} from 'three/addons/environments/RoomEnvironment.js';

/* Lê um modelo: cabeçalho JSON, depois, por parte, posição em diferenças (16 bits), normal, cor, sombra e índices */
export async function baixa(url, andou){
  const r = await fetch(url); if(!r.ok) throw new Error('rede');
  const tam = +url.split('#')[1] || 0, lei = r.body.getReader(), ped = []; let n = 0;
  for(;;){ const {done, value} = await lei.read(); if(done) break; ped.push(value); n += value.length; if(tam) andou(Math.min(1, n / tam)); }
  const cru = new Blob(ped).stream().pipeThrough(new DecompressionStream('gzip'));
  const buf = await new Response(cru).arrayBuffer();
  const L = new DataView(buf).getUint32(0, true), M = JSON.parse(new TextDecoder().decode(new Uint8Array(buf, 4, L)));
  let i = 4 + L; const lin = new Float32Array(256).map((_, k) => { k /= 255; return k <= .04045 ? k / 12.92 : ((k + .055) / 1.055) ** 2.4; });
  for(const p of M.partes){
    const v = p.v, pos = new Float32Array(v * 3), nor = new Float32Array(v * 3), cor = new Float32Array(v * 3), quente = [.40, .30, .30];
    for(let j = 0; j < 3; j++){ const a = new Int16Array(buf.slice(i, i + v * 2)); i += v * 2; let q = 0; const e = (p.hi[j] - p.lo[j]) / 32767; for(let k = 0; k < v; k++){ q += a[k]; pos[k * 3 + j] = p.lo[j] + q * e; } }
    const N = new Int8Array(buf, i, v * 3); i += v * 3; const C = new Uint8Array(buf, i, v * 3); i += v * 3; const A = new Uint8Array(buf, i, v); i += v;
    for(let k = 0; k < v; k++){ const s = A[k] / 255, t = s * s * (3 - 2 * s); for(let j = 0; j < 3; j++){ nor[k * 3 + j] = N[j * v + k] / 127; cor[k * 3 + j] = lin[C[j * v + k]] * (quente[j] + (1 - quente[j]) * t); } }
    i += (4 - (v * 13) % 4) % 4;
    const m = p.t * 3, D = p.g ? new Int16Array(buf.slice(i, i + m * 2)) : new Int32Array(buf.slice(i, i + m * 4)); i += m * (p.g ? 2 : 4); if(p.g && (m * 2) % 4) i += 2;
    const ix = new Uint32Array(m); let u = 0; for(let k = 0; k < m; k++){ u += D[k]; ix[k] = u; }
    const g = new T.BufferGeometry(); g.setAttribute('position', new T.BufferAttribute(pos, 3)); g.setAttribute('normal', new T.BufferAttribute(nor, 3)); g.setAttribute('color', new T.BufferAttribute(cor, 3)); g.setIndex(new T.BufferAttribute(ix, 1)); p.geo = g;
  }
  return M;
}

const brilho = {value: 0}, cabeca = {value: new T.Vector3()};
const mats = {};
/* corpo que se inclina na cintura (Abigail): x ângulo, y altura da cintura, z meia faixa da dobra, w profundidade do eixo */
const curva = {value: new T.Vector4(0, .93, .115, 0)};
/* barriga de Isabel: centro e quanto cresce no salto (Lc 1:41) */
const ventre = {value: new T.Vector4(0, 0, 0, 0)};
const curvo = m => { const antes = m.onBeforeCompile; m.onBeforeCompile = (s, r) => { antes.call(m, s, r); s.uniforms.uCv = curva; s.uniforms.uVt = ventre;
  s.vertexShader = s.vertexShader.replace('#include <common>', `#include <common>
uniform vec4 uCv;uniform vec4 uVt;
float kCv(vec3 p){return smoothstep(uCv.y-uCv.z,uCv.y+uCv.z,p.y+max(0.,p.z-uCv.w-.15)*1.3)*uCv.x;}
vec2 rCv(vec2 v,float a){float s=sin(a),c=cos(a);return vec2(v.x*c-v.y*s,v.x*s+v.y*c);}`).replace('#include <beginnormal_vertex>', '#include <beginnormal_vertex>\nobjectNormal.yz=rCv(objectNormal.yz,kCv(position));')
    .replace('#include <begin_vertex>', '#include <begin_vertex>\nif(uVt.w!=0.){vec3 d=position-uVt.xyz;float q=dot(d,d);transformed+=d/sqrt(q+.0004)*uVt.w*exp(-q/.05);}\n{vec2 oCv=vec2(uCv.y,uCv.w);transformed.yz=rCv(transformed.yz-oCv,kCv(position))+oCv;}'); }; return m; };
let sombraC = null;
function mat(n, fixo){
  if(!fixo && n !== 'fogo' && !mats[n]) mats[n] = curvo(cria(n));
  const k = fixo || n === 'fogo' ? 'fixo-' + n : n; return mats[k] ??= cria(n);
}
function cria(n){
  const O = {vertexColors: true}, F = {
    pele: {roughness: .50, sheen: .35, sheenRoughness: .6, sheenColor: new T.Color('#ff9a78'), specularIntensity: .5},
    pano: {roughness: .92, sheen: .5, sheenRoughness: .5, sheenColor: new T.Color('#ffffff').multiplyScalar(.35), specularIntensity: .3},
    seda: {roughness: .48, sheen: .4, sheenRoughness: .4, sheenColor: new T.Color('#ffffff').multiplyScalar(.4)},
    cabelo: {roughness: .50, specularIntensity: .7}, couro: {roughness: .55}, madeira: {roughness: .72}, la: {roughness: .95, sheen: .6, sheenColor: new T.Color('#fff4e6')},
    ouro: {metalness: 1, roughness: .26, envMapIntensity: 1.9}, gema: {roughness: .08, clearcoat: 1, envMapIntensity: 1.6}, olho: {roughness: .08, clearcoat: 1}, piso: {roughness: .20, clearcoat: .5}, escuro: {roughness: .6},
    rio: {roughness: .12, clearcoat: 1, envMapIntensity: 1.2}, agua: {roughness: .10, clearcoat: 1, transparent: true, opacity: .82}, vento: {roughness: .7, transparent: true, opacity: .62, sheen: .5, sheenColor: new T.Color('#dfeaf6')}
  };
  const m = n === 'fogo' ? new T.MeshBasicMaterial({vertexColors: true, toneMapped: false}) : new T.MeshPhysicalMaterial({...O, ...(F[n] || {roughness: .88, specularIntensity: .35})});
  if(n === 'pele') m.onBeforeCompile = s => { s.uniforms.uB = brilho; s.uniforms.uC = cabeca;
    s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nvarying vec3 vL;').replace('#include <begin_vertex>', '#include <begin_vertex>\nvL=position;');
    s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\nvarying vec3 vL;uniform float uB;uniform vec3 uC;')
      .replace('#include <emissivemap_fragment>', '#include <emissivemap_fragment>\ntotalEmissiveRadiance+=diffuseColor.rgb*vec3(.10,.045,.03)+vec3(1.,.74,.42)*uB*smoothstep(.40,.10,distance(vL,uC));'); };
  return m;
}
function texOlho(iris){
  const c = document.createElement('canvas'), W = c.width = 512, H = c.height = 256, x = c.getContext('2d'), I = x.createImageData(W, H), k = new T.Color(iris).convertLinearToSRGB(), base = new T.Color(iris);
  const R = [base.r, base.g, base.b].map(v => Math.pow(v, 1 / 2.2)); const u8 = v => Math.max(0, Math.min(255, v * 255));
  for(let b = 0; b < H; b++) for(let a = 0; a < W; a++){ const t = Math.PI * b / (H - 1), f = 2 * Math.PI * a / W, q = t / .62; let p;
    if(q < .46) p = [.07, .05, .05]; else if(q < 1){ const s = (q - .46) / .54, g = (.72 + .55 * s) * (1 + .10 * Math.sin(f * 23) * Math.sin(f * 7 + 1)) * (Math.sin(f) < -.2 ? 1.14 : .92) * (1 - .55 * Math.max(0, (s - .80) / .20)); p = R.map(v => v * g); }
    else { const g = .62 + .38 * Math.min(1, (q - 1) / .07); p = [.945 * g, .935 * g, .92 * g]; }
    const o = (b * W + a) * 4; I.data[o] = u8(p[0]); I.data[o + 1] = u8(p[1]); I.data[o + 2] = u8(p[2]); I.data[o + 3] = 255; }
  x.putImageData(I, 0, 0); const t = new T.CanvasTexture(c); t.colorSpace = T.SRGBColorSpace; t.anisotropy = 4; return t;
}

export class Palco{
  constructor(el){
    this.el = el; const r = this.r = new T.WebGLRenderer({antialias: true, alpha: true, powerPreference: 'high-performance'});
    r.toneMapping = T.ACESFilmicToneMapping; r.toneMappingExposure = 1.02; r.shadowMap.enabled = true; r.shadowMap.type = T.PCFShadowMap; r.shadowMap.autoUpdate = false; el.append(r.domElement); r.domElement.setAttribute('role', 'img');
    const s = this.s = new T.Scene(), pm = new T.PMREMGenerator(r); s.environment = pm.fromScene(new RoomEnvironment(), .04).texture; s.environmentIntensity = .42;
    this.cam = new T.PerspectiveCamera(26, 1, .1, 40);
    const o = this.o = new OrbitControls(this.cam, r.domElement); o.enableDamping = true; o.dampingFactor = .08; o.enablePan = false; o.minPolarAngle = .55; o.maxPolarAngle = 1.62; o.rotateSpeed = .8; o.addEventListener('change', () => this.pede()); o.addEventListener('start', () => { this.volta = 0; if(this.mostraA > .2) this.mostraA = .2; this.mexeu = true; });
    s.add(this.h = new T.HemisphereLight('#dfeaff', '#8a6a50', .75));
    const k = this.k = new T.DirectionalLight('#fff0dc', 2.7); k.castShadow = true; k.shadow.mapSize.set(2048, 2048); Object.assign(k.shadow.camera, {left: -1.3, right: 1.3, top: 1.6, bottom: -1.5, near: .5, far: 9}); k.shadow.bias = -.0006; k.shadow.normalBias = .012; k.shadow.radius = 3; s.add(k, k.target);
    const b = this.b = new T.DirectionalLight('#ffd2a4', 1.5); s.add(b, b.target); this.g = null; this.sujo = true; this.t0 = performance.now(); this.ativo = true;
    new ResizeObserver(() => this.mede()).observe(el); this.mede();
    new IntersectionObserver(e => { this.ativo = e[0].isIntersecting; this.pede(); }).observe(el);
    const f = t => { requestAnimationFrame(f); if(!this.ativo || document.hidden || t - (this.ult || 0) < 30) return; this.ult = t; this.passo(t / 1000); }; requestAnimationFrame(f);
  }
  pede(){ this.sujo = true; }
  mede(){ const w = this.el.clientWidth, h = this.el.clientHeight; if(!w || !h) return; this.r.setPixelRatio(Math.min(devicePixelRatio || 1, 2)); this.r.setSize(w, h); this.cam.aspect = w / h; this.alto = 78; this.enquadra(h); this.cam.setViewOffset(w, h, 0, -this.alto / 2, w, h); this.cam.updateProjectionMatrix(); this.pede(); }
  enquadra(h){ const a = this.cam.aspect, alt = 2.62, larg = 1.72, tg = Math.tan(this.cam.fov * Math.PI / 360); this.dist = Math.max(alt / 2 / tg * h / (h - this.alto), larg / 2 / (tg * a)) + .55; this.o.minDistance = this.dist * .34; this.o.maxDistance = this.dist * 1.15; }
  mostra(M, cfg){
    if(this.g) this.s.remove(this.g); const g = this.g = new T.Group(), corpo = this.corpo = new T.Group(); g.add(corpo); this.piscas = []; this.funda = null; this.fogo = null; this.luzF = null; this.ave = null; this.voo = 0; this.riso = null; this.ri = 0; this.jarro = null; this.jorro = null; this.serve = 0; this.reps = {}; this.cai = 0; this.po = null; this.braco = null; this.mostraA = 0; this.vista0 = null; this.fw = 0; this.foco = new T.Vector3(); this.pand = null; this.chama = null; this.luzT = null; this.danca = 0; this.corda = null; this.solta = 0; this.vento = null; this.sopra = 0; this.vv = 0; this.noiteA = 0; this.quebra = 0; this.cacosG = null; this.inteiro = null; this.colhe = 0; this.ergueA = 0; this.palmas = null; this.reza = null; this.temG = null; this.resposta = 0; this.clarao = null; this.chamado = 0; this.dorme = false; this.cama = M.cama || null; this.bicho = null; this.inclina = 0; this.pavG = null; this.leque = 0; this.alt = null; this.fogoA = 0; this.rio = null; this.fere = 0; this.manG = null; this.px = null; this.engole = 0; this.leaoG = null; this.livra = 0; this.derrama = 0; this.fio = null; this.belem = null; this.prepara = 0; this.salta = 0; this.puxa = 0; this.redeG = null; ventre.value.set(0, 0, 0, 0); this.ventre0 = M.ventre || null; this.petalas = null; this.riu = false; this.esc = 1; this.cab = null; curva.value.set(0, ...(M.curva || [.93, .115, 0])); this.noite(0);
    cabeca.value.set(...M.olhos[0]).add(new T.Vector3(...M.olhos[1])).multiplyScalar(.5).addScaledVector(new T.Vector3(...M.frente), .02);
    for(const p of M.partes){ const m = new T.Mesh(p.geo); m.name = p.n; const chao = /^(base\d?|capim|flores|pedras|piso\d|rejunte|la|cara|olhol|galhos|folhas|altar|casco|tarta|tartaol|varas|tenda|tendal|cortina|laco|tapete\d?|muro|janela|no|linho|linhol|conchas|poco|pocoagua|bebedouro|bebeagua|camelo|camelool|camelopa|carvao|cacos|sacos|graos|assento|tronco|tamaras|tamarac|velo|cestoc|cestog|pilar|pilarp|pilarb|banco|tunicab|tunicac|novelo|leito|colchao|colchaob|almofada|cobertor|lampada|asno|coleira|mantaa|mantab|alforje|alforjep|saco|cordas|paesc|odres|odresc|pedrinhas|asnoc|asnocc|asnocl|asnocp|trono|tronoo|almofadat|leaoz?|pavao[poc]?|pena[abc]?|pedraa|lenha|rego|labar|coluna|rocha|corvo[pob]?|jarrose|rioe|riod|sal|juncos|maraz|conchas[jp]|peixe|queixo|nadad|peixeb|cauda|leoa|leoaol|fera[hjdop]?|gruta|favo|mel|gafan|berco[mb]?|cestoi|las|murinho|flora|manjed|feno|palhoca|esteio|lampm|trouxam|rede|sardinf?|barco[pbv]|brasas|paesp)$/.test(p.n);
      m.material = mat(p.m, chao || !!(M.repete && M.repete[p.n])); if(M.curva && !chao) m.customDepthMaterial = sombraC ??= curvo(new T.MeshDepthMaterial());
      m.castShadow = p.m !== 'fogo' && !/^(base|piso|rejunte|flores)/.test(p.n); m.receiveShadow = p.m !== 'fogo';
      if(/^pisca/.test(p.n)){ m.visible = false; this.piscas.push(m); corpo.add(m); }
      else if(p.n === 'funda' || p.n === 'pedra0'){ if(!this.funda){ this.funda = new T.Group(); this.funda.position.set(...M.mao); corpo.add(this.funda); } m.position.set(-M.mao[0], -M.mao[1], -M.mao[2]); this.funda.add(m); }
      else if(/^cantaro/.test(p.n)){ // cântaro de Rebeca: vira para a frente apoiado na mão
        if(!this.jarro){ this.jarro = new T.Group(); this.jarro.position.set(...M.jarro); corpo.add(this.jarro); } m.position.set(-M.jarro[0], -M.jarro[1], -M.jarro[2]); this.jarro.add(m); }
      else if(p.n === 'jorro'){ const q = this.jorro = new T.Group(); q.position.set(0, M.boca[1], 0); m.position.y = -M.boca[1]; m.castShadow = false; q.visible = false; q.add(m); g.add(q); }
      else if(M.repete && M.repete[p.n]){ // peça repetida (tijolos do muro): cada lugar é [x, y, z, giro, largura, altura, fundura]
        const L = Array.isArray(M.repete[p.n]) ? M.repete[p.n] : Array.from({length: M.repete[p.n]}, () => [0, 0, 0, 0, 1, 1, 1]), q = this.reps[p.n] = new T.InstancedMesh(p.geo, m.material, L.length), a = new T.Object3D(), k = new T.Color(); q.castShadow = q.receiveShadow = true; q.userData.L = L; q.frustumCulled = false;
        L.forEach((l, i) => { a.position.set(l[0], l[1], l[2]); a.rotation.set(0, l[3], 0); a.scale.set(l[4], l[5], l[6]); a.updateMatrix(); q.setMatrixAt(i, a.matrix); const h = Math.sin(i * 12.9898) * 43758.5453; q.setColorAt(i, k.setScalar(.80 + .32 * (h - Math.floor(h)))); });
        if(/^palma/.test(p.n)){ if(!this.palmas){ this.palmas = new T.Group(); this.palmas.position.set(...M.copa); g.add(this.palmas); } this.palmas.add(q); } else if(/^pena/.test(p.n)) this.pavaoDe(M, g).add(q); else if(p.n === 'sardin'){ q.material = this.corta(p.m); this.redeDe(M, g).add(q); } else g.add(q); } // folhas da palmeira de Débora: balançam juntas
      else if(/^(ant|ergue)/.test(p.n)){ // antebraço de José, com o anel, e o de Débora: gira no cotovelo
        if(!this.braco){ this.braco = new T.Group(); this.braco.position.set(...M.cotovelo); corpo.add(this.braco); this.braco.userData = {eixo: new T.Vector3(...M.giro), anel: M.anel && new T.Vector3(...M.anel).sub(this.braco.position)}; }
        m.position.set(-M.cotovelo[0], -M.cotovelo[1], -M.cotovelo[2]); this.braco.add(m); }
      else if(/^pandeiro/.test(p.n)){ // pandeiro de Miriã: balança na mão
        if(!this.pand){ this.pand = new T.Group(); this.pand.position.set(...M.pand); this.pand.userData.z = new T.Vector3(...M.pandz); corpo.add(this.pand); } m.position.set(-M.pand[0], -M.pand[1], -M.pand[2]); this.pand.add(m); }
      else if(/^pavao/.test(p.n)) this.pavaoDe(M, g).add(m); // pavão de Salomão
      else if(/^(lenha|rego|labar|coluna)$/.test(p.n)){ // altar de Elias: cada peça gira em torno do pé do altar
        if(!this.alt){ this.alt = {o: new T.Vector3(...M.altar)}; } const q = this.alt[p.n] = new T.Group(); q.position.copy(this.alt.o); if(p.n === 'coluna'){ q.position.y = 3.55; m.position.y = -2.73; } else if(p.n !== 'labar') m.position.copy(this.alt.o).negate(); q.add(m); g.add(q); if(p.n === 'labar' || p.n === 'coluna') q.visible = m.castShadow = false; if(p.n === 'rego') m.castShadow = false; }
      else if(/^rio[ed]$/.test(p.n)){ (this.rio ??= {l: [], M: M.rio}).l.push({g: p.geo, s: p.n === 'rioe' ? -1 : 1, p: p.geo.attributes.position.array.slice(), c: p.geo.attributes.color.array.slice()}); m.castShadow = false; g.add(m); } // águas do Jordão
      else if(/^(peixe|queixo|nadad|peixeb|cauda)$/.test(p.n)){ // grande peixe de Jonas: o que fica abaixo da água é cortado, para não aparecer por baixo da base
        this.r.localClippingEnabled = true; if(!this.px){ const l = M.peixe, c = M.cauda, x = this.px = {g: new T.Group(), q: new T.Group(), c: new T.Group(), l, cl: c, m: {}}; x.g.rotation.order = 'YXZ'; x.g.rotation.set(l[4], l[3], 0); x.g.position.set(l[0], l[1], l[2]); x.c.position.set(c[0], c[1], c[2]); x.c.rotation.y = c[3]; x.q.position.set(...M.dobraq); x.q.rotation.x = .34; x.g.add(x.q); g.add(x.g, x.c); }
        const x = this.px; if(!x.m[p.m]){ x.m[p.m] = cria(p.m); x.m[p.m].clippingPlanes = [{normal: new T.Vector3(0, 1, 0), constant: .10}]; } m.material = x.m[p.m]; if(p.n === 'queixo'){ m.position.set(-M.dobraq[0], -M.dobraq[1], -M.dobraq[2]); x.q.add(m); } else (p.n === 'cauda' ? x.c : x.g).add(m); }
      else if(/^fera[hjdop]$/.test(p.n)){ // leão de Daniel: a cabeça gira no pescoço e o queixo, na boca
        if(!this.leaoG){ const x = this.leaoG = {g: new T.Group(), q: new T.Group(), x: new T.Vector3(...M.ferax)}; x.g.position.set(...M.fera); x.q.position.set(M.queixo[0] - M.fera[0], M.queixo[1] - M.fera[1], M.queixo[2] - M.fera[2]); x.g.add(x.q); g.add(x.g); }
        const x = this.leaoG, j = p.n === 'feraj', o = j ? M.queixo : M.fera; m.position.set(-o[0], -o[1], -o[2]); (j ? x.q : x.g).add(m); if(p.n === 'ferap'){ x.p = m; m.visible = false; } if(p.n === 'ferad'){ x.d = m; m.visible = false; } }
      else if(p.n === 'rede'){ m.material = this.corta(p.m); this.redeDe(M, g).add(m); } // rede de Pedro
      else if(/^mb[de]m?$/.test(p.n)){ // antebraços de Maria: giram no cotovelo e seguem a inclinação do corpo
        if(!this.belem){ this.belem = {b: M.bracos.map(l => { const q = new T.Group(); q.position.set(...l[0]); const V3 = a => new T.Vector3(...a), eixo = (a, n) => new T.Matrix4().makeBasis(new T.Vector3().crossVectors(V3(a), V3(n)), V3(a), V3(n)), qa = new T.Quaternion().setFromRotationMatrix(eixo(l[1], l[2])), qb = new T.Quaternion().setFromRotationMatrix(eixo(l[3], l[4])); q.userData.q = qb.multiply(qa.invert()); return q; }), p: new T.Group(), M}; g.add(this.belem.p); this.belem.p.position.set(...M.panom); }
        const i = p.n[2] === 'd' ? 0 : 1, o = M.bracos[i][0]; m.material = mat(p.m, true); m.position.set(-o[0], -o[1], -o[2]); this.belem.b[i].add(m); }
      else if(/^panomb?$/.test(p.n)){ m.material = mat(p.m, true); m.position.set(...M.panom).negate(); this.belem.p.add(m); } // panos dobrados: vão das mãos para a manjedoura
      else if(p.n === 'palmag' || (p.n === 'bate' && M.palma)){ // antebraço de João Batista, com a água na palma
        m.material = mat(p.m, true); if(!this.braco){ this.braco = new T.Group(); this.braco.position.set(...M.cotovelo); this.braco.userData = {p: new T.Vector3(...M.palma).sub(this.braco.position)}; } m.position.set(-M.cotovelo[0], -M.cotovelo[1], -M.cotovelo[2]); this.braco.add(m); if(p.n === 'palmag'){ this.fio = {a: m}; m.castShadow = false; } }
      else if(p.n === 'bate' || p.n === 'mantob'){ // antebraço de Eliseu e o manto de Elias, que pende do punho; seguem a inclinação do corpo
        m.material = mat(p.m, true); if(!this.braco){ this.braco = new T.Group(); this.braco.position.set(...M.cotovelo); this.braco.userData = {p: new T.Vector3(...M.punho).sub(this.braco.position)}; this.manG = new T.Group(); this.manG.position.set(...M.punho); }
        const o = p.n === 'bate' ? M.cotovelo : M.punho; m.position.set(-o[0], -o[1], -o[2]); (p.n === 'bate' ? this.braco : this.manG).add(m); }
      else if(p.n === 'cescarlate'){ this.corda = new T.Group(); this.corda.position.set(...M.peitoril); m.position.set(-M.peitoril[0], -M.peitoril[1], -M.peitoril[2]); this.corda.add(m); g.add(this.corda); }
      else if(/^vento/.test(p.n)){ // redemoinho de Jó: gira em volta do próprio eixo
        if(!this.vento){ this.vento = new T.Group(); this.vento.position.set(M.vento[0], 0, M.vento[1]); g.add(this.vento); } m.castShadow = m.receiveShadow = false; m.position.set(-M.vento[0], 0, -M.vento[1]); this.vento.add(m); }
      else if(p.n === 'risoc'){ m.visible = false; this.riso = m; corpo.add(m); }
      else if(/^(pomba|pombaol|pombabi|asap|asaD|asaE|ramo)$/.test(p.n)){ // pomba de Noé: tudo num grupo com o meio do corpo na origem
        if(!this.ave){ this.ave = {g: new T.Group(), p: new T.Vector3(...M.pomba), z: new T.Vector3(...M.pombaz)}; this.ave.g.position.copy(this.ave.p); corpo.add(this.ave.g); }
        const asa = new T.Group(); m.position.copy(this.ave.p).negate(); asa.add(m); this.ave[p.n] = asa; asa.visible = !/^asa[DE]$/.test(p.n); this.ave.g.add(asa); }
      else if(/^ora[pmb]$/.test(p.n)){ if(!this.reza){ this.reza = new T.Group(); corpo.add(this.reza); } this.reza.add(m); } // Ana: braços em oração
      else if(/^tem[pmbrtvf]$/.test(p.n)){ if(!this.temG){ this.temG = new T.Group(); this.temG.visible = false; this.temG.position.set(...M.colo); corpo.add(this.temG); } m.position.set(-M.colo[0], -M.colo[1], -M.colo[2]); this.temG.add(m); } // Ana: braços com o menino
      else if(/^asnoc/.test(p.n)){ if(!this.bicho){ this.bicho = new T.Group(); this.bicho.position.set(...M.asno); this.bicho.userData.x = new T.Vector3(...M.asnox); g.add(this.bicho); } m.position.set(-M.asno[0], -M.asno[1], -M.asno[2]); this.bicho.add(m); } // cabeça do jumento de Abigail
      else if(p.n === 'jarroi'){ this.inteiro = m; corpo.add(m); } // cântaro de Gideão: inteiro, ou em pedaços que voam
      else if(/^quebra/.test(p.n)){ if(!this.cacosG){ this.cacosG = new T.Group(); this.cacosG.visible = false; g.add(this.cacosG); } const v = M.quebra[+p.n.slice(6)]; m.position.set(-v[0], -v[1], -v[2]); const e = new T.Group(); e.position.set(...v); e.userData = {v: new T.Vector3(...v), c: new T.Vector3(...M.jarroc)}; e.add(m); this.cacosG.add(e); }
      else if(p.n === 'chama'){ this.chama = new T.Group(); this.chama.position.set(...M.torcha); m.position.set(-M.torcha[0], -M.torcha[1], -M.torcha[2]); this.chama.add(m); this.chama.scale.set(.84, .98, .84); corpo.add(this.chama); this.luzT = new T.PointLight('#ff9a3c', .25, 3.2, 1.6); this.luzT.position.set(M.torcha[0] - .02, M.torcha[1] + .22, M.torcha[2] + .12); g.add(this.luzT); }
      else if(p.n === 'fogo'){ this.fogo = m; g.add(m); this.luzF = new T.PointLight('#ff8a30', .55, 1.6, 1.8); this.luzF.position.set(M.fogo[0], M.fogo[1] + .05, M.fogo[2] + .06); this.fogoY = M.fogo[1]; g.add(this.luzF); }
      else (chao ? g : corpo).add(m); }
    if(this.pavG) this.penas(0, 0, 0); if(this.redeG) this.rede(0, 0, true);
    this.cesto = M.cesto || null; this.cesto0 = M.pes ? M.pes[2] : 0; this.pulso = 0;
    const z = new T.Vector3(...M.frente), y = new T.Vector3(...M.cima), x = new T.Vector3().crossVectors(y, z), tx = texOlho(M.iris), mo = new T.MeshPhysicalMaterial({map: tx, roughness: .12, clearcoat: 1, clearcoatRoughness: .03, envMapIntensity: .8});
    let rosto = corpo; if(M.curva){ this.cab = new T.Group(); this.cab.position.set(0, M.curva[0], M.curva[2]); rosto = new T.Group(); rosto.position.copy(this.cab.position).negate(); this.cab.add(rosto); corpo.add(this.cab); if(this.manG) rosto.add(this.braco, this.manG); else if(this.fio) rosto.add(this.braco); if(this.belem) rosto.add(...this.belem.b); }
    M.olhos.forEach((c, i) => { const d = z.clone().addScaledVector(x, M.olhar[0] + (i ? -.05 : .05)).addScaledVector(y, M.olhar[1]).normalize(), u = y.clone().addScaledVector(d, -y.dot(d)).normalize(), w = new T.Vector3().crossVectors(u, d);
      const e = new T.Mesh(new T.SphereGeometry(M.r, 48, 32), mo); e.quaternion.setFromRotationMatrix(new T.Matrix4().makeBasis(w, d, new T.Vector3().crossVectors(w, d))); e.position.set(...c); e.receiveShadow = true; rosto.add(e);
      for(const [a, b, r] of [[-.30, .34, .0105], [.26, -.24, .0048]]){ const n = d.clone().addScaledVector(w, a * .9).addScaledVector(u, b).normalize(), l = new T.Mesh(new T.CircleGeometry(r, 20), new T.MeshBasicMaterial({color: '#fff', transparent: true, opacity: r > .008 ? .95 : .6, toneMapped: false})); l.position.set(...c).addScaledVector(n, M.r + .0012); l.lookAt(l.position.clone().add(n)); rosto.add(l); } });
    // clarão do rosto
    const cv = document.createElement('canvas'); cv.width = cv.height = 256; const q = cv.getContext('2d'), gr = q.createRadialGradient(128, 128, 0, 128, 128, 128); gr.addColorStop(0, 'rgba(255,226,160,.95)'); gr.addColorStop(.35, 'rgba(255,200,110,.45)'); gr.addColorStop(1, 'rgba(255,180,80,0)'); q.fillStyle = gr; q.fillRect(0, 0, 256, 256);
    this.halo = new T.Sprite(new T.SpriteMaterial({map: new T.CanvasTexture(cv), transparent: true, opacity: 0, depthWrite: false})); this.halo.scale.setScalar(1.7); this.halo.position.copy(cabeca.value).addScaledVector(z, -.22); g.add(this.halo);
    if(this.temG){ // clarão da resposta de Ana, com pontos de luz que sobem
      const tx2 = this.halo.material.map, cl = this.clarao = new T.Group(), mk = o => { const s = new T.Sprite(new T.SpriteMaterial({map: tx2, transparent: true, opacity: 0, depthWrite: false, depthTest: false, blending: o ? T.NormalBlending : T.AdditiveBlending, toneMapped: false})); cl.add(s); return s; }; cl.position.set(...M.colo); cl.position.z += .06; cl.visible = false; mk(1); mk(1); for(let i = 0; i < 16; i++) mk(0).material.depthTest = true; g.add(cl); }
    if(M.anel){ // brilho em cruz do anel
      const e = document.createElement('canvas'); e.width = e.height = 256; const x2 = e.getContext('2d'); for(const [w, h] of [[256, 22], [22, 256], [110, 110]]){ const r = x2.createRadialGradient(0, 0, 0, 0, 0, 1); r.addColorStop(0, 'rgba(255,255,255,1)'); r.addColorStop(.18, 'rgba(255,236,170,.98)'); r.addColorStop(.45, 'rgba(255,190,40,.75)'); r.addColorStop(1, 'rgba(255,170,20,0)'); x2.save(); x2.translate(128, 128); x2.scale(w / 2, h / 2); x2.fillStyle = r; x2.beginPath(); x2.arc(0, 0, 1, 0, 7); x2.fill(); x2.restore(); }
      this.estrela = new T.Sprite(new T.SpriteMaterial({map: new T.CanvasTexture(e), transparent: true, depthWrite: false, depthTest: false, toneMapped: false})); this.estrela.visible = false; g.add(this.estrela); }
    this.s.add(g); brilho.value = 0; this.alvoB = 0; this.gira = 0; this.pisca = performance.now() / 1000 + 1.6; this.az0 = cfg.az || 0; this.volta = 0; this.entra = 1; this.mexeu = false; this.fim = null;
    this.meio = new T.Vector3(cfg.x || 0, cfg.y || 1.03, cfg.z || 0); this.rosto = cabeca.value.clone().addScaledVector(new T.Vector3(...M.frente), -.17); this.rosto.y -= .03; this.o.target.copy(this.meio); this.camPara(this.az0 - .75, 1.42, this.dist * 1.04); this.r.shadowMap.needsUpdate = true; this.pede();
  }
  camPara(az, pol, d){ this.cam.position.set(Math.sin(az) * Math.sin(pol), Math.cos(pol), Math.cos(az) * Math.sin(pol)).multiplyScalar(d).add(this.o.target); this.o.update(); }
  passo(t){
    const dt = Math.min(.1, t - (this.tu || t)); this.tu = t; const quieto = matchMedia('(prefers-reduced-motion:reduce)').matches; if(!this.g) return; let sombra = false;
    if(this.entra > 0){ this.entra = quieto ? 0 : Math.max(0, this.entra - dt / 1.3); const e = this.entra ** 3; this.camPara(this.az0 - .75 * e, 1.42, this.dist * (1 + .04 * e)); }
    if(this.volta > 0){ this.volta = Math.max(0, this.volta - dt / 3.2); const u = 1 - this.volta, e = u * u * (3 - 2 * u); this.camPara(this.va + e * Math.PI * 2, this.vp, this.vd); }
    this.o.update();
    { const d = this.cam.position.distanceTo(this.o.target), q = T.MathUtils.smoothstep(d, this.dist * .45, this.dist * .95), a = this.rosto.clone().lerp(this.meio, this.fw ? 1 : q).lerp(this.foco, this.fw).sub(this.o.target); if(a.lengthSq() > 1e-8){ this.o.target.add(a); this.cam.position.add(a); this.pede(); } this.el.parentNode.classList.toggle('perto', q < .6); }
    if(this.gira > 0 && this.funda){ this.gira = Math.max(0, this.gira - dt); const v = Math.min(1, this.gira / .9) * 9.5; this.funda.rotation.y -= v * dt; if(!this.gira){ const q = Math.PI * 2; this.fim = ((this.funda.rotation.y % q) + q) % q; } sombra = true; }
    if(this.fim){ this.fim *= Math.pow(.02, dt); if(this.fim < .01) this.fim = 0; this.funda.rotation.y = this.fim; sombra = true; }
    if(this.voo > 0 && this.ave){ this.voo = Math.max(0, this.voo - dt / 7.5); this.voa(1 - this.voo, t); sombra = true; }
    if(this.serve > 0 && this.jarro){ this.serve = Math.max(0, this.serve - dt / 5.2); const u = 1 - this.serve, S = T.MathUtils.smoothstep, v = S(u, .02, .24) * (1 - S(u, .78, .97)), q = this.jorro; this.jarro.rotation.x = 1.86 * v; this.jarro.position.y = this.jarro.userData.y ??= this.jarro.position.y;
      q.visible = u > .20 && u < .80; if(q.visible){ const cai = S(u, .20, .27), fim = S(u, .74, .80); q.scale.set(1 + .06 * Math.sin(t * 23), Math.max(.001, cai - fim), 1 + .06 * Math.cos(t * 19)); q.position.y = q.userData.y ??= q.position.y; q.position.y = q.userData.y - fim * 1.1; q.rotation.y = 0; } sombra = true; }
    if(this.mostraA > 0 && this.braco){ // o braço se ergue, a câmera chega perto e o anel brilha
      this.mostraA = Math.max(0, this.mostraA - dt / 5); const u = 1 - this.mostraA, S = T.MathUtils.smoothstep, v = S(u, .02, .26) * (1 - S(u, .80, .99)), z = S(u, .08, .36) * (1 - S(u, .76, .98)), b = this.braco, d = b.userData; b.quaternion.setFromAxisAngle(d.eixo, .42 * v);
      const ring = d.anel.clone().applyQuaternion(b.quaternion).add(b.position); this.foco.copy(ring).lerp(this.rosto, .40); const c = this.cam.position.clone().sub(this.o.target); if(!this.vista0){ const l = c.length(); this.vista0 = {l, a: Math.atan2(c.x, c.z), p: Math.acos(c.y / l)}; } this.fw = quieto ? 0 : z;
      if(!quieto){ const w = this.vista0, da = Math.atan2(Math.sin(-.16 - w.a), Math.cos(-.16 - w.a)), a = w.a + da * z, po = w.p + (1.45 - w.p) * z; this.cam.position.copy(this.o.target).add(c.set(Math.sin(a) * Math.sin(po), Math.cos(po), Math.cos(a) * Math.sin(po)).multiplyScalar(w.l + (this.dist * .42 - w.l) * z)); }
      this.estrela.position.copy(ring).addScaledVector(this.cam.position.clone().sub(ring).normalize(), .035); const br = S(u, .34, .44) * (1 - S(u, .66, .76)); this.estrela.visible = br > .01; this.estrela.material.opacity = br * (.75 + .25 * Math.sin(t * 7)); this.estrela.material.rotation = .35 * Math.sin(t * 1.3); this.estrela.scale.setScalar(.12 + .30 * br * (.85 + .15 * Math.sin(t * 5))); if(!this.mostraA){ this.vista0 = null; this.fw = 0; this.estrela.visible = false; } sombra = true; }
    if(this.danca > 0 && this.pand){ // Miriã balança, dá uma volta e toca o pandeiro
      this.danca = Math.max(0, this.danca - dt / 4.6); const u = 1 - this.danca, S = T.MathUtils.smoothstep, f = S(u, 0, .08) * (1 - S(u, .90, 1)), w = t * 8.4, gi = quieto ? 0 : S(u, .34, .72); this.corpo.rotation.set(0, gi * Math.PI * 2 + .16 * f * Math.sin(w / 2) * (1 - S(u, .28, .36) + S(u, .70, .78)), .045 * f * Math.sin(w / 2)); this.corpo.position.y = .030 * f * Math.abs(Math.sin(w / 2));
      this.pand.quaternion.setFromAxisAngle(this.pand.userData.z, .20 * f * Math.sin(t * 27)); this.pand.position.y = this.pand.userData.y ??= this.pand.position.y; if(!this.danca){ this.corpo.rotation.set(0, 0, 0); this.corpo.position.y = 0; this.pand.quaternion.identity(); } sombra = true; }
    if(this.solta > 0 && this.corda){ // o cordão sobe, e desce de novo pela janela
      this.solta = Math.max(0, this.solta - dt / 3.4); const x = (1 - this.solta) * 3.4, S = T.MathUtils.smoothstep; let k = 1; if(x < .55) k = 1 - .95 * S(x, 0, .5); else if(x < .85) k = .05; else { const y = x - .85; k = y < .42 ? .05 + .95 * (y / .42) ** 2 : 1 + .10 * Math.exp(-3.2 * (y - .42)) * Math.sin((y - .42) * 15); }
      const a = x > .85 ? .13 * Math.exp(-1.5 * (x - .85)) * Math.sin((x - .85) * 6.5) : 0; this.corda.scale.y = this.solta ? k : 1; this.corda.rotation.z = this.solta ? a : 0; sombra = true; }
    if(this.cai > 0 && this.reps.tijolo){ this.cai = Math.max(0, this.cai - dt); this.muro(6.2 - this.cai); sombra = true; }
    if(this.chama){ // Gideão: cai a noite, o cântaro quebra e a tocha aparece (Jz 7:19-20); depois tudo volta
      let a = 0; const S = T.MathUtils.smoothstep; if(this.quebra > 0){ this.quebra = Math.max(0, this.quebra - dt); const x = this.quebra ? 8.2 - this.quebra : 0; a = this.parte(x); if(this.quebra && x < 6.6) this.noiteA = 1; else if(this.noiteA) this.noiteA = 0; sombra = true; }
      const f = quieto ? 1 : 1 + .06 * Math.sin(t * 9) + .04 * Math.sin(t * 15.3); this.chama.scale.set(.84 + .42 * a, (.98 + .30 * a) * f, .84 + .42 * a); this.chama.rotation.z = quieto ? 0 : .03 * Math.sin(t * 6.1); this.luzT.intensity = (.22 + 2.6 * a) * (quieto ? 1 : 1 + .10 * Math.sin(t * 11) + .07 * Math.sin(t * 17)); this.pede(); }
    if(this.ergueA > 0 && this.braco){ // Débora levanta a mão: "Levanta-te" (Jz 4:14)
      this.ergueA = Math.max(0, this.ergueA - dt / 4.4); const u = 1 - this.ergueA, S = T.MathUtils.smoothstep, v = S(u, .02, .16) * (1 - S(u, .84, .99)); this.braco.quaternion.setFromAxisAngle(this.braco.userData.eixo, .12 * v + .27 * v * Math.sin(Math.max(0, u - .16) * 21)); this.corpo.rotation.x = .030 * v; if(!this.ergueA){ this.braco.quaternion.identity(); this.corpo.rotation.x = 0; } sombra = true; }
    if(this.resposta > 0 && this.temG){ // Ana: a luz cobre as mãos juntas e, quando passa, o menino está nos braços (1Sm 1:20 e 1:27); depois ela volta a orar
      this.resposta = Math.max(0, this.resposta - dt); const x = this.resposta ? 9.6 - this.resposta : 0, S = T.MathUtils.smoothstep, k = Math.max(S(x, .15, 1.05) * (1 - S(x, 1.25, 2.5)), S(x, 7.6, 8.4) * (1 - S(x, 8.55, 9.5))), com = x > 1.12 && x < 8.46, f = S(x, 1.6, 2.6) * (1 - S(x, 7.2, 7.9)); this.temG.visible = com; this.reza.visible = !com;
      this.temG.rotation.z = quieto ? 0 : .055 * f * Math.sin(t * 2.1); this.temG.position.y = this.temG.userData.y ??= this.temG.position.y; this.corpo.rotation.z = quieto ? 0 : .022 * f * Math.sin(t * 2.1);
      this.clarao.visible = this.resposta > 0 && x > .1; this.clarao.children.forEach((s, i) => { if(i < 2){ s.scale.setScalar((i ? .75 : 1.25) * (.55 + .55 * k)); s.material.opacity = Math.min(1, (i ? 1.5 : 1.1) * k); return; } const u = (i * .137 + x * .30) % 1, a = i * 2.4, v = S(x, .2, 1) * (1 - S(x, 8.6, 9.4)); s.position.set(Math.sin(a) * (.34 + .24 * u), -.35 + 1.15 * u, -.30 + .10 * Math.cos(a)); s.scale.setScalar(.055 + .05 * Math.sin(i * 1.7) ** 2); s.material.opacity = .9 * v * Math.sin(Math.PI * u); }); if(!this.resposta) this.corpo.rotation.z = 0; sombra = true; }
    if(this.chamado > 0 && this.cama){ // Samuel dorme, é chamado três vezes (a lâmpada clareia) e se levanta (1Sm 3:3-10)
      this.chamado = Math.max(0, this.chamado - dt); const x = this.chamado ? 12.4 - this.chamado : 0, S = T.MathUtils.smoothstep, L = S(x, 1.0, 2.3) * (1 - S(x, 7.3, 8.5)), pl = [3.6, 5.1, 6.6].reduce((s, c) => s + Math.exp(-(((x - c) / .34) ** 2)), 0), c = this.cama, z0 = this.cesto0;
      this.noiteA = this.chamado && x < 10.6 ? 1 : 0; this.corpo.rotation.set(0, 0, -Math.PI / 2 * L); this.corpo.position.set(c[0] * L, c[1] * L + .16 * Math.sin(Math.PI * L) + .006 * L * Math.sin(t * 2), (c[2] - z0) * L); this.corpo.rotation.y = L > .98 ? .05 * pl * Math.sin(t * 16) : 0; this.dorme = L > .55 && x < 6.55 && pl < .45; this.pulso = pl + .35 * S(x, 6.6, 7.2) * (1 - S(x, 10.2, 11)); if(!this.chamado){ this.corpo.position.set(0, 0, 0); this.corpo.rotation.set(0, 0, 0); this.dorme = false; this.pulso = 0; } sombra = true; }
    if(this.cab && this.bicho){ // Abigail se inclina e oferece a comida (1Sm 25:23); o jumento abaixa a cabeça
      const S = T.MathUtils.smoothstep; let v = 0, a = 0; if(this.inclina > 0){ this.inclina = Math.max(0, this.inclina - dt / 5.6); const u = 1 - this.inclina; v = this.inclina ? S(u, .02, .30) * (1 - S(u, .74, .98)) : 0; a = this.inclina ? S(u, .16, .42) * (1 - S(u, .80, 1)) : 0; sombra = true; }
      curva.value.x = .50 * v; this.cab.rotation.x = .50 * v; this.bicho.quaternion.setFromAxisAngle(this.bicho.userData.x, (quieto ? 0 : .025 * Math.sin(t * 1.3)) + .55 * a + (quieto ? 0 : .05 * a * Math.sin(t * 5))); }
    if(this.pavG && this.leque > 0){ // Salomão fala das aves (1Rs 4:33), e o pavão se vira e abre a cauda
      this.leque = Math.max(0, this.leque - dt); const x = this.leque ? 8 - this.leque : 0, S = T.MathUtils.smoothstep, v = S(x, .1, 1) * (1 - S(x, 6.6, 7.9)), k = x < 6 ? S(x, .7, 2.0) + .05 * Math.sin(Math.min(1, Math.max(0, x - 1.9)) * Math.PI) : 1 - S(x, 6, 7); this.penas(k, t, S(x, .3, 1.2) * (1 - S(x, 6.7, 7.8)));
      this.braco.quaternion.setFromAxisAngle(this.braco.userData.eixo, .46 * v + (quieto ? 0 : .03 * v * Math.sin(t * 2.2))); if(!this.leque) this.braco.quaternion.identity(); sombra = true; }
    if(this.alt && this.fogoA > 0){ this.fogoA = Math.max(0, this.fogoA - dt); this.carmelo(this.fogoA ? 10.6 - this.fogoA : 0, t, quieto); sombra = true; }
    if(this.rio && this.fere > 0){ this.fere = Math.max(0, this.fere - dt); this.jordao(this.fere ? 9.4 - this.fere : 0, t, quieto); sombra = true; }
    if(this.px){ if(this.engole > 0){ this.engole = Math.max(0, this.engole - dt); this.tresDias(this.engole ? 11 - this.engole : 0, t, quieto); sombra = true; } else if(!quieto){ this.px.g.position.y = this.px.l[1] + .010 * Math.sin(t * 1.3); this.px.c.rotation.z = .07 * Math.sin(t * 1.1); this.pede(); } }
    if(this.leaoG && this.livra > 0){ this.livra = Math.max(0, this.livra - dt); this.cova(this.livra ? 9.4 - this.livra : 0, t, quieto); sombra = true; }
    if(this.fio && this.derrama > 0){ this.derrama = Math.max(0, this.derrama - dt); this.batismo(this.derrama ? 7 - this.derrama : 0, t, quieto); sombra = true; }
    if(this.redeG){ if(this.puxa > 0){ this.puxa = Math.max(0, this.puxa - dt); sombra = true; } if(this.puxa > 0 || !quieto || sombra) this.rede(this.puxa ? 10.4 - this.puxa : 0, t, quieto); }
    if(this.ventre0 && this.salta > 0){ this.salta = Math.max(0, this.salta - dt); this.alegria(this.salta ? 7 - this.salta : 0, t, quieto); sombra = true; }
    if(this.belem && this.prepara > 0){ this.prepara = Math.max(0, this.prepara - dt); this.belemN(this.prepara ? 12.6 - this.prepara : 0, t, quieto); sombra = true; }
    if(this.palmas && !quieto){ const f = .012 + .045 * T.MathUtils.smoothstep(this.ergueA, 0, .25) * T.MathUtils.smoothstep(1 - this.ergueA, 0, .15); this.palmas.rotation.set(f * Math.sin(t * 1.9), .5 * f * Math.sin(t * 1.1), f * Math.sin(t * 1.5 + 1)); this.pede(); }
    if(this.reps.espiga){ if(this.colhe > 0){ this.colhe = Math.max(0, this.colhe - dt); const x = this.colhe ? 7 - this.colhe : 0; this.junta(x); this.corpo.rotation.x = .055 * T.MathUtils.smoothstep(x, .1, 1) * (1 - T.MathUtils.smoothstep(x, 4.8, 5.8)); sombra = true; } if(!quieto) this.campo(t); }
    if(this.vento && !quieto){ this.sopra = Math.max(0, this.sopra - dt); this.vv += ((this.sopra > 0 ? 6.5 : .55) - this.vv) * Math.min(1, dt * 1.6); this.vento.rotation.y -= this.vv * dt; const f = Math.min(1, Math.max(0, (this.vv - .55) / 6)); this.vento.scale.set(1 + .14 * f, 1 + .03 * f, 1 + .14 * f); this.corpo.rotation.z = -.010 * f * (1 + .5 * Math.sin(t * 9)); }
    if(this.ri > 0){ this.ri = Math.max(0, this.ri - dt); const f = T.MathUtils.smoothstep(this.ri, 0, .5) * T.MathUtils.smoothstep(2.8 - this.ri, 0, .25), b = Math.abs(Math.sin(t * 11)); this.corpo.rotation.set(-.030 * f + .010 * f * b, 0, .012 * f * Math.sin(t * 5.5)); this.corpo.position.y = .010 * f * b; if(!this.ri){ this.corpo.rotation.set(0, 0, 0); this.corpo.position.y = 0; } sombra = true; }
    if(Math.abs(this.noiteV - this.noiteA) > .003){ this.noite(this.noiteV + (this.noiteA - this.noiteV) * Math.min(1, dt * 2.2)); this.pede(); }
    if(Math.abs(brilho.value - this.alvoB) > .002){ brilho.value += (this.alvoB - brilho.value) * Math.min(1, dt * 3); this.halo.material.opacity = brilho.value * 2.4; this.pede(); }
    if(!quieto){ this.corpo.scale.y = this.esc * (1 + .0022 * Math.sin(t * 1.7)); this.pede(); const p = this.dorme || t > this.pisca && t < this.pisca + .13; const ri = this.ri > .15 && this.ri < 2.7; for(const m of this.piscas) m.visible = this.riso && ri ? /pisca$/.test(m.name) : p; if(this.riso) this.riso.visible = ri; if(t > this.pisca + .13) this.pisca = t + 2.2 + Math.random() * 3.4;
      if(this.fogo){ const f = 1 + .05 * Math.sin(t * 9) + .035 * Math.sin(t * 15.3); const pu = this.pulso || 0, fy = f * (1 + .6 * pu); this.fogo.scale.set(1, fy, 1); this.fogo.position.y = this.cama || this.belem ? -(fy - 1) * this.fogoY : 0; this.fogo.position.x = .004 * Math.sin(t * 7); this.luzF.intensity = 2.6 * pu + .5 + .16 * Math.sin(t * 11) + .1 * Math.sin(t * 17); } }
    const az = Math.atan2(this.cam.position.x - this.o.target.x, this.cam.position.z - this.o.target.z); if(this.azL === undefined || Math.abs(az - this.azL) > .02 || sombra){ this.azL = az; const p = (l, a, y, r) => { l.position.set(Math.sin(az + a) * r, y, Math.cos(az + a) * r); l.target.position.set(0, .95, 0); }; p(this.k, .62, 4.0, 3.2); p(this.b, 3.5, 3.0, 3.2); this.r.shadowMap.needsUpdate = true; this.pede(); }
    if(this.ceu && this.ceu.visible){ this.ceu.rotation.y = az; if(!quieto){ this.ceuM.forEach((m, i) => m.opacity = this.noiteV * (.78 + .22 * Math.sin(t * (1.3 + i * .7) + i * 2))); this.pede(); } }
    if(this.sujo){ this.sujo = false; this.r.render(this.s, this.cam); }
  }
  /* pavão de Salomão: a peça pena se repete em três fileiras; k é quanto a cauda está aberta e giro quanto a ave se virou para a frente */
  pavaoDe(M, g){ if(!this.pavG){ const q = this.pavG = new T.Group(), l = M.pavao; q.position.set(l[0], l[1], l[2]); q.userData = {a: l[3], b: l[4], r: M.penas}; q.rotation.y = l[3]; g.add(q); } return this.pavG; }
  penas(k, t, giro){
    const g = this.pavG, u = g.userData, a = this.obj ??= new T.Object3D(), F = [[13, .98, 1.62], [12, .80, 1.46], [9, .60, 1.28]]; g.rotation.y = u.a + (u.b - u.a) * giro; a.rotation.order = 'XYZ'; let i = 0;
    const L = ['pena', 'penaa', 'penab', 'penac'].map(n => this.reps[n]); F.forEach(([n, e, ab], f) => { for(let j = 0; j < n; j++, i++){ const s = n > 1 ? 2 * j / (n - 1) - 1 : 0, tr = k > .9 ? .012 * Math.sin(t * 34 + i * 2.1) : 0; a.position.set(.016 * s * (1 - k), u.r[1] + .004 * f, u.r[2] + .010 * f * k); a.rotation.set(-1.74 + 1.50 * k + .055 * f * (1 - k) - .05 * f * k + .05 * s * s * (1 - k), 0, -s * (.085 + (ab - .085) * k) + tr); a.scale.setScalar(e); a.updateMatrix(); for(const q of L) q.setMatrixAt(i, a.matrix); } });
    for(const q of L) q.instanceMatrix.needsUpdate = true; a.scale.setScalar(1); this.pede();
  }
  /* Elias: o fogo desce e consome a lenha, as pedras e a água do sulco (1Rs 18:38); depois tudo volta. x em segundos, de 0 a 10,6 */
  carmelo(x, t, quieto){
    const S = T.MathUtils.smoothstep, A = this.alt, o = A.o, L = this.reps.pedraa.userData.L, q = this.reps.pedraa, a = this.obj ??= new T.Object3D(); a.rotation.order = 'XYZ';
    if(!A.luz){ A.luz = new T.PointLight('#ff8a30', 0, 3.6, 1.5); this.g.add(A.luz); const mk = (map, b) => { const s = new T.Sprite(new T.SpriteMaterial({map, transparent: true, opacity: 0, depthWrite: false, toneMapped: false, blending: b ? T.AdditiveBlending : T.NormalBlending})); this.g.add(s); return s; }; A.cl = [mk(this.halo.material.map, 0), mk(this.halo.material.map, 1)];
      const cv = document.createElement('canvas'); cv.width = cv.height = 64; const c = cv.getContext('2d'), gr = c.createRadialGradient(32, 32, 0, 32, 32, 32); gr.addColorStop(0, 'rgba(255,255,255,.75)'); gr.addColorStop(.5, 'rgba(250,250,250,.32)'); gr.addColorStop(1, 'rgba(245,245,245,0)'); c.fillStyle = gr; c.fillRect(0, 0, 64, 64); const tv = new T.CanvasTexture(cv); A.vapor = Array.from({length: 14}, () => mk(tv, 0)); A.fagulha = Array.from({length: 16}, () => mk(this.halo.material.map, 0)); }
    const cai = S(x, .30, .55), some = S(x, 1.7, 2.3), f = S(x, .52, .85) * (1 - S(x, 5.0, 5.9)), pu = Math.exp(-(((x - .72) / .30) ** 2)), trem = quieto ? 1 : 1 + .07 * Math.sin(t * 13) + .05 * Math.sin(t * 21.7), chao = S(x, 2.2, 4.4);
    A.coluna.visible = cai > .01 && some < .99; A.coluna.scale.set((1 - some) * (1 + .5 * pu) * trem, Math.max(.01, 1.19 * cai), (1 - some) * (1 + .5 * pu) * trem); A.coluna.rotation.y = t * 3.2;
    A.labar.visible = f > .01; A.labar.position.y = .27 * (1 - chao) + .02; A.labar.scale.set(f * (1.05 + .35 * pu), f * (1 + .45 * pu) * trem, f * (1.05 + .35 * pu)); A.labar.rotation.y = quieto ? 0 : .5 * Math.sin(t * 2.1);
    A.lenha.visible = x < 2.1 || x > 9.1; A.lenha.scale.y = x < 5 ? 1 - .75 * S(x, 1.2, 2.1) : S(x, 9.1, 9.6); A.lenha.position.y = x < 5 ? .24 * .75 * S(x, 1.2, 2.1) : 0;
    L.forEach((l, i) => { const k = 11 - i, u = x < 6 ? 1 - S(x, 2.2 + .17 * k, 2.65 + .17 * k) : S(x, 7.1 + .15 * i, 7.45 + .15 * i), p = x > 6 ? .10 * Math.sin(Math.PI * u) : 0; a.position.set(l[0], l[1] + p - .03 * (1 - u), l[2]); a.rotation.set(0, l[3], 0); a.scale.set(l[4] * u + 1e-4, l[5] * u + 1e-4, l[6] * u + 1e-4); a.updateMatrix(); q.setMatrixAt(i, a.matrix); }); q.instanceMatrix.needsUpdate = true;
    const w = x < 6 ? 1 - S(x, 3.6, 5.0) : S(x, 8.6, 9.8); A.rego.visible = w > .02; A.rego.position.y = -.034 * (1 - w); A.rego.scale.y = .1 + .9 * w;
    A.luz.position.set(o.x, .42 - .2 * chao, o.z + .1); A.luz.intensity = (3.4 * f + 5 * pu) * trem; A.cl.forEach((s, i) => { s.position.set(o.x, .30 - .2 * chao + .1 * i, o.z + .02); s.scale.setScalar((i ? .9 : 1.5) * (1 + .5 * pu)); s.material.opacity = (i ? .30 : .55) * f + .5 * pu * (i ? 1 : .6); });
    A.vapor.forEach((s, i) => { const u = (x - 3.5 - i * .09) / 1.9, an = i * 2.4; s.visible = u > 0 && u < 1; if(s.visible){ s.position.set(o.x + .25 * Math.cos(an), .03 + .55 * u, o.z + .25 * Math.sin(an)); s.scale.setScalar(.10 + .26 * u); s.material.opacity = .8 * Math.sin(Math.PI * u); } });
    A.fagulha.forEach((s, i) => { const u = (x * .75 + i * .173) % 1, an = i * 2.4 + u * 2; s.visible = f > .05; s.position.set(o.x + Math.cos(an) * (.05 + .16 * u), .30 * (1 - chao) + .85 * u, o.z + Math.sin(an) * (.05 + .16 * u)); s.scale.setScalar(.05); s.material.opacity = f * Math.sin(Math.PI * u); });
    this.corpo.rotation.x = -.045 * pu - .02 * f; if(!x){ this.corpo.rotation.x = 0; for(const s of [...A.cl, ...A.vapor, ...A.fagulha]) s.visible = false; A.luz.intensity = 0; } else for(const s of A.cl) s.visible = true;
  }
  /* Eliseu fere as águas com o manto de Elias, e elas se abrem (2Rs 2:14). x em segundos, de 0 a 9,4 */
  jordao(x, t, quieto){
    const S = T.MathUtils.smoothstep, X = new T.Vector3(1, 0, 0), sobe = S(x, .05, .75), bate = S(x, .80, 1.08), volta = S(x, 1.9, 3.0), b = .54 * (S(x, .70, 1.10) - S(x, 2.0, 3.1)) - .05 * sobe * (1 - bate), e = -.95 * sobe * (1 - bate) + .40 * bate * (1 - volta);
    curva.value.x = b; this.cab.rotation.x = b; this.braco.quaternion.setFromAxisAngle(X, e); const p = this.braco.userData.p.clone().applyQuaternion(this.braco.quaternion).add(this.braco.position); this.manG.position.copy(p);
    const pe = x > 1.9 ? .16 * Math.exp(-1.1 * (x - 1.9)) * Math.sin((x - 1.9) * 5) : 0; this.manG.rotation.x = -b + 1.15 * sobe * (1 - S(x, .74, .98)) - .42 * S(x, .86, 1.10) * (1 - S(x, 1.9, 2.7)) + pe;
    const k = S(x, 1.15, 2.6) * (1 - S(x, 7.4, 9.1)); if(k !== this.rio.k){ this.rio.k = k; this.abre(k, t); }
    if(!this.gotas){ const cv = document.createElement('canvas'); cv.width = cv.height = 32; const c = cv.getContext('2d'), gr = c.createRadialGradient(16, 16, 0, 16, 16, 16); gr.addColorStop(0, 'rgba(255,255,255,1)'); gr.addColorStop(.55, 'rgba(214,242,250,.9)'); gr.addColorStop(1, 'rgba(190,230,245,0)'); c.fillStyle = gr; c.fillRect(0, 0, 32, 32); const tx = new T.CanvasTexture(cv); this.gotas = Array.from({length: 26}, () => new T.Sprite(new T.SpriteMaterial({map: tx, transparent: true, depthWrite: false, toneMapped: false}))); }
    if(this.gotas[0].parent !== this.g) this.gotas.forEach(s => this.g.add(s)); const h = n => { const s = Math.sin(n * 78.233) * 43758.5453; return s - Math.floor(s); };
    this.gotas.forEach((s, i) => { const y = x - 1.02 - .10 * h(i), an = i * 2.4, v = .25 + .45 * h(i + 3); s.visible = y > 0 && y < .9; if(!s.visible) return; s.position.set(-.36 + Math.cos(an) * v * y, .01 + (1.5 + 1.1 * h(i + 9)) * y - 2.9 * y * y, .50 + Math.sin(an) * v * y); s.visible = s.position.y > -.03; s.scale.setScalar(.020 + .030 * h(i + 5)); s.material.opacity = 1 - S(y, .6, .9); });
    if(!x){ this.braco.quaternion.identity(); this.manG.rotation.x = 0; this.manG.position.copy(this.braco.userData.p).add(this.braco.position); curva.value.x = 0; this.cab.rotation.x = 0; this.gotas.forEach(s => s.visible = false); }
  }
  /* k de 0 a 1: cada metade da água se aperta contra a borda e sobe */
  abre(k, t){
    const [cz, R, yb] = this.rio.M; for(const h of this.rio.l){ const P = h.g.attributes.position, C = h.g.attributes.color, a = P.array, c = C.array;
      for(let i = 0; i < a.length; i += 3){ const x = h.s * h.p[i], y = h.p[i + 1], z = h.p[i + 2], E = Math.sqrt(Math.max(1e-4, R * R - (z - cz) ** 2)), v = (y - yb) / .13, g0 = .185 * k, fora = k > 0 && E < g0 + .03, xm = fora ? g0 + .03 * Math.min(1, Math.max(0, x / E)) : g0 + x * (E - g0) / E, q = Math.exp(-((Math.max(0, xm - g0) / .20) ** 2)), en = Math.min(1, Math.max(0, (z - .25) / .20)); // fora: a fileira caberia no caminho aberto, então vai para a borda da base, ao lado dele
        const al = 1 + k * (.20 + 1.9 * q * (.45 + .55 * en * en * (3 - 2 * en)) * (1 - .22 * Math.min(1, Math.max(0, (z - .74) / .25)))) * (.93 + .07 * Math.sin(z * 17 + h.s * 2)), g = xm + k * q * (fora ? 0 : 1) * Math.min(1, (E - g0) / .2) * (.045 * v * al - .02);
        a[i] = h.s * g; a[i + 1] = yb + (y - yb) * al; a[i + 2] = fora ? Math.min(z, cz + Math.sqrt(R * R - g * g)) : z; const f = .62 * k * q * Math.min(1, Math.max(0, (v - .74) * 4)) * (.62 + .38 * Math.sin(z * 41 + x * 30)); for(let j = 0; j < 3; j++) c[i + j] = h.c[i + j] + (.86 - h.c[i + j]) * f; }
      P.needsUpdate = C.needsUpdate = true; h.n ??= h.g.attributes.normal.array.slice(); if(k) h.g.computeVertexNormals(); else { h.g.attributes.normal.array.set(h.n); h.g.attributes.normal.needsUpdate = true; } }
  }
  /* gotas de água: nasce em P no segundo y0 (tempo desde o respingo); alto e larg dizem o tamanho */
  respinga(y0, P, alto = 1, larg = 1){
    if(!this.gotas){ const cv = document.createElement('canvas'); cv.width = cv.height = 32; const c = cv.getContext('2d'), gr = c.createRadialGradient(16, 16, 0, 16, 16, 16); gr.addColorStop(0, 'rgba(255,255,255,1)'); gr.addColorStop(.55, 'rgba(214,242,250,.9)'); gr.addColorStop(1, 'rgba(190,230,245,0)'); c.fillStyle = gr; c.fillRect(0, 0, 32, 32); const tx = new T.CanvasTexture(cv); this.gotas = Array.from({length: 26}, () => new T.Sprite(new T.SpriteMaterial({map: tx, transparent: true, depthWrite: false, toneMapped: false}))); }
    if(this.gotas[0].parent !== this.g) this.gotas.forEach(s => this.g.add(s)); const h = n => { const s = Math.sin(n * 78.233) * 43758.5453; return s - Math.floor(s); };
    this.gotas.forEach((s, i) => { const y = y0 - .10 * h(i), an = i * 2.4, v = (.25 + .45 * h(i + 3)) * larg; s.visible = y > 0 && y < .9; if(!s.visible) return; s.position.set(P[0] + Math.cos(an) * v * y, P[1] + (1.5 + 1.1 * h(i + 9)) * alto * y - 2.9 * y * y, P[2] + Math.sin(an) * v * y); s.visible = s.position.y > P[1] - .04; s.scale.setScalar((.020 + .030 * h(i + 5)) * (.7 + .3 * alto)); s.material.opacity = 1 - T.MathUtils.smoothstep(y, .6, .9); });
  }
  /* Jonas: o peixe o traga, passam três dias e três noites (Jn 1:17) e ele volta à terra firme (2:10). x em segundos, de 0 a 11 */
  tresDias(x, t, quieto){
    const S = T.MathUtils.smoothstep, X = this.px, l = X.l, fora = 1 - S(x, 2.05, 3.0) + S(x, 6.7, 7.5), alto = S(x, .05, .7) * (1 - S(x, 1.9, 2.1)) + S(x, 7.2, 7.6) * (1 - S(x, 9.4, 10.4));
    X.g.position.y = l[1] + .10 * alto - 1.15 * (1 - fora); X.g.rotation.x = l[4] + .10 * alto; X.g.visible = fora > .02; const bo = S(x, .05, .6) * (1 - S(x, 1.62, 1.86)) + S(x, 7.4, 7.8) * (1 - S(x, 9.0, 9.7)), fe = S(x, 1.62, 1.86) * (1 - S(x, 9.0, 9.7)); X.q.rotation.x = .34 + .62 * bo - .33 * fe * (1 - S(x, 7.4, 7.8));
    const rabo = 1 - S(x, 2.3, 3.0) + S(x, 6.6, 7.4); X.c.position.y = X.cl[1] - .62 * (1 - rabo); X.c.visible = rabo > .02; X.c.rotation.z = quieto ? 0 : .12 * Math.sin(t * 3);
    const u = S(x, .72, 1.62) - S(x, 7.85, 8.85), e = 1 - .72 * u, q = new T.Vector3(0, .36, .06).applyEuler(X.g.rotation).add(X.g.position), C = this.corpo; this.esc = e; C.scale.set(e, e, e); C.position.set(q.x * u, (q.y - .95 * e) * u + .55 * Math.sin(Math.PI * u), q.z * u); C.rotation.set(0, 0, .55 * Math.sin(Math.PI * u)); C.visible = u < .985;
    if(x > 8.85 && x < 9.4) C.position.y = .05 * Math.abs(Math.sin((x - 8.85) / .55 * Math.PI * 2)) * (1 - S(x, 8.85, 9.4));
    const v = x > 3 && x < 6.6 ? .5 - .5 * Math.cos((x - 3) / 1.2 * Math.PI * 2) : 0; this.noiteA = v; if(this.noiteV !== v) this.noite(v); this.respinga(x < 5 ? x - 2.25 : x - 6.85, [l[0], -.03, l[2] + .12], 1.05, 1.5);
    if(!x){ this.esc = 1; C.scale.setScalar(1); C.position.set(0, 0, 0); C.rotation.set(0, 0, 0); C.visible = true; X.g.visible = X.c.visible = true; X.q.rotation.x = .34; X.g.rotation.x = l[4]; this.noiteA = 0; this.noite(0); this.gotas.forEach(s => s.visible = false); }
  }
  /* Daniel: o leão ruge, vem uma luz do alto, a boca se fecha e ele se deita (Dn 6:22); o anjo não é desenhado. x em segundos, de 0 a 9,4 */
  cova(x, t, quieto){
    const S = T.MathUtils.smoothstep, X = this.leaoG, ru = S(x, .15, .7) * (1 - S(x, 2.5, 3.2)), de = S(x, 3.1, 4.4) * (1 - S(x, 7.6, 8.9)), luz = S(x, 1.9, 2.9) * (1 - S(x, 6.6, 7.8)), tr = quieto ? 0 : ru * Math.sin(t * 27) * .018;
    X.g.quaternion.setFromAxisAngle(X.x, -.26 * ru + .40 * de + tr); X.q.quaternion.setFromAxisAngle(X.x, .72 * ru + tr); X.p.visible = de > .62; X.d.visible = ru > .12;
    if(!X.f){ const cv = document.createElement('canvas'); cv.width = 4; cv.height = 128; const c = cv.getContext('2d'), gr = c.createLinearGradient(0, 0, 0, 128); gr.addColorStop(0, 'rgba(255,240,190,.95)'); gr.addColorStop(.55, 'rgba(255,230,160,.42)'); gr.addColorStop(1, 'rgba(255,224,150,0)'); c.fillStyle = gr; c.fillRect(0, 0, 4, 128);
      const mk = (a, b, o) => { const m = new T.Mesh(new T.CylinderGeometry(a, b, 2.75, 40, 1, true), new T.MeshBasicMaterial({map: new T.CanvasTexture(cv), transparent: true, opacity: 0, depthWrite: false, side: T.DoubleSide, toneMapped: false})); m.userData.o = o; m.position.set(.10, 1.40, -.05); this.g.add(m); return m; }; X.f = [mk(.10, .72, .50), mk(.05, .46, .42)]; X.l = new T.PointLight('#ffe6a8', 0, 4.5, 1.2); X.l.position.set(.25, 2.1, .9); this.g.add(X.l);
      X.s = Array.from({length: 18}, () => { const s = new T.Sprite(new T.SpriteMaterial({map: this.halo.material.map, transparent: true, opacity: 0, depthWrite: false, toneMapped: false})); this.g.add(s); return s; }); }
    X.f.forEach(m => { m.visible = luz > .01; m.material.opacity = m.userData.o * luz; }); X.l.intensity = 4.2 * luz; X.s.forEach((s, i) => { const u = (x * .16 + i * .137) % 1, a = i * 2.4; s.visible = luz > .02; s.position.set(.10 + Math.cos(a) * .5 * (.3 + .7 * u), 2.2 - 2.1 * u, -.05 + Math.sin(a) * .5 * (.3 + .7 * u)); s.scale.setScalar(.05 + .03 * Math.sin(i * 1.7)); s.material.opacity = .95 * luz * Math.sin(Math.PI * u); });
    if(!x){ X.g.quaternion.identity(); X.q.quaternion.identity(); X.p.visible = false; X.l.intensity = 0; for(const m of [...X.f, ...X.s]) m.visible = false; }
  }
  /* João Batista ergue a mão e a água escorre para o Jordão (Mt 3:6 e 3:11). x em segundos, de 0 a 7 */
  batismo(x, t, quieto){
    const S = T.MathUtils.smoothstep, X = new T.Vector3(1, 0, 0), F = this.fio, v = S(x, .05, 1.0) * (1 - S(x, 5.4, 6.8)), b = .16 * v; curva.value.x = b; this.cab.rotation.x = b; this.braco.quaternion.setFromAxisAngle(X, -.42 * v + .16 * S(x, .9, 1.4) * (1 - S(x, 4.6, 5.2)));
    if(!F.c){ F.c = new T.Mesh(new T.CylinderGeometry(.012, .017, 1, 12, 1, true).translate(0, -.5, 0), new T.MeshPhysicalMaterial({color: '#bfe8f2', transparent: true, opacity: .78, roughness: .08, clearcoat: 1})); F.o = Array.from({length: 4}, () => new T.Mesh(new T.RingGeometry(.86, 1, 48).rotateX(-Math.PI / 2), new T.MeshBasicMaterial({color: '#f2fcff', transparent: true, opacity: 0, depthWrite: false}))); this.g.add(F.c, ...F.o); }
    const p = this.braco.userData.p.clone().applyQuaternion(this.braco.quaternion).add(this.braco.position), cv = Math.cos(b), sv = Math.sin(b), w = curva.value.y, z0 = curva.value.w, dy = p.y - w, dz = p.z - z0; p.y = w + dy * cv - dz * sv; p.z = z0 + dy * sv + dz * cv; p.y -= .030; p.z += .050;
    const cai = S(x, 1.05, 1.45), fim = S(x, 4.3, 4.75), alt = p.y - .012; F.c.visible = cai > .01 && fim < .99; F.c.position.set(p.x, p.y - alt * fim, p.z); F.c.scale.set(1 + .10 * Math.sin(t * 23), Math.max(.001, alt * (cai - fim)), 1 + .10 * Math.cos(t * 19));
    F.a.visible = x < 4.2 || x > 6.2; F.o.forEach((m, i) => { const u = (x * .75 + i / 4) % 1, k = S(x, 1.4, 1.8) * (1 - S(x, 4.9, 5.6)); m.visible = k > .01; m.position.set(p.x, .016 + .001 * i, p.z); m.scale.setScalar(.03 + .23 * u); m.material.opacity = .85 * k * (1 - u); });
    this.respinga(x > 1.4 && x < 4.7 ? (x - 1.4) % .82 : -1, [p.x, .02, p.z], .38, .42);
    if(!x){ this.braco.quaternion.identity(); curva.value.x = 0; this.cab.rotation.x = 0; F.a.visible = true; F.c.visible = false; F.o.forEach(m => m.visible = false); this.gotas.forEach(s => s.visible = false); }
  }
  /* material próprio, cortado abaixo da base, para o que entra na água */
  corta(n){ this.r.localClippingEnabled = true; const m = cria(n); m.clippingPlanes = [{normal: new T.Vector3(0, 1, 0), constant: .15}]; return m; }
  fios(){ const c = document.createElement('canvas'); c.width = c.height = 32; const x = c.getContext('2d'), I = x.createImageData(32, 32); for(let b = 0; b < 32; b++) for(let a = 0; a < 32; a++){ const v = .5 + .5 * Math.sin((a + b) / 32 * Math.PI * 2), o = (b * 32 + a) * 4; I.data[o] = 132 + 92 * v; I.data[o + 1] = 96 + 94 * v; I.data[o + 2] = 52 + 80 * v; I.data[o + 3] = 255; } x.putImageData(I, 0, 0); const t = new T.CanvasTexture(c); t.wrapS = t.wrapT = T.RepeatWrapping; t.colorSpace = T.SRGBColorSpace; return t; } // corda torcida
  redeDe(M, g){ if(!this.redeG){ const q = this.redeG = new T.Group(), l = M.rede; q.userData = {a: new T.Vector3(l[0], l[1], l[2]), b: new T.Vector3(l[3], l[4], l[5]), boca: new T.Vector3(...M.bocar), mao: new T.Vector3(...M.mao1), L: M.cardume}; g.add(q); const c = q.userData.c = new T.Mesh(new T.CylinderGeometry(.0150, .0150, 1, 10, 1, true), new T.MeshStandardMaterial({map: this.fios(), roughness: .95})); c.castShadow = true; g.add(c); } return this.redeG; }
  /* Pedro puxa a rede para a terra em três puxões (Jo 21:11); os peixes pulam e depois ela volta para a água. x em segundos, de 0 a 10,4 */
  rede(x, t, quieto){
    const S = T.MathUtils.smoothstep, G = this.redeG, u = G.userData, P = [.35, 1.55, 2.75], pu = P.reduce((s, c) => s + S(x, c, c + .95), 0) / 3, k = pu * (1 - S(x, 7.4, 10.1)), f = P.reduce((s, c) => s + S(x, c - .1, c + .30) * (1 - S(x, c + .75, c + 1.15)), 0), fim = S(x, 3.6, 4.2) * (1 - S(x, 7.0, 7.8));
    this.corpo.rotation.set(-.03 * f, 0, -.15 * f - .04 * S(x, .1, .5) * (1 - S(x, 7.4, 9.6))); this.corpo.position.y = quieto ? 0 : .022 * fim * Math.abs(Math.sin(x * 5.2));
    G.position.lerpVectors(u.a, u.b, k); G.position.y = u.a.y + (u.b.y - u.a.y) * S(k, .15, .95) + (quieto ? 0 : .008 * Math.sin(t * 1.4) * (1 - k)); G.rotation.set(0, .10 * Math.sin(k * 9), quieto ? 0 : .025 * Math.sin(t * 1.1) * (1 - k) - .10 * f);
    const q = this.reps.sardin, a = this.obj ??= new T.Object3D(), viva = quieto ? 0 : .05 + .30 * Math.max(f, fim); a.rotation.order = 'YXZ'; u.L.forEach((l, i) => { const w = Math.sin(t * (9 + i % 5 * 1.7) + i * 2.1); a.position.set(l[0], l[1] + .016 * viva * 3 * Math.abs(w), l[2]); a.rotation.set(l[4] + viva * .8 * w, l[3] + viva * w, l[5]); a.scale.setScalar(l[6]); a.updateMatrix(); q.setMatrixAt(i, a.matrix); }); q.instanceMatrix.needsUpdate = true; a.scale.setScalar(1); a.rotation.order = 'XYZ';
    this.corpo.updateMatrix(); G.updateMatrix(); const m = u.mao.clone().applyMatrix4(this.corpo.matrix), b = u.boca.clone().applyMatrix4(G.matrix), d = m.clone().sub(b); u.c.position.copy(m).add(b).multiplyScalar(.5); u.c.scale.y = d.length(); u.c.material.map.repeat.set(3, u.c.scale.y / .11); u.c.quaternion.setFromUnitVectors(new T.Vector3(0, 1, 0), d.normalize());
    if(x || this.gotas){ const c = P.findLast(c => x > c + .05) ?? 99; this.respinga(x < 8 ? x - c - .05 : x - 8.6, [G.position.x - .02, -.03, G.position.z + .04], x < 8 ? .85 : .5, 1.15); }
    if(!x){ this.corpo.rotation.set(0, 0, 0); this.corpo.position.y = 0; } this.pede();
  }
  /* Isabel: a criança salta de alegria no ventre (Lc 1:41 e 1:44), ela ri e as flores da amendoeira caem. x em segundos, de 0 a 7 */
  alegria(x, t, quieto){
    const S = T.MathUtils.smoothstep, V0 = this.ventre0, p = [.75, 1.45, 3.0, 3.6].reduce((s, c, i) => s + (i & 1 ? .75 : 1) * Math.exp(-(((x - c) / .15) ** 2)), 0); ventre.value.set(V0[0], V0[1], V0[2], .030 * p); if(x > 1.7 && !this.riu){ this.riu = true; this.ri = 2.8; } if(!x) this.riu = false;
    if(!this.petalas){ const g = new T.SphereGeometry(1, 8, 6).scale(.018, .0028, .025), q = this.petalas = new T.InstancedMesh(g, new T.MeshStandardMaterial({color: '#ffffff', roughness: .7}), 60), c = new T.Color(); for(let i = 0; i < 60; i++) q.setColorAt(i, c.set(i % 3 ? '#ffe9ee' : '#f3a9bd')); q.frustumCulled = false; this.g.add(q); }
    const a = this.obj ??= new T.Object3D(), h = n => { const s = Math.sin(n * 78.233) * 43758.5453; return s - Math.floor(s); }; for(let i = 0; i < 60; i++){ const y = (x - .9 - 2.4 * h(i)) / (2.3 + h(i + 9)), v = y > 0 && y < 1 && x > 0, x0 = -.72 + 1.12 * h(i + 3); a.position.set(x0 + .16 * y + .06 * Math.sin(y * 9 + i), 2.05 - .25 * h(i + 5) - 2.0 * y, -.30 + .62 * h(i + 7) * Math.min(1, y * 2.2) + .05 * Math.cos(y * 7 + i)); a.rotation.set(y * 9 + i, i, y * 6); a.scale.setScalar(v ? (1 - S(y, .93, 1)) + 1e-4 : 1e-4); a.updateMatrix(); this.petalas.setMatrixAt(i, a.matrix); } this.petalas.instanceMatrix.needsUpdate = true; this.petalas.visible = x > 0; a.scale.setScalar(1);
  }
  /* Maria: cai a noite, ela põe os panos na manjedoura (Lc 2:7) e leva as mãos ao coração (2:19); depois tudo volta. x em segundos, de 0 a 12,6 */
  belemN(x0, t, quieto){
    const S = T.MathUtils.smoothstep, B = this.belem, j = B.M.manj, X = new T.Vector3(1, 0, 0), x = Math.min(x0, 12.6 - x0), vira = S(x, .5, 1.5) * (1 - S(x, 3.0, 3.9)), incl = S(x, 1.2, 2.2) * (1 - S(x, 2.7, 3.6)), des = S(x, 1.4, 2.3) * (1 - S(x, 2.6, 3.2)), cor = S(x, 3.2, 4.2), solta = S(x, 2.36, 2.62), b = .80 * incl + .045 * cor;
    this.noiteA = x0 > .1 && x0 < 11.4 ? 1 : 0; this.pulso = S(x0, .3, 1.6) * (1 - S(x0, 11, 12.3)) * .9; curva.value.x = b; this.cab.rotation.x = b; this.corpo.position.set(Math.sin(j[3]) * .10 * incl, 0, Math.cos(j[3]) * .10 * incl); this.corpo.rotation.y = j[3] * vira + (quieto ? 0 : .03 * cor * Math.sin((x0 - 4) * 1.1)); const e = new T.Quaternion().setFromAxisAngle(X, .34 * des), I = new T.Quaternion(); B.b.forEach(q => q.quaternion.copy(I).slerp(q.userData.q, cor).multiply(e));
    // panos: seguem as mãos enquanto não são soltos
    const p = new T.Vector3(...B.M.panom), o = new T.Vector3(0, B.M.bracos[0][0][1], B.M.bracos[0][0][2]); p.sub(o).applyQuaternion(e).add(o); const cv = Math.cos(b), sv = Math.sin(b), w = curva.value.y, z0 = curva.value.w, dy = p.y - w, dz = p.z - z0; p.y = w + dy * cv - dz * sv; p.z = z0 + dy * sv + dz * cv; const ry = new T.Quaternion().setFromAxisAngle(new T.Vector3(0, 1, 0), this.corpo.rotation.y), ry1 = new T.Quaternion().setFromAxisAngle(new T.Vector3(0, 1, 0), j[3]); p.applyQuaternion(ry).add(this.corpo.position);
    const q = ry.clone().multiply(new T.Quaternion().setFromAxisAngle(X, .30 * b)); B.p.position.copy(p).lerp(new T.Vector3(j[0], j[1], j[2]), solta); B.p.quaternion.copy(q).slerp(ry1, solta);
    if(!x0){ B.b.forEach(q => q.quaternion.identity()); B.p.position.set(...B.M.panom); B.p.quaternion.identity(); curva.value.x = 0; this.cab.rotation.x = 0; this.corpo.rotation.y = 0; this.corpo.position.set(0, 0, 0); this.pulso = 0; this.noiteA = 0; }
  }
  /* a pomba sai sem o ramo, dá duas voltas e volta com ele (Gn 8:10-11) */
  voa(u, t){
    const a = this.ave, S = T.MathUtils.smoothstep, s = S(u, .02, .16) * (1 - S(u, .84, .985)), th0 = Math.atan2(a.p.x, a.p.z), r0 = Math.hypot(a.p.x, a.p.z), e = S(u, 0, 1) * .35 + u * .65, th = th0 + e * Math.PI * 4;
    const r = r0 + (.50 - r0) * s; a.g.position.set(Math.sin(th) * r, a.p.y + (.60 + .05 * Math.sin(e * 15)) * s, Math.cos(th) * r);
    const y0 = Math.atan2(a.z.x, a.z.z); let d = th0 + Math.PI / 2 - y0; d = Math.atan2(Math.sin(d), Math.cos(d)); a.g.rotation.set(0, d * s + (th - th0), 0);
    const voando = u > .015 && u < .985, bate = Math.sin(t * 19) * .75 * (.35 + .65 * Math.max(1 - S(u, .3, .4) + S(u, .5, .6), .0)) + .12; a.asap.visible = !voando; a.asaD.visible = a.asaE.visible = voando; a.asaD.quaternion.setFromAxisAngle(a.z, -bate); a.asaE.quaternion.setFromAxisAngle(a.z, bate); a.ramo.visible = u < .015 || u > .42;
    if(u >= 1){ a.g.position.copy(a.p); a.g.rotation.set(0, 0, 0); }
  }
  /* o muro de Jericó cai (Js 6:20) e depois se levanta de novo: x em segundos, de 0 a 6,2 */
  muro(x){
    const q = this.reps.tijolo, L = q.userData.L, S = T.MathUtils.smoothstep, a = this.obj ??= new T.Object3D(), h = n => { const s = Math.sin(n * 78.233) * 43758.5453; return s - Math.floor(s); }, volta = S(x, 4.5, 6.1);
    L.forEach((l, i) => { const ang = l[3], at = .12 + .55 * Math.abs(Math.sin(ang * 1.5 + 1)) + .22 * h(i), y1 = .030 + .050 * Math.floor(h(i + 7) * 2.7), queda = Math.min(1, Math.max(0, (x - at) / (.34 + .5 * Math.sqrt(Math.max(0, l[1] - y1))))), k = queda * queda * (1 - volta), z = queda * (1 - volta);
      const treme = x < at + .1 ? .006 * S(x, 0, .15) * Math.sin(x * 60 + i) : 0, r = Math.hypot(l[0], l[2]) + (-.10 + .20 * h(i + 3)) * z + treme; a.position.set(Math.sin(ang + .05 * (h(i + 5) - .5) * z) * r, l[1] + (y1 - l[1]) * k, Math.cos(ang) * r); a.rotation.set((h(i + 1) - .5) * 2.6 * z, ang + (h(i + 2) - .5) * 1.8 * z, (h(i + 4) - .5) * 2.2 * z); a.scale.set(l[4], l[5], l[6]); a.updateMatrix(); q.setMatrixAt(i, a.matrix); });
    q.instanceMatrix.needsUpdate = true;
    if(!this.po){ const cv = document.createElement('canvas'); cv.width = cv.height = 64; const c2 = cv.getContext('2d'), gr = c2.createRadialGradient(32, 32, 0, 32, 32, 32); gr.addColorStop(0, 'rgba(214,170,110,.80)'); gr.addColorStop(.5, 'rgba(206,160,100,.36)'); gr.addColorStop(1, 'rgba(200,150,90,0)'); c2.fillStyle = gr; c2.fillRect(0, 0, 64, 64); const tx = new T.CanvasTexture(cv); this.po = Array.from({length: 16}, () => new T.Sprite(new T.SpriteMaterial({map: tx, transparent: true, depthWrite: false, opacity: 0}))); this.po.forEach(s => this.g.add(s)); }
    this.po.forEach((s, i) => { const an = (75 + 210 * (i + .5) / 16) * Math.PI / 180, y = x - .35 - .55 * Math.abs(Math.sin(an * 1.5 + 1)), v = Math.max(0, y); s.visible = y > 0 && y < 2.2; if(!s.visible) return; const r = .64 + .06 * v; s.position.set(Math.sin(an) * r, .10 + .13 * v + .05 * h(i), Math.cos(an) * r); s.scale.setScalar(.20 + .24 * Math.min(1, v * 1.4)); s.material.opacity = .85 * S(v, 0, .15) * (1 - S(v, .5, 2.2)); });
  }
  /* o cântaro de Gideão: x em segundos, de 0 a 8,2; devolve quanto a tocha está descoberta */
  parte(x){
    const S = T.MathUtils.smoothstep, t0 = 1.35, volta = S(x, 6.5, 7.9), solto = x > t0 && x < 8.0; this.inteiro.visible = !solto; this.cacosG.visible = solto; this.inteiro.position.x = x > .9 && x < t0 ? .007 * Math.sin(x * 95) : 0; if(!solto) return 0;
    this.cacosG.children.forEach((e, i) => { const h = n => { const s = Math.sin((i * 7 + n) * 78.233) * 43758.5453; return s - Math.floor(s); }, {v, c} = e.userData, y = x - t0, d = v.clone().sub(c), vx = d.x * 4.2 + (h(1) - .5) * .35 - .10, vz = d.z * 4.2 + (h(2) - .5) * .35 - .10, vy = 1.0 + d.y * 4 + .5 * h(3), g = 5.6, y1 = .035, tc = (vy + Math.sqrt(vy * vy + 2 * g * (v.y - y1))) / g, q = Math.min(y, tc);
      const P = new T.Vector3(v.x + vx * q, v.y + vy * q - g * q * q / 2, v.z + vz * q), r = Math.hypot(P.x, P.z); if(r > .60){ const k = 1 + (.60 / r - 1) * (q / tc); P.x *= k; P.z *= k; } const R = [(h(4) - .5) * 9 * q, (h(5) - .5) * 6 * q, (h(6) - .5) * 9 * q]; e.position.copy(P).lerp(v, volta); e.position.y += .35 * Math.sin(Math.PI * volta) * (1 - volta); e.rotation.set(R[0] * (1 - volta), R[1] * (1 - volta), R[2] * (1 - volta)); });
    return S(x, t0, t0 + .35) * (1 - S(x, 6.6, 7.8));
  }
  /* as espigas do chão vão para o cesto de Rute (Rt 2:3) e no fim voltam: x em segundos, de 0 a 7 */
  junta(x){
    const q = this.reps.espiga, L = q.userData.L, a = this.obj ??= new T.Object3D(), S = T.MathUtils.smoothstep, c = this.cesto, fim = S(x, 6.3, 7);
    L.forEach((l, i) => { const u = x ? S(x, .15 + i * .42, 1.45 + i * .42) : 0, an = i * 2.4, bx = c[0] + .055 * Math.cos(an), bz = c[2] + .055 * Math.sin(an), k = x > 5.6 ? 1 - S(x, 5.6, 5.9) : 1, d = x > 6 ? fim : 0, m = x > 6 ? 0 : u;
      a.position.set(l[0] + (bx - l[0]) * m, l[1] + (c[1] - l[1]) * m + .55 * Math.sin(Math.PI * m) * (1 - .25 * m), l[2] + (bz - l[2]) * m); a.rotation.set(-1.25 * S(m, .25, .9), l[3] + 2.4 * m, 0); a.scale.setScalar(l[4] * (x > 6 ? Math.max(.001, d) : Math.max(.001, k)) * (1 + .5 * Math.sin(Math.PI * m))); a.updateMatrix(); q.setMatrixAt(i, a.matrix); }); q.instanceMatrix.needsUpdate = true;
  }
  /* a cevada em pé balança de leve */
  campo(t){
    const q = this.reps.haste, L = q.userData.L, a = this.obj ??= new T.Object3D(), f = .022 + .05 * T.MathUtils.smoothstep(this.colhe, 0, 1.2) * T.MathUtils.smoothstep(7 - this.colhe, 0, .8);
    L.forEach((l, i) => { const w = Math.sin(t * 1.7 + l[0] * 5 + l[2] * 3); a.position.set(l[0], l[1], l[2]); a.rotation.set(0, 0, 0); a.rotateZ(-f * (w + .4)); a.rotateX(f * .5 * Math.sin(t * 1.3 + l[0] * 4)); a.rotateY(l[3]); a.scale.set(l[4], l[5], l[6]); a.updateMatrix(); q.setMatrixAt(i, a.matrix); }); q.instanceMatrix.needsUpdate = true; this.pede();
  }
  /* noite de estrelas (Gn 15:5): v de 0 a 1 */
  noite(v){
    this.noiteV = v; if(v && !this.ceu){ const cv = document.createElement('canvas'); cv.width = cv.height = 64; const q = cv.getContext('2d'), gr = q.createRadialGradient(32, 32, 0, 32, 32, 32); gr.addColorStop(0, '#fff'); gr.addColorStop(.16, 'rgba(255,250,232,.95)'); gr.addColorStop(.36, 'rgba(190,210,255,.28)'); gr.addColorStop(1, 'rgba(150,180,255,0)'); q.fillStyle = gr; q.fillRect(0, 0, 64, 64); const tx = new T.CanvasTexture(cv);
      this.ceuM = [0, 1, 2, 3].map(() => new T.SpriteMaterial({map: tx, transparent: true, opacity: 0, depthWrite: false, toneMapped: false})); this.ceu = new T.Group(); const h = n => { const s = Math.sin(n * 12.9898) * 43758.5453; return s - Math.floor(s); };
      for(let i = 0; i < 150; i++){ const s = new T.Sprite(this.ceuM[i % 4]), g = h(i * 3.1) ** 4; s.position.set((h(i + 1) - .5) * 4.4, -.15 + h(i * 1.7 + 5) * 3.5, -1.5 - h(i * 2.3) * .5); s.userData.e = .035 + .085 * g; s.userData.n = h(i * 5.3); this.ceu.add(s); } this.s.add(this.ceu); }
    if(this.ceu){ this.ceu.visible = v > .004; for(const s of this.ceu.children) s.scale.setScalar(s.userData.e * T.MathUtils.smoothstep(v, s.userData.n * .75, s.userData.n * .75 + .22) + 1e-4); for(const m of this.ceuM) m.opacity = v; }
    this.k.intensity = 2.7 - 1.35 * v; this.k.color.set('#fff0dc').lerp(new T.Color('#b9ccff'), v); this.b.intensity = 1.5 - .5 * v; this.b.color.set('#ffd2a4').lerp(new T.Color('#8fb0ff'), v); this.h.intensity = .75 - .33 * v; this.s.environmentIntensity = .42 - .17 * v;
    this.el.parentNode.classList.toggle('noite', this.noiteA > .5);
  }
  dar(){ const p = this.cam.position.clone().sub(this.o.target); this.vd = p.length(); this.vp = Math.acos(p.y / this.vd); this.va = Math.atan2(p.x, p.z); this.volta = 1; this.entra = 0; }
}
