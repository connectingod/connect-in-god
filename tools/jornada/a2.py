from kit import *
# 2. Travessia do mar (Êx 14:21-22)
s=cena(sol=3.4,cor='#fff1d2',az=-30,elev=52,ang=3,ceu='#9fd8ff',chao='#2f9fc0',amb=.80,look=None,exp=-.15)
R=np.random.RandomState(7)
def larg(Y,sg):return 3.05-.35*ss(13,20,Y)+.42*np.sin(Y*.55+sg*1.3)+.22*np.sin(Y*1.27+sg*2.1+1)+.12*np.sin(Y*2.9+sg)
def agua(X,Y):
    sg=np.sign(X);a=np.abs(X)-larg(Y,sg);t=np.clip(a/1.15,0,1);h=3.0+.32*np.sin(Y*.8+sg*2)+.25*nz(P3(X*.5,Y*.5,2));z=h*(1-(1-t)**2.1)+.20*np.exp(-((a-1.05)/.28)**2);fora=ss(1.0,2.2,a);z=z-.40*fora+fora*(.22*np.sin(X*1.7+Y*1.1+2*nz(P3(X*.4,Y*.4,1)))+.12*np.sin(X*3.3-Y*2.3))
    z+=.075*np.sin(Y*7+2.5*nz(P3(X*1.5,Y*1.2,3))+a*2)*np.sin(np.pi*np.clip(t,0,1));return np.where(a>0,z,-.35)
def cag(X,Y,Z):
    sg=np.sign(X);a=np.abs(X)-larg(Y,sg);t=np.clip(a/1.15,0,1);c=mix(np.broadcast_to(C('#04568f'),(*X.shape,3)),C('#12a8cf'),ss(.0,.75,t)[...,None]);c=mix(c,C('#7fe6ea'),(ss(.62,1,t)*.8)[...,None]);c=mix(c,C('#0a78ae'),(ss(1.2,2.4,a)*.75)[...,None])
    st=fbm(P3(Y*3.2,a*1.0,4),4);k=ss(.10,.34,st)*ss(.05,.5,t)*(1-ss(1.2,1.9,a))*.55;cr=np.exp(-((a-1.08)/.30)**2)*ss(-.35,.15,fbm(P3(X*2.3,Y*2.3,1),4));w=np.abs(np.sin(X*1.9+Y*1.3+3*fbm(P3(X*.8,Y*.8,8),3)));k=np.maximum(k,ss(1.3,2,a)*ss(.10,.0,w)*.5);k=np.maximum(k,cr);k=np.maximum(k,ss(.16,.02,t)*.8*ss(-.3,.2,nz(P3(X*4,Y*4,2))));return mix(c,C('#ffffff'),np.clip(k,0,1)[...,None])
terreno(agua,cag,mat('agua',.10,bump=.16,esc=3.2,coat=1,spec=.5,sss=.10),x=(-5.6,5.6),n=(560,1300),nome='mar')
def chao(X,Y):
    z=.05*nz(P3(X*.8,Y*.8,1))+.022*np.sin((Y*2.2+X*.7+1.3*nz(P3(X*.6,Y*.6,4)))*5.5);return z
def cch(X,Y,Z):
    c=mix(np.broadcast_to(C('#b98d55'),(*X.shape,3)),C('#f6d694'),ss(-.35,.5,fbm(P3(X*.7,Y*.7,3),4))[...,None]);b=np.minimum(np.abs(X-larg(Y,1)),np.abs(X+larg(Y,-1)));b=np.where(np.abs(X)>larg(Y,np.sign(X)),0,b);c=mix(c,C('#5e6a55'),(ss(1.0,.0,b+.3*nz(P3(X*2,Y*2,2)))*.72)[...,None]);k=ss(.16,.0,np.abs(b-.30-.12*np.sin(Y*3)-.1*nz(P3(X*3,Y*3,6))))*.75;return mix(c,C('#ffffff'),k[...,None])
terreno(chao,cch,mat('areiam',.62,bump=.35,esc=10,spec=.35),x=(-4.2,4.2),n=(300,1000))
hz=lambda x,y:float(chao(np.array([[x]]),np.array([[y]]))[0,0])
# crista de espuma
P=[];r=[]
for i in range(7600):
    y=R.uniform(-3,41);sg=R.choice([-1,1]);a=1.02+.20*R.randn();x=sg*(float(larg(np.array(y),sg))+a);k=.035+.12*R.rand()**3*(1-min(1,abs(a-1.02)));P.append([x,y,0]);r.append(k)
P=np.array(P);P[:,2]=agua(P[:,0][None],P[:,1][None])[0]+np.array(r)*.35;kp=fbm(P3(P[:,0]*.9,P[:,1]*.9,3),3)>-.16;espuma(P[kp],np.array(r)[kp],2)
P=[];r=[]
for i in range(2600):y=R.uniform(-3,41);sg=R.choice([-1,1]);x=sg*(float(larg(np.array(y),sg))-.02+.09*R.randn());P.append([x,y,.02]);r.append(.02+.06*R.rand()**3)
espuma(P,r,3)
# peixes na parede de água
cs=[('#ff7a2c','#ffd9a0'),('#ffc83a','#fff2c0'),('#ff5f6e','#ffd0c8'),('#4fd6c0','#e0fff4'),('#8a7cf0','#e4dcff')]
for i in range(26):
    sg=1 if i%2 else -1;y=1+i*1.42+R.uniform(-.3,.3);a=R.uniform(.42,.75);x=sg*(float(larg(np.array(y),sg))+a);z=float(agua(np.array([[x]]),np.array([[y]]))[0,0]);peixe((x,y-.05,z+.03),.62+.36*R.rand(),(0 if R.rand()<.5 else math.pi)+R.uniform(-.25,.25),cs[i%5],R.uniform(-.35,.35))
# fundo do mar: corais, algas, estrelas e conchas
for i in range(20):
    sg=1 if i%2 else -1;y=.6+i*1.75+R.uniform(-.4,.4);x=sg*(float(larg(np.array(y),sg))-.42-.15*R.rand());coral((x,y,-.05),.62+.35*R.rand(),['#ff5a4a','#ff9a3c','#ff6fa0','#ffd04a','#b06cf0'][i*3%5],i)
    if min(math.hypot(x-sg*.35-q[0],y+.85-q[1]) for q in lugares(1))>1.35:alga((x-sg*.35,y+.85,-.03),.85+.5*R.rand(),seed=i)
for i in range(16):
    x=R.uniform(-2.0,2.0);y=R.uniform(.5,35)
    if min(math.hypot(x-q[0],y-q[1]) for q in lugares(1))<1.25 or math.hypot(x,y-8.3)<2:continue
    (estrelamar if i%2 else concha)((x,y,hz(x,y)+.05),.20+.10*R.rand(),R.rand()*6,['#ff7a4a','#ffe1cf','#ffb84a','#f7c6d8'][i%4])
pedras([((sg*(float(larg(np.array(y),sg))-.25),y,.12),(.45+.3*R.rand(),.4,.35),R.rand()*6,int(y*10)) for sg in(-1,1) for y in R.uniform(0,36,10)],mat('rocha',.7,bump=.35,esc=5),'#5f7472',n=20)
# Moisés no alto de uma rocha
Q=[]
pedras([((.0,8.7,.35),(1.55,1.25,1.45),.3,77,.62),((-1.15,8.1,.15),(.85,.75,.75),1.1,79,.6),((1.25,8.3,.12),(.75,.7,.62),2.1,83,.6),((.55,7.5,.05),(.55,.5,.42),.4,85,.6)],mat('rocha'),'#b39a78',n=40)
boneco('moises',(-.02,8.45,1.16),0,1.42,tira=('tabuas','base','galhos','folhas','fogo'))
bicho('camelo',(1.75,12.9,.02),62,1.25);bicho('camelo2',(-1.5,14.3,.02),118,1.2)
for q,a in [((-.1,12.2),95),((.6,11.6),70),((-1.0,11.7),110),((-1.75,5.2),-20),((1.9,5.6),-155),((-1.1,4.0),-60)]:bicho('ovelha',(*q,.02),a,.95)
def pegadas():
    L=[];e,f=esfera(8)
    for i in range(46):y=1.0+i*.36;x=.35*math.sin(y*.5)+(.16 if i%2 else -.16);L.append((e*np.array([.075,.15,.012])+np.array([x,y,hz(x,y)+.008]),f,C('#7d6038')))
    junta(L,None,mat('areiam'))
pegadas()
degraus(1,mat('rocham',.45,bump=.4,esc=4,coat=.35),'#7fa8a4',seed=52)
fim(s,1,'a2')
