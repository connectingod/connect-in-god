# prova.py <nomes> <px> <amostras> : foto de prova dos instrumentos
import sys
from instr import *
from PIL import Image
ns=sys.argv[1].split(',') if sys.argv[1]!='tudo' else list(MUS);T=int(sys.argv[2]);am=int(sys.argv[3]);az=float(sys.argv[4]) if len(sys.argv)>4 else None
for n in ns:
    s=limpa();f,g,e,_=MUS[n];f();foto(s,'pv-'+n,(T,T),az=(-g if az is None else az),el=14,am=am);print(n,flush=True)
I=[Image.open(OUT+f'pv-{n}.png') for n in ns];c=min(4,len(I));o=Image.new('RGB',(T*c,T*((len(I)+c-1)//c)),(70,60,110))
for k,i in enumerate(I):o.paste(i,(k%c*T,k//c*T),i)
o.save(OUT+'prova.png')
