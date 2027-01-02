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
T=re.findall(r"^\w+:\{t:'([^']+)',s:'[^']+',L:\[([^\]]+)\],m:\[([^\]]+)\],f:\[([^\]]*)\]",s,re.M);tds=[x for _,L,_,_ in T for x in re.findall(r"\w+",L)]
cp=json.loads(json.dumps(re.findall(r"n:'([^']+)',L:\[([^\]]+)\]",re.search(r"const CP_T=\{.*?CP_N=",open('index.html',encoding='utf-8').read(),re.S).group(0))))
if [[a,b] for a,b,_,_ in T]!=cp:e+=1;print('CP_T do index.html diferente dos temas do jogo')
if len(tds)!=n or len(set(tds))!=n:e+=1;print('personagem fora de tema ou repetido',len(tds),n)
tx=''.join(open(f'books/{i}.json',encoding='utf-8').read() for i in range(1,67))
for t,_,m,f in T:
    for x in re.findall(r"'([^']+)'",m+f):
        if not all(re.search(r'\b'+re.escape(y)+r'\b',tx) for y in x.replace(' de ',' ').split()):e+=1;print('NOME fora da Bíblia Livre',t,x)
print(n,'personagens,',len(T),'temas')
# Linha do tempo: referências, imagens, ordem dentro do mesmo livro (menos Jeremias, que não está em ordem de tempo), a contagem de CP_L e os temas na ordem de CP_T
idx=open('index.html',encoding='utf-8').read();fg=open('jogos/figuras.js',encoding='utf-8').read();s=open('jogos/linha-do-tempo.html',encoding='utf-8').read();LV={k:int(b)+1 for k,b in re.findall(r"(\w+):\[(\d+),'[^']+','[^']+'\]",re.search(r'const LV=\{(.*?)\};',s).group(1))}
CL=dict(re.findall(r"(\w+):(\d+)",re.search(r"CP_L=\{([^}]+)\}",idx).group(1)));COR=re.search(r"const COR=\{([^}]+)\}",fg).group(1);tot=0;SB=set(re.findall(r"^(?:const SB=\{)?(\w+):\['#\w+','<",fg,re.M));us=set();tds=[]
for k,nm,_,ev in re.findall(r"^(\w+):\{t:'([^']+)',s:'([^']+)',E:\[(.*?)\]\]\}",s,re.M|re.S):
    L=re.findall(r"\['([^']+)','([^']+)','([^']*)','([^']+)'",ev);tot+=len(L);ult={};tds.append([k,nm])
    if len(L)!=ev.count("['")+(not ev.startswith("['")):e+=1;print('FATO mal escrito',nm,len(L),ev.count("['"))
    if str(len(L))!=CL.get(k):e+=1;print('CP_L diferente',nm,len(L),CL.get(k))
    if len({x[0] for x in L})!=len(L):e+=1;print('id repetido',nm)
    for i,t,pk,ref in L:
        try:vs=vers(ref)
        except Exception as x:e+=1;print('REFERÊNCIA',nm,ref,x);continue
        if pk[:1]=='*':
            us.add(pk[1:])
            if pk[1:] not in SB:e+=1;print('SEM FIGURA',nm,i,pk)
        elif not pk or f'{pk}.webp' not in im or pk+':' not in COR:e+=1;print('SEM IMAGEM',nm,i,pk)
        if len(t)>55:e+=1;print('FRASE comprida',len(t),t)
        b,q=ref.split(' ');c=[int(x) for x in re.match(r'(\d+):(\d+)',q).groups()]
        if b!='jr' and b in ult and c<=ult[b]:e+=1;print('FORA DE ORDEM',nm,t,ref)
        ult[b]=c
        if '-v' in sys.argv:print(f'\n{nm}: {t} ({ref})');[print('   ',a,b2) for a,b2 in vs[:6]]
# toda classe cp- e ph- usada no index.html precisa ter estilo (em 28/12/2026 uma edição apagou sem querer as do ranking e das molduras)
et=''.join(re.findall(r'<style>(.*?)</style>',idx,re.S));co=re.sub(r'<style>.*?</style>','',idx,flags=re.S)
f=sorted({c for m in re.findall(r'class=\\?"([^"]*)"',co) for c in re.findall(r'(?<![\w-])(?:cp|ph)-\w+',m) if not re.search(r'\.'+c+r'(?![\w-])',et)})
if f:e+=1;print('CLASSE sem estilo',f)
cp=[list(x) for x in re.findall(r"(\w+):\{n:'([^']+)',L:",re.search(r"const CP_T=\{.*?CP_N=",idx,re.S).group(0))]
if tds!=cp:e+=1;print('temas ou ordem diferentes de CP_T',tds,cp)
# Versículo embaralhado: o trecho igual a books/, a marca de trecho, imagens, a contagem de CP_V e os temas de CP_T
v=open('jogos/versiculo-embaralhado.html',encoding='utf-8').read();LV={k:int(b)+1 for k,b in re.findall(r"(\w+):\[(\d+),'[^']+','[^']+'\]",re.search(r'const LV=\{(.*?)\};',open('jogos/comum.js',encoding='utf-8').read()).group(1))}
CV=dict(re.findall(r"(\w+):(\d+)",re.search(r"CP_V=\{([^}]+)\}",idx).group(1)));tv=0;tdv=[];so=lambda x:re.sub(r'[\s.,;:]+$','',x)
for k,nm,ev in re.findall(r"^(\w+):\{t:'([^']+)',s:'[^']+',E:\[(.*?)\]\}",v,re.M|re.S):
    L=re.findall(r"^ ?\['([^']+)','([^']+)','([^']+)','([^']+)','([^']+)'(,1)?\]",ev+']',re.M);tv+=len(L);tdv.append([k,nm])
    if len(L)!=ev.count("['"):e+=1;print('VERSÍCULO mal escrito',nm,len(L),ev.count("['"))
    if str(len(L))!=CV.get(k):e+=1;print('CP_V diferente',nm,len(L),CV.get(k))
    if len({x[0] for x in L})!=len(L):e+=1;print('id repetido',nm)
    for i,ref,tx,cx,pk,tr in L:
        try:in_=' '.join(b for _,b in vers(ref))
        except Exception as x:e+=1;print('REFERÊNCIA',nm,ref,x);continue
        if tx not in in_:e+=1;print('TROCADO',nm,ref,tx,'|',in_)
        elif bool(tr)!=(so(tx)!=so(in_)):e+=1;print('MARCA DE TRECHO',nm,ref,tx)
        if re.search(r'[\[\]()“”]',tx) or not 6<=len(tx.split())<=23 or len(cx)>52:e+=1;print('TAMANHO OU SINAL',nm,i,len(tx.split()),len(cx))
        if pk[0]=='*':
            us.add(pk[1:])
            if pk[1:] not in SB:e+=1;print('SEM FIGURA',nm,i,pk)
        elif f'{pk}.webp' not in im or pk+':' not in COR:e+=1;print('SEM IMAGEM',nm,i,pk)
        if '-v' in sys.argv:print(f'\n{nm}: {cx} ({ref})\n    {tx}\n    {in_}')
if tdv!=[list(x) for x in re.findall(r"(\w+):\{n:'([^']+)',L:",re.search(r"const CP_T=\{.*?CP_N=",idx,re.S).group(0))]:e+=1;print('temas do Versículo embaralhado diferentes de CP_T',tdv)
print(tv,'versículos,',len(tdv),'temas')
if SB-us:e+=1;print('FIGURA sem uso',SB-us)
for x in ('CP_EM','CP_MO'):
    f=[k for k,_ in cp if not re.search(r'(?:'+x+r'=\{\s*|^ )'+k+(r':`' if x=='CP_EM' else r":\["),idx,re.M)]
    if f:e+=1;print(x,'sem',f)
print(tot,'fatos na linha do tempo,',len(tds),'temas,',len(SB),'figuras,',e,'problemas');sys.exit(bool(e))
