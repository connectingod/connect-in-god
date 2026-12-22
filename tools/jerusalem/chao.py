# pinta o chao visto de cima: capim da primavera, socalcos, rocha, ruas, caminhos e sombra ao pe das casas
import numpy as np,math,random,cv2
from scipy.ndimage import map_coordinates,gaussian_filter
from scipy.spatial import cKDTree
from lugares import *
A=np.load('B.npy').astype(np.float32);xs=np.load('xs.npy');zs=np.load('zs.npy');rng=np.random.default_rng(5)
CASAS=np.load('casas.npy');T=[(8.6,7.6),(8.0,8.8),(13,12),(10.4,8.2),(22,19),(15.5,7.2)]
def blur(a,s):return cv2.GaussianBlur(a,(0,0),float(s))
def ruido(h,w,passo,oit=4,g=.55):
    r=np.zeros((h,w),np.float32);k=1.;t=0
    for o in range(oit):
        n=max(2,int(math.ceil(h/passo))+2);m=max(2,int(math.ceil(w/passo))+2);q=rng.standard_normal((n,m)).astype(np.float32)
        r+=k*cv2.resize(q,(int(m*passo),int(n*passo)),interpolation=cv2.INTER_CUBIC)[:h,:w];t+=k;k*=g;passo=max(1,passo/2)
    return r/t
mix=lambda a,b,t:a*(1-t[...,None])+np.asarray(b,np.float32)*t[...,None]
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
def arvores():
    # oliveiras: [x,z,escala,tipo 0]
    R=random.Random(3);L=[];oc=np.load('ocup.npy');kd=[]
    dn=lambda x,z:0
    N=ruido(260,280,30,3)
    hz,hx=np.gradient(gaussian_filter(A,1.2));sl=np.hypot(hx,hz)/10
    cam=[(w,p) for w,p in list(RUAS.values())+list(FORA.values())]
    pts=[];cel={}
    def ok(x,z,d):
        i,j=int(x//12),int(z//12)
        for a in range(i-1,i+2):
            for b in range(j-1,j+2):
                for (u,v) in cel.get((a,b),()):
                    if (u-x)**2+(v-z)**2<d*d:return False
        return True
    def poe(x,z,e,t=0):cel.setdefault((int(x//12),int(z//12)),[]).append((x,z));L.append((x,z,e,t))
    def bom(x,z,m=3.5):
        if not(-1390<x<1390 and -1190<z<1390):return False
        if oc[int(z+1200),int(x+1400)] and (c1a(x,z)):return False
        P=np.array([x]),np.array([z])
        for w,p in cam:
            if dist_seg(*P,p)[0]<w/2+m:return False
        for p in(M1,M1N,M2,ESP+[ESP[0]]):
            if dist_seg(*P,p)[0]<11:return False
        if dentro(*P,ESP)[0]:return False
        for r in(PAL,SIL,ISR,AMI,BET,(*loc(-66,-268),62,28,.2007)):
            if ret(*P,r)[0]<9:return False
        for r in((337,115,14,14,0),(353,172,14,12,0),(352,197,10,10,0)):
            if ret(*P,r)[0]<4:return False
        return True
    def c1a(x,z):P=np.array([x]),np.array([z]);return dentro(*P,CID1)[0] or dentro(*P,CID2)[0]
    # Getsemani, em fileiras soltas
    for i in range(-5,6):
        for j in range(-5,6):
            x=408+i*8.6+R.gauss(0,1);z=-128+j*8.6+R.gauss(0,1)
            if ((x-408)/44)**2+((z+128)/42)**2<1 and bom(x,z,2) and ok(x,z,6.5):poe(x,z,R.uniform(.95,1.3))
    # horta do Golgota
    for _ in range(200):
        x=GOL[0]+R.uniform(-52,48);z=GOL[1]+R.uniform(-44,44)
        if math.hypot(x+530,z+44)<17 or math.hypot(x+572,z+58)<13 or not bom(x,z,3) or not ok(x,z,11):continue
        poe(x,z,R.uniform(.7,1.05))
        if len([1 for a in L if ret(np.array([a[0]]),np.array([a[1]]),GOL)[0]<0])>16:break
    # monte das Oliveiras e encostas
    def dens(x,z):
        i,j=int((x+1400)/10),int((z+1200)/10);n=N[j,i];s=sl[int((z-zs[0])/10),int((x-xs[0])/10)]
        mo=math.exp(-(((x-640)/330)**2+((z-40)/520)**2)**1.6);o=.10
        if x>330:o=max(o,.95*mo,1.25*math.exp(-(((x-600)/230)**2+((z+30)/330)**2)**1.4))
        if s>.5:o*=.3
        return o*(.55+1.1*max(-.5,min(.6,n*1.6)))
    k=0
    while len(L)<1120 and k<90000:
        k+=1;x=R.uniform(-1390,1390);z=R.uniform(-1190,1390)
        if R.random()>dens(x,z)*(1 if math.hypot(x,z-100)<1250 else .6):continue
        if not ok(x,z,10.5):continue
        if not bom(x,z):continue
        if c1a(x,z):continue
        poe(x,z,R.uniform(.7,1.2))
    # patios e quintais dentro da cidade: poucas arvores
    k=0;m=0
    while m<110 and k<30000:
        k+=1;x=R.uniform(-720,150);z=R.uniform(-640,860);i,j=int(x+1400),int(z+1200)
        if oc[max(0,j-2):j+3,max(0,i-2):i+3].any() or not ok(x,z,14):continue
        poe(x,z,R.uniform(.45,.75),1 if R.random()<.4 else 0);m+=1
    return np.array(L)
def pinta(x0,z0,w,h,PX,arv,det):
    W,H=int(round(w/PX)),int(round(h/PX));X,Z=np.meshgrid((np.arange(W)+.5)*PX+x0,(np.arange(H)+.5)*PX+z0);X=X.astype(np.float32);Z=Z.astype(np.float32)
    al=map_coordinates(gaussian_filter(A,.7),[(Z-zs[0])/10,(X-xs[0])/10],order=3 if det else 1,mode='nearest').astype(np.float32)
    gz,gx=np.gradient(blur(al,4/PX));sl=np.hypot(gx,gz)/PX
    e=1/PX  # px por metro
    n1=ruido(H,W,190*e,4);n2=ruido(H,W,46*e,4);n3=ruido(H,W,max(2,7*e),3,.7)
    verde=np.array((132,140,82),np.float32);seco=np.array((186,168,116),np.float32);terra=np.array((178,146,106),np.float32);rocha=np.array((206,193,164),np.float32)
    vale=ss(735,640,al);v=np.clip(.66+.55*n1+.35*n2+.30*vale-.9*np.clip(sl-.25,0,.4),0,1)
    K=mix(np.broadcast_to(seco,(H,W,3)).astype(np.float32),verde,v);K=mix(K,terra,np.clip(.20+.7*n2-.5*n1,0,.65))
    # lotes de cultivo nos planaltos
    P=np.stack([rng.uniform(x0,x0+w,int(w*h/5200)),rng.uniform(z0,z0+h,int(w*h/5200))],1);rot=np.stack([X.ravel()*1.0+22*n1.ravel(),Z.ravel()*1.35],1);Pt=P*np.array((1,1.35));d,i=cKDTree(Pt).query(rot,k=2);cor=rng.uniform(-1,1,(len(P),3)).astype(np.float32);cp=cor[i[:,0]].reshape(H,W,3);bd=(d[:,1]-d[:,0]).reshape(H,W).astype(np.float32)
    lot=ss(.17,.07,sl)*ss(330,620,np.hypot(X+230,Z-250))*(1-ss(330,430,X))
    K+=(cp[...,:1]*np.array((13,11,5),np.float32)+cp[...,1:2]*np.array((-7,5,-6),np.float32))*lot[...,None];K=mix(K,(196,182,150),lot*np.clip(1.6-bd/2.2,0,1)*.7)
    # rocha e socalcos
    K=mix(K,rocha,np.clip(ss(.30,.55,sl)*.85+.5*np.clip(n3*.9+n2*.5-.45,0,1),0,1))
    est=(al+1.1*n2+.35*n3)/3.1;f=est-np.floor(est);dl=np.minimum(f,1-f)*3.1/np.maximum(sl,.05);larg=max(1.0,PX*.8)
    fora=ss(8,70,np.minimum(dist_seg(X,Z,M1),np.minimum(dist_seg(X,Z,M2),dist_seg(X,Z,ESP+[ESP[0]]))))
    soc=ss(.07,.13,sl)*fora*np.clip(1.1+1.5*n1+.9*n2,0,1)
    lin=np.clip(1.5-dl/larg,0,1)*soc
    K=mix(K,(214,201,172),lin*.62);abaixo=np.clip(1-np.abs((f)*3.1/np.maximum(sl,.05)-larg*1.9)/(larg*1.1),0,1)*soc;K*=(1-.20*abaixo)[...,None]
    # leitos dos vales
    for p,wd in((G([(31.7845,35.2388),(31.7820,35.2389),(31.7797,35.2389),(31.7780,35.2387),(31.7765,35.2383),(31.7750,35.2376),(31.7731,35.2369),(31.7715,35.2366),(31.7700,35.2362),(31.7690,35.2360),(31.7677,35.2355),(31.7655,35.2362)]),5),(G([(31.7768,35.2262),(31.7750,35.2261),(31.7730,35.2259),(31.7712,35.2261),(31.7698,35.2270),(31.7688,35.2288),(31.7682,35.2310),(31.7680,35.2330),(31.7683,35.2348),(31.7690,35.2360)]),3)):
        q=dist_seg(X+9*n2,Z+9*n2,p);K=mix(K,(120,132,74),np.clip(1-q/(wd*5),0,1)*.55);K=mix(K,(208,197,172),np.clip(1.4-q/wd,0,1)*.75)
    # cidade
    c=np.maximum(dentro(X,Z,CID1),dentro(X,Z,CID2)).astype(np.float32);c=blur(c,3*e)
    sub=np.clip(1.25-np.sqrt(((X+130)/290)**2+((Z+410)/235)**2),0,.45)*2*(1-c)
    chao=np.array((203,183,147),np.float32)+n3[...,None]*np.array((13,12,10),np.float32)+n2[...,None]*9
    K=K*(1-np.maximum(c,sub*.55)[...,None])+chao*np.maximum(c,sub*.55)[...,None]
    # pedreira do Golgota: rocha e terra de horta
    g=ss(8,-6,ret(X,Z,GOL)+7*n2);K=mix(K,(200,186,154),g*.9);K=mix(K,(150,140,92),g*np.clip(.55+1.4*n2,0,1)*.75)
    g=ss(8,-6,ret(X,Z,JTU)+6*n2);K=mix(K,(198,184,152),g*.8);K=mix(K,(146,138,92),g*np.clip(.5+1.4*n2,0,1)*.7)
    g=ss(10,-8,ret(X,Z,(408,-128,46,42,0))+7*n2);K=mix(K,(150,142,90),g*.75)
    # caminhos e ruas
    def faixa(p,wd,cor,op,b=0):
        global _
        q=dist_seg(X+1.1*n3*(1-b),Z+1.1*n3*(1-b),p);return np.clip((wd/2-q)*e+.5,0,1)*op,q
    for k,(wd,p) in FORA.items():
        m,q=faixa(p,wd*1.15,0,.9);K=mix(K,(150,128,92),np.clip(1-np.abs(q-wd*.62)/1.6,0,1)*.35);K=mix(K,(213,192,155),m)
    for k,(wd,p) in RUAS.items():
        m,q=faixa(p,wd,0,.95,1);K=mix(K,(120,104,78),np.clip(1-np.abs(q-wd*.5)/1.5,0,1)*.45);K=mix(K,(224,208,177),m)
    # pracas
    pc=blur(dentro(X,Z,CID1).astype(np.float32),1.2*e)
    for r in((*loc(14,285),150,26,.2007),(*loc(-150,255),18,24,.2007),(*loc(-152,70),16,16,.2007)):K=mix(K,(221,205,174),ss(1,-1,ret(X,Z,r))*.9*pc)
    # sombra ao pe das casas, dos muros e das arvores
    cs=np.zeros((H,W),np.uint8)
    for x,z,g_,t,sx,sz,_ in CASAS:
        a_,b_=T[int(t)][0]*sx/2,T[int(t)][1]*sz/2;co,si=math.cos(g_),math.sin(g_);q=[((x+u*co+v*si-x0)*e*16,(z-u*si+v*co-z0)*e*16) for u,v in((-a_,-b_),(a_,-b_),(a_,b_),(-a_,b_))];cv2.fillPoly(cs,[np.round(q).astype(np.int32)],255,cv2.LINE_AA,4)
    m=cs.astype(np.float32)/255;K*=(1-.42*np.clip(blur(m,2.2*e)*1.5,0,1)-.10*np.clip(blur(m,9*e),0,1))[...,None]
    for p in(M1,M1N,M2,ESP+[ESP[0]]):K*=(1-.38*np.exp(-np.maximum(dist_seg(X,Z,p)-2,0)/5))[...,None]
    if arv is not None:
        t=np.zeros((H,W),np.float32)
        for x,z,s,_ in arv:cv2.circle(t,(int((x-x0)*e*16),int((z-z0)*e*16)),int(max(1,3.6*s*e)*16),1.,-1,cv2.LINE_AA,4)
        K*=(1-.40*np.clip(blur(t,1.3*e),0,1))[...,None]
    K+=n3[...,None]*6;K=np.clip(K,0,255).astype(np.uint8)
    if not det:return K
    # transparencia: 255 onde a pagina nao deve por pedras e moitas (cidade, ruas, hortas), 215 no campo
    m=np.maximum(c,sub)
    for wd,p in list(RUAS.values())+list(FORA.values()):m=np.maximum(m,np.clip(1.6-dist_seg(X,Z,p)/(wd*.8),0,1))
    m=np.maximum(m,ss(10,-2,dist_seg(X,Z,ESP+[ESP[0]])*np.where(dentro(X,Z,ESP),-1,1)))
    return np.dstack([K,np.round(215+40*np.clip(blur(m,3*e),0,1)).astype(np.uint8)])
if __name__=='__main__':
    try:arv=np.load('arv.npy')
    except Exception:arv=arvores();np.save('arv.npy',arv)
    print('arvores',len(arv))
    a_=pinta(-1400,-1200,2800,2600,2800/2048,arv,True);cv2.imwrite('chao.png',a_[...,[2,1,0,3]]);print(a_.shape)
    b_=pinta(-2800,-2400,5600,5200,5600/560,None,False);cv2.imwrite('chao2.png',b_[...,::-1]);print(b_.shape)
