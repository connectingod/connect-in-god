# cenas.py: vistas da tenda (paisagens de fundo)
import sys;from kit import *
A2=sys.argv[2:];Wd=int(A2[0]) if A2 else 480;AMO=int(A2[1]) if len(A2)>1 else 16
def cam(s,alt=1.7,alvo=1.9,fov=46,y=-7):
    c=s.camera;c.data.type='PERSP';c.data.angle=math.radians(fov);c.location=(0,y,alt);c.rotation_euler=(Vector((0,20,alvo))-Vector((0,y,alt))).to_track_quat('-Z','Y').to_euler();c.data.clip_end=2000
def tira(s,nome):
    s.render.resolution_x=Wd;s.render.resolution_y=int(Wd*.70);s.cycles.samples=AMO;s.render.film_transparent=False;s.render.filepath=f'/home/claude/previa/ren/out/{nome}.png';s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGB';bpy.ops.render.render(write_still=True)
def ceu(s,L,est=0,lua=None):
    """céu em degradê: painel grande atrás; L = [(altura 0..1, cor)]"""
    m=bpy.data.materials.new('ceu');m.use_nodes=True;t=m.node_tree;e=t.nodes.new('ShaderNodeEmission');a=t.nodes.new('ShaderNodeVertexColor');a.layer_name='cor';t.links.new(a.outputs[0],e.inputs[0]);t.links.new(e.outputs[0],t.nodes['Material Output'].inputs[0])
    n=(700,460);X,Z=np.meshgrid(np.linspace(-150,150,n[0]),np.linspace(-20,150,n[1]));h=np.clip(Z/85,0,1);c=np.stack([np.interp(h,[q[0] for q in L],[C(q[1])[k] for q in L]) for k in range(3)],-1);c=c*(1+.05*fbm(P3(X*.02,Z*.05,4),4))[...,None]
    nu=ss(.10,.55,fbm(P3(X*.016,Z*.055,9),5))*.35
    if est==0:c=mix(c,C('#ffffff')*.98,nu[...,None]*.9)
    malha(np.stack([X,np.full_like(X,170),Z],-1),grade(*n)[:,::-1],c.reshape(-1,3),m,nome='ceu')
    if est:
        R=np.random.RandomState(4);e_,f=esfera(5);Q=[]
        for i in range(est):x,z=R.uniform(-95,95),R.uniform(12,88);Q.append((e_*(.13+.36*R.rand()**4)+np.array([x,160,z]),f,C('#fff6da')*(.7+.6*R.rand())))
        junta(Q,None,mat('estrela',.5,emit=7),'est')
    if lua:e_,f=esfera(30);malha(e_*lua[2]+np.array([lua[0],158,lua[1]]),f,C('#fff1c9'),mat('lua',.6,emit=2.2),nome='lua')
def morros(y,h,cor,seed,cor2=None,x=70,rug=.05):
    n=(420,40);X,T=np.meshgrid(np.linspace(-x,x,n[0]),np.linspace(0,1,n[1]));H=h*(.55+.45*nz(P3(X*rug,X*0,seed)))+h*.18*fbm(P3(X*rug*4,X*0,seed+3),4);Y=y+T*14;Z=H*np.sin(np.pi*T*.5)**.8-1.2+.35*h*.2*fbm(P3(X*.25,Y*.25,seed),4);c=mix(np.broadcast_to(C(cor),(*X.shape,3)),C(cor2 or cor),ss(.0,h,Z)[...,None]);malha(np.stack([X,Y,Z],-1),grade(*n),c.reshape(-1,3),mat('longe',.95,spec=.1),nome='morro')
def noite():
    s=cena(sol=1.1,cor='#a9b8ff',az=35,elev=42,ang=2,ceu='#26306e',chao='#3a2a55',amb=.55,look=None);cam(s);ceu(s,[(0,'#d9778f'),(.12,'#8d4f96'),(.34,'#41338a'),(.7,'#1c2163'),(1,'#121447')],420,(38,52,6.5))
    d=lambda X,Y:.55*np.sin(X*.16+Y*.10)+.9*np.maximum(0,np.sin(X*.07-Y*.055+1.2))**2*ss(8,30,Y)*3+.02*np.sin(X*1.2+Y*7+3*nz(P3(X*.3,Y*.3,2)))
    terreno(d,lambda X,Y,Z:mix(np.broadcast_to(C('#b98a78'),(*X.shape,3)),C('#e8b58e'),ss(-.6,2.2,Z)[...,None]),mat('areia',.95,bump=.25,esc=9,spec=.1),x=(-60,60),y=(-6,90),n=(700,700));morros(100,16,'#4a3a7a',5,'#6a4f94')
    palmeira((-6.2,8,.2),5.2,(1.1,.3),3,13,2.5);palmeira((-7.8,10,.2),4.0,(-.6,.3),7,12,2.2)
    for x,y,e,c in((5.6,13,1.5,'#7a2f3a'),(9.0,17,1.7,'#5a3a70'),(1.4,21,1.4,'#7a4a2a')):
        z=float(d(np.array(x),np.array(y)));P=np.array([[-1.5,-1,0],[1.5,-1,0],[1.5,1,0],[-1.5,1,0],[-1.0,0,1.5],[1.0,0,1.5]])*e+np.array([x,y,z]);malha(P,np.array([[0,1,5,4],[2,3,4,5]]),C(c),mat('pano',.9,spec=.1),liso=False);malha(P,np.array([[1,2,5],[3,0,4]]),C(c)*.7,mat('pano',.9,spec=.1),liso=False);q=np.array([[-.32,-1.01,0],[.32,-1.01,0],[.0,-.45,.85]])*e+np.array([x,y,z+.01]);malha(q,np.array([[0,1,2]]),C('#ffc25a'),mat('luzt',.9,emit=5),liso=False);luz((x,y-1.8*e,z+.6),70,'#ffb050',.3)
    chama((-1.9,7.5,float(d(np.array(-1.9),np.array(7.5)))),1.1,2);luz((-1.9,7.2,1.2),160,'#ff9a40',.2);tira(s,'cena-noite')
def trigo():
    s=cena(sol=4.0,cor='#ffd29a',az=-52,elev=24,ang=3,ceu='#ffd9b0',chao='#c98a3c',amb=.8,look=None,exp=-.05);cam(s);ceu(s,[(0,'#ffe2a0'),(.14,'#ffbf7a'),(.36,'#f79a86'),(.7,'#8fa9dc'),(1,'#5f8fd6')])
    d=lambda X,Y:.5*np.sin(X*.09+Y*.05)+.03*Y*ss(10,60,Y);terreno(d,lambda X,Y,Z:np.broadcast_to(C('#b9832f'),(*X.shape,3)),mat('terra',.95,bump=.3,esc=7,spec=.1),x=(-60,60),y=(-6,90),n=(300,300))
    R=np.random.RandomState(2)
    for a,b,n,h,w in((-1.5,8,26000,1.15,.022),(8,24,30000,1.3,.035),(24,70,30000,1.7,.085)):
        Y=a+(b-a)*R.rand(n)**.8;X=(R.rand(n)*2-1)*(5+Y*.62+3);k=np.abs(X-1.0*np.sin(Y*.16))>.55+.02*Y;X,Y=X[k],Y[k];capim(np.stack([X,Y,d(X,Y)],-1),mat('espiga',.6,spec=.3,sss=.15),('#b9791f','#ffdf7a'),h,int(a)+5,w)
    morros(78,13,'#b8804e',8,'#d9a566');morros(120,24,'#a98aa8',3,'#c9a6b4')
    for x,y,h,r in((-7.5,20,3.2,2.0),(9.5,26,3.8,2.5),(13,38,4,2.6)):arvore((x,y,float(d(np.array(x),np.array(y)))),h,r,int(x*3+60),('#4a5a22','#c9b84a'))
    casa((4.6,34,float(d(np.array(4.6),np.array(34)))),(4,3.4,2.8),.2,'#e9c793',4);tira(s,'cena-trigo')
def lago():
    s=cena(sol=3.8,cor='#fff0cf',az=-40,elev=34,ang=2.5,ceu='#a9d4ff',chao='#4fb0d0',amb=.8,look=None,exp=-.05);cam(s);ceu(s,[(0,'#fdf0d2'),(.14,'#c4e6f5'),(.45,'#7fc0f0'),(1,'#3f8fe0')])
    pr=lambda X:3.2+.5*np.sin(X*.7)+.4*nz(P3(X*.8,X*0,1));terreno(lambda X,Y:-.75+1.15*ss(-1.8,1.6,pr(X)-Y)+.07*nz(P3(X*1.2,Y*1.2,2)),lambda X,Y,Z:mix(np.broadcast_to(C('#d8b47a'),(*X.shape,3)),C('#8fae46'),ss(2.4,3.6,pr(X)-Y+.4*nz(P3(X,Y,5)))[...,None]),mat('terra',.95,bump=.35,esc=7,spec=.1),x=(-22,22),y=(-6,12),n=(500,300))
    terreno(lambda X,Y:onda(X,Y,.9),lambda X,Y,Z:mix(mix(np.broadcast_to(C('#7fe6dc'),(*X.shape,3)),C('#1fa6d0'),ss(3,8,Y)[...,None]),C('#ffffff'),(veias(X,Y,.7)*.35*ss(26,4,Y))[...,None]),mat('agua',.10,bump=.14,esc=2.6,coat=1,spec=.5),x=(-60,60),y=(1.5,95),n=(700,700),nome='lago')
    morros(92,13,'#7fa05a',6,'#a9b870');morros(125,24,'#8fa9b8',2,'#b4c4cc')
    f=casco((3.6,12.5,.12),2.4,.95,.95,-.35);tubo([f([.1,0,.2]),f([.1,0,2.0]),f([.1,0,4.2])],.07,C('#6b4527'),mat('pau',.75,bump=.3,esc=10),n=6);tubo([f([-1.9,0,3.8]),f([.1,0,3.95]),f([1.9,0,3.8])],.05,C('#6b4527'),mat('pau',.75,bump=.3,esc=10),n=6)
    U,V=np.meshgrid(np.linspace(-1,1,40),np.linspace(0,1,24));Q=np.stack([U*1.85+.1,-.55*np.sin(np.pi*V)*(1-.4*U*U)-.05,3.75-V*2.55],-1).reshape(-1,3);co=np.where(((np.floor((U+1)*3.5)%2)==0)[...,None],C('#fff3df'),C('#d8452a'));malha(f(Q),grade(40,24),co.reshape(-1,3),mat('vela',.85,spec=.1,sss=.1),nome='vela')
    casco((-6.6,26,.12),2.0,.8,.8,.5,faixa='#2f7fb8')
    R=np.random.RandomState(3);P=[(x,y) for x,y in zip(R.uniform(-12,12,1600),R.uniform(-3.5,1.2,1600))];capim([(x,y,.36) for x,y in P],FO(),('#4f7a26','#b9cf5a'),.42,2,.03);flores([(x,y,.36) for x,y in P[:60]],['#ff6a5a','#fff','#ffd23f'],.09,3,.3);palmeira((-5.0,2.2,.2),4.6,(-.5,.2),4,13,2.3);tira(s,'cena-lago')
def oliveiras():
    s=cena(sol=3.6,cor='#ffe6b8',az=-46,elev=36,ang=3,ceu='#c6defa',chao='#b9a06a',amb=.8,look=None,exp=-.05);cam(s);ceu(s,[(0,'#fff2d8'),(.2,'#cfe6f2'),(.5,'#93c4ee'),(1,'#4f94dc')])
    d=lambda X,Y:.35*np.sin(X*.13+Y*.07)+.05*np.maximum(0,Y-6);tr=lambda X,Y:np.abs(X-1.3*np.sin(Y*.18));terreno(d,lambda X,Y,Z:mix(np.broadcast_to(C('#e3c48e'),(*X.shape,3)),mix(np.broadcast_to(C('#6d9436'),(*X.shape,3)),C('#a8bd55'),ss(-.3,.4,fbm(P3(X*.5,Y*.5,2),4))[...,None]),ss(.8,1.5,tr(X,Y)+.3*nz(P3(X,Y,4)))[...,None]),mat('terra',.95,bump=.4,esc=7,spec=.1),x=(-50,50),y=(-6,80),n=(500,500))
    R=np.random.RandomState(5);X=R.uniform(-13,13,9000);Y=R.uniform(-3,20,9000);k=tr(X,Y)>1.3;X,Y=X[k],Y[k];capim(np.stack([X,Y,d(X,Y)],-1),FO(),('#4f7a26','#c0cf62'),.42,2,.03);q=R.choice(len(X),130);flores(np.stack([X[q],Y[q],d(X[q],Y[q])],-1),['#d9362a','#fff','#b88ae0'],.09,3,.32)
    for x,y,h,r in((-4.6,7,2.5,1.8),(5.2,8.5,2.7,1.9),(-7.5,14,2.8,2.1),(3.8,16,2.7,1.9),(9.5,15,3,2.2),(-3.6,22,2.8,2.0),(7,25,3,2.2),(-11,24,3.2,2.4),(1.8,31,3,2.2)):arvore((x,y,float(d(np.array(x),np.array(y)))),h,r,int(x*7+99),('#4f6238','#b9c79a'),N=3200,tam=.13)
    morros(72,12,'#9aa662',4,'#c0bd7a');morros(110,22,'#8fa9b8',9,'#b9c8cc');tira(s,'cena-oliveiras')
def cedros():
    s=cena(sol=3.2,cor='#fff1dc',az=-42,elev=34,ang=2.5,ceu='#bcd8f8',chao='#dfe8f5',amb=.85,look=None,exp=-.12);cam(s);ceu(s,[(0,'#fbe9e2'),(.16,'#d9e4f6'),(.5,'#8fbdf0'),(1,'#4a86d8')])
    d=lambda X,Y:.4*np.sin(X*.12+Y*.09)+.035*np.maximum(0,Y-4);terreno(d,lambda X,Y,Z:mix(np.broadcast_to(C('#dfe9f8'),(*X.shape,3)),C('#ffffff'),ss(-.3,.4,fbm(P3(X*.3,Y*.3,2),4))[...,None])*.93,mat('neve',.8,bump=.12,esc=5,spec=.3,sss=.2),x=(-60,60),y=(-6,90),n=(400,400))
    for i,(x,y,h) in enumerate(((-5.6,7,5.4),(6.0,9,6.2),(-9,14,6.8),(10.5,16,7),(3.4,20,6),(-4,23,6.4),(-14,24,7.5),(8,28,7),(-1,33,6.6),(16,30,8),(-9,36,7.5))):cedro((x,y,float(d(np.array(x),np.array(y)))),h,i+2,('#1f4a34','#6fa468'),1)
    n=(500,60);X,T=np.meshgrid(np.linspace(-90,90,n[0]),np.linspace(0,1,n[1]))
    for y,h,sd in((85,30,3),(120,48,8)):H=h*(.55+.6*nz(P3(X*.035,X*0,sd))+.32*np.abs(nz(P3(X*.11,X*0,sd+2))));Z=H*T-1;r=fbm(P3(X*.12,Z*.12,sd),5);malha(np.stack([X,y+T*10+3*r,Z],-1),grade(*n),mix(np.broadcast_to(C('#8b98b8'),(*X.shape,3)),C('#ffffff'),ss(-.12,.10,r+.5*(T-.45))[...,None]).reshape(-1,3),mat('longe',.95,spec=.1),nome='serra')
    R=np.random.RandomState(8);e,f=esfera(5);junta([(e*(.02+.03*R.rand())+np.array([R.uniform(-6,6),R.uniform(-2,9),R.uniform(.5,6.5)]),f) for _ in range(260)],'#ffffff',mat('floco',.6,emit=.5),'neva');tira(s,'cena-cedros')
def cidade():
    s=cena(sol=3.7,cor='#ffc48a',az=-56,elev=22,ang=3,ceu='#ffc9b0',chao='#a86a5a',amb=.75,look=None,exp=-.02);cam(s,1.7,2.6);ceu(s,[(0,'#ffd9a0'),(.14,'#ff9f7a'),(.36,'#d9698e'),(.68,'#7a4fa8'),(1,'#43328c')])
    d=lambda X,Y:.25*np.sin(X*.2)+.11*np.maximum(0,Y-7);terreno(d,lambda X,Y,Z:mix(np.broadcast_to(C('#c98f5c'),(*X.shape,3)),C('#93963f'),ss(-.1,.35,fbm(P3(X*.4,Y*.4,2),4))[...,None]),mat('terra',.95,bump=.4,esc=7,spec=.1),x=(-50,50),y=(-6,70),n=(400,400))
    z=lambda x,y:float(d(np.array(float(x)),np.array(float(y))))
    muro([(-26,17,0),(-12,15.5,0),(0,15,0),(12,15.5,0),(26,17,0)],3.0,seed=3,z0=.6)
    R=np.random.RandomState(11);Co=['#eac18c','#dfae78','#f0cf9e','#d9a26e']
    for y in range(19,44,4):
        for x in np.arange(-24,25,4.1):
            if abs(x)<3.2 and y>30:continue
            casa((x+R.uniform(-.5,.5),y+R.uniform(-.6,.6),z(x,y)-.2),(R.uniform(2.8,3.9),R.uniform(2.6,3.4),R.uniform(2.3,4.4)),R.uniform(-.12,.12),Co[R.randint(4)],int(R.randint(999)),acesa=R.rand()<.6,cupula=R.rand()<.22)
    b=z(0,40);caixas([((0,42,b+1.2),(7,5,1.4),0,'#f3dcae'),((0,43,b+5.2),(3.0,3.2,3.4),0,'#fff0cf'),((0,42,b+8.8),(3.2,3.4,.25),0,'#ffc94a'),((-2.0,39.4,b+4.2),(.30,.30,2.4),0,'#ffd778'),((2.0,39.4,b+4.2),(.30,.30,2.4),0,'#ffd778'),((0,39.75,b+4.0),(1.0,.10,2.0),0,'#c98a2a')],mat('templo',.6,spec=.4),r=.06)
    for x,y,h in((-8,9,4.6),(-10,11,5.2),(8.6,10,4.8),(11,12,5.4),(-14,12,5)):cipreste((x,y,z(x,y)),h,int(x+30))
    X=R.uniform(-13,13,5000);Y=R.uniform(-3,14,5000);capim(np.stack([X,Y,d(X,Y)],-1),FO(),('#7a7a2c','#dcc060'),.4,2,.03);tira(s,'cena-cidade')
if __name__=='__main__':
    for q in sys.argv[1].split(','):globals()[q]()
