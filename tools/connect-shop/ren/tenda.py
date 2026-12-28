# tenda.py: moldura da Minha tenda (vista de dentro, com a abertura transparente)
from loja import *
def drape(sx,m1,m2):
    n,k=90,60;V=[];C_=[];F_=[]
    for j in range(k+1):
        t=j/k;z=3.55*(1-t)
        ap=math.exp(-((t-.60)/.20)**2) # presa no meio
        w=mixf(1.62,.62,ap)*(1 if t<.6 else 1);xe=sx*3.25
        for i in range(n+1):
            u=i/n;x=xe-sx*w*u*(1-.10*math.sin(t*3));fo=.10*(1-.6*ap)*math.sin(u*math.pi*9)*(.4+.6*min(1,t*3));V.append((x,1.55+fo-.12*ap,z-.22*ap*u*(1-t)))
    for j in range(k):
        for i in range(n):a=j*(n+1)+i;F_.append((a,a+1,a+n+2,a+n+1) if sx<0 else (a,a+n+1,a+n+2,a+1))
    me=bpy.data.meshes.new('d');me.from_pydata(V,[],F_);o=ob(me,m1);o.data.materials.append(m2)
    for q,p_ in enumerate(me.polygons):
        if (q%n)>=n-7:p_.material_index=1
    s=o.modifiers.new('s','SOLIDIFY');s.thickness=.03
mixf=lambda a,b,t:a+(b-a)*t
def tenda():
    s=limpa();LA=M('la','#d93a1a',.85);CR=M('cr','#ffe9c4',.85);PL=M('pl','#7d1f4e',.85);OU=M('ou','#ffc733',.22,.65,.5);MD=M('md','#a9602c',.5,0,.3);M2=M('md2','#8a4a1e',.55)
    # chão de tábuas
    for i in range(12):x=-3.6+i*.6;cx(x+.008,x+.592,-1.9,1.75,-.12,0,MD if i%2 else M2,.018)
    cx(-3.6,3.6,-1.98,-1.90,-.16,.02,OU,.015)
    # postes e trave
    for x in(-3.18,3.18):
        torno([(0,0),(.09,0),(.09,3.7),(0,3.7)],M2,32,'z',(x,1.30,0));torno([(.12,.0),(.14,.02),(.14,.12),(.12,.14)],OU,32,'z',(x,1.30,0))
    drape(-1,PL,OU);drape(1,PL,OU)
    for sx in(-1,1):tubo([(sx*3.2,1.38,1.42,.035),(sx*2.95,1.20,1.36,.04),(sx*2.66,1.24,1.36,.04),(sx*2.60,1.5,1.42,.035)],1,OU);torno([(0,-.0),(.06,-.02),(.075,-.12),(.05,-.30),(0,-.31)],OU,24,'z',(sx*2.72,1.16,1.33))
    # forro listrado que desce em ondas
    n=11;W=7.2;w=W/n
    for i in range(n):
        x0=-W/2+i*w;x1=x0+w;m=LA if i%2==0 else CR;V=[];F_=[];K=20
        for k in range(K+1):t=k/K;y=1.50-3.2*t;z=3.42+.62*t-.16*math.sin(math.pi*t);V+=[(x0+.003,y,z),(x1-.003,y,z)]
        for k in range(K):F_.append((2*k,2*k+1,2*k+3,2*k+2))
        me=bpy.data.meshes.new('to');me.from_pydata(V,[],F_);ob(me,m).modifiers.new('s','SOLIDIFY').thickness=.03
        z=3.42;P=[(x0+.003,z+.03)]+[(x0+w/2-math.cos(math.pi*k/14)*(w/2-.003),z-.22-.17*math.sin(math.pi*k/14)) for k in range(15)]+[(x1-.003,z+.03)];prisma(P,1.36,1.31,m,.012,2)
    tubo([(-W/2,1.29,3.40,.03),(-1,1.29,3.40,.03),(1,1.29,3.40,.03),(W/2,1.29,3.40,.03)],1,OU)
    LZ=M('lz','#ffdf8a',.4,0,0,5)
    for x,z in((-1.75,2.62),(1.75,2.62)):
        tubo([(x,.6,3.6,.012),(x,.6,3.3,.012),(x,.6,3.1,.012),(x,.6,z+.28,.012)],1,OU);torno([(0,0),(.08,.01),(.13,.11),(.11,.22),(.06,.27),(0,.27)],LZ,32,'z',(x,.6,z));torno([(.07,.25),(.095,.27),(.06,.33),(0,.34)],OU,32,'z',(x,.6,z));torno([(.125,.09),(.14,.10),(.14,.13),(.12,.14)],OU,32,'z',(x,.6,z))
        l=bpy.data.lights.new('p','POINT');l.energy=45;l.color=(1,.70,.36);l.shadow_soft_size=.12;o=bpy.data.objects.new('p',l);bpy.context.collection.objects.link(o);o.location=(x,.35,z-.05)
    quadro(s,'tenda',AR_[0],AR_[1],6.35,(0,0,1.76),el=8,orto=False,am=AR_[2],luzk=.40)
AR_=(int(sys.argv[1]),int(int(sys.argv[1])*.80),int(sys.argv[2]))
tenda()
