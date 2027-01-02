# loja.py: a barraca do Connect Shop
from trof import *
_c={}
def peca(q,ps,loc,alt=None,az=0,larg=None,cor=None):
    """põe uma peça do app no lugar: alt = altura final; base no chão de loc"""
    a=q
    if a not in _c:_c[a]=le(a)
    O=_c[a];K=[O[k] for k,_ in ps];P=np.concatenate([k['P'] for k in K]);lo,hi=P.min(0),P.max(0);c=(lo+hi)/2;e=(alt/(hi[2]-lo[2])) if alt else larg/max(hi[0]-lo[0],hi[1]-lo[1]);g=math.radians(az);R=np.array([[math.cos(g),-math.sin(g),0],[math.sin(g),math.cos(g),0],[0,0,1]])
    for k,m in ps:
        q=dict(O[k]);q['P']=(q['P']-np.array([c[0],c[1],lo[2]]))*e@R.T+np.array(loc);q['N']=q['N']@R.T;poe(q,mat(m,**MT[m]),k)
def meio(a,k,cima):
    O=le(a)[k];z=O['P'][:,2];c=(z.min()+z.max())/2;f=(z[O['I']].mean(1)>c)==cima;return dict(O,I=O['I'][f])
def purpura(loc,larg,az=0):
    _c['lidia']={k:meio('lidia',k,False) for k in('rolosl','rolosb')}
    for q in _c['lidia'].values():
        u=np.unique(q['I']);r=np.zeros(len(q['P']),int);r[u]=np.arange(len(u));q.update(P=q['P'][u],N=q['N'][u],C=q['C'][u],I=r[q['I']])
    peca('lidia',[('rolosl',F),('rolosb',F)],loc,larg=larg,az=az)
P_={n:(a,ps) for n,(a,ps,_,_) in L.items()}
def p(n,*a,**k):peca(P_[n][0],P_[n][1],*a,**k)
def ovelha(loc,alt,az):
    O=_c.setdefault('raquel',le('raquel'));K=[(O[k],m) for k,m in(('ovla',F),('ovcl',F),('ovca',F),('ovol',OL))];pe=O['ovpe'];e=alt/.40;g=math.radians(az);R=np.array([[math.cos(g),-math.sin(g),0],[math.sin(g),math.cos(g),0],[0,0,1]]);Q=[(q,m,(0,0,0)) for q,m in K]+[(pe,F,(x,y,.19)) for x in(-.065,.065) for y in(-.10,.12)]
    for q,m,d in Q:
        q=dict(q);q['P']=(q['P']+np.array(d)-np.array([0,0,.006]))*e@R.T+np.array(loc);q['N']=q['N']@R.T;poe(q,mat(m,**MT[m]))
def moeda(x,y,z,m1,m2,rx=0,rz=0,r=.13):
    for pr,m in(([(0,-.018),(r,-.018),(r+.015,-.010),(r+.015,.010),(r,.018),(0,.018)],m1),([(0,.0185),(r*.78,.0185)],m2)):
        o=torno(pr,m,48,'z',(0,0,0),.004 if m is m1 else 0);o.location=(x,y,z);o.rotation_euler=(rx,0,rz)
def barraca():
    s=limpa();MD=M('md','#a9602c',.5,0,.3);M2=M('md2','#824318',.55,0,.2);M3=M('md3','#5c2c10',.6);OU=M('ou','#ffc733',.22,.65,.5);O2=M('ou2','#f29a1a',.35,.5);LA=M('la','#f2451f',.7);CR=M('cr','#fff0da',.7);PL=M('pl','#3d1747',.6);P2=M('pl2','#2a0f35',.7);TE=M('te','#f7b733',.7)
    # fundo e prateleiras
    cx(-1.72,1.72,.86,.94,.0,2.5,P2,.02)
    for z in(1.42,1.98):cx(-1.62,1.62,.52,.88,z-.05,z,M2,.015);cx(-1.62,1.62,.505,.53,z-.045,z-.005,OU,.006)
    # balcão
    for i in range(9):x=-1.78+i*.3956;cx(x+.006,x+.3896,-.52,-.44,.06,.86,MD if i%2 else M2,.018)
    cx(-1.78,-1.70,-.46,.9,.06,.86,M2);cx(1.70,1.78,-.46,.9,.06,.86,M2);cx(-1.92,1.92,-.66,.06,.86,.965,MD,.035,4);cx(-1.93,1.93,-.675,-.64,.875,.945,OU,.012);cx(-1.84,1.84,-.56,-.42,0,.10,M3,.02)
    # emblema no balcão
    o=torno([(0,.05),(.325,.05),(.36,.03),(.36,-.02),(0,-.02)],OU,64,'y',(0,-.53,.47),.006);torno([(0,.055),(.300,.055)],LA,64,'y',(0,-.53,.47));marca(.50,(0,.475),-.58,-.630,M('cgb','#fffaf2',.35,0,.5),M('cgz','#ffc83a',.3,.1,.5))
    # postes
    for x in(-1.80,1.80):
        torno([(0,0),(.075,0),(.075,2.30),(0,2.30)],MD,32,'z',(x,-.52,0));torno([(.10,.98),(.115,1.0),(.115,1.05),(.10,1.07)],OU,32,'z',(x,-.52,0));pass
    # toldo: tiras curvas com a barra em ondas
    n=11;W=4.08;w=W/n
    for i in range(n):
        x0=-W/2+i*w;x1=x0+w;m=LA if i%2==0 else CR;V=[];F_=[];K=16
        for k in range(K+1):
            t=k/K;y=.92-1.74*t;z=2.98-.62*t**1.35-.05*math.sin(math.pi*t)
            V+=[(x0+.002,y,z),(x1-.002,y,z)]
        B=len(V)//2
        for k in range(K):F_.append((2*k,2*k+1,2*k+3,2*k+2))
        me=bpy.data.meshes.new('to');me.from_pydata(V,[],F_);o=ob(me,m);so=o.modifiers.new('s','SOLIDIFY');so.thickness=.035
        z=2.98-.62;P=[(x0+.002,z+.02)]+[(x0+w/2-math.cos(math.pi*k/14)*(w/2-.002),z-.17-.13*math.sin(math.pi*k/14)) for k in range(15)]+[(x1-.002,z+.02)];prisma(P,-.80,-.84,m,.010,2)
    tubo([(-W/2,-.835,2.375,.022),(-W/4,-.835,2.375,.022),(W/4,-.835,2.375,.022),(W/2,-.835,2.375,.022)],1,OU)
    # placa
    A=arred([(-1.38,-.27),(1.38,-.27),(1.38,.27),(-1.38,.27)],.22,8);Z=3.02;Y=-.62
    prisma([(x,z+Z) for x,z in A],Y+.10,Y,OU,.035,4);A2=arred([(-1.30,-.195),(1.30,-.195),(1.30,.195),(-1.30,.195)],.16,8);prisma([(x,z+Z) for x,z in A2],Y,Y-.02,PL,.01,2);texto('Connect Shop',.335,OU,(0,Y-.04,Z-.012),.022,.007)
    for x in(-1.0,1.0):cx(x-.035,x+.035,Y+.03,Y+.09,2.45,2.80,OU,.01)
    # lâmpadas
    LZ=M('lz','#ffdf8a',.4,0,0,6)
    for x in(-1.28,1.28):
        tubo([(x,-.30,2.62,.010),(x,-.30,2.5,.010),(x,-.30,2.4,.010),(x,-.30,2.22,.010)],1,OU);torno([(0,.0),(.07,.01),(.105,.09),(.09,.18),(.05,.22),(0,.22)],LZ,32,'z',(x,-.30,2.0));torno([(.055,.21),(.075,.22),(.05,.27),(0,.28)],OU,32,'z',(x,-.30,2.0));l=bpy.data.lights.new('p','POINT');l.energy=26;l.color=(1,.72,.38);l.shadow_soft_size=.1;o=bpy.data.objects.new('p',l);bpy.context.collection.objects.link(o);o.location=(x,-.30,1.94)
    l=bpy.data.lights.new('p','AREA');l.energy=30;l.size=2.4;l.color=(1,.80,.55);o=bpy.data.objects.new('p',l);bpy.context.collection.objects.link(o);o.location=(0,-.25,2.45)
    # mercadorias: em cima do balcão
    p('cantaro',(-1.45,-.22,.965),alt=.60,az=20);p('paes',(-.86,-.30,.965),larg=.56);p('coroa',(.0,-.28,1.075),larg=.50,az=10)
    cx(-.33,.33,-.50,-.06,.965,1.085,M('al','#8f1d4c',.55),.05,5)
    T=[(.72,-.34),(.93,-.22),(.74,-.14)]
    for j,(x,y) in enumerate(T):
        for k in range((5,8,4)[j]):moeda(x+.012*math.sin(k*2.1),y+.01*math.cos(k*1.7),.985+k*.037,OU,O2)
    moeda(.86,-.47,1.10,OU,O2,rx=math.radians(74),rz=math.radians(-12),r=.145)
    p('espigas',(1.44,-.24,.965),larg=.50)
    # nas prateleiras
    purpura((-1.12,.70,1.42),.52,5);p('chifre',(-.38,.68,1.42),alt=.34,az=180);p('balanca',(.32,.70,1.42),alt=.48,az=0);p('cantaro',(.98,.70,1.42),alt=.42);p('espigas',(1.42,.70,1.42),larg=.36)
    p('pomba',(1.66,-.60,2.52),alt=.42,az=-55)
    # no chão
    p('leao',(-1.28,-1.10,0),alt=.80,az=38);ovelha((1.42,-1.02,0),.72,-28)
    s.view_layers[0].cycles.use_denoising=True;quadro(s,'barraca',AR[0],AR[1],4.62,(0,0,1.50),el=7,az=0,orto=False,am=AR[2],luzk=.62)
AR=(int(sys.argv[1]),int(int(sys.argv[1])*.80),int(sys.argv[2])) if __name__=='__main__' else None
if __name__=='__main__':barraca()

if __name__=='__main__' and len(sys.argv)>3:
    AR=(int(sys.argv[1]),0,int(sys.argv[2]))
