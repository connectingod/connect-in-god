from kit import *
# 6. Jerusalém ao pôr do sol (Mt 21:1-9; Jo 12:13)
s=cena(sol=4.6,cor='#ffb066',az=-56,elev=31,ang=2.5,ceu='#8f86ea',chao='#d98a66',amb=.66,look=None,exp=.0);import kit;kit.FOGO=1.2
R=np.random.RandomState(33);LU=lugares(5)
cam=curva([(.2,-4,0),(-.15,2,0),(0,6.4,0),(0,17.5,0)]+[(x*.9,y,0) for x,y,_ in LU]+[(.0,42,0)],260)
X0,Y0=np.meshgrid(np.linspace(-5.6,5.6,180),np.linspace(-4,42,560));D0=np.min(np.hypot(X0[...,None]-cam[None,None,::4,0],Y0[...,None]-cam[None,None,::4,1]),-1)
def dc(X,Y):return D0[np.clip(((Y+4)/46*559).astype(int),0,559),np.clip(((X+5.6)/11.2*179).astype(int),0,179)]
def deg(z,h=.62):k=np.floor(z/h);f=z/h-k;return (k+ss(.80,1,f))*h
def alt(X,Y):
    lad=ss(1.5,2.3,np.abs(X)+.25*nz(P3(X*.6,Y*.6,2)));t=(1.05*ss(1.4,5.2,np.abs(X))*2.0+.55*np.sin(Y*.8)+.4*nz(P3(X*.4,Y*.3,5)))*ss(17.5,20.0,Y);return deg(np.maximum(t,0))*lad+.05*nz(P3(X*1.2,Y*1.2,1))+.35*ss(3.0,5.2,np.abs(X))*ss(6.5,5,Y)
def ct(X,Y,Z):
    g=mix(np.broadcast_to(C('#6f8a38'),(*X.shape,3)),C('#c9b858'),ss(-.35,.35,fbm(P3(X*.7,Y*.7,2),4))[...,None]);e=mix(np.broadcast_to(C('#c99a68'),(*X.shape,3)),C('#f3d8a8'),ss(-.4,.4,fbm(P3(X*.9,Y*.9,6),4))[...,None]);k=ss(1.45,.85,dc(X,Y)+.4*nz(P3(X*1.1,Y*1.1,7)));k=np.maximum(k,((Y>6.8)&(Y<16.8))*1.);return mix(g,e,k[...,None])
terreno(alt,ct,mat('terra',.95,bump=.4,esc=7,spec=.1),x=(-5.6,5.6),n=(500,1400));hz=lambda x,y:float(alt(np.array([[x]]),np.array([[y]]))[0,0])
PJ=mat('pedraj',.78,bump=.35,esc=7,spec=.25);Bl=('#f0d2a4','#e4c08c','#f7e0ba');OU=mat('ouro2',.30,metal=.52,bump=.10,esc=14);G='#ffae2a'
# muros dos terraços
L=[]
for y in np.arange(18.6,38,.27):
    for sg in(-1,1):
        xs=np.linspace(1.6,5.2,60)*sg;z=alt(xs[None],np.full((1,60),y))[0];j=np.where(np.diff(z)>.05)[0]
        for g in np.split(j,np.where(np.diff(j)>2)[0]+1):
            if len(g):
                k=g[len(g)//2];h=max(.12,z[min(59,g[-1]+1)]-z[max(0,g[0]-1)]);
                for q in range(max(1,int(h/.2))):L.append(((xs[k]-sg*.06+R.uniform(-.03,.03),y+R.uniform(-.05,.05),z[max(0,g[0]-1)]+.10+q*.21),(.15,.17,.125),R.uniform(-.25,.25),Bl[R.randint(3)]))
caixas(L,PJ,r=.05,cv=.15)
# muralha com porta dupla
yw=lambda x:7.2+.035*x*x
def cor3():return Bl
muro([(-5.6,yw(5.6),0),(-3.4,yw(3.4),0),(-1.55,yw(1.55),0)],2.05,cor=Bl,seed=3,m=PJ);muro([(1.55,yw(1.55),0),(3.4,yw(3.4),0),(5.6,yw(5.6),0)],2.05,cor=Bl,seed=5,m=PJ)
def torreq(o,w,h,seed):
    L=[];nc=int(h/.31);Q=np.random.RandomState(seed);o=np.array(o,float)
    for j in range(nc):
        n=4 if w>.8 else 3
        for i in range(n):
            t=(i+.5)/n*2-1+(.5/n*(1 if j%2 else -1));L.append((o+np.array([np.clip(t*w,-w+.12,w-.12),-w+.10,.155+j*.31]),(w/n*.97,.12,.150),0,Bl[Q.randint(3)]))
            for sg in(-1,1):L.append((o+np.array([sg*(w-.10),np.clip(t*w,-w+.12,w-.12),.155+j*.31]),(.12,w/n*.97,.150),0,Bl[Q.randint(3)]))
    H=nc*.31;L.append((o+np.array([0,0,H/2]),(w-.12,w-.12,H/2),0,Bl[1]));L.append((o+np.array([0,0,H+.05]),(w+.09,w+.09,.07),0,Bl[2]))
    for i in range(4):
        t=-1+2*i/3
        L.append((o+np.array([t*(w-.03),-w-.0,H+.30]),(.13,.09,.19),0,Bl[2]));L.append((o+np.array([t*(w-.03),w,H+.30]),(.13,.09,.19),0,Bl[2]))
        for sg in(-1,1):L.append((o+np.array([sg*w,t*(w-.03),H+.30]),(.09,.13,.19),0,Bl[2]))
    caixas(L,PJ,r=.035,cv=.14,seed=seed,suja=.1);caixas([(o+np.array([0,-w-.01,H*.62]),(.09,.04,.20),0,'#ffb04a',.03)],mat('acesa',.6,emit=1.3));return H
for x in(-1.72,1.72):H=torreq((x,yw(1.5)-.25,0),.66,2.8,int(x*9+40));bandeira((x,yw(1.5)-.25,H),1.15,'#6a3fa0',.1)
for x in(-4.6,4.6):torreq((x,yw(4.6)-.1,0),.62,2.5,int(x+60))
L=[]
for c in(-.52,.52):
    for i in range(7):a=math.pi*(i+.5)/7;L.append(((c-math.cos(a)*.44,yw(0)-.30,1.42+math.sin(a)*.44),(.09,.24,.125),ry(math.pi/2-a),Bl[2]))
for x in(-1.0,0,1.0):
    for j in range(5):L.append(((x,yw(0)-.28,.15+j*.29),(.115 if x==0 else .10,.26,.14),0,Bl[j%3]))
L+=[((-.80+.40*i,yw(0),2.18),(.198,.34,.20),0,Bl[i%3]) for i in range(5)]+[((-.52,yw(0)+.02,1.86),(.62,.22,.14),0,Bl[1]),((.52,yw(0)+.02,1.86),(.62,.22,.14),0,Bl[1])]+[((-.78+.52*i,yw(0)-.24,2.56),(.16,.10,.18),0,Bl[2]) for i in range(4)]
caixas(L,PJ,r=.03,cv=.12);caixas([((0,yw(0)+.30,1.0),(1.05,.04,1.0),0,'#ffa040',.01)],mat('dentro',.8,emit=.55));caixas([((c+sg*.40,yw(0)-.12,.80),(.035,.24,.78),0,'#6a4224',.02) for c in(-.52,.52) for sg in(-1,1)],mat('pau',.75,bump=.3,esc=10))
# casas com as luzes acesas
cs=['#f3d9ae','#e8c594','#f8e6c6','#dfb682','#efcfa0'];k=0;mat('acesa',.6,emit=1.3)
for x,y,w,d,h,a,e in [(-4.75,9.0,1.3,1.1,1.5,.08,2),(-3.45,8.8,1.25,1.1,1.9,-.05,1),(-2.2,9.0,1.15,1.05,1.55,.06,4),(-1.0,8.9,1.05,1.0,1.8,-.03,3),(.2,9.0,1.1,1.0,1.5,.04,2),(1.35,8.85,1.1,1.0,1.85,-.05,1),(2.55,9.0,1.15,1.05,1.55,.05,3),(3.75,8.8,1.2,1.1,1.85,-.06,4),(4.9,9.1,1.2,1.1,1.5,-.1,2),(-4.2,10.6,1.3,1.1,2.3,.05,3),(-2.9,10.5,1.2,1.1,2.5,-.04,2),(2.95,10.5,1.25,1.1,2.45,.05,1),(4.25,10.6,1.3,1.1,2.25,-.05,4),(-4.7,12.2,1.3,1.1,2.9,.03,1),(-3.4,12.1,1.2,1.1,3.05,-.05,4),(3.45,12.1,1.2,1.1,3.0,.04,2),(4.75,12.2,1.3,1.1,2.85,-.04,3),(-4.3,13.8,1.3,1.1,3.4,.03,2),(4.3,13.8,1.3,1.1,3.4,-.03,1)]:
    casa((x,y,.0),(w,d,h),a,cs[k%5],k+7,porta=False,janelas=2,borda=['#dcb27c','#cfa36c'][k%2],enf=e,acesa=k%3!=1);k+=1
# esplanada e templo
y0=11.0;zp=1.25;B=[((0,y0+1.85,zp/2),(2.35,1.85,zp/2),0,'#ecd0a2',.04)]
for i in range(6):B.append(((0,y0-.14-.16*i,(zp-.20*i)/2-.0),(1.05,.10,(zp-.20*i)/2),0,['#fff0d4','#f3dcb4'][i%2],.02))
caixas(B,PJ,cv=.03);L=[]
for j in range(5):
    for i in range(16):
        x=-2.2+.293*i+(.146 if j%2 else 0)
        if abs(x)>1.12 and abs(x)<2.32:L.append(((x,y0-.02,.125+j*.25),(.140,.04,.118),0,Bl[R.randint(3)]))
caixas(L,PJ,cv=.1,k=1)
# pórticos dos lados
MA=mat('marmore',.22,coat=.5,spec=.5)
for sg in(-1,1):
    L=[((sg*2.05,y0+1.85,zp+.98),(.30,1.72,.07),0,'#fff2da',.02),((sg*2.05,y0+1.85,zp+1.07),(.24,1.68,.05),0,'#d8693c',.02)];caixas(L,MA,cv=.02);Q=[]
    for i in range(8):p,f=torno([(0,0),(.095,0),(.095,.05),(.070,.08),(.062,.80),(.10,.90),(0,.90)],16,(sg*1.84,y0+.25+i*.46,zp));Q.append((p,f))
    junta(Q,'#fff4e0',MA)
ty=y0+1.55;caixas([((0,ty+1.10,zp+1.10),(.98,.86,1.10),0,'#fff4e0',.03),((0,ty+.22,zp+1.42),(1.42,.24,1.42),0,'#fffaf0',.03),((0,ty-.10,zp+.10),(1.55,.42,.10),0,'#f3dcb4',.02),((0,ty-.22,zp+.04),(1.65,.50,.05),0,'#fff0d4',.02)],MA,cv=.0)
A=[((0,ty-.03,zp+2.80),(1.48,.05,.07),0,G),((0,ty-.03,zp+2.30),(1.44,.03,.035),0,G),((0,ty+1.10,zp+2.22),(1.04,.90,.05),0,G),((0,ty-.02,zp+1.02),(.40,.05,.80),0,'#ffbe48',.02),((-.46,ty-.05,zp+1.02),(.06,.08,.86),0,G),((.46,ty-.05,zp+1.02),(.06,.08,.86),0,G),((0,ty-.05,zp+1.92),(.56,.09,.07),0,G)]+[((-1.30+.26*i,ty+.20,zp+2.98),(.075,.20,.13),0,G) for i in range(11)]
caixas(A,OU,r=.015,cv=.03);caixas([((0,ty+1.12,zp+2.25),(.92,.78,.04),0,'#fffaf0',.01)],MA)
Q=[]
for sg in(-1,1):
    for x in(.78,1.22):p,f=torno([(0,0),(.13,0),(.13,.06),(.10,.10),(.085,1.95),(.14,2.10),(.15,2.18),(0,2.18)],24,(sg*x,ty-.16,zp+.18));Q.append((p,f))
junta(Q,'#fff8ea',MA);luz((0,ty-.8,zp+1.2),26,'#ffc060',.25)
altx,alty=0,y0+.62;caixas([((altx,alty,zp+.20),(.42,.32,.20),0,'#e8cfa4',.03)],PJ);chama((altx,alty,zp+.40),.55,3);luz((altx,alty-.2,zp+.9),14,'#ff9a40',.2)
# monte das Oliveiras: caminho com ramos e mantos, jumenta e jumentinho
for q,r,h,sd in [((-4.55,4.9),.80,1.35,1),((4.5,4.7),.78,1.35,2),((-3.9,1.6),.85,1.45,3),((4.1,1.3),.85,1.4,4),((-5.0,3.0),.7,1.3,5),((5.0,2.9),.7,1.25,6),((3.3,5.5),.55,1.0,7)]:arvore((*q,hz(*q)-.05),h,r,sd,('#4a6238','#b4bf7c'),'#3c3a44',N=3400,tam=.105)
kj=0
for y in np.arange(.2,6.4,.62):
    for sg in(-1,1):
        x=float(np.interp(y,cam[:,1],cam[:,0]))+sg*(1.05+.15*R.rand());ramos([(x,y+R.uniform(-.1,.1),.05,(math.pi if sg<0 else 0)+R.uniform(-.5,.9)*sg,.80+.2*R.rand())],seed=kj);kj+=1
for i,(x,y,a,cr) in enumerate([(-.35,1.2,.3,'#b5302a'),(.35,2.3,-.4,'#2f6fa8'),(-.25,3.4,.2,'#d8912c'),(.25,4.5,-.2,'#6a3fa0'),(-.15,5.55,.35,'#2f8f6a')]):manto((x,y,.05),.58,.40,a,cr,seed=i)
AS=('asno','asnoc','asnocc','asnocl','asnocp','coleira','mantaa','mantab');pecas('abigail',AS,(-2.25,3.0,.02),150,1.85);pecas('abigail',AS[:-2],(-1.85,1.35,.02),165,1.15)
boneco('rute',(2.0,3.3,.02),-22,1.12,tira=('trigo','espigam','cestoc','cestog','haste','espiga','base','capim'))
# colinas
N=22000;x=R.uniform(-5.4,5.4,N);y=np.r_[R.uniform(-2,6.6,N//4),R.uniform(17.6,38,N-N//4)];z=alt(x[None],y[None])[0];g=dc(x,y)>1.35;capim(np.stack([x,y,z-.02],1)[g],FO(),('#64782e','#dcc868'),.24);i=np.where(g)[0];i=i[R.rand(len(i))<.028];flores(np.stack([x,y,z],1)[i],['#ff5a4a','#ff8a5a','#ffffff','#c07cf0'],.065)
for q,h,sd in [((-3.6,18.6),2.4,1),((3.9,18.2),2.4,2),((-4.5,23.2),2.6,3),((4.6,25.4),2.6,4),((-3.4,29.6),2.4,5),((3.8,33.6),2.5,6),((-4.7,35.3),2.5,7)]:cipreste((*q,hz(*q)),h,sd,('#2a4a30','#7f9a4c'))
for q,r,h,sd in [((-4.5,20.4),.70,1.1,11),((4.4,21.4),.72,1.1,12),((-3.3,25.9),.62,1.0,13),((4.3,29.4),.72,1.1,14),((-4.6,31.9),.70,1.1,15),((3.4,37),.6,1.0,16)]:arvore((*q,hz(*q)-.05),h,r,sd,('#4a6238','#b4bf7c'),'#3c3a44',tam=.105)
degraus(5,PJ,'#f0d8b0',seed=111)
for k,(x,y,z) in enumerate(LU):sg=1 if x<0 else -1;ramos([(x-.55*sg,y-.95,.05,2.7 if sg>0 else .4,.85),(x+.9*sg,y+.35,.05,.6*sg+(0 if sg>0 else math.pi),.8),(x-.62,y+.30,z+.0,-.25,.62)],seed=k+50);lamparina((x+sg*1.42,y+.1,hz(x+sg*1.42,y+.1)),1.0,forca=9)
fim(s,5,'a6')
