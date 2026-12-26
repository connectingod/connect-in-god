"""Ajudante para acrescentar ilustrações ao index.html: tx(livro, refs) monta o campo txt direto de books/; poe(novo, tipos, kja, il3d) insere no lugar certo e recusa duplicata."""
import json,re,os
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../..');NM=None
def nomes():
    global NM
    if NM is None:NM=json.loads(re.search(r'const NAMES=(\[.*?\]);',open(f'{R}/index.html',encoding='utf-8').read(),re.S)[1])
    return NM
def tx(b,L):
    B=json.load(open(f'{R}/books/{b}.json',encoding='utf-8'));o=[]
    for r in L:
        c,v=map(int,r.split(':'));t=B[c-1][v-1].strip();assert "'" not in t,r;o.append("['%s %s','%s']"%(nomes()[b-1],r,t))
    return '['+','.join(o)+']'
def versos(pg):
    m=re.search(r'/\*V (\d+)((?: [\d:/]+)+) V\*/',open(f'{R}/3d/{pg}',encoding='utf-8').read());return "["+','.join("'%s'"%x for x in m[2].split())+"]"
def poe(novo='',tipos={},kja={},il3d={}):
    """novo: texto JS dos objetos, separados por vírgula; tipos {tipo:'id id'}; kja {id:'{...}'}; il3d {id:(pagina, frase, livro 0 a 65)}"""
    p=f'{R}/index.html';s=open(p,encoding='utf-8').read()
    if novo:
        a=s.index('const ILUS=[');b=s.index('\n];',a);assert s[b-1]=='}';s=s[:b]+',\n'+novo.strip()+s[b:]
    for t,ids in tipos.items():
        a=s.index('const IL_T={};');m=re.compile(r"(\n  %s:'[^']*)'"%t).search(s,a);s=s[:m.end(1)]+' '+ids+s[m.end(1):]
    for i,o in kja.items():
        assert f"'{i}':" not in s[s.index('const ILKJA={'):s.index('const IL_TP=')],i;s=s.replace('const ILKJA={\n',f"const ILKJA={{\n '{i}':{o},\n",1)
    for i,(pg,d,b) in il3d.items():
        s=s.replace('const IL_3D={',f"const IL_3D={{'{i}':{{src:'3d/{pg}',d:'{d}',b:{b},v:{versos(pg)}}},\n ",1)
    open(p,'w',encoding='utf-8').write(s)
