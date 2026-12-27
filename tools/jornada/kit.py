import sys,os,json,math,time
sys.path.insert(0,'/tmp/ar/esc')
import numpy as np,bpy
from mathutils import Vector
import ver
EL=math.radians(36);W=900;H=2000;S=90.0;SE,CE=math.sin(EL),math.cos(EL)
def px(x,y,z=0):return (round(W/2+S*x,1),round(H-S*(y*SE+z*CE),1))
def gy(py,z=0):"linha do chão que cai a py pixels de baixo";return (py/S-z*CE)/SE
def lin(h):
    h=h.lstrip('#');h=h if len(h)==6 else ''.join(c*2 for c in h);return np.array([((c/12.92) if c<=.04045 else ((c+.055)/1.055)**2.4) for c in (int(h[i:i+2],16)/255 for i in (0,2,4))])
C=lambda x:lin(x) if isinstance(x,str) else np.asarray(x,float)
def mix(a,b,t):t=np.asarray(t,float);return a+(b-a)*(t[...,None] if np.ndim(a)==1 and t.ndim else t)
def ss(a,b,x):t=np.clip((np.asarray(x,float)-a)/(b-a),0,1);return t*t*(3-2*t)
_T=np.random.RandomState(5).rand(64,64,64).astype(np.float32)
def nz(P):
    P=np.asarray(P,float);I=np.floor(P).astype(int);F=P-I;F=F*F*(3-2*F);x,y,z=[I[...,i]&63 for i in range(3)];X,Y,Z=(x+1)&63,(y+1)&63,(z+1)&63;a,b,c=F[...,0],F[...,1],F[...,2];L=lambda u,v,t:u+(v-u)*t
    return L(L(L(_T[x,y,z],_T[X,y,z],a),L(_T[x,Y,z],_T[X,Y,z],a),b),L(L(_T[x,y,Z],_T[X,y,Z],a),L(_T[x,Y,Z],_T[X,Y,Z],a),b),c)*2-1
def fbm(P,o=4):
    s=0;a=.5;P=np.asarray(P,float)
    for i in range(o):s=s+a*nz(P);P=P*2.03+np.array([7.1,3.3,1.7]);a*=.5
    return s
def P3(x,y,z=0):x,y=np.broadcast_arrays(x,y);return np.stack([x,y,np.broadcast_to(z,x.shape)],-1)
# ---------- materiais: cor por vértice, com relevo fino
_M={}
def mat(n,rug=.8,metal=0,bump=0,esc=8,coat=0,spec=.4,sheen=0,emit=0,sss=0,alpha=1,trans=0,ior=1.45,det=5):
    if n in _M:return _M[n]
    m=bpy.data.materials.new(n);m.use_nodes=True;t=m.node_tree;p=t.nodes['Principled BSDF'];a=t.nodes.new('ShaderNodeVertexColor');a.layer_name='cor';t.links.new(a.outputs[0],p.inputs['Base Color'])
    def s(k,x):p.inputs[k].default_value=x
    s('Roughness',rug);s('Metallic',metal);s('Coat Weight',coat);s('Coat Roughness',.06);s('Specular IOR Level',spec);s('Sheen Weight',sheen);s('Alpha',alpha);s('Transmission Weight',trans);s('IOR',ior)
    if sss:s('Subsurface Weight',sss);s('Subsurface Radius',(1,.7,.5));s('Subsurface Scale',.25)
    if emit:t.links.new(a.outputs[0],p.inputs['Emission Color']);s('Emission Strength',emit)
    if bump:
        g=t.nodes.new('ShaderNodeTexCoord');k=t.nodes.new('ShaderNodeTexNoise');k.inputs['Scale'].default_value=esc;k.inputs['Detail'].default_value=det;b=t.nodes.new('ShaderNodeBump');b.inputs['Strength'].default_value=bump;b.inputs['Distance'].default_value=.08
        t.links.new(g.outputs['Object'],k.inputs['Vector']);t.links.new(k.outputs[0],b.inputs['Height']);t.links.new(b.outputs[0],p.inputs['Normal'])
    _M[n]=m;return m
def malha(P,F,cor,m,N=None,liso=True,nome='o'):
    P=np.asarray(P,np.float32).reshape(-1,3);F=np.asarray(F,np.int32);k=F.shape[1];me=bpy.data.meshes.new(nome);me.vertices.add(len(P));me.vertices.foreach_set('co',P.ravel());me.loops.add(F.size);me.loops.foreach_set('vertex_index',F.ravel());me.polygons.add(len(F));me.polygons.foreach_set('loop_start',np.arange(0,F.size,k,dtype=np.int32));me.polygons.foreach_set('use_smooth',np.full(len(F),liso));me.update()
    c=np.asarray(cor,float);c=np.broadcast_to(c,(len(P),3));a=me.color_attributes.new('cor','FLOAT_COLOR','POINT');a.data.foreach_set('color',np.c_[np.clip(c,0,None),np.ones(len(P))].astype(np.float32).ravel())
    if N is not None:me.normals_split_custom_set_from_vertices(np.asarray(N,np.float32).reshape(-1,3))
    o=bpy.data.objects.new(nome,me);bpy.context.collection.objects.link(o);me.materials.append(m);return o
def rz(a):c,s=math.cos(a),math.sin(a);return np.array([[c,-s,0],[s,c,0],[0,0,1.]])
def ry(a):c,s=math.cos(a),math.sin(a);return np.array([[c,0,s],[0,1,0],[-s,0,c]])
def rx(a):c,s=math.cos(a),math.sin(a);return np.array([[1,0,0],[0,c,-s],[0,s,c]])
def _cubo(k):
    V=[];Sg=[];N=[];F=[];b=0;ang=np.linspace(0,1,k+1);g=[(-1,1-a) for a in ang]+[(1,a) for a in ang];n=len(g) # (sinal, 0..1 até a quina)
    for ax in range(3):
        for sg in(-1,1):
            for i,(si,ui) in enumerate(g):
                for j,(sj,uj) in enumerate(g):
                    q=np.zeros(3);d=np.zeros(3);q[ax]=sg;d[ax]=sg;u,v=(ax+1)%3,(ax+2)%3;q[u]=si;q[v]=sj;d[u]=si*math.tan(ui*math.pi/4);d[v]=sj*math.tan(uj*math.pi/4);Sg.append(q);N.append(d/np.linalg.norm(d))
            for i in range(n-1):
                for j in range(n-1):
                    f=[b+i*n+j,b+(i+1)*n+j,b+(i+1)*n+j+1,b+i*n+j+1];F.append(f if sg>0 else f[::-1])
            b+=n*n
    return np.array(Sg),np.array(N),np.array(F)
_K={}
def caixas(L,m,k=2,r=.05,cv=.10,seed=1,top=.12,suja=.0,nome='caixas'):
    """L: lista de (centro, meia-medida, rot 3x3 ou ângulo em z, cor[, r])"""
    if k not in _K:_K[k]=_cubo(k)
    Sg,N,F=_K[k];R=np.random.RandomState(seed);P=[];NN=[];Cc=[]
    for q in L:
        c,h,a,co=q[:4];rr=min(q[4] if len(q)>4 else r,min(h)*.95);A=a if isinstance(a,np.ndarray) else rz(a);p=(Sg*(np.array(h)-rr)+N*rr)@A.T+np.array(c);n=N@A.T;P.append(p);NN.append(n);co=C(co)*(1+cv*(R.rand()*2-1));z=(p[:,2]-p[:,2].min())/max(1e-3,np.ptp(p[:,2]));Cc.append(co*(1+top*n[:,2:3])*(1-suja*(1-z[:,None])))
    b=len(Sg);Fa=np.concatenate([F+i*b for i in range(len(L))]);return malha(np.concatenate(P),Fa,np.concatenate(Cc),m,np.concatenate(NN),nome=nome)
def grade(nx,ny,fx=False,fy=False):
    I=np.arange(nx*ny).reshape(ny,nx);a=I[:-1,:-1];b=I[:-1,1:];c=I[1:,1:];d=I[1:,:-1];F=[np.stack([a,b,c,d],-1).reshape(-1,4)]
    if fx:F.append(np.stack([I[:-1,-1],I[:-1,0],I[1:,0],I[1:,-1]],-1))
    if fy:F.append(np.stack([I[-1,:-1],I[-1,1:],I[0,1:],I[0,:-1]],-1))
    return np.concatenate(F)
def terreno(f,cor,m,x=(-7,7),y=(-4,42),n=(420,1150),nome='chao'):
    X,Y=np.meshgrid(np.linspace(*x,n[0]),np.linspace(*y,n[1]));Z=f(X,Y);return malha(np.stack([X,Y,Z],-1),grade(*n),cor(X,Y,Z).reshape(-1,3),m,nome=nome)
def curva(K,n=24):
    K=np.asarray(K,float);m=len(K)-1;t=np.linspace(0,m,n);i=np.minimum(t.astype(int),m-1);t=(t-i)[:,None];a,b,c,d=K[np.maximum(i-1,0)],K[i],K[i+1],K[np.minimum(i+2,m)];return .5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3)
def tubo(K,r,cor,m,n=12,lados=14,f=None,nome='tubo',cru=False,tampa=True):
    p=curva(K,n) if len(K)!=n else np.asarray(K,float);r=np.interp(np.linspace(0,1,n),np.linspace(0,1,len(r)),r) if np.ndim(r) else np.full(n,r);T=np.gradient(p,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True)+1e-9;u=np.cross(T[0],[0,0,1.]);u=np.cross(T[0],[1.,0,0]) if np.linalg.norm(u)<.1 else u;U=[]
    for t in T:u=u-t*np.dot(u,t);u/=np.linalg.norm(u);U.append(u)
    U=np.array(U);Vv=np.cross(T,U);a=np.linspace(0,2*np.pi,lados,endpoint=False);R=r[:,None]*np.ones(lados)
    if f is not None:R=f(R,np.linspace(0,1,n)[:,None],a[None])
    Q=p[:,None]+R[...,None]*(np.cos(a)[None,:,None]*U[:,None]+np.sin(a)[None,:,None]*Vv[:,None]);Q=Q.reshape(-1,3);F=grade(lados,n,fx=True)
    if tampa:
        q=len(Q);Q=np.concatenate([Q,p[:1],p[-1:]]);i=np.arange(lados);j=(i+1)%lados;F=np.concatenate([F,np.stack([np.full(lados,q),j,i,i],-1),np.stack([np.full(lados,q+1),(n-1)*lados+i,(n-1)*lados+j,(n-1)*lados+j],-1)])
    if cru:return Q,F
    F=F.copy();tri=F[:,2]==F[:,3];o=junta([(Q,F[~tri]),(Q,F[tri][:,[0,1,2,2]])] if False else [(Q,F)],cor,m,nome);return o
def _tri(F):
    F=np.asarray(F);
    if F.shape[1]==3:return F
    A=F[:,[0,1,2]];B=F[:,[0,2,3]];return np.concatenate([A,B[F[:,2]!=F[:,3]]])
def junta(L,cor,m,nome='j',N=None):
    P=[];F=[];Cc=[];b=0
    for i,q in enumerate(L):
        p,f=q[0],q[1];c=q[2] if len(q)>2 else (cor[i] if isinstance(cor,list) else cor);p=np.asarray(p).reshape(-1,3);c=c(p) if callable(c) else np.broadcast_to(C(c),(len(p),3));P.append(p);F.append(_tri(f)+b);Cc.append(c);b+=len(p)
    return malha(np.concatenate(P),np.concatenate(F),np.concatenate(Cc),m,nome=nome)
def torno(perf,n=48,o=(0,0,0),e=1,f=None):
    p=np.asarray(perf,float);a=np.linspace(0,2*np.pi,n,endpoint=False);R=p[:,0][:,None]*np.ones(n)
    if f is not None:R=f(R,p[:,1][:,None],a[None])
    return (np.stack([R*np.cos(a),R*np.sin(a),np.broadcast_to(p[:,1][:,None],R.shape)],-1)*e+np.array(o)).reshape(-1,3),grade(n,len(p),fx=True)
def esfera(n=24):
    P=[];F=[];t=np.linspace(-1,1,n);b=0
    for ax in range(3):
        for sg in(-1,1):
            A,B=np.meshgrid(np.tan(t*np.pi/4),np.tan(t*np.pi/4));q=np.zeros((n,n,3));q[...,ax]=sg;q[...,(ax+1)%3]=A;q[...,(ax+2)%3]=B;P.append((q/np.linalg.norm(q,axis=-1,keepdims=True)).reshape(-1,3));f=grade(n,n)+b;F.append(f if sg>0 else f[:,::-1]);b+=n*n
    return np.concatenate(P),np.concatenate(F)
_E={}
def rocha(seed,tam,cortes=12,suave=26,n=30,rug=.02,plana=None):
    """pedra lascada: poliedro de quinas macias. plana: altura (0..1) em que o alto é cortado reto"""
    if n not in _E:_E[n]=esfera(n)
    D,F=_E[n];R=np.random.RandomState(seed);N=R.randn(cortes,3);N/=np.linalg.norm(N,axis=1,keepdims=True);d=.78+.30*R.rand(cortes)
    if plana is not None:k=N[:,2]>.55;N[k]*=np.array([1,1,-1]);N=np.r_[N,[[0,0,1.]]];d=np.r_[d,[plana]]
    q=np.maximum(D@N.T,1e-3)/d;r=1/(np.sum(q**suave,1)+1)**(1/suave);P=D*r[:,None];P=P*(1+rug*fbm(D*3+seed,3)[:,None]);return P*np.array(tam),F
def pedras(L,m,cor,nome='pedras',n=30,claro=.28):
    Q=[]
    for i,(c,t,a,s,*x) in enumerate(L):
        p,f=rocha(s,t,n=n,plana=x[0] if x else None);p=p@rz(a).T+np.array(c);co=C(x[1] if len(x)>1 else cor);R=np.random.RandomState(s);co=co*(1+.16*(R.rand()*2-1));z=(p[:,2]-p[:,2].min())/np.ptp(p[:,2]);Q.append((p,f,co*(1-claro+2*claro*ss(0,1,z))[:,None]*(1+.22*fbm(p*2.2+s,3))[:,None]))
    return junta(Q,None,m,nome)
# folhas soltas sobre bolas: copa de árvore e arbusto
def copa(bolas,m,cores,N=2600,tam=.16,seed=3,larg=.45,nome='copa',baixo=.55,ach=1):
    R=np.random.RandomState(seed);B=np.array([(*b[0],b[1]) for b in bolas]);w=B[:,3]**2;w/=w.sum();i=R.choice(len(B),N,p=w);d=R.randn(N,3);d[:,2]=np.abs(d[:,2])*1.0-.35*R.rand(N);d/=np.linalg.norm(d,axis=1,keepdims=True);c=B[i,:3]+d*(B[i,3]*(.80+.25*R.rand(N)))[:,None]*np.array([1,1,ach])
    u=np.cross(d,R.randn(N,3));u/=np.linalg.norm(u,axis=1,keepdims=True);n=d+.55*R.randn(N,3);n-=u*np.sum(n*u,1,keepdims=True);n/=np.linalg.norm(n,axis=1,keepdims=True);v=np.cross(n,u);t=tam*(.7+.6*R.rand(N))
    T=np.array([[-1,0,0],[-.35,-1,.18],[-.35,1,.18],[0,0,-.02],[.45,-.85,.12],[.45,.85,.12],[1.1,0,-.12]]);Fq=np.array([[0,1,3],[0,3,2],[1,4,3],[3,5,2],[3,4,6],[3,6,5]])
    P=c[:,None]+t[:,None,None]*(T[None,:,0:1]*u[:,None]+T[None,:,1:2]*larg*v[:,None]+T[None,:,2:3]*n[:,None]);F=(Fq[None]+7*np.arange(N)[:,None,None]).reshape(-1,3);ca,cb=C(cores[0]),C(cores[1]);k=np.clip(.45*(d[:,2]*.5+.5)+.55*R.rand(N),0,1);co=(ca+(cb-ca)*k[:,None])[:,None]*np.array([.85,.95,.95,1,1.05,1.05,1.15])[None,:,None];zz=ss(B[:,2].min()-B[:,3].max(),B[:,2].max()+B[:,3].max(),c[:,2]);co=co*(baixo+(1-baixo)*zz)[:,None,None]
    malha(P.reshape(-1,3),F,co.reshape(-1,3),m,nome=nome)
    e,f=esfera(12);return junta([(e*b[1]*.84*np.array([1,1,ach])+np.array(b[0]),f) for b in bolas],ca*.35,m,nome+'n')
def palmeira(o,alt=3.6,inc=(.5,.2),seed=1,folhas=13,comp=1.9,verde=('#2f6a2c','#8fbf4a'),tronco='#8a6340',esc=1,cocos=None):
    R=np.random.RandomState(seed);o=np.array(o,float);ix,iy=inc;K=[o+np.array([0,0,-.1]),o+np.array([ix*.15,iy*.15,alt*.33]),o+np.array([ix*.5,iy*.5,alt*.68]),o+np.array([ix,iy,alt])]
    n=150;f=lambda R_,t,a:R_*(1+.16*(1-((t*22)%1))+.05*np.cos(a*7+t*40));p,q=tubo(K,[.25*esc,.17*esc,.135*esc,.15*esc],0,0,n=n,lados=18,f=f,cru=True);k=np.repeat(np.linspace(0,1,n),18);k=np.r_[k,0,1];c=C(tronco)*(1-.45*(((k*22)%1)))[:,None]*(1+.25*fbm(p*5,3))[:,None];junta([(p,q,c)],None,mat('casca',.9,bump=.5,esc=14))
    top=K[-1];Pp=[];Ff=[];Cc=[];b=0;ga=C(verde[0]);gb=C(verde[1])
    for i in range(folhas):
        a=2*math.pi*i/folhas*1.0+.25*R.rand()+(0 if i%2 else .2);s=(.30 if i%3 else .75)+.3*R.rand();L=comp*(.85+.3*R.rand());d=np.array([math.cos(a),math.sin(a),0]);ri=curva([top,top+d*L*.35+np.array([0,0,L*.30*s+.10]),top+d*L*.75+np.array([0,0,L*.22*s-.02]),top+d*L*1.02+np.array([0,0,-L*(.52-.40*s)])],16);T=np.gradient(ri,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True);U=np.cross(T,[0,0,1.]);U/=np.linalg.norm(U,axis=1,keepdims=True);N=np.cross(U,T)
        pp,qq=tubo(ri,[.035*esc,.028*esc,.008],0,0,n=16,lados=6,cru=True);qq=_tri(qq);Pp.append(pp);Ff.append(qq+b);Cc.append(np.broadcast_to(gb*.9,(len(pp),3)));b+=len(pp)
        m_=30;t=np.linspace(.10,.985,m_)
        for sg in(-1,1):
            x=np.stack([np.interp(t*15,range(16),ri[:,j]) for j in range(3)],1);Tt=np.stack([np.interp(t*15,range(16),T[:,j]) for j in range(3)],1);Uu=np.stack([np.interp(t*15,range(16),U[:,j]) for j in range(3)],1)*sg;Nn=np.stack([np.interp(t*15,range(16),N[:,j]) for j in range(3)],1);l=L*.46*np.sin(np.pi*(t*.86+.12))**.7*(.9+.2*R.rand(m_));w=.045*esc*(1+.4*R.rand(m_))+.012;dd=Uu*.78+Tt*.62;dd/=np.linalg.norm(dd,axis=1,keepdims=True);la=np.cross(dd,Nn);pts=[]
            for u,wi,dz in((0,.35,0),(.35,1,.05),(.7,.75,-.04),(1,0,-.26)):
                q0=x+dd*(l*u)[:,None]+Nn*(l*dz)[:,None];pts+= [q0-la*(w*wi)[:,None],q0+la*(w*wi)[:,None]]
            Q=np.stack(pts,1).reshape(-1,3);fq=np.array([[0,1,3],[0,3,2],[2,3,5],[2,5,4],[4,5,7],[4,7,6]]);Ff.append((fq[None]+8*np.arange(m_)[:,None,None]).reshape(-1,3)+b);k=(R.rand(m_)*.5+.5*t)[:,None,None]*np.array([.55,.55,.8,.8,1,1,1.15,1.15])[None,:,None];Cc.append((ga+(gb-ga)*k).reshape(-1,3));Pp.append(Q);b+=len(Q)
    malha(np.concatenate(Pp),np.concatenate(Ff),np.concatenate(Cc),mat('folha',.55,spec=.35,sss=.12),nome='palma')
    if cocos:
        e,f=esfera(10);L=[]
        for i in range(26):a=R.rand()*6.28;r=.12+.16*R.rand();L.append((e*np.array([.05,.05,.075])*esc+top+np.array([r*math.cos(a),r*math.sin(a)-.05,-.10-.38*R.rand()]),f,C(cocos)*(1+.4*R.rand())))
        junta(L,None,mat('fruto',.5))
def boneco(q,loc,ang=0,e=1.2,tira=(),tilt=-10,so=None):
    a=set(bpy.data.objects);d='/tmp/ar/esc/';J=json.load(open(d+q+'.json'))
    for r in ver.le(d+q+'.bin'):
        if r[0][:5]=='pisca' or r[0] in('risoc',) or r[0] in tira or (so and r[0] not in so):continue
        ver.poe(*r)
    ver.olhos(J);n=[o for o in bpy.data.objects if o not in a];p=bpy.data.objects.new(q,None);bpy.context.collection.objects.link(p)
    for o in n:o.parent=p
    p.location=loc;p.scale=(e,)*3;p.rotation_mode='ZXY' if False else 'XYZ';p.rotation_euler=(math.radians(tilt),0,math.radians(ang));return p
def luz(p,e,cor,r=.15,al=None,tam=None):
    if tam:
        l=bpy.data.lights.new('l','AREA');l.size=tam
    else:l=bpy.data.lights.new('l','POINT');l.shadow_soft_size=r
    l.energy=e;l.color=tuple(C(cor));o=bpy.data.objects.new('l',l);bpy.context.collection.objects.link(o);o.location=p
    if al is not None:o.rotation_euler=(Vector(al)-Vector(p)).to_track_quat('-Z','Y').to_euler()
    return o
def cena(sol=3.2,cor='#fff0d8',az=-38,elev=48,ang=4,ceu='#bcd8f5',chao='#d9c3a5',amb=.75,look='AgX - Punchy',exp=0):
    bpy.ops.wm.read_factory_settings(use_empty=True);_M.clear();s=bpy.context.scene;s.render.engine='CYCLES';s.cycles.use_denoising=True;s.cycles.denoiser='OPENIMAGEDENOISE';s.cycles.max_bounces=6;s.cycles.diffuse_bounces=3;s.cycles.glossy_bounces=3;s.cycles.transmission_bounces=6;s.cycles.caustics_reflective=False;s.cycles.caustics_refractive=False;s.cycles.sample_clamp_indirect=4;s.view_settings.view_transform='AgX' if look else 'Khronos PBR Neutral';s.view_settings.look=look or 'None';s.view_settings.exposure=exp
    w=bpy.data.worlds.new('w');s.world=w;w.use_nodes=True;t=w.node_tree;bg=t.nodes['Background'];g=t.nodes.new('ShaderNodeTexCoord');sp=t.nodes.new('ShaderNodeSeparateXYZ');mr=t.nodes.new('ShaderNodeMapRange');mr.inputs[1].default_value=-.3;mr.inputs[2].default_value=.9;mx=t.nodes.new('ShaderNodeMix');mx.data_type='RGBA';t.links.new(g.outputs['Generated'],sp.inputs[0]);t.links.new(sp.outputs[2],mr.inputs[0]);t.links.new(mr.outputs[0],mx.inputs['Factor']);mx.inputs[6].default_value=(*C(chao),1);mx.inputs[7].default_value=(*C(ceu),1);t.links.new(mx.outputs[2],bg.inputs[0]);bg.inputs[1].default_value=amb
    l=bpy.data.lights.new('sol','SUN');l.energy=sol;l.color=tuple(C(cor));l.angle=math.radians(ang);o=bpy.data.objects.new('sol',l);bpy.context.collection.objects.link(o);a=math.radians(az);e=math.radians(elev);d=Vector((math.sin(a)*math.cos(e),-math.cos(a)*math.cos(e),math.sin(e)));o.rotation_euler=(-d).to_track_quat('-Z','Y').to_euler()
    c=bpy.data.cameras.new('c');c.type='ORTHO';c.sensor_fit='HORIZONTAL';c.ortho_scale=W/S;c.clip_end=400;k=bpy.data.objects.new('c',c);bpy.context.collection.objects.link(k);yc=(H/2/S)/SE;k.location=Vector((0,yc,0))+Vector((0,-CE,SE))*90;k.rotation_euler=(math.pi/2-EL,0,0);s.camera=k;return s
def foto(s,nome,esc=.4,am=16,faixa=None,transp=False,sat=1.0):
    s.render.resolution_x=W;s.render.resolution_y=H;s.render.resolution_percentage=int(esc*100);s.cycles.samples=am;s.render.film_transparent=transp;s.render.filepath=f'/tmp/ar/out/{nome}.png';s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGBA' if transp else 'RGB';s.render.use_border=bool(faixa)
    if faixa:s.render.use_crop_to_border=True;s.render.border_min_x,s.render.border_max_x,s.render.border_min_y,s.render.border_max_y=faixa
    t=time.time();bpy.ops.render.render(write_still=True);print('FOTO',nome,'%.0fs'%(time.time()-t),sum(len(o.data.polygons) for o in bpy.data.objects if o.type=='MESH'),'faces')
# as cinco pedras de cada arena: lugares em pixels a partir de baixo
PY=[1055,1230,1405,1580,1755];PX=[[-1.55,1.35,-1.05,1.65,-.35],[1.35,-1.45,1.15,-1.60,.30]]
def lugares(i,z=.55):return [(PX[i%2][k],gy(PY[k],z),z) for k in range(5)]
def fim(s,i,nome,extra=None):
    json.dump({'pedras':[px(*p) for p in lugares(i)],**(extra or {})},open(f'/tmp/ar/out/{nome}.json','w'))
    if '-f' in sys.argv:foto(s,nome,1,int(os.environ.get('AM','80')))
    else:foto(s,nome+'_r',float(os.environ.get('ESC','.4')),int(os.environ.get('AM','14')),faixa=tuple(map(float,os.environ['FX'].split(','))) if 'FX' in os.environ else None)
def bicho(q,loc,ang=0,e=1):
    for r in ver.le('/tmp/ar/esc/'+q+'.bin'):o=ver.poe(*r);o.location=loc;o.rotation_euler=(0,0,math.radians(ang));o.scale=(e,)*3
def degraus(i,m,cor,tam=(.92,.92,.62),z=.55,seed=20,cortes=13,suave=44,extra=None):
    "as cinco pedras onde o avatar pisa: alto plano em z"
    Q=[];co=C(cor)
    for k,(x,y,zz) in enumerate(lugares(i,z)):
        p,f=rocha(seed+k*7,(1,1,1),cortes=cortes,suave=suave,n=44,plana=.62,rug=.012);p=p@rz(seed+k*1.3).T;p=p*np.array(tam)/np.array([.80,.80,.60]);p[:,2]+=z-p[:,2].max();p[:,:2]+=[x,y];h=ss(z-.55,z,p[:,2]);c=co*(.55+.55*h)[:,None]*(1+.20*fbm(p*2.6+k,4))[:,None];r=np.hypot(p[:,0]-x,(p[:,1]-y));c=c*(1+.10*ss(z-.04,z-.005,p[:,2])*ss(.9,.3,r))[:,None];Q.append((p,f,c))
    return junta(Q,None,m,'degraus')
def tufos(L,m,cores,seed=2,alt=.45,n=16,nome='tufo'):
    R=np.random.RandomState(seed);P=[];F=[];Cc=[];b=0;a0,b0=C(cores[0]),C(cores[1])
    for (x,y,z,e) in L:
        for i in range(n):
            a=R.rand()*6.28;h=alt*e*(.6+.6*R.rand());w=.030*e*(1+R.rand());l=h*(.25+.5*R.rand());d=np.array([math.cos(a),math.sin(a),0]);s=np.array([-d[1],d[0],0]);o=np.array([x,y,z])+d*.10*e*R.rand();Q=[]
            for u,wi in((0,1),(.4,.9),(.75,.55),(1,.03)):c=o+d*l*u*u+np.array([0,0,h*(u-.25*u*u)]);Q+=[c-s*w*wi,c+s*w*wi]
            P+=Q;F+=[[b+j,b+j+1,b+j+3,b+j+2] for j in(0,2,4)];k=np.array([0,0,.35,.35,.7,.7,1,1])[:,None]*(.7+.5*R.rand());Cc.append(a0+(b0-a0)*k);b+=8
    return malha(np.array(P),np.array(F),np.concatenate(Cc),m,nome=nome)
FOGO=9
def chama(o,e=1,seed=1,cor=None):
    cor=cor or (('#fff0a0','#ff8a1e','#ff3c08') if FOGO>5 else ('#ffe04a','#ff9a08','#ff5a00'))
    Q=[]
    for i,(dx,dy,h) in enumerate([(0,0,1),(.13,.05,.72),(-.13,.02,.66),(.03,-.12,.60),(-.05,.12,.8)]):
        t=np.linspace(0,1,26);r=.17*np.sin(np.pi*t**.55)**.9*(1-.2*t)*(.6+.5*h);p,f=torno(np.c_[r,t*h],18);a=p[:,2]/h;p[:,0]+=dx+.10*np.sin(a*4+i*2+seed)*a;p[:,1]+=dy+.07*np.cos(a*3+i)*a;c=mix(mix(np.tile(C(cor[0]),(len(p),1)),C(cor[1]),ss(.1,.55,a)[:,None]),C(cor[2]),ss(.5,1,a)[:,None]);Q.append((p*e+np.array(o),f,c))
    return junta(Q,None,mat('chama',.9,emit=FOGO,spec=0),'chama')
def lamparina(o,e=1,cor='#c0763f',forca=14):
    q,f=torno([(0,0),(.10,0),(.17,.035),(.19,.08),(.15,.125),(.06,.145),(0,.145)],24);b=[(q,f,C(cor))];p,g=tubo([(0,-.12,.09),(0,-.22,.11),(0,-.30,.135)],[.075,.055,.04],0,0,n=8,cru=True);b.append((p,_tri(g),C(cor)));junta([(x*e+np.array(o),y,c) for x,y,c in b],None,mat('barro',.7,bump=.2,esc=12));t=np.linspace(0,1,16);p,f=torno(np.c_[.042*np.sin(np.pi*t**.55)**.9,t*.21],12);c=mix(np.tile(C('#fff4b8'),(len(p),1)),C('#ff8a1e'),ss(.04,.2,p[:,2])[:,None]);junta([((p+np.array([0,-.30,.13]))*e+np.array(o),f,c)],None,mat('fogo',.5,emit=9));luz((o[0],o[1]-.30*e,o[2]+.42*e),forca*e*e,'#ffb060',.08)
def pote(o,e=1,cor='#b5673a',faixa=None,s=1):
    p,f=torno([(0,0),(.20,0),(.30,.12),(.36,.32),(.33,.52),(.20,.68),(.15,.76),(.17,.84),(.21,.87),(.17,.88),(.12,.80),(.10,.6),(0,.6)],32,o,e);z=(p[:,2]-o[2])/e;c=np.tile(C(cor),(len(p),1))*(.75+.4*ss(0,.9,z))[:,None]
    if faixa:c[(z>.38)&(z<.47)]=C(faixa)
    c[(z>.55)&(np.hypot(p[:,0]-o[0],p[:,1]-o[1])<.145*e)]*=.15;return junta([(p,f,c)],None,mat('barro',.7,bump=.2,esc=12))
def espuma(P,r,seed=1,m=None,cor='#ffffff',nome='espuma'):
    "bolhas soltas, para crista de onda"
    e,f=esfera(7);R=np.random.RandomState(seed);P=np.asarray(P,float);rr=np.asarray(r)*np.ones(len(P));Q=(e[None]*rr[:,None,None]*np.array([1,1,.8])+P[:,None]);F_=(f[None]+len(e)*np.arange(len(P))[:,None,None]).reshape(-1,4);c=C(cor)*(.86+.14*R.rand(len(P)))[:,None];return malha(Q.reshape(-1,3),F_,np.repeat(c,len(e),0),m or mat('espuma',.45,sss=.35,spec=.4),nome=nome)
def peixe(o,e,ang,cores=('#ff8a3c','#ffd9a0'),incl=0,m=None,torce=.25):
    p,f=esfera(20);x=p[:,0];q=p*np.array([.62,.17,.30]);q[:,1]*=(1-.35*ss(0,-1,x));q[:,2]*=(1-.55*ss(.1,-1,x)*1.0);q[:,2]+=.02*x;c=mix(np.tile(C(cores[1]),(len(p),1)),C(cores[0]),ss(-.5,.25,p[:,2])[:,None]);fx=(np.abs(((x*2.6+10)%1)-.5)<.17)&(np.abs(x)<.72);c[fx]=C(cores[0])*.45;L=[(q,f,c)]
    for sg in(1,-1):t=p*np.array([.20,.035,.10])@ry(sg*.75).T+np.array([-.76,0,sg*.13]);L.append((t,f,C(cores[0])))
    t=p*np.array([.24,.03,.13])@ry(-.25).T+np.array([-.02,0,.30]);L.append((t,f,C(cores[0])*.8));t=p*np.array([.13,.025,.07])@ry(.7).T+np.array([.02,-.17,-.06]);L.append((t,f,C(cores[0])*.8))
    for sg in(1,-1):L.append((p*.055+np.array([.40,sg*.115,.05]),f,C('#fff')));L.append((p*.036+np.array([.425,sg*.142,.055]),f,C('#080808')))
    out=[]
    for a,b,c in L:a=a.copy();w=torce*np.minimum(a[:,0],.2)**2;a[:,1]+=w;out.append(((a@ry(incl).T)@rz(ang).T*e+np.array(o),b,c))
    return junta(out,None,m or mat('peixe',.28,coat=.5,spec=.5),'peixe')
def coral(o,e,cor,seed=1,m=None):
    R=np.random.RandomState(seed);L=[]
    def ramo(p,d,l,r,n):
        q=p+d*l;t,f=tubo([p,p+d*l*.5+R.randn(3)*.05*l,q],[r,r*.85,r*.72],0,0,n=7,lados=9,cru=True);s,g=esfera(6);k=ss(0,1.5,t[:,2]);L.append((t,_tri(f),C(cor)*(.55+.7*k)[:,None]));s=s*r*.86+q;L.append((s,_tri(g),C(cor)*(.6+.75*ss(0,1.5,s[:,2]))[:,None]))
        if n:
            for i in range(2 if R.rand()<.6 else 3):v=d+R.randn(3)*np.array([.75,.5,.25]);v[2]=abs(v[2])*.7+.45;v/=np.linalg.norm(v);ramo(q,v,l*.80,r*.80,n-1)
    ramo(np.zeros(3),np.array([0,0,1.]),.34,.115,4);return junta([(a*e+np.array(o),b,c) for a,b,c in L],None,m or mat('coral',.6,bump=.25,esc=40,sss=.15),'coral')
def alga(o,h,cor=('#1c5a3c','#7fc65a'),seed=1,n=6):
    R=np.random.RandomState(seed);P=[];F=[];Cc=[];b=0
    for i in range(n):
        a=R.rand()*6.28;q=np.array(o,float)+np.array([.16*math.cos(a),.12*math.sin(a),0]);hh=h*(.55+.6*R.rand());t=np.linspace(0,1,18);x=q[0]+.16*np.sin(t*7+a*3)*t+.10*t*math.cos(a);y=q[1]+.10*np.cos(t*6+a)*t;z=q[2]+t*hh;w=.075*np.sin(np.pi*np.clip(t*.92+.08,0,1))**.6*(.8+.5*R.rand());g=a+t*2.4;l=np.stack([x-w*np.cos(g)*.9,y-w*np.sin(g),z],1);r=np.stack([x+w*np.cos(g)*.9,y+w*np.sin(g),z],1);P+=[l,r];I=np.arange(17);F.append(np.stack([b+I,b+18+I,b+19+I,b+1+I],1));Cc.append(np.tile(C(cor[0])+(C(cor[1])-C(cor[0]))*t[:,None],(2,1)));b+=36
    return malha(np.concatenate(P),np.concatenate(F),np.concatenate(Cc),mat('folha',.55,spec=.35,sss=.12),nome='alga')
def estrelamar(o,e,ang,cor):
    p,f=esfera(26);a=np.arctan2(p[:,1],p[:,0]);r=.42+.58*(np.cos(5*(a+ang))*.5+.5)**1.6;h=np.hypot(p[:,0],p[:,1]);q=p*np.stack([r,r,.26*(1-.5*h)],1);k=.02*np.sin(p[:,0]*40)*np.sin(p[:,1]*40);q[:,2]+=k;return junta([(q*e+np.array(o),f,C(cor)*(1+6*k)[:,None])],None,mat('coral',.6,bump=.25,esc=40,sss=.15),'estrelam')
def concha(o,e,ang,cor='#ffe1cf'):
    U,V=np.meshgrid(np.linspace(-1,1,60),np.linspace(0,1,20));r=V;x=r*np.sin(U*1.15);y=r*np.cos(U*1.15)-.4;z=.36*np.sin(np.pi*(V*.62+.05))*(1-.35*U*U)+.028*np.cos(U*26)*V;c=C(cor)*(.72+.35*(np.cos(U*26)*.5+.5)*V)[...,None];return malha((np.stack([x,y,z],-1).reshape(-1,3)@rz(ang).T)*e+np.array(o),grade(60,20),c.reshape(-1,3),mat('coral',.6,bump=.25,esc=40,sss=.15))
def capim(P,m,cores,alt=.28,seed=1,larg=.022,nome='capim'):
    "lâminas de capim, uma por ponto (x, y, z)"
    P=np.asarray(P,float);n=len(P);R=np.random.RandomState(seed);a=R.rand(n)*6.28;h=alt*(.5+.8*R.rand(n));w=larg*(.7+.8*R.rand(n));l=h*(.2+.55*R.rand(n));d=np.stack([np.cos(a),np.sin(a),0*a],1);s=np.stack([-np.sin(a),np.cos(a),0*a],1);Q=[]
    for u,wi in((0,1),(.45,.85),(.8,.5),(1.05,.03)):c=P+d*(l*u*u)[:,None];c[:,2]+=h*(u-.22*u*u);Q+=[c-s*(w*wi)[:,None],c+s*(w*wi)[:,None]]
    Q=np.stack(Q,1);F=np.array([[0,1,3,2],[2,3,5,4],[4,5,7,6]]);F=(F[None]+8*np.arange(n)[:,None,None]).reshape(-1,4);ca,cb=C(cores[0]),C(cores[1]);k=np.array([0,0,.4,.4,.8,.8,1,1])[None]*(.6+.6*R.rand(n))[:,None];return malha(Q.reshape(-1,3),F,(ca+(cb-ca)*k[...,None]).reshape(-1,3),m,nome=nome)
def flores(P,cores,e=.07,seed=1,alt=.22):
    R=np.random.RandomState(seed);f0,g=esfera(5);L=[];hs=[]
    for i,p in enumerate(P):
        h=alt*(.7+.6*R.rand());c=np.array(p)+np.array([0,0,h]);k=C(cores[i%len(cores)])
        for j in range(5):a=j*1.2566+i;L.append((f0*np.array([.62,.42,.20])*e@rz(a).T+c+np.array([math.cos(a),math.sin(a),0])*e*.8,g,k))
        L.append((f0*e*.42+c+np.array([0,0,e*.15]),g,C('#ffd84a')));hs.append((*p,))
    junta(L,None,mat('petala',.55,sss=.2),'flores');capim(np.repeat(np.array(hs),4,0),mat('folha',.55,spec=.35,sss=.12),('#2f6a2c','#7fae45'),alt*1.1,seed)
def muro(K,h,bl=(.30,.24,.155),esp=.55,cor=('#c99a62','#d9b07a','#b98850'),seed=1,ameias=True,z0=0,m=None,fecha=False,nome='muro',falta=None,alt2=None):
    "muro de blocos ao longo de uma curva; falta(s, z) tira blocos"
    R=np.random.RandomState(seed);p=curva(K,400);d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))];Lt=d[-1];L=[];nc=int(h/(bl[2]*2));at=lambda s:np.array([np.interp(s,d,p[:,i]) for i in range(3)])
    def pr(s):a=at(min(Lt,s+.05))-at(max(0,s-.05));return math.atan2(a[1],a[0])
    for j in range(nc):
        n=int(Lt/(bl[0]*2));
        for i in range(n):
            s=(i+.5+(.5 if j%2 else 0))*Lt/n
            if s>Lt+.01:continue
            z=z0+(j+.5)*bl[2]*2
            if falta and falta(s/Lt,z):continue
            o=at(min(s,Lt));a=pr(min(s,Lt));q=np.array([-math.sin(a),math.cos(a),0])
            for sg in(-1,1):
                if sg==1 and j<nc-1:continue
                L.append((o+q*sg*(esp/2-bl[1])*1+np.array([0,0,z+.0])+q*R.uniform(-.018,.018),(bl[0]*.985*R.uniform(.92,1),bl[1],bl[2]*.97),a+R.uniform(-.02,.02),cor[R.randint(len(cor))]))
    n=int(Lt/.25)
    for i in range(n):
        s=(i+.5)*Lt/n;o=at(s);zz=nc*bl[2]*2
        if falta and falta(s/Lt,z0+zz*.6):continue
        L.append((o+np.array([0,0,z0+zz/2-.04]),(.14,esp/2-.06,zz/2-.02),pr(s),cor[0],.01))
        L.append((o+np.array([0,0,z0+zz-.0]),(.135,esp/2+.03,.045),pr(s),cor[1]))
    if ameias:
        n=int(Lt/.62)
        for i in range(n):
            s=(i+.5)*Lt/n
            if falta and falta(s/Lt,z0+h):continue
            o=at(s);a=pr(s);q=np.array([-math.sin(a),math.cos(a),0]);L.append((o-q*(esp/2-.10)+np.array([0,0,z0+nc*bl[2]*2+.21]),(.185,.12,.20),a,cor[1],.05))
    return caixas(L,m or mat('tijolo',.9,bump=.45,esc=9,spec=.2),r=.035,cv=.16,seed=seed,suja=.12,nome=nome)
def casa(o,t,ang=0,cor='#e2bf8c',seed=1,porta=True,janelas=2,enf=0,acesa=False,toldo=None,escada=False,m=None,borda='#d2a872',cupula=False,madeira='#6b4527'):
    "casa de telhado plano: o = canto do chão no meio da frente; t = largura, fundo, altura"
    R=np.random.RandomState(seed);o=np.array(o,float);w,d,h=t;Rz=rz(ang);W_=lambda x,y,z:np.array([x,y,z])@Rz.T+o;m=m or mat('reboco',.92,bump=.38,esc=5,spec=.15);B=[(W_(0,d/2,h/2-.1),(w/2,d/2,h/2+.1),ang,cor,.07)]
    for sx,sy,hx,hy in((0,.04,w/2+.03,.06),(0,d-.04,w/2+.03,.06),(-w/2+.03,d/2,.06,d/2+.03),(w/2-.03,d/2,.06,d/2+.03)):B.append((W_(sx,sy,h+.03),(hx*1.02 if hx<.1 else hx,hy*1.02 if hy<.1 else hy,.085),ang,borda,.035))
    caixas(B,m,r=.07,cv=.05,seed=seed,suja=.16);D=[];E=[];nv=int(w/.32)
    for i in range(nv):D.append((W_(-w/2+w*(i+.5)/nv,-.09,h-.20),(.038,.12,.038),ang,madeira,.02))
    px_=[];pw=.20
    if porta:xp=(-.22 if janelas else 0)*w+R.uniform(-.05,.05);E.append((W_(xp,-.004,.36),(pw,.02,.40),ang,'#ffb04a' if acesa else '#3a2416',.02));D+= [(W_(xp-pw-.04,-.03,.38),(.045,.05,.42),ang,madeira,.015),(W_(xp+pw+.04,-.03,.38),(.045,.05,.42),ang,madeira,.015),(W_(xp,-.03,.82),(pw+.12,.055,.05),ang,madeira,.015)];px_.append(xp)
    vs=[(.24*w,h*.60 if h<1.5 else .62)]+([(-.20*w,h-.52),(.26*w,h-.52)] if h>1.5 else [])
    for x,z in vs[:janelas+1] if janelas else []:E.append((W_(x,-.004,z),(.105,.02,.13),ang,'#ffb04a' if acesa else '#2f2018',.02));D+=[(W_(x,-.03,z-.155),(.15,.05,.028),ang,madeira,.01),(W_(x,-.03,z+.155),(.15,.05,.028),ang,madeira,.01),(W_(x,-.012,z),(.012,.02,.13),ang,madeira,.005)]
    if porta and not acesa:
        for i in range(4):D.append((W_(px_[0]-pw+.05+i*.10,-.018,.36),(.045,.016,.37),ang,madeira,.01))
    if E:caixas(E,mat('acesa',.6,emit=2.6) if acesa else mat('escuro',.95),r=.01)
    caixas(D,mat('pau',.75,bump=.3,esc=10),r=.01,cv=.18,seed=seed)
    if toldo:
        n,q=26,10;U,V=np.meshgrid(np.linspace(-1,1,n),np.linspace(0,1,q));X=(px_[0] if px_ else 0)+U*w*.30;Y=-.02-V*.62;Z=1.10-.34*V-.05*np.sin(np.pi*V)*np.cos(U*3)+.02*np.sin(U*9)*V;c=np.where((((U*.5+.5)*6)%2<1)[...,None],C(toldo[0]),C(toldo[1]));P=np.stack([X,Y,Z],-1).reshape(-1,3)@Rz.T+o;malha(P,grade(n,q),c.reshape(-1,3),mat('tecido',.92,bump=.35,esc=26,sheen=.3,spec=.15));x0=px_[0] if px_ else 0
        for sg in(-1,1):tubo([W_(x0+sg*w*.28,-.62,-.05),W_(x0+sg*w*.28,-.62,.4),W_(x0+sg*w*.28,-.62,.78)],.024,C(madeira),mat('pau'),n=5,lados=8)
    if escada:
        L=[];n=int(h/.15)
        for i in range(n):L.append((W_(w/2+.17,.12+i*(d-.3)/n,(i+.5)*h/n/1-.02-h/n*i/2),(.17,(d-.2)/n/1.6,(i+1)*h/n/2),ang,borda,.02))
        caixas(L,m,r=.02,cv=.05)
    if enf==1: # pano sobre estacas no terraço
        n,q=24,16;U,V=np.meshgrid(np.linspace(-1,1,n),np.linspace(-1,1,q));Z=h+.72-.10*(1-U*U)*(1-V*V)+.10*V;c=np.where((((U*.5+.5)*7)%2<1)[...,None],C(['#c8452f','#1f6f8a','#d8912c','#6a4a9a'][seed%4]),C('#f6e6c4'));P=np.stack([U*w*.36,d*.52+V*d*.30,Z],-1).reshape(-1,3)@Rz.T+o;malha(P,grade(n,q),c.reshape(-1,3),mat('tecido',.92,bump=.35,esc=26,sheen=.3,spec=.15))
        for sx in(-1,1):
            for sy in(-1,1):tubo([W_(sx*w*.35,d*.52+sy*d*.29,h),W_(sx*w*.35,d*.52+sy*d*.29,h+.4),W_(sx*w*.35,d*.52+sy*d*.29,h+.74+.10*sy)],.022,C(madeira),mat('pau'),n=4,lados=8)
    if enf==2: # vasos com plantas
        for i in range(3):x_,y_=(-.30+.30*i)*w,d*(.35+.25*(i%2));pote(W_(x_,y_,h+.01),.34,'#b5673a');copa([(W_(x_,y_,h+.42),.17)],mat('folha',.55,spec=.35,sss=.12),('#355f22','#a5c84e'),160,.075,seed+i)
    if enf==3: # roupa no varal
        for sx in(-1,1):tubo([W_(sx*w*.38,d*.5,h),W_(sx*w*.38,d*.5,h+.3),W_(sx*w*.38,d*.5,h+.62)],.022,C(madeira),mat('pau'),n=4,lados=8)
        tubo([W_(-w*.38,d*.5,h+.60),W_(0,d*.5,h+.54),W_(w*.38,d*.5,h+.60)],.010,C('#d8c39a'),mat('corda',.9),n=8,lados=6)
        for i in range(3):n,q=10,10;U,V=np.meshgrid(np.linspace(-1,1,n),np.linspace(0,1,q));P=np.stack([(-.5+.5*i)*w*.5+U*w*.105,d*.5-.02+.03*np.sin(U*4+i)*V,h+.555-V*(.36+.06*(i%2))],-1).reshape(-1,3)@Rz.T+o;malha(P,grade(n,q),C(['#e8553c','#3a8fb0','#f3e6cc','#e8b03c'][(i+seed)%4]),mat('tecido',.92,bump=.35,esc=26,sheen=.3,spec=.15))
    if enf==4: # potes e almofadas
        for i in range(3):pote(W_((-.28+.2*i)*w,d*(.62-.16*(i%2)),h+.01),.40-.06*i,['#b5673a','#8a4f30','#c9854c'][i])
    if cupula:p,f=torno([(0,.0),(w*.33,0),(w*.335,.05),(w*.31,.18),(w*.24,.32),(w*.13,.41),(0,.45)],36);z=p[:,2];p=(p+np.array([0,d/2,h+.02]))@Rz.T+o;junta([(p,f,C(cor)*(.9+.25*z)[:,None])],None,m)
def shofar(o,e,ang,incl=.5,cor=('#5a3a22','#e9d3a6')):
    t=np.linspace(0,1,40);K=np.stack([-.9+1.45*t,0*t,.10+.02*t+.95*np.clip(t-.35,0,1)**1.7*1.6],1);r=.045+.17*t**2.0;f=lambda R_,u,a:R_*(1+.05*np.sin(u*60)*u+.10*np.cos(a*2))*np.where(u>.97,1.10,1);p,q=tubo(K,r,0,0,n=40,lados=20,f=f,cru=True,tampa=False);k=np.repeat(t,20);c=mix(np.tile(C(cor[0]),(len(p),1)),C(cor[1]),ss(.05,.75,k+.1*nz(p*6))[:,None]);c=np.where(((np.abs(k-.12)<.02)|(np.abs(k-.80)<.018))[:,None],C('#d9a03a'),c);g,h=tubo(K[::-1]+np.array([0,0,.012]),(r*.86)[::-1],0,0,n=40,lados=20,cru=True,tampa=False);j=np.repeat(t[::-1],20);d=C('#2a170c')*(1+.8*j)[:,None];X=lambda a:(a@ry(-incl*0).T@rz(ang).T)*e+np.array(o);return junta([(X(p),q,c),(X(g),h[:,::-1],d)],None,mat('chifre',.32,coat=.4),'shofar')
def arca(o,e=1,ang=0):
    "arca da aliança: caixa de ouro, argolas, varas e dois querubins (Êx 25)"
    o=np.array(o,float);X=lambda x,y,z:np.array([x,y,z])*e@rz(ang).T+o;G=mat('ouro2',.30,metal=.72,bump=.10,esc=14);c='#ffbe3c';B=[(X(0,0,.62),(.80*e,.46*e,.44*e),ang,c,.04*e)]
    for z,h,x in((.20,.05,.86),(1.04,.05,.86),(1.12,.045,.90)):B.append((X(0,0,z),(x*e,(x-.34)*e,h*e),ang,c,.03*e))
    for sx in(-1,1):
        for sy in(-1,1):B.append((X(sx*.72,sy*.38,.08),(.09*e,.09*e,.10*e),ang,c,.03*e))
        B.append((X(sx*.42,-.465,.62),(.30*e,.02*e,.27*e),ang,'#ffe08a',.02*e))
    caixas(B,G,r=.03,cv=.03)
    for sy in(-1,1):tubo([X(-1.75,sy*.56,.36),X(0,sy*.56,.36),X(1.75,sy*.56,.36)],.052*e,C(c),G,n=10,lados=12);[junta([(torno([(.075,.0),(.10,.03),(.13,0),(.10,-.03),(.075,0)],20)[0]@rx(0).T@ry(math.pi/2).T*e+X(sx*.70,sy*.56,.36),torno([(.075,.0),(.10,.03),(.13,0),(.10,-.03),(.075,0)],20)[1],C(c))],None,G) for sx in(-1,1)]
    s,f=esfera(20);L=[]
    for sg in(-1,1):
        q=lambda p:(p*e)@rz(ang).T+o
        L.append((q(s*np.array([.13,.13,.24])@ry(-sg*.35).T+np.array([sg*.52,0,1.36])),f));L.append((q(s*np.array([.10,.10,.115])+np.array([sg*.38,-.02,1.66])),f))
        for sy in(-1,1):
            n,m_=24,14;U,V=np.meshgrid(np.linspace(0,1,n),np.linspace(-1,1,m_));lg=.17*np.sin(np.pi*(U*.80+.12))**.7;x=sg*(.62-.60*U);z=1.46+.52*np.sin(U*2.1)*1-.25*U**2+V*lg*.9;y=sy*(.10+.16*U)+.03*V+.012*np.cos(V*18);z=z+.02*np.cos(U*26)*V;L.append((q(np.stack([x,y,z],-1).reshape(-1,3)),grade(n,m_)))
    junta(L,c,G,'querubins')
def bandeira(o,h,cor,ang=0,cor2='#f0c060',larg=.5):
    o=np.array(o,float);tubo([o,o+[0,0,h*.5],o+[0,0,h]],.03,C('#6b4527'),mat('pau',.75,bump=.3,esc=10),n=5,lados=8);n,m=24,14;U,V=np.meshgrid(np.linspace(0,1,n),np.linspace(0,1,m));P=np.stack([U*larg,-.05*np.sin(U*7)*U,h-.03-V*h*.42*(1-.0*U)-.12*U*np.abs(V-.0)*0-np.where(V>.0,0,0)],-1).reshape(-1,3);co=np.where(((V>.86)|(V<.10)|(U>.9))[...,None],C(cor2),C(cor));malha(P@rz(ang).T+o,grade(n,m),co.reshape(-1,3),mat('tecido',.92,bump=.35,esc=26,sheen=.3,spec=.15))
FO=lambda:mat('folha',.55,spec=.35,sss=.12)
def cedro(o,h,seed=1,cores=('#1f4a2c','#5f9a4a'),e=1):
    R=np.random.RandomState(seed);o=np.array(o,float);tubo([o+[0,0,-.1],o+[.05,0,h*.5],o+[0,0,h*.96]],[.20*e,.13*e,.05*e],C('#6a4a32'),mat('casca',.9,bump=.5,esc=14),n=12);B=[]
    for i in range(7):
        t=i/6;z=h*(.26+.70*t);r=h*.40*(1-t*.84)
        for j in range(max(1,int(5-4*t))):a=j*2*math.pi/max(1,int(5-4*t))+i*1.3+R.rand()*.5;B.append((o+np.array([math.cos(a)*r*.55,math.sin(a)*r*.55,z+.08*R.randn()]),r*.50+.10))
    copa(B,FO(),cores,int(3400*e),.12,seed,.30,ach=.24)
def cipreste(o,h,seed=1,cores=('#1f4a2c','#5f8f45')):
    o=np.array(o,float);tubo([o+[0,0,-.1],o+[0,0,.3],o+[0,0,.6]],.09,C('#6a4a32'),mat('casca',.9,bump=.5,esc=14),n=5);copa([(o+np.array([0,0,h*(.16+.80*t)]),h*.135*(math.sin(math.pi*(t*.80+.16))**.8)) for t in np.linspace(0,1,9)],FO(),cores,2600,.11,seed,.28,ach=1.5)
def arvore(o,h,r,seed=1,cores=('#3a5a2a','#a9c060'),frut=None,tronco='#7a5a3e',N=2600,tam=.12):
    R=np.random.RandomState(seed);o=np.array(o,float);tubo([o+[0,0,-.1],o+[.10*R.randn(),.06*R.randn(),h*.4],o+[.12*R.randn(),0,h*.85]],[.17,.12,.10],C(tronco),mat('casca',.9,bump=.5,esc=14),n=12,f=lambda R_,u,a:R_*(1+.12*np.cos(a*4+u*9)));B=[(o+np.array([0,0,h]),r)]
    for i in range(6):a=i*1.047+R.rand()*.5;B.append((o+np.array([math.cos(a)*r*.72,math.sin(a)*r*.72,h-.05+.35*r*R.randn()*.6]),r*.62))
    copa(B,FO(),cores,N,tam,seed,.36)
    if frut:
        e,f=esfera(9);L=[]
        for i in range(26):b=B[R.randint(len(B))];d=R.randn(3);d[1]=-abs(d[1]);d[2]*=.6;d/=np.linalg.norm(d);L.append((e*.062+b[0]+d*b[1]*1.02,f,C(frut)*(1+.3*R.rand())))
        junta(L,None,mat('fruto',.35,coat=.3))
def discos(i,cor,aro,r=.93,z=.55,m=None,ma=None,gema=None):
    "degraus redondos e polidos, com aro"
    L=[];A=[];G=[]
    for k,(x,y,zz) in enumerate(lugares(i,z)):
        p,f=torno([(0,0),(r*1.14,0),(r*1.14,.13),(r*1.05,.17),(r*1.05,.30),(r,.34),(r,z-.035),(r-.035,z)]+[(r*(1-j/14),z) for j in range(1,15)],72,(x,y,0));c=C(cor)*(1+.16*fbm(p*np.array([1.4,3.5,2])+k*3,5)-.20*ss(.06,.0,np.abs(fbm(p*np.array([1.1,2.0,1])+k*7,4))))[:,None];L.append((p,f,c))
        for R_,q in((r*1.055,.235),(r*.80,z+.004)):p,f=torno([(R_-.035,q-.02),(R_-.02,q+.022),(R_+.02,q+.022),(R_+.035,q-.02)],72,(x,y,0));A.append((p,f,C(aro)))
        if gema:
            e,f=esfera(10)
            for j in range(12):a=j*math.pi/6;A.append((torno([(.095,-.02),(.095,.03),(.070,.05)],14,(x+r*1.10*math.cos(a),y+r*1.10*math.sin(a),.15))+(C(aro),)));G.append((e*np.array([.075,.075,.055])+np.array([x+r*1.10*math.cos(a),y+r*1.10*math.sin(a),.185]),f,C(gema[j%len(gema)])))
    junta(L,None,m or mat('marmore',.16,coat=.6,spec=.5),'discos');junta(A,None,ma or mat('ouro2',.30,metal=.72,bump=.10,esc=14))
    if G:junta(G,None,mat('gema',.06,coat=1,spec=.7,sss=.2))
def piso(x,y,t,cor,m,seed=1,folga=.018,z=0,h=.06,cv=.10,vao=lambda X,Y:False,desloca=True):
    R=np.random.RandomState(seed);L=[];nx=int((x[1]-x[0])/t[0]);ny=int((y[1]-y[0])/t[1])
    for j in range(ny):
        for i in range(-1,nx+1):
            X=x[0]+(i+.5+(.5 if (j%2 and desloca) else 0))*t[0];Y=y[0]+(j+.5)*t[1]
            if vao(X,Y):continue
            L.append(((X,Y,z-h/2+R.uniform(-.008,.008)),(t[0]/2-folga,t[1]/2-folga,h/2),0,cor[R.randint(len(cor))]))
    return caixas(L,m,k=1,r=.02,cv=cv,seed=seed,nome='piso')
def pomba(o,e=1,ang=0,cor='#ffffff',voa=False):
    s,f=esfera(12);L=[(s*np.array([.19,.105,.105])@ry(-.25).T+[0,0,.17],f,C(cor)),(s*.068+np.array([.17,0,.285]),f,C(cor)),(s*np.array([.038,.014,.014])+np.array([.245,0,.275]),f,C('#f0a03c')),(s*np.array([.15,.055,.018])@ry(.12).T+[-.25,0,.12],f,C(cor)*.9)]
    for sg in(-1,1):
        L.append((s*.011+np.array([.205,sg*.052,.30]),f,C('#101010')));L.append((s*np.array([.012,.012,.05])+np.array([.02,sg*.04,.05]),f,C('#e8704a')))
        w=s*np.array([.085,.26,.016]) if voa else s*np.array([.17,.028,.075]);L.append(((w@rx(sg*.45).T+np.array([-.01,sg*.27,.27])) if voa else (w@ry(-.18).T+np.array([-.05,sg*.095,.185])),f,C(cor)*.94))
    return junta([(a@rz(ang).T*e+np.array(o),b,c) for a,b,c in L],None,mat('pena',.7,sss=.15),'pomba')
def pecas(q,so,loc,ang=0,e=1.2):
    "partes soltas de um personagem (o jumento de Abigail, por exemplo), centradas no chão"
    A=[r for r in ver.le('/tmp/ar/esc/'+q+'.bin') if r[0] in so];P=np.concatenate([r[2] for r in A]);c=(P.min(0)+P.max(0))/2;c[1]=P[:,1].min();p=bpy.data.objects.new(q+'p',None);bpy.context.collection.objects.link(p)
    for r in A:o=ver.poe(r[0],r[1],r[2]-c,*r[3:]);o.parent=p
    p.location=loc;p.scale=(e,)*3;p.rotation_euler=(0,0,math.radians(ang));return p
def onda(X,Y,a=1,s=0):return a*(.05*np.sin(X*1.9+Y*1.1+2*nz(P3(X*.4,Y*.4,1+s))+s)+.035*np.sin(-X*2.4+Y*2.7+1.5*nz(P3(X*.6,Y*.6,3+s)))+.018*np.sin(X*5.2+Y*4.1+2*nz(P3(X*1.1,Y*1.1,5+s))))
def veias(X,Y,e=1,s=0):
    "linhas claras de luz na água"
    u=X*e+.9*nz(P3(X*e*.9,Y*e*.9,2+s));v=Y*e*.8+.9*nz(P3(X*e*.9,Y*e*.9,8+s));a=np.abs(nz(P3(u,v,3+s)));b=np.abs(nz(P3(u*1.0+5,v*1.0+3,9+s)));return np.maximum(ss(.075,.0,a),ss(.055,.0,b)*.8)
def casco(o,L=2.4,B=.92,H=.95,ang=0,cor='#9a6236',cor2='#6a3f22',incl=(0,0),n=90,m=30,faixa='#c8452f',tab=7,proa=.62):
    "casco de madeira; devolve a função que leva do barco para o mundo"
    R3=rz(ang)@ry(incl[0])@rx(incl[1]);X=lambda p:np.asarray(p,float)@R3.T+np.array(o);u=np.linspace(-1,1,n);b=B*np.clip(1-np.abs(u)**2.7,0,1)**.62+.02;k=-.32+.42*np.abs(u)**3.2;s_=H*.62+proa*np.abs(u)**2.6*np.where(u>0,1,.72);t=np.linspace(-1,1,2*m);U,T=np.meshgrid(u,t);bb=b[None];kk=k[None];sk=s_[None];a=np.abs(T);y=np.sign(T)*bb*np.sin(a*math.pi/2)**.62;z=kk+(sk-kk)*(a**1.55);xx=U*L*(1+.07*a)
    st=(a*tab)%1;ou=1+.030*(1-st)
    P=np.stack([xx,y*ou,z],-1);c=mix(np.broadcast_to(C(cor2),(*U.shape,3)),C(cor),(.25+.75*ss(0,.25,st))[...,None])*(1+.25*fbm(np.stack([xx*2.2,a*30,0*a],-1),3))[...,None]
    if faixa:c=np.where((a>.86)[...,None],C(faixa),c)
    M=mat('casco',.55,bump=.22,esc=9,spec=.4,coat=.15);malha(X(P.reshape(-1,3)),grade(n,2*m)[:,::-1],c.reshape(-1,3),M,nome='casco');Pi=np.stack([xx*.965,y*.90,np.maximum(z+.07,-.02)],-1);ci=mix(np.broadcast_to(C(cor2),(*U.shape,3)),C(cor),(.35+.3*(np.sin(U*60)>0))[...,None])*.95;malha(X(Pi.reshape(-1,3)),grade(n,2*m),ci.reshape(-1,3),M,nome='cascod')
    for sg in(-1,1):e=np.stack([u*L*1.07,sg*b*1.0,s_+.02],1);tubo(X(e),.062,C(cor)*1.15,M,n=n,lados=10)
    L_=[]
    for q in np.linspace(-.62,.62,5):w=float(np.interp(q,u,b));L_.append((X([q*L,0,H*.42]),(.10,w*.93,.03),R3,C(cor)*1.1))
    caixas(L_,M,r=.02);return X
def rede(X,w,h,nx=16,ny=9,cor='#efe0b8',r=.011,pende=.25):
    "rede de pesca presa em cima; X leva (u, v) para o mundo"
    L=[]
    for i in range(nx+1):p,f=tubo([X(i/nx,v) for v in np.linspace(0,1,8)],r,0,0,n=16,lados=5,cru=True,tampa=False);L.append((p,f))
    for j in range(ny+1):p,f=tubo([X(u,j/ny) for u in np.linspace(0,1,10)],r if j else r*2.2,0,0,n=26,lados=5,cru=True,tampa=False);L.append((p,f))
    return junta(L,cor,mat('corda',.9),'rede')
def cesto(o,e=1,cor='#c99a55',peixes=0,seed=1):
    f=lambda r,z,a:r*(1+.035*np.sign(np.sin(a*14))*np.sign(np.sin(z*46)));p,g=torno([(0,0)]+[(.26+.12*t,.40*t) for t in np.linspace(0,1,26)]+[(.42,.42),(.40,.46),(.35,.44),(.32,.30),(0,.28)],56,o,e,f=f);junta([(p,g,C(cor)*(1+.3*fbm(p*20,2))[:,None])],None,mat('palhac',.8,bump=.3,esc=30));R=np.random.RandomState(seed)
    for i in range(peixes):a=R.rand()*6.28;peixe((o[0]+.13*e*math.cos(a),o[1]+.13*e*math.sin(a),o[2]+(.34+.045*i)*e),.30*e,R.rand()*6.28,('#8fb6c8','#f4fbff'),R.uniform(-.2,.2))
def ramos(L_,cores=('#3f7a2c','#a9cc52'),seed=1,comp=1.5):
    "ramos de palmeira deitados no chão: (x, y, z, ângulo, escala)"
    R=np.random.RandomState(seed);Pp=[];Ff=[];Cc=[];b=0;ga,gb=C(cores[0]),C(cores[1])
    for x,y,z,a,e in L_:
        L=comp*e;d=np.array([math.cos(a),math.sin(a),0]);n0=np.array([-d[1],d[0],0]);t=np.linspace(0,1,16);ri=np.array([x,y,z])+d*(t*L)[:,None]+n0*(.16*L*(t-.5)**2)[:,None]+np.array([0,0,1.])*(.03+.10*np.sin(np.pi*t)*e)[:,None];pp,qq=tubo(ri,[.034*e,.024*e,.008],0,0,n=16,lados=6,cru=True);Pp.append(pp);Ff.append(_tri(qq)+b);Cc.append(np.broadcast_to(gb*.85,(len(pp),3)));b+=len(pp);T=np.gradient(ri,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True);U=np.cross(T,[0,0,1.]);m_=17;q=np.linspace(.16,.98,m_)
        for sg in(-1,1):
            X=np.stack([np.interp(q*15,range(16),ri[:,j]) for j in range(3)],1);Tt=np.stack([np.interp(q*15,range(16),T[:,j]) for j in range(3)],1);Uu=np.stack([np.interp(q*15,range(16),U[:,j]) for j in range(3)],1)*sg;l=L*.36*np.sin(np.pi*(q*.86+.10))**.7*(.9+.2*R.rand(m_));dd=Uu*.75+Tt*.66;dd/=np.linalg.norm(dd,axis=1,keepdims=True);la=np.stack([-dd[:,1],dd[:,0],0*dd[:,0]],1);w=.030*e;pts=[]
            for u,wi,dz in((0,.35,0),(.35,1,.10),(.7,.75,.06),(1,0,-.06)):q0=X+dd*(l*u)[:,None]+np.array([0,0,1.])*(l*dz)[:,None];pts+=[q0-la*w*wi,q0+la*w*wi]
            Q=np.stack(pts,1).reshape(-1,3);fq=np.array([[0,1,3],[0,3,2],[2,3,5],[2,5,4],[4,5,7],[4,7,6]]);Ff.append((fq[None]+8*np.arange(m_)[:,None,None]).reshape(-1,3)+b);k=(R.rand(m_)*.5+.5*q)[:,None,None]*np.array([.6,.6,.8,.8,1,1,1.15,1.15])[None,:,None];Cc.append((ga+(gb-ga)*k).reshape(-1,3));Pp.append(Q);b+=len(Q)
    return malha(np.concatenate(Pp),np.concatenate(Ff),np.concatenate(Cc),FO(),nome='ramos')
def manto(o,w,h,ang,cor,barra='#f0c060',seed=1):
    n,m=60,44;U,V=np.meshgrid(np.linspace(-1,1,n),np.linspace(-1,1,m));Z=.040+.030*np.sin(U*5+V*3+seed)*np.cos(V*4-U*2+seed)+.016*np.sin(U*11+seed*2+3*V);X=U*w*(1+.06*np.sin(V*5+seed));Y=V*h*(1+.07*np.sin(U*4+seed));a=np.maximum(np.abs(U),np.abs(V));c=np.where(((a>.86)&(a<.95))[...,None],C(barra),C(cor))*(1+.12*fbm(np.stack([U*20,V*20,0*U],-1),2))[...,None];P=np.stack([X,Y,Z],-1).reshape(-1,3)@rz(ang).T+np.array(o);return malha(P,grade(n,m),c.reshape(-1,3),mat('tecido',.92,bump=.35,esc=26,sheen=.3,spec=.15),nome='manto')
def nuvens(L,cor=('#dfe6f5','#ffffff'),sss=.25,emit=0,nome='nuv'):
    "nuvens: (x, y, z, escala, giro, tipo 1 a 3)"
    M=mat(nome,.95,spec=.05,sss=sss,emit=emit);D={}
    for x,y,z,e,a,t in L:
        if t not in D:
            r=ver.le(f'/tmp/ar/esc/nuvem{t}.bin')[0];p=ver.ZU(r[2]);h=ss(-.4,1.3,p[:,2]);D[t]=malha(p,r[5],C(cor[0])+(C(cor[1])-C(cor[0]))*h[:,None],M,N=ver.ZU(r[3]),nome='nuvem').data;bpy.data.objects.remove(bpy.context.collection.objects[-1])
        o=bpy.data.objects.new('nuvem',D[t]);bpy.context.collection.objects.link(o);o.location=(x,y,z);o.scale=(e,e,e*.9) if np.ndim(e)==0 else e;o.rotation_euler=(0,0,a)
def barril(o,e=1,ang=0,deita=0,cor='#9a6236'):
    t=np.linspace(0,1,24);f=lambda r,z,a:r*(1-.03*(np.abs(((a*14/6.2832)%1)-.5)>.44));p,g=torno([(0,0)]+[(.30+.09*math.sin(math.pi*q),.88*q) for q in t]+[(.27,.88),(.27,.82),(0,.82)],84,f=f);A=rz(ang)@(rx(math.pi/2*deita));L=[(p,g,C(cor)*(1+.25*fbm(p*np.array([6,6,1]),3))[:,None])];I=[]
    for z in(.10,.30,.60,.80):r=.30+.09*math.sin(math.pi*z/.88);q,h=torno([(r-.01,z-.035),(r+.022,z-.030),(r+.022,z+.030),(r-.01,z+.035)],48);I.append(((q@A.T)*e+np.array(o),h))
    junta([((a@A.T)*e+np.array(o),b,c) for a,b,c in L],None,mat('pau',.75,bump=.3,esc=10));junta(I,'#5a5048',mat('ferro2',.45,metal=.8))
