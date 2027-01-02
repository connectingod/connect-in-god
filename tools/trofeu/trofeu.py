# trofeu.py: troféu da Bíblia completa e o nicho da estante (Blender por código: pip install bpy). Uso: python3 trofeu.py trofeu|nicho [largura] [amostras]
import bpy,bmesh,math,sys,os
from mathutils import Vector,Matrix
AQ=os.path.dirname(os.path.abspath(__file__));RAIZ=os.path.abspath(AQ+'/../..');OUT=os.environ.get('SAIDA','/tmp/tf/')
lin=lambda h:[((c/12.92) if c<=.04045 else ((c+.055)/1.055)**2.4) for c in (int(h.lstrip('#')[i:i+2],16)/255 for i in(0,2,4))]
def limpa():
    bpy.ops.wm.read_factory_settings(use_empty=True);s=bpy.context.scene;s.render.engine='CYCLES';s.cycles.device='CPU';s.cycles.use_denoising=True
    try:s.cycles.denoiser='OPENIMAGEDENOISE'
    except Exception:pass
    s.render.film_transparent=True;s.view_settings.view_transform='Standard';s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGBA';s.cycles.max_bounces=8;return s
def M(n,cor,rug=.4,met=0,coat=0,emi=0,bump=0,esc=40,var=0):
    if n in bpy.data.materials:return bpy.data.materials[n]
    m=bpy.data.materials.new(n);m.use_nodes=True;N=m.node_tree;p=N.nodes['Principled BSDF'];c=(*lin(cor),1)
    for k,x in(('Base Color',c),('Roughness',rug),('Metallic',met),('Coat Weight',coat),('Coat Roughness',.08)):p.inputs[k].default_value=x
    if emi:p.inputs['Emission Color'].default_value=c;p.inputs['Emission Strength'].default_value=emi
    if bump:
        t=N.nodes.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=esc;t.inputs['Detail'].default_value=6;b=N.nodes.new('ShaderNodeBump');b.inputs['Strength'].default_value=bump;b.inputs['Distance'].default_value=.02;g=N.nodes.new('ShaderNodeTexCoord');N.links.new(g.outputs['Object'],t.inputs['Vector']);N.links.new(t.outputs['Fac'],b.inputs['Height']);N.links.new(b.outputs['Normal'],p.inputs['Normal'])
    return m
def obj(me,m,bev=0,seg=3,liso=True):
    bm=bmesh.new();bm.from_mesh(me);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(me);bm.free();o=bpy.data.objects.new(me.name,me);bpy.context.collection.objects.link(o);me.materials.append(m)
    if liso:
        for f in me.polygons:f.use_smooth=True
    if bev:b=o.modifiers.new('b','BEVEL');b.width=bev;b.segments=seg;b.limit_method='ANGLE';b.angle_limit=.6;b.harden_normals=True
    return o
def malha(V,F,m,**k):me=bpy.data.meshes.new('m');me.from_pydata(V,[],F);return obj(me,m,**k)
def curva(pr,k=10):
    """perfil suave (Catmull-Rom) por pontos (raio, altura); ponto com 3º valor 1 é canto vivo"""
    O=[];n=len(pr)
    for i in range(n-1):
        p1,p2=pr[i],pr[i+1];p0=p1 if len(p1)>2 or i==0 else pr[i-1];p3=p2 if len(p2)>2 or i==n-2 else pr[i+2]
        for j in range(k):
            t=j/k;O.append(tuple(.5*((2*p1[a])+(-p0[a]+p2[a])*t+(2*p0[a]-5*p1[a]+4*p2[a]-p3[a])*t*t+(-p0[a]+3*p1[a]-3*p2[a]+p3[a])*t**3) for a in(0,1)))
    return O+[tuple(pr[-1][:2])]
def torno(pr,m,n=192,f=None,bev=0):
    V=[];F=[];k=len(pr)
    for i in range(n):
        a=2*math.pi*i/n
        for r,z in pr:q=r*(f(a,z) if f else 1);V.append((q*math.sin(a),-q*math.cos(a),z))
    for i in range(n):
        for j in range(k-1):u=(i+1)%n;F.append((i*k+j,i*k+j+1,u*k+j+1,u*k+j))
    return malha(V,F,m,bev=bev)
def arred(w,h,r,k=10):
    P=[]
    for cx,cz,a0 in((w-r,h-r,0),(-w+r,h-r,90),(-w+r,-h+r,180),(w-r,-h+r,270)):
        for i in range(k+1):a=math.radians(a0+90*i/k);P.append((cx+r*math.cos(a),cz+r*math.sin(a)))
    return P
def prisma(P,y0,y1,m,bev=0,seg=3):
    n=len(P);return malha([(x,y0,z) for x,z in P]+[(x,y1,z) for x,z in P],[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)],m,bev=bev,seg=seg)
def caixa(x0,x1,y0,y1,z0,z1,m,bev=.01,seg=3):
    return malha([(x,y,z) for z in(z0,z1) for x,y in((x0,y0),(x1,y0),(x1,y1),(x0,y1))],[(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],m,bev=bev,seg=seg)
def tubo(P,m,fech=False):
    c=bpy.data.curves.new('t','CURVE');c.dimensions='3D';c.bevel_depth=1;c.bevel_resolution=8;c.resolution_u=20;s=c.splines.new('NURBS');s.points.add(len(P)-1)
    for i,p in enumerate(P):s.points[i].co=(*p[:3],1);s.points[i].radius=p[3]
    s.use_endpoint_u=not fech;s.use_cyclic_u=fech;s.order_u=4;c.use_fill_caps=True;o=bpy.data.objects.new('t',c);bpy.context.collection.objects.link(o);c.materials.append(m);return o
def esfera(c,r,m,k=(1,1,1)):
    bm=bmesh.new();bmesh.ops.create_uvsphere(bm,u_segments=32,v_segments=18,radius=r);me=bpy.data.meshes.new('e');bm.to_mesh(me);bm.free();o=obj(me,m);o.location=c;o.scale=k;return o
def luz(p,alvo,w,t,cor=(1,1,1),forma='DISK'):
    l=bpy.data.lights.new('l','AREA');l.energy=w;l.size=t;l.shape=forma;l.color=cor;o=bpy.data.objects.new('l',l);bpy.context.collection.objects.link(o);o.location=p;o.rotation_euler=(Vector(alvo)-Vector(p)).to_track_quat('-Z','Y').to_euler();return o
def estudio(s,forca=.55):
    """fundo de estúdio que só o metal vê: claro em cima, quente no horizonte e escuro embaixo, com duas caixas de luz"""
    w=bpy.data.worlds.new('w');s.world=w;w.use_nodes=True;N=w.node_tree;L=N.links;g=N.nodes.new('ShaderNodeTexCoord');sp=N.nodes.new('ShaderNodeSeparateXYZ');L.new(g.outputs['Generated'],sp.inputs[0]);r=N.nodes.new('ShaderNodeValToRGB');e=r.color_ramp;e.elements[0].position=.0;e.elements[0].color=(.05,.018,.01,1);e.elements[1].position=1;e.elements[1].color=(1,.93,.8,1)
    for p,c in((.38,(.16,.06,.03,1)),(.5,(.62,.34,.16,1)),(.62,(.20,.11,.07,1)),(.8,(.75,.6,.42,1))):x=e.elements.new(p);x.color=c
    mp=N.nodes.new('ShaderNodeMapRange');mp.inputs['From Min'].default_value=-1;L.new(sp.outputs['Z'],mp.inputs['Value']);L.new(mp.outputs['Result'],r.inputs['Fac']);b=N.nodes['Background'];L.new(r.outputs['Color'],b.inputs['Color']);b.inputs['Strength'].default_value=forca
def camera(s,alvo,dist,el,az,mm,w,h,nome,am):
    c=bpy.data.cameras.new('c');c.lens=mm;c.sensor_width=36;c.sensor_fit='HORIZONTAL';o=bpy.data.objects.new('c',c);bpy.context.collection.objects.link(o);A,E=math.radians(az),math.radians(el);d=Vector((math.sin(A)*math.cos(E),-math.cos(A)*math.cos(E),math.sin(E)));o.location=Vector(alvo)+d*dist;o.rotation_euler=(-d).to_track_quat('-Z','Y').to_euler();s.camera=o
    s.render.resolution_x,s.render.resolution_y=w,h;s.cycles.samples=am;s.render.filepath=OUT+nome+'.png';bpy.ops.render.render(write_still=True)
    from bpy_extras.object_utils import world_to_camera_view as wc
    return lambda p:(round(wc(s,o,Vector(p)).x*w,1),round((1-wc(s,o,Vector(p)).y)*h,1))

COPA=curva([(.10,.98),(.20,1.02),(.46,1.16),(.65,1.40),(.745,1.70),(.775,2.00),(.835,2.26),(.96,2.46)],14)
def rc(z):
    for (a,b),(c,d) in zip(COPA,COPA[1:]):
        if b<=z<=d:return a+(c-a)*(z-b)/(d-b)
    return COPA[-1][0]
def pc(phi,z,f=0):r=rc(z)+f;return Vector((r*math.sin(phi),-r*math.cos(phi),z))
def folha(phi,z,ang,t,m):
    """folha de louro encostada na copa, apontando para ang (0 = para cima)"""
    o=pc(phi,z,.012);n=(pc(phi,z,.1)-pc(phi,z)).normalized();e=.01;up=(pc(phi,z+e)-pc(phi,z-e)).normalized();lado=up.cross(n).normalized()*-1;u=up*math.cos(ang)+lado*math.sin(ang);v=u.cross(n).normalized();V=[];F=[];A=12;B=6
    for i in range(A+1):
        s=i/A;larg=.36*math.sin(math.pi*s**.8)**.9*(1-.15*s)
        for j in range(-B,B+1):
            q=j/B;V.append(o+u*(s*t)+v*(q*larg*t)+n*(t*(.16*(1-q*q)*math.sin(math.pi*s)+.07*abs(q)*math.sin(math.pi*s)+.10*s*s)))
    K=2*B+1
    for i in range(A):
        for j in range(2*B):F.append((i*K+j,i*K+j+1,(i+1)*K+j+1,(i+1)*K+j))
    o=malha([tuple(x) for x in V],F,m);k=o.modifiers.new('s','SOLIDIFY');k.thickness=.02;k.offset=-1;return o
def trofeu(w=1000,am=160):
    s=limpa();estudio(s,.85);o=M('ouro','#ffcb55',.12,1);f=M('fosco','#ffbb3a',.30,1,bump=.10,esc=90);es=M('esmalte','#5a1020',.16,0,1,bump=0);la=M('laranja','#ff5a3c',.2,0,1)
    # copa, com gomos na parte de baixo
    gom=lambda a,z:1+(.030*max(0,1-((z-1.18)/.30)**2)*(abs(math.cos(10*a))**.7*2-1) if .88<z<1.48 else 0)
    torno(COPA,o,320,gom);torno(curva([(.96,2.46),(.985,2.495),(.975,2.52),(.93,2.515),(.80,2.28),(.755,2.0),(.72,1.7),(.50,1.3),(0,1.16)],10),o)
    for z,t in((1.505,.022),(2.255,.018),(2.305,.010)):r=rc(z);tubo([(r*math.sin(a),-r*math.cos(a),z,t) for a in (2*math.pi*i/48 for i in range(48))],o,True)
    for i in range(56):a=2*math.pi*i/56;esfera(pc(a,2.365,.008),.021,o)
    # haste
    torno(curva([(.46,.50,1),(.45,.545),(.30,.60),(.165,.69),(.115,.76,1),(.15,.775),(.185,.82),(.15,.865),(.115,.88,1),(.10,.92),(.10,.98)],10),o)
    for i in range(18):a=2*math.pi*i/18;esfera((.18*math.sin(a),-.18*math.cos(a),.82),.026,f,(1,1,1.3))
    # base: duas molduras de ouro e mármore cor de vinho
    torno(curva([(0,.50,1),(.52,.50,1),(.555,.485),(.56,.455),(.53,.43,1),(.50,.43,1)],6),o);torno([(.505,.44),(.545,.10)],es);torno(curva([(.53,.12,1),(.58,.12,1),(.61,.10),(.615,.075,1),(.645,.065),(.66,.04),(.65,.0,1),(0,0,1)],6),o)
    # placa do número, curva como a base
    def placa(za,zb,a,r,m,esp=.02):
        V=[];F=[];n=40;rb=lambda z:.505+.04*(.44-z)/.34
        P=[(x,z) for x,z in arred(a,(zb-za)/2,.045,8)];zc=(za+zb)/2
        bm=bmesh.new();vs=[bm.verts.new((x,0,z)) for x,z in P];bm.faces.new(vs);bmesh.ops.triangulate(bm,faces=bm.faces);bmesh.ops.subdivide_edges(bm,edges=bm.edges,cuts=6,use_grid_fill=True);me=bpy.data.meshes.new('pl')
        for v in bm.verts:z=v.co.z+zc;R=rb(z)+r;t=v.co.x/R;v.co=(R*math.sin(t),-R*math.cos(t),z)
        bm.to_mesh(me);bm.free();ob=obj(me,m);k=ob.modifiers.new('s','SOLIDIFY');k.thickness=esp;k.offset=1;b=ob.modifiers.new('b','BEVEL');b.width=.008;b.segments=3;b.limit_method='ANGLE';return ob
    placa(.155,.405,.335,.004,o,.022);placa(.177,.383,.313,.024,M('placa','#ffd777',.42,1),.006)
    # alças
    for x in(-1,1):
        tubo([(x*.72,0,1.60,.045),(x*.86,0,1.50,.055),(x*1.10,0,1.56,.062),(x*1.27,0,1.84,.066),(x*1.20,0,2.20,.062),(x*.98,0,2.36,.055),(x*.84,0,2.26,.050),(x*.86,0,2.12,.042),(x*.97,0,2.12,.034),(x*.985,0,2.20,.028)],o)
        esfera((x*.975,0,2.19),.052,o);tubo([(x*.66,0,1.40,.05),(x*.84,0,1.36,.045),(x*.95,0,1.44,.034),(x*.90,0,1.53,.026)],o);esfera((x*.90,0,1.515),.040,o)
        esfera((x*1.245,0,1.80),.085,o,(1,1,.72))
    # louros dos dois lados da logo
    for x in(-1,1):
        for i in range(8):
            t=i/7;phi=x*(.30+.36*math.sin(math.pi*(.10+.72*t)));z=1.47+.70*t;ang=-x*(.9-1.55*t)
            folha(phi,z,-ang+.55,.155,f);folha(phi,z,-ang-.55,.155,f)
        tubo([(*pc(x*(.30+.36*math.sin(math.pi*(.10+.72*t))),1.45+.74*t,.012),.013) for t in(i/9 for i in range(10))],f)
    # logo do app: esmalte com aro de ouro
    im=bpy.data.materials.new('logo');im.use_nodes=True;N=im.node_tree;p=N.nodes['Principled BSDF'];tx=N.nodes.new('ShaderNodeTexImage');tx.image=bpy.data.images.load(OUT+'logo.png');tx.extension='EXTEND';N.links.new(tx.outputs['Color'],p.inputs['Base Color']);p.inputs['Roughness'].default_value=.5;p.inputs['Specular IOR Level'].default_value=.12;g=N.nodes.new('ShaderNodeGamma');g.inputs['Gamma'].default_value=1.32;N.links.new(tx.outputs['Color'],g.inputs['Color']);N.links.new(g.outputs['Color'],p.inputs['Base Color'])
    N.links.new(g.outputs['Color'],p.inputs['Emission Color']);p.inputs['Emission Strength'].default_value=.06
    L=.315;cz=1.845;prisma([(x,z+cz) for x,z in arred(L+.045,L+.045,.155,14)],-.70,-.885,o,.026,5)
    P=arred(L,L,.120,14);n=len(P);me=bpy.data.meshes.new('lg');me.from_pydata([(x,-.8875,z+cz) for x,z in P],[],[tuple(range(n))]);uv=me.uv_layers.new();
    for lp in me.loops:x,z=P[lp.vertex_index];uv.data[lp.index].uv=((x/L+1)/2,(z/L+1)/2)
    obj(me,im,liso=False)
    tubo([(x,-.887,z+cz,.016) for x,z in arred(L,L,.120,10)],o,True)
    # Bíblia de pé, ao lado
    antes=set(bpy.data.objects);co=M('couro','#6d0c1c',.42,0,.18,bump=.35,esc=55);pg=M('paginas','#f0bd55',.35,.75);B,H,E=.40,.60,.125
    caixa(-B+.02,B-.035,-E+.03,E-.03,.035,2*H-.035,pg,.006)
    for y in(-E,E-.032):prisma([(x,z+H) for x,z in arred(B,H,.05)],y+.032,y,co,.010)
    lo=[(-B+.055,-E),(-B-.01,-E+.02),(-B-.045,-E*.45),(-B-.055,0),(-B-.045,E*.45),(-B-.01,E-.02),(-B+.055,E),(-B+.055,E-.03),(-B+.0,0),(-B+.055,-E+.03)];n=len(lo);malha([(x,y,0) for x,y in lo]+[(x,y,2*H) for x,y in lo],[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)],co,bev=.008)
    for z in(.18,.42,.78,1.02):tubo([(-B+.03,-E-.004,z,.014),(-B-.03,-E*.75,z,.014),(-B-.058,0,z,.014),(-B-.03,E*.75,z,.014)],o)
    ou=M('ouro2','#ffc64d',.2,1)
    tubo([(x,-E-.002,z+H,.0065) for x,z in arred(B-.06,H-.06,.03)],ou,True);tubo([(x,-E-.002,z+H,.0035) for x,z in arred(B-.082,H-.082,.02)],ou,True)
    prisma([(-.036,.50),(.036,.50),(.036,.755),(.155,.755),(.155,.827),(.036,.827),(.036,1.0),(-.036,1.0),(-.036,.827),(-.155,.827),(-.155,.755),(-.036,.755)],-E+.01,-E-.022,ou,.008)
    for a,t in(('BÍBLIA',.118),('SAGRADA',.072)):
        c=bpy.data.curves.new('x','FONT');c.body=a;c.size=t;c.extrude=.006;c.bevel_depth=.0015;c.align_x='CENTER';c.align_y='CENTER';c.space_character=1.12;c.font=bpy.data.fonts.load(OUT+'serif.ttf');x=bpy.data.objects.new('x',c);bpy.context.collection.objects.link(x);c.materials.append(ou);x.rotation_euler=(math.pi/2,0,0);x.location=(0,-E-.004,.335 if t>.1 else .225)
    fi=M('fita','#ff5a3c',.55);tubo([(.16,-.02,2*H-.02,.016),(.17,-.05,2*H+.02,.016),(.175,-E-.02,2*H+.012,.016),(.18,-E-.02,2*H-.10,.016)],fi)
    e=bpy.data.objects.new('bib',None);bpy.context.collection.objects.link(e)
    for x in set(bpy.data.objects)-antes-{e}:x.parent=e
    e.scale=(1.12,1.12,1.12);e.location=(1.22,.20,0);e.rotation_euler=(math.radians(-5),0,math.radians(-20))
    # sombra na prateleira
    ch=malha([(-4,-3,0),(4,-3,0),(4,3,0),(-4,3,0)],[(0,1,2,3)],M('chao','#6b3a1c',.5),liso=False);ch.is_shadow_catcher=True
    luz((-2.2,-3.4,4.6),(0,0,1.2),330,1.7,(1,.95,.86));luz((3.4,-2.6,2.2),(.3,0,1.2),95,1.3,(1,.86,.70),'SQUARE');luz((.2,1.8,4.4),(.2,0,1.3),190,1.4,(1,.84,.62));luz((-3.6,-1.2,1.2),(0,0,1.4),60,1.0,(1,.78,.60),'SQUARE');luz((.2,-5,.9),(.2,0,1.0),40,2.4,(1,.9,.8));f1=luz((-2.5,-3.0,1.5),(0,0,1.7),80,1,(1,.93,.80),'RECTANGLE');f1.data.size=.35;f1.data.size_y=2.8;f2=luz((1.9,-3.4,2.2),(.1,0,1.9),45,1,(1,.9,.75),'RECTANGLE');f2.data.size=.22;f2.data.size_y=2.2
    h=int(w*.98);P=camera(s,(.20,0,1.255),9.2,7,0,104,w,h,'trofeu',am);print('MED',w,h,'placa',P((0,-.57,.28)),P((-.3,-.49,.28)),P((.3,-.49,.28)),P((0,-.57,.383)),P((0,-.57,.177)),'pe',P((0,-.66,0)),'logo',P((0,-.89,1.845)))
def nicho(w=1080,am=96):
    """fundo de madeira com a luz do alto e a tábua da prateleira; a tábua é a parte de baixo da imagem"""
    s=limpa();s.render.film_transparent=False;estudio(s,.10)
    def mad(n,a,b,e):
        m=bpy.data.materials.new(n);m.use_nodes=True;N=m.node_tree;L=N.links;p=N.nodes['Principled BSDF'];g=N.nodes.new('ShaderNodeTexCoord');mp=N.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=e;t=N.nodes.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=1.6;t.inputs['Detail'].default_value=8;t.inputs['Roughness'].default_value=.62;t.inputs['Distortion'].default_value=.5;r=N.nodes.new('ShaderNodeValToRGB');r.color_ramp.elements[0].color=(*lin(a),1);r.color_ramp.elements[1].color=(*lin(b),1);r.color_ramp.elements[0].position=.32;r.color_ramp.elements[1].position=.70
        L.new(g.outputs['Object'],mp.inputs[0]);L.new(mp.outputs[0],t.inputs['Vector']);L.new(t.outputs['Fac'],r.inputs['Fac']);L.new(r.outputs[0],p.inputs['Base Color']);p.inputs['Roughness'].default_value=.62;p.inputs['Specular IOR Level'].default_value=.25;return m
    fu=mad('fu','#240c14','#5a1c28',(9,9,.9));ta=mad('ta','#5b2c14','#a15c2c',(.8,9,9));o=M('ouro','#ffbe3c',.2,1)
    caixa(-4,4,1.0,1.1,-1,6,fu,.0)
    for i in range(-6,7):caixa(i*.62-.008,i*.62+.008,.985,1.01,-1,6,M('fr','#1c090d',.6),0) if i%1==0 else 0
    caixa(-4,4,-1.0,1.05,-.26,0,ta,.02);tubo([(-4,-1.004,-.03,.012),(0,-1.004,-.03,.012),(4,-1.004,-.03,.012)],o);tubo([(-4,-1.004,-.235,.012),(0,-1.004,-.235,.012),(4,-1.004,-.235,.012)],o)
    luz((0,-1.2,4.2),(0,.9,.9),300,.5,(1,.78,.48));luz((0,-5,3),(0,0,.6),62,3,(1,.84,.68));luz((0,-3.4,.6),(0,-1,-.12),34,2.6,(1,.9,.76))
    h=int(w*.96);P=camera(s,(0,0,1.10),9.2,7,0,92,w,h,'nicho',am);print('MED',w,h,'tabua',P((0,-1,0)),P((0,-1,-.26)),'pe',P((0,0,0)))
if __name__=='__main__':
    a=sys.argv[1:];globals()[a[0]](*[int(x) for x in a[1:]])

