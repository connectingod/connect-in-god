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
function mat(n){
  if(mats[n]) return mats[n];
  const O = {vertexColors: true}, F = {
    pele: {roughness: .50, sheen: .35, sheenRoughness: .6, sheenColor: new T.Color('#ff9a78'), specularIntensity: .5},
    pano: {roughness: .92, sheen: .5, sheenRoughness: .5, sheenColor: new T.Color('#ffffff').multiplyScalar(.35), specularIntensity: .3},
    seda: {roughness: .48, sheen: .4, sheenRoughness: .4, sheenColor: new T.Color('#ffffff').multiplyScalar(.4)},
    cabelo: {roughness: .50, specularIntensity: .7}, couro: {roughness: .55}, madeira: {roughness: .72}, la: {roughness: .95, sheen: .6, sheenColor: new T.Color('#fff4e6')},
    ouro: {metalness: 1, roughness: .26, envMapIntensity: 1.9}, gema: {roughness: .08, clearcoat: 1, envMapIntensity: 1.6}, olho: {roughness: .08, clearcoat: 1}, piso: {roughness: .20, clearcoat: .5}, escuro: {roughness: .6},
    agua: {roughness: .10, clearcoat: 1, transparent: true, opacity: .82}, vento: {roughness: .7, transparent: true, opacity: .62, sheen: .5, sheenColor: new T.Color('#dfeaf6')}
  };
  const m = n === 'fogo' ? new T.MeshBasicMaterial({vertexColors: true, toneMapped: false}) : new T.MeshPhysicalMaterial({...O, ...(F[n] || {roughness: .88, specularIntensity: .35})});
  if(n === 'pele') m.onBeforeCompile = s => { s.uniforms.uB = brilho; s.uniforms.uC = cabeca;
    s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nvarying vec3 vL;').replace('#include <begin_vertex>', '#include <begin_vertex>\nvL=position;');
    s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\nvarying vec3 vL;uniform float uB;uniform vec3 uC;')
      .replace('#include <emissivemap_fragment>', '#include <emissivemap_fragment>\ntotalEmissiveRadiance+=diffuseColor.rgb*vec3(.10,.045,.03)+vec3(1.,.74,.42)*uB*smoothstep(.40,.10,distance(vL,uC));'); };
  return mats[n] = m;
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
    const o = this.o = new OrbitControls(this.cam, r.domElement); o.enableDamping = true; o.dampingFactor = .08; o.enablePan = false; o.minPolarAngle = .55; o.maxPolarAngle = 1.62; o.rotateSpeed = .8; o.addEventListener('change', () => this.pede()); o.addEventListener('start', () => { this.volta = 0; this.mexeu = true; });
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
    if(this.g) this.s.remove(this.g); const g = this.g = new T.Group(), corpo = this.corpo = new T.Group(); g.add(corpo); this.piscas = []; this.funda = null; this.fogo = null; this.luzF = null; this.ave = null; this.voo = 0; this.riso = null; this.ri = 0; this.jarro = null; this.jorro = null; this.serve = 0; this.feixes = null; this.sonho = 0; this.vento = null; this.sopra = 0; this.vv = 0; this.noiteA = 0; this.noite(0);
    cabeca.value.set(...M.olhos[0]).add(new T.Vector3(...M.olhos[1])).multiplyScalar(.5).addScaledVector(new T.Vector3(...M.frente), .02);
    for(const p of M.partes){ const m = new T.Mesh(p.geo, mat(p.m)); m.name = p.n; const chao = /^(base\d?|capim|flores|pedras|piso\d|rejunte|la|cara|olhol|galhos|folhas|altar|casco|tarta|tartaol|varas|tenda|tendal|cortina|laco|tapete\d?|poco|pocoagua|bebedouro|bebeagua|camelo|camelool|camelopa|carvao|cacos)$/.test(p.n);
      m.castShadow = p.m !== 'fogo' && !/^(base|piso|rejunte|flores)/.test(p.n); m.receiveShadow = p.m !== 'fogo';
      if(/^pisca/.test(p.n)){ m.visible = false; this.piscas.push(m); corpo.add(m); }
      else if(p.n === 'funda' || p.n === 'pedra0'){ if(!this.funda){ this.funda = new T.Group(); this.funda.position.set(...M.mao); corpo.add(this.funda); } m.position.set(-M.mao[0], -M.mao[1], -M.mao[2]); this.funda.add(m); }
      else if(/^cantaro/.test(p.n)){ // cântaro de Rebeca: vira para a frente apoiado na mão
        if(!this.jarro){ this.jarro = new T.Group(); this.jarro.position.set(...M.jarro); corpo.add(this.jarro); } m.position.set(-M.jarro[0], -M.jarro[1], -M.jarro[2]); this.jarro.add(m); }
      else if(p.n === 'jorro'){ const q = this.jorro = new T.Group(); q.position.set(0, M.boca[1], 0); m.position.y = -M.boca[1]; m.castShadow = false; q.visible = false; q.add(m); g.add(q); }
      else if(/^feixe/.test(p.n)){ // doze feixes de José: a mesma peça repetida
        if(!this.feixes) this.feixes = M.feixes.map(([x, z, e, r]) => { const f = new T.Group(); f.position.set(x, 0, z); const d = new T.Group(); d.rotation.y = r; d.scale.setScalar(e); f.add(d); f.userData = {d, x, z}; g.add(f); return f; });
        this.feixes.forEach(f => { const c = new T.Mesh(p.geo, m.material); c.castShadow = c.receiveShadow = true; f.userData.d.add(c); }); }
      else if(/^vento/.test(p.n)){ // redemoinho de Jó: gira em volta do próprio eixo
        if(!this.vento){ this.vento = new T.Group(); this.vento.position.set(M.vento[0], 0, M.vento[1]); g.add(this.vento); } m.castShadow = m.receiveShadow = false; m.position.set(-M.vento[0], 0, -M.vento[1]); this.vento.add(m); }
      else if(p.n === 'risoc'){ m.visible = false; this.riso = m; corpo.add(m); }
      else if(/^(pomba|pombaol|pombabi|asap|asaD|asaE|ramo)$/.test(p.n)){ // pomba de Noé: tudo num grupo com o meio do corpo na origem
        if(!this.ave){ this.ave = {g: new T.Group(), p: new T.Vector3(...M.pomba), z: new T.Vector3(...M.pombaz)}; this.ave.g.position.copy(this.ave.p); corpo.add(this.ave.g); }
        const asa = new T.Group(); m.position.copy(this.ave.p).negate(); asa.add(m); this.ave[p.n] = asa; asa.visible = !/^asa[DE]$/.test(p.n); this.ave.g.add(asa); }
      else if(p.n === 'fogo'){ this.fogo = m; g.add(m); this.luzF = new T.PointLight('#ff8a30', .55, 1.6, 1.8); this.luzF.position.set(M.fogo[0], M.fogo[1] + .05, M.fogo[2] + .06); g.add(this.luzF); }
      else (chao ? g : corpo).add(m); }
    const z = new T.Vector3(...M.frente), y = new T.Vector3(...M.cima), x = new T.Vector3().crossVectors(y, z), tx = texOlho(M.iris), mo = new T.MeshPhysicalMaterial({map: tx, roughness: .12, clearcoat: 1, clearcoatRoughness: .03, envMapIntensity: .8});
    M.olhos.forEach((c, i) => { const d = z.clone().addScaledVector(x, M.olhar[0] + (i ? -.05 : .05)).addScaledVector(y, M.olhar[1]).normalize(), u = y.clone().addScaledVector(d, -y.dot(d)).normalize(), w = new T.Vector3().crossVectors(u, d);
      const e = new T.Mesh(new T.SphereGeometry(M.r, 48, 32), mo); e.quaternion.setFromRotationMatrix(new T.Matrix4().makeBasis(w, d, new T.Vector3().crossVectors(w, d))); e.position.set(...c); e.receiveShadow = true; corpo.add(e);
      for(const [a, b, r] of [[-.30, .34, .0105], [.26, -.24, .0048]]){ const n = d.clone().addScaledVector(w, a * .9).addScaledVector(u, b).normalize(), l = new T.Mesh(new T.CircleGeometry(r, 20), new T.MeshBasicMaterial({color: '#fff', transparent: true, opacity: r > .008 ? .95 : .6, toneMapped: false})); l.position.set(...c).addScaledVector(n, M.r + .0012); l.lookAt(l.position.clone().add(n)); corpo.add(l); } });
    // clarão do rosto
    const cv = document.createElement('canvas'); cv.width = cv.height = 256; const q = cv.getContext('2d'), gr = q.createRadialGradient(128, 128, 0, 128, 128, 128); gr.addColorStop(0, 'rgba(255,226,160,.95)'); gr.addColorStop(.35, 'rgba(255,200,110,.45)'); gr.addColorStop(1, 'rgba(255,180,80,0)'); q.fillStyle = gr; q.fillRect(0, 0, 256, 256);
    this.halo = new T.Sprite(new T.SpriteMaterial({map: new T.CanvasTexture(cv), transparent: true, opacity: 0, depthWrite: false})); this.halo.scale.setScalar(1.7); this.halo.position.copy(cabeca.value).addScaledVector(z, -.22); g.add(this.halo);
    this.s.add(g); brilho.value = 0; this.alvoB = 0; this.gira = 0; this.pisca = performance.now() / 1000 + 1.6; this.az0 = cfg.az || 0; this.volta = 0; this.entra = 1; this.mexeu = false; this.fim = null;
    this.meio = new T.Vector3(cfg.x || 0, cfg.y || 1.03, 0); this.rosto = cabeca.value.clone().addScaledVector(new T.Vector3(...M.frente), -.17); this.rosto.y -= .03; this.o.target.copy(this.meio); this.camPara(this.az0 - .75, 1.42, this.dist * 1.04); this.r.shadowMap.needsUpdate = true; this.pede();
  }
  camPara(az, pol, d){ this.cam.position.set(Math.sin(az) * Math.sin(pol), Math.cos(pol), Math.cos(az) * Math.sin(pol)).multiplyScalar(d).add(this.o.target); this.o.update(); }
  passo(t){
    const dt = Math.min(.1, t - (this.tu || t)); this.tu = t; const quieto = matchMedia('(prefers-reduced-motion:reduce)').matches; if(!this.g) return; let sombra = false;
    if(this.entra > 0){ this.entra = quieto ? 0 : Math.max(0, this.entra - dt / 1.3); const e = this.entra ** 3; this.camPara(this.az0 - .75 * e, 1.42, this.dist * (1 + .04 * e)); }
    if(this.volta > 0){ this.volta = Math.max(0, this.volta - dt / 3.2); const u = 1 - this.volta, e = u * u * (3 - 2 * u); this.camPara(this.va + e * Math.PI * 2, this.vp, this.vd); }
    this.o.update();
    { const d = this.cam.position.distanceTo(this.o.target), q = T.MathUtils.smoothstep(d, this.dist * .45, this.dist * .95), a = this.rosto.clone().lerp(this.meio, q).sub(this.o.target); if(a.lengthSq() > 1e-8){ this.o.target.add(a); this.cam.position.add(a); this.pede(); } this.el.parentNode.classList.toggle('perto', q < .6); }
    if(this.gira > 0 && this.funda){ this.gira = Math.max(0, this.gira - dt); const v = Math.min(1, this.gira / .9) * 9.5; this.funda.rotation.y -= v * dt; if(!this.gira){ const q = Math.PI * 2; this.fim = ((this.funda.rotation.y % q) + q) % q; } sombra = true; }
    if(this.fim){ this.fim *= Math.pow(.02, dt); if(this.fim < .01) this.fim = 0; this.funda.rotation.y = this.fim; sombra = true; }
    if(this.voo > 0 && this.ave){ this.voo = Math.max(0, this.voo - dt / 7.5); this.voa(1 - this.voo, t); sombra = true; }
    if(this.serve > 0 && this.jarro){ this.serve = Math.max(0, this.serve - dt / 5.2); const u = 1 - this.serve, S = T.MathUtils.smoothstep, v = S(u, .02, .24) * (1 - S(u, .78, .97)), q = this.jorro; this.jarro.rotation.x = 1.86 * v; this.jarro.position.y = this.jarro.userData.y ??= this.jarro.position.y;
      q.visible = u > .20 && u < .80; if(q.visible){ const cai = S(u, .20, .27), fim = S(u, .74, .80); q.scale.set(1 + .06 * Math.sin(t * 23), Math.max(.001, cai - fim), 1 + .06 * Math.cos(t * 19)); q.position.y = q.userData.y ??= q.position.y; q.position.y = q.userData.y - fim * 1.1; q.rotation.y = 0; } sombra = true; }
    if(this.sonho > 0 && this.feixes){ this.sonho = Math.max(0, this.sonho - dt / 6); const u = 1 - this.sonho, S = T.MathUtils.smoothstep, [a, ...o] = this.feixes, ax = a.userData.x, az_ = a.userData.z; a.scale.setScalar(1 + .22 * S(u, .02, .22) * (1 - S(u, .82, .98))); a.position.y = 0;
      o.forEach((f, i) => { const v = S(u, .20 + i * .022, .42 + i * .022) * (1 - S(u, .80, .98)), dx = ax - f.userData.x, dz = az_ - f.userData.z, l = Math.hypot(dx, dz); f.quaternion.setFromAxisAngle(new T.Vector3(dz / l, 0, -dx / l), .95 * v + .03 * v * Math.sin(t * 5 + i)); }); sombra = true; }
    if(this.vento && !quieto){ this.sopra = Math.max(0, this.sopra - dt); this.vv += ((this.sopra > 0 ? 6.5 : .55) - this.vv) * Math.min(1, dt * 1.6); this.vento.rotation.y -= this.vv * dt; const f = Math.min(1, Math.max(0, (this.vv - .55) / 6)); this.vento.scale.set(1 + .14 * f, 1 + .03 * f, 1 + .14 * f); this.corpo.rotation.z = -.010 * f * (1 + .5 * Math.sin(t * 9)); }
    if(this.ri > 0){ this.ri = Math.max(0, this.ri - dt); const f = T.MathUtils.smoothstep(this.ri, 0, .5) * T.MathUtils.smoothstep(2.8 - this.ri, 0, .25), b = Math.abs(Math.sin(t * 11)); this.corpo.rotation.set(-.030 * f + .010 * f * b, 0, .012 * f * Math.sin(t * 5.5)); this.corpo.position.y = .010 * f * b; if(!this.ri){ this.corpo.rotation.set(0, 0, 0); this.corpo.position.y = 0; } sombra = true; }
    if(Math.abs(this.noiteV - this.noiteA) > .003){ this.noite(this.noiteV + (this.noiteA - this.noiteV) * Math.min(1, dt * 2.2)); this.pede(); }
    if(Math.abs(brilho.value - this.alvoB) > .002){ brilho.value += (this.alvoB - brilho.value) * Math.min(1, dt * 3); this.halo.material.opacity = brilho.value * 2.4; this.pede(); }
    if(!quieto){ this.corpo.scale.y = 1 + .0022 * Math.sin(t * 1.7); this.pede(); const p = t > this.pisca && t < this.pisca + .13; const ri = this.ri > .15 && this.ri < 2.7; for(const m of this.piscas) m.visible = this.riso && ri ? /pisca$/.test(m.name) : p; if(this.riso) this.riso.visible = ri; if(t > this.pisca + .13) this.pisca = t + 2.2 + Math.random() * 3.4;
      if(this.fogo){ const f = 1 + .05 * Math.sin(t * 9) + .035 * Math.sin(t * 15.3); this.fogo.scale.set(1, f, 1); this.fogo.position.x = .004 * Math.sin(t * 7); this.luzF.intensity = .5 + .16 * Math.sin(t * 11) + .1 * Math.sin(t * 17); } }
    const az = Math.atan2(this.cam.position.x - this.o.target.x, this.cam.position.z - this.o.target.z); if(this.azL === undefined || Math.abs(az - this.azL) > .02 || sombra){ this.azL = az; const p = (l, a, y, r) => { l.position.set(Math.sin(az + a) * r, y, Math.cos(az + a) * r); l.target.position.set(0, .95, 0); }; p(this.k, .62, 4.0, 3.2); p(this.b, 3.5, 3.0, 3.2); this.r.shadowMap.needsUpdate = true; this.pede(); }
    if(this.ceu && this.ceu.visible){ this.ceu.rotation.y = az; if(!quieto){ this.ceuM.forEach((m, i) => m.opacity = this.noiteV * (.78 + .22 * Math.sin(t * (1.3 + i * .7) + i * 2))); this.pede(); } }
    if(this.sujo){ this.sujo = false; this.r.render(this.s, this.cam); }
  }
  /* a pomba sai sem o ramo, dá duas voltas e volta com ele (Gn 8:10-11) */
  voa(u, t){
    const a = this.ave, S = T.MathUtils.smoothstep, s = S(u, .02, .16) * (1 - S(u, .84, .985)), th0 = Math.atan2(a.p.x, a.p.z), r0 = Math.hypot(a.p.x, a.p.z), e = S(u, 0, 1) * .35 + u * .65, th = th0 + e * Math.PI * 4;
    const r = r0 + (.50 - r0) * s; a.g.position.set(Math.sin(th) * r, a.p.y + (.60 + .05 * Math.sin(e * 15)) * s, Math.cos(th) * r);
    const y0 = Math.atan2(a.z.x, a.z.z); let d = th0 + Math.PI / 2 - y0; d = Math.atan2(Math.sin(d), Math.cos(d)); a.g.rotation.set(0, d * s + (th - th0), 0);
    const voando = u > .015 && u < .985, bate = Math.sin(t * 19) * .75 * (.35 + .65 * Math.max(1 - S(u, .3, .4) + S(u, .5, .6), .0)) + .12; a.asap.visible = !voando; a.asaD.visible = a.asaE.visible = voando; a.asaD.quaternion.setFromAxisAngle(a.z, -bate); a.asaE.quaternion.setFromAxisAngle(a.z, bate); a.ramo.visible = u < .015 || u > .42;
    if(u >= 1){ a.g.position.copy(a.p); a.g.rotation.set(0, 0, 0); }
  }
  /* noite de estrelas (Gn 15:5): v de 0 a 1 */
  noite(v){
    this.noiteV = v; if(v && !this.ceu){ const cv = document.createElement('canvas'); cv.width = cv.height = 64; const q = cv.getContext('2d'), gr = q.createRadialGradient(32, 32, 0, 32, 32, 32); gr.addColorStop(0, '#fff'); gr.addColorStop(.16, 'rgba(255,250,232,.95)'); gr.addColorStop(.36, 'rgba(190,210,255,.28)'); gr.addColorStop(1, 'rgba(150,180,255,0)'); q.fillStyle = gr; q.fillRect(0, 0, 64, 64); const tx = new T.CanvasTexture(cv);
      this.ceuM = [0, 1, 2, 3].map(() => new T.SpriteMaterial({map: tx, transparent: true, opacity: 0, depthWrite: false, toneMapped: false})); this.ceu = new T.Group(); const h = n => { const s = Math.sin(n * 12.9898) * 43758.5453; return s - Math.floor(s); };
      for(let i = 0; i < 150; i++){ const s = new T.Sprite(this.ceuM[i % 4]), g = h(i * 3.1) ** 4; s.position.set((h(i + 1) - .5) * 4.4, -.15 + h(i * 1.7 + 5) * 3.5, -1.5 - h(i * 2.3) * .5); s.userData.e = .035 + .085 * g; s.userData.n = h(i * 5.3); this.ceu.add(s); } this.s.add(this.ceu); }
    if(this.ceu){ this.ceu.visible = v > .004; for(const s of this.ceu.children) s.scale.setScalar(s.userData.e * T.MathUtils.smoothstep(v, s.userData.n * .75, s.userData.n * .75 + .22) + 1e-4); for(const m of this.ceuM) m.opacity = v; }
    this.k.intensity = 2.7 - 1.35 * v; this.k.color.set('#fff0dc').lerp(new T.Color('#b9ccff'), v); this.b.intensity = 1.5 - .5 * v; this.b.color.set('#ffd2a4').lerp(new T.Color('#8fb0ff'), v); this.h.intensity = .75 - .33 * v; this.s.environmentIntensity = .42 - .17 * v;
    this.el.parentNode.classList.toggle('noite', this.noiteA > 0);
  }
  dar(){ const p = this.cam.position.clone().sub(this.o.target); this.vd = p.length(); this.vp = Math.acos(p.y / this.vd); this.va = Math.atan2(p.x, p.z); this.volta = 1; this.entra = 0; }
}
