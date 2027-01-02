# instr.py: os instrumentos do quarto (02/01/2027, pedido do Roger). Cada um é montado em pé na origem, de frente, em metros, e vai para o lugar por `gira`.
# uso: python3 quarto.py mus-violao,mi-mus-violao 32 900   (as funções são chamadas por quarto.py)
from loja import *
def mexe(f,T):
    """o que f criar recebe a matriz T por cima"""
    A=set(bpy.data.objects);f();bpy.context.view_layer.update()
    for o in set(bpy.data.objects)-A:o.matrix_world=T@o.matrix_world
rx=lambda g,p=(0,0,0):Matrix.Translation(p)@Matrix.Rotation(math.radians(g),4,'X')@Matrix.Translation([-v for v in p])
ry=lambda g,p=(0,0,0):Matrix.Translation(p)@Matrix.Rotation(math.radians(g),4,'Y')@Matrix.Translation([-v for v in p])
rz=lambda g,p=(0,0,0):Matrix.Translation(p)@Matrix.Rotation(math.radians(g),4,'Z')@Matrix.Translation([-v for v in p])
def suave(P,n=9):
    """contorno fechado que passa pelos pontos"""
    P=np.array(P,float);k=len(P);O=[]
    for i in range(k):
        a,b,c,d=P[i-1],P[i],P[(i+1)%k],P[(i+2)%k]
        for t in np.linspace(0,1,n,endpoint=False):O.append(tuple(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3)))
    return O
espelha=lambda P:P+[(-x,z) for x,z in P[::-1] if abs(x)>1e-6] # metade de baixo para cima; o outro lado volta
def cresce(P,d):
    """contorno para fora (d>0) ou para dentro"""
    P=np.array(P);n=len(P);O=[];s=np.sign(sum(P[i][0]*P[(i+1)%n][1]-P[(i+1)%n][0]*P[i][1] for i in range(n)))
    for i in range(n):t=P[(i+1)%n]-P[i-1];t=t/np.linalg.norm(t);O.append((P[i][0]+s*t[1]*d,P[i][1]-s*t[0]*d))
    return O
def placa(P,z0,z1,m,bev=0,seg=3):
    """contorno no chão (x,y), de z0 a z1"""
    n=len(P);V=[(x,y,z0) for x,y in P]+[(x,y,z1) for x,y in P];me=bpy.data.meshes.new('pl');me.from_pydata(V,[],[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)]);return ob(acerta(me),m,bev,seg=seg)
def disco(x,z,r,y0,y1,m,b=.002,n=40):return torno([(0,-y0),(r,-y0),(r,-y1-b),(r-b,-y1),(0,-y1)],m,n,'y',(x,0,z))
def fio(a,b,r,m):return tubo([(*a,r),(*[(a[i]*2+b[i])/3 for i in range(3)],r),(*[(a[i]+b[i]*2)/3 for i in range(3)],r),(*b,r)],1,m)
def bola(x,y,z,r,m,e=(1,1,1)):o=torno([(0,-r)]+[(r*math.cos(a),r*math.sin(a)) for a in np.linspace(-1.5,1.5,14)]+[(0,r)],m,32,'z');o.location=(x,y,z);o.scale=e;return o
PT=lambda:M('ipt','#17131f',.35,0,.4);CR=lambda:M('icr','#dfe3ee',.18,.85);OU=lambda:M('iou','#ffc540',.20,.72,.5);CREME=lambda:M('icm','#fff0d8',.35,0,.5);EB=lambda:M('ieb','#2a1a17',.4,0,.25);NAC=lambda:M('inc','#fff8ef',.2,0,.8)
def madeira(n,c1,c2,esc=(40,1.4),rug=.35,coat=.6,dir='z'):
    """veio que corre no sentido do instrumento"""
    if n in bpy.data.materials:return bpy.data.materials[n]
    m=bpy.data.materials.new(n);m.use_nodes=True;t=m.node_tree;p=t.nodes['Principled BSDF'];p.inputs['Roughness'].default_value=rug;p.inputs['Coat Weight'].default_value=coat
    g=t.nodes.new('ShaderNodeTexCoord');mp=t.nodes.new('ShaderNodeMapping');e=esc;mp.inputs['Scale'].default_value=(e[0],e[0],e[1]) if dir=='z' else (e[1],e[0],e[0]);n_=t.nodes.new('ShaderNodeTexNoise');n_.inputs['Scale'].default_value=1.6;n_.inputs['Detail'].default_value=4;r=t.nodes.new('ShaderNodeValToRGB');r.color_ramp.elements[0].position=.34;r.color_ramp.elements[1].position=.66;r.color_ramp.elements[0].color=(*lin(c1),1);r.color_ramp.elements[1].color=(*lin(c2),1)
    t.links.new(g.outputs['Object'],mp.inputs[0]);t.links.new(mp.outputs[0],n_.inputs['Vector']);t.links.new(n_.outputs['Fac'],r.inputs[0]);t.links.new(r.outputs[0],p.inputs['Base Color']);return m
def apoio(h=.34,w=.15,m=None):
    """suporte de chão em A, com os dois braços que seguram o corpo"""
    m=m or PT()
    for s in(-1,1):tubo([(s*.02,.10,h+.10,.011),(s*.10,.02,h*.55,.011),(s*(w+.05),-.10,.012,.011)],1,m);tubo([(s*.085,.03,h*.62,.010),(s*w*.62,-.02,.135,.010),(s*w*.62,-.14,.120,.012),(s*w*.62,-.165,.150,.012)],1,m)
    tubo([(0,.10,h+.10,.011),(0,.20,h*.5,.011),(0,.30,.012,.011)],1,m)
    for x,y in((-w-.05,-.10),(w+.05,-.10),(0,.30)):bola(x,y,.014,.016,m)
def braco_(z0,z1,w0,w1,y,m,trastes=12,pontos=True,esp=.018,mt=None):
    """escala do braço, com trastes e marcas"""
    prisma([(-w0/2,z0),(w0/2,z0),(w1/2,z1),(-w1/2,z1)],y,y-esp,m,.003,2);mt=mt or CR();L=z1-z0
    for i in range(1,trastes+1):
        z=z1-L*(1-2**(-i/trastes*1.35))/(1-2**(-1.35)) if trastes>1 else z1;w=w1+(w0-w1)*(z1-z)/L;cx(-w/2+.001,w/2-.001,y-esp-.0025,y-esp,z-.0013,z+.0013,mt,0) if i<trastes else 0
        if pontos and i in(3,5,7,9):disco(0,z+.012,.0045,y-esp,y-esp-.0012,NAC(),.0003,20)
def tarraxas(zs,w,y,m,lado=(-1,1)):
    for s in lado:
        for z in zs:fio((s*w*.6,y,z),(s*(w+.014),y,z),.0032,CR());bola(s*(w+.022),y,z,.010,m,(.9,.55,1.15))
def cordas(xs0,z0,xs1,z1,y0,y1,m,r=.0017):
    for a,b in zip(xs0,xs1):fio((a,y0,z0),(b,y1,z1),r,m)
# ---------- violão ----------
V_=[(0,0),(.095,.006),(.165,.045),(.193,.118),(.178,.195),(.140,.250),(.126,.285),(.138,.335),(.146,.385),(.128,.440),(.080,.472),(0,.480)]
def violao(topo=('#e9b468','#f5cf8e'),lado_='#7a3a1c'):
    C=suave(espelha(V_),8);la=M('ivl',lado_,.32,0,.7);tp=madeira('ivt',*topo,(46,2.2),.32,.8);cr=CREME()
    prisma(C,.055,-.050,la,.006,2);prisma(cresce(C,.0025),-.040,-.0535,cr,.003,2);prisma(cresce(C,-.006),-.050,-.0560,tp,.001,1)
    torno([(0,.0562),(.043,.0562)],M('ivf','#1c0d08',.9),48,'y',(0,0,.305))
    for r,w,c in((.0445,.004,'#5b2a14'),(.050,.003,'#ffdf9f'),(.055,.004,'#7a3a1c')):torno([(r,.0560),(r,.0572),(r+w,.0572),(r+w,.0560)],M('ir'+c,c,.4),64,'y',(0,0,.305))
    o=prisma(suave([(.052,.345),(.075,.300),(.060,.235),(.095,.215),(.118,.262),(.112,.310),(.085,.345)],6),-.056,-.0578,M('ivg','#3b1a10',.25,0,.8),0)
    eb=EB();prisma(arred([(-.075,.118),(.075,.118),(.082,.130),(.060,.146),(-.060,.146),(-.082,.130)],.006,3),-.055,-.066,eb,.003,2);cx(-.040,.040,-.070,-.064,.136,.140,cr,.001)
    md=M('ivn','#8a4a24',.4,0,.5);prisma([(-.028,.44),(.028,.44),(.0235,.86),(-.0235,.86)],-.018,-.046,md,.008,3);braco_(.345,.86,.056,.046,-.050,eb,13)
    cx(-.0235,.0235,-.070,-.048,.858,.866,cr,.002)
    def cab():prisma(arred([(-.026,.862),(.026,.862),(.040,.905),(.036,1.005),(0,1.016),(-.036,1.005),(-.040,.905)],.010,4),-.030,-.050,M('ivh','#5b2812',.5,0,.15),.004,2);tarraxas((.905,.940,.975),.038,-.040,cr);[disco(s*.017,z,.0055,-.050,-.058,CR(),.001,20) for s in(-1,1) for z in(.905,.940,.975)]
    mexe(cab,rx(-9,(0,-.04,.862)))
    X=[(i-2.5)*.0092 for i in range(6)];cordas([x*1.35 for x in X],.138,[x*.82 for x in X],.862,-.0735,-.0725,M('ics','#f2ead8',.3,.4),.0013)
def f_violao():apoio(.34,.16);mexe(violao,Matrix.Translation((0,-.055,.135))@rx(-11))
# ---------- guitarra e contrabaixo ----------
G_=[(-.010,.005),(.075,.000),(.142,.030),(.165,.090),(.140,.155),(.112,.200),(.118,.250),(.150,.300),(.158,.345),(.128,.355),(.085,.318),(.045,.310),(-.030,.312),(-.062,.330),(-.095,.392),(-.135,.428),(-.160,.400),(-.152,.335),(-.122,.270),(-.118,.215),(-.148,.160),(-.168,.095),(-.140,.030),(-.075,.002)]
def guitarra(cor='#f2451f',n=6,L=.66,esc_='#ffdfae',placa_='#fff6ea'):
    C=suave(G_,7);c=M('igc'+cor,cor,.22,0,1);prisma(C,.022,-.022,c,.013,5);P=placa_ and prisma(suave([(.118,.110),(.095,.175),(.080,.225),(.098,.268),(.060,.290),(.030,.292),(-.030,.292),(-.058,.300),(-.072,.262),(-.050,.215),(.000,.150),(.050,.100),(.090,.085)],6),-.021,-.0255,M('igp',placa_,.3,0,.7),.001,1)
    cr=CR();pt=PT();Z=.300+L
    for z in((.135,.185,.235) if n==6 else (.150,.215)):prisma(arred([(-.040,z-.011),(.040,z-.011),(.040,z+.011),(-.040,z+.011)],.010,5),-.024,-.033,pt,.002,2);[disco((i-(n-1)/2)*(.0115 if n==6 else .0165),z,.0030,-.033,-.0345,cr,.0005,14) for i in range(n)]
    cx(-.040,.040,-.036,-.022,.072,.100,cr,.004)
    for x,z in((.085,.085),(.112,.060),(.118,.100)) if n==6 else ((.090,.075),(.120,.070)):torno([(0,.040),(.010,.040),(.012,.037),(.013,.022)],OU() if n==6 else cr,28,'y',(x,0,z))
    nk=M('ign',esc_,.35,0,.6);prisma([(-.027,.26),(.027,.26),(.022,Z),(-.022,Z)],-.008,-.030,nk,.006,3);braco_(.262,Z,.054,.043,-.030,EB() if n==4 else M('ige','#3a2018',.4,0,.3),16,esp=.007);cx(-.022,.022,-.044,-.030,Z-.002,Z+.006,CREME(),.002)
    def cab():
        if n==6:prisma(suave([(-.024,Z+.002),(.024,Z+.002),(.030,Z+.040),(.050,Z+.110),(.048,Z+.168),(.018,Z+.186),(-.014,Z+.160),(-.030,Z+.060)],7),-.012,-.030,nk,.004,2)
        else:prisma(arred([(-.024,Z),(.024,Z),(.046,Z+.045),(.040,Z+.155),(0,Z+.172),(-.040,Z+.155),(-.046,Z+.045)],.014,5),-.012,-.030,c,.004,2)
        for i in range(6 if n==6 else 4):
            if n==6:x=-.022+i*.0075;z=Z+.030+i*.024;fio((x-.004,-.021,z),(x-.030+.000*i,-.021,z),.0030,cr);bola(x-.038,-.021,z,.0085,cr,(1,.5,1.1));disco(x+.014,z,.0052,-.030,-.040,cr,.001,18)
            else:s=-1 if i<2 else 1;z=Z+.060+(i%2)*.058;fio((s*.030,-.021,z),(s*.060,-.021,z),.0038,cr);bola(s*.070,-.021,z,.013,cr,(1,.45,1.2));disco(s*.022,z,.0075,-.030,-.042,cr,.001,18)
    mexe(cab,rx(-6,(0,-.03,Z)))
    X=[(i-(n-1)/2)*(.0105 if n==6 else .0150) for i in range(n)];cordas(X,.088,[x*(.68 if n==6 else .72) for x in X],Z+.002,-.0405,-.0425,M('icg','#eef1f8',.2,.7),.0012 if n==6 else .0021)
def caixa(w,h,d,cor='#211a2b',grade='#57506a',alto=1,logo=True):
    """amplificador"""
    a=M('icx'+cor,cor,.6,0,.1);cx(-w/2,w/2,-d/2,d/2,.014,h,a,.016,4);cx(-w/2+.022,w/2-.022,-d/2-.006,-d/2+.01,.036,h-.085,M('igr'+grade,grade,.8),.006);cx(-w/2+.022,w/2-.022,-d/2-.008,-d/2+.01,h-.073,h-.018,OU(),.004)
    for i in range(5):torno([(0,.020),(.008,.020),(.010,.016),(.011,0)],PT(),24,'y',(-w/2+.055+i*(w-.11)/4,-d/2-.004,h-.046))
    zs=[(.036+h-.085)/2] if alto==1 else [.036+(h-.121)*k for k in(.27,.75)];r=min(w*.36,(h-.15)/2/alto*1.02)
    for z in zs:torno([(r,.0070),(r+.006,.0105),(r+.012,.0070)],PT(),72,'y',(0,-d/2,z));torno([(0,.0068),(r,.0068)],M('ifa','#3b344c',.8),72,'y',(0,-d/2,z));torno([(0,.0105),(r*.20,.0088),(r*.26,.0070)],M('ifb','#4b425f',.7),40,'y',(0,-d/2,z))
    if logo:marca(.070,(w/2-.072,.066),-d/2-.006,-d/2-.013,M('igb','#fffaf2',.35,0,.5),M('igz','#ff7a3c',.3,.1,.5))
    tubo([(-.06,0,h-.004,.008),(-.055,0,h+.026,.009),(.055,0,h+.026,.009),(.06,0,h-.004,.008)],1,PT())
    for x in(-w/2+.03,w/2-.03):
        for y in(-d/2+.03,d/2-.03):bola(x,y,.012,.012,PT())
def f_guitarra():mexe(lambda:(apoio(.30,.14),mexe(guitarra,Matrix.Translation((0,-.050,.130))@rx(-11))),Matrix.Translation((-.17,-.05,0))@rz(8));mexe(lambda:caixa(.40,.42,.23),Matrix.Translation((.24,.06,0))@rz(-10));tubo([(-.10,-.13,.22,.005),(.02,-.24,.02,.005),(.10,-.28,.006,.005),(.24,-.25,.006,.005),(.30,-.16,.10,.005),(.30,-.09,.36,.005)],1,PT())
def f_baixo():mexe(lambda:caixa(.44,.66,.27,'#1c2733','#5d7486',2),Matrix.Translation((.22,.10,0))@rz(-10));mexe(lambda:(apoio(.30,.14),mexe(lambda:guitarra('#149a92',4,.84,'#e8b072','#fff0d8'),Matrix.Translation((0,-.050,.130))@rx(-10))),Matrix.Translation((-.20,-.08,0))@rz(8));tubo([(-.13,-.16,.22,.005),(.0,-.27,.02,.005),(.08,-.31,.006,.005),(.20,-.27,.006,.005),(.28,-.16,.14,.005),(.28,-.08,.58,.005)],1,PT())
# ---------- violino e violoncelo (o mesmo desenho) ----------
W_=[(0,0),(.052,.003),(.088,.030),(.100,.075),(.092,.112),(.078,.132),(.066,.140),(.060,.165),(.062,.190),(.072,.206),(.080,.222),(.083,.255),(.070,.298),(.036,.325),(0,.331)]
def violino(grosso=1,queixo=True,cor=('#9a3f12','#c8641c')):
    C=suave(espelha(W_),8);tp=madeira('iwt'+cor[0],*cor,(60,3),.20,1);la=M('iwl','#7c2f0e',.25,0,.9);e=.017*grosso;prisma(cresce(C,-.004),e,-e,la,.002,1)
    for y0,y1 in((e+.004,e-.001),(-e+.001,-e-.0045)):prisma(C,y0,y1,tp,.0035,3)
    # tampo abaulado
    K=10;V=[];F_=[];c=np.array(cresce(C,-.008));m_=c.mean(0);n=len(c)
    for j in range(K+1):
        t=j/K;
        for x,z in c:V.append((m_[0]+(x-m_[0])*(1-t),-e-.0044-.0075*grosso**.5*(1-(1-t)**2.2),m_[1]+(z-m_[1])*(1-t)))
    for j in range(K):
        for i in range(n):F_.append((j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i))
    me=bpy.data.meshes.new('ab');me.from_pydata(V,[],F_);ob(acerta(me),tp);Y=-e-.0115*grosso**.5;eb=M('iwe','#15100f',.3,0,.5);pb=madeira('iwp','#e8c184','#f3d6a2',(40,6),.5,.1)
    for s in(-1,1):
        tubo([(s*.030,Y+.0035,.196,.0024),(s*.040,Y+.0025,.186,.0022),(s*.036,Y+.0022,.165,.0026),(s*.044,Y+.0035,.144,.0022),(s*.054,Y+.0060,.134,.0024)],1,eb);bola(s*.0315,Y+.0030,.1925,.0042,eb,(1,.3,1));bola(s*.0520,Y+.0050,.1385,.0046,eb,(1,.3,1))
    cx(-.020,.020,Y-.020*grosso**.5,Y+.004,.1605,.1645,pb,.0015)
    yt=Y-.014*grosso**.5;prisma([(-.010,.012),(.010,.012),(.021,.108),(.018,.118),(-.018,.118),(-.021,.108)],yt+.006,yt-.001,eb,.003,2);torno([(0,.0),(.0055,.0),(.0055,.006),(0,.006)],eb,20,'z',(0,0,-.004))
    def esc():prisma([(-.0205,.205),(.0205,.205),(.0125,.475),(-.0125,.475)],.004,-.005,eb,.0030,3)
    mexe(esc,Matrix.Translation((0,Y-.0075*grosso**.5,0))@rx(1.6,(0,0,.475)));prisma([(-.018,.30),(.018,.30),(.0125,.475),(-.0125,.475)],Y+.020,Y-.004,la,.006,3)
    def voluta():
        cx(-.0125,.0125,-.012,.012,.470,.535,la,.005)
        for k,(a,r) in enumerate(((0,.018),(0,.0125),(0,.007))):
            o=torno([(0,-.0135-.0018*k),(r,-.0135-.0018*k),(r,.0135+.0018*k),(0,.0135+.0018*k)],tp if k%2==0 else la,40,'z',(0,0,0),.002);o.matrix_world=Matrix.Translation((0,-.004,.550))@Matrix.Rotation(math.pi/2,4,'Y')
        for i,(s,z) in enumerate(((-1,.482),(1,.494),(-1,.508),(1,.520))):fio((0,0,z),(s*.026,0,z),.0026,eb);bola(s*.033,0,z,.0085,eb,(.8,.45,1.1))
    mexe(voluta,Matrix.Translation((0,Y+.006,0))@rx(-7,(0,0,.475)))
    X=[(i-1.5)*.0075 for i in range(4)];y1=Y-.021*grosso**.5;cordas([x*.9 for x in X],.116,X,.1625,yt-.002,y1,CR(),.0007);cordas(X,.1625,[x*.62 for x in X],.476,y1,Y-.0165*grosso**.5+.0005,CR(),.0007)
    if queixo:prisma(suave([(-.090,.030),(-.050,.004),(-.014,.010),(-.018,.040),(-.050,.060),(-.088,.062)],6),-e-.004,-e-.022,eb,.006,3)
def arco(L=.72,m=None):
    """arco em pé: vara, crina e talão"""
    w=M('iar','#7a3313',.3,0,.7);tubo([(0,0,0,.0040),(-.004,0,L*.35,.0038),(-.006,0,L*.7,.0034),(.006,0,L,.0034)],1,w);cx(.008,.0125,-.0045,.0045,.03,L-.01,M('icn','#fff4df',.6),.0005);cx(-.002,.018,-.005,.005,.020,.055,PT(),.002);cx(0,.014,-.004,.004,L-.014,L+.004,w,.002)
def f_violino():
    # suporte alto de tripé, com a estante de partitura atrás
    pt=PT()
    for g in(-90,30,150):a=math.radians(g);tubo([(0,.03,.16,.011),(math.cos(a)*.10,.03+math.sin(a)*.10,.10,.010),(math.cos(a)*.20,.03+math.sin(a)*.20,.012,.010)],1,pt);bola(math.cos(a)*.20,.03+math.sin(a)*.20,.014,.015,pt)
    fio((0,.03,.10),(0,.03,.98),.010,pt)
    for s in(-1,1):tubo([(0,.03,.40,.008),(s*.06,.01,.39,.008),(s*.065,-.075,.385,.009),(s*.065,-.090,.415,.009)],1,pt)
    tubo([(0,.03,.97,.008),(0,-.005,.985,.008),(-.030,-.030,.985,.007),(-.036,-.062,.985,.007)],1,pt);tubo([(0,-.005,.985,.008),(.030,-.030,.985,.007),(.036,-.062,.985,.007)],1,pt)
    mexe(lambda:mexe(violino,Matrix.Scale(1.18,4)),Matrix.Translation((0,-.040,.405)));mexe(arco,Matrix.Translation((.165,-.02,.30))@ry(-3))
    fio((0,.03,.62),(.165,.0,.62),.006,pt);fio((0,.03,.90),(.160,.0,.90),.006,pt)
    # partitura no chão, encostada
    def est():
        cx(-.19,.19,.0,.012,.62,.88,pt,.006);cx(-.20,.20,-.045,.012,.60,.622,pt,.005)
        for x0 in(-.165,.005):
            cx(x0,x0+.160,-.008,-.002,.625,.865,CREME(),.001)
            for k in range(4):
                for j in range(5):cx(x0+.015,x0+.145,-.0092,-.0080,.655+k*.052+j*.0062,.6562+k*.052+j*.0062,pt,0)
                for j in range(5):bola(x0+.030+j*.026,-.0092,.660+k*.052+((j*3+k)%5)*.0048,.0048,pt,(1.25,.3,1))
    mexe(est,Matrix.Translation((-.36,.16,0))@rz(14)@rx(-12,(0,0,.62)));fio((-.36,.18,.10),(-.36,.20,.70),.010,pt)
    for g in(-80,40,160):a=math.radians(g);tubo([(-.36,.18,.15,.010),(-.36+math.cos(a)*.09,.18+math.sin(a)*.09,.09,.009),(-.36+math.cos(a)*.18,.18+math.sin(a)*.18,.012,.009)],1,pt)
def f_violoncelo():
    pt=PT()
    def c():mexe(lambda:violino(1.55,False,('#a5491a','#cf7326')),Matrix.Scale(2.15,4));fio((0,0,-.008),(0,0,-.155),.007,CR());bola(0,0,-.155,.010,pt)
    mexe(c,Matrix.Translation((0,-.06,.160))@rx(-12))
    for s in(-1,1):tubo([(0,.16,.46,.013),(s*.12,.10,.24,.013),(s*.27,-.02,.014,.013)],1,pt);bola(s*.27,-.02,.016,.018,pt);tubo([(s*.06,.13,.36,.012),(s*.20,.03,.35,.012),(s*.225,-.09,.345,.013),(s*.215,-.115,.345,.013)],1,pt)
    tubo([(0,.16,.46,.013),(0,.27,.22,.013),(0,.36,.014,.013)],1,pt);mexe(lambda:mexe(arco,Matrix.Scale(1.25,4)),Matrix.Translation((.31,.02,.03))@ry(4)@rx(-10))
# ---------- teclado ----------
def f_teclado():
    pt=PT();a=M('itc','#26202f',.35,0,.5);W=.52;z=.66
    for s in(-1,1):tubo([(s*-.34,s*.035,.02,.016),(s*-.10,s*.035,.24,.016),(s*.10,s*.035,.42,.016),(s*.34,s*.035,z-.01,.016)],1,M('itx','#4a4358',.35,.4,.3))
    for zz,x in((.018,.34),(z-.012,.34)):
        for s in(-1,1):tubo([(s*x,-.15,zz,.014),(s*x,-.05,zz,.014),(s*x,.05,zz,.014),(s*x,.15,zz,.014)],1,pt)
    def t():
        cx(-W,W,-.15,.15,z,z+.050,a,.012,4);cx(-W,-W+.045,-.155,.15,z+.02,z+.082,a,.012,4);cx(W-.045,W,-.155,.15,z+.02,z+.082,a,.012,4);cx(-W,W,.000,.155,z+.03,z+.094,a,.014,4)
        n=29;k=(2*W-.096)/n;br=M('itb','#fffaf0',.22,0,.8)
        for i in range(n):x=-W+.048+i*k;cx(x+.0009,x+k-.0009,-.152,.0,z+.045,z+.074,br,.0028,2)
        for i in range(n-1):
            if i%7 in(0,1,3,4,5):x=-W+.048+(i+1)*k;cx(x-k*.29,x+k*.29,-.062,.0,z+.070,z+.090,pt,.003,2)
        cx(-W+.048,W-.048,-.004,.004,z+.072,z+.0955,M('itv','#c8281e',.6),0)
        o=.0945+z;cx(-.115,.115,.040,.120,o-.002,o+.004,pt,.003);cx(-.102,.102,.050,.110,o+.003,o+.0052,M('itl','#4fd8ff',.4,0,0,2.2),0);texto('CONNECT',.030,M('itk','#06344a',.5),(0,.080,o+.0056),.0006,0,(0,0,0))
        for s in(-1,1):
            for i in range(4):x=s*(.155+i*.036);cil_(x,.100,o,o+.016,.0105,CR())
            for i in range(8):x=s*(.150+i*.0165);cx(x-.006,x+.006,.050,.062,o-.001,o+.006,M('itz'+str(i%3),('#ff7a3c','#ffc83a','#ff5fc4')[i%3],.4,0,0,1.2),.002)
            for i in range(5):cx(s*.325,s*.325+s*.13,.045+i*.016,.053+i*.016,o-.001,o+.0015,pt,0) if s>0 else cx(-.455,-.325,.045+i*.016,.053+i*.016,o-.001,o+.0015,pt,0)
    mexe(t,rx(3,(0,0,z)))
def cil_(x,y,z0,z1,r,m,b=.002):return torno([(0,z0),(r,z0),(r,z1-b),(r-b,z1),(0,z1)],m,28,'z',(x,y,0))
# ---------- saxofone ----------
def saxofone():
    o=OU();o2=M('io2','#f0a52c',.28,.7,.4);pt=PT()
    tubo([(0,0,.585,.0135),(0,0,.45,.0175),(0,0,.30,.0225),(0,0,.16,.0275),(0,0,.060,.0315),(.010,0,-.010,.0335),(.060,0,-.040,.0365),(.112,0,-.008,.0395),(.128,0,.060,.0425),(.136,0,.130,.0480),(.146,0,.200,.0570),(.154,0,.240,.0650)],1,o)
    def sino():torno([(.060,0),(.068,.030),(.084,.062),(.108,.086),(.112,.088),(.108,.084),(.082,.056),(.064,.024),(.050,-.03),(0,-.05)],o,80,'z');torno([(.108,.082),(.1155,.0865),(.108,.0915)],o,80,'z')
    mexe(sino,Matrix.Translation((.153,0,.228))@ry(8))
    tubo([(0,0,.580,.0125),(0,0,.625,.0120),(-.004,0,.668,.0110),(-.050,0,.690,.0100),(-.098,0,.672,.0090),(-.118,0,.655,.0085)],1,o);tubo([(-.112,0,.660,.0125),(-.130,0,.645,.0125),(-.150,0,.630,.0110),(-.176,0,.612,.0050)],1,pt);torno([(.0155,0),(.020,.004),(.020,.022),(.0155,.026)],o2,40,'z',(0,0,.572));torno([(.032,0),(.0365,.004),(.0365,.012),(.032,.016)],o2,48,'z',(.002,0,.068))
    nc=NAC()
    for z,r,x in((.520,.0135,0),(.478,.0145,0),(.436,.0155,0),(.360,.0175,0),(.314,.0190,0),(.268,.0205,0),(.205,.0230,.004),(.140,.0250,.002)):
        R=.0155+(.585-z)*.031;torno([(0,R+.012),(r,R+.012),(r+.0015,R+.009),(r,R-.004)],o2,40,'y',(x,0,z));torno([(0,R+.0165),(r*.42,R+.0155),(r*.48,R+.012)],nc,28,'y',(x,0,z))
    for x,y,z0,z1 in((-.026,-.020,.20,.55),(.030,-.022,.11,.53),(-.034,.0,.10,.46)):fio((x,y,z0),(x,y,z1),.0026,o2);[bola(x,y,z,.0050,o2) for z in np.linspace(z0,z1,7)]
    for x,z,r in((.150,.085,.0230),(.158,.150,.0250)):
        def ch(r=r):torno([(0,.010),(r,.010),(r+.002,.006),(r,-.004)],o2,40,'y');torno([(0,.0125),(r*.3,.0120),(r*.34,.010)],o,24,'y')
        mexe(ch,Matrix.Translation((x-.022,-.040-(z-.085)*.10,z)))
    for x,z in((-.040,.345),(-.044,.318),(.040,.235),(.044,.208)):bola(x,-.018,z,.0125,o2,(.7,.45,1.1))
    fio((.022,0,.230),(.090,0,.225),.0045,o2)
def f_sax():
    pt=PT()
    for g in(-90,30,150):a=math.radians(g);tubo([(.03,.05,.19,.011),(.03+math.cos(a)*.11,.05+math.sin(a)*.11,.12,.011),(.03+math.cos(a)*.24,.05+math.sin(a)*.24,.012,.011)],1,pt);bola(.03+math.cos(a)*.24,.05+math.sin(a)*.24,.014,.017,pt)
    fio((.03,.05,.14),(.03,.07,.50),.011,pt);tubo([(.03,.06,.46,.009),(.02,.03,.475,.009),(-.030,.00,.48,.009),(-.036,-.040,.48,.009)],1,pt);tubo([(.03,.06,.46,.009),(.03,.03,.475,.009),(.045,.0,.48,.009),(.046,-.030,.48,.009)],1,pt);tubo([(.03,.05,.20,.010),(.06,-.01,.17,.010),(.07,-.065,.175,.010),(.07,-.08,.205,.010)],1,pt)
    mexe(saxofone,Matrix.Translation((-.03,-.030,.225))@rx(-7)@ry(5)@rz(-8))
# ---------- cajón, com o pandeiro encostado ----------
def f_cajon():
    a=madeira('ica','#b06a34','#c98446',(30,1.5),.4,.5);f=madeira('icf','#eec183','#f7d8a6',(34,1.8),.4,.6);w,d,h=.155,.155,.47
    cx(-w,w,-d,d,.018,h,a,.008,3);cx(-w+.004,w-.004,-d-.007,-d+.004,.024,h-.006,f,.003)
    for x in np.linspace(-w+.020,w-.020,4):
        for z in(.042,h-.024):disco(x,z,.0055,-d-.006,-d-.0095,CR(),.001,18)
    for z in np.linspace(.13,h-.11,4):
        for s in(-1,1):disco(s*(w-.018),z,.0055,-d-.006,-d-.0095,CR(),.001,18)
    marca(.120,(0,.255),-d-.006,-d-.0105,M('ijb','#a3421c',.5),M('ijz','#f2451f',.5));acol_(-w+.012,w-.012,-d+.012,d-.012,h-.004,h+.030,M('iju','#7a2f46',.9))
    for x in(-w+.025,w-.025):
        for y in(-d+.025,d-.025):cil_(x,y,0,.02,.016,PT())
    # segundo cajón, menor, de lado, com o furo à vista
    def b():
        cx(-.115,.115,-.115,.115,.014,.34,madeira('icb','#7d4320','#94552b',(30,1.5),.4,.5),.007,3);torno([(0,.1158),(.048,.1158)],M('ibf','#140a06',.9),48,'y',(0,0,.215));torno([(.048,.114),(.050,.1185),(.055,.1185),(.057,.114)],M('ibo','#5b2c12',.5),64,'y',(0,0,.215))
        for x in(-.09,.09):
            for y in(-.09,.09):cil_(x,y,0,.016,.013,PT())
    mexe(b,Matrix.Translation((.315,.03,0))@rz(-20));p('pandeiro',(-.215,-.20,.0),larg=.27,az=-14)
def acol_(x0,x1,y0,y1,z0,z1,m):return cx(x0,x1,y0,y1,z0,z1,m,min(.045,(z1-z0)*.45),6)
# ---------- bateria ----------
def tambor(r,h,m,T,aro=None,pele=None,eixo='z'):
    """casco, aros e pele; em pé, com a base em 0"""
    ar=aro or CR();pe=pele or M('ipe','#fff8ee',.45,0,.2)
    def f():
        torno([(r-.002,0),(r,.004),(r,h-.004),(r-.002,h)],m,80,'z');torno([(0,h+.002),(r-.004,h+.002)],pe,80,'z');torno([(0,-.001),(r-.004,-.001)],pe,80,'z')
        for z in(0,h):torno([(r-.004,z-.010),(r+.008,z-.010),(r+.010,z),(r+.008,z+.010),(r-.002,z+.011),(r-.004,z+.006)],ar,80,'z')
        for i in range(8):a=2*math.pi*(i+.5)/8;x,y=math.cos(a)*(r+.008),math.sin(a)*(r+.008);fio((x,y,.0),(x,y,h),.0028,CR());bola(x-math.cos(a)*.004,y-math.sin(a)*.004,h/2,.011,CR(),(.8,.8,1.7))
    mexe(f,T)
def prato(r,T,m=None):
    m=m or M('ipr','#f6c445',.24,.8,.3)
    def f():
        o=torno([(.006,.030),(.026,.028),(.040,.016),(r*.45,.008),(r,0),(r,-.0025),(r*.45,.0045),(.040,.012),(.006,.026)],m,96,'z');torno([(0,.050),(.008,.050),(.010,.030),(0,.030)],PT(),20,'z')
        for k in(.55,.68,.81,.93):torno([(r*k,.0066-.0125*(k-.45)*.55),(r*k+.0015,.0078-.0125*(k-.45)*.55),(r*k+.003,.0062-.0125*(k-.45)*.55)],M('ips','#d99a24',.3,.8),96,'z')
    mexe(f,T)
def f_bateria():
    v=M('iba','#d8301c',.18,0,1);pt=PT();cr=CR();T=Matrix.Translation;zb=.285
    mexe(lambda:tambor(.262,.34,v,Matrix.Identity(4),v,M('ipb','#fff3e0',.4,0,.3)),T((0,.06,zb))@Matrix.Rotation(math.pi/2,4,'X')@T((0,0,-.02)));marca(.25,(0,zb),-.262,-.268,M('ibg','#f2451f',.4,0,.4),M('ibz','#ffb52e',.35,.1,.4)) 
    for s in(-1,1):tubo([(s*.21,-.12,.12,.010),(s*.27,-.17,.06,.010),(s*.33,-.22,.012,.010)],1,cr);bola(s*.33,-.22,.013,.014,pt)
    for s in(-1,1):tambor(.128,.16,v,T((s*.155,-.02,.60))@Matrix.Rotation(math.radians(-22),4,'X').inverted()@Matrix.Rotation(math.radians(s*-8),4,'Y'));tubo([(s*.02,.06,.54,.011),(s*.03,.06,.62,.011),(s*.06,.05,.68,.010),(s*.10,.03,.69,.010)],1,cr)
    tambor(.180,.30,v,T((.43,-.02,.155)));[fio((.43+math.cos(a)*.192,-.02+math.sin(a)*.192,.01),(.43+math.cos(a)*.192,-.02+math.sin(a)*.192,.30),.006,cr) for a in(-2.3,-.6,1.2)]
    tambor(.155,.115,M('ica2','#dfe3ee',.2,.8,.4),T((-.42,.0,.455))@Matrix.Rotation(math.radians(8),4,'X'))
    def pe(x,y,h,r=.17):
        fio((x,y,.10),(x,y,h),.0085,cr)
        for g in(-90,30,150):a=math.radians(g);tubo([(x,y,.20,.008),(x+math.cos(a)*r*.5,y+math.sin(a)*r*.5,.12,.008),(x+math.cos(a)*r,y+math.sin(a)*r,.012,.008)],1,cr)
    pe(-.42,.02,.44,.15);pe(-.62,.06,.80,.15)
    for z,g in((.715,0),(.735,180)):prato(.150,T((-.62,.06,z+(.012 if g else 0)))@Matrix.Rotation(math.radians(g),4,'X')@Matrix.Rotation(math.radians(0),4,'Y'))
    fio((-.62,.06,.72),(-.62,.06,.86),.006,cr);pe(-.33,.28,1.02);prato(.205,T((-.33,.26,1.03))@Matrix.Rotation(math.radians(16),4,'X')@Matrix.Rotation(math.radians(6),4,'Y'));pe(.40,.30,.98);prato(.235,T((.40,.28,.99))@Matrix.Rotation(math.radians(17),4,'X')@Matrix.Rotation(math.radians(-7),4,'Y'))
    for s in(-1,1):
        def bq():tubo([(0,0,0,.007),(0,0,.14,.007),(0,0,.26,.006),(0,0,.33,.004)],1,M('ibq','#f0c284',.4,0,.5));bola(0,0,.345,.008,M('ibq','#f0c284',.4,0,.5),(1,1,1.5))
        mexe(bq,T((-.50+s*.03,-.10,.585))@rz(s*9-58)@rx(-83))
# ---------- piano de cauda ----------
def f_piano():
    pr=M('ipn','#1a141d',.10,0,1);ou=OU();cr=CREME();z0,z1=.50,.67
    # planta: teclas à esquerda, cauda à direita, lado reto atrás
    C=[(0,.0),(.14,0)]+[tuple(q) for q in np.array(suave([(.14,0),(.34,.035),(.50,.155),(.63,.290),(.82,.380),(1.02,.440),(1.13,.560),(1.13,.740),(1.03,.855),(.90,.88),(.5,.88),(.14,.88),(0,.5)],8))[8:72]]+[(.14,.88),(0,.88)]
    placa(C,z0,z1,pr,.008,3);D=cresce(C,-.022);placa(D,z1-.004,z1+.002,ou,0);placa(cresce(C,-.050),z1+.001,z1+.004,madeira('ipm','#c98646','#e0a45e',(3,24),.3,.6),0)
    for i in range(26):
        y=.10+i*.029;x1=max([x for x,yy in D if abs(yy-y)<.03] or [.3])-.03;fio((.17,y,z1+.014),(x1,y*.94+.045,z1+.014),.0013,M('ipc','#f4dca0',.25,.8))
    cx(.155,.175,.06,.84,z1+.002,z1+.016,pr,.003);placa([(.150,.05),(.34,.05),(.44,.84),(.150,.84)],z1+.0045,z1+.0075,ou,.002)
    # tampa aberta, presa no lado de trás
    def tampa():placa(cresce(C,.006),0,.016,pr,.005,3);placa(cresce(C,-.012),-.003,.001,M('ipx','#2b2030',.12,0,1),0)
    mexe(tampa,Matrix.Translation((0,.88,z1+.008))@Matrix.Rotation(math.radians(-38),4,'X')@Matrix.Translation((0,-.88,0)))
    fio((.56,.20,z1),(.60,.33,z1+.415),.008,pr)
    # teclado
    cx(-.135,.03,0,.88,z0,z0+.055,pr,.008);cx(-.135,.01,-.004,.050,z0+.03,z1-.010,pr,.012,4);cx(-.135,.01,.830,.884,z0+.03,z1-.010,pr,.012,4);n=29;k=.776/n;br=M('itb','#fffaf0',.22,0,.8)
    for i in range(n):y=.052+i*k;cx(-.128,-.004,y+.0008,y+k-.0008,z0+.050,z0+.080,br,.0025,2)
    for i in range(n-1):
        if i%7 in(0,1,3,4,5):y=.052+(i+1)*k;cx(-.082,-.004,y-k*.29,y+k*.29,z0+.076,z0+.094,PT(),.003,2)
    cx(-.006,.012,.05,.83,z0+.06,z1+.045,pr,.006);cx(-.0075,-.005,.05,.83,z0+.080,z0+.086,M('itv','#c8281e',.6),0)
    def pt_():cx(-.150,.150,-.006,.006,0,.155,pr,.006);cx(-.13,-.004,-.012,-.005,.012,.145,cr,.001);cx(.004,.13,-.012,-.005,.012,.145,cr,.001)
    mexe(pt_,Matrix.Translation((.085,.44,z1+.008))@rz(-90)@rx(-18))
    for x,y in((.03,.10),(.03,.79),(.96,.66)):torno([(0,0),(.020,0),(.024,.02),(.022,.10),(.030,.30),(.040,.44),(.044,z0),(0,z0)],pr,40,'z',(x,y,.03));torno([(0,0),(.022,0),(.026,.014),(.022,.030),(0,.030)],ou,32,'z',(x,y,0))
    for y in(.41,.44,.47):cx(.02,.07,y-.006,y+.006,.05,.06,ou,.003)
    cx(.055,.085,.39,.49,.045,z0,pr,.006)
    # banco
    def bn():acol_(-.10,.10,-.19,.19,.34,.40,M('ipb2','#8f1d2c',.55,0,.2));cx(-.095,.095,-.185,.185,.30,.35,pr,.006);[torno([(0,0),(.014,0),(.020,.28),(0,.30)],pr,28,'z',(x,y,0)) for x in(-.075,.075) for y in(-.16,.16)]
    mexe(bn,Matrix.Translation((-.36,.40,0)))
# ---------- harpa grande ----------
def f_harpa():
    ou=OU();ou2=M('iho','#f0a52c',.3,.6,.4);m=madeira('ihm','#c07a34','#dd9a4c',(26,2),.3,.8);T=1.16
    torno([(0,0),(.055,0),(.058,.03),(.044,.05),(.040,.08),(.030,.10),(.026,.30),(.023,.80),(.025,1.02),(.036,1.05),(.046,1.09),(.040,1.13),(.030,T),(.018,T+.03),(0,T+.035)],ou,64,'z',(-.33,0,.05))
    for i in range(8):
        a=2*math.pi*i/8;tubo([(-.33+math.cos(a)*.026,math.sin(a)*.026,.17,.004),(-.33+math.cos(a)*.0245,math.sin(a)*.0245,.45,.0035),(-.33+math.cos(a)*.023,math.sin(a)*.023,.75,.0035),(-.33+math.cos(a)*.0245,math.sin(a)*.0245,1.04,.0035)],1,ou2)
    # curva de cima e caixa de som
    N=[(-.33,0,1.13,.030),(-.24,0,1.20,.030),(-.13,0,1.10,.028),(-.02,0,.96,.027),(.09,0,.93,.027),(.19,0,1.00,.030),(.26,0,1.03,.036),(.30,0,.98,.034)];tubo(N,1,m)
    V=[];F_=[];K=18;n=24;A=np.array((.30,0,1.00));B=np.array((-.24,0,.11));d=(B-A)/np.linalg.norm(B-A);nn=np.array((d[2],0,-d[0]))
    for j in range(K+1):
        t=j/K;c=A+(B-A)*t;w=.038+.062*t;e=.030+.030*t
        for i in range(n):a=2*math.pi*i/n;q=c+np.array((0,1,0))*w*math.cos(a)+nn*e*(math.sin(a) if math.sin(a)>0 else .18*math.sin(a))*(-1);V.append(tuple(q))
    for j in range(K):
        for i in range(n):F_.append((j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i))
    F_+= [tuple(range(n)),tuple(K*n+i for i in range(n))];me=bpy.data.meshes.new('cs');me.from_pydata(V,[],F_);ob(acerta(me),m)
    cx(-.40,-.13,-.115,.115,.030,.105,m,.018,4);cx(-.415,-.115,-.125,.125,.020,.040,ou,.008)
    for x in(-.38,-.15):
        for y in(-.095,.095):bola(x,y,.018,.020,ou)
    def topo(x):
        P=[(a[0],a[2]) for a in N];
        for (x0,z0),(x1,z1) in zip(P,P[1:]):
            if x0<=x<=x1:return z0+(z1-z0)*(x-x0)/(x1-x0)
        return .95
    for i in range(24):
        t=.06+.86*i/23;c=A+(B-A)*t;x=c[0]+.0;zt=topo(min(.28,max(-.30,x)))-.012;r=.0024 if i>14 else .0018
        fio((x,0,c[2]+.012),(x,0,zt),r,M('ih'+str(1 if i%7==0 else 2 if i%7==3 else 0),('#fff2d8','#e2452b','#3a4a8a')[1 if i%7==0 else 2 if i%7==3 else 0],.35,.1,.3));bola(x,-.030,zt+.016,.0055,ou2)
# nome: (função, giro, escala, deslocamento no lugar). Até .88 m de altura e 1,1 m de largura: mais do que isso tampa a estante ou sai do quarto
MUS={'cajon':(f_cajon,-12,1.20,(-.02,0)),'violao':(f_violao,-14,.77,(.02,0)),'violino':(f_violino,-10,.86,(.10,0)),'teclado':(f_teclado,-14,1.0,(0,0)),'sax':(f_sax,-10,.98,(0,0)),'violoncelo':(f_violoncelo,-14,.66,(0,0)),'guitarra':(f_guitarra,-10,.67,(-.02,0)),'baixo':(f_baixo,-10,.60,(-.02,0)),'harpa':(f_harpa,-20,.78,(.02,0)),'bateria':(f_bateria,-8,.78,(.05,.02)),'piano':(f_piano,-4,.68,(-.22,-.20))}
LUG=(.70,-1.40,0)
def emalha():
    """curvas viram malha: o enquadramento da foto só conta malhas"""
    bpy.context.view_layer.update();dg=bpy.context.evaluated_depsgraph_get()
    for o in [o for o in bpy.data.objects if o.type in('CURVE','FONT')]:
        me=bpy.data.meshes.new_from_object(o.evaluated_get(dg));n=bpy.data.objects.new(o.name,me);n.matrix_world=o.matrix_world.copy();bpy.context.collection.objects.link(n);bpy.data.objects.remove(o)
