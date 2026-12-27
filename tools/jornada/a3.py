from kit import *
# 3. Muros de Jericó (Js 6; "cidade das palmeiras", Dt 34:3)
s=cena(sol=4.0,cor='#ffe2ac',az=-44,elev=44,ang=2.5,ceu='#a9d4ff',chao='#c79a5a',amb=.78,look=None,exp=.02)
R=np.random.RandomState(3);LU=lugares(2)
trilha=lambda X,Y:np.abs(np.hypot(X/1.35,(Y-13.6))-7.0) # o caminho batido em volta da cidade
cam=curva([(-.4,5.5,0),(0,9,0)]+[(x*.85,y,0) for x,y,_ in LU]+[(0,42,0)],240)
def dcam(X,Y):return np.min(np.hypot(X[...,None]-cam[None,None,::4,0],(Y[...,None]-cam[None,None,::4,1])),-1)
def alt(X,Y):return .14*nz(P3(X*.4,Y*.4,1))+.05*nz(P3(X*1.1,Y*1.1,2))+.55*ss(3.4,5.2,np.abs(X))*(1+.6*nz(P3(X*.4,Y*.3,4)))*ss(17,20,Y)
X0,Y0=np.meshgrid(np.linspace(-5.6,5.6,220),np.linspace(-4,42,640));D0=np.where(Y0>17,dcam(X0,Y0)*1.0,9)
from numpy import interp
def terra(X,Y):
    a=ss(1.15,.55,trilha(X,Y)+.35*nz(P3(X*1.2,Y*1.2,5)))*(Y<13);i=np.clip(((X+5.6)/11.2*219).astype(int),0,219);j=np.clip(((Y+4)/46*639).astype(int),0,639);b=ss(1.5,.8,D0[j,i]+.5*nz(P3(X*1.1,Y*1.1,7)));c=ss(.2,-.6,((X/5.4)**2+((Y-13.5)/4.8)**2)**.5-1.0);return np.maximum(np.maximum(a,b),c)
def ct(X,Y,Z):
    k=terra(X,Y);g=mix(np.broadcast_to(C('#5f8a2e'),(*X.shape,3)),C('#a9b84a'),ss(-.3,.4,fbm(P3(X*.6,Y*.6,2),4))[...,None]);t=mix(np.broadcast_to(C('#c08e54'),(*X.shape,3)),C('#eccb92'),ss(-.4,.4,fbm(P3(X*.9,Y*.9,6),4))[...,None]);return mix(g,t,k[...,None])
terreno(alt,ct,mat('terra',.95,bump=.4,esc=7,spec=.1),x=(-5.6,5.6))
hz=lambda x,y:float(alt(np.array([[x]]),np.array([[y]]))[0,0])
N=26000;x=R.uniform(-5.2,5.2,N);y=R.uniform(-1,38,N);k=terra(x[None],y[None])[0];g=(k<.35);z=alt(x[None],y[None])[0];capim(np.stack([x,y,z-.02],1)[g],mat('folha',.55,spec=.35,sss=.12),('#4f7f28','#c3cf5c'),.24)
g=np.where((k<.2)&(R.rand(N)<.012))[0];flores(np.stack([x,y,z],1)[g],['#ff5a4a','#ffd23a','#ffffff','#ff9ac0'],.062)
# muralha em curva, com o portão no meio e a brecha à direita
Bl=('#cf9f63','#dfb67e','#bd8b50');yw=lambda x:9.1+.052*x*x
queda=lambda u,z:(z>1.55+4.2*abs(u-.60)) if .30<u<.90 else False
muro([(-5.6,yw(-5.6)+.3,0),(-3.6,yw(-3.6),0),(-2.5,yw(-2.5),0),(-1.28,yw(-1.28),0)],3.05,cor=Bl,seed=3)
muro([(1.28,yw(1.28),0),(2.5,yw(2.5),0),(3.6,yw(3.6),0),(5.6,yw(5.6)+.3,0)],3.05,cor=Bl,seed=5,falta=queda)
def torre(o,r,h,seed,topo='#b5402c'):
    o=np.array(o,float);L=[];Q=np.random.RandomState(seed);nc=int(h/.31);n=int(2*math.pi*r/.52)
    for j in range(nc):
        for i in range(n):a=(i+(j%2)*.5)*2*math.pi/n;rr=r*(1+.10*(1-j/nc))+Q.uniform(-.015,.015);L.append((o+np.array([math.cos(a)*rr,math.sin(a)*rr,.155+j*.31]),(.13,.255*(1+.06*(1-j/nc)),.150),a,Bl[Q.randint(3)]))
    H=nc*.31
    for i in range(n):a=i*2*math.pi/n;L.append((o+np.array([math.cos(a)*(r+.13),math.sin(a)*(r+.13),H+.05]),(.16,.28,.075),a,Bl[1]))
    for i in range(int(n*.62)):a=i*2*math.pi/int(n*.62);L.append((o+np.array([math.cos(a)*(r+.14),math.sin(a)*(r+.14),H+.34]),(.10,.21,.22),a,Bl[1]))
    caixas(L,mat('tijolo'),r=.035,cv=.16,seed=seed,suja=.12);p,f=torno([(0,0),(r+.02,0),(r+.02,H+.02),(0,H+.02)],30,o);junta([(p,f,C('#b98850'))],None,mat('tijolo'))
    D=[(o+np.array([x,-r*1.02,z]),(.085,.05,.20),0,'#2a1a10',.03) for x,z in((0,H*.62),(-.38*r,H*.34),(.38*r,H*.34))];caixas(D,mat('escuro',.95));return H
H1=torre((-1.75,yw(1.7)-.15,0),.78,3.9,7);H2=torre((1.75,yw(1.7)-.15,0),.78,3.9,9)
bandeira((-1.75,yw(1.7)-.15,H1),1.5,'#b5302a',.1);bandeira((1.75,yw(1.7)-.15,H2),1.5,'#b5302a',.1)
# portão
L=[]
for j in range(9):
    for sg in(-1,1):L.append(((sg*.93,yw(0)-.02,.16+j*.31),(.20,.34,.150),0,Bl[j%3]))
for i in range(9):a=math.pi*(i+.5)/9;L.append(((-math.cos(a)*.86,yw(0)-.05,1.95+math.sin(a)*.62),(.13,.36,.19),ry(math.pi/2-a),Bl[i%3]))
for i in range(5):L.append(((-.8+.4*i,yw(0),2.86),(.198,.34,.13),0,Bl[i%3]))
for i in range(4):L.append(((-.72+.48*i,yw(0)-.22,3.18),(.16,.12,.19),0,Bl[1]))
L+=[((sg*.80,yw(0)-.02,z),(.16,.34,.15),0,Bl[1]) for sg in(-1,1) for z in(2.42,2.68)]
caixas(L,mat('tijolo'),r=.035,cv=.14,suja=.1)
D=[((-.72+.206*i,yw(0)+.10,1.15),(.098,.05,1.18),0,'#6a4224',.02) for i in range(8)];caixas(D,mat('pau',.75,bump=.3,esc=10),r=.02,cv=.2);caixas([((0,yw(0)+.03,z),(.80,.03,.07),0,'#3a3532',.01) for z in(.45,1.15,1.85)]+[((-.72+.206*i,yw(0)-.01,z),(.028,.02,.028),0,'#8a7f74',.01) for i in range(8) for z in(.45,1.15,1.85)],mat('ferro2',.45,metal=.8))
# casas dentro da cidade
cs=['#f0d6a8','#dcb27c','#f6e6c8','#d3a56c','#e8c08e'];k=0
for x,y,w,d,h,a,e in [(-4.7,11.3,1.6,1.3,1.5,.10,3),(-2.95,11.0,1.45,1.2,2.0,-.06,1),(-1.35,11.5,1.15,1.1,1.45,.10,4),(-.05,11.1,1.25,1.15,1.9,-.03,2),(1.35,11.5,1.25,1.1,1.5,-.10,1),(2.85,11.0,1.5,1.2,1.9,.08,3),(4.6,11.4,1.6,1.3,1.6,-.10,4),(-3.95,12.9,1.35,1.2,2.4,.06,2),(-2.35,13.1,1.6,1.3,2.75,-.05,3),(-.65,12.9,1.3,1.2,2.55,.05,1),(.85,13.2,1.45,1.3,2.95,-.04,4),(2.45,12.9,1.3,1.2,2.5,.07,2),(3.95,13.1,1.4,1.3,2.35,-.05,1),(-3.0,14.8,1.3,1.2,3.0,.04,4),(-1.45,14.9,1.5,1.3,3.5,-.03,1),(.15,14.8,1.35,1.3,3.75,.03,3),(1.75,14.9,1.4,1.3,3.35,-.04,2),(3.15,14.7,1.2,1.2,2.9,.05,3)]:
    y,h=(y-.65,h*.72) if y>14 else (y-.15,h*.80) if y>12.5 else (y,h*.92)
    casa((x,y,.0),(w,d,h),a,cs[k%5],k,porta=k in(3,9),janelas=2,borda=['#cfa06a','#b98850'][k%2],enf=e);k+=1
# casa de Raabe no muro, com o cordão de escarlate (Js 2:15,21)
casa((-3.85,yw(-3.85)-.42,1.35),(1.35,.95,2.35),-.10,'#f2dcb4',44,porta=False,janelas=0,borda='#d8ac74')
q=np.array([-3.85,yw(-3.85)-.46,2.55]);caixas([(q,(.20,.03,.24),-.1,'#2a1a10',.03)],mat('escuro'));caixas([(q+np.array([0,-.05,-.28]),(.27,.07,.04),-.1,'#6b4527',.01),(q+np.array([0,-.05,.28]),(.27,.07,.04),-.1,'#6b4527',.01)],mat('pau'))
f=lambda R_,u,a:R_*(1+.22*np.cos(a*2+u*90));tubo([q+[.02,-.10,-.18],q+[.03,-.17,-.30],q+[.0,-.15,-1.2],q+[.05,-.20,-2.2],q+[.22,-.42,-2.46]],.052,C('#e01f26'),mat('tecido',.92,bump=.35,esc=26,sheen=.3,spec=.15),n=60,lados=12,f=f)
# entulho da brecha
L=[]
for i in range(70):
    t=R.rand()**.7;x=3.35+R.uniform(-1.4,1.4)*(1-.4*t);y=yw(3.4)-.4-2.0*(1-t)*R.rand();z=max(.08,.55*t*R.rand()+.1);A=rz(R.rand()*3)@rx(R.uniform(-.6,.6))@ry(R.uniform(-.6,.6));L.append(((x,y,z),(.28*R.uniform(.5,1),.22*R.uniform(.6,1),.15),A,Bl[R.randint(3)]))
for p in LU:
    for i in range(9):
        a=R.rand()*6.28;r=1.05+.65*R.rand();x,y=p[0]+r*math.cos(a),p[1]+r*math.sin(a);e=R.uniform(.35,.95);L.append(((x,y,hz(x,y)+.10*e),(.28*e,.22*e,.15*e),rz(R.rand()*3)@rx(R.uniform(-.4,.4)),Bl[R.randint(3)]))
caixas(L,mat('tijolo'),r=.035,cv=.18,seed=9)
# Josué, a arca e as sete trombetas de chifre
boneco('josue',(-1.95,4.7,0),14,1.40,tira=('tijolo','base'));caixas([((1.55,4.9,.07),(1.55,.95,.10),.0,'#d8b27e',.05),((1.55,4.9,.22),(1.30,.74,.09),0,'#e8c896',.05)],mat('tijolo'),r=.05)
arca((1.55,4.85,.30),.92,.0)
for i in range(7):
    a=-1.12+i*.373;x=.05+4.15*math.sin(a);y=4.6-2.6*math.cos(a)*1.0;caixas([((x,y,.12),(.17,.15,.14),0,'#c99a62',.04)],mat('tijolo'));shofar((x+.02,y,.24),.62,(.0 if a<0 else math.pi)+(-.25 if a<0 else .25))
for q,al,inc,sd,cp in [((-4.75,2.2),2.7,(-.1,.0),9,1.35),((4.7,1.9),2.6,(.1,.1),11,1.35),((-4.55,17.0),3.0,(.0,.2),12,1.6),((4.6,17.4),3.1,(-.1,.1),14,1.6),((4.6,25.5),3.2,(-.1,.1),16,1.6),((-4.6,29.5),3.3,(.1,.1),18,1.6)]:palmeira((*q,hz(*q)-.05),al,inc,seed=sd,cocos='#8a3d18',comp=cp)
bs=[((-4.4,22.5),.55),((-3.9,22.9),.42),((4.5,21.6),.5),((4.1,32.6),.6),((4.6,33.1),.5),((-4.4,34.5),.6)];copa([((*q,hz(*q)+r*.5),r) for q,r in bs],mat('folha'),('#355f22','#a5c84e'),1800,.13)
degraus(2,mat('tijolo'),'#d9ab70',seed=71)
fim(s,2,'a3')
