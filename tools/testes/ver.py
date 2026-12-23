import json,sys
from collections import Counter
for f in sys.argv[1:]:
    R=json.load(open(f));print(f,len(R),Counter(r['tipo'] for r in R))
    pt=lambda r:r['tela']+' > '+' > '.join(c[1]+(f"({c[2]})" if c[2]>1 else '') for c in r.get('cam',[]))
    for r in R:
        if r['tipo'] in('coberto',):print('COBERTO',pt(r),r['e'],'|',r['t'],'| por',r['por'])
        elif r['tipo'] in('sumiu','falha do teste'):print(r['tipo'].upper(),pt(r),r.get('e',''),r.get('x','')[:120])
        else:
            if r['erros']:print('ERRO',pt(r),r['t'],r['erros'][:2])
            if r['faltou'] and not all('accounts.google' in x for x in r['faltou']):print('REDE',pt(r),r['faltou'][:2])
            if not r['m'] and not r['rolou'] and not r['gravou']:print('SEM RESPOSTA',pt(r),'|',r['t'])
            s=r.get('sai')
            if s and s['x']!='ok':print('SAIR',pt(r),s)
            for x in r.get('aud',[]):print('  AUD',pt(r),r['w'][-1:] or r['v'],x)
