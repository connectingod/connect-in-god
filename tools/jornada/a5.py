from kit import *
# 5. Mar da Galileia (Mt 4:18-22; Lc 5:1-7)
s=cena(sol=3.9,cor='#fff0cf',az=-40,elev=46,ang=2.5,ceu='#9ccbff',chao='#4fb0d0',amb=.78,look=None,exp=-.10)
R=np.random.RandomState(21);LU=lugares(4)
ilh=[(-5.2,17.4,1.75,3.0),(5.3,15.6,1.5,2.4),(5.4,24.4,1.7,2.8),(-5.4,28.5,1.8,3.0),(5.3,34.6,1.6,2.6)]
praia=lambda X:5.35+.35*np.sin(X*1.1+.6)+.55*ss(1.5,4.6,np.abs(X))
def alt(X,Y):
    d=praia(X)-Y+.25*nz(P3(X*1.2,Y*1.2,1));z=-.75+1.0*ss(-1.6,1.5,d)+.10*nz(P3(X*.8,Y*.8,2))*ss(0,1,d)
    for x,y,a,b in ilh:r=np.hypot((X-x)/a,(Y-y)/b)+.16*nz(P3(X*.9,Y*.9,3));z=np.maximum(z,-.75+2.3*ss(1.25,.15,r)+.12*nz(P3(X*1.4,Y*1.4,4)))
    return z
def ct(X,Y,Z):
    are=mix(np.broadcast_to(C('#d3ab70'),(*X.shape,3)),C('#f6dda6'),ss(-.4,.4,fbm(P3(X*.9,Y*.9,6),4))[...,None]);g=mix(np.broadcast_to(C('#5a8a2e'),(*X.shape,3)),C('#a6bf4c'),ss(-.3,.4,fbm(P3(X*.7,Y*.7,2),4))[...,None]);k=np.where(Y<9,ss(3.9,2.6,Y+.6*nz(P3(X,Y,9))+0*X),ss(.12,.42,Z+.12*nz(P3(X*2,Y*2,5))));c=mix(are,g,k[...,None]);return mix(c,C('#9a7a4e'),(ss(.02,-.12,Z)*.7)[...,None])
terreno(alt,ct,mat('terra',.95,bump=.4,esc=7,spec=.1),x=(-5.6,5.6));hz=lambda x,y:float(alt(np.array([[x]]),np.array([[y]]))[0,0])
DX=dict(ang=-.34,o=(1.05,10.0,.10));BA=[(1.05,10.0,2.3,.95,-.34),(-3.35,9.2,1.35,.62,.55),(3.0,20.0,.01,.01,0)]
def cag(X,Y,Z):
    prof=ss(-.05,-.72,alt(X,Y));d=np.full(X.shape,9.)
    for x,y,_ in LU:d=np.minimum(d,np.hypot(X-x,Y-y)-.98)
    for x,y,a,b,g in BA[:2]:q=((X-x)*math.cos(g)+(Y-y)*math.sin(g))/a;w=(-(X-x)*math.sin(g)+(Y-y)*math.cos(g))/b;d=np.minimum(d,(np.hypot(q,w)-1)*b)
    c=mix(np.broadcast_to(C('#7fe6dc'),(*X.shape,3)),C('#1fb4d6'),ss(.0,.55,prof)[...,None]);c=mix(c,C('#0c78bf'),(ss(.55,1.0,prof)*ss(.2,2.2,d+.5*nz(P3(X*.5,Y*.5,4))))[...,None]);c=mix(c,C('#58d6e0'),(ss(1.1,.1,d)*.55)[...,None]);k=veias(X,Y,.85)*.42*ss(-.3,.3,nz(P3(X*.35,Y*.35,7))+.2)
    n=.10*nz(P3(X*3,Y*3,1))
    for r0,w,f in((.10,.10,.95),(.42,.045,.6),(.74,.03,.35)):k=np.maximum(k,f*ss(w,0,np.abs(d+n-r0)))
    zt=alt(X,Y)
    for q,w,f in((-.05,.045,.95),(-.22,.025,.6)):k=np.maximum(k,f*ss(w,0,np.abs(zt+.03*nz(P3(X*3,Y*3,5))-q)))
    return mix(c,C('#ffffff'),np.clip(k,0,1)[...,None])
terreno(lambda X,Y:onda(X,Y,.8)-.0,cag,mat('agua',.09,bump=.14,esc=2.6,coat=1,spec=.5,sss=.08),x=(-5.6,5.6),y=(3,42),n=(620,1500),nome='lago')
# aldeia de Cafarnaum: casas de basalto
Bs=['#8f8274','#a59683','#7f756b','#b3a591'];Mb=mat('basalto',.9,bump=.55,esc=6,spec=.2)
for x,y,w,d,h,a,e,t in [(-4.35,3.1,1.5,1.3,1.35,.12,1,None),(-2.65,2.3,1.35,1.2,1.15,.05,4,('#d8912c','#f6e6c4')),(-4.2,.7,1.5,1.2,1.2,.05,3,None),(4.35,3.2,1.5,1.3,1.35,-.12,2,None),(2.75,2.2,1.4,1.2,1.2,-.06,1,('#1f6f8a','#f6e6c4')),(4.2,.7,1.5,1.2,1.2,-.04,4,None)]:casa((x,y,hz(x,y)-.06),(w,d,h),a,Bs[int(abs(x*7))%4],int(x*10+50),janelas=1,enf=e,m=Mb,borda='#c9b48f',toldo=t)
# trapiche
D=[];M=mat('pau',.75,bump=.3,esc=10)
for i in range(22):D.append(((-1.15+R.uniform(-.03,.03),4.35+i*.215,.44),(.62,.098,.045),R.uniform(-.03,.03),['#a5754a','#8f6238','#b98a5a'][i%3]))
for i in range(4):
    for sg in(-1,1):o=np.array([-1.15+sg*.56,4.6+i*1.45,0]);tubo([o+[0,0,-.8],o,o+[0,0,.62+.25*(i%2)]],.085,C('#6b4527'),M,n=6,lados=10)
caixas(D,M,r=.02,cv=.12);cesto((-1.45,7.6,.49),.85,peixes=4);cesto((-.85,8.35,.49),.75,peixes=3,seed=4);lamparina((-1.55,8.6,.49),.9,forca=1)
# barco grande com vela
X=casco(DX['o'],2.35,.92,1.0,DX['ang'],'#b87a44','#7a4a28',(.0,.03));B3=lambda p:X(p)
tubo([B3([.25,0,-.1]),B3([.25,0,1.6]),B3([.25,0,3.75])],[.085,.075,.055],C('#7a5230'),M,n=8,lados=12)
gv=.55;V_=lambda a,b,c:B3([.25+a*math.cos(gv)-c*math.sin(gv),a*math.sin(gv)*-1-c*math.cos(gv),b])
tubo([V_(-1.55,3.42,.05),V_(0,3.50,.05),V_(1.55,3.42,.05)],[.03,.055,.03],C('#7a5230'),M,n=10,lados=10)
n,m=70,60;U,W_=np.meshgrid(np.linspace(-1,1,n),np.linspace(0,1,m));bal=.62*np.sin(np.pi*W_*.92+.12)*(1-.55*U*U);P=np.stack([V_(u*(1.48-.10*math.sin(math.pi*w)),3.42-2.45*w,.10+b) for u,w,b in zip(U.ravel(),W_.ravel(),bal.ravel())]);fx=((W_>.16)&(W_<.30))|((W_>.72)&(W_<.86));c=np.where(fx[...,None],C('#d8452f'),C('#fff0d2'))*(1-.16*(np.abs(((U*2.5+10)%1)-.5)<.03))[...,None]*(1+.10*fbm(np.stack([U*14,W_*14,0*U],-1),3))[...,None];malha(P,grade(n,m),c.reshape(-1,3),mat('vela',.9,bump=.25,esc=24,sheen=.3,spec=.15,sss=.12),nome='vela')
for u in(-1,1):tubo([V_(u*1.40,.98,.30),V_(u*1.1,.75,-.3),B3([-1.3,u*.6,.75])],.014,C('#e8d8b0'),mat('corda',.9),n=10,lados=6)
tubo([B3([.25,0,3.6]),B3([1.5,0,2.3]),B3([2.45,0,1.25])],.014,C('#e8d8b0'),mat('corda',.9),n=10,lados=6)
for sg in(-1,1):p0=B3([-.9,sg*.80,.72]);p1=B3([-1.6,sg*2.15,-.25]);tubo([B3([-.45,sg*.15,.95]),p0,p1],.035,C('#c99a62'),M,n=6,lados=8);q,f=esfera(12);A=rz(DX['ang'])@rx(sg*-.55);junta([((q*np.array([.12,.42,.03]))@(rz(DX['ang']-sg*.48)@rx(sg*-.62)).T+p1,f,C('#c99a62'))],None,M)
boneco('pedro',B3([-1.05,-.05,.28]),8,1.18,tira=('base','marp','barcop','barcob','barcov','barcor'))
rede(lambda u,v:B3([-.35-1.25*u,-.90-.10*math.sin(u*9)-.55*v*(1-.2*u),.66-.72*v+.05*math.sin(u*14+v*4)]),1,1,20,9)
cesto(B3([1.05,.05,.30]),.80,peixes=6,seed=8)
# barquinho parado e rede secando
Y2=casco((-3.35,9.2,.02),1.4,.60,.72,.55,'#8f9a5a','#5a6236',(.0,.0),faixa='#f0c060',proa=.40);tubo([Y2([.2,.1,.45]),Y2([-.6,.15,.55]),Y2([-1.35,.5,.62])],.03,C('#c99a62'),M,n=5,lados=8)
for x in(1.25,2.5,3.75):tubo([(x,5.0,-.1),(x,5.0,.6),(x,5.0,1.22)],.045,C('#6b4527'),M,n=5,lados=8)
rede(lambda u,v:np.array([1.25+2.5*u,4.98-.12*v+.05*math.sin(u*12),1.18-.20*math.sin(u*2*math.pi)**2-.88*v+.04*math.sin(u*9)]),1,1,26,10,'#f3e6c4',.010)
for q in[(-.05,3.9),(.55,4.5)]:cesto((*q,hz(*q)),.85,peixes=3 if q[0]>0 else 0)
pote((-2.1,3.9,hz(-2.1,3.9)),.7);pote((-1.75,3.45,hz(-1.75,3.45)),.55,'#8a4f30')
# margens verdes
N=26000;x=R.uniform(-5.4,5.4,N);y=R.uniform(-2,38,N);z=alt(x[None],y[None])[0];c=ct(x[None],y[None],z[None])[0];g=(c[:,1]>c[:,0]*1.02)&(z>.05);capim(np.stack([x,y,z-.02],1)[g],FO(),('#4f7f28','#c3cf5c'),.26);i=np.where(g)[0];i=i[R.rand(len(i))<.03];flores(np.stack([x,y,z],1)[i],['#ff5a4a','#ffd23a','#ffffff','#c07cf0'],.07)
for q,sd in [((-4.6,17.8),1),((4.75,15.9),2),((4.7,24.8),3),((-4.7,29.2),4),((4.75,34.9),5),((-4.9,15.9),6)]:arvore((*q,hz(*q)-.05),1.15,.62,sd,('#4a6a3a','#b6c884'),'#3a4a2a' if sd%2 else None)
# juncos, pedras e peixes saltando
for x,y in[(-4.6,6.6),(-4.1,6.9),(4.6,6.7),(4.0,7.0),(-3.5,20.6),(3.9,18.2),(-3.7,25.6),(3.7,31.9)]:
    a=np.stack([x+.38*R.randn(40),y+.25*R.randn(40),np.full(40,-.15)],1);capim(a,FO(),('#3f6a2a','#a9c85a'),1.15,int(y*3),.034)
    for j in range(6):p=np.array([x+.3*R.randn(),y+.2*R.randn(),0]);tubo([p,p+[.03,0,.6],p+[.08*R.randn(),0,1.05]],.013,C('#8fae4a'),mat('corda',.9),n=6,lados=5);q,f=esfera(8);junta([(q*np.array([.05,.05,.15])+p+[.05*0,0,1.10],f,C('#7a4a24'))],None,mat('casca',.9,bump=.5,esc=14))
pedras([((x,y,-.05),(.35+.35*R.rand(),.3+.3*R.rand(),.28+.25*R.rand()),R.rand()*6,int(100+i)) for i,(x,y) in enumerate([(-3.6,6.6),(3.4,6.9),(-3.9,14.4),(3.9,13.0),(3.9,27.3),(-3.9,31.6),(-3.6,24.0),(3.8,36.5),(-2.7,12.9),(3.9,21.4)])],mat('rocha',.7,bump=.35,esc=5),'#8f9088',n=20)
for x,y,a,cr in [(-2.6,14.0,.6,0),(2.9,22.9,2.7,1),(-3.0,33.0,.4,2),(3.3,29.5,2.4,3)]:
    peixe((x,y,.70),.85,a,[('#ff8a3c','#ffe2b8'),('#5fb0d8','#f0fbff'),('#ffc83a','#fff2c0'),('#ff6f7a','#ffe0dc')][cr],-.75,torce=.5);t=R.rand(70)*6.28;h=R.rand(70);espuma(np.stack([x-.35*math.cos(a)+(.22+.20*h)*np.cos(t),y-.35*math.sin(a)+(.22+.20*h)*np.sin(t),.05+.42*h**1.5],1),.018+.030*R.rand(70),int(x*10+50))
for x,y,a in[(-3.1,24.1,.4),(3.6,17.0,2.8)]:pomba((x,y,1.9),1.5,a,voa=True)
degraus(4,mat('rochag',.62,bump=.5,esc=4.5,coat=.15),'#a9a596',seed=91)
for k,(x,y,z) in enumerate(LU):
    t=np.linspace(0,6.28,150)+.02*R.randn(150);espuma(np.stack([x+(1.04+.05*R.randn(150))*np.cos(t),y+(1.02+.05*R.randn(150))*np.sin(t),np.full(150,.05)],1),.02+.05*R.rand(150)**2,k+5);n_=420;a=R.rand(n_)*6.28;r=.86-.20*R.rand(n_)**2;capim(np.stack([x+r*np.cos(a),y+r*np.sin(a),np.full(n_,z-.05)],1)[(np.sin(a*2+k)>.35)],FO(),('#4f7f28','#b8d06a'),.13,k,.02)
fim(s,4,'a5')
