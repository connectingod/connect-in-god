# trof.py: medalhas, troféu, emblemas de conquista, pódio e prateleira (Blender por código)
import sys,math,os;from pecas import *
from svgpathtools import parse_path
import bmesh
OURO=('#ffc733','#f08a12');PRATA=('#dfe6f2','#8d9ab5');BRONZE=('#f0a060','#a04f22')
def lin(h):
    h=h.lstrip('#');return [((c/12.92) if c<=.04045 else ((c+.055)/1.055)**2.4) for c in (int(h[i:i+2],16)/255 for i in(0,2,4))]
def M(n,cor,rug=.4,met=0,coat=0,emi=0,ior=.5):
    if n in bpy.data.materials:return bpy.data.materials[n]
    m=bpy.data.materials.new(n);m.use_nodes=True;p=m.node_tree.nodes['Principled BSDF'];c=(*lin(cor),1)
    for k,x in(('Base Color',c),('Roughness',rug),('Metallic',met),('Coat Weight',coat),('Specular IOR Level',ior)):p.inputs[k].default_value=x
    if emi:p.inputs['Emission Color'].default_value=c;p.inputs['Emission Strength'].default_value=emi
    return m
def ob(me,m,bev=0,liso=True,seg=3,ang=.6):
    o=bpy.data.objects.new(me.name,me);bpy.context.collection.objects.link(o);me.materials.append(m)
    if liso:
        for f in me.polygons:f.use_smooth=True
    if bev:
        b=o.modifiers.new('b','BEVEL');b.width=bev;b.segments=seg;b.limit_method='ANGLE';b.angle_limit=ang;b.harden_normals=True
    return o
def acerta(me):bm=bmesh.new();bm.from_mesh(me);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(me);me.update();return me
def torno(pr,m,n=96,eixo='y',o=(0,0,0),bev=0,fecha=False):
    """perfil (raio, altura). eixo y: virado para a frente (-y); z: em pé"""
    V=[];F=[];k=len(pr)
    for i in range(n):
        a=2*math.pi*i/n
        for r,h in pr:V.append((o[0]+r*math.cos(a),o[1]-h,o[2]+r*math.sin(a)) if eixo=='y' else (o[0]+r*math.cos(a),o[1]+r*math.sin(a),o[2]+h))
    for i in range(n):
        for j in range(k if fecha else k-1):F.append((i*k+j,i*k+(j+1)%k,((i+1)%n)*k+(j+1)%k,((i+1)%n)*k+j))
    me=bpy.data.meshes.new('t');me.from_pydata(V,[],F);return ob(acerta(me),m,bev)
def prisma(pts,y0,y1,m,bev=0,seg=3):
    """polígono no plano x,z, da profundidade y0 (atrás) a y1 (frente, valor menor)"""
    n=len(pts);V=[(x,y0,z) for x,z in pts]+[(x,y1,z) for x,z in pts];me=bpy.data.meshes.new('p');me.from_pydata(V,[],[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)]);return ob(acerta(me),m,bev,seg=seg)
def cx(x0,x1,y0,y1,z0,z1,m,b=.02,seg=3):
    V=[(x,y,z) for z in(z0,z1) for x,y in((x0,y0),(x1,y0),(x1,y1),(x0,y1))];me=bpy.data.meshes.new('c');me.from_pydata(V,[],[(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]);return ob(me,m,b,seg=seg)
def tubo(P,r,m,n=14):
    c=bpy.data.curves.new('t','CURVE');c.dimensions='3D';c.bevel_depth=1;c.bevel_resolution=5;c.resolution_u=12;s=c.splines.new('NURBS');s.points.add(len(P)-1)
    for i,p in enumerate(P):s.points[i].co=(*p[:3],1);s.points[i].radius=p[3] if len(p)>3 else r
    s.use_endpoint_u=True;s.order_u=4;o=bpy.data.objects.new('t',c);bpy.context.collection.objects.link(o);c.materials.append(m);c.use_fill_caps=True;return o
def glifo(ds,m,esc,cen=(0,0),y=0,h=.05,bev=.012,vb=48):
    """desenho em SVG (viewBox 48) em relevo; cada caminho é uma lista de contornos (o de dentro vira furo)"""
    for d in ds:
        c=bpy.data.curves.new('g','CURVE');c.dimensions='2D';c.fill_mode='BOTH';c.extrude=h;c.bevel_depth=bev;c.bevel_resolution=3
        for sub in parse_path(d).continuous_subpaths():
            P=[]
            for sg in sub:
                k=1 if type(sg).__name__ in('Line','Close') else (48 if type(sg).__name__=='Arc' else 14)
                for i in range(k):P.append(sg.point(i/k))
            Q=[P[0]]
            for p in P[1:]:
                if abs(p-Q[-1])>.02:Q.append(p)
            if abs(Q[0]-Q[-1])<.02:Q.pop()
            s=c.splines.new('POLY');s.points.add(len(Q)-1);s.use_cyclic_u=True
            for i,p in enumerate(Q):s.points[i].co=((p.real-vb/2)*esc,-(p.imag-vb/2)*esc,0,1)
        o=bpy.data.objects.new('g',c);bpy.context.collection.objects.link(o);c.materials.append(m);o.rotation_euler=(math.pi/2,0,0);o.location=(cen[0],y,cen[1])
def texto(t,tam,m,loc,h=.03,bev=.008,rot=(math.pi/2,0,0),fonte='outfit800'):
    c=bpy.data.curves.new('x','FONT');c.body=t;c.size=tam;c.extrude=h;c.bevel_depth=bev;c.bevel_resolution=3;c.align_x='CENTER';c.align_y='CENTER';c.font=bpy.data.fonts.load(f'/home/claude/previa/ren/{fonte}.ttf');o=bpy.data.objects.new('x',c);bpy.context.collection.objects.link(o);c.materials.append(m);o.location=loc;o.rotation_euler=rot;return o
estr=lambda R,r,n=5,cx=0,cz=0:[(cx+(R if i%2==0 else r)*math.sin(math.pi*i/n),cz+(R if i%2==0 else r)*math.cos(math.pi*i/n)) for i in range(2*n)]
def metal(n,p):
    if n in PEDRA:return M(n+'1',p[0],.08,.12,1,.10,1),M(n+'2',p[1],.10,.1,1,.05,1)
    return M(n+'1',p[0],.20,.72,.5),M(n+'2',p[1],.34,.6,.2)
MET={'ouro':OURO,'prata':PRATA,'bronze':BRONZE}
PEDRA={'esmeralda':('#14c878','#06804a'),'diamante':('#b4eeff','#3fa8f0')} # conquistas acima do ouro: moldura de pedra
def quadro(s,nome,w,h,larg,cen=(0,0,0),el=0,az=0,am=48,orto=True,luzk=1,exp=.05):
    """câmera fixa: larg = largura vista, em unidades"""
    s.view_settings.exposure=exp;A,E=math.radians(az),math.radians(el);d=Vector((math.sin(A)*math.cos(E),-math.cos(A)*math.cos(E),math.sin(E)));c=bpy.data.cameras.new('c');o=bpy.data.objects.new('c',c);s.collection.objects.link(o);C=Vector(cen)
    if orto:c.type='ORTHO';c.sensor_fit='HORIZONTAL';c.ortho_scale=larg;D=20
    else:c.angle=math.radians(24);c.sensor_fit='HORIZONTAL';D=larg/2/math.tan(math.radians(12))
    c.clip_end=200;o.location=C+d*D;o.rotation_euler=(-d).to_track_quat('-Z','Y').to_euler();s.camera=o;e=larg/2
    P=lambda x,y,z:tuple(C+Vector((x,y,z))*e)
    luz(P(-1.9,-2.6,2.8),230*e*e*luzk,1.8*e,(1,.96,.88),C);luz(P(2.8,-2.0,.6),70*e*e*luzk,2.4*e,(.86,.90,1),C);luz(P(.4,1.8,2.8),150*e*e*luzk,1.6*e,(1,.86,.76),C);luz(P(-1.0,-3.2,-1.6),36*e*e*luzk,2.2*e,(1,.72,.55),C)
    s.render.resolution_x,s.render.resolution_y=w,h;s.cycles.samples=am;s.render.filepath=OUT+nome+'.png';bpy.ops.render.render(write_still=True)
def laco(c1,c2,dupla=True):
    a=M('fa',c1,.75);b=M('fb',c2,.75)
    for sx in(-1,1):
        base=[(sx*.10,.80),(sx*.62,1.62)];n=(math.cos(math.atan2(.82,sx*.52)+math.pi/2),math.sin(math.atan2(.82,sx*.52)+math.pi/2))
        for k,(u0,u1,m) in enumerate(((-.23,-.10,a),(-.10,.10,b),(.10,.23,a))):
            P=[(base[0][0]+n[0]*u0,base[0][1]+n[1]*u0),(base[0][0]+n[0]*u1,base[0][1]+n[1]*u1),(base[1][0]+n[0]*u1,base[1][1]+n[1]*u1),(base[1][0]+n[0]*u0,base[1][1]+n[1]*u0)];prisma(P,.10-(.03 if sx>0 else 0),.05-(.03 if sx>0 else 0),m,.008,2)
def folha(cx_,cz,ang,t,m,y):
    P=[(0,-1),(.34,-.45),(.36,.1),(.18,.62),(0,1),(-.18,.62),(-.36,.1),(-.34,-.45)];c,s=math.cos(ang),math.sin(ang);prisma([(cx_+(x*c-z*s)*t,cz+(x*s+z*c)*t) for x,z in P],y+.04,y-.04,m,.009,2)
def medalha(q,cores=('#ff5a3c','#fff1dc'),logo=False):
    """logo: a medalha ainda não ganha (medl-*), com a logo no lugar do número"""
    s=limpa();a,b=metal(q,MET[q]);laco(*cores)
    torno([(0,.02),(.60,.02),(.63,.05),(.86,.05),(.89,.115),(.95,.14),(1.0,.115),(1.02,.05),(1.02,-.06),(.97,-.10),(0,-.10)],a,160)
    torno([(0,.028),(.598,.028)],b,120);torno([(.585,.02),(.60,.075),(.635,.085),(.655,.05)],a,120)
    for sx in(-1,1):
        for i in range(7):
            g=math.radians(-66+i*20.5);r=.755;x=sx*math.cos(g)*r;z=math.sin(g)*r;folha(x,z,(g if sx>0 else math.pi-g)+(.28 if sx>0 else -.28)+(0 if sx>0 else math.pi)*0-(0 if sx>0 else math.pi)+0,.125,a,-.085)
    prisma(estr(.115,.052,5,0,-.76),-.05,-.12,a,.014,2)
    if logo:marca(.90,(0,.01),-.02,-.10,M('cgb','#fffaf2',.28,0,.6),M('cgz','#ff5a3c',.25,.1,.5))
    quadro(s,('medl-' if logo else 'med-')+q,420,520,2.16,(0,0,.27),am=64)
def trofeu(q='ouro'):
    s=limpa();a,b=metal(q,MET[q]);e=M('esm','#3a1746',.25,0,1);v=M('ver','#ff5a3c',.25,0,1)
    cup=[(0,.98),(.10,.98),(.12,1.02),(.30,1.10),(.50,1.28),(.63,1.55),(.69,1.90),(.70,2.18),(.755,2.21),(.755,2.27),(.69,2.29),(.655,2.26),(.63,1.9),(.55,1.55),(.40,1.32),(0,1.22)]
    torno(cup,a,160,'z');torno([(0,2.05),(.655,2.05)],b,80,'z');torno([(.695,2.02),(.718,2.04),(.718,2.10),(.70,2.12)],v,120,'z')
    torno([(.36,.44),(.33,.50),(.17,.56),(.10,.66),(.115,.74),(.17,.78),(.17,.83),(.11,.87),(.10,.98)],a,120,'z')
    torno([(0,.46),(.46,.46),(.48,.44),(.48,.36),(.46,.34)],a,120,'z');torno([(.44,.36),(.50,.02),(.52,0),(0,0)],e,120,'z');torno([(.52,.05),(.56,.05),(.58,.03),(.58,-.05),(.56,-.07),(0,-.07)],a,120,'z')
    for sx in(-1,1):tubo([(sx*.62,0,2.05,.045),(sx*.86,0,2.18,.055),(sx*1.12,0,2.00,.062),(sx*1.06,0,1.62,.060),(sx*.80,0,1.40,.055),(sx*.66,0,1.44,.05),(sx*.55,0,1.42,.045)],1,a)
    pl=[(-.235,.085),(.235,.085),(.215,.30),(-.215,.30)]
    prisma([(-.27,.075),(.27,.075),(.25,.31),(-.25,.31)],-.40,-.565,a,.02,2)
    texto('2027',.185,e,(0,-.572,.188),.012,.004)
    prisma(estr(.30,.135,5,0,1.78),-.50,-.74,b,.03);prisma(estr(.21,.095,5,0,1.78),-.70,-.785,a,.02)
    quadro(s,'trofeu',560,640,2.62,(0,0,1.10),el=6,am=72)
HEX=lambda r,a0=0:[(r*math.sin(math.pi*i/3+a0),r*math.cos(math.pi*i/3+a0)) for i in range(6)]
def arred(P,r,k=6):
    O=[];n=len(P)
    for i in range(n):
        p0,p,p1=[np.array(P[(i+j)%n],float) for j in(-1,0,1)];u=(p0-p)/np.linalg.norm(p0-p);w=(p1-p)/np.linalg.norm(p1-p);A=p+u*r;B=p+w*r
        for t in np.linspace(0,1,k+1):O.append(tuple((1-t)**2*A+2*t*(1-t)*p+t*t*B))
    return O
GL={
'mes':['M8 8H13V4.500H18V8H30V4.500H35V8H40Q44 8 44 12V40Q44 44 40 44H8Q4 44 4 40V12Q4 8 8 8ZM9 18V39H39V18Z','M12.500 28.500L16.500 24.500L21.800 29.800L32 19.900L35.800 23.800L21.800 37.300Z'],
'dez':['M9 14.500L16 10H18.500V38H12.500V18.500L9 20.500Z','M32 9.500A9.500 14.500 0 1 1 31.990 9.500ZM32 16A4 8 0 1 0 32.010 16Z'],
'sobe':['M4 39L17 20L23 28L31 15L44 39Z','M31 4L38.500 12.500H33.700V18H28.300V12.500H23.500Z'],
'estrelas':['M24 6L27.800 14.300L36.900 15.200L30.100 21.300L32 30.200L24 25.600L16 30.200L17.900 21.300L11.100 15.200L20.200 14.300Z','M11 27L13.400 32.100L19 32.700L14.800 36.500L16 42L11 39.200L6 42L7.200 36.500L3 32.700L8.600 32.100Z','M37 27L39.400 32.100L45 32.700L40.800 36.500L42 42L37 39.200L32 42L33.200 36.500L29 32.700L34.600 32.100Z'],
'alvo':['M24 4A20 20 0 1 1 23.990 4ZM24 10A14 14 0 1 0 24.010 10Z','M24 15A9 9 0 1 1 23.990 15ZM24 20.500A3.500 3.500 0 1 0 24.010 20.500Z'],
'lupa':['M20 4A15.500 15.500 0 0 1 32.500 28.600L44 40L40 44L28.600 32.500A15.500 15.500 0 1 1 20 4ZM20 10A9.500 9.500 0 1 0 20.010 10Z'],
'linha':['M11 5A7 7 0 1 1 10.990 5Z','M37 17A7 7 0 1 1 36.990 17Z','M11 29A7 7 0 1 1 10.990 29Z','M17.500 12.500L30 18.500L28 22.500L15.500 16.500Z','M30.500 26.500L18 32.500L16 28.500L28.500 22.500Z','M27 38.500L30.300 35.200L34 38.900L42 30.900L45.300 34.200L34 45.500Z'],
'pergunta':['M12 17C12 9 17 4.500 24 4.500S36.500 9 36.500 16C36.500 21.500 33.500 24 30.500 26.200C28 28 27.500 29 27.500 32H20.500C20.500 26.500 22 24 25.500 21.300C28 19.400 29.300 18.300 29.300 15.900C29.300 13 27.200 11.200 24.200 11.200S19.200 13.200 19 17Z','M24 35.500A4.300 4.300 0 1 1 23.990 35.500Z'],
'ampulheta':['M10 4H38V9.500H35.500C35.500 17 31.500 20.500 27.800 24C31.500 27.500 35.500 31 35.500 38.500H38V44H10V38.500H12.500C12.500 31 16.500 27.500 20.200 24C16.500 20.500 12.500 17 12.500 9.500H10ZM18 13C19 16.500 21.500 18.500 24 21C26.500 18.500 29 16.500 30 13ZM24 29C21 31.500 18.500 34 18 38H30C29.500 34 27 31.500 24 29Z'],
'bussola':['M24 3A21 21 0 1 1 23.990 3ZM24 8.500A15.500 15.500 0 1 0 24.010 8.500Z','M33.500 14.500L27.500 27.500L14.500 33.500L20.500 20.500Z'],
'bandeira':['M9 4H14V44H9Z','M16.500 6C22 3.500 27 8.500 32 7.500C35 7 37 6 41 5V24C36 26.500 32 27 28 25.500C24 24 21 23.500 16.500 25Z'],
'pata':['M24 22C31 22 37 30 37 36C37 41 33 42.500 30 41.500C27 40.600 21 40.600 18 41.500C15 42.500 11 41 11 36C11 30 17 22 24 22Z','M17.500 5.500C21 5.500 22.500 9.500 22.300 13C22 16.500 20 19 17.500 19S13 16.500 12.700 13C12.500 9.500 14 5.500 17.500 5.500Z','M30.500 5.500C34 5.500 35.500 9.500 35.300 13C35 16.500 33 19 30.500 19S26 16.500 25.700 13C25.500 9.500 27 5.500 30.500 5.500Z','M7.500 16C10.500 15.500 12.500 18.500 12.800 21.500C13 24.500 11.500 27 9 27S4 24.500 3.800 21.500C3.600 18.500 5 16.400 7.500 16Z','M40.500 16C43 16.400 44.400 18.500 44.200 21.500C44 24.500 41.500 27 39 27S35 24.500 35.200 21.500C35.500 18.500 37.500 15.500 40.500 16Z'],
'tenda':['M24 5L45 41H31L24 26L17 41H3Z','M22.500 2H25.500V9H22.500Z'],
'quarto':['M7 7H41Q45 7 45 11V31Q45 35 41 35H7Q3 35 3 31V11Q3 7 7 7ZM9 12V30H39V12Z','M20 15L30 21L20 27Z','M21.500 35H26.500V39H34V43H14V39H21.500Z'],
'livro':['M4 18C11 16 18 17 22.500 21V43C18 39.500 11 38.500 4 40Z','M44 18C37 16 30 17 25.500 21V43C30 39.500 37 38.500 44 40Z','M24 3L26.200 9.500H21.800Z','M12.500 6L17.500 11L13.700 13Z','M35.500 6L34.300 13L30.500 11Z']}
CORG={'dez':'#8f1d4c','sobe':'#8f1d4c','mes':'#8f1d4c','estrelas':'#0d6e80','alvo':'#0d6e80','lupa':'#0d6e80','linha':'#0d6e80','pergunta':'#0d6e80','ampulheta':'#0d6e80','bussola':'#0d6e80','bandeira':'#2339a6','pata':'#177a56','tenda':'#177a56','quarto':'#177a56','livro':'#5a35a8'}
def insignia(g,q):
    s=limpa();a,b=metal(q,{**MET,**PEDRA}[q]);e=M('es',CORG[g],.22,0,1);f=M('fu',CORG[g],.30,0,1)
    prisma(arred(HEX(1.0),.17),.12,-.06,a,.05,4);prisma(arred(HEX(.86),.13),0,-.075,b,.0);prisma(arred(HEX(.80),.12),0,-.082,e,.0)
    # aro em relevo
    if q in PEDRA: # lapidação: doze faces em volta
        R=HEX(1.0);r=HEX(.84)
        for i in range(6):
            for k in(0,1):
                u,w=(0,.5) if k==0 else (.5,1);L_=lambda Q,t,i=i:tuple(Q[i][j]*(1-t)+Q[(i+1)%6][j]*t for j in(0,1));V=[L_(R,u),L_(R,w),L_(r,w),L_(r,u)];me=bpy.data.meshes.new('fc');me.from_pydata([(V[0][0]*.97,-.045,V[0][1]*.97),(V[1][0]*.97,-.045,V[1][1]*.97),(V[2][0],-.115 if k else -.085,V[2][1]),(V[3][0],-.085 if k else -.115,V[3][1])],[],[(0,1,2,3)]);ob(acerta(me),a if (i+k)%2 else b,liso=False)
    if q in PEDRA: # brilhos
        for x,z,k in((.74,.62,.20),(-.80,-.46,.13)):prisma([(x+k*(1 if i%2==0 else .22)*math.sin(math.pi*i/4),z+k*(1 if i%2==0 else .22)*math.cos(math.pi*i/4)) for i in range(8)],-.16,-.18,M('bri','#ffffff',.3,0,0,3),0)
    P=arred(HEX(.835),.13);tubo([(x,-.075,z,.030) for x,z in P]+[(P[0][0],-.075,P[0][1],.030)],1,a)
    glifo(GL[g],a,.0215,(0,-.0),-.10,.045,.013);quadro(s,f'ins-{g}-{q}',300,300,2.12,(0,0,0),am=40)
# escudo do nível: um por arena. Metal, pedra e enfeites que crescem
ESCN=['bronze','prata','ouro','platina','esmeralda','safira','ametista','diamante']
def marca(larg,cen,y0,y1,m,mz):
    """sigla CG com a cruz, em relevo: os mesmos traços de tools/logo/gen.py (C, G e CR), com o vão entre as letras"""
    import importlib.util;from shapely.geometry import LineString;from shapely.ops import unary_union
    e=importlib.util.spec_from_file_location('gen',os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../logo/gen.py'));L=importlib.util.module_from_spec(e);e.loader.exec_module(L);k=larg/388
    def traco(d,w):
        R=[]
        for sub in parse_path(d).continuous_subpaths():
            P=[sg.point(j/n) for sg in sub for n in(1 if type(sg).__name__=='Line' else 60,) for j in range(n+1)];R.append(LineString([(p.real,p.imag) for p in P]).buffer(w/2,24))
        return unary_union(R)
    g=traco(L.G,44);c=traco(L.C,44).difference(traco(L.G,72));z=traco(L.CR,24)
    for f,mt,y in((g,m,y1),(c,m,y1),(z,mz,y1)):
        for q in(f.geoms if hasattr(f,'geoms') else [f]):prisma([((x-256)*k+cen[0],-(v-210)*k+cen[1]) for x,v in list(q.exterior.coords)[:-1]],y0,y,mt,.012,3)
def escudo(i,logo=False):
    s=limpa();me_=[BRONZE,PRATA,OURO,('#e9fbff','#7fb9c9')]+[OURO]*3+[('#eefcff','#8fd4f2')];a=M('e1',me_[i][0],.18,.75,.5);b=M('e2',me_[i][1],.32,.6,.2)
    mi=['#8a3f1c','#55648c','#b3261c','#1d5b78','#0fae63','#2358e0','#8a35e0','#3fb6f2'][i];g=M('ge',mi,.10 if i>3 else .25,0,1,.08 if i>3 else 0)
    S=lambda k:[(x*k,z*k) for x,z in [(-.78,.74),(-.40,.80),(0,.96),(.40,.80),(.78,.74),(.80,.10),(.66,-.36),(.36,-.74),(0,-1.0),(-.36,-.74),(-.66,-.36),(-.80,.10)]]
    if i>=1: # asas
        for sx in(-1,1):
            for k in range(2+min(3,i//2+1)):
                an=math.radians(28-k*17);r=.62+.10*min(3,i//2+1)-k*.06;c=(sx*.62,.30-k*.20);P=[(0,-.09),(r*.6,-.12),(r,.02),(r*.62,.10),(0,.09)];prisma([(c[0]+sx*(x*math.cos(an)-z*math.sin(an)),c[1]+x*math.sin(an)+z*math.cos(an)) for x,z in P],.14+k*.012,.05+k*.012,a if k%2==0 else b,.014,2)
    prisma(arred(S(1.0),.05),.10,-.08,a,.045,4);prisma(arred(S(.86),.05),0,-.095,b,0);prisma(arred(S(.80),.05),0,-.10,g,0)
    if i>3: # faces da pedra
        O=S(.80);I_=[(x*.60,z*.60) for x,z in O];n=len(O);cl=M('gc',mi,.06,0,1,.5,.9)
        for j in range(n):
            q,w=O[j],O[(j+1)%n];c,d=I_[(j+1)%n],I_[j];m=bpy.data.meshes.new('f');m.from_pydata([(q[0],-.10,q[1]),(w[0],-.10,w[1]),(c[0],-.20,c[1]),(d[0],-.20,d[1])],[],[(0,1,2,3)]);ob(acerta(m),cl if j%2 else g,liso=False)
        prisma(I_,-.15,-.20,g,0)
    if 2<=i<6: # estrela no alto
        prisma(estr(.26,.12,5,0,.98),-.06,-.20,a,.03)
    if i>=6: # coroa
        prisma([(-.44,.86),(0,1.00),(.44,.86),(.60,1.36),(.30,1.16),(0,1.50),(-.30,1.16),(-.60,1.36)],.06,-.06,a,.025,3)
        for x,z in((-.60,1.38),(0,1.53),(.60,1.38)):o=torno([(0,-.07)]+[(.07*math.cos(t),.07*math.sin(t)) for t in np.linspace(-1.4,1.4,10)]+[(0,.07)],g,32,'z');o.location=(x,0,z)
    if logo:marca(1.12 if i<4 else 1.06,(0,.10),-.09,-.20 if i<4 else -.30,M('cgb','#fffaf2',.28,0,.6),M('cgz','#ffc83a',.25,.2,.5))
    quadro(s,f'{"escl" if logo else "esc"}-{i+1}',360,360,3.1,(0,0,.20 if i>=6 else .02),am=40)
def podio():
    s=limpa();T=[M('tp1','#ffcf45',.25,.5,.5),M('tp2','#dfe6f2',.25,.5,.5),M('tp3','#eb9a5c',.28,.5,.5)];F_=[M('fr1','#f04a22',.45,0,.5),M('fr2','#6d2c8e',.45,0,.5),M('fr3','#2a4fc0',.45,0,.5)]
    for i,(x,h) in enumerate(((0,1.55),(-1.92,1.12),(1.92,.86))):
        w=.93;y0,y1=.80,-.80
        cx(x-w,x+w,y1,y0,0,h-.10,F_[i],.07,4);cx(x-w-.05,x+w+.05,y1-.05,y0+.05,h-.13,h,T[i],.05,4);cx(x-w-.05,x+w+.05,y1-.05,y0+.05,-.03,.10,T[i],.04,3)
    quadro(s,'podio',1080,390,5.96,(0,0,.86),el=9,orto=True,am=48,luzk=.42)
def prateleira():
    s=limpa();m=M('md','#a85c2a',.45,0,.4);m2=M('md2','#7a3d18',.5,0,.3);o=M('oo','#ffc733',.25,.6,.5)
    cx(-3,3,-.42,.42,0,.16,m,.05,4);cx(-3.02,3.02,-.45,-.40,.03,.13,o,.018)
    for x in(-2.3,2.3):cx(x-.10,x+.10,-.30,.42,-.38,0,m2,.04);prisma([(x-.10,0),(x+.10,0),(x+.10,-.38),(x-.10,-.38)],.40,.42,m2)
    quadro(s,'prateleira',1080,170,6.2,(0,0,-.05),el=16,am=40,luzk=.42)
if __name__=='__main__':
    q=sys.argv[1]
    if q in('med','tudo'):
        medalha('ouro');medalha('prata',('#5a35a8','#e9e2ff'));medalha('bronze',('#1c63b8','#dff0ff'))
    if q in('medl','tudo'):
        medalha('ouro',logo=True);medalha('prata',('#5a35a8','#e9e2ff'),True);medalha('bronze',('#1c63b8','#dff0ff'),True)
    if q in('trof','tudo'):trofeu()
    if q in('ins','tudo'):
        for g in GL:
            for m in MET:insignia(g,m)
    if q in('ins2','tudo'):
        for g in GL:
            for m in PEDRA:insignia(g,m)
    if q=='ins1':
        for m in {**MET,**PEDRA}:insignia(sys.argv[2],m)
    if q in('esc','tudo'):
        for i in([int(x) for x in sys.argv[2:]] or range(8)):escudo(i)
    if q in('escl','tudo'): # com a logo, para a lista de escudos das Conquistas
        for i in([int(x) for x in sys.argv[2:]] or range(8)):escudo(i,True)
    if q in('pod','tudo'):podio();prateleira()
