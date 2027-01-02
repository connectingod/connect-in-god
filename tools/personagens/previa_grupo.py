# previa_grupo.py "<título>" id1,id2,... : monta em grupo/ uma página só com um grupo (3D, botão, versículos e o que é imaginação), para mostrar ao Roger antes de pôr no jogo. Rodar na pasta de trabalho, depois de testa.py, e publicar os arquivos como artefato privado
import json,re,os,shutil,sys
T,IDS=sys.argv[1],sys.argv[2].split(',');h=open('site/index.html').read();P={p['id']:p for p in json.loads(re.search(r'id="dados">(.*?)</script>',h,re.S).group(1))};L=[]
shutil.rmtree('grupo',ignore_errors=True);os.makedirs('grupo')
for q in IDS:
    p={k:v for k,v in P[q].items() if k!='svg'};p['tam']=os.path.getsize(f'site/{q}.bin');m=re.search(r'\[data-p=%s\]\{--chao:light-dark\((#\w+),(#\w+)\);--chao2:light-dark\((#\w+),(#\w+)\)\}'%q,h);p['cor']=m.groups();L.append(p)
    for e in('.bin','.webp'):shutil.copyfile('site/'+q+e,'grupo/'+q+e)
    a=re.search(r'\b%s\(\)\{ if\(!palco\.%s\) palco\.%s = ([\d.]+); \}'%((p['at'],)*3),h);p['dur']=float(a[1])
shutil.copyfile('site/cena.js','grupo/cena.js');nomes=[p['nome'] for p in L];lista=', '.join(nomes[:-1])+' e '+nomes[-1]
css=''.join('[data-p=%s]{--chao:light-dark(%s,%s);--chao2:light-dark(%s,%s)}'%((p['id'],)+tuple(p.pop('cor'))) for p in L)
open('grupo/index.html','w').write('''<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="utf-8"><title>'''+T+'''</title>
<meta name="claude:search" content="Prévia de bonecos bíblicos em miniatura 3D: '''+lista+'''. A pessoa escolhe um deles, gira com o dedo, toca no botão para ver a cena e lê os versículos de onde o desenho veio. São personagens do jogo Quem sou eu?, mostrados antes de entrar nele.">
<meta name="viewport" content="width=device-width,initial-scale=1">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Literata:ital@0;1&family=Outfit:wght@400;500;600;700;800&display=swap">
<style>
:root{color-scheme:light dark;--bg:light-dark(#fff8f3,#16111a);--card:light-dark(#fff,#221b27);--ink:light-dark(#1d1724,#f7f1f5);--mute:light-dark(#625868,#b9abba);--line:light-dark(#f0e2da,#352a3a);--hot:#d8401f;--chao:light-dark(#bcd9ee,#1c3448);--chao2:light-dark(#e4f1f8,#122230)}
:root[data-theme=light]{color-scheme:light}:root[data-theme=dark]{color-scheme:dark}
'''+css+'''
*{box-sizing:border-box;min-width:0}body{margin:0;background:var(--bg);color:var(--ink);font:400 17px/1.5 Outfit,system-ui,sans-serif;overflow-x:clip}
h1,h2,p{margin:0}button{font:inherit;color:inherit;cursor:pointer;-webkit-tap-highlight-color:transparent}:focus-visible{outline:3px solid #ffc83a;outline-offset:3px}
main{max-width:760px;margin:0 auto;padding:0 18px 56px}h2{font:800 24px/1.15 Outfit,sans-serif;letter-spacing:-.02em;margin:36px 0 14px}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style></head><body data-p="'''+IDS[0]+'''">
<style>
.st{position:relative;height:min(66svh,720px);min-height:430px;background:linear-gradient(180deg,var(--chao),var(--chao2));overflow:hidden}
.st h1,.st .sub{position:absolute;left:0;right:0;padding:0 18px;text-align:center;pointer-events:none;z-index:1;transition:opacity .25s}.perto h1,.perto .sub{opacity:0!important}
.st h1{top:18px;font:800 clamp(36px,10.5vw,54px)/1 Outfit,sans-serif;letter-spacing:-.035em}.st .sub{top:calc(24px + clamp(36px,10.5vw,54px));font-size:16px;font-weight:500;opacity:.82}
#palco{position:absolute;inset:0}#palco canvas{display:block;touch-action:pan-y!important;cursor:grab}.foto{position:absolute;left:0;right:0;bottom:0;margin:auto;height:80%}
.carga{position:absolute;left:50%;bottom:44%;width:180px;margin-left:-90px;text-align:center;font-weight:600}.carga i{display:block;height:6px;margin-top:10px;border-radius:9px;background:rgba(128,118,130,.3);overflow:hidden}.carga i::after{content:"";display:block;height:100%;width:calc(var(--n,0)*100%);background:var(--hot);border-radius:9px}.carga[hidden]{display:none}
.lin{display:flex;align-items:center;justify-content:space-between;gap:14px;padding:14px 0;min-height:76px}.dica{font-size:15px;line-height:1.35;color:var(--mute)}
.acao{flex:none;min-height:48px;padding:0 20px;border:0;border-radius:999px;background:var(--hot);color:#fff;font-weight:700}
.esc{display:grid;grid-template-columns:repeat('''+str(len(L))+''',minmax(0,1fr));gap:6px}@media (max-width:370px){.esc{grid-template-columns:repeat(3,minmax(0,1fr))}}.esc button{border:2px solid transparent;border-radius:16px;background:var(--card);padding:0 0 8px;overflow:hidden;font-weight:600;letter-spacing:-.02em;font-size:clamp(13px,2.4vw,16px);box-shadow:0 1px 0 var(--line)}
.esc img{display:block;width:100%;height:auto;aspect-ratio:1;object-fit:cover;object-position:50% 8%;margin-bottom:6px}.esc [aria-pressed=true]{border-color:var(--hot)}
</style>
<header class="st"><h1 id="nome"></h1><p class="sub" id="sub"></p><div id="palco"></div><div class="carga" id="carga" role="status">Carregando<i></i></div></header>
<main>
<div class="lin"><p class="dica" id="dica">Arraste para girar. Use dois dedos para aproximar.</p><button class="acao" id="acao" type="button" hidden></button></div>
<div class="esc" id="esc" role="group" aria-label="Escolher personagem"></div>
<style>
.bib div{padding:14px 0;border-top:1px solid var(--line)}.bib div:first-child{border-top:0;padding-top:0}.bib b{display:block;font-weight:700;font-size:18px}.bib q{display:block;font:italic 17px/1.55 Literata,Georgia,serif;margin-top:3px}.bib small{display:block;margin-top:4px;font-size:14px;color:var(--mute)}
.im{margin-top:6px;padding:14px 16px;border-radius:16px;background:var(--card);color:var(--mute);font-size:16px}.im b{color:var(--ink)}
</style>
<h2>O que vem da Bíblia</h2><div class="bib" id="bib"></div><p class="im"><b>O resto é imaginação.</b> <span id="im"></span></p>
</main>
<script type="importmap">{"imports":{"three":"https://cdn.jsdelivr.net/npm/three@0.188.0/build/three.module.js","three/addons/":"https://cdn.jsdelivr.net/npm/three@0.188.0/examples/jsm/"}}</script>
<script type="application/json" id="dados">'''+json.dumps(L,ensure_ascii=False)+'''</script>
<script type="module">
const P = JSON.parse(document.getElementById('dados').textContent), $ = i => document.getElementById(i), esc = s => String(s).replace(/[&<>"']/g, c => '&#' + c.charCodeAt(0) + ';');
let atual = '', palco = null, mod = null; const cache = {};
$('esc').innerHTML = P.map(p => `<button type="button" data-id="${p.id}" aria-pressed="false"><img src="${p.id}.webp" alt="" width="480" height="540">${esc(p.nome)}</button>`).join('');
function foto(p){ $('carga').hidden = true; $('palco').innerHTML = `<img class="foto" src="${p.id}.webp" alt="${esc(p.alt)}">`; $('dica').textContent = 'O 3D não abriu neste aparelho. Esta é a imagem do personagem.'; }
async function vai(id){
  if(id === atual) return; atual = id; const p = P.find(x => x.id === id); document.body.dataset.p = id; $('nome').textContent = p.nome; $('sub').textContent = p.sub;
  document.querySelectorAll('#esc button').forEach(b => b.setAttribute('aria-pressed', b.dataset.id === id));
  $('bib').innerHTML = p.b.map(b => `<div><b>${esc(b[0])}</b><q>${esc(b[1])}</q><small>${esc(b[2])}, Bíblia Livre</small></div>`).join(''); $('im').textContent = p.im; $('acao').hidden = true;
  if(mod === false) return foto(p);
  try{
    if(!cache[id]){ $('carga').hidden = false; $('carga').style.setProperty('--n', 0); }
    if(!mod){ mod = await import('./cena.js'); palco = new mod.Palco($('palco')); }
    cache[id] ||= mod.baixa(id + '.bin#' + p.tam, n => { if(atual === id) $('carga').style.setProperty('--n', n); });
    const M = await cache[id]; if(atual !== id) return; $('carga').hidden = true; palco.mostra(M, p); palco.r.domElement.setAttribute('aria-label', p.alt); $('acao').textContent = p.acao; $('acao').hidden = false;
  }catch(e){ console.error(e); cache[id] = null; if(!palco) mod = false; if(atual === id) foto(p); }
}
$('esc').addEventListener('click', e => { const b = e.target.closest('button'); if(b){ vai(b.dataset.id); scrollTo({top: 0, behavior: 'smooth'}); } });
$('acao').addEventListener('click', () => { const p = P.find(x => x.id === atual); if(palco && !palco[p.at]) palco[p.at] = p.dur; scrollTo({top: 0, behavior: 'smooth'}); });
vai(P[0].id);
</script></body></html>
''')
print(sum(os.path.getsize('grupo/'+f) for f in os.listdir('grupo'))//1024,'KB em',len(os.listdir('grupo')),'arquivos')
