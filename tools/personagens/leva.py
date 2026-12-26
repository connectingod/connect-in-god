# leva.py <pasta de trabalho> : leva os personagens prontos para a pasta personagens/ do app (rodar na raiz do repositório)
# Faz visor.js (a partir de site/cena.js), dados.js (a partir de site/index.html), copia <id>.bin e <id>.webp e cria as miniaturas m/<id>.webp da galeria
import json,os,re,shutil,sys
from PIL import Image
W=sys.argv[1].rstrip('/')+'/site/';D='personagens/';os.makedirs(D+'m',exist_ok=True)
s=open(W+'cena.js').read()
for l in ("import * as T from 'three';\n","import {OrbitControls} from 'three/addons/controls/OrbitControls.js';\n","import {RoomEnvironment} from 'three/addons/environments/RoomEnvironment.js';\n"):
    assert s.count(l)==1,l;s=s.replace(l,'')
s=s.replace('export async function baixa','async function baixa').replace('export class Palco','class Palco');assert 'export ' not in s
open(D+'visor.js','w').write("/* Visor dos personagens em 3D. Gerado por tools/personagens/leva.py a partir de tools/personagens/site/cena.js: mudar lá e gerar de novo */\n(() => {\nconst T = window.THREE, {OrbitControls, RoomEnvironment} = T;\n"+s.strip()+"\nwindow.PERS3D = {baixa, Palco};\n})();\n")
h=open(W+'index.html').read();P=json.loads(re.search(r'id="dados">(.*?)</script>',h,re.S).group(1));O={}
for p in P:
    q=p['id'];c=re.search(r'\[data-p=%s\]\{--chao:light-dark\((#\w+),(#\w+)\);--chao2:light-dark\((#\w+),(#\w+)\)\}'%q,h);c=c.groups() if c else ('#bcd9ee','#1c3448','#e4f1f8','#122230') # Davi usa a cor geral da página
    O[q]={k:p[k] for k in('nome','sub','acao','at','alt','b','im','az','x','y','z') if k in p};O[q]['tam']=os.path.getsize(W+q+'.bin');O[q]['cor']=c
    shutil.copyfile(W+q+'.bin',D+q+'.bin');shutil.copyfile(W+q+'.webp',D+q+'.webp');Image.open(W+q+'.webp').resize((264,297),Image.LANCZOS).save(f'{D}m/{q}.webp',quality=82,method=6)
shutil.copyfile(W+'jesus.bin',D+'jesus.bin') # aparece ao lado de Pedro, Mateus, Marta, Lázaro e Maria Madalena; não entra na galeria
open(D+'dados.js','w').write('/* Textos dos personagens em 3D, gerados por tools/personagens/leva.py. b: [título, trecho da Bíblia Livre, referência]; im: o que é imaginação */\nwindow.PERSONAGENS='+json.dumps(O,ensure_ascii=False,separators=(',',':')).replace('},"','},\n"')+';\n')
print(len(O),'personagens',sum(os.path.getsize(D+q+'.bin') for q in O)//1048576,'MB em 3D',sum(os.path.getsize(D+'m/'+q+'.webp') for q in O)//1024,'KB de miniaturas')
