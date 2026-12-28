# ícones em 3D: moeda, moedas, gema, gemas, baú fechado e aberto
import sys,math,random;sys.path.insert(0,'/tmp/ar/esc')
import ver,bpy,bmesh
from mathutils import Vector,Matrix
SO=sys.argv[1].split(',') if len(sys.argv)>1 else None
def M(nome,cor,rug,met=0,coat=0,emi=0,ior=.5,trans=0):
    m=bpy.data.materials.new(nome);m.use_nodes=True;p=m.node_tree.nodes['Principled BSDF'];c=(*ver.lin(cor),1)
    for k,x in(('Base Color',c),('Roughness',rug),('Metallic',met),('Coat Weight',coat),('Specular IOR Level',ior)):p.inputs[k].default_value=x
    if emi:p.inputs['Emission Color'].default_value=c;p.inputs['Emission Strength'].default_value=emi
    return m
def ob(me,m,pai=None,liso=True,bev=0):
    o=bpy.data.objects.new(me.name,me);bpy.context.collection.objects.link(o);me.materials.append(m);o.parent=pai
    if liso:
        for f in me.polygons:f.use_smooth=True
    if bev:
        b=o.modifiers.new('b','BEVEL');b.width=bev;b.segments=4;b.limit_method='ANGLE';b.angle_limit=.6;b.harden_normals=True
    return o
def prisma(pts,z0,z1,nome='p'):
    me=bpy.data.meshes.new(nome);n=len(pts);V=[(x,y,z0) for x,y in pts]+[(x,y,z1) for x,y in pts];F=[tuple(range(n-1,-1,-1)),tuple(range(n,2*n))]+[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)];me.from_pydata(V,[],F);me.update();return me
circ=lambda r,n=96:[(r*math.cos(2*math.pi*i/n),r*math.sin(2*math.pi*i/n)) for i in range(n)]
estr=lambda R,r,n=5:[((R if i%2==0 else r)*math.sin(math.pi*i/n),(R if i%2==0 else r)*math.cos(math.pi*i/n)) for i in range(2*n)]
def cenario(rec=1.0):
    s=ver.cena();s.view_settings.view_transform='Khronos PBR Neutral';s.view_settings.look='None';s.view_settings.exposure=.05;return s
def moeda(mat,mat2,loc=(0,0,0),rot=(0,0,0),esc=1):
    e=bpy.data.objects.new('m',None);bpy.context.collection.objects.link(e);e.location=loc;e.rotation_euler=rot;e.scale=(esc,)*3
    ob(prisma(circ(.40),-.050,.050),mat2,e,bev=.02)
    # aro
    me=bpy.data.meshes.new('aro');n=96;V=[];F=[]
    pr=[(.40,-.062),(.47,-.062),(.485,-.045),(.485,.045),(.47,.062),(.40,.062),(.385,.045),(.385,-.045)]
    for i in range(n):
        a=2*math.pi*i/n
        for r,z in pr:V.append((r*math.cos(a),r*math.sin(a),z))
    k=len(pr)
    for i in range(n):
        for j in range(k):F.append((i*k+j,((i+1)%n)*k+j,((i+1)%n)*k+(j+1)%k,i*k+(j+1)%k))
    me.from_pydata(V,[],F);ob(me,mat,e,bev=.008)
    ob(prisma(estr(.26,.118),-.078,.078),mat,e,bev=.022);return e
def gema(mat,loc=(0,0,0),rot=(0,0,0),esc=1,lados=8):
    me=bpy.data.meshes.new('g');n=lados;V=[];F=[]
    for r,z,o in((.24,.24,0),(.42,.07,.5)):V+=[(r*math.cos(2*math.pi*(i+o)/n),r*math.sin(2*math.pi*(i+o)/n),z) for i in range(n)]
    V.append((0,0,-.46));F.append(tuple(range(n)))
    for i in range(n):j=(i+1)%n;F+=[(i,n+i,j),(j,n+i,n+j),(n+i,2*n,n+j)]
    me.from_pydata(V,[],F);bm=bmesh.new();bm.from_mesh(me);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(me)
    o=ob(me,mat,None,liso=False,bev=.012);o.location=loc;o.rotation_euler=rot;o.scale=(esc,)*3;return o
def gemat(nome,a,b,c):
    m=bpy.data.materials.new(nome);m.use_nodes=True;t=m.node_tree;p=t.nodes['Principled BSDF'];g=t.nodes.new('ShaderNodeNewGeometry');sp=t.nodes.new('ShaderNodeSeparateXYZ');t.links.new(g.outputs['True Normal'],sp.inputs[0])
    ma=t.nodes.new('ShaderNodeMath');ma.operation='MULTIPLY_ADD';ma.inputs[1].default_value=.42;ma.inputs[2].default_value=.42;t.links.new(sp.outputs[2],ma.inputs[0]);mb=t.nodes.new('ShaderNodeMath');mb.operation='MULTIPLY_ADD';mb.inputs[1].default_value=-.30;t.links.new(sp.outputs[0],mb.inputs[0]);t.links.new(ma.outputs[0],mb.inputs[2])
    r=t.nodes.new('ShaderNodeValToRGB');r.color_ramp.elements[0].color=(*ver.lin(a),1);r.color_ramp.elements[1].color=(*ver.lin(c),1);e=r.color_ramp.elements.new(.5);e.color=(*ver.lin(b),1);t.links.new(mb.outputs[0],r.inputs[0]);t.links.new(r.outputs[0],p.inputs['Base Color']);t.links.new(r.outputs[0],p.inputs['Emission Color']);p.inputs['Emission Strength'].default_value=.30;p.inputs['Roughness'].default_value=.10;p.inputs['Coat Weight'].default_value=1;p.inputs['Coat Roughness'].default_value=.02;return m
def mats():
    return dict(o1=M('o1','#ffce3a',.24,.45,.4),o2=M('o2','#f5a81a',.36,.35),mad=M('mad','#9a5524',.55),mad2=M('mad2','#7a3f18',.6),fer=M('fer','#ffc93c',.28,.45,.3),esc=M('esc','#3a1c0a',.8),gz=gemat('gz','#5a1fd0','#9a5cff','#f0dcff'))
def cx(x0,x1,y0,y1,z0,z1,m,pai=None,b=.02):
    me=prisma([(x0,y0),(x1,y0),(x1,y1),(x0,y1)],z0,z1,'cx');return ob(me,m,pai,bev=b)
def bau(T,aberto):
    # frente em -y; largura x, altura z
    for i in range(3):cx(-.60,.60,-.40,-.34,.06+.165*i,.06+.165*i+.155,T['mad'],b=.016)
    for i in range(3):cx(-.60,-.54,-.38,.38,.06+.165*i,.06+.165*i+.155,T['mad'],b=.016);cx(.54,.60,-.38,.38,.06+.165*i,.06+.165*i+.155,T['mad'],b=.016)
    cx(-.60,.60,.34,.40,.06,.555,T['mad']);cx(-.56,.56,-.36,.36,.03,.10,T['mad2'])
    if not aberto:cx(-.55,.55,-.35,.35,.10,.54,T['esc'],b=0)
    for x in(-.60,-.02+.0,.60):
        pass
    for x in(-.40,.40):cx(x-.055,x+.055,-.425,-.33,.02,.57,T['fer'],b=.014)
    for sx in(-1,1):
        for sy in(-1,1):cx(sx*.615-.055,sx*.615+.055,sy*.40-.055,sy*.40+.055,.0,.575,T['fer'],b=.016)
    cx(-.62,.62,-.425,-.35,.0,.075,T['fer'],b=.014)
    # tampa
    e=bpy.data.objects.new('t',None);bpy.context.collection.objects.link(e);e.location=(0,.40,.575);n=9;R=.42
    def arco(r0,r1,x0,x1,m,n=9,b=.012,folga=.012):
        for i in range(n):
            a0=math.pi*i/n+folga;a1=math.pi*(i+1)/n-folga;K=5;pt=[(r1*math.cos(a0+(a1-a0)*k/K),r1*math.sin(a0+(a1-a0)*k/K)*.86) for k in range(K+1)]+[(r0*math.cos(a1-(a1-a0)*k/K),r0*math.sin(a1-(a1-a0)*k/K)*.86) for k in range(K+1)]
            me=bpy.data.meshes.new('a');q=len(pt);V=[(x0,-.40+y,z) for y,z in pt]+[(x1,-.40+y,z) for y,z in pt];F=[tuple(range(q-1,-1,-1)),tuple(range(q,2*q))]+[(j,(j+1)%q,(j+1)%q+q,j+q) for j in range(q)];me.from_pydata(V,[],F);bm=bmesh.new();bm.from_mesh(me);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(me);ob(me,m,e,bev=b)
    arco(R-.055,R,-.60,.60,T['mad'],7,.014,.018);arco(R-.09,R-.05,-.58,.58,T['mad2'],7,0,-.002)
    for x in(-.40,.40):arco(R-.02,R+.032,x-.055,x+.055,T['fer'],14,.006,-.004)
    for x in(-.60,.60):arco(R-.05,R+.026,x-.05,x+.05,T['fer'],14,.006,-.004);arco(0.0,R-.04,x-.022,x+.022,T['mad'],7,0,-.002)
    cx(-.64,.64,-.845,-.775,-.012,.060,T['fer'],e,.014)
    # fecho
    cx(-.10,.10,-.475,-.40,.40,.60,T['fer'],b=.03);k=ob(prisma(circ(.030,32),0,.02),T['esc']);k.location=(0,-.476,.515);k.rotation_euler=(math.pi/2,0,0);cx(-.012,.012,-.482,-.47,.445,.51,T['esc'],b=0)
    if aberto:
        e.rotation_euler=(math.radians(-104),0,0);random.seed(4)
        for i in range(46):
            x=random.uniform(-.44,.44);y=random.uniform(-.24,.22);h=.43+.17*(1-(x/.5)**2)*(1-(y/.4)**2)+random.uniform(-.02,.03);moeda(T['o1'],T['o2'],(x,y,h),(random.uniform(-.6,.6)+.25,random.uniform(-.6,.6),random.uniform(0,6)),.30)
        for x,y,z,a in((-.24,-.16,.67,.5),(.22,-.12,.70,-.4),(.02,.03,.75,.1)):gema(T['gz'],(x,y,z),(.35,a,.3),.36)
        l=bpy.data.lights.new('b','POINT');l.energy=9;l.color=(1,.80,.35);l.shadow_soft_size=.2;o=bpy.data.objects.new('b',l);o.location=(0,.05,1.0);bpy.context.collection.objects.link(o)
def faz(n,al,az,el,dist,W=320,H=320):
    if SO and n not in SO:return
    s=cenario();T=mats()
    if n=='moeda':moeda(T['o1'],T['o2'],(0,0,.0),(math.pi/2,0,.30),1)
    if n=='moedas':
        for i in range(4):moeda(T['o1'],T['o2'],(-.30+.02*(i%2),.10,.062+.126*i),(0,0,i*1.3),1)
        for i in range(2):moeda(T['o1'],T['o2'],(.46,.22-.03*i,.062+.126*i),(0,0,i*2.1),1)
        moeda(T['o1'],T['o2'],(.22,-.36,.47),(math.pi/2-.22,0,-.10),1)
    if n=='gema':gema(T['gz'],(0,0,0),(.10,0,.2),1.1)
    if n=='gemas':gema(T['gz'],(-.34,.05,.40),(.12,-.26,.2),.86);gema(T['gz'],(.38,.08,.36),(.12,.28,.5),.80);gema(T['gz'],(.02,-.34,.34),(.14,0,.1),.74)
    if n=='bau':bau(T,False)
    if n=='bauab':bau(T,True)
    ver.foto(s,f'/tmp/ar/gr/ico_{n}.png',al,az,el,dist,W,H,48)
faz('moeda',(0,0,0),0,0,3.1);faz('moedas',(.02,.36,0),-6,20,4.1);faz('gema',(0,-.08,0),0,14,2.9);faz('gemas',(.02,.24,0),0,14,3.6);faz('bau',(0,.44,0),-20,17,4.4);faz('bauab',(0,.66,-.05),-20,20,5.6,320,360)
