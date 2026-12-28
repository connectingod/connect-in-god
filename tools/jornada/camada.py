import sys,os,json,math,time;sys.path.insert(0,'/tmp/ar/esc')
import ver,bpy,numpy as np
# camada.py SX PO escala amostras [peças]
SX,PO,ES,AM=sys.argv[1],sys.argv[2],float(sys.argv[3]),int(sys.argv[4]);SO=set(sys.argv[5].split(',')) if len(sys.argv)>5 and sys.argv[5] else None
W,Hh,LG,CY=640,920,1.36,.872;D=os.environ.get('SAI','/tmp/ar/gr/out/');os.makedirs(D,exist_ok=True)
s=ver.cena();s.view_settings.view_transform='Khronos PBR Neutral';s.view_settings.look='None';s.view_settings.exposure=-.12;bi=f'/tmp/ar/gr/g{SX}{PO}'
_m=ver.mat
def mt(n):
    k={'sapato':(.22,.5),'palha':(.8,.2),'osso':(.35,.4)}.get(n);m=_m(n)
    if k:p=m.node_tree.nodes['Principled BSDF'];p.inputs['Roughness'].default_value=k[0];p.inputs['Specular IOR Level'].default_value=k[1];p.inputs['Coat Weight'].default_value=.5 if n=='sapato' else 0
    return m
ver.mat=mt;G={}
for r in ver.le(bi+'.bin'):G.setdefault(r[0],[]).append(ver.poe(*r))
a=set(bpy.data.objects);ver.olhos(json.load(open(bi+'.json')));G['b_olhos']=[o for o in bpy.data.objects if o not in a]
c=bpy.data.cameras.new('c');c.type='ORTHO';c.sensor_fit='HORIZONTAL';c.ortho_scale=LG;o=bpy.data.objects.new('c',c);bpy.context.collection.objects.link(o);z=math.radians(-14);e=math.radians(13);al=(0,CY,0);p=ver.v(al)+ver.v((math.sin(z)*math.cos(e),math.sin(e),math.cos(z)*math.cos(e)))*9;o.location=p;o.rotation_euler=(ver.v(al)-p).to_track_quat('-Z','Y').to_euler();s.camera=o
s.render.resolution_x=W;s.render.resolution_y=Hh;s.render.resolution_percentage=int(ES*100);s.cycles.samples=AM;s.render.film_transparent=True;s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGBA';s.render.use_persistent_data=True
# estampas: a frente da camiseta e da regata, com a imagem projetada
EST=[f[4:-4] for f in sorted(os.listdir('/tmp/ar/gr')) if f.startswith('est_')]
def estampa(base,im):
    me=G[base][0].data.copy();k=f'e_{base[2:]}_{im}';ob=bpy.data.objects.new(k,me);bpy.context.collection.objects.link(ob);n=len(me.vertices);co=np.zeros(n*3,np.float32);me.vertices.foreach_get('co',co);no=np.zeros(n*3,np.float32);me.vertices.foreach_get('normal',no);me.vertices.foreach_set('co',co+no*.0022);m=bpy.data.materials.new(k);m.use_nodes=True;t=m.node_tree;pr=t.nodes['Principled BSDF'];pr.inputs['Roughness'].default_value=.75
    tc=t.nodes.new('ShaderNodeTexCoord');mp=t.nodes.new('ShaderNodeMapping');mp.vector_type='POINT';L=.205;mp.inputs['Location'].default_value=(.5,.5-(.786)/L,0);mp.inputs['Scale'].default_value=(1/L,1/L,1);sp=t.nodes.new('ShaderNodeSeparateXYZ');cb=t.nodes.new('ShaderNodeCombineXYZ');t.links.new(tc.outputs['Object'],sp.inputs[0]);t.links.new(sp.outputs[0],cb.inputs[0]);t.links.new(sp.outputs[2],cb.inputs[1]);t.links.new(cb.outputs[0],mp.inputs[0]);ti=t.nodes.new('ShaderNodeTexImage');ti.image=bpy.data.images.load(f'/tmp/ar/gr/est_{im}.png');ti.extension='CLIP';t.links.new(mp.outputs[0],ti.inputs[0]);mu=t.nodes.new('ShaderNodeMath');mu.operation='MULTIPLY';lt=t.nodes.new('ShaderNodeMath');lt.operation='LESS_THAN';lt.inputs[1].default_value=-.02;t.links.new(sp.outputs[1],lt.inputs[0]);t.links.new(ti.outputs['Alpha'],mu.inputs[0]);t.links.new(lt.outputs[0],mu.inputs[1]);t.links.new(mu.outputs[0],pr.inputs['Alpha']);pr.inputs['Base Color'].default_value=(.62,.62,.62,1);me.materials.clear();me.materials.append(m);G[k]=[ob];return k
for b in('t_camiseta','t_regata'):
    for i in EST:estampa(b,i)
CORPO=['b_corpo','b_bracos','b_cabeca','b_olhos'];SAP={'tenis','sapato','bota','sandalia','sapatilha'}
def tira(nome,vis,hold):
    if SO is not None and nome not in SO and nome[2:] not in SO:return
    f=D+f'{SX}{PO}_{nome}.png'
    if SO is None and os.path.exists(f) and '-r' not in sys.argv:return
    for k,L in G.items():
        for ob in L:ob.hide_render=not(k in vis or k in hold);ob.is_holdout=k in hold
    s.render.filepath=f;t=time.time();bpy.ops.render.render(write_still=True);print('CAM',nome,'%.1f'%(time.time()-t),flush=True)
tira('b_pele',['b_corpo','b_bracos','b_cabeca'],['b_olhos','b_cilios']);tira('b_pes',['b_pes'],['b_corpo','b_bracos']);tira('b_olhos',['b_olhos','b_cilios'],['b_cabeca','b_bracos']);tira('t_sobr',['t_sobr'],['b_cabeca','b_bracos'])
for k in list(G):
    if k[0]=='b' or k in('t_sobr','f_coroag'):continue
    if k[0]=='m':tira(k,[k],[]);continue
    if k[0]=='e':tira(k,[k],CORPO+['t_'+k.split('_')[1]]);continue
    vis=[k]+(['f_coroag'] if k=='f_coroa' else []);par=('f_' if k[0]=='t' else 't_')+k[2:];tira(k,vis,(['b_bracos']+(['b_pes'] if k[2:] in('sandalia','sapatilha') else []) if k[2:] in SAP else CORPO)+([par] if par in G else []))
