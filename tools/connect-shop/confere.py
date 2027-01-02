# confere.py: cada trecho citado na Connect Shop (jogos/connect-play.html) tem de estar igual em books/, sem os colchetes, e cada imagem que a página pede tem de existir
import re,json,subprocess,os,sys
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))
N={'Gênesis':1,'Êxodo':2,'Josué':6,'Ester':17,'Marcos':41,'1 Coríntios':46,'Apocalipse':66,'Juízes':7,'Rute':8,'1 Samuel':9,'2 Samuel':10,'1 Reis':11,'Salmos':19,'Provérbios':20,'Daniel':27,'Mateus':40,'Lucas':42,'João':43,'Atos':44,'Efésios':49,'2 Timóteo':55}
h=open('jogos/connect-play.html',encoding='utf-8').read();i=h.index('/* prêmios do ranking');s=h[i:h.index('/* ===== página ===== */')];L=json.loads(subprocess.check_output(['node','-e',s+';console.log(JSON.stringify(LOJA))']));f=0
for i in L:
    if not i['v']:continue
    m=re.match(r'(.+) (\d+):(\d+)$',i['r']);t=json.load(open(f"books/{N[m[1]]}.json"))[int(m[2])-1][int(m[3])-1].replace('[','').replace(']','')
    if i['v'] not in t:f+=1;print('DIFERENTE',i['n'],'|',i['v'],'|',t)
print(len(L),'itens;',sum(1 for i in L if i['v']),'trechos;',f,'diferentes;',sum(i['m'] for i in L),'moedas;',sum(i['ge'] for i in L),'gemas')

# imagens: as da loja, as camadas do quarto, as conquistas e as pessoas inventadas
im=set(os.listdir('jogos/play'));Q=json.loads(subprocess.check_output(['node','-e',s+';console.log(JSON.stringify([CONQ.map(c=>c[0]),METAIS,Object.keys(QR),Object.keys(VIZ)]))']))
G={'cena':'cena-','comp':'it-','obj':'it-'};P=[]
for i in L:
    g=i['g'];n=i['id']
    P+=[G[g]+n] if g in G else [n] if g=='pos' else ['mi-'+n] if re.match('(tv|vg|mus|cad|rack|est|tap|luz|par|pis)$',g) else ['ctl-'+n.rstrip('_')] if g=='ctl' else []
P+=[f'ins-{c}-{m}' for c in Q[0] for m in Q[1]]+['q-'+x for x in Q[2]]+[a+k for k in Q[3] for a in('av-','ro-')]+[f'{e}-{i}' for e in('esc','escl') for i in range(1,9)]+['med-ouro','med-prata','med-bronze','medl-ouro','medl-prata','medl-bronze','trofeu','podio','prateleira','barraca','it-coroa','q-bri-fita','q-bri-hex','q-bri-neon','q-bri-rack','q-bri-telao']
fa=sorted({x for x in P if x+'.webp' not in im});so=sorted(x for x in im if x[:-5] not in P and x.endswith('.webp') and not x.startswith(('q-par','q-pis')))
if fa:print('FALTAM imagens',fa)
if so:print('sem uso',so)
sys.exit(bool(f or fa))
