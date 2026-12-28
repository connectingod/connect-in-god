#!/usr/bin/env python3
"""Confere os textos dos jogos: o trecho citado tem de estar igual em books/, e toda referência precisa existir. python3 tools/jogos/confere.py [-v mostra os versículos de cada pista]"""
import json,re,sys,os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))
s=open('jogos/quem-sou-eu.html',encoding='utf-8').read();LV={k:int(b)+1 for k,b in re.findall(r"(\w+):\[(\d+),'[^']+','[^']+'\]",re.search(r'const LV=\{(.*?)\};',s).group(1))}
BK={};ler=lambda b:BK.setdefault(b,json.load(open(f'books/{b}.json',encoding='utf-8')))
def vers(r):
    k,q=r.split(' ',1);o=[];c=0
    for p in q.split('; '):
        c,v=p.split(':');a,z=(v.split('-')+[v])[:2] if '-' in v else (v,v);o+=[(f'{k} {c}:{n}',ler(LV[k])[int(c)-1][n-1]) for n in range(int(a),int(z)+1)]
    return o
n=e=0;im=os.listdir('personagens')
for m in re.finditer(r"^(\w+):\{n:'([^']+)'.*?v:\['([^']+)','([^']+)'\],p:\[(.*?\])\](?:,o:'[^']+')?\}",s,re.M):
    k,nome,tx,r,p=m.groups();n+=1
    if not any(tx in v for _,v in vers(r)):e+=1;print('TROCADO',nome,r,tx,'|',vers(r))
    if f'{k}.webp' not in im:e+=1;print('SEM IMAGEM',k)
    L=re.findall(r"\['([^']+)','([^']+)'\]",p)
    if len(L)!=6:e+=1;print('PISTAS',nome,len(L))
    for t,q in L:
        try:vs=vers(q)
        except Exception as x:e+=1;print('REFERÊNCIA',nome,q,x);continue
        if '-v' in sys.argv:print(f'\n{nome}: {t} ({q})');[print('   ',a,b) for a,b in vs]
T=re.findall(r"^\w+:\{t:'([^']+)',s:'[^']+',L:\[([^\]]+)\],m:\[([^\]]+)\],f:\[([^\]]+)\]",s,re.M);tds=[x for _,L,_,_ in T for x in re.findall(r"\w+",L)]
cp=json.loads(json.dumps(re.findall(r"n:'([^']+)',L:\[([^\]]+)\]",re.search(r"const CP_T=\{.*?CP_N=",open('index.html',encoding='utf-8').read(),re.S).group(0))))
if [[a,b] for a,b,_,_ in T]!=cp:e+=1;print('CP_T do index.html diferente dos temas do jogo')
if len(tds)!=n or len(set(tds))!=n:e+=1;print('personagem fora de tema ou repetido',len(tds),n)
tx=''.join(open(f'books/{i}.json',encoding='utf-8').read() for i in range(1,67))
for t,_,m,f in T:
    for x in re.findall(r"'([^']+)'",m+f):
        if not all(re.search(r'\b'+re.escape(y)+r'\b',tx) for y in x.replace(' de ',' ').split()):e+=1;print('NOME fora da Bíblia Livre',t,x)
print(n,'personagens,',len(T),'temas')
# Linha do tempo: referências, imagens, ordem dentro do mesmo livro e a contagem de CP_L
idx=open('index.html',encoding='utf-8').read();s=open('jogos/linha-do-tempo.html',encoding='utf-8').read();LV={k:int(b)+1 for k,b in re.findall(r"(\w+):\[(\d+),'[^']+','[^']+'\]",re.search(r'const LV=\{(.*?)\};',s).group(1))}
CL=dict(re.findall(r"(\w+):(\d+)",re.search(r"CP_L=\{([^}]+)\}",idx).group(1)));COR=re.search(r"const COR=\{([^}]+)\}",s).group(1);tot=0
for k,nm,_,ev in re.findall(r"^(\w+):\{t:'([^']+)',s:'([^']+)',E:\[(.*?)\]\]\}",s,re.M|re.S):
    L=re.findall(r"\['([^']+)','([^']+)','([^']*)','([^']+)'",ev);tot+=len(L);ult={}
    if str(len(L))!=CL.get(k):e+=1;print('CP_L diferente',nm,len(L),CL.get(k))
    if len({x[0] for x in L})!=len(L):e+=1;print('id repetido',nm)
    for i,t,pk,ref in L:
        try:vs=vers(ref)
        except Exception as x:e+=1;print('REFERÊNCIA',nm,ref,x);continue
        if pk and (f'{pk}.webp' not in im or pk+':' not in COR):e+=1;print('SEM IMAGEM',pk)
        b,q=ref.split(' ');c=[int(x) for x in re.match(r'(\d+):(\d+)',q).groups()]
        if b in ult and c<=ult[b]:e+=1;print('FORA DE ORDEM',nm,t,ref)
        ult[b]=c
        if '-v' in sys.argv:print(f'\n{nm}: {t} ({ref})');[print('   ',a,b2) for a,b2 in vs[:6]]
# toda classe cp- e ph- usada no index.html precisa ter estilo (em 28/12/2026 uma edição apagou sem querer as do ranking e das molduras)
et=''.join(re.findall(r'<style>(.*?)</style>',idx,re.S));co=re.sub(r'<style>.*?</style>','',idx,flags=re.S)
f=sorted({c for m in re.findall(r'class=\\?"([^"]*)"',co) for c in re.findall(r'(?<![\w-])(?:cp|ph)-\w+',m) if not re.search(r'\.'+c+r'(?![\w-])',et)})
if f:e+=1;print('CLASSE sem estilo',f)
print(tot,'fatos na linha do tempo,',e,'problemas');sys.exit(bool(e))
