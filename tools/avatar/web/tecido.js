(() => {
const {T, tela, ss, mix, cl} = window.AVATAR, PI = Math.PI;
const lin = h => new T.Color(h);
const tex = (c, cor = true, rep = true) => { const t = new T.CanvasTexture(c); if(cor) t.colorSpace = T.SRGBColorSpace; if(rep) t.wrapS = t.wrapT = T.RepeatWrapping; t.anisotropy = 8; return t; };

/* ===== relevo dos tecidos: quadrados cinza que se repetem ===== */
const pix = (n, f) => { const c = tela(n, n), g = c.getContext('2d'), I = g.createImageData(n, n); for(let y = 0; y < n; y++) for(let x = 0; x < n; x++){ const v = 255 * cl(f(x / n, y / n)), i = (y * n + x) * 4; I.data[i] = I.data[i + 1] = I.data[i + 2] = v; I.data[i + 3] = 255; } g.putImageData(I, 0, 0); return c; };
const frac = x => x - Math.floor(x), rnd = (a, b) => frac(Math.sin(a * 127.1 + b * 311.7) * 43758.5453);
const ruido = (x, y, n) => { const X = Math.floor(x), Y = Math.floor(y), f = x - X, g = y - Y, s = t => t * t * (3 - 2 * t), h = (a, b) => rnd((a % n + n) % n, (b % n + n) % n); return mix(mix(h(X, Y), h(X + 1, Y), s(f)), mix(h(X, Y + 1), h(X + 1, Y + 1), s(f)), s(g)); };
const RELEVO = {
  malha: [.022, .5, (x, y) => { const u = frac(x * 8), v = frac(y * 10 + Math.abs(u - .5) * 1.0), a = 1 - Math.abs(u - .5) * 2; return .35 + .5 * Math.pow(a, .6) * (.55 + .45 * Math.sin(v * PI)); }],
  sarja: [.020, .8, (x, y) => { const s = frac(x * 12 + y * 12); return .30 + .55 * Math.sin(s * PI) + .15 * rnd(Math.floor(x * 48), Math.floor(y * 12)); }],
  linho: [.030, .8, (x, y) => { const a = x * 16, b = y * 16, o = (Math.floor(a) + Math.floor(b)) % 2, u = Math.sin(frac(a) * PI), v = Math.sin(frac(b) * PI), n = .75 + .5 * rnd(o ? Math.floor(b) : Math.floor(a), o); return .15 + .7 * (o ? v : u) * n * (.6 + .4 * (o ? u : v)); }],
  canelado: [.026, 1.6, (x, y) => { const u = frac(x * 4); return Math.pow(Math.sin(u * PI), .7) * (.86 + .14 * Math.sin(frac(y * 14) * PI * 2)); }],
  crespo: [.110, 5.5, (x, y) => { let a = 9; const n = 12, X = x * n, Y = y * n; for(let j = -1; j < 2; j++) for(let i = -1; i < 2; i++){ const cx = Math.floor(X) + i, cy = Math.floor(Y) + j, mx = (cx % n + n) % n, my = (cy % n + n) % n, d = Math.hypot(cx + rnd(mx, my) - X, cy + rnd(my + 7, mx) - Y) * (.8 + .5 * rnd(mx + 3, my + 5)); if(d < a) a = d; } return cl(1 - a * 1.0) * (.74 + .26 * Math.sin(a * 15)); }],
  la: [.060, 1.2, (x, y) => .5 * ruido(x * 24, y * 24, 24) + .3 * ruido(x * 48, y * 48, 48) + .2 * ruido(x * 12, y * 12, 12)],
  couro: [.085, 1.0, (x, y) => { let a = 9, b = 9; const n = 18, X = x * n, Y = y * n; for(let j = -1; j < 2; j++) for(let i = -1; i < 2; i++){ const cx = Math.floor(X) + i, cy = Math.floor(Y) + j, mx = (cx % n + n) % n, my = (cy % n + n) % n, d = Math.hypot(cx + rnd(mx, my) - X, cy + rnd(my + 7, mx) - Y); if(d < a){ b = a; a = d; } else if(d < b) b = d; } return .25 + .75 * cl((b - a) * 2.6) * (.85 + .15 * ruido(x * 40, y * 40, 40)); }],
  lona: [.016, .7, (x, y) => { const a = x * 12, b = y * 12, o = (Math.floor(a) + Math.floor(b)) % 2; return .2 + .7 * (o ? Math.sin(frac(b) * PI) : Math.sin(frac(a) * PI)); }],
  palha: [.050, 2.2, (x, y) => { const a = x * 10, b = y * 10, o = (Math.floor(a) + Math.floor(b)) % 2; return .1 + .85 * Math.pow(o ? Math.sin(frac(b) * PI) : Math.sin(frac(a) * PI), .5) * (.7 + .3 * (o ? Math.sin(frac(a) * PI) : Math.sin(frac(b) * PI))); }],
  trico: [.150, 5, (x, y) => { const u = frac(x * 2), k = frac(y * 4), c = Math.abs(u - .5); let h = .22; if(c < .23){ const s = (u - .5) / .23, w = Math.sin(k * 2 * PI) * .5; const a = 1 - Math.min(1, Math.abs(s - w) / .52), b = 1 - Math.min(1, Math.abs(s + w) / .52); h = .30 + .62 * Math.max(Math.sqrt(a) * (Math.cos(k * 2 * PI) > 0 ? 1 : .82), Math.sqrt(b) * (Math.cos(k * 2 * PI) > 0 ? .82 : 1)); } else { const r = frac((c - .23) / .27 * 2.0); h = .20 + .34 * Math.sin(r * PI); } return h * (.90 + .10 * Math.sin((y * 44 + Math.abs(frac(x * 26) - .5) * 1.4) * 2 * PI)); }],
};
const RT = {}, relevo = k => RT[k] || (RT[k] = tex(pix(k === 'trico' || k === 'couro' || k === 'crespo' ? 512 : 256, RELEVO[k][2]), false));

/* ===== materiais ===== */
const TIPO = { pele: {roughness: .52, sheen: .30, sheenRoughness: .55, sheenColor: lin('#ff9a78'), specularIntensity: .45}, cabelo: {roughness: .46, specularIntensity: .75, sheen: .35, sheenRoughness: .35, sheenColor: lin('#ffffff').multiplyScalar(.22)}, cilio: {roughness: .6}, curto: {roughness: 1, specularIntensity: .10, sheen: .25, sheenColor: lin('#ffffff').multiplyScalar(.12)}, crespo: {roughness: .96, specularIntensity: .22, sheen: .45, sheenRoughness: .6, sheenColor: lin('#ffffff').multiplyScalar(.16), r: 'crespo'},
  malha: {roughness: .93, sheen: .55, sheenRoughness: .55, sheenColor: lin('#ffffff').multiplyScalar(.30), specularIntensity: .25, r: 'malha'}, canelado: {roughness: .95, sheen: .5, sheenColor: lin('#ffffff').multiplyScalar(.28), specularIntensity: .2, r: 'canelado'},
  sarja: {roughness: .88, sheen: .30, sheenRoughness: .6, sheenColor: lin('#ffffff').multiplyScalar(.22), specularIntensity: .28, r: 'sarja'}, linho: {roughness: .94, sheen: .35, sheenColor: lin('#ffffff').multiplyScalar(.25), specularIntensity: .2, r: 'linho'}, algodao: {roughness: .82, sheen: .35, sheenRoughness: .5, sheenColor: lin('#ffffff').multiplyScalar(.24), specularIntensity: .3, r: 'lona'},
  la: {roughness: 1, sheen: .8, sheenRoughness: .6, sheenColor: lin('#fff4e6').multiplyScalar(.45), specularIntensity: .12, r: 'la'}, trico: {roughness: 1, sheen: .8, sheenRoughness: .6, sheenColor: lin('#fff4e6').multiplyScalar(.40), specularIntensity: .12, r: 'trico'},
  seda: {roughness: .42, sheen: .5, sheenRoughness: .35, sheenColor: lin('#ffffff').multiplyScalar(.38), specularIntensity: .6}, tactel: {roughness: .60, sheen: .3, sheenColor: lin('#ffffff').multiplyScalar(.25), specularIntensity: .45, r: 'lona'}, nylon: {roughness: .46, specularIntensity: .6, clearcoat: .12, clearcoatRoughness: .5},
  couro: {roughness: .50, specularIntensity: .7, r: 'couro'}, verniz: {roughness: .28, clearcoat: .8, clearcoatRoughness: .18}, camurca: {roughness: 1, sheen: .6, sheenColor: lin('#ffffff').multiplyScalar(.35), specularIntensity: .1, r: 'la'}, lona: {roughness: .92, specularIntensity: .25, r: 'lona'}, borracha: {roughness: .72, specularIntensity: .4}, palha: {roughness: .85, specularIntensity: .3, r: 'palha'},
  ouro: {metalness: 1, roughness: .24, envMapIntensity: 1.5}, prata: {metalness: 1, roughness: .20, envMapIntensity: 1.5}, plast: {roughness: .28, clearcoat: .6, clearcoatRoughness: .2}, fosco: {roughness: .6}, madeira: {roughness: .7}, perola: {roughness: .22, clearcoat: 1, sheen: 1, sheenColor: lin('#ffdfe8').multiplyScalar(.5)}, papel: {roughness: .9}, tela: {roughness: .34, emissive: lin('#3fb8ff'), emissiveIntensity: .55}, chama: {roughness: 1, specularIntensity: 0}, barro: {roughness: .88, specularIntensity: .25, r: 'la'}, gema: {roughness: .06, clearcoat: 1, envMapIntensity: 1.7},
  lente: {roughness: .05, clearcoat: 1, clearcoatRoughness: .02, envMapIntensity: 1.6}, vidro: {roughness: .04, transparent: true, opacity: .16, clearcoat: 1, envMapIntensity: 2} };
/* o: t tipo, c cor, map estampa repetida (com .lado, em unidades do corpo), fr e co desenho da frente e das costas {t, x, y, w, h}, pt costura da barra {c, d:[distâncias], p passo}, tom força do claro e escuro */
function material(o){ const {r, ...B} = TIPO[o.t] || TIPO.malha, m = new T.MeshPhysicalMaterial({...B, ...(o.x || {})}); m.color.set(o.c || '#ffffff'); const U = m.userData.u = {uCo: {value: new T.Vector4(-1, 9, -9, -9)}, uTom: {value: o.tom ?? .5}, uAp: {value: 0}, uMv: {value: new T.Vector4(0, 0, 0, 1)}, uTk: {value: new T.Vector4(0, 1, 0, 9)}, uLd: {value: new T.Vector4(9, 0, 0, 0)}, uHC: {value: new T.Vector4(...(o.hc || [0, 9, 0]), o.fe ? 1 : 0)}}; if(o.map){ m.map = o.map; if(o.t === 'tela'){ m.emissiveMap = o.map; m.emissive.set('#ffffff'); m.emissiveIntensity = .70; } } if(r && !o.semR){ m.bumpMap = relevo(r); m.bumpScale = RELEVO[r][1] * (o.rel || 1); }
  const pele = o.t === 'pele', D = m.defines = {...m.defines}; if(o.fr){ D.FRENTE = 1; U.uFr = {value: o.fr.t}; U.uFq = {value: new T.Vector4(o.fr.x || 0, o.fr.y, 1 / o.fr.w, 1 / o.fr.h)}; } if(o.co){ D.COSTAS = 1; U.uCt = {value: o.co.t}; U.uCq = {value: new T.Vector4(o.co.x || 0, o.co.y, 1 / o.co.w, 1 / o.co.h)}; }
  if(o.pt){ D.PONTO = 1; U.uPc = {value: lin(o.pt.c)}; U.uPd = {value: new T.Vector3(o.pt.d[0], o.pt.d[1] ?? -9, o.pt.p || .011)}; } if(pele) D.PELE = 1; if(o.cab){ D.CABELO = 1; U.uCh = {value: new T.Vector4(0, 1, 0, 0)}; U.uCm = {value: new T.Vector4(0, 0, 0, 0)}; } if(o.t === 'curto'){ D.CURTO = 1; U.uPl = {value: lin(o.pele || '#c98f62')}; } if(o.luz) U.uLuz = {value: o.luz};
  m.onBeforeCompile = s => { Object.assign(s.uniforms, U); const eR = r ? 1 / RELEVO[r][0] : 1, eM = o.map ? 1 / (o.lado || .16) : 1;
    s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nattribute vec4 aA;attribute float aC;attribute vec3 aG;varying float vEs;varying vec4 vA;varying vec3 vR;varying vec3 vRn;centroid varying float vC;varying vec2 vM;uniform float uAp;uniform vec4 uMv;uniform vec4 uTk;\n#ifdef CABELO\nuniform vec4 uCh;uniform vec4 uCm;uniform vec4 uHC;\n#endif').replace('#include <uv_vertex>', `#include <uv_vertex>\nvA=aA;vR=position;vRn=normal;vC=aC;vM=uv;\n#ifdef USE_MAP\nvMapUv=uv*${eM.toFixed(4)};\n#endif\n#ifdef USE_EMISSIVEMAP\nvEmissiveMapUv=uv*${eM.toFixed(4)};\n#endif\n#ifdef USE_BUMPMAP\nvBumpMapUv=uv*${eR.toFixed(4)};\n#endif`).replace('#include <begin_vertex>', '#include <begin_vertex>\n{vec3 rd=normalize(vec3(position.x/.0225,1e-5,(position.z-.004)/.0130)),r2=normalize(position-vec3(clamp(position.x,-.09,.09)*.8,1.05,0.)+1e-5);float al=smoothstep(1.03,1.11,position.y),br=aC>9.9?1.-smoothstep(0.,.3,aC-10.):1.;rd=normalize(mix(rd,r2,al));if(uAp<0.)transformed-=objectNormal*uAp;else transformed-=rd*uAp*br*(1.-.5*al);if(aC<9.9)transformed-=rd*uTk.z*clamp((position.y-uTk.x)/(uTk.y-uTk.x),0.,1.)*clamp((uTk.w-position.y)/.09,0.,1.);}transformed+=uMv.xyz*clamp((1.250-position.y)/.085,0.,1.)*step(0.,position.z*uMv.w);\n#ifdef CABELO\nif(uCm.x>0.){vec3 u=position-uHC.xyz,q=u-vec3(0.,.052,-.022),R=vec3(.216,.222,.228)+uCm.w;float d=dot(u,uCh.xyz)-uCh.w,f=uCm.x<1.5?max(0.,-d):max(0.,abs(d)-uCm.z);if(uCm.x>2.5)f=max(f,.05-u.y);if(uCm.x>4.5){float o=length(u.yz-vec2(-.008,-.006));if(o<.10&&abs(u.x)>.10){float lx=.222+max(0.,o-.056)*1.6;if(abs(u.x)>lx)transformed.x=uHC.x+sign(u.x)*lx;}}float e=length(q/R),lim=1.+f*uCm.y;if(uCm.x>3.5&&uCm.x<4.5){lim=1.;vec2 c=(u.xz+vec2(0.,.045))/(.240+.03*clamp(-u.y/.35,0.,1.)+uCm.w);e=u.y>.02?e:length(c);if(e>1.&&u.y<=.02){transformed.xz-=(u.xz+vec2(0.,.045))*(1.-1./e);e=0.;}transformed.y=max(transformed.y,uHC.y-.335);}if(e>lim)transformed+=q*(lim/e-1.);}\n#endif');
    s.fragmentShader = s.fragmentShader.replace('#include <common>', `#include <common>
varying float vEs;varying vec4 vA;varying vec3 vR;varying vec3 vRn;centroid varying float vC;varying vec2 vM;uniform vec4 uCo;uniform vec4 uLd;uniform float uTom;uniform vec4 uHC;
#ifdef FRENTE\nuniform sampler2D uFr;uniform vec4 uFq;\n#endif\n#ifdef COSTAS\nuniform sampler2D uCt;uniform vec4 uCq;\n#endif\n#ifdef PONTO\nuniform vec3 uPc;uniform vec3 uPd;\n#endif\n#ifdef CURTO\nuniform vec3 uPl;float gDn;\n#endif`)
      .replace('#include <clipping_planes_fragment>', '#include <clipping_planes_fragment>\nif(vC>9.9?vC-10.<uCo.x:(vC<1.45&&((vC>uCo.y&&vC<uCo.z)||vC<uCo.w)))discard;\nif(uLd.w>0.&&vC<9.9&&abs(vR.x)>uLd.x&&vR.y>uLd.y&&vR.y<uLd.z)discard;')
      .replace('#include <color_fragment>', `#include <color_fragment>
{vec3 c=diffuseColor.rgb;float ao=vA.x;
#ifdef PELE
if(vR.y>uHC.y-.34){vec3 q=vR-uHC.xyz;float ax=abs(q.x),fe=uHC.w,fr=smoothstep(.02,.10,q.z);
float ru=.95*exp(-(pow((ax-.122)/.046,2.)+pow((q.y+.074)/.036,2.)))+.50*exp(-(pow(q.x/.028,2.)+pow((q.y+.052)/.028,2.)))*step(.19,q.z);ru=ru*fr+.8*smoothstep(.200,.232,ax)*smoothstep(.075,.055,abs(q.y+.01))*smoothstep(.06,.04,abs(q.z+.01));c=mix(c,c*vec3(1.05,.70,.62),min(1.,ru)*.60);
float s=min(ax/.066,1.15),l=-.1235+.0180*s*s,k=min(1.,ax/.066),up=l+.0172*(1.-.70*k*k)-.0024*exp(-ax*ax/.000098),dn=l-.0212*(1.-.72*k*k),lb=smoothstep(up+.0013,up-.0013,q.y)*smoothstep(dn-.0020,dn+.0020,q.y)*smoothstep(.0705,.0655,ax)*step(.12,q.z);
c=mix(c,c*mix(vec3(.93,.62,.60),vec3(.98,.50,.52),fe),lb*.9);c=mix(c,c*vec3(.36,.22,.22),exp(-pow((q.y-l)/.0021,2.))*smoothstep(.074,.060,ax)*step(.12,q.z)*.85);}
c*=mix(vec3(.62,.44,.40),vec3(1.),smoothstep(0.,1.,ao));
#else
#ifdef FRENTE
{vec2 q=(vR.xy-uFq.xy)*uFq.zw+.5;if(q.x>0.&&q.x<1.&&q.y>0.&&q.y<1.&&vRn.z>.0){vec4 f=texture2D(uFr,q);c=mix(c,f.rgb,f.a*smoothstep(.02,.22,vRn.z));}}
#endif
#ifdef COSTAS
{vec2 q=(vec2(-vR.x,vR.y)-uCq.xy)*uCq.zw+.5;if(q.x>0.&&q.x<1.&&q.y>0.&&q.y<1.&&vRn.z<.0){vec4 f=texture2D(uCt,q);c=mix(c,f.rgb,f.a*smoothstep(.02,.22,-vRn.z));}}
#endif
#ifdef PONTO
{float a=min(abs(vM.y-uPd.x),abs(vM.y-uPd.y)),w=fwidth(vM.y),l=smoothstep(.0011+w,.0007,a)*smoothstep(.12,.22,abs(fract(vM.x/uPd.z)-.5)*2.);c=mix(c,uPc,l*.9);}
#endif
#ifdef CURTO
{vec3 g=vR*430.;float n=fract(sin(dot(floor(g),vec3(12.9,78.2,37.7)))*43758.5),w=clamp(1.6-fwidth(g.x)-fwidth(g.y),0.,1.);gDn=clamp((vA.y-.10)/.86,0.,1.);if(gDn<.015)discard;gDn=clamp(gDn*(1.+(n-.5)*.60*w),0.,1.);c=mix(uPl,c,gDn);}
#else
c*=1.+(vA.y-.5)*2.*uTom;
#endif
#ifdef CURTO
c*=mix(.82,1.,smoothstep(0.,1.,ao));
#else
c*=mix(vec3(.40,.36,.42),vec3(1.),smoothstep(0.,1.,ao));
#endif
#endif
diffuseColor.rgb=c;}`);
    /* axila com o braço erguido: o pano estica entre o tronco e a manga e a normal de repouso não vale mais. aG diz para onde cresce o peso do braço; com ela sai a normal certa, e o relevo some onde o pano está esticado */
    s.vertexShader = s.vertexShader.replace('#include <skinnormal_vertex>', `#include <skinnormal_vertex>
vEs=0.;
#ifdef USE_SKINNING
if(dot(aG,aG)>1e-3){vec4 p4=vec4(position,1.);vec3 xa=vec3(0.),xt=vec3(0.),q;float a=0.;
#define BRACO(k) ((k>5.5&&k<10.5)||(k>11.5&&k<16.5))
#define SOMA(B,k,w) q=(B*p4).xyz*w;if(BRACO(k)){xa+=q;a+=w;}else xt+=q;
SOMA(boneMatX,skinIndex.x,skinWeight.x) SOMA(boneMatY,skinIndex.y,skinWeight.y) SOMA(boneMatZ,skinIndex.z,skinWeight.z) SOMA(boneMatW,skinIndex.w,skinWeight.w)
if(a>.004&&a<.996){vec3 d=xa/a-xt/(1.-a);mat3 J=mat3(skinMatrix)+outerProduct(d,aG);objectNormal=cross(J[1],J[2])*normal.x+cross(J[2],J[0])*normal.y+cross(J[0],J[1])*normal.z;vEs=length(d)*length(aG);}}
#endif`);
    s.fragmentShader = s.fragmentShader.replace('#include <normal_fragment_begin>', '#include <normal_fragment_begin>\nvec3 nSem=normal;').replace('#include <normal_fragment_maps>', '#include <normal_fragment_maps>\nnormal=normalize(mix(normal,nSem,smoothstep(.45,1.5,vEs)));');
    /* onde o corte some, o tom tem de ser o mesmo da pele */
    if(o.t === 'curto') s.fragmentShader = s.fragmentShader.replace('#include <roughnessmap_fragment>', '#include <roughnessmap_fragment>\nroughnessFactor=mix(.52,1.,min(1.,gDn*3.));').replace('#include <emissivemap_fragment>', '#include <emissivemap_fragment>\ntotalEmissiveRadiance+=diffuseColor.rgb*vec3(.085,.030,.018)*(1.-gDn);');
    if(o.t === 'chama') s.fragmentShader = s.fragmentShader.replace('#include <emissivemap_fragment>', '#include <emissivemap_fragment>\ntotalEmissiveRadiance=mix(vec3(.92,.60,.10),vec3(.95,.20,.015),smoothstep(.15,1.,vA.y));diffuseColor.rgb=vec3(.02);'); if(pele) s.fragmentShader = s.fragmentShader.replace('#include <emissivemap_fragment>', '#include <emissivemap_fragment>\ntotalEmissiveRadiance+=diffuseColor.rgb*vec3(.085,.030,.018);'); };
  m.customProgramCacheKey = () => [o.t, !!o.cab, pele, !!o.fr, !!o.co, !!o.pt, !!o.map, o.lado || 0, r].join(); return m; }

/* íris: polo da esfera na frente */
function olho(cor){ const c = tela(512, 256), g = c.getContext('2d'), I = g.createImageData(512, 256), k = new T.Color(cor), R = [k.r, k.g, k.b].map(x => Math.pow(x, 1 / 2.2)); for(let b = 0; b < 256; b++) for(let a = 0; a < 512; a++){ const t = PI * b / 255, f = 2 * PI * a / 512, q = t / .66; let p; const bd = ss(1.06, .97, q);
    { const s = cl((q - .42) / .58), rai = .5 + .5 * Math.sin(f * 46 + Math.sin(f * 9) * 2), z = (.70 + .75 * s * (.72 + .28 * rai)) * (Math.sin(f) < -.15 ? 1.22 : .88) * (1 - .62 * ss(.80, 1.0, q)); p = R.map(x => x * z); const pu = ss(.40, .46, q); p = p.map((x, i) => mix([.035, .025, .03][i], x, pu)); }
    const br = [.955, .945, .935], som = .80 + .20 * ss(1.0, 1.5, q); p = p.map((x, i) => mix(br[i] * som, x, bd)); const i = (b * 512 + a) * 4; for(let j = 0; j < 3; j++) I.data[i + j] = 255 * cl(p[j]); I.data[i + 3] = 255; } g.putImageData(I, 0, 0); const x = new T.CanvasTexture(c); x.colorSpace = T.SRGBColorSpace; x.generateMipmaps = false; x.minFilter = 1006; x.anisotropy = 4;
  return new T.MeshPhysicalMaterial({map: x, roughness: .10, clearcoat: 1, clearcoatRoughness: .02, envMapIntensity: .55}); }

Object.assign(window.AVATAR, {material, olho, tex, lin, relevo, TIPO, RELEVO, ruido, rnd, pix});
})();
