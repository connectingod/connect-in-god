# quarto.py: o quarto do jogador. Uma câmera só; cada móvel sai recortado no lugar dele, com a própria sombra
# uso: python3 quarto.py <nome|tudo> [amostras] [largura]
from loja import *
from instr import MUS,LUG,emalha
import json
from bpy_extras.object_utils import world_to_camera_view as w2c
OQ='/home/claude/previa/ren/q/';AM=int(sys.argv[2]) if len(sys.argv)>2 else 40;W=int(sys.argv[3]) if len(sys.argv)>3 else 900;H=int(W*1.3)
D,HC,F0=5.5,2.35,1.63;X0,X1,Y0,Y1,ZT=-1.85,1.85,-2.6,1.35,2.78
TX=-.17 # centro da parte do meio (televisão e conquistas)
def camera(s):
    c=bpy.data.cameras.new('c');c.sensor_fit='HORIZONTAL';c.sensor_width=36;c.lens=36*F0;c.shift_y=-(.65-.221);c.clip_end=100
    o=bpy.data.objects.new('c',c);s.collection.objects.link(o);o.location=(0,-D,HC);o.rotation_euler=(math.pi/2,0,0);s.camera=o;s.render.resolution_x,s.render.resolution_y=W,H;s.cycles.samples=AM;return o
def px(s,x,y,z):
    bpy.context.view_layer.update();v=w2c(s,s.camera,Vector((x,y,z)));return [round(v.x*100,2),round((1-v.y)*100,2)]
def luzes(k=1):
    for p,e,t,c,a in(((-1.3,-2.6,2.55),62,1.5,(1,.93,.82),(0,.6,.9)),((1.5,-2.9,2.3),34,1.8,(.90,.90,1),(0,.6,.9)),((0,-4.2,1.2),26,2.4,(1,.88,.84),(0,0,1))):luz(p,e*k,t,c,a)
def tex(n,f,rug=.8,coat=0,bump=None):
    """material com nós: f(t, p) liga o que precisar"""
    m=bpy.data.materials.new(n);m.use_nodes=True;t=m.node_tree;p=t.nodes['Principled BSDF'];p.inputs['Roughness'].default_value=rug;p.inputs['Coat Weight'].default_value=coat;f(t,p);return m
def ruido(t,p,c1,c2,esc=3,det=6,bump=.05,a=.35,b=.65):
    g=t.nodes.new('ShaderNodeTexCoord');n=t.nodes.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=esc;n.inputs['Detail'].default_value=det;r=t.nodes.new('ShaderNodeValToRGB');r.color_ramp.elements[0].position=a;r.color_ramp.elements[1].position=b;r.color_ramp.elements[0].color=(*lin(c1),1);r.color_ramp.elements[1].color=(*lin(c2),1)
    t.links.new(g.outputs['Object'],n.inputs['Vector']);t.links.new(n.outputs['Fac'],r.inputs[0]);t.links.new(r.outputs[0],p.inputs['Base Color'])
    if bump:u=t.nodes.new('ShaderNodeBump');u.inputs['Strength'].default_value=bump*6;u.inputs['Distance'].default_value=.02;t.links.new(n.outputs['Fac'],u.inputs['Height']);t.links.new(u.outputs[0],p.inputs['Normal'])
def paredes(q):
    """fundo e laterais"""
    if q=='caiada':
        m=tex('pa',lambda t,p:ruido(t,p,'#d9c3a4','#efdfc4',1.3,8,.03),.9);b=M('rb','#b99a76',.8)
    elif q=='azul':m=M('pa','#3f8fb0',.8);b=M('rb','#fff3df',.6)
    elif q=='tijolo':
        def f(t,p):
            g=t.nodes.new('ShaderNodeTexCoord');mp=t.nodes.new('ShaderNodeMapping');mp.inputs['Rotation'].default_value=(math.pi/2,0,0);k=t.nodes.new('ShaderNodeTexBrick');k.inputs['Color1'].default_value=(*lin('#b4532f'),1);k.inputs['Color2'].default_value=(*lin('#8e3b22'),1);k.inputs['Mortar'].default_value=(*lin('#d8b893'),1);k.inputs['Scale'].default_value=1;k.inputs['Brick Width'].default_value=.30;k.inputs['Row Height'].default_value=.125;k.inputs['Mortar Size'].default_value=.010;k.inputs['Mortar Smooth'].default_value=.3
            t.links.new(g.outputs['Object'],mp.inputs[0]);t.links.new(mp.outputs[0],k.inputs['Vector']);t.links.new(k.outputs['Color'],p.inputs['Base Color']);u=t.nodes.new('ShaderNodeBump');u.invert=True;u.inputs['Strength'].default_value=.9;u.inputs['Distance'].default_value=.02;t.links.new(k.outputs['Fac'],u.inputs['Height']);t.links.new(u.outputs[0],p.inputs['Normal'])
        m=tex('pa',f,.85);b=M('rb','#5b2a17',.7)
    elif q=='ripas':m=M('pa','#3a2116',.7);b=M('rb','#2b170f',.6)
    elif q=='gamer':m=M('pa','#7c4fe0',.45);b=M('rb','#16092b',.4)
    cx(X0-.1,X1+.1,Y1,Y1+.12,0,ZT,m,0);cx(X0-.12,X0,Y0,Y1,0,ZT,m,0);cx(X1,X1+.12,Y0,Y1,0,ZT,m,0)
    cx(X0,X1,Y1-.035,Y1,0,.13,b,.01);cx(X0,X0+.03,Y0,Y1,0,.13,b,.01);cx(X1-.03,X1,Y0,Y1,0,.13,b,.01)
    if q=='azul':
        w=M('li','#2c6f8e',.7);cx(X0,X1,Y1-.012,Y1,.13,1.02,w,0);cx(X0,X1,Y1-.045,Y1,1.02,1.07,b,.012)
        for i in range(9):x=X0+.05+i*.415;cx(x,x+.33,Y1-.022,Y1,.22,.94,M('li2','#357d9d',.7),.01)
    if q=='ripas':
        c=[M(f'rp{i}',k,.5,0,.15) for i,k in enumerate(('#a9683a','#b87544','#9a5c31'))]
        for i in range(46):x=X0+.01+i*.0805;cx(x,x+.052,Y1-.045,Y1,.13,ZT,c[(i*7)%3],.008,2)
    if q=='gamer':
        v=[M(f'hx{i}',k,.38,0,.4) for i,k in enumerate(('#452781','#543098','#3c2273'))];R=.255
        for j in range(8):
            for i in range(10):
                x=X0+i*R*1.76+(R*.88 if j%2 else 0);z=.18+j*R*1.53;k=(i*5+j*3)%7
                P=[(x+a,min(ZT,max(.13,z+b))) for a,b in arred(HEX(R*.965),.03,3)];P=[(min(X1,max(X0,a)),b) for a,b in P];prisma(P,Y1,Y1-.02-.028*(k%3),v[k%3],.008,2)
    te=M('te','#b79f7e' if q=='caiada' else '#cdbca2' if q in('azul','tijolo') else '#1d0f2e' if q=='gamer' else '#8d6b4c',.9);o=cx(X0-.1,X1+.1,Y0,Y1+.1,ZT,ZT+.1,te,0);o.visible_shadow=False;o.visible_diffuse=True
    if q!='caiada':cx(X0,X1,Y1-.09,Y1,ZT-.09,ZT,te if q!='gamer' else b,.03,4)
def piso(q):
    if q=='cimento':cx(X0-.1,X1+.1,Y0,Y1+.1,-.1,0,tex('pi',lambda t,p:ruido(t,p,'#8f8378','#b3a697',2.2,10,.02),.75),0)
    elif q=='tabuas':
        c=[M(f'tb{i}',k,.42,0,.25) for i,k in enumerate(('#c07a42','#b06c37','#cb874d','#a5632f'))]
        for i in range(14):
            x=X0-.02+i*.27;y=Y0-((i*37)%10)*.13
            while y<Y1:y2=min(Y1+.02,y+1.35);cx(x+.003,x+.267,y+.003,y2-.003,-.08,0,c[(i*3+int((y+9)*7))%4],.006,2);y=y2
    elif q=='xadrez':
        a=M('xa','#f3e3c8',.25,0,.5);b=M('xb','#7a2f46',.25,0,.5);k=.37
        for i in range(10):
            for j in range(11):x=X0+i*k;y=Y1-(j+1)*k;cx(x+.003,x+k-.003,y+.003,y+k-.003,-.06,0,a if (i+j)%2 else b,.008,2)
    elif q=='luz':
        a=M('la1','#1f1238',.22,0,.7);l=M('ll','#ff6fd0',.4,0,0,2.6);l2=M('ll2','#58d8ff',.4,0,0,2.4);k=.74;cx(X0-.1,X1+.1,Y0,Y1+.1,-.1,-.05,M('lb','#120822',.6),0)
        for i in range(6):
            for j in range(7):x=X0-.37+i*k;y=Y1-(j+1)*k;cx(x+.022,x+k-.022,y+.022,y+k-.022,-.05,0,a,.02,3);
        for i in range(7):x=X0-.37+i*k;cx(x-.009,x+.009,Y0,Y1,-.04,-.012,l if i%2 else l2,0)
        for j in range(7):y=Y1-j*k;cx(X0,X1,y-.009,y+.009,-.04,-.012,l2 if j%2 else l,0)
# ---------- peças ----------
def gira(f,loc,az=0,esc=1):
    A=set(bpy.data.objects);f();g=math.radians(az);T=Matrix.Translation(loc)@Matrix.Rotation(g,4,'Z')@Matrix.Scale(esc,4)
    bpy.context.view_layer.update()
    for o in set(bpy.data.objects)-A:o.matrix_world=T@o.matrix_world
def esf(x,y,z,r,m,e=(1,1,1)):o=torno([(0,-r)]+[(r*math.cos(a),r*math.sin(a)) for a in np.linspace(-1.5,1.5,16)]+[(0,r)],m,40,'z');o.location=(x,y,z);o.scale=e;return o
def cil(x,y,z0,z1,r,m,b=.008):return torno([(0,z0),(r-b,z0),(r,z0+b),(r,z1-b),(r-b,z1),(0,z1)],m,48,'z',(x,y,0))
PRE=lambda:M('pre','#17131f',.35,0,.4);TELA=lambda:M('tel','#0b1430',.12,0,1,.0);MAD=lambda:M('mad','#a9602c',.5,0,.25);MA2=lambda:M('ma2','#7d421b',.55,0,.2);OU_=lambda:M('ouq','#ffc733',.22,.65,.5);BR=lambda:M('brq','#fff6ea',.35,0,.5);LAR=lambda:M('laq','#f2451f',.45,0,.3);ROX=lambda:M('roq','#5b2c86',.45,0,.3);CZ=lambda:M('czq','#3a3446',.4,.3,.3)
RK=.50 # altura do tampo
def rack(q):
    if q=='caixote':
        for x0,x1 in((TX-.68,TX+.02),(TX+.04,TX+.74)):
            for z in(.03,.17,.31):
                for i,(y0,y1) in enumerate(((.78,.80),(1.28,1.30))):cx(x0,x1,y0,y1,z,z+.125,MAD() if (int(z*10)+i)%2 else M('mad3','#b97a44',.6),.008)
                cx(x0,x0+.02,.80,1.28,z,z+.125,MA2(),.006);cx(x1-.02,x1,.80,1.28,z,z+.125,MA2(),.006)
            for x in(x0+.03,x1-.07):cx(x,x+.04,.765,.785,.0,.47,MA2(),.006)
            for i in range(4):y=.775+i*.135;cx(x0-.01,x1+.01,y,y+.125,RK-.035,RK,M('mad3','#b97a44',.6) if i%2 else MAD(),.008)
        return (TX-.72,TX+.78,.74,1.33,0,RK)
    a,b=TX-.84,TX+.90
    if q=='madeira':
        cx(a,b,.78,1.33,RK-.05,RK,MAD(),.012);cx(a+.03,b-.03,.82,1.33,.12,.16,MA2(),.008);cx(a+.03,a+.07,.80,1.33,.12,RK-.04,MA2(),.008);cx(b-.07,b-.03,.80,1.33,.12,RK-.04,MA2(),.008);cx(a+.05,b-.05,1.30,1.33,.12,RK-.04,M('fun','#4f2710',.7),0)
        for i in(0,1):
            x=a+.07+i*.56;cx(x+.01,x+.55,.795,1.25,.17,RK-.06,M('mad4','#bf7a42',.5,0,.25),.012);esf(x+.28,.785,.31,.026,OU_())
        for x in(a+.08,b-.08):
            for y in(.84,1.26):cil(x,y,0,.13,.028,MA2())
    elif q=='branco':
        cx(a,b,.78,1.33,RK-.045,RK,M('mad4','#c98a52',.45,0,.3),.014);cx(a+.02,b-.02,.80,1.33,.07,RK-.045,BR(),.02)
        for i in range(3):x=a+.04+i*.568;cx(x,x+.545,.782,.81,.10,RK-.075,BR(),.014);cx(x+.47,x+.50,.765,.79,.22,.34,M('mad4','#c98a52',.45),.008)
        cx(a+.10,b-.10,.86,1.28,0,.07,CZ(),.01)
    elif q=='led':
        cx(a-.02,b+.02,.76,1.33,RK-.05,RK,PRE(),.014);cx(a-.02,b+.02,.752,.765,RK-.036,RK-.016,OU_(),.004);cx(a+.02,b-.02,.82,1.33,.20,RK-.05,M('pr2','#241c33',.4,0,.4),.014)
        for i in range(2):x=a+.05+i*.86;cx(x,x+.82,.806,.83,.225,RK-.075,M('pr3','#2f2544',.32,0,.5),.01)
        cx(a+.03,b-.03,.84,.865,.180,.198,M('ledr','#ff5fc4',.4,0,0,9),0)
    return (a-.02,b+.02,.75,1.33,0,RK)
TVS={} # retângulo da imagem: x0,x1,z0,z1,y
def tv(q):
    P=PRE()
    if q=='tubo':
        x0,x1=TX-.60,TX+.18;y=.84;cx(x0,x1,y,1.18,RK+.035,RK+.66,M('tvm','#8a4b25',.45,0,.3),.05,5);cx(x0+.03,x1-.03,y-.018,y+.05,RK+.065,RK+.63,M('tvc','#e8d6b4',.45,0,.3),.03,4)
        a,b,c,d=x0+.07,x1-.22,RK+.11,RK+.585;prisma(arred([(a-.02,c-.02),(b+.02,c-.02),(b+.02,d+.02),(a-.02,d+.02)],.07,8),y,y-.03,P,.012,3);prisma(arred([(a,c),(b,c),(b,d),(a,d)],.06,8),y,y-.036,TELA(),.006,3)
        for z in(RK+.50,RK+.36):torno([(0,.02),(.038,.02),(.045,.0),(.045,-.03),(0,-.03)],P,40,'y',(x1-.115,y-.035,z));cx(x1-.119,x1-.111,y-.06,y-.052,z,z+.034,OU_(),.001)
        for i in range(4):cx(x1-.17,x1-.06,y-.026,y-.01,RK+.13+i*.035,RK+.145+i*.035,M('tvm','#8a4b25',.45),.003)
        for x in(x0+.1,x1-.1):cil(x,.95,RK,RK+.04,.03,P)
        xm=(x0+x1)/2;esf(xm,1.02,RK+.66,.05,P,(1.3,1,.6))
        for sx in(-1,1):tubo([(xm,1.02,RK+.67,.008),(xm+sx*.10,1.02,RK+.80,.007),(xm+sx*.24,1.02,RK+1.0,.006)],1,M('met','#cfcbd8',.25,.8));esf(xm+sx*.243,1.02,RK+1.005,.016,LAR())
        TVS[q]=(a,b,c,d,y-.036)
    elif q=='fina':
        x0,x1,z0,z1=TX-.56,TX+.30,RK+.10,RK+.62;y=1.0;cx(x0,x1,y,y+.05,z0,z1,P,.014,3);cx(x0+.1,x1-.1,y+.03,y+.11,z0+.06,z1-.12,P,.03);cx(x0+.022,x1-.022,y-.004,y+.01,z0+.035,z1-.022,TELA(),0);xm=(x0+x1)/2;cx(xm-.035,xm+.035,y+.03,y+.06,RK,z0+.05,P,.01);torno([(0,0),(.17,0),(.18,.008),(.16,.02),(0,.022)],P,64,'z',(xm,y+.04,RK));cx(xm-.02,xm+.02,y-.006,y,z0+.010,z0+.022,BR(),0)
        TVS[q]=(x0+.022,x1-.022,z0+.035,z1-.022,y-.004)
    elif q in('grande','telao'):
        w,z0,z1=(.66,.79,1.58) if q=='grande' else (.79,.76,1.70);y=1.25;cx(TX-w,TX+w,y,y+.05,z0,z1,P,.012,3);cx(TX-.3,TX+.3,y+.04,1.35,z0+.2,z1-.2,P,.01);e=.016 if q=='grande' else .010;cx(TX-w+e,TX+w-e,y-.004,y+.01,z0+e*1.6,z1-e,TELA(),0)
        if q=='grande':cx(TX-.05,TX+.05,y-.006,y,z0+.006,z0+.016,M('met','#cfcbd8',.25,.8),0)
        else:
            for a_,b_,c_,d_ in((TX-w+.03,TX+w-.03,z1-.04,z1-.02),(TX-w+.03,TX+w-.03,z0+.02,z0+.04),(TX-w+.02,TX-w+.04,z0+.03,z1-.03),(TX+w-.04,TX+w-.02,z0+.03,z1-.03)):cx(a_,b_,y+.055,y+.066,c_,d_,M('ledt','#39c8ff',.4,0,0,16),0)
        TVS[q]=(TX-w+e,TX+w-e,z0+e*1.6,z1-e,y-.004)
    elif q=='curva':
        w,z0,z1=.84,.77,1.69;n=40;fy=lambda u:1.255-.20*(abs(u)**2)
        def fol(m,du,za,zb,dy):
            V=[];F_=[]
            for i in range(n+1):
                u=-1+2*i/n;x=TX+u*(w-du);V+=[(x,fy(u)-dy,za),(x,fy(u)-dy,zb)]
            for i in range(n):F_.append((2*i,2*i+2,2*i+3,2*i+1))
            me=bpy.data.meshes.new('cv');me.from_pydata(V,[],F_);return ob(me,m)
        o=fol(P,0,z0,z1,0);sd=o.modifiers.new('s','SOLIDIFY');sd.thickness=.05;sd.offset=-1
        fol(TELA(),.014,z0+.03,z1-.014,.004);fol(OU_(),0,z0-.022,z0,.002).modifiers.new('s','SOLIDIFY').thickness=.05
        cx(TX-.3,TX+.3,1.28,1.35,1.0,1.5,P,.01);TVS[q]=(TX-w+.03,TX+w-.03,z0+.03,z1-.014,1.245)
CXV=TX+.50
def pad(x,y,z,m,az=0,esc=1):
    def f():
        P=arred([(-.10,.035),(.10,.035),(.135,-.055),(.085,-.07),(.045,-.02),(-.045,-.02),(-.085,-.07),(-.135,-.055)],.02,4);n=len(P);V=[(a,b,0) for a,b in P]+[(a,b,.035) for a,b in P];me=bpy.data.meshes.new('pd');me.from_pydata(V,[],[tuple(range(n))[::-1],tuple(range(n,2*n))]+[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)]);ob(acerta(me),m,.010)
        for a,b,c in((-.045,-.005,PRE()),(.045,-.005,PRE())):cil(a,b,.035,.055,.016,c,.003)
        for a,b,c in((.085,.022,LAR()),(.105,.005,OU_()),(-.088,.012,BR())):cil(a,b,.035,.042,.010,c,.002)
    gira(f,(x,y,z),az,esc)
def vg(q):
    x=CXV;z=RK
    if q=='antigo':
        cz=M('vga','#cdbb9a',.5,0,.2);cx(x-.21,x+.21,.86,1.16,z,z+.085,cz,.016);cx(x-.21,x+.21,.852,.868,z+.016,z+.05,M('vgb','#6b2f1e',.5),.004);cx(x-.12,x+.05,.96,1.05,z+.08,z+.20,M('vgc','#4a4453',.5),.01);cx(x-.10,x+.03,.952,.962,z+.115,z+.18,LAR(),.004);cil(x+.12,.93,z+.085,z+.10,.022,LAR());cil(x+.17,.93,z+.085,z+.10,.016,M('vgc','#4a4453',.5))
        def c():cx(-.11,.11,-.045,.045,0,.03,cz,.008);cx(-.095,.095,-.03,.03,.03,.033,M('vgc','#4a4453',.5),.002);cil(.045,-.005,.033,.042,.013,LAR(),.002);cil(.075,.008,.033,.042,.013,LAR(),.002);cx(-.075,-.035,-.006,.006,.033,.042,PRE(),.001);cx(-.061,-.049,-.02,.02,.033,.042,PRE(),.001)
        gira(c,(x-.03,.79,z),14);tubo([(x+.02,.83,z+.015,.006),(x+.10,.85,z+.01,.006),(x+.16,.82,z+.01,.006),(x+.15,.87,z+.03,.006)],1,PRE())
    elif q=='compacto':
        a=M('vgd','#1d8f8a',.35,0,.5);cx(x-.17,x+.17,.90,1.16,z,z+.11,a,.045,5);cx(x-.10,x+.10,.893,.91,z+.04,z+.055,PRE(),.004);torno([(0,.0),(.05,.0),(.055,.006),(0,.01)],OU_(),48,'z',(x,1.03,z+.108));pad(x-.02,.80,z,M('vge','#f2451f',.4,0,.4),12,.95)
    elif q=='cubo':
        a=M('vgf','#26202f',.3,0,.6);cx(x-.145,x+.145,.90,1.19,z+.02,z+.31,a,.05,6);cx(x-.11,x+.11,.93,1.16,z,z+.03,PRE(),.01);torno([(.072,.0),(.078,.008),(.092,.008),(.098,.0)],M('ledv','#ff7a3c',.4,0,0,7),64,'y',(x,.902,z+.175));pad(x-.03,.80,z,BR(),12,1)
    elif q=='torre':
        x=TX+.66;a=M('vgf','#1b1626',.3,0,.6);cx(x-.135,x+.135,.82,1.26,z,z+.60,a,.02,4);cx(x-.115,x+.115,.812,.83,z+.03,z+.57,M('vgg','#0c0814',.15,0,1),.01)
        for i,c in enumerate(('#ff5fc4','#8f6bff','#39c8ff')):
            zz=z+.125+i*.175;torno([(.064,.0),(.067,.006),(.078,.006),(.081,.0)],M(f'fan{i}',c,.4,0,0,8),64,'y',(x,.808,zz));
            for k in range(6):g=k*math.pi/3;prisma([(x+math.cos(g+u)*r,zz+math.sin(g+u)*r) for u,r in((-.15,.012),(.42,.058),(.75,.056),(.35,.012))],.812,.806,CZ(),0)
        pad(x-.32,.80,z,ROX(),12,1)
EX0,EX1=.84,1.76
ES={}
def est(q):
    y0,y1=1.02,1.33;c1,c2=EX0+.25,EX1-.25
    if q=='tabua':
        cx(EX0,EX1,1.04,1.33,.94,.985,MAD(),.01)
        for x in(EX0+.14,EX1-.14):cx(x-.02,x+.02,1.30,1.34,.70,.95,MA2(),.006);prisma([(x-.018,.94),(x+.018,.94),(x+.018,.915),(x-.018,.915)],1.33,1.08,MA2(),.004)
        for x in(EX0+.14,EX1-.14):tubo([(x,1.10,.93,.014),(x,1.2,.84,.014),(x,1.32,.73,.014)],1,MA2())
        ES[q]=[(c1,.985),(c2,.985)];return
    N={'madeira':2,'ferro':3,'vitrine':3}[q];h={'madeira':.55,'ferro':.48,'vitrine':.475}[q];b0=.08
    if q=='madeira':
        for x in(EX0,EX1-.035):cx(x,x+.035,y0,y1,0,b0+N*h+.04,MAD(),.008)
        cx(EX0,EX1,1.31,1.335,0,b0+N*h+.02,M('fun','#4f2710',.7),0)
        for i in range(N+1):cx(EX0+.01,EX1-.01,y0+.005,y1,b0+i*h-.035,b0+i*h,MA2() if i<N else MAD(),.008)
        cx(EX0+.02,EX1-.02,y0+.02,y1,0,.045,MA2(),.006)
    elif q=='ferro':
        f=M('fer','#2b2833',.4,.7,.2)
        for x in(EX0+.02,EX1-.02):
            for y in(y0+.03,y1-.03):cil(x,y,0,b0+N*h+.05,.017,f,.004)
        for i in range(N+1):cx(EX0-.01,EX1+.01,y0,y1,b0+i*h-.04,b0+i*h,M('mad4','#c98a52',.45,0,.3),.01)
        tubo([(EX0+.02,y1-.01,b0+.02,.009),(EX1-.02,y1-.01,b0+N*h-.05,.009)],1,f)
    elif q=='vitrine':
        p=M('vip','#2a1a44',.3,0,.6);l=M('ledb','#ffd98a',.4,0,0,9)
        for x in(EX0,EX1-.03):cx(x,x+.03,y0,y1,0,b0+N*h+.05,p,.008)
        cx(EX0,EX1,1.31,1.335,0,b0+N*h+.02,M('vif','#4d2f7a',.5),0);cx(EX0-.015,EX1+.015,y0-.01,y1,b0+N*h,b0+N*h+.06,p,.012);cx(EX0-.015,EX1+.015,y0-.012,y0-.004,b0+N*h+.02,b0+N*h+.035,OU_(),.002);cx(EX0,EX1,y0,y1,0,.05,p,.008)
        for i in range(N):cx(EX0+.02,EX1-.02,y0+.01,y1,b0+i*h-.025,b0+i*h,p,.006);cx(EX0+.06,EX1-.06,1.285,1.30,b0+i*h+h-.05,b0+i*h+h-.035,l,0)
        for i in range(N):
            li=bpy.data.lights.new('v','AREA');li.energy=3.2;li.size=.6;li.shape='RECTANGLE';li.size_y=.1;li.color=(1,.82,.5);o=bpy.data.objects.new('v',li);bpy.context.collection.objects.link(o);o.location=((EX0+EX1)/2,1.12,b0+i*h+h-.06)
    ES[q]=[(c,b0+i*h) for i in range(N-1,-1,-1) for c in(c1,c2)]
CAD=(-1.17,-.20,0)
def cad(q):
    if q=='banquinho':
        def f():
            cil(0,0,.47,.53,.20,MAD(),.016)
            for g in(45,135,225,315):a=math.radians(g);tubo([(math.cos(a)*.12,math.sin(a)*.12,.48,.026),(math.cos(a)*.17,math.sin(a)*.17,.24,.024),(math.cos(a)*.21,math.sin(a)*.21,.0,.022)],1,MA2())
            for z in(.18,):
                for g in(0,90,180,270):a=math.radians(g+45);b=math.radians(g+135);tubo([(math.cos(a)*.18,math.sin(a)*.18,z,.014),(0.5*(math.cos(a)+math.cos(b))*.18,.5*(math.sin(a)+math.sin(b))*.18,z,.014),(math.cos(b)*.18,math.sin(b)*.18,z,.014)],1,MA2())
        gira(f,CAD,20,1.12)
    elif q=='pufe':
        def f():
            a=M('puf','#1d7f8a',.85);n=72;V=[];Q=[];K=26
            for j in range(K+1):
                t=j/K;z=.56*t;r=.40*math.sin(math.pi*min(1,.16+.84*t**.82))**.62*(1-.30*t)+.02
                for i in range(n):g=2*math.pi*i/n;rr=r*(1-.045*abs(math.cos(3*g))**8);V.append((rr*math.cos(g),rr*math.sin(g)+.07*t*t,z-.03*math.cos(3*g)*t*(1-t)))
            for j in range(K):
                for i in range(n):Q.append((j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i))
            Q.append(tuple(range(n))[::-1]);Q.append(tuple(K*n+i for i in range(n)));me=bpy.data.meshes.new('pf');me.from_pydata(V,[],Q);ob(acerta(me),a);cil(0,.07,.545,.585,.055,LAR(),.012)
        gira(f,CAD,10,.98)
    elif q=='escritorio':
        def f():
            pe=CZ();rod(pe);cil(0,0,.12,.44,.03,M('met','#cfcbd8',.25,.8));te=M('ofc','#2f6fb0',.8);acol(-.25,.25,-.24,.24,.45,.55,te);acol2(-.23,.23,.62,1.10,.20,.27,te);tubo([(0,.12,.45,.022),(0,.30,.50,.022),(0,.30,.80,.022)],1,pe)
        gira(f,CAD,38)
    elif q=='gamer':
        def f():
            pe=PRE();a=M('gma','#1b1622',.5,0,.25);b=M('gmb','#f2451f',.45,0,.35);rod(pe,LAR());cil(0,0,.12,.42,.032,M('met','#cfcbd8',.25,.8));acol(-.19,.19,-.27,.22,.44,.55,a)
            for sx in(-1,1):acol(sx*.25-.055,sx*.25+.055,-.26,.20,.46,.60,b)
            # encosto com as abas
            L_=[(-.20,.56),(.20,.56),(.25,.80),(.27,1.05),(.20,1.24),(.17,1.42),(-.17,1.42),(-.20,1.24),(-.27,1.05),(-.25,.80)];o=prisma(arred(L_,.05,5),.33,.22,a,.035,5);incl(o)
            for sx in(-1,1):
                o=prisma(arred([(sx*.16,.58),(sx*.235,.58),(sx*.285,.82),(sx*.315,1.06),(sx*.235,1.24),(sx*.19,1.20),(sx*.215,1.03),(sx*.185,.80)],.02,4),.32,.165,b,.022,4);incl(o)
            o=prisma(arred([(-.12,1.20),(.12,1.20),(.12,1.36),(-.12,1.36)],.04,5),.22,.15,b,.03,4);incl(o);o=prisma(arred([(-.13,.62),(.13,.62),(.13,.78),(-.13,.78)],.04,5),.22,.14,b,.03,4);incl(o)
            o=prisma([(x*.055,z*.055+1.28) for x,z in((0,1),(.30,.30),(1,.30),(.42,-.15),(.62,-.9),(0,-.42),(-.62,-.9),(-.42,-.15),(-1,.30),(-.30,.30))],.155,.135,OU_(),.004,2);incl(o)
            for sx in(-1,1):tubo([(sx*.30,.10,.46,.022),(sx*.36,.08,.55,.022),(sx*.36,.06,.70,.022)],1,pe);acol(sx*.36-.045,sx*.36+.045,-.16,.14,.70,.745,pe)
        gira(f,CAD,38)
    elif q=='trono':p('trono',CAD,alt=1.42,az=30)
def incl(o):
    o.matrix_world=Matrix.Translation((0,.24,.52))@Matrix.Rotation(math.radians(-9),4,'X')@Matrix.Translation((0,-.24,-.52))@o.matrix_world
def rod(m,c=None):
    for i in range(5):
        a=math.radians(90+i*72);x,y=math.cos(a),math.sin(a);tubo([(0,0,.13,.034),(x*.15,y*.15,.115,.03),(x*.30,y*.30,.085,.022)],1,m);o=torno([(0,-.022),(.036,-.022),(.042,-.012),(.042,.012),(.036,.022),(0,.022)],c or m,32,'z');o.rotation_euler=(math.pi/2,0,a);o.location=(x*.30,y*.30,.042)
    cil(0,0,.09,.16,.055,m)
def acol(x0,x1,y0,y1,z0,z1,m):o=cx(x0,x1,y0,y1,z0,z1,m,min(.045,(z1-z0)*.45),6);return o
def acol2(x0,x1,z0,z1,y0,y1,m):return prisma(arred([(x0,z0),(x1,z0),(x1,z1),(x0,z1)],.09,7),y1,y0,m,.03,5)
def tap(q):
    C_=(.06,-1.30,0)
    if q=='simples':
        k=[M('tr1','#c9a878',.95),M('tr2','#b08b5a',.95)]
        for i in range(8,0,-1):
            r=i/8;o=torno([(0,0),(.98*r,0),(1.0*r,.012),(.98*r,.024),(0,.024)],k[i%2],120,'z');o.location=(C_[0],C_[1],.0005*(9-i)*6);o.scale=(.92,.52,1)
    elif q=='tecido':
        def f():
            A=M('ta','#b8321f',.85);B=M('tb','#ffc83a',.85);Cc=M('tc','#1d6f7a',.85);D_=M('td','#fff0da',.85)
            for (w,h,z,m) in((1.0,.64,.0,A),(.93,.57,.012,B),(.88,.52,.024,A),(.60,.30,.036,Cc),(.54,.24,.048,D_)):cx(-w,w,-h,h,z,z+.02,m,.008)
            for i in(-1,0,1):
                P=[(i*.33+x*.12,z*.17) for x,z in((0,1),(1,0),(0,-1),(-1,0))];V=[(x,y,.069) for x,y in P]+[(x,y,.083) for x,y in P];me=bpy.data.meshes.new('l');me.from_pydata(V,[],[(4,5,6,7)[::-1],(0,1,2,3)]+[(k,(k+1)%4,(k+1)%4+4,k+4) for k in range(4)]);ob(acerta(me),A)
            for sx in(-1,1):
                for k in range(17):y=-.60+k*.075;cx(sx*1.0,sx*1.10,y-.012,y+.012,.0,.012,D_,.002)
        gira(f,C_,0,1.0)
    elif q=='redondo':
        for i,c in enumerate(('#5b2c86','#ff7a3c','#ffc83a','#fff0da','#1d8f8a')):r=1-i*.19;o=torno([(0,0),(r-.03,0),(r,.015),(r-.03,.03),(0,.03)],M(f'rd{i}',c,.9),140,'z');o.location=(C_[0],C_[1],i*.006);o.scale=(.95,.60,1)
    elif q=='controle':
        d='M13 11H35C42 11 45.500 17 46.500 25C47.300 31.500 46.500 38.500 42 38.500C37.500 38.500 36 31 31.500 31H16.500C12 31 10.500 38.500 6 38.500C1.500 38.500 .700 31.500 1.500 25C2.500 17 6 11 13 11Z'
        def f():
            glifo([d],M('ct0','#16092b',.8),.0455,(0,0),-.0,.008,.004);glifo([d],M('ct1','#8f6bff',.85),.0425,(0,.0),-.014,.008,.004);glifo([d],M('ct2','#3a1f6b',.85),.0395,(0,.0),-.028,.008,.004)
            for x,z,r,c in((-.50,.10,.15,'#16092b'),(.34,.19,.062,'#ffc83a'),(.50,.06,.062,'#ff5fc4'),(.66,.19,.062,'#39c8ff'),(.50,.32,.062,'#4bd98a')):
                if r>.1:prisma([(x-.05,z-.15),(x+.05,z-.15),(x+.05,z-.05),(x+.15,z-.05),(x+.15,z+.05),(x+.05,z+.05),(x+.05,z+.15),(x-.05,z+.15),(x-.05,z+.05),(x-.15,z+.05),(x-.15,z-.05),(x-.05,z-.05)],-.03,-.05,M('ct3','#fff0da',.85),.004)
                else:torno([(0,.03),(r,.03),(r,.05),(0,.05)],M('c'+c,c,.85),48,'y',(x,0,z))
        A=set(bpy.data.objects);f();bpy.context.view_layer.update();T=Matrix.Translation((C_[0],C_[1]-.02,0))@Matrix.Scale(.64,4,(0,1,0))@Matrix.Rotation(-math.pi/2,4,'X')
        for o in set(bpy.data.objects)-A:o.matrix_world=T@o.matrix_world
WZ=2.03;WX=[TX-.49,TX,TX+.49]
def luzq(q):
    if q=='lampada':
        y=.55;cil(TX,y,ZT-.03,ZT,.06,PRE());tubo([(TX,y,ZT,.008),(TX,y,2.66,.008),(TX,y,2.60,.008)],1,PRE());torno([(0,0),(.028,0),(.034,.02),(.034,.07),(.02,.09),(0,.09)],OU_(),32,'z',(TX,y,2.53));torno([(0,-.16),(.045,-.15),(.07,-.11),(.072,-.075),(.05,-.03),(.03,0),(0,0)],M('bul','#ffdf9a',.3,0,.5,5),40,'z',(TX,y,2.53))
    elif q=='fita':
        a=M('ld1','#ff4fbe',.4,0,0,14);b=M('ld2','#7a5bff',.4,0,0,14);y=Y1-.02;cx(X0,0,y-.02,y,ZT-.125,ZT-.10,a,0);cx(0,X1,y-.02,y,ZT-.125,ZT-.10,b,0)
        for sx,m in((-1,a),(1,b)):x=sx*(X1-.012);cx(min(x,x-sx*.022),max(x,x-sx*.022),Y0,Y1,ZT-.125,ZT-.10,m,0);cx(min(x,x-sx*.022),max(x,x-sx*.022),Y1-.03,Y1-.005,.13,ZT-.1,m,0)
    elif q=='hex':
        C_=[(WX[0],WZ,'#ff7a3c'),(WX[1],WZ,'#ff4fbe'),(WX[2],WZ,'#8f5bff'),(WX[0]+.245,WZ+.43,'#ff5f7e'),(WX[1]+.245,WZ+.43,'#b04fff')]
        for i,(x,z,c) in enumerate(C_):prisma(arred(HEX(.262),.03,4) and [(x+a,z+b) for a,b in arred(HEX(.268),.03,4)],Y1,Y1-.035,BR(),.006,2);prisma([(x+a,z+b) for a,b in arred(HEX(.250),.03,4)],Y1,Y1-.040,M(f'hh{i}',c,.5,0,0,.95),0)
    elif q=='neon':
        a=M('ne1','#ff4fbe',.4,0,0,12);b=M('ne2','#3fd6ff',.4,0,0,12);y=Y1-.05;cz,e=2.52,.0152
        for d,m in(('M13 13H35C41 13 44 18 45 25C46 31 45 37 41.500 37C37.500 37 36 30 31.500 30H16.500C12 30 10.500 37 6.500 37C3 37 2 31 3 25C4 18 7 13 13 13Z',a),('M12 21.500H20',b),('M16 17.500V25.500',b)):
            P=[];
            for sg in parse_path(d):
                for i in range(1 if type(sg).__name__ in('Line','Close') else 10):P.append(sg.point(i/(1 if type(sg).__name__ in('Line','Close') else 10)))
            P.append(parse_path(d)[-1].end);c=bpy.data.curves.new('n','CURVE');c.dimensions='3D';c.bevel_depth=.0125;c.bevel_resolution=5;s=c.splines.new('POLY');s.points.add(len(P)-1)
            for i,q_ in enumerate(P):s.points[i].co=(TX+(q_.real-24)*e,y,cz-(q_.imag-25)*e,1)
            o=bpy.data.objects.new('n',c);bpy.context.collection.objects.link(o);c.materials.append(m);c.use_fill_caps=True
        for x,z in((31,23),(35.5,19)):torno([(.030,0),(.0425,.0125),(.055,0),(.0425,-.0125),(.030,0)],b,40,'y',(TX+(x-24)*e,y,cz-(z-25)*e))
def mus(q):f,g,e,(dx,dy)=MUS[q];gira(f,(LUG[0]+dx,LUG[1]+dy,0),g,e)
def janela():
    x0,x1,z0,z1=.84,1.74,1.74,2.52;m=BR()
    for a,b,c,d in((x0,x1,z1-.05,z1),(x0,x1,z0,z0+.05),(x0,x0+.05,z0,z1),(x1-.05,x1,z0,z1)):cx(a,b,Y1-.06,Y1,c,d,m,.012)
    xm=(x0+x1)/2;cx(xm-.016,xm+.016,Y1-.045,Y1-.01,z0+.04,z1-.04,m,.006);cx(x0-.05,x1+.05,Y1-.14,Y1,z0-.045,z0,m,.014)
    tubo([(x0-.06,Y1-.10,z1+.06,.013),(xm,Y1-.10,z1+.06,.013),(x1+.06,Y1-.10,z1+.06,.013)],1,OU_())
    for sx,a in((1,x0-.05),(-1,x1+.05)):
        V=[];Q=[];n,k=30,24
        for j in range(k+1):
            t=j/k;z=z1+.05-(z1-z0+.10)*t;w=.25-.10*math.sin(math.pi*min(1,t*1.1))
            for i in range(n+1):u=i/n;V.append((a+sx*w*u,Y1-.10+.022*math.sin(u*math.pi*7),z))
        for j in range(k):
            for i in range(n):q=j*(n+1)+i;Q.append((q,q+1,q+n+2,q+n+1))
        me=bpy.data.meshes.new('co');me.from_pydata(V,[],Q);ob(me,LAR()).modifiers.new('s','SOLIDIFY').thickness=.008
    return (x0+.05,x1-.05,z0+.05,z1-.05,Y1)
def catcher(cx3=None,extra=None):
    A=set(bpy.data.objects);n=M('cat','#9a8f8a',.9);cx(X0-.1,X1+.1,Y1,Y1+.12,0,ZT,n,0);cx(X0-.12,X0,Y0,Y1,0,ZT,n,0);cx(X1,X1+.12,Y0,Y1,0,ZT,n,0);cx(X0-.1,X1+.1,Y0,Y1+.1,-.1,0,n,0)
    if cx3:cx(*cx3,n,0)
    for o in set(bpy.data.objects)-A:o.is_shadow_catcher=True
def grava(s,n,fundo=False):
    s.render.filepath=OQ+n+'.png';s.render.film_transparent=not fundo;bpy.ops.render.render(write_still=True)
def sala(q,pi,n):
    s=limpa();s.world.node_tree.nodes['Background'].inputs[1].default_value=.42;camera(s);paredes(q);piso(pi);luzes();grava(s,n,True);return s
def item(n,f,cx3=None):
    s=limpa();s.world.node_tree.nodes['Background'].inputs[1].default_value=.42;camera(s);f();borda(s,n);catcher(cx3);luzes();grava(s,n);return s
def borda(s,n):
    bpy.context.view_layer.update();x=[];y=[]
    dg=bpy.context.evaluated_depsgraph_get()
    for o in s.objects:
        if o.type in('MESH','CURVE'):
            for c in o.evaluated_get(dg).bound_box:v=w2c(s,s.camera,o.matrix_world@Vector(c));x.append(v.x);y.append(v.y)
    m=.07;s.render.use_border=True;s.render.use_crop_to_border=False;s.render.border_min_x=max(0,min(x)-m);s.render.border_max_x=min(1,max(x)+m);s.render.border_min_y=max(0,min(y)-m);s.render.border_max_y=min(1,max(y)+.03)
def mini(n):
    """a peça sozinha, para o cartão da loja"""
    s=limpa();PECAS[n][0]();q=n.split('-')[0]
    if q=='mus':emalha()
    az,el={'mus':(-MUS[n[4:]][1] if q=='mus' else 0,13),'tv':(0,5),'vg':(18,20),'est':(20,10),'rack':(22,14),'cad':(6,13),'tap':(0,34),'luz':(0,4)}[q];foto(s,'mi',(420,420),az=az,el=el,am=40);import shutil;shutil.move(OUT+'mi.png',OQ+'mi-'+n+'.png')
    if q=='tv':a,b,c,d,y=TVS[n[3:]];bpy.context.view_layer.update();MI[n]=[[round(v.x,4),round(1-v.y,4)] for v in(w2c(s,s.camera,Vector((x,y,z))) for x,z in((a,d),(b,d),(b,c),(a,c)))];json.dump(MI,open(OQ+'telas.json','w'))
MI={}
def brilho(n,f):
    """só a luz do próprio objeto numa sala cinza, para somar por cima do fundo"""
    s=limpa();s.world.node_tree.nodes['Background'].inputs[1].default_value=0;camera(s);f();g=M('cat2','#8c8690',.75);A=set(bpy.data.objects);cx(X0-.1,X1+.1,Y1,Y1+.12,0,ZT,g,0);cx(X0-.12,X0,Y0,Y1,0,ZT,g,0);cx(X1,X1+.12,Y0,Y1,0,ZT,g,0);cx(X0-.1,X1+.1,Y0,Y1+.1,-.1,0,g,0);cx(X0-.1,X1+.1,Y0,Y1+.1,ZT,ZT+.1,g,0);grava(s,n,True)
PECAS={**{'rack-'+k:(lambda k=k:rack(k),None) for k in('caixote','madeira','branco','led')},
 **{'tv-'+k:(lambda k=k:tv(k),(TX-.72,TX+.78,.78,1.33,0,RK)) for k in('tubo','fina','grande','telao','curva')},
 **{'vg-'+k:(lambda k=k:vg(k),(TX-.72,TX+.84,.78,1.33,0,RK)) for k in('antigo','compacto','cubo','torre')},
 **{'est-'+k:(lambda k=k:est(k),None) for k in('tabua','madeira','ferro','vitrine')},
 **{'cad-'+k:(lambda k=k:cad(k),None) for k in('banquinho','pufe','escritorio','gamer','trono')},
 **{'tap-'+k:(lambda k=k:tap(k),None) for k in('simples','tecido','redondo','controle')},
 **{'luz-'+k:(lambda k=k:luzq(k),None) for k in('lampada','fita','hex','neon')},**{'mus-'+k:(lambda k=k:mus(k),None) for k in MUS},'janela':(janela,None)}
BRI={'bri-fita':lambda:luzq('fita'),'bri-hex':lambda:luzq('hex'),'bri-neon':lambda:luzq('neon'),'bri-rack':lambda:rack('led'),'bri-telao':lambda:tv('telao')}
SALAS={**{'par-'+k:(k,'cimento') for k in('caiada','azul','tijolo','ripas','gamer')},**{'pis-'+k:('caiada',k) for k in('cimento','tabuas','xadrez','luz')}}
def medidas():
    s=limpa();camera(s);R={}
    for k in('tubo','fina','grande','telao','curva'):tv(k);a,b,c,d,y=TVS[k];R['tv-'+k]=px(s,a,y,d)+px(s,b,y,c)
    for k in('tabua','madeira','ferro','vitrine'):est(k);R['est-'+k]=[px(s,x,1.16,z) for x,z in ES[k]]
    a,b,c,d,y=janela();R['janela']=px(s,a,y,d)+px(s,b,y,c);R['parede']=[px(s,x,Y1-.05,WZ) for x in WX];R['poster']=px(s,-1.66,Y1,2.50)+px(s,-.98,Y1,1.50);R['avatar']=px(s,-.18,-1.54,0);R['bicho']=px(s,.72,-1.25,0);R['bicho2']=px(s,-.93,-1.66,0);R['mus']=px(s,LUG[0],LUG[1]-.05,0);R['chao']=[px(s,X0,Y1,0),px(s,X1,Y1,0)]
    for p_ in((X0,Y1),(X1,Y1)):pass
    json.dump(R,open(OQ+'medidas.json','w'),indent=0);print(R)
if __name__=='__main__':
    import time
    L=sys.argv[1].split(',')
    for n in(list(SALAS)+list(PECAS)+list(BRI)+['med'] if L==['tudo'] else ['mi-'+k for k in PECAS if k!='janela'] if L==['minis'] else L):
        t=time.time()
        if n=='med':medidas()
        elif n.startswith('mi-'):mini(n[3:])
        elif n in SALAS:sala(*SALAS[n],n)
        elif n in BRI:brilho(n,BRI[n])
        else:
            o=PECAS[n];item(n,*o)
        print(n,round(time.time()-t,1),'s',flush=True)
