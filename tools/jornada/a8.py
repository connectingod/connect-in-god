from kit import *
# 8. Nova Jerusalém (Ap 21 e 22)
s=cena(sol=3.3,cor='#fff0cc',az=-32,elev=50,ang=5,ceu='#bcd6ff',chao='#ffe0b0',amb=.80,look=None,exp=-.28)
R=np.random.RandomState(55);LU=lugares(7)
OU=mat('ouro3',.12,metal=.22,coat=1,bump=.03,esc=3,sss=.06);PR=mat('perola',.12,coat=1,spec=.6,sss=.25,sheen=.4);GM=mat('gemab',.05,coat=1,spec=.8,sss=.18);JA=mat('jaspe',.10,coat=1,spec=.6,sss=.15)
G='#ffb52e';G2='#ffcf62'
PED=[('jaspe','#7fcf9a'),('safira','#1c4fd8'),('calcedônia','#8fd0e6'),('esmeralda','#12a45a'),('sardônica','#d8703c'),('sárdio','#c81e2c'),('crisólito','#c8d83a'),('berilo','#2fc4b8'),('topázio','#ffb01e'),('crisópraso','#5fd07a'),('jacinto','#6a3fd8'),('ametista','#a04ad8')]
# rua de ouro e rio da água da vida (Ap 21:21; 22:1)
cx=lambda Y:.55*np.sin(Y*.33+.4)*ss(15,19,Y);lr=lambda Y:2.55
def rio(X,Y):return -.06+.020*np.sin(Y*3.2+1.5*nz(P3(X*.8,Y*.6,2)))+.012*np.sin(X*6+Y*5)
def crio(X,Y,Z):
    a=np.abs(X-cx(Y))/2.45;d=np.full(X.shape,9.)
    for x,y,_ in LU:d=np.minimum(d,np.hypot(X-x,Y-y))
    c=mix(np.broadcast_to(C('#35b6f0'),(*X.shape,3)),C('#b8f4ff'),(ss(.45,1,a)*.85)[...,None]);k=veias(X,Y*.7,1.0,1)*.62;f=.7*ss(.12,.30,fbm(P3(X*3.2,Y*.55,3),4));n=.08*nz(P3(X*3,Y*3,1));
    for r0,w,q in((1.14,.07,.9),(1.42,.035,.5)):k=np.maximum(k,q*ss(w,0,np.abs(d+n-r0)))
    return mix(c,C('#ffffff'),np.clip(np.maximum(k,f*.6),0,1)[...,None])
terreno(rio,crio,mat('agua',.05,bump=.12,esc=2.4,coat=1,spec=.6,sss=.12),x=(-4.2,4.2),y=(13,42),n=(420,1200),nome='rio')
L=[];Gd=['#ffc53a','#ffbb2a','#ffd050','#fdb424']
for j in range(42):
    y=14.0+j*.66
    for sg in(-1,1):
        x0=float(cx(np.array(y)))+sg*2.52
        for i in range(5):
            x=x0+sg*(.36+i*.80+(-.30 if j%2 else 0))
            if abs(x)<6.2:L.append(((x,y,.05),(.393,.323,.07),0,Gd[R.randint(4)]))
caixas(L,OU,k=1,r=.03,cv=.04);terreno(lambda X,Y:.045+0*X,lambda X,Y,Z:np.broadcast_to(C('#e89a1c'),(*X.shape,3)),OU,x=(2.9,5.6),y=(14,42),n=(3,3));terreno(lambda X,Y:.045+0*X,lambda X,Y,Z:np.broadcast_to(C('#e89a1c'),(*X.shape,3)),OU,x=(-5.6,-2.9),y=(14,42),n=(3,3))
for sg in(-1,1):
    K=np.array([(float(cx(np.array(y)))+sg*2.50,y,.10) for y in np.linspace(14,42,90)]);tubo(K,.10,C('#fff2dc'),PR,n=90,lados=12);e,f=esfera(9);Q=[]
    for i,y in enumerate(np.arange(16.6,41,1.02)):Q.append((e*np.array([.13,.13,.09])+np.array([float(cx(np.array(y)))+sg*2.50,y,.20]),f,C(PED[(i+(0 if sg<0 else 6))%12][1])))
    junta(Q,None,GM)
# árvores da vida nas duas margens, com doze frutos (Ap 22:2)
FR=['#ff4a3c','#ffa21e','#ffd83a','#c83cb0','#ff7ab0','#8a3fd8','#e8302a','#ffc04a','#6fd03a','#ff8a5a','#d8d23a','#3f8af0']
for q,h,r,sd in [((-4.05,17.8),1.7,.95,1),((4.15,18.4),1.7,.95,2),((-3.85,23.6),1.75,1.0,3),((4.25,24.6),1.7,.95,4),((-4.2,29.6),1.75,1.0,5),((3.9,30.8),1.75,1.0,6),((-4.1,35.6),1.7,.95,7),((4.1,36.8),1.7,.95,8)]:
    arvore((*q,.08),h,r,sd,('#2f8a44','#b4e86a'),None,'#a8784e',N=3600,tam=.12);e,f=esfera(10);Q=[]
    for i in range(30):
        d=R.randn(3);d[1]=-abs(d[1])*1.1;d[2]*=.75;d/=np.linalg.norm(d);Q.append((e*.085+np.array([q[0],q[1],h+.08])+d*np.array([r*1.45,r*1.3,r*.95]),f,C(FR[i%12])))
    junta(Q,None,mat('fruto',.3,coat=.5,emit=.12));p,g=torno([(.55,0),(.62,.10),(.50,.16),(.46,.05)],40,(*q,.10));junta([(p,g,C('#fff2dc'))],None,PR);capim(np.stack([q[0]+.48*np.sqrt(R.rand(260))*np.cos(np.linspace(0,60,260)),q[1]+.48*np.sqrt(R.rand(260))*np.sin(np.linspace(0,60,260)),np.full(260,.12)],1),FO(),('#3f9a3a','#c4ee7a'),.20,sd);flores([(q[0]+.40*math.cos(a),q[1]+.40*math.sin(a),.14) for a in np.linspace(.3,6,8)],['#ffffff','#ffe27a','#ff9ac0'],.07,sd)
# muro: doze fundamentos de pedras preciosas, jaspe em cima, portas de pérola (Ap 21:18-21)
yw=6.6;hf=.108;L=[]
seg=[(-5.6,-3.55),(-2.65,-.62),(.62,2.65),(3.55,5.6)]
for k,(nm,co) in enumerate(PED):
    for a,b in seg:
        n=max(1,int((b-a)/.42));w=(b-a)/n/2
        for i in range(n):L.append(((a+w*(2*i+1),yw-.10-.012*(12-k),.05+hf*(k*2+1)/2*1.0),(w*.965,.30,hf/2*.93),0,np.clip(C(co)*(.92+.30*R.rand()),0,1),.02))
caixas(L,GM,k=1,cv=.12,seed=4);z0=.05+12*hf
L=[];J=['#a4e6c4','#c4f2d8','#8fdcb4','#d8f8e6']
for a,b in seg:
    n=max(1,int((b-a)/.40));w=(b-a)/n/2
    for j in range(4):
        for i in range(n):L.append(((a+w*(2*i+1),yw,z0+.16+.32*j),(w*.97,.24,.155),0,J[R.randint(4)]))
    for i in range(int((b-a)/.5)):L.append(((a+.25+i*.5,yw-.10,z0+1.28+.17),(.15,.10,.16),0,J[1]))
caixas(L,JA,r=.04,cv=.06);A=[]
for a,b in seg:A+=[(((a+b)/2,yw-.06,z0+.02),((b-a)/2+.02,.29,.035),0,G),(((a+b)/2,yw-.02,z0+1.29),((b-a)/2+.02,.28,.040),0,G)]
caixas(A,OU,r=.02,cv=.02)
def porta(x,e=1):
    "uma só pérola, com o vão em arco (Ap 21:21)"
    e_,f=esfera(110);t=np.array([1.02,.78,1.08])*e;p=e_*t;lx,hz_=.56*e,.86*e;zb=1.02*e;zz=p[:,2]+zb;ar=np.where(np.abs(p[:,0])<lx,hz_+np.sqrt(np.maximum(0,lx**2-p[:,0]**2))*1.12,-9);vao=(zz<ar);f=f[~vao[f].any(1)];f=f[(zz[f]>0).all(1)];iri=np.stack([np.sin(e_[:,2]*4+e_[:,0]*3+q) for q in(0,2.1,4.2)],1);junta([(p+[x,yw-.05,zb],f,np.clip(C('#fff0ea')*.96+.085*iri,0,1))],None,PR,'perola')
    X_=np.r_[np.full(8,-lx),-lx*np.cos(np.linspace(0,math.pi,30)),np.full(8,lx)];Z=np.r_[np.linspace(0,hz_,8),hz_+lx*1.12*np.sin(np.linspace(0,math.pi,30)),np.linspace(hz_,0,8)];Y=-t[1]*np.sqrt(np.maximum(.02,1-(X_/t[0])**2-((Z-zb)/t[2])**2));tubo(np.stack([x+X_,yw-.05+Y,Z],1),.075*e,C(G),OU,n=46,lados=12)
    n,m=46,10;V_,U=np.meshgrid(np.linspace(0,1,m),np.arange(46),indexing='ij');malha(np.stack([x+X_[U],yw-.05+Y[U]*(1-V_)+.35*V_,Z[U]],-1),grade(n,m),C('#fff0e6'),PR,nome='tunel')
    caixas([((x,yw+.32,.65*e),(lx,.02,.85*e),0,'#ffe9a8',.02)],mat('gloria',.6,emit=1.15));luz((x,yw-1.2,.7),16,'#ffe2a0',.3);s_,g=esfera(14)
porta(0,1.22);porta(-3.1,1.0);porta(3.1,1.0)
# cidade de ouro puro, em degraus até a luz (Ap 21:18)
T_=[];W=[];V=[];D=[];GE=[]
def predio(x,y,w,d,h,tp,z=0):
    T_.append(((x,y+d/2,z+h/2),(w/2,d/2,h/2),0,Gd[R.randint(4)],.05));T_.append(((x,y+d/2,z+h+.02),(w/2+.05,d/2+.05,.045),0,'#fff0c8',.02));nw=max(2,int(w/.25));nh=max(1,int(h/.80))
    for i in range(nw):
        for j in range(nh):
            zz=z+h-.46-.80*j
            if zz>z+.25:W.append(((x-w/2+w*(i+.5)/nw,y-.006,zz),(.050,.014,.245),0,'#fff0b0',.045))
        if i==0:
            for q in range(1,nh+1):T_.append(((x,y+d/2,z+h-.80*q-.05),(w/2+.03,d/2+.03,.03),0,'#ffe6a4',.01))
    if tp==1:
        for q,(r_,h_) in enumerate(((.37,.20),(.26,.20),(.15,.18))):T_.append(((x,y+d/2,z+h+.06+.20*q+.10),(w*r_,d*r_,.10),0,['#ffd050','#fff0c8','#ffd050'][q],.03))
        n_=8;a_=np.linspace(0,2*np.pi,n_,endpoint=False);P_=[np.array([0,0,.34])]+[np.array([math.cos(t)*.17,math.sin(t)*.17,.17]) for t in a_]+[np.array([0,0,0])];F_=[[0,1+i_,1+(i_+1)%n_] for i_ in range(n_)]+[[n_+1,1+(i_+1)%n_,1+i_] for i_ in range(n_)];pp=np.array([P_[i_] for f_ in F_ for i_ in f_])+[x,y+d/2,z+h+.68];GE.append((pp,np.arange(len(pp)).reshape(-1,3),np.repeat(np.clip(C(PED[R.randint(12)][1])*(.8+.5*R.rand(len(F_)))[:,None],0,1),3,0)))
    if tp==2:V.append((x,y+d/2,z+h+.05,w))
    if tp==3:T_.append(((x,y+d/2,z+h+.28),(w*.30,d*.30,.26),0,'#ffd878',.04));p,g=torno([(w*.27,0),(w*.20,.30),(w*.08,.75),(0,1.05)],28,(x,y+d/2,z+h+.54));D.append((p,g,C('#fff4e4')))
    if tp==4:
        for i in range(int(w/.24)):T_.append(((x-w/2+.12+i*.24,y,z+h+.13),(.07,.05,.08),0,'#ffe29a',.02))
for y,h0,xs in [(7.8,1.6,[-4.9,-4.05,-3.1,-2.1,-1.3,1.3,2.1,3.1,4.05,4.9]),(8.9,2.45,[-4.6,-3.6,-2.6,-1.55,1.55,2.6,3.6,4.6]),(10.1,3.15,[-4.1,-3.0,-1.95,1.95,3.0,4.1]),(11.3,4.0,[-3.4,-2.2,2.2,3.4]),(12.4,4.8,[-2.65,2.65])]:
    for i,x in enumerate(xs):predio(x+R.uniform(-.05,.05),y+R.uniform(-.06,.06),R.uniform(.78,.98),.95,h0*(R.uniform(.88,1.14)),[1,2,3,1,2,3,1,3,2,1][(i+int(y))%10])
caixas(T_,OU,r=.05,cv=.05,suja=.10);caixas(W,mat('jan',.6,emit=.9),k=1,r=.01);junta(D,None,PR);ge=junta(GE,None,GM);ge.data.polygons.foreach_set('use_smooth',np.zeros(len(ge.data.polygons),bool))
for i,(x,y,z,w) in enumerate(V):copa([((x,y-.05,z+.10),w*.40),((x-w*.25,y-.1,z+.06),w*.28),((x+w*.25,y-.1,z+.06),w*.28)],FO(),('#2f8a44','#b4e86a'),420,.085,i);flores([(x+w*.32*math.cos(a),y-.1+w*.3*math.sin(a),z+.10) for a in np.linspace(3.4,6.0,5)],['#ffffff','#ff9ac0','#ffe27a'],.06,i,.16)
# rua central e queda do rio até a porta
n,m=60,120;U,V_=np.meshgrid(np.linspace(-1,1,n),np.linspace(0,1,m));Y=7.3+7.2*V_;Z=.04+2.75*ss(.10,.96,V_)+0*U;Z=np.floor(Z/.30)*.30+.30*ss(.55,1,(Z/.30)%1);Z=Z-(2.75)*ss(.965,1.0,V_)
c=mix(np.broadcast_to(C('#4cc2f2'),(m,n,3)),C('#ffffff'),np.clip(ss(.35,1.2,np.gradient(Z,axis=0)*22)*.6+.35*ss(.1,.35,fbm(np.stack([U*3,V_*4,0*U],-1),3)),0,1)[...,None]);malha(np.stack([U*.62,Y,Z],-1),grade(n,m),c.reshape(-1,3),mat('agua'),nome='queda')
for sg in(-1,1):caixas([((sg*.80,7.45+.36*i,(.10+2.75*float(ss(.10,.96,np.array((.15+.36*i)/7.2))))/2),(.17,.175,(.16+2.75*float(ss(.10,.96,np.array((.15+.36*i)/7.2))))/2),0,'#fff2dc',.03) for i in range(19)],PR,cv=.02)
# avenida de ouro diante da porta e nuvens
L=[]
for j in range(16):
    y=6.0-j*.62
    for i in range(5):L.append((((i-2)*.70,y,.02),(.343,.303,.07),0,Gd[R.randint(4)]))
caixas(L,OU,k=1,r=.03,cv=.04);caixas([((0,1.6,.03),(1.7,4.6,.05),0,'#e89a1c',.01)],OU);Q=[]
for sg in(-1,1):
    K=np.array([(sg*1.72,y,.06) for y in np.linspace(-3,6.1,20)]);tubo(K,.10,C('#fff2dc'),PR,n=20,lados=12)
    for i in range(12):Q.append((esfera(9)[0]*np.array([.12,.12,.09])+np.array([sg*1.72,5.8-i*.55,.15]),esfera(9)[1],C(PED[i][1])))
junta(Q,None,GM);N_=[]
for i in range(30):sg=1 if i%2 else -1;y=5.4-.62*(i//2);x=sg*R.uniform(3.2,4.7);N_.append((x,y,-.45+.10*R.rand(),.52+.22*R.rand(),R.uniform(-.2,.2),1+i%3))
for i in range(16):sg=1 if i%2 else -1;N_.append((sg*R.uniform(5.3,5.9),17+i*1.35,.15,.40+.15*R.rand(),R.uniform(1.2,1.9),1+i%3))
nuvens(N_,('#e8c9d8','#fff6ec'),sss=.2);terreno(lambda X,Y:-.30+0*X,lambda X,Y,Z:np.broadcast_to(C('#fff0dc'),(*X.shape,3)),mat('nuv'),n=(4,4))
for q,a,v in[((-1.0,2.2,.11),.5,0),((1.05,3.6,.11),2.7,0),((.35,1.2,.11),1.8,0),((-2.6,5.0,2.6),.3,1),((2.3,4.3,2.9),2.8,1)]:pomba(q,1.35,a,voa=bool(v))
# pedras preciosas lapidadas: onde se pisa
def lapidada(k,x,y,z,cor,r=1.0,n=10):
    a=np.linspace(0,2*np.pi,n,endpoint=False)+.31*k;b=a+np.pi/n;R1=np.stack([np.cos(a)*r*.70,np.sin(a)*r*.70,0*a+z],1);R2=np.stack([np.cos(b)*r*.93,np.sin(b)*r*.93,0*a+z-.13],1);R3=np.stack([np.cos(a)*r*1.08,np.sin(a)*r*1.08,0*a+z-.34],1);R4=np.stack([np.cos(b)*r*.80,np.sin(b)*r*.80,0*a-.25],1);c0=C(cor);F=[];P=[];Cc=[];Q=np.random.RandomState(k)
    def tri(*v):i=len(P);P.extend(v);F.append([i,i+1,i+2]);g=.72+.62*Q.rand();Cc.extend([np.clip(c0*g+.10*(g-.9),0,1.2)]*3)
    o=np.array([0,0,z])
    for i in range(n):
        j=(i+1)%n;P_=len(P);P.extend([o,R1[i],R1[j]]);F.append([P_,P_+1,P_+2]);Cc.extend([np.clip(c0*1.12+.06,0,1.3)]*3);tri(R1[i],R2[i],R1[j]);tri(R2[i],R2[j],R1[j]);tri(R2[i],R3[j],R2[j]);tri(R2[i],R3[i],R3[j]);tri(R3[i],R4[i],R3[j]);tri(R4[i],R4[j],R3[j])
    malha(np.array(P)+[x,y,0],np.array(F),np.array(Cc),mat('lapid',.07,coat=1,spec=.9,sss=.12,emit=.10),liso=False,nome='lapid');p,g=torno([(r*1.10-.03,z-.40),(r*1.10+.05,z-.36),(r*1.10+.05,z-.30),(r*1.10-.03,z-.27)],60,(x,y,0));junta([(p,g,C(G))],None,OU);luz((x,y-1.25,.45),7,cor,.2)
for k,(x,y,z) in enumerate(LU):lapidada(k,x,y,z,['#1c55e0','#10a85c','#ffab1a','#d81e30','#9a40dc'][k])
fim(s,7,'a8',{'fund':[p[0] for p in PED]})
