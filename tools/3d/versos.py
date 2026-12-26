#!/usr/bin/env python3
"""versos.py pagina.html ... : preenche os versículos das páginas em 3D direto de books/ (Bíblia Livre), para nunca copiar à mão.
Na página: VERSOS=/*V 1 41:1 41:2 28/13:15 V*/{...}. O primeiro número é o livro (1 a 66); '28/13:15' é de outro livro. Rodar de novo depois de mudar a lista ou de corrigir books/."""
import sys,re,json,os
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../..')
def tx(b,c,v):return json.load(open(f'{R}/books/{b}.json',encoding='utf-8'))[c-1][v-1]
for p in sys.argv[1:]:
    s=open(p,encoding='utf-8').read();m=re.search(r'/\*V (\d+)((?: [\d:/]+)+) V\*/\{.*?\}(?=;|,)',s,re.S);assert m,p
    b0=int(m[1]);D={}
    for r in m[2].split():
        b,cv=(r.split('/')+[None])[:2] if '/' in r else (b0,r);c,v=map(int,cv.split(':'));D[r]=tx(int(b),c,v)
    q=' "'+'",\n "'.join(f'{k}": {json.dumps(v,ensure_ascii=False)[:-1]}' for k,v in D.items())+'"\n'
    s=s[:m.start()]+f'/*V {m[1]}{m[2]} V*/'+'{\n'+q+'}'+s[m.end():];open(p,'w',encoding='utf-8').write(s);print(p,len(D),'versículos; para IL_3D: v:['+','.join(repr(k) for k in D)+']')
