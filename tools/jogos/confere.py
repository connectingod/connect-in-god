#!/usr/bin/env python3
"""Confere os textos dos jogos: o trecho citado tem de estar igual em books/, e toda referência precisa existir. python3 tools/jogos/confere.py [-v mostra os versículos de cada pista]"""
import json,re,sys,os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))
s=open('jogos/quem-sou-eu.html',encoding='utf-8').read();LV={k:int(b)+1 for k,b in re.findall(r"(\w+):\[(\d+),'[^']+'\]",re.search(r'const LV=\{(.*?)\};',s).group(1))}
BK={};ler=lambda b:BK.setdefault(b,json.load(open(f'books/{b}.json',encoding='utf-8')))
def vers(r):
    k,q=r.split(' ',1);o=[];c=0
    for p in q.split('; '):
        c,v=p.split(':');a,z=(v.split('-')+[v])[:2] if '-' in v else (v,v);o+=[(f'{k} {c}:{n}',ler(LV[k])[int(c)-1][n-1]) for n in range(int(a),int(z)+1)]
    return o
n=e=0;im=os.listdir('personagens')
for m in re.finditer(r"^(\w+):\{n:'([^']+)'.*?v:\['([^']+)','([^']+)'\],p:\[(.*)\]\}",s,re.M):
    k,nome,tx,r,p=m.groups();n+=1
    if not any(tx in v for _,v in vers(r)):e+=1;print('TROCADO',nome,r,tx,'|',vers(r))
    if f'{k}.webp' not in im:e+=1;print('SEM IMAGEM',k)
    L=re.findall(r"\['([^']+)','([^']+)'\]",p)
    if len(L)!=5:e+=1;print('PISTAS',nome,len(L))
    for t,q in L:
        try:vs=vers(q)
        except Exception as x:e+=1;print('REFERÊNCIA',nome,q,x);continue
        if '-v' in sys.argv:print(f'\n{nome}: {t} ({q})');[print('   ',a,b) for a,b in vs]
print(n,'personagens,',e,'problemas');sys.exit(bool(e))
