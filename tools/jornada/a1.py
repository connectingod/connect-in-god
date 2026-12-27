from kit import *
# 1. Tendas de Abraão: noite no deserto (Gn 12:8; 15:5; 18:1)
s=cena(sol=1.0,cor='#7fa4ff',az=-42,elev=46,ang=3,ceu='#1f3fd0',chao='#4a1f8c',amb=.62,look='AgX - Punchy',exp=.95)
R=np.random.RandomState(4)
LG=[(.9,2.9,1.55,.95)] # lago
def dun(X,Y):
    w=X*.55+Y*.42+1.1*nz(P3(X*.16,Y*.16,1.));u=(w/2.6)%1;cr=np.where(u<.72,ss(0,.72,u),1-ss(.72,1,u));z=.50*cr*ss(.2,2.6,np.abs(X)*.7+.9*nz(P3(X*.2,Y*.2,5))+.4)+.16*nz(P3(X*.35,Y*.35,3))
    z+=.9*ss(3.3,5.2,np.abs(X))*(.6+.5*nz(P3(X*.3,Y*.22,9)))
    pl=np.exp(-((X/4.6)**2+((Y-9.3)/4.6)**2)**2);z=z*(1-.92*pl)+.03*pl
    for x,y,a,b in LG:z=z*(1-np.exp(-(((X-x)/(a+1))**2+((Y-y)/(b+1.1))**2)**2))-.55*ss(1.25,.55,np.hypot((X-x)/a,(Y-y)/b)+.12*nz(P3(X,Y,2)))
    for x,y,_ in lugares(0):z=z*(1-.8*np.exp(-((X-x)**2+(Y-y)**2)/2.2))
    return z+.012*np.sin((X*.9+Y*2.6+1.6*nz(P3(X*.5,Y*.5,4)))*6.5)*ss(-.1,.1,z)
def cd(X,Y,Z):
    c=mix(np.broadcast_to(C('#b98a55'),(*X.shape,3)),C('#f0cf96'),ss(-.1,.8,Z)[...,None]);c=c*(1+.14*fbm(P3(X*.8,Y*.8,0),4))[...,None]
    for x,y,a,b in LG:r=np.hypot((X-x)/a,(Y-y)/b);c=mix(c,C('#5c6b3a'),(ss(1.75,1.1,r+.25*nz(P3(X*1.3,Y*1.3,1)))*.75)[...,None]);c=mix(c,C('#5a4028'),(ss(1.08,.9,r)*.8)[...,None])
    return c
terreno(dun,cd,mat('areia',.92,bump=.35,esc=9,spec=.15))
hz=lambda x,y:float(dun(np.array([[x]]),np.array([[y]]))[0,0])
# lago com as estrelas refletidas
x,y,a,b=LG[0];X,Y=np.meshgrid(np.linspace(-1.5,1.5,90),np.linspace(-1.5,1.5,90));malha(np.stack([x+X*a,y+Y*b,-.17+.006*np.sin(X*18+3*nz(P3(X*2,Y*2,0)))],-1),grade(90,90),C('#0c2a6e'),mat('lago',.05,coat=1,spec=.8))
e,f=esfera(8);L=[]
for i in range(120):
    r=.97*math.sqrt(R.rand());t=R.rand()*6.28;k=(.0045+.0125*R.rand()**4);L.append((e*np.array([k*1.6,k*2.3,.004])+np.array([x+r*a*math.cos(t),y+r*b*math.sin(t)-.0,-.155]),f,C(['#ffffff','#cfe0ff','#ffe9b8'][i%3])))
junta(L,None,mat('estrela',.5,emit=7))
# tenda grande: pano em catenária sobre três mastros, frente aberta
def tenda(o,L=3.5,D=2.1,h=2.75,hf=1.55,ang=0,n=150,m=90,listras=9,luzf=260,cor=('#3a2620','#cdb08a'),abre=1):
    o=np.array(o,float);U,V=np.meshgrid(np.linspace(-1,1,n),np.linspace(-1,1,m));pk=[-.55,0,.55]
    top=np.max([h*(1-(.0 if p==0 else .10))-1.55*np.abs(U-p)**1.25*(1 if abs(p)<.01 else 1) for p in pk],0);top=np.maximum(top,h*.60*(1-ss(.72,1.0,np.abs(U))*.45))
    fr=hf+.16*np.abs(np.sin(U*math.pi*1.5))-.20*ss(.7,1,np.abs(U));bk=.55
    vf=np.clip(-V,0,1);vb=np.clip(V,0,1);z=np.where(V<0,top+(fr-top)*(vf**.80)-.10*np.sin(np.pi*vf),top+(bk-top)*(vb**.85)-.12*np.sin(np.pi*vb))
    z=z-.03*np.sin(U*40)*vf*.4;x=U*L*(1+.05*np.abs(V));y=V*D;P=np.stack([x,y,z],-1).reshape(-1,3)@rz(ang).T+o
    k=((U*.5+.5)*listras*2)%2;co=np.where((k<1)[...,None],C(cor[0]),C(cor[1]));bd=(V<-.93)|(np.abs(U)>.975);co=np.where(bd[...,None],C('#9c3226'),co);co=co*(1+.22*fbm(np.stack([U*22,V*14,0*U],-1),3))[...,None];Mt=mat('tecido',.92,bump=.35,esc=26,sheen=.3,spec=.15,sss=.0);malha(P,grade(n,m),co.reshape(-1,3),Mt,nome='tenda')
    # saias: fundo e lados até o chão
    for lado in(0,1,2):
        q=70;t=np.linspace(-1,1,q) if lado==0 else np.linspace(-.55 if abre else -1,1,q);v=np.linspace(0,1,14);T,Vv=np.meshgrid(t,v)
        if lado==0:X=T*L*1.05;Y=np.full_like(T,D)+.35*Vv+.05*np.sin(T*50)*Vv;zt=np.full_like(T,bk+.02)
        else:sg=1 if lado==1 else -1;X=sg*(L*(1+.05*np.abs(T))+.45*Vv+.05*np.sin(T*36)*Vv);Y=T*D;j=(np.clip((T+1)/2,0,1)*(m-1)).astype(int);zt=z[j,-1]
        Z=zt*(1-Vv);Pp=np.stack([X,Y,Z],-1).reshape(-1,3)@rz(ang).T+o;c=np.where((((T*9)%2)<1)[...,None],C(cor[0]),C(cor[1])*.9)*(1+.2*fbm(np.stack([X*5,Y*5,Z*3],-1),3))[...,None];malha(Pp,grade(q,14),c.reshape(-1,3),Mt)
    W_=lambda p:np.array(p)@rz(ang).T+o
    for u in(-.97,-.5,0,.5,.97):
        zf=float(np.interp(u,U[0],z[0]));tubo([W_((u*L*1.05,-D+.03,-.1)),W_((u*L*1.05,-D+.03,zf*.5)),W_((u*L*1.05,-D+.03,zf+.10))],.052,C('#7a5230'),mat('pau',.75,bump=.3,esc=10),n=8)
        tubo([W_((u*L*1.05,-D+.03,zf+.03)),W_((u*L*1.12,-D-.55,zf*.5)),W_((u*L*1.18,-D-1.05,.02))],.014,C('#d8c39a'),mat('corda',.9),n=8,lados=6)
    for p in pk:zt=float(np.interp(p,U[0],z[m//2]));tubo([W_((p*L,0,-.1)),W_((p*L,0,1)),W_((p*L,0,zt+.18))],.06,C('#7a5230'),mat('pau'),n=8)
    # borda recortada
    nb=26;Q=[]
    for i in range(nb):
        u=-1+(i+.5)*2/nb;zz=float(np.interp(u,U[0],z[0]));w=L*1.05*2/nb/2*.92;q=np.array([W_((u*L*1.05+a*w,-D-.012+.02*b,zz-.24*b*(1 if abs(a)<.6 else .62))) for b in(0,.5,1) for a in(-1,-.5,0,.5,1)]);Q.append((q,grade(5,3),C(['#c8452f','#f0b63c'][i%2])))
    junta(Q,None,Mt)
    if luzf:luz(W_((0,-.3,1.35)),luzf,'#ffa552',.25)
tenda((-.35,11.3,0),ang=.0)
# dentro da tenda: tapetes, almofadas, potes, lâmpada
def tapete(c,h,ang,cores,seed=1):
    n,m=90,60;U,V=np.meshgrid(np.linspace(-1,1,n),np.linspace(-1,1,m));a=np.maximum(np.abs(U),np.abs(V));c1,c2,c3=[C(k) for k in cores];co=np.broadcast_to(c1,(m,n,3)).copy();co[a>.86]=c2;co[(a>.72)&(a<.80)]=c3;d=np.abs(((U*3+100)%1)-.5)+np.abs(((V*2+100)%1)-.5);co[(d<.26)&(a<.68)]=c3;co[(d<.13)&(a<.68)]=c2;co=co*(1+.2*fbm(np.stack([U*30,V*30,0*U],-1),2))[...,None];P=np.stack([U*h[0],V*h[1],.03+.012*np.sin(U*9+V*5)],-1).reshape(-1,3)@rz(ang).T+np.array(c);malha(P,grade(n,m),co.reshape(-1,3),mat('tecido'))
tapete((-.4,9.9,.02),(2.7,1.15),0,('#9c2a22','#f0c060','#1f4f6e'));tapete((-.55,8.05,.02),(1.35,.72),.08,('#1f4f6e','#f0c060','#b5402c'))
def almofada(c,t,ang,cor):p,f=esfera(20);q=np.sign(p)*np.abs(p)**.62;q=q*np.array(t);q=q@rz(ang).T+np.array(c);junta([(q,f,C(cor)*(1+.12*nz(p*6))[:,None])],None,mat('tecido'))
for c,t,a,k in [((-2.2,10.3,.24),(.42,.34,.20),.2,'#d8912c'),((-1.55,10.55,.24),(.42,.34,.20),-.2,'#b5402c'),((1.5,10.4,.24),(.45,.34,.20),.3,'#1f6f7a'),((2.15,10.1,.22),(.38,.32,.18),-.4,'#d8912c'),((-1.9,9.7,.18),(.36,.30,.16),.5,'#1f6f7a')]:almofada(c,t,a,k)
pote((2.75,10.35,0),.95,faixa='#f0c060');pote((3.25,9.75,0),.8,'#8a4f30');pote((2.55,9.55,0),.62,'#c9854c',faixa='#7a2a1c');lamparina((.1,9.9,.05),1.35,forca=26)
# fogueira
fx,fy=1.95,6.55;pedras([((fx+.62*math.cos(i*.7),fy+.62*math.sin(i*.7),.06),(.20,.17,.16),i,i+3) for i in range(9)],mat('rocha',.85,bump=.35,esc=5),'#8d8078',n=14)
for i in range(5):a=i*1.256;tubo([(fx+.42*math.cos(a),fy+.42*math.sin(a),.08),(fx,fy,.34),(fx-.12*math.cos(a),fy-.12*math.sin(a),.48)],.07,C('#4a2f1c'),mat('pau'),n=8)
chama((fx,fy,.14),1.05);luz((fx,fy-.1,.95),170,'#ff8a35',.22)
boneco('abraao',(-1.35,6.35,0),12,1.28,tira=('base','altar','capim'))
luz((-2.3,3.6,3.2),95,'#ffc48a',al=(-1.35,6.35,1.6),tam=1.1)
bicho('camelo',(3.45,8.15,.02),-168,1.28);bicho('ovelha',(-3.2,7.2,0),-35,1.05);bicho('ovelha',(-3.0,5.7,.02),-10,1.0);bicho('ovelha',(-1.9,4.4,.02),-60,.85);bicho('ovelha',(3.2,5.35,.05),-150,1.0)
tenda((-3.0,15.9,.05),L=1.6,D=1.15,h=1.75,hf=1.0,ang=.15,n=80,m=50,listras=6,luzf=60,cor=('#6b3a26','#d8bd92'));tenda((3.15,16.3,.1),L=1.5,D=1.1,h=1.7,hf=1.0,ang=-.2,n=80,m=50,listras=6,luzf=60,cor=('#2c3a4a','#cdb08a'))
# altar de pedras (Gn 12:8)
caixas([((-3.45+.42*(i%3)-(.0 if j%2 else .10),12.9+.36*(k),.17+.30*j),(.21,.18,.15),R.rand()*.2-.1,['#a8998a','#8f8378','#b8a996'][(i+j+k)%3]) for j in range(3) for i in range(3) for k in range(2)],mat('rocha'),r=.06,cv=.16)
# oásis
for q,al,inc,sd,cp in [((-4.35,9.6),3.7,(-.25,.2),2,1.75),((-4.9,12.6),4.6,(.3,.3),5,1.9),((4.75,11.9),4.4,(-.2,.3),9,1.9),((-4.15,1.6),2.5,(-.15,-.1),12,1.5),((4.35,2.6),2.9,(.25,.2),14,1.55),((-4.7,4.2),3.4,(.1,.2),17,1.5)]:palmeira((*q,hz(*q)-.05),al,inc,seed=sd,cocos='#8a3d18',verde=('#1f5a3a','#79b85a'),comp=cp)
tufos([(x+(a+.35*R.rand())*math.cos(t),y+(b+.35*R.rand())*math.sin(t),-.12,1+.6*R.rand()) for t in np.linspace(0,6.28,34)],mat('folha'),('#1d4a30','#86b35a'))
tufos([(p[0],p[1],hz(*p),.8+.5*R.rand()) for p in zip(R.uniform(-4.8,4.8,46),R.uniform(4,34,46)) if abs(p[0])>2.4],mat('folha'),('#4a5a30','#b0a866'),seed=8)
# caminho
degraus(0,mat('rochad',.8,bump=.45,esc=4),'#c99a66',seed=31)
for k,(x,y,z) in enumerate(lugares(0)):sg=1 if x<0 else -1;lamparina((x+sg*1.45,y+.15,hz(x+sg*1.45,y+.15)),1.15,forca=17)
pedras([((X_,Y_,hz(X_,Y_)+.1),(.3+.5*R.rand(),.3+.4*R.rand(),.3+.4*R.rand()),R.rand()*6,i+60) for i,(X_,Y_) in enumerate(zip(np.r_[R.uniform(-4.9,-3.3,9),R.uniform(3.3,4.9,9)],R.uniform(18,36,18)))],mat('rocha'),'#a8784e',n=20)
fim(s,0,'a1')
