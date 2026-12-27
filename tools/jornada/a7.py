from kit import *
# 7. Viagem a Roma: a tempestade (At 27)
s=cena(sol=2.1,cor='#cfe6ff',az=40,elev=38,ang=5,ceu='#5a86b8',chao='#123a4a',amb=.62,look=None,exp=.25)
R=np.random.RandomState(41);LU=lugares(6);SH=(.15,9.3,.28);SA=.30
def mar(X,Y):
    u=Y*.42+.85*nz(P3(X*.22,Y*.16,2))+.10*X;f=u%1.;cr=np.where(f<.70,ss(0,.70,f)**1.5,(1-ss(.70,1.0,f)));am=.62+.45*nz(P3(X*.33,Y*.25,5));z=1.25*am*cr-.35+.16*nz(P3(X*.9,Y*.9,3))+.05*np.sin(X*4+Y*5+3*nz(P3(X,Y,1)))
    d=np.full(X.shape,9.)
    for x,y,_ in LU:d=np.minimum(d,np.hypot((X-x),(Y-y)*1.0))
    z=z*(1-.80*ss(2.1,.9,d))+.02*ss(2.1,.9,d);q=((X-SH[0])*math.cos(SA)+(Y-SH[1])*math.sin(SA))/4.2;w=(-(X-SH[0])*math.sin(SA)+(Y-SH[1])*math.cos(SA))/2.2;e=ss(1.25,.55,np.hypot(q,w));return z*(1-.72*e)+.05*e,cr,am,d,np.hypot(q,w)
def cm(X,Y,Z):
    _,cr,am,d,e=mar(X,Y);t=ss(-.35,.85,Z);c=mix(np.broadcast_to(C('#05283c'),(*X.shape,3)),C('#0f6a80'),t[...,None]);c=mix(c,C('#3fc0b4'),(ss(.62,1.0,cr)*ss(.35,.8,am)*.75)[...,None]);n=fbm(P3(X*2.6,Y*2.6,4),4);k=ss(.80,.97,cr)*ss(-.25,.12,n)*ss(.30,.65,am);k=np.maximum(k,.60*veias(X,Y,1.15,3)*ss(-.2,.5,n+.2));k=np.maximum(k,.8*ss(.28,.0,np.abs(d-1.15+.22*n))*ss(-.35,.1,n));k=np.maximum(k,.95*ss(.16,.0,np.abs(e-.93+.10*n)));st=fbm(P3(X*3.5,Y*1.0+cr*2,8),3);k=np.maximum(k,.55*ss(.12,.34,st)*ss(.35,.9,cr));return mix(c,C('#f2fbff'),np.clip(k,0,1)[...,None])
terreno(lambda X,Y:mar(X,Y)[0],cm,mat('agua',.10,bump=.20,esc=3.0,coat=1,spec=.5,sss=.08),x=(-5.6,5.6),y=(-4,42),n=(620,1900),nome='mar');hz=lambda x,y:float(mar(np.array([[x]]),np.array([[y]]))[0][0,0])
# espuma nas cristas
N=60000;x=R.uniform(-5.4,5.4,N);y=R.uniform(-3,41,N);z,cr,am,d,e=[a[0] for a in mar(x[None],y[None])];g=(cr>.90)&(am>.55)&(fbm(P3(x*1.6,y*1.6,4),3)>-.05)&(e>.95);x,y,z=x[g],y[g],z[g];h=R.rand(len(x));espuma(np.stack([x+.05*R.randn(len(x)),y-.05+.12*R.randn(len(x)),z+.05+.22*h**4],1),.022+.075*R.rand(len(x))**3,4)
# navio
M=mat('pau',.75,bump=.3,esc=10);X=casco((SH[0],SH[1],SH[2]+.42),3.45,1.42,2.05,SA,'#a86c3c','#5f3b22',(-.07,.09),faixa='#c8452f',tab=9,proa=.95);Rn=rz(SA)@ry(-.07)@rx(.09)
B=[];
for i in range(26):
    u=-2.85+.228*i;w=1.42*(1-abs(u/3.45)**2.7)**.62*.93;B.append((X([u,0,.98]),(.108,w,.035),Rn,['#b98552','#a5754a','#c4925e'][i%3],.012))
caixas(B,M,cv=.12)
L=[]
for sg in(-1,1):
    for i in range(15):u=-2.7+.385*i;w=1.42*(1-abs(u/3.45)**2.7)**.62;z=1.27+.95*abs(u/3.45)**2.6*(1 if u>0 else .72);L.append((X([u,sg*w,z+.16]),(.035,.035,.20),Rn,'#7a5230',.01))
    k=np.array([X([u,sg*1.42*(1-abs(u/3.45)**2.7)**.62,1.27+.95*abs(u/3.45)**2.6*(1 if u>0 else .72)+.36]) for u in np.linspace(-2.75,2.75,30)]);tubo(k,.045,C('#c99a5c'),M,n=30,lados=8)
caixas(L,M)
# popa com cabeça de cisne, cabine e lanterna; proa com olho
tubo([X([-3.15,0,1.4]),X([-3.75,0,2.0]),X([-3.95,0,2.75]),X([-3.55,0,3.25]),X([-3.15,0,3.10])],[.30,.24,.17,.13,.12],C('#f0e2c4'),mat('pele2',.5),n=20);q,f=esfera(14);junta([((q*np.array([.22,.15,.15])+np.array([-3.10,0,3.08]))@Rn.T+(X([0,0,0])),f,C('#f0e2c4')),((q*np.array([.17,.07,.05])+np.array([-2.84,0,3.00]))@Rn.T+X([0,0,0]),f,C('#e8902f'))]+[((q*.035+np.array([-3.03,sg*.125,3.14]))@Rn.T+X([0,0,0]),f,C('#101010')) for sg in(-1,1)],None,mat('pele2',.5))
caixas([(X([-2.0,0,1.42]),(.62,.72,.44),Rn,'#c08a52',.04),(X([-2.0,0,1.92]),(.74,.84,.06),Rn,'#b5402c',.03)]+[(X([-1.37,sg*.33,1.42]),(.02,.15,.20),Rn,'#ffb04a',.02) for sg in(-1,1)],M);caixas([(X([-2.0-.30+.6*j,-.73,1.45]),(.14,.02,.15),Rn,'#ffb04a',.02) for j in(0,1)]+[(X([-1.365,sg*.33,1.42]),(.02,.14,.19),Rn,'#ffb04a',.02) for sg in(-1,1)],mat('acesa',.6,emit=2.6))
o=X([-2.65,0,2.35]);tubo([X([-2.65,0,1.0]),X([-2.65,0,1.8]),o],.04,C('#6b4527'),M,n=4,lados=8);junta([(q*np.array([.12,.12,.16])+o+[0,0,.12],f,C('#ffc45a'))],None,mat('lant',.5,emit=5));luz(tuple(o+np.array([0,-.35,.2])),32,'#ffb050',.15);luz(tuple(X([.2,-1.0,2.6])),95,'#ffc070',.5)
# mastro partido e vela rasgada
tubo([X([.35,0,.6]),X([.35,0,2.6]),X([.38,.02,4.5])],[.15,.12,.09],C('#8a5c34'),M,n=8);gv=.42
V_=lambda a,b,c:X([.38+a*math.cos(gv)-c*math.sin(gv),-a*math.sin(gv)-c*math.cos(gv),b])
tubo([V_(-2.05,4.45,.06),V_(0,4.15,.08),V_(2.05,3.75,.06)],[.045,.08,.045],C('#8a5c34'),M,n=10)
n,m=130,110;U,W_=np.meshgrid(np.linspace(-1,1,n),np.linspace(0,1,m));bal=.78*np.sin(np.pi*W_*.9+.12)*(1-.5*U*U)+.07*np.sin(U*9+W_*7);P=np.stack([V_(u*(1.92-.12*w),4.10-.35*u-2.55*w,-.12-b*.8) for u,w,b in zip(U.ravel(),W_.ravel(),bal.ravel())]);bo=.80+.16*nz(P3(U*3.2,U*0,1))+.08*nz(P3(U*9,U*0,2));bu=np.hypot((U-.42)/.22,(W_-.48)/.17)+.35*nz(P3(U*5,W_*5,3));bu2=np.hypot((U+.50)/.13,(W_-.66)/.12)+.35*nz(P3(U*6,W_*6,4));ok=(W_<bo)&(bu>1)&(bu2>1);F=grade(n,m);F=F[ok.ravel()[F].all(1)];c=np.where((((U*.5+.5)*7)%2<1)[...,None],C('#c9402f'),C('#f6e6c6'))*(1+.16*fbm(np.stack([U*14,W_*14,0*U],-1),3))[...,None];malha(P,F,c.reshape(-1,3),mat('vela',.9,bump=.25,esc=24,sheen=.3,spec=.15,sss=.12),nome='vela')
for a,b in [(V_(-2.0,4.4,.06),X([-2.6,.9,1.4])),(V_(2.0,3.75,.06),X([2.4,-.9,1.6])),(X([.38,0,4.4]),X([3.3,0,2.2])),(X([.38,0,4.4]),X([-2.6,.6,1.9])),(X([.36,0,3.6]),X([.9,1.35,1.5])),(X([.36,0,3.6]),X([.9,-1.35,1.5]))]:tubo([a,(a+b)/2+[0,0,-.12],b],.016,C('#e8d8b0'),mat('corda',.9),n=10,lados=6)
boneco('paulo',X([.62,-.62,1.02]),4,1.34,tira=('troncot','troncof','paredec','ferroj','argola','portac','ferroc','capim','base','jadg','jaeg'),tilt=-13)
barril(X([2.45,.25,1.02]),.78);barril(X([2.35,-.38,1.02]),.70,cor='#8a5630');pote(X([1.65,-.75,1.02]),.70,'#c9854c',faixa='#7a2a1c');pote(X([-.55,.75,1.02]),.70);pote(X([-1.05,.60,1.02]),.62,'#8a4f30')
for i,p in enumerate([[-.65,-.45],[-.95,-.62],[-.78,-.52]]):junta([((q*np.array([.30,.22,.17]))@Rn.T+X([*p,1.17+(.22 if i==2 else 0)]),f,C('#d9bd8c'))],None,mat('tecido',.92,bump=.35,esc=26,sheen=.3,spec=.15))
# espuma na proa e no costado
t=R.uniform(-1,1,900);sg=R.choice([-1,1],900);w=1.42*np.clip(1-np.abs(t)**2.7,0,1)**.62;P=np.stack([t*3.6,sg*(w+.12+.18*R.rand(900)),0*t],1)@rz(SA).T+np.array([SH[0],SH[1],0]);P[:,2]=[hz(a,b) for a,b in P[:,:2]];P[:,2]+=.05+.30*R.rand(900)**3;espuma(P,.03+.09*R.rand(900)**3,6)
a=R.rand(420)*6.28;h=R.rand(420);P=X([3.55,0,.3])+np.stack([.25*h*np.cos(a)+.55*h,.6*h*np.sin(a),1.5*h**1.3],1);espuma(P,.02+.075*R.rand(420)**2,7)
# relâmpago
def raio(p,q,seed,r=.035,n=16):
    Q=np.random.RandomState(seed);t=np.linspace(0,1,n)[:,None];K=np.array(p)*(1-t)+np.array(q)*t;K[1:-1]+=Q.randn(n-2,3)*np.array([.26,.05,.10]);tubo(K,r*(1.15-.8*t[:,0]),C('#e8f4ff'),mat('raio',.5,emit=26),n=n,lados=8);return K
K=raio((-3.1,16.0,8.6),(-4.35,16.0,.1),3);raio(K[6],K[6]+np.array([.62,0,-2.4]),5,.018,9);raio(K[9],K[9]+np.array([-.75,0,-1.7]),8,.015,8);luz((-3.6,15.2,4.2),420,'#a9d4ff',1.2)
# pedaços do navio: onde se pisa
def jangada(k,x,y,z):
    Q=np.random.RandomState(k+3);a=(.10,-.14,.06,-.10,.16)[k];A=rz(a);B=[];n=6
    for i in range(n):
        l=.98+.20*Q.rand();B.append((np.array([Q.uniform(-.06,.06),-.80+1.6*(i+.5)/n,z-.06])@A.T+[x,y,0],(l,.128,.065),A@rx(Q.uniform(-.03,.03)),['#b98552','#a06a3e','#c99a62','#8f5f38'][Q.randint(4)],.025))
    for sx in(-.62,.62):B.append((np.array([sx,0,z-.20])@A.T+[x,y,0],(.10,.92,.075),A,'#7a5230',.03));B.append((np.array([sx,0,z-.36])@A.T+[x,y,0],(.12,.80,.10),A,'#6a4426',.04))
    for i in range(n):
        for sx in(-.62,.62):B.append((np.array([sx,-.80+1.6*(i+.5)/n,z+.012])@A.T+[x,y,0],(.022,.022,.012),A,'#4a4440',.008))
    caixas(B,M,cv=.12,seed=k);f=lambda R_,u,t:R_*(1+.2*np.cos(t*2+u*120))
    for sx in(-.80,.80):K=np.array([[sx,-.92,z-.10],[sx,-.88,z+.02],[sx,0,z+.045],[sx,.88,z+.02],[sx,.92,z-.10]])@A.T+[x,y,0];tubo(K,.036,C('#e0c890'),mat('corda',.9),n=60,lados=10,f=f)
for k,(x,y,z) in enumerate(LU):jangada(k,x,y,z);t=np.linspace(0,6.28,190);r=1.10+.16*R.randn(190);P=np.stack([x+r*np.cos(t)*1.05,y+r*np.sin(t),0*t],1);P[:,2]=[hz(a,b)+.04 for a,b in P[:,:2]];espuma(P,.02+.075*R.rand(190)**2,k+20)
for x,y,a,d in[(3.4,21.8,.4,1),(-3.3,25.2,1.9,1),(3.5,29.0,1.0,1),(-2.4,20.0,2.4,1),(-3.6,4.0,.8,1)]:barril((x,y,hz(x,y)+.12),.85,a,d)
L=[]
for i in range(26):x=R.uniform(-4.6,4.6);y=R.uniform(16.5,37);L.append(((x,y,hz(x,y)+.08),(.45+.4*R.rand(),.09,.045),rz(R.rand()*3.1)@ry(R.uniform(-.25,.25)),['#b98552','#8f5f38','#c99a62'][i%3])) if min(math.hypot(x-q_[0],y-q_[1]) for q_ in LU)>1.5 else None
caixas(L,M,r=.02,cv=.15)
pedras([((x,y,.05),(a,a*.8,a*1.15),i,i+170) for i,(x,y,a) in enumerate([(-4.8,20.8,1.0),(-4.2,21.6,.6),(4.7,24.6,1.1),(4.2,25.7,.6),(-4.8,30.2,1.1),(-4.1,31.1,.55),(4.8,33.6,1.05),(4.9,12.6,.9),(-5.0,7.2,.9),(4.6,3.2,.8),(4.0,3.9,.5),(-4.4,2.2,.6)])],mat('rocham',.45,bump=.45,esc=4,coat=.4),'#3f5058',n=36)
for x,y,a in [(-4.8,20.8,1.0),(4.7,24.6,1.1),(-4.8,30.2,1.1),(4.8,33.6,1.05),(4.9,12.6,.9),(-5.0,7.2,.9),(4.6,3.2,.8)]:
    n_=260;t=R.rand(n_)*6.28;h=R.rand(n_);espuma(np.stack([x+a*(.95+.25*R.rand(n_))*np.cos(t),y+a*(.85+.25*R.rand(n_))*np.sin(t),.05+a*.9*h**2.5],1),.02+.08*R.rand(n_)**2,int(y*9))
fim(s,6,'a7')
