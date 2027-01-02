"""Janela aberta de dentro de outra tem de ficar por cima dela. As duas têm a mesma altura (z-index), então vale a ordem no HTML.
Confere no código cada abertura feita a partir de outra janela (lista PARES: de dentro de, abre) e acusa a que ficaria escondida atrás."""
import re,sys
s=open('../../index.html',encoding='utf-8').read()
J=[(m[2],m[1].split()[0]) for m in re.finditer(r'<div class="((?:sheet|modal)[^"]*)" id="([a-z0-9-]+)"',s)];O={k:i for i,(k,_) in enumerate(J)};T=dict(J)
z=lambda k:{'pvc-sh':21,'vq-sh':21,'adp-sh':22,'md-sh':22}.get(k,30 if T[k]=='modal' else 20)
PARES='sheet>il-sh sheet>pvc-sh ser>prg-sh ser>es-sh adp-sh>md-sh vq-sh>adp-sh rcp-sh>vq-sh ep-sh>ea-sh pe-sh>pg-sh rcp-sh>pvc-sh pvp-sh>pvc-sh cv-sh>ct-sh'.split();n=0
for p in PARES:
    a,b=p.split('>');ok=(z(b),O[b])>(z(a),O[a]);n+=not ok;print('  ok  ' if ok else 'FALHOU',a,'abre',b)
print(len(PARES),'conferências,',n,'falhas');sys.exit(n>0)
