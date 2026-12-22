# espalha as casas: primeiro em fileiras ao longo das ruas, depois nos espaços livres, sem uma tocar a outra. Grava casas.npy e ocup.npy
import numpy as np,struct,math,random
from lugares import *
from scipy.ndimage import gaussian_filter,map_coordinates
A=np.load('B.npy');xs=np.load('xs.npy');zs=np.load('zs.npy')
X0,Z0,W,H=-1400,-1200,2800,2600
gx=np.arange(X0,X0+W)+.5;gz=np.arange(Z0,Z0+H)+.5;X,Z=np.meshgrid(gx,gz)
def am(x,z):return map_coordinates(A,[(np.asarray(z)-zs[0])/10,(np.asarray(x)-xs[0])/10],order=1)
hz,hx=np.gradient(gaussian_filter(A,1.5));hx/=10;hz/=10
gr=lambda x,z:(float(map_coordinates(hx,[[(z-zs[0])/10],[(x-xs[0])/10]],order=1)[0]),float(map_coordinates(hz,[[(z-zs[0])/10],[(x-xs[0])/10]],order=1)[0]))
c1=dentro(X,Z,CID1);c2=dentro(X,Z,CID2);sub=(X>-420)&(X<150)&(Z>-640)&(Z<-150)&~c2&~dentro(X,Z,ESP)
sub&=(((X+130)/290)**2+((Z+410)/235)**2)<1
livre=np.zeros((H,W),bool);livre|=c1|c2|sub
dr=np.full((H,W),1e9);dirr=np.zeros((H,W),np.float32)
TR=[(w,p) for w,p in RUAS.values()]+[(w,p) for k,(w,p) in FORA.items() if k in('ovelhas','gol','jardim','jope')]
for w,p in TR:
    for (a0,b0),(a1,b1) in zip(p,p[1:]):
        d=dist_seg(X,Z,[(a0,b0),(a1,b1)])-w/2;m=d<dr;dr[m]=d[m];dirr[m]=math.atan2(b1-b0,a1-a0)
livre&=dr>.7
for P,m in((M1,9),(M1N,8),(M2,8)):livre&=dist_seg(X,Z,P)>m
livre&=dist_seg(X,Z,ESP+[ESP[0]])>13;livre&=~dentro(X,Z,ESP)
ANT=(*loc(-66,-268),62,28,.2007)
for R,m in((PAL,9),(HAS,5),(CEN,3),(CAI,4),(SIL,14),(AMI,8),(ISR,8),(BET,12),(GOL,10),(JTU,14),(ANT,9),((-735,150,20,20,0),4),((-690,150,22,22,0),4),((-650,152,16,16,0),4)):livre&=ret(X,Z,R,m)>0
# praca ao pe do canto sudoeste e escadaria do sul
livre&=ret(X,Z,(*loc(14,285),150,28,.2007))>0;livre&=ret(X,Z,(*loc(-150,255),20,26,.2007))>0
ocup=~livre
area=lambda m:m.sum()/1e4
print('ha: muro1',area(c1),'muro2',area(c2),'livre',area(livre))
T=[(8.6,7.6),(8.0,8.8),(13,12),(10.4,8.2),(22,19),(15.5,7.2)]
rnd=random.Random(11);C=[]
def cabe(x,z,g,w,d,marca=True,fol=.45):
    c,s=math.cos(g),math.sin(g);r=math.hypot(w,d)/2+2
    i0=int(x-r-X0);i1=int(x+r-X0)+1;j0=int(z-r-Z0);j1=int(z+r-Z0)+1
    if i0<0 or j0<0 or i1>=W or j1>=H:return False
    dx=X[j0:j1,i0:i1]-x;dz=Z[j0:j1,i0:i1]-z;u=dx*c-dz*s;v=dx*s+dz*c
    m=(np.abs(u)<=w/2+fol)&(np.abs(v)<=d/2+fol)
    if (ocup[j0:j1,i0:i1]&m).any():return False
    if marca:ocup[j0:j1,i0:i1]|=m
    return True
def zona(x,z):
    if x<-330 and z>140:return 'alta'
    if z<140 and x<-100 and z>-330 and c2[int(z-Z0),int(x-X0)]:return 'nova'
    if z<-150:return 'sub'
    return 'baixa'
PES={'alta':[.6,.9,1.2,1,1.5,.8],'nova':[1.2,1.2,1,1,.12,1],'sub':[1.6,.5,1,.7,.05,.5],'baixa':[1.6,1.4,.7,1.1,0,1]}
def tenta(x,z,g,t):
    sx=rnd.uniform(.86,1.14);sz=rnd.uniform(.86,1.14);w,d=T[t][0]*sx,T[t][1]*sz
    # sem casas em barranco
    a_,b_=gr(x,z);dec=math.hypot(a_,b_)
    if dec>.42 or (dec>.3 and t in(2,4)):return False
    if cabe(x,z,g,w,d):C.append((x,z,g,t,sx,sz,rnd.random()));return True
    return False
# fileiras ao longo das ruas, com a porta para a rua
for w,p in TR:
    for (a0,b0),(a1,b1) in zip(p,p[1:]):
        L=math.hypot(a1-a0,b1-b0);ux,uz=(a1-a0)/L,(b1-b0)/L
        for lado in(1,-1):
            s=rnd.uniform(1,5)
            while s<L-4:
                nx,nz=-uz*lado,ux*lado;x,z=a0+ux*s,b0+uz*s
                k=zona(x+nx*12,z+nz*12);t=rnd.choices(range(6),PES[k])[0];w_,d_=T[t]
                off=w/2+1.1+d_/2*1.02
                # frente (+z local) virada para a rua: direcao local +z = -n
                g=math.atan2(-nx,-nz)
                if k=='sub' and rnd.random()<.5:s+=w_;continue
                if tenta(x+ux*w_/2+nx*off,z+uz*w_/2+nz*off,g,t):s+=w_*1.0+rnd.uniform(.4,2.2)
                else:s+=2.5
print('fileiras',len(C))
def orient(x,z):
    j,i=int(z-Z0),int(x-X0)
    if dr[j,i]<70:g=-float(dirr[j,i])
    else:
        a_,b_=gr(x,z)
        g=-math.atan2(b_,a_)+math.pi/2 if math.hypot(a_,b_)>.06 else .1
    return g+rnd.choice((0,math.pi/2,math.pi,-math.pi/2))+rnd.gauss(0,.03)
J,I=np.nonzero(livre);n=len(J);nsub=sum(zona(c[0],c[1])=='sub' for c in C)
for passo,(k,tipos) in enumerate(((5000,(4,)),(9000,(2,4,5)),(16000,(2,3,5,1)),(26000,(0,1,3)),(26000,(0,1)))):
    for _ in range(k):
        q=rnd.randrange(n);x=X0+I[q]+rnd.random();z=Z0+J[q]+rnd.random();zz=zona(x,z)
        if zz=='sub':
            if nsub>=150 or rnd.random()<.55*(((x+130)/290)**2+((z+410)/235)**2):continue
        t=rnd.choices(tipos,[PES[zz][t]+1e-6 for t in tipos])[0]
        if t==4 and zz!='alta':continue
        if zz=='sub':
            w_,d_=T[t]
            if not cabe(x,z,0,w_+13,d_+13,False):continue
            nsub+=tenta(x,z,orient(x,z),t);continue
        tenta(x,z,orient(x,z),t)
    print(passo,len(C))
np.save('casas.npy',np.array(C));np.save('ocup.npy',ocup)
import collections;print(collections.Counter(int(c[3]) for c in C),collections.Counter(zona(c[0],c[1]) for c in C))
