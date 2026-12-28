# pecas.py: rende peças já esculpidas do app (personagens/*.bin) com a luz dos ícones da Jornada
import sys,gzip,json,struct,math
sys.path.insert(0,'/tmp/ar/esc')
import numpy as np,bpy
from mathutils import Vector,Matrix
R='/home/claude/connect-in-god/personagens/';OUT='/home/claude/previa/ren/out/'
import os;os.makedirs(OUT,exist_ok=True)
def le(n):
    d=gzip.open(R+n+'.bin').read();L=struct.unpack('<I',d[:4])[0];M=json.loads(d[4:4+L]);i=4+L;K=np.arange(256)/255;lin=np.where(K<=.04045,K/12.92,((K+.055)/1.055)**2.4);O={}
    for p in M['partes']:
        v=p['v'];pos=np.zeros((v,3))
        for j in range(3):a=np.frombuffer(d,np.int16,v,i);i+=v*2;pos[:,j]=p['lo'][j]+np.cumsum(a.astype(np.int64)).astype(np.int16)*0+0 if False else p['lo'][j]+np.cumsum(a.astype(np.int64))*(p['hi'][j]-p['lo'][j])/32767
        N=np.frombuffer(d,np.int8,v*3,i).reshape(3,v).T/127;i+=v*3;Cc=lin[np.frombuffer(d,np.uint8,v*3,i).reshape(3,v).T];i+=v*3;A=np.frombuffer(d,np.uint8,v,i)/255;i+=v
        i+=(4-(v*13)%4)%4;m=p['t']*3
        D=np.frombuffer(d,np.int16 if p.get('g') else np.int32,m,i);i+=m*(2 if p.get('g') else 4)
        if p.get('g') and (m*2)%4:i+=2
        O[p['n']]=dict(P=np.c_[pos[:,0],-pos[:,2],pos[:,1]],N=np.c_[N[:,0],-N[:,2],N[:,1]],C=Cc,A=A,I=np.cumsum(D.astype(np.int64)).reshape(-1,3))
    return O
def mat(n,rug=.55,metal=0,coat=0,emit=0,sss=0):
    if n in bpy.data.materials:return bpy.data.materials[n]
    m=bpy.data.materials.new(n);m.use_nodes=True;t=m.node_tree;p=t.nodes['Principled BSDF'];a=t.nodes.new('ShaderNodeVertexColor');a.layer_name='cor';t.links.new(a.outputs[0],p.inputs['Base Color'])
    p.inputs['Roughness'].default_value=rug;p.inputs['Metallic'].default_value=metal;p.inputs['Coat Weight'].default_value=coat;p.inputs['Subsurface Weight'].default_value=sss;p.inputs['Subsurface Scale'].default_value=.02
    if emit:t.links.new(a.outputs[0],p.inputs['Emission Color']);p.inputs['Emission Strength'].default_value=emit
    return m
def poe(q,m,nome='o',cor=None):
    me=bpy.data.meshes.new(nome);me.from_pydata([],[],[]);P=q['P'].astype(np.float32);F=q['I'].astype(np.int32)
    me.vertices.add(len(P));me.vertices.foreach_set('co',P.ravel());me.loops.add(F.size);me.loops.foreach_set('vertex_index',F.ravel());me.polygons.add(len(F));me.polygons.foreach_set('loop_start',np.arange(0,F.size,3,dtype=np.int32));me.update(calc_edges=True);me.validate()
    c=q['C'] if cor is None else np.broadcast_to(cor,q['C'].shape);a=me.color_attributes.new('cor','FLOAT_COLOR','POINT');a.data.foreach_set('color',np.c_[c,np.ones(len(P))].astype(np.float32).ravel())
    me.normals_split_custom_set_from_vertices(q['N'].astype(np.float32)) if len(me.vertices)==len(P) else None
    o=bpy.data.objects.new(nome,me);bpy.context.collection.objects.link(o);me.materials.append(m);return o
def luz(p,e,tam,cor=(1,1,1),al=(0,0,0)):
    l=bpy.data.lights.new('l','AREA');l.energy=e;l.size=tam;l.color=cor;o=bpy.data.objects.new('l',l);bpy.context.collection.objects.link(o);o.location=p;o.rotation_euler=(Vector(al)-Vector(p)).to_track_quat('-Z','Y').to_euler()
def limpa():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s=bpy.context.scene;s.render.engine='CYCLES';c=s.cycles;c.device='CPU';c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE';c.max_bounces=5;c.use_adaptive_sampling=True
    s.render.film_transparent=True;s.view_settings.view_transform='Khronos PBR Neutral';s.view_settings.look='None';s.view_settings.exposure=.05;s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGBA'
    w=bpy.data.worlds.new('w');s.world=w;w.use_nodes=True;b=w.node_tree.nodes['Background'];b.inputs[0].default_value=(.80,.84,1,1);b.inputs[1].default_value=.75
    return s
def foto(s,nome,tam=(480,480),az=25,el=14,folga=1.06,am=40,fov=24):
    """enquadra tudo o que está na cena"""
    bpy.context.view_layer.update();P=[]
    for o in s.objects:
        if o.type=='MESH':
            n=len(o.data.vertices);a=np.zeros(n*3,np.float32);o.data.vertices.foreach_get('co',a);a=a.reshape(-1,3);M=np.array(o.matrix_world);P.append(a@M[:3,:3].T+M[:3,3])
    P=np.concatenate(P);A=math.radians(az);E=math.radians(el);d=np.array([math.sin(A)*math.cos(E),-math.cos(A)*math.cos(E),math.sin(E)]);r=np.array([math.cos(A),math.sin(A),0]);u=np.cross(d,r)*1.0;u=np.cross(d,r)
    if u[2]<0:u=-u
    x=P@r;y=P@u;cx,cy=(x.min()+x.max())/2,(y.min()+y.max())/2;W,H=tam;mei=max((x.max()-x.min())/2/(W/max(W,H)),(y.max()-y.min())/2/(H/max(W,H)));z=P@d;cz=(z.min()+z.max())/2
    C=r*cx+u*cy+d*cz;dist=mei*folga/math.tan(math.radians(fov/2))+(z.max()-z.min())/2;cam=bpy.data.cameras.new('c');cam.angle=math.radians(fov);o=bpy.data.objects.new('c',cam);s.collection.objects.link(o);loc=C+d*dist;o.location=loc;o.rotation_euler=(Vector(C)-Vector(loc)).to_track_quat('-Z','Y').to_euler();s.camera=o;cam.clip_start=.001;cam.clip_end=1000
    e=mei
    f=lambda p:tuple(C+(r*p[0]-np.cross(r,u)*0+d*(-p[1])+u*p[2])*e)
    luz(f((-2.2,-3.0,3.0)),260*e*e,2.2*e,(1,.95,.86),C);luz(f((3.2,-1.6,1.2)),90*e*e,2.6*e,(.86,.90,1),C);luz(f((1.2,2.6,2.6)),220*e*e,1.6*e,(1,.86,.80),C);luz(f((-3,1.6,.6)),90*e*e,1.6*e,(.9,.8,1),C)
    s.render.resolution_x,s.render.resolution_y=tam;s.cycles.samples=am;s.render.filepath=OUT+nome+'.png';bpy.ops.render.render(write_still=True)
# nome: (arquivo, [(parte, material)], az, el)
F='fosco';B='brilho';O='ouro';OL='olho';FO='fogo'
MT={F:dict(rug=.7),B:dict(rug=.35,coat=.4),O:dict(rug=.25,metal=.75),OL:dict(rug=.08,coat=1),FO:dict(rug=.5,emit=2.2)}
L={
 'leao':('daniel',[('fera',F),('ferah',F),('feraj',F),('ferad',B),('ferao',OL),('ferap',F)],None,None),
 'ovelha':('raquel',[('ovla',F),('ovcl',F),('ovca',F),('ovol',OL),('ovpe',F)],None,None),
 'jumento':('abigail',[('asno',F),('asnoc',F),('asnocc',F),('asnocl',F),('asnocp',F),('coleira',F),('mantaa',F),('mantab',F)],None,None),
 'camelo':('rebeca',[('camelo',F),('camelool',OL),('camelopa',F)],None,None),
 'corvo':('elias',[('corvo',B),('corvop',F),('corvoo',OL),('corvob',B)],None,None),
 'pomba':('noe',[('pomba',F),('pombaol',OL),('pombabi',F),('asap',F),('ramo',F)],None,None),
 'tartaruga':('noe',[('tarta',B),('tartaol',OL)],None,None),
 'peixe':('jonas',[('peixe',B),('queixo',B),('nadad',B),('peixeb',B),('cauda',B)],None,None),
 'pavao':('salomao',[('pavao',B),('pavaop',F),('pavaoo',OL),('pavaoc',B),('pena',F),('penaa',F),('penab',F),('penac',F)],None,None),
 'tabuas':('moises',[('tabuas',F)],None,None),
 'pandeiro':('miria',[('pandeiro',F),('pandeirop',F),('pandeirom',O)],None,None),
 'cantaro':('rebeca',[('cantaro',F),('cantarod',F)],None,None),
 'coroa':('salomao',[('coroas',O),('gemas',OL)],None,None),
 'cesto':('joquebede',[('cstc',F),('cstr',F),('cstt',F),('cstv',F),('cstf',F)],None,None),
 'chifre':('gideao',[('chifre',B)],None,None),
 'tocha':('gideao',[('tocha',F),('chama',FO)],None,None),
 'candeia':('timoteo',[('lampat',F),('chamat',FO)],None,None),
 'balanca':('mateus',[('balanca',O)],None,None),
 'moedasm':('mateus',[('moedasm',O)],None,None),
 'barco':('pedro',[('barcop',F),('barcob',F),('barcov',F),('barcor',F)],None,None),
 'rolos':('lidia',[('rolosl',F),('rolosb',F)],None,None),
 'estante':('timoteo',[('estantet',F),('rolost',F)],None,None),
 'espigas':('rute',[('cestoc',F),('cestog',F)],None,None),
 'paes':('sara',[('cesto',F),('paes',F)],None,None),
 'trono':('salomao',[('trono',F),('tronoo',O),('almofadat',F)],None,None),
 'tenda':('sara',[('tenda',F),('tendal',F),('cortina',F),('laco',F),('varas',F)],None,None),
 'oferta':('moises',[('galhos',F),('folhas',F),('fogo',FO)],None,None),
 'escudo':('josue',[('cabo',F),('ponta',O)],None,None)}
if __name__=='__main__':
    q=sys.argv[1].split(',') if sys.argv[1]!='tudo' else list(L);T=int(sys.argv[2]) if len(sys.argv)>2 else 200;am=int(sys.argv[3]) if len(sys.argv)>3 else 12;azs=[float(x) for x in sys.argv[4].split(',')] if len(sys.argv)>4 else [25]
    for n in q:
        a,ps,_,_=L[n];O_=le(a)
        for az in azs:
            s=limpa()
            for k,m in ps:
                if k in O_:poe(O_[k],mat(m,**MT[m]),k)
                else:print('FALTA',n,k)
            foto(s,f'{n}'+(f'_{int(az)}' if len(azs)>1 else ''),(T,T),az=az,el=12,am=am)
