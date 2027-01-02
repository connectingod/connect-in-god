import os,bpy,numpy as np,struct,json,sys,math,time
from mathutils import Vector,Matrix
def le(f):
    b=open(f,'rb').read();i=0;R=[]
    while i<len(b):
        nm=b[i:i+16].split(b'\0')[0].decode();mt=b[i+16:i+32].split(b'\0')[0].decode();nv,nt=struct.unpack('<II',b[i+32:i+40]);i+=40
        A=[]
        for _ in range(3):A.append(np.frombuffer(b,np.float32,nv*3,i).reshape(-1,3));i+=nv*12
        t=np.frombuffer(b,np.uint32,nt*3,i).reshape(-1,3);i+=nt*12;R.append((nm,mt,*A,t))
    return R
ZU=lambda a:np.stack([a[:,0],-a[:,2],a[:,1]],1)
v=lambda p:Vector((p[0],-p[2],p[1]))
def lin(h):h=h.lstrip('#');return [((c/12.92) if c<=.04045 else ((c+.055)/1.055)**2.4) for c in (int(h[i:i+2],16)/255 for i in (0,2,4))]
def mat(nome):
    m=bpy.data.materials.get('m_'+nome)
    if m:return m
    m=bpy.data.materials.new('m_'+nome);m.use_nodes=True;n=m.node_tree;p=n.nodes['Principled BSDF'];a=n.nodes.new('ShaderNodeVertexColor');a.layer_name='cor';n.links.new(a.outputs[0],p.inputs['Base Color'])
    S=lambda k,x:p.inputs[k].__setattr__('default_value',x)
    if nome=='pele':S('Roughness',.48);S('Subsurface Weight',.22);S('Subsurface Radius',(.10,.04,.02));S('Subsurface Scale',.35);S('Specular IOR Level',.35)
    elif nome=='pano':S('Roughness',.88);S('Sheen Weight',.35);S('Sheen Roughness',.5);S('Specular IOR Level',.2)
    elif nome=='seda':S('Roughness',.42);S('Sheen Weight',.3);S('Specular IOR Level',.4)
    elif nome=='cabelo':S('Roughness',.46);S('Specular IOR Level',.4)
    elif nome=='couro':S('Roughness',.55)
    elif nome=='ouro':S('Metallic',1);S('Roughness',.24)
    elif nome=='ferro':S('Metallic',.85);S('Roughness',.46)
    elif nome=='gema':S('Roughness',.06);S('Coat Weight',1)
    elif nome=='olho':S('Roughness',.04);S('Coat Weight',1);S('Coat Roughness',.02)
    elif nome=='piso':S('Roughness',.16);S('Coat Weight',.4)
    elif nome=='fogo':S('Roughness',.5);n.links.new(a.outputs[0],p.inputs['Emission Color']);S('Emission Strength',1.5)
    elif nome=='chama':n.links.new(a.outputs[0],p.inputs['Emission Color']);S('Emission Strength',.22)
    elif nome=='madeira':S('Roughness',.7)
    elif nome=='agua':S('Roughness',.06);S('Coat Weight',1);S('Alpha',.88)
    elif nome=='vento':S('Roughness',.8);S('Alpha',.60)
    elif nome=='la':S('Roughness',.95);S('Sheen Weight',.4)
    else:S('Roughness',.85);S('Specular IOR Level',.25)
    return m
def poe(nm,mt,P,N,C,T):
    me=bpy.data.meshes.new(nm);me.from_pydata([],[],[]);me.vertices.add(len(P));me.vertices.foreach_set('co',ZU(P).astype(np.float32).ravel());k=len(T);me.loops.add(k*3);me.loops.foreach_set('vertex_index',T.astype(np.int32).ravel());me.polygons.add(k);me.polygons.foreach_set('loop_start',np.arange(0,k*3,3,dtype=np.int32));me.polygons.foreach_set('use_smooth',np.ones(k,bool));me.update()
    a=me.color_attributes.new('cor','FLOAT_COLOR','POINT');a.data.foreach_set('color',np.c_[np.clip(C,0,1),np.ones(len(C))].astype(np.float32).ravel());me.normals_split_custom_set_from_vertices(ZU(N).astype(np.float32))
    o=bpy.data.objects.new(nm,me);bpy.context.collection.objects.link(o);me.materials.append(mat(mt));return o
def olhos(J):
    z=v(J['frente']);y=v(J['cima']);x=y.cross(z)
    for i,c in enumerate(J['olhos']):
        g=(z+x*J['olhar'][0]+y*J['olhar'][1]+x*(.05 if i==0 else -.05)).normalized()
        me=bpy.data.meshes.new('olho');n=160;P=[];Cc=[];Ir=np.array(lin(J['iris']))
        u=(y-g*y.dot(g)).normalized();w=u.cross(g)
        for a in range(n+1):
            t=math.pi*a/n
            for b in range(n):
                f=2*math.pi*b/n;d=g*math.cos(t)+(u*math.sin(f)+w*math.cos(f))*math.sin(t);r=J['r'];P.append(v((0,0,0))+v(c)+d*r)
                k=t/.62
                if k<.46:q=np.array([.004,.003,.003])
                elif k<1:
                    s=(k-.46)/.54;q=Ir*(.55+1.1*s)*(1+.18*math.sin(f*23)*math.sin(f*7+1));q=q*(1.35 if math.sin(f)<-.2 else .8);q=q*(1-.75*max(0,(s-.80)/.20))
                else:q=np.array([.86,.84,.80])*(1-.25*max(0,min(1,(t-.9)/1.)));q=q*(.45+.55*min(1,(k-1)/.05))
                Cc.append(q)
        F=[(a*n+b,(a+1)*n+b,(a+1)*n+(b+1)%n,a*n+(b+1)%n) for a in range(n) for b in range(n)]
        me.from_pydata([tuple(p) for p in P],[],F);me.polygons.foreach_set('use_smooth',np.ones(len(F),bool));at=me.color_attributes.new('cor','FLOAT_COLOR','POINT');at.data.foreach_set('color',np.c_[np.array(Cc),np.ones(len(Cc))].astype(np.float32).ravel());me.materials.append(mat('olho'))
        o=bpy.data.objects.new('olho',me);bpy.context.collection.objects.link(o)
def cena(fundo='#efe4d8'):
    bpy.ops.wm.read_factory_settings(use_empty=True);s=bpy.context.scene;s.render.engine='CYCLES';s.cycles.use_denoising=True;s.cycles.denoiser='OPENIMAGEDENOISE';s.render.threads_mode='AUTO';s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast'
    w=bpy.data.worlds.new('w');s.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.75,.82,1,1);w.node_tree.nodes['Background'].inputs[1].default_value=.55
    def area(p,al,e,t,c,gl=True):
        l=bpy.data.lights.new('l','AREA');l.energy=e;l.size=t;l.color=c;o=bpy.data.objects.new('l',l);bpy.context.collection.objects.link(o);o.visible_glossy=gl;o.location=v(p);o.rotation_euler=(v(al)-v(p)).to_track_quat('-Z','Y').to_euler()
    area((2.2,3.6,3.2),(0,1.1,0),230,1.3,(1,.93,.84));area((-3,2.2,2.2),(0,1.1,0),55,2.5,(.80,.88,1),False);area((-1.4,3.2,-3),(0,1.3,0),190,1.2,(1,.86,.70))
    return s
def foto(s,arq,al,az,el,dist,W,H,am=40,foco=70,transp=True):
    c=bpy.data.cameras.new('c');c.lens=foco;c.sensor_width=36;c.sensor_fit='HORIZONTAL' if W>=H else 'VERTICAL';o=bpy.data.objects.new('c',c);bpy.context.collection.objects.link(o);a=math.radians(az);e=math.radians(el)
    p=Vector(v(al))+v((math.sin(a)*math.cos(e),math.sin(e),math.cos(a)*math.cos(e)))*dist;o.location=p;o.rotation_euler=(v(al)-p).to_track_quat('-Z','Y').to_euler();s.camera=o
    s.render.resolution_x=W;s.render.resolution_y=H;s.cycles.samples=am;s.render.film_transparent=transp;s.render.filepath=arq;s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGBA';t=time.time();bpy.ops.render.render(write_still=True);print(arq,'%.1fs'%(time.time()-t))
# peças da cena que ficam fora do retrato, para a figura aparecer limpa (desde o grupo 4)
FORA={'adao':('so_folhag','so_jac','so_jah','so_jao','so_jap'),'eva':('so_folhag',),'abel':('so_folhag','base','capim','ch_pedras'),'sete':('base','capim'),'gade':('ch_estacas','ch_pedras'),'aser':('ch_mesa','ch_prato','ch_tronco','so_pao','so_paoc','so_rama4'),'benjamim':('ch_sacos4','ch_atilho','ch_pedras')}
if __name__=='__main__':
    q=sys.argv[1];tipos=sys.argv[2].split(',');s=cena();J=json.load(open(q+'.json'))
    for r in le(q+'.bin'):
        if r[0].startswith('pisca') or r[0].startswith('quebra') or (r[0].startswith('tem') and len(r[0])==4) or r[0][:5]=='pavao' or r[0] in('risoc','asaD','asaE','jorro','labar','coluna','pena','penaa','penab','penac','jcpelm','chamat'):continue
        if r[0] in('jadab','jaeab','risoc','so_alvoc','so_alvot') or (r[0]=='galhoi' and sys.argv[2:3]==['busto']) or (r[0][:2]=='ov' and 'monte' in J):continue # mão aberta, alvo de Ismael e carneiro de Isaque: só na ação
        if r[0] in J.get('florada',{}): # o que nasce na vara de Arão e as moedas da bolsa de Barnabé: a mesma peça em vários lugares [x, y, z, direção do eixo y, tamanho, giro], nas medidas da peça solta 'pai'
            k=J['poe'][J.get('pai','so_vara')];B=np.array(k[3:6],float);B/=np.linalg.norm(B);e=np.array([1.,0,0]);e=e-B*e.dot(B);e/=np.linalg.norm(e);Pa=np.stack([e,B,np.cross(e,B)])
            for i,l in enumerate(J['florada'][r[0]]):
                b=np.array(l[3:6],float);b/=np.linalg.norm(b);e=np.array([1.,0,0]) if abs(b[0])<.9 else np.array([0,0,1.]);e=e-b*e.dot(b);e/=np.linalg.norm(e);f=np.cross(e,b);g=l[7];e,f=e*math.cos(g)+f*math.sin(g),f*math.cos(g)-e*math.sin(g);Mt=np.stack([e,b,f])@Pa
                C=r[4]*(np.array(lin('#d9dbe0' if i%3==1 else '#f0b93c')) if r[0]=='so_moeda' else 1.);poe(r[0],r[1],r[2]*l[6]@Mt+np.array(l[:3])@Pa+np.array(k[:3]),r[3]@Mt,C,r[5])
            continue
        if r[0][:3]=='so_' and r[0] not in J.get('poe',{}) and not (r[0] in J.get('repete',{}) and sys.argv[1] in('juda','benjamim','adao','eva','caim','abel','sete')):continue # só na página (pernas e carruagem de Filipe); a videira de Judá entra
        if r[0][:3]=='ch_' and sys.argv[1] in('arao','saul','simeao','levi','issacar','zebulom') and sys.argv[2:3]==['busto']:continue # as outras varas, a harpa e o pedestal: fora do retrato
        if sys.argv[2:3]==['busto'] and r[0] in FORA.get(sys.argv[1],()):continue
        if r[0][:3]=='so_' and isinstance(J.get('poe',{}).get(r[0],[0])[0],list): # desde o grupo 4: a mesma peça em mais de um lugar (os pratos da balança de Dã, as pernas da cerva)
            for k in J['poe'][r[0]]:
                b=np.array(k[3:6],float);b/=np.linalg.norm(b);e=np.array(k[6:9],float) if len(k)>6 else (np.array([1.,0,0]) if abs(b[0])<.9 else np.array([0,0,1.]));e=e-b*e.dot(b);e/=np.linalg.norm(e);Mt=np.stack([e,b,np.cross(e,b)]);poe(r[0],r[1],r[2]*(k[9] if len(k)>9 else 1)@Mt+np.array(k[:3]),r[3]@Mt,*r[4:])
            continue
        if r[0][:3]=='so_' and r[0] in J.get('poe',{}): # peça solta, feita na origem: lugar e direção do eixo y em 'poe', no JSON
            k=J['poe'][r[0]];b=np.array(k[3:6],float);b/=np.linalg.norm(b);e=np.array(k[6:9],float) if len(k)>6 else (np.array([1.,0,0]) if abs(b[0])<.9 else np.array([0,0,1.]));e=e-b*e.dot(b);e/=np.linalg.norm(e);Mt=np.stack([e,b,np.cross(e,b)]);r=(r[0],r[1],r[2]*(k[9] if len(k)>9 else 1)@Mt+np.array(k[:3]),r[3]@Mt,*r[4:]) # k[9]: tamanho
        if r[0]=='chama':r=(r[0],'chama',(r[2]-np.array(J['torcha']))*np.array([.84,.98,.84])+np.array(J['torcha']),r[3],np.array([1,.34,.008])+(np.array([.95,.075,.002])-np.array([1,.34,.008]))*np.clip((r[2][:,1:2]-J['torcha'][1]-.12)/.20,0,1),*r[5:]) # fogo dentro do cântaro
        if r[0] in J.get('repete',{}): # peça repetida (tijolos, folhas, cevada): a mesma nos lugares do JSON
            k=J['copa'] if r[0].startswith('palma') else (0,0,0)
            for x,y,z,g,a,b,c in J['repete'][r[0]]:
                o=poe(*r);o.location=v((x+k[0],y+k[1],z+k[2]));o.scale=(a,c,b);o.rotation_euler=(0,0,g)
            continue
        if r[0] in('peixe','queixo','nadad','peixeb','cauda'): # peixe de Jonas: feito na origem, a página põe no mar
            l=J['cauda'] if r[0]=='cauda' else J['peixe'];g=l[3];ti=0 if r[0]=='cauda' else l[4];Rx=np.array([[1,0,0],[0,math.cos(ti),-math.sin(ti)],[0,math.sin(ti),math.cos(ti)]]);Ry=np.array([[math.cos(g),0,math.sin(g)],[0,1,0],[-math.sin(g),0,math.cos(g)]]);Mt=(Ry@Rx).T
            r=(r[0],r[1],r[2]@Mt+np.array(l[:3]),r[3]@Mt,*r[4:])
        if r[0] in('ferap','ferad'):continue
        if r[0][:2]=='ov' and len(r[0])==4: # rebanho de Raquel: a mesma ovelha em cada lugar
            for k in J.get('poe',{}).get(r[0],[]): # o cordeiro no colo de Abel (grupo 5)
                b=np.array(k[3:6],float);b/=np.linalg.norm(b);e=np.array(k[6:9],float);e=e-b*e.dot(b);e/=np.linalg.norm(e);Mt=np.stack([e,b,np.cross(e,b)]);poe(r[0],r[1],r[2]*k[9]@Mt+np.array(k[:3]),r[3]@Mt,*r[4:])
            for x,z,g,e in J['rebanho']:
                for a in (J['patas'] if r[0]=='ovpe' else [(0,0,0)]):
                    o=poe(*r);o.location=v((x+e*(a[0]*math.cos(g)+a[2]*math.sin(g)),e*a[1],z+e*(-a[0]*math.sin(g)+a[2]*math.cos(g))));o.scale=(e,e,e);o.rotation_euler=(0,0,g)
            continue
        if r[0][:3]=='cst':r=(r[0],r[1],r[2]+np.array(J['cesta'])+np.array([0,.012,.01]),*r[3:]) # cesta com o menino, nas mãos de Joquebede
        if r[0]=='faixaz' and sys.argv[2:3]==['busto']: # Lázaro: no retrato as faixas já saíram da cabeça e dos ombros
            Pf,Bf=J['faixa'];ce=r[2][r[5]].mean(1);an=np.arctan2(ce[:,0],ce[:,2])+math.pi;vo=np.floor((ce[:,1]+Bf*np.sin(an+ce[:,1]*2.5))/Pf+an/(2*math.pi))-an/(2*math.pi);r=(*r[:5],r[5][vo<14.55])
        if sys.argv[2:3]==['busto'] and (r[0] in('peixe','queixo','nadad','peixeb','cauda') or (r[0]=='juncos' and sys.argv[1]=='joaobatista') or r[0] in('barcop','barcov','barcob','barcor','marp','concham','anem','lirio','portac','ferroc') or r[0][:2]=='bz' or r[0]=='galhoi'):continue # fora da foto do rosto
        poe(*r)
    olhos(J);f=J['olhos'];c=[(f[0][i]+f[1][i])/2 for i in range(3)]
    E={'corpo':((-.03,1.03,0),12,7,7.6,640,860),'rosto':((c[0]*.9,c[1]+.0,c[2]*.3),J.get('azr',16),3,2.25,640,640),'perfil':((c[0]*.5,c[1],0),80,3,2.3,520,560),'costas':((0,1.02,0),200,10,6.2,480,640),'lado':((0,1.02,0),-50,10,6.2,480,640),'alto':((0,.9,0),30,40,6.2,480,640)}
    E['busto']={'adao':((.060,1.205,.04),4,4,5.10,640,720),'eva':((.110,1.215,.0),4,4,4.95,640,720),'caim':((-.045,1.265,.04),4,4,4.80,640,720),'abel':((-.010,1.105,.04),4,5,5.45,640,720),'sete':((.130,1.115,.04),4,5,5.35,640,720),'da':((-.045,1.212,.04),4,4,5.08,640,720),'naftali':((.018,1.200,.04),4,4,5.02,640,720),'gade':((.020,1.345,.04),4,4,4.70,640,720),'aser':((-.075,1.215,.04),4,4,4.80,640,720),'benjamim':((.115,1.250,.04),4,4,4.85,640,720),'ruben':((-.020,1.415,.04),4,4,4.45,640,720),'simeao':((.0,1.345,.05),4,4,4.55,640,720),'levi':((.0,1.345,.05),4,4,4.60,640,720),'juda':((.035,1.275,.04),4,4,4.95,640,720),'issacar':((-.060,1.395,.04),4,4,4.45,640,720),'zebulom':((-.010,1.395,.04),4,4,4.30,640,720),'arao':((-.075,1.545,.03),4,4,4.40,640,720),'saul':((-.050,1.640,.03),5,4,4.55,640,720),'barnabe':((-.045,1.420,.06),4,5,4.15,640,720),'filipe':((-.040,1.405,.14),-32,4,4.25,640,720),'isaque':((.01,1.420,.0),5,4,4.42,640,720),'ismael':((.085,1.405,.03),4,4,4.28,640,720),'jaco':((.105,1.430,.03),6,4,4.15,640,720),'esau':((-.015,1.465,.03),4,5,4.05,640,720),'davi':((-.03,1.55,.03),12,4,3.75,640,720),'moises':((-.02,1.53,.03),2,4,3.75,640,720),'ester':((.0,1.52,.03),-4,4,3.75,640,720),
        'noe':((-.075,1.545,.03),4,4,3.92,640,720),'abraao':((-.03,1.555,.03),0,2,3.75,640,720),'sara':((.02,1.53,.03),4,4,3.75,640,720),
        'rebeca':((.03,1.50,.03),2,4,3.75,640,720),'jose':((.0,1.52,.03),4,4,3.80,640,720),'miria':((-.03,1.62,.03),4,3,4.15,640,720),'josue':((.03,1.52,.03),5,4,4.15,640,720),'raabe':((.045,1.50,.0),4,4,3.95,640,720),'jo':((.02,1.09,.0),4,4,4.0,640,720),'debora':((.03,1.385,.0),4,3,4.75,640,720),'gideao':((-.03,1.50,.03),3,3,4.55,640,720),'rute':((.0,1.50,.03),3,4,3.85,640,720),'ana':((.055,1.525,.02),3,4,4.10,640,720),'samuel':((-.150,1.055,.10),2,4,4.15,640,720),'abigail':((.020,1.395,.0),4,4,4.75,640,720),'salomao':((-.02,1.215,.0),4,4,4.75,640,720),'elias':((.045,1.53,.03),3,3,4.50,640,720),'eliseu':((.03,1.50,.03),3,4,4.45,640,720),'jonas':((.015,1.53,.03),3,4,4.40,640,720),'daniel':((.03,1.55,.03),3,4,4.40,640,720),'joaobatista':((.02,1.52,.03),3,4,4.40,640,720),'isabel':((-.03,1.545,.0),3,4,4.40,640,720),'maria':((.0,1.52,.02),3,4,4.40,640,720),'pedro':((.0,1.52,.03),3,4,4.40,640,720),'joao':((.0,1.60,.03),3,4,3.95,640,720),'mateus':((.0,1.68,.03),3,4,4.20,640,720),'marta':((.0,1.555,.02),3,4,3.75,640,720),'madalena':((.0,1.555,.02),3,4,3.75,640,720),'paulo':((.0,1.59,.03),3,4,3.95,640,720),'lidia':((.0,1.575,.02),3,4,3.75,640,720),'priscila':((.0,1.575,.0),3,4,3.95,640,720),'timoteo':((.0,1.58,.02),3,4,3.95,640,720),'noemi':((.02,1.50,.02),3,4,4.05,640,720),'lazaro':((.0,1.56,.02),3,4,4.0,640,720),'estevao':((.0,1.57,.02),3,4,4.0,640,720),'joquebede':((.0,1.47,.02),3,4,4.05,640,720),'raquel':((-.062,1.535,.02),3,4,3.95,640,720),'lia':((.0,1.50,.02),3,4,4.10,640,720)}[q];E['inteiro']=((-.04,1.0,0),{'davi':12,'moises':8,'ester':-6,'noe':10,'abraao':4,'sara':8,'rebeca':6,'jose':6,'miria':6,'josue':8,'raabe':6,'jo':6,'debora':8,'gideao':6,'rute':6,'ana':6,'samuel':6,'abigail':6,'salomao':6,'elias':6,'eliseu':6,'jonas':6,'daniel':6,'joaobatista':6,'isabel':6,'maria':6,'pedro':6,'joao':6,'mateus':6,'marta':6,'madalena':6,'paulo':6,'lidia':6,'priscila':6,'timoteo':6,'noemi':6,'lazaro':6,'estevao':6,'joquebede':6,'raquel':6,'lia':6}.get(q,6),8,8.3,900,1200)
    for t in tipos:
        a=E[t];foto(s,f'{os.getcwd()}/{q}_{t}.png',*a,am=int(sys.argv[3]) if len(sys.argv)>3 else 24)
