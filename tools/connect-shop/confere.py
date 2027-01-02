# confere.py: cada trecho citado na prévia tem de estar igual em books/ (sem os colchetes)
import re,json,subprocess
N={'Gênesis':1,'Êxodo':2,'Josué':6,'Ester':17,'Marcos':41,'1 Coríntios':46,'Apocalipse':66,'Juízes':7,'Rute':8,'1 Samuel':9,'2 Samuel':10,'1 Reis':11,'Salmos':19,'Provérbios':20,'Daniel':27,'Mateus':40,'Lucas':42,'João':43,'Atos':44,'2 Timóteo':55}
s=open('/home/claude/previa/site/dados.js').read();L=json.loads(subprocess.check_output(['node','-e',s+';console.log(JSON.stringify(LOJA))']));f=0
for i in L:
    if not i['v']:continue
    m=re.match(r'(.+) (\d+):(\d+)$',i['r']);t=json.load(open(f"/home/claude/connect-in-god/books/{N[m[1]]}.json"))[int(m[2])-1][int(m[3])-1].replace('[','').replace(']','')
    if i['v'] not in t:f+=1;print('DIFERENTE',i['n'],'|',i['v'],'|',t)
print(len(L),'itens;',sum(1 for i in L if i['v']),'trechos;',f,'diferentes;',sum(i['m'] for i in L),'moedas;',sum(i['ge'] for i in L),'gemas')
