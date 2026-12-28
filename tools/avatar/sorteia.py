# sorteia.py <foto> <quantos> <semente> [vista] [pose] : visuais sorteados, com as regras do criador. pose, por exemplo: "b.pose(A.pulo(b,.52,0))"
import sys,json,random,asyncio,subprocess,re
sys.path.insert(0,'/tmp/av')
from visual import m
r=random.Random(int(sys.argv[3]));N=int(sys.argv[2]);vis=(sys.argv[4] if len(sys.argv)>4 else 'c3').split(',')
I=json.loads(subprocess.check_output(['node','-e',"global.window={AVATAR:{}};require('/tmp/av/web/itens.js');const A=window.AVATAR;console.log(JSON.stringify({I:A.ITENS,O:A.ORD,B:A.BAR,C:A.CORC,P:A.PELE,R:A.IRIS}))"]))
INT=['vestido','vestidolongo','tunica','armadura'];PO={'vestido':['aberta','cardiga','jeans_','couro_','college'],'vestidolongo':['aberta','cardiga','jeans_','couro_','college'],'tunica':['manto'],'armadura':['manto'],'jardineira':['aberta','cardiga','jeans_','couro_','college','vento','sobretudo','blazer']}
def um(sx):
    T=[i for i in I['I'].values() if i.get('x') in(None,sx)];de=lambda s:r.choice([i for i in T if i['s']==s])
    l={'sx':sx,'pele':r.choice(I['P']),'iris':r.choice(I['R'])[0],'cab':r.choice(I['O'][sx]),'cabc':r.choice(I['C'])[0],'bar':r.choice(I['B'])[0] if sx==0 and r.random()<.35 else ''}
    for s in('cima','baixo','pe'):l[s]=de(s)['id']
    if r.random()<.25:l['int']=de('int')['id']
    if r.random()<.45:
        i=de('sobre');p=I['I'][l['int']]['p'] if 'int' in l else None
        if not p or i['p'] in PO[p]:l['sobre']=i['id']
    for s,q in(('chap',.4),('ocu',.3),('pes',.35),('bri',.4),('rel',.3),('pul',.3),('cos',.2),('mao',.25)):
        if s=='bri' and sx==0:continue
        if r.random()<q:l[s]=de(s)['id']
    return l
L=[um(k%2) for k in range(N)]
for k,l in enumerate(L):print(k,' '.join(f'{a}={b}' for a,b in l.items() if a not in('sx','pele','iris','cabc') and b))
asyncio.run(m(sys.argv[1],vis,300,420,10//len(vis),[json.dumps(l) for l in L],sys.argv[5] if len(sys.argv)>5 else None))
