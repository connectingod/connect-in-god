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
    ouro: {metalness: 1, roughness: .26, envMapIntensity: 1.9}, gema: {roughness: .08, clearcoat: 1, envMapIntensity: 1.6}, olho: {roughness: .08, clearcoat: 1}, piso: {roughness: .20, clearcoat: .5}, escuro: {roughness: .6}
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
    s.add(new T.HemisphereLight('#dfeaff', '#8a6a50', .75));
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
    if(this.g) this.s.remove(this.g); const g = this.g = new T.Group(), corpo = this.corpo = new T.Group(); g.add(corpo); this.piscas = []; this.funda = null; this.fogo = null; this.luzF = null;
    cabeca.value.set(...M.olhos[0]).add(new T.Vector3(...M.olhos[1])).multiplyScalar(.5).addScaledVector(new T.Vector3(...M.frente), .02);
    for(const p of M.partes){ const m = new T.Mesh(p.geo, mat(p.m)); const chao = /^(base|capim|flores|pedras|piso\d|rejunte|la|cara|olhol|galhos|folhas)$/.test(p.n);
      m.castShadow = p.m !== 'fogo' && !/^(base|piso|rejunte|flores)/.test(p.n); m.receiveShadow = p.m !== 'fogo';
      if(/^pisca/.test(p.n)){ m.visible = false; this.piscas.push(m); corpo.add(m); }
      else if(p.n === 'funda' || p.n === 'pedra0'){ if(!this.funda){ this.funda = new T.Group(); this.funda.position.set(...M.mao); corpo.add(this.funda); } m.position.set(-M.mao[0], -M.mao[1], -M.mao[2]); this.funda.add(m); }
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
    if(Math.abs(brilho.value - this.alvoB) > .002){ brilho.value += (this.alvoB - brilho.value) * Math.min(1, dt * 3); this.halo.material.opacity = brilho.value * 2.4; this.pede(); }
    if(!quieto){ this.corpo.scale.y = 1 + .0022 * Math.sin(t * 1.7); this.pede(); const p = t > this.pisca && t < this.pisca + .13; for(const m of this.piscas) m.visible = p; if(t > this.pisca + .13) this.pisca = t + 2.2 + Math.random() * 3.4;
      if(this.fogo){ const f = 1 + .05 * Math.sin(t * 9) + .035 * Math.sin(t * 15.3); this.fogo.scale.set(1, f, 1); this.fogo.position.x = .004 * Math.sin(t * 7); this.luzF.intensity = .5 + .16 * Math.sin(t * 11) + .1 * Math.sin(t * 17); } }
    const az = Math.atan2(this.cam.position.x - this.o.target.x, this.cam.position.z - this.o.target.z); if(this.azL === undefined || Math.abs(az - this.azL) > .02 || sombra){ this.azL = az; const p = (l, a, y, r) => { l.position.set(Math.sin(az + a) * r, y, Math.cos(az + a) * r); l.target.position.set(0, .95, 0); }; p(this.k, .62, 4.0, 3.2); p(this.b, 3.5, 3.0, 3.2); this.r.shadowMap.needsUpdate = true; this.pede(); }
    if(this.sujo){ this.sujo = false; this.r.render(this.s, this.cam); }
  }
  dar(){ const p = this.cam.position.clone().sub(this.o.target); this.vd = p.length(); this.vp = Math.acos(p.y / this.vd); this.va = Math.atan2(p.x, p.z); this.volta = 1; this.entra = 0; }
}
