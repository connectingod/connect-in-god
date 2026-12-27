#!/usr/bin/env python3
"""Luz e cor da foto, sem retocar o rosto: branco pela parede, sombras mais claras, nitidez. python3 luz.py quadro.png foto.png"""
import sys,cv2,numpy as np
im=cv2.imread(sys.argv[1]);h,w=im.shape[:2]
if w<1920:im=cv2.resize(im,(1920,round(h*1920/w)),interpolation=cv2.INTER_LANCZOS4)
f=(im.astype(np.float32)/255)**2.2
p=np.concatenate([f[330:600,330:560].reshape(-1,3),f[330:600,1420:1560].reshape(-1,3)]).mean(0)   # parede dos dois lados
g=(p.mean()/p)**.75;print('parede',(p**(1/2.2)*255).round(),'ganho',g.round(3));f=f*g
L=f@np.array([.0722,.7152,.2126],np.float32);l=np.log(np.maximum(L,1e-3))
b=cv2.ximgproc.guidedFilter(l,l,40,.05)   # pede opencv-contrib-python-headless
d=l-b;t=np.log(.42)            # ponto de apoio: o claro da testa fica, a parte de baixo do rosto sobe
k=1/(1+np.exp(-(b-np.log(.018))*2.6))     # cabelo, barba e camisa continuam escuros
n=b+k*(t-b)*.34*(b<t)+(b>=t)*(t-b)*.25
f=f*np.exp(n-b+d*.12)[...,None]
o=np.clip(f,0,None);o=np.where(o>.8,.8+.2*(1-np.exp(-(o-.8)/.2)),o)**(1/2.2)
y=o@np.array([.114,.587,.299],np.float32);o=y[...,None]+(o-y[...,None])*.96
s=cv2.GaussianBlur(o,(0,0),1.6);o=np.clip(o+(o-s)*.55,0,1)
cv2.imwrite(sys.argv[2],(o*255+.5).astype(np.uint8))
