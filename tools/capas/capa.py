#!/usr/bin/env python3
"""Capas dos vídeos do app (pedido do Roger, 26/12/2026). Ver LEIA.md.

  python3 capa.py palavra saida.jpg --linhas "Deus nos fez para|*Dominar,*|e não para sermos|dominados" --nome "Roger Oliveira" --foto recorte.png
  python3 capa.py livros  saida.jpg --livro "Título um" --livro "Título dois" --arte oleo --arte porta

Cada comando grava também <saida>-m.jpg, a miniatura das listas (sem texto).
Fontes: npm i @fontsource/outfit em FONTES (padrão /tmp/ft). Precisa de Playwright e do Google Chrome."""
import argparse,base64,html,os,re
from playwright.sync_api import sync_playwright
FT=os.environ.get('FONTES','/tmp/ft')+'/node_modules/@fontsource/outfit/files/outfit-%s-%d-normal.woff2'
b64=lambda p:base64.b64encode(open(p,'rb').read()).decode()
def fontes():
    return ''.join("@font-face{font-family:O;font-weight:%d;src:url(data:font/woff2;base64,%s);unicode-range:%s}"%(w,b64(FT%(s,w)),u)
      for w in (600,700,800,900) for s,u in (('latin','U+0000-00FF,U+2000-206F'),('latin-ext','U+0100-02AF')))
CSS="*{box-sizing:border-box;margin:0}body{width:1280px;height:720px;overflow:hidden;font-family:O;color:#fff;position:relative;-webkit-font-smoothing:antialiased}.a{position:absolute}svg{overflow:visible}"
# cores do fundo da Palavra: escuro (lado do texto), meio, claro, círculo atrás da pessoa, destaque
CORES={'laranja':('#c9252b','#ee4430','#ff7a4d','#ffc83d','#ffd84f'),
       'vinho':('#4d1034','#8c2148','#c8455a','#ff9a5c','#ffd27a'),
       'noite':('#151a3d','#28306f','#4a56b0','#ff7a4d','#ffd84f')}

def palavra(a,mini):
    d,m,c,o,y=CORES[a.cor]
    cor=f'<div class="a" style="inset:0;background:linear-gradient(112deg,{d} 0%,{m} 46%,{c} 100%)"></div>'
    fundo=f'''<svg class="a" style="inset:0" width="1280" height="720"><defs><radialGradient id="g" cx=".42" cy=".34" r=".75"><stop offset="0" stop-color="#fff" stop-opacity=".5"/><stop offset=".55" stop-color="#fff" stop-opacity="0"/></radialGradient></defs>
    <circle cx="18" cy="742" r="250" fill="#fff" opacity=".08"/><g fill="none" stroke="#fff"><circle cx="{a.x}" cy="352" r="372" stroke-width="2" opacity=".28"/><circle cx="{a.x}" cy="352" r="448" stroke-width="2" opacity=".14"/></g>
    <circle cx="{a.x}" cy="352" r="300" fill="{o}"/><circle cx="{a.x}" cy="352" r="300" fill="url(#g)"/></svg>'''
    w=1920*a.escala
    foto=f'<img class="a" src="data:image/png;base64,{b64(a.foto)}" style="width:{w}px;left:{a.x-a.rosto*a.escala}px;bottom:-1px;filter:drop-shadow(0 10px 26px rgba(70,10,10,.34))">'
    if mini:   # só a pessoa e o círculo, aproximados
        return f'{cor}<div class="a" style="width:1280px;height:720px;transform-origin:{a.x}px 720px;transform:translate({640-a.x}px,0) scale(1.06)">{fundo}{foto}</div>'
    L=''.join(f'<div style="font:900 {a.grande}px/.98 O;letter-spacing:-.025em;color:{y};text-transform:uppercase;margin:10px 0 14px -5px">{html.escape(t[1:-1])}</div>' if t[0]=='*' else f'<div style="font:700 {a.letra}px/1.14 O;letter-spacing:-.012em">{html.escape(t)}</div>' for t in a.linhas.split('|'))
    return f'''{cor}{fundo}{foto}<div class="a" id="tx" style="left:64px;top:0;height:600px;display:flex;flex-direction:column;justify-content:center;text-shadow:0 2px 14px rgba(90,10,10,.22);white-space:nowrap">{L}</div>
    <div class="a" id="nm" style="left:64px;bottom:44px;display:flex;align-items:center;gap:16px;font:700 40px/1 O;white-space:nowrap;text-shadow:0 2px 12px rgba(90,10,10,.3)"><i style="width:7px;height:42px;border-radius:9px;background:{y}"></i>{html.escape(a.nome)}</div>'''

# desenhos próprios para as capas dos livros (nunca a capa verdadeira: direito autoral)
ARTE={
'oleoclaro':('#fffaec','#efe3c6','''<defs><linearGradient id="ug" gradientUnits="userSpaceOnUse" x1="0" y1="-24" x2="0" y2="44"><stop offset="0" stop-color="#b3194a"/><stop offset="1" stop-color="#7a0f33"/></linearGradient><linearGradient id="og" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f7c52e"/><stop offset="1" stop-color="#d99a06"/></linearGradient><linearGradient id="fg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ff7a2f"/><stop offset="1" stop-color="#d91f1f"/></linearGradient></defs>
 <g transform="translate(110 74) scale(.9)"><path d="M0-46C20-18 32-2 32 16a32 32 0 0 1-64 0C-32-2-20-18 0-46z" fill="url(#og)"/><path d="M-17 15a17 17 0 0 0 13 17" fill="none" stroke="#fff3c4" stroke-width="6" stroke-linecap="round"/></g>
 <g transform="translate(110 169) scale(.92)"><path d="M4-48c4 20 30 28 30 58a34 34 0 0 1-68 0c0-16 8-24 14-34 3 8 7 12 12 13C-10-24-6-38 4-48z" fill="url(#fg)"/><path d="M2-4c2 10 14 14 14 28a16 16 0 0 1-32 0c0-12 12-16 18-28z" fill="#ffd45e"/></g>
 <g transform="translate(110 268) scale(.95)" fill="url(#ug)"><circle cx="-24" cy="-10" r="13"/><circle cx="0" cy="-10" r="13"/><circle cx="24" cy="-10" r="13"/><circle cx="-12" cy="10" r="13"/><circle cx="12" cy="10" r="13"/><circle cx="0" cy="30" r="13"/><g fill="#fff" opacity=".28"><circle cx="-28" cy="-14" r="3.500"/><circle cx="-4" cy="-14" r="3.500"/><circle cx="20" cy="-14" r="3.500"/><circle cx="-16" cy="6" r="3.500"/><circle cx="8" cy="6" r="3.500"/><circle cx="-4" cy="26" r="3.500"/></g><path d="M0-22c0-10 4-15 11-19" fill="none" stroke="#6b8f2a" stroke-width="6" stroke-linecap="round"/><path d="M6-30c10-9 22-7 28-1-8 8-20 9-28 1z" fill="#7fa636"/></g>'''),
'portaazul':('#2f4f8f','#172a57','''<defs><linearGradient id="lz" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff6dc"/><stop offset="1" stop-color="#ffdf9a"/></linearGradient><linearGradient id="lp" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffdf9a"/><stop offset="1" stop-color="#ffb75c" stop-opacity=".45"/></linearGradient><radialGradient id="hz"><stop offset="0" stop-color="#ffb25e" stop-opacity=".55"/><stop offset="1" stop-color="#ffb25e" stop-opacity="0"/></radialGradient></defs>
 <circle cx="110" cy="160" r="112" fill="url(#hz)"/><g transform="translate(110 172)"><path d="M-46 92h92l40 44h-172z" fill="url(#lp)"/><path d="M-46 92v-122a46 46 0 0 1 92 0v122z" fill="url(#lz)"/><path d="M-46 92v-122a46 46 0 0 1 92 0v122" fill="none" stroke="#f26a21" stroke-width="11" stroke-linejoin="round"/><path d="M46 92v-122c0-14-6-26-15-34l44 20v152z" fill="#f26a21"/><path d="M46 92v-122c0-14-6-26-15-34l6 3c9 8 14 20 14 34v121z" fill="#c44c10"/><circle cx="59" cy="24" r="4.500" fill="#fff6dc"/><path d="M0 46c-16-12-24-21-24-32a13 13 0 0 1 24-7 13 13 0 0 1 24 7c0 11-8 20-24 32z" fill="#f26a21"/></g>'''),
'oleo':('#6d45b8','#3b2272','''<g transform="translate(110 78)"><path d="M0-46C20-18 32-2 32 16a32 32 0 0 1-64 0C-32-2-20-18 0-46z" fill="#fff6d8"/><path d="M-17 15a17 17 0 0 0 13 17" fill="none" stroke="#e0a63a" stroke-width="6" stroke-linecap="round"/></g>
 <g transform="translate(110 172)"><path d="M4-48c4 20 30 28 30 58a34 34 0 0 1-68 0c0-16 8-24 14-34 3 8 7 12 12 13C-10-24-6-38 4-48z" fill="#ff6a3d"/><path d="M2-4c2 10 14 14 14 28a16 16 0 0 1-32 0c0-12 12-16 18-28z" fill="#ffd45e"/></g>
 <g transform="translate(110 262)" fill="#e07bb4"><circle cx="-22" cy="-10" r="13"/><circle cx="0" cy="-10" r="13"/><circle cx="22" cy="-10" r="13"/><circle cx="-11" cy="9" r="13"/><circle cx="11" cy="9" r="13"/><circle cx="0" cy="28" r="13"/><path d="M0-22c0-10 4-15 11-19" fill="none" stroke="#a9d46b" stroke-width="6" stroke-linecap="round"/><path d="M6-30c10-9 22-7 28-1-8 8-20 9-28 1z" fill="#a9d46b"/></g>'''),
'porta':('#f4745c','#cf3f4a','''<g transform="translate(110 172)"><path d="M-46 92v-122a46 46 0 0 1 92 0v122z" fill="#fff0c9"/><path d="M-46 92v-122a46 46 0 0 1 92 0v122" fill="none" stroke="#7d1f35" stroke-width="9" stroke-linejoin="round"/><path d="M46 92v-122c0-14-6-26-15-34l44 20v152z" fill="#a52d40"/><circle cx="55" cy="22" r="4.500" fill="#ffd45e"/><path d="M-46 92h92l34 40h-160z" fill="#ffe29a" opacity=".85"/><path d="M0 46c-16-12-24-21-24-32a13 13 0 0 1 24-7 13 13 0 0 1 24 7c0 11-8 20-24 32z" fill="#e2432e"/></g>'''),
'folha':('#7ec8b1','#2f8f7c','''<g transform="translate(110 165)"><path d="M0 96V-20" stroke="#fff6d8" stroke-width="9" stroke-linecap="round"/><path d="M0 40c-52 0-62-34-62-60 40 0 62 20 62 60zM0 8c50 0 60-34 60-62C22-54 0-30 0 8z" fill="#fff6d8"/></g>'''),
'estrela':('#7f8bea','#3f49b0','''<g transform="translate(110 160)"><path d="M0-82 18-18 82 0 18 18 0 82-18 18-82 0-18-18z" fill="#ffd84f"/><circle cx="58" cy="-70" r="7" fill="#fff"/><circle cx="-60" cy="78" r="9" fill="#fff"/></g>''')}
BARRA={'oleoclaro':'#fff0c4','portaazul':'#ff8a3d','oleo':'#b48cff','porta':'#ff8a72'}   # cor da linha ao lado do título, clara para aparecer no verde
def volume(k,x,y,e,rot,z):
    c,s,d=ARTE[k]
    return f'''<div class="a" style="left:{x}px;top:{y}px;z-index:{z};transform:rotate({rot}deg) scale({e});transform-origin:50% 100%;filter:drop-shadow(0 26px 26px rgba(0,20,18,.42))"><svg width="262" height="356" viewBox="-4 -4 262 356" style="display:block"><defs><linearGradient id="c{k}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{c}"/><stop offset="1" stop-color="{s}"/></linearGradient></defs>
    <path d="M14 0h222a10 10 0 0 1 10 10v326H14z" fill="{s}" style="filter:brightness(.72)"/><path d="M12 326h226v14H18a7 7 0 0 1-6-14z" fill="#fbf4e2"/><path d="M14 331h224M14 336h224" stroke="#d9cdb2" stroke-width="1.500"/><path d="M12 0h222a8 8 0 0 1 8 8v318H12A12 12 0 0 0 0 338V12A12 12 0 0 1 12 0z" fill="url(#c{k})"/><path d="M0 12A12 12 0 0 1 12 0h10v326H12A12 12 0 0 0 0 338z" fill="#000" opacity=".16"/><path d="M26 0v326" stroke="#fff" opacity=".28" stroke-width="2"/><g transform="translate(24 -8)">{d}</g></svg></div>'''
# quebra a linha só depois de vírgula, quando houver
partes=lambda t:' '.join(f'<span style="display:inline-block">{html.escape(x)}</span>' for x in re.split(r'(?<=,) ',t))
def livros(a,mini):
    n=len(a.livro);arte=a.arte or ['oleo','porta','folha','estrela'][:n]
    P={1:[(930,196,1.28,4)],2:[(752,216,1.04,-8),(948,236,1.04,7)],3:[(740,250,.98,-11),(1010,250,.98,11),(872,216,1.08,0)]}[min(n,3)]
    B=''.join(volume(k,*p,i+2) for i,(k,p) in enumerate(zip(arte,P)))
    cor='<div class="a" style="inset:0;background:linear-gradient(118deg,#083a35 0%,#0f5a50 45%,#23927e 100%)"></div>'
    fundo='''<svg class="a" style="inset:0" width="1280" height="720"><circle cx="1000" cy="352" r="300" fill="#ffc83d"/><circle cx="1000" cy="352" r="300" fill="url(#l)"/><defs><radialGradient id="l" cx=".4" cy=".3" r=".8"><stop offset="0" stop-color="#fff" stop-opacity=".5"/><stop offset=".6" stop-color="#fff" stop-opacity="0"/></radialGradient></defs><g fill="none" stroke="#fff" stroke-width="2"><circle cx="1000" cy="352" r="372" opacity=".24"/><circle cx="1000" cy="352" r="448" opacity=".12"/></g><circle cx="18" cy="742" r="250" fill="#fff" opacity=".06"/></svg>'''
    if mini:return f'{cor}<div class="a" style="width:1280px;height:720px;transform-origin:1000px 380px;transform:translate(-360px,-22px) scale(1.12)">{fundo}{B}</div>'
    it=''.join(f'<div style="display:flex;gap:18px;align-items:flex-start"><i style="flex:none;width:7px;align-self:stretch;margin:6px 0;border-radius:9px;background:{BARRA.get(k,ARTE[k][0])}"></i><span style="font:600 {a.letra if a.letra!=60 else 43}px/1.16 O;letter-spacing:-.008em;">{partes(t)}</span></div>' for t,k in zip(a.livro,arte))
    return f'''{cor}{fundo}{B}<div class="a" id="tx" style="left:64px;top:0;width:640px;height:720px;display:flex;flex-direction:column;justify-content:center"><div style="font:900 {a.grande if a.grande!=114 else 102}px/.96 O;letter-spacing:-.025em;margin-left:-4px;white-space:nowrap">INDICAÇÕES<br><span style="color:#ffd84f">DE LIVROS</span></div><div style="display:grid;gap:22px;margin-top:44px;width:590px">{it}</div></div>'''

ap=argparse.ArgumentParser();ap.add_argument('tipo',choices=['palavra','livros']);ap.add_argument('saida')
ap.add_argument('--linhas');ap.add_argument('--nome',default='');ap.add_argument('--foto');ap.add_argument('--cor',default='laranja',choices=CORES)
ap.add_argument('--livro',action='append',default=[]);ap.add_argument('--arte',action='append')
ap.add_argument('--letra',type=int,default=60);ap.add_argument('--grande',type=int,default=114)
ap.add_argument('--x',type=int,default=956,help='centro da pessoa na capa');ap.add_argument('--rosto',type=int,default=1055,help='centro do rosto na foto de 1920 px');ap.add_argument('--escala',type=float,default=.63)
a=ap.parse_args();fn=palavra if a.tipo=='palavra' else livros
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome');pg=b.new_page(viewport={'width':1280,'height':720})
    for mini in (0,1):
        pg.set_content(f'<!doctype html><meta charset="utf-8"><style>{fontes()}{CSS}</style><body>{fn(a,mini)}');pg.evaluate('document.fonts.ready');pg.wait_for_timeout(250)
        out=re.sub(r'\.jpg$','-m.jpg',a.saida) if mini else a.saida
        if mini:
            pg.screenshot(path='/tmp/_m.png',clip={'x':190,'y':0,'width':900,'height':720})
            from PIL import Image;Image.open('/tmp/_m.png').convert('RGB').resize((400,320),Image.LANCZOS).save(out,quality=88,optimize=False)
        else:
            pg.screenshot(path=out,type='jpeg',quality=90)
            print('texto',pg.evaluate("(()=>{const r=e=>{e=document.getElementById(e);if(!e)return;const x=document.createRange();x.selectNodeContents(e);const b=x.getBoundingClientRect();return [b.left,b.top,b.right,b.bottom].map(Math.round)};return [r('tx'),r('nm')]})()"))
    b.close()
