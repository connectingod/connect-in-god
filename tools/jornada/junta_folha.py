# corta cada peça no contorno e junta tudo numa folha por corpo e pose; guarda os lugares em pecas.json
import os,json,re,sys
import numpy as np
from PIL import Image
D=sys.argv[1] if len(sys.argv)>1 else '/tmp/ar/gr/fin/';S='/tmp/ar/site/';J={}
for sp in('00','10','01','11'):
    L=[]
    for f in sorted(os.listdir(D)):
        if not f.startswith(sp+'_'):continue
        n=f[3:-4];im=Image.open(D+f).convert('RGBA');a=np.array(im);m=a[...,3]>5
        if not m.any():print('vazia',f);continue
        y=np.where(m.any(1))[0];x=np.where(m.any(0))[0];b=(max(0,x[0]-1),max(0,y[0]-1),min(im.width,x[-1]+2),min(im.height,y[-1]+2))
        if n[0]=='m':im.putalpha(im.getchannel('A'));q=np.array(im);q[...,:3]=0;im=Image.fromarray(q)
        L.append((n,im.crop(b),b[0],b[1]));WH=im.size
    L.sort(key=lambda t:-t[1].height);W=2048 if sp[1]=='0' else 1024
    x=y=h=0;P={}
    for n,i,ox,oy in L:
        if x+i.width+2>W:x=0;y+=h+2;h=0
        P[n]=[int(v) for v in(x,y,i.width,i.height,ox,oy)];h=max(h,i.height);x+=i.width+2
    F=Image.new('RGBA',(W,y+h))
    for n,i,ox,oy in L:F.paste(i,P[n][:2])
    # cor vizinha nas bordas transparentes, para o webp não escurecer o contorno
    F.save(f'{S}pecas-{sp}.webp',quality=88,alpha_quality=92,method=6);J[sp]={'t':list(WH),'p':P};print(sp,len(P),F.size,os.path.getsize(f'{S}pecas-{sp}.webp')//1024,'KB')
open(S+'pecas.json','w').write(json.dumps(J,separators=(',',':')))
