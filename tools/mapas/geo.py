import json,math
from shapely.geometry import Polygon,MultiPolygon,box
from shapely.ops import unary_union
def topo(p,obj):
    t=json.load(open(p));sc,tr=t['transform']['scale'],t['transform']['translate'];A=[]
    for a in t['arcs']:
        x=y=0;L=[]
        for d in a:x+=d[0];y+=d[1];L.append((x*sc[0]+tr[0],y*sc[1]+tr[1]))
        A.append(L)
    def ring(r):
        o=[]
        for i in r:
            s=A[i] if i>=0 else A[~i][::-1];o+=s[1:] if o else s
        return o
    def geom(g):
        P=[]
        for poly in ([g['arcs']] if g['type']=='Polygon' else g['arcs']):
            r=[ring(x) for x in poly]
            if len(r[0])<4:continue
            q=Polygon(r[0],[h for h in r[1:] if len(h)>3]).buffer(0)
            P.append(q)
        return unary_union(P)
    o=t['objects'][obj];gs=o['geometries'] if o['type']=='GeometryCollection' else [o]
    return [(g.get('properties',{}).get('name'),g.get('id'),g) for g in gs],geom
D='node_modules/world-atlas/' # npm i world-atlas; pip install shapely
def land(res):
    gs,f=topo(D+f'land-{res}.json','land');return [f(g[2]) for g in gs]
L={r:unary_union([g for g in land(r)]) for r in ('10m','50m')}
# nome:(res,lo0,lo1,la0,la1,x,y,larg,tol px,area min px)
M={'oriente':('50m',29.3,49.3,28.6,38.4,8,8,344,.7,6),
 'canaa':('10m',33.75,36.75,30.95,33.5,8,8,None,.7,6),
 'judeia':('10m',33.95,35.95,31.08,31.98,8,8,344,.8,6),
 'sinai':('10m',31.6,36.4,28.0,33.15,8,8,None,.7,6),
 'nilo':('10m',29.7,36.9,29.45,33.0,8,8,None,.7,6),
 'persia':('50m',22,74.5,16.5,43,8,8,344,.8,8),
 'mediterraneo':('50m',-10,47,28,46.5,8,30,344,.7,6),
 'paulo':('50m',11,37.6,30.9,42.6,8,8,344,.6,5),
 'pentecostes':('50m',10,62,22,44,8,8,344,.7,6),
 'asia':('10m',25.5,31.7,36.95,39.75,8,8,None,.8,10)}
out={}
for n,(r,a,b,c,d,x,y,w,tol,am) in M.items():
    kx=math.cos(math.radians((c+d)/2))
    if w:k=w/((b-a)*kx);h=(d-c)*k
    else:h=198;k=h/(d-c);w=(b-a)*kx*k
    P=lambda lo,la:(x+(lo-a)*kx*k,y+(d-la)*k)
    g=L[r].intersection(box(a,c,b,d))
    ps=list(g.geoms) if hasattr(g,'geoms') else [g]
    S=[]
    for p in ps:
        if p.geom_type!='Polygon':continue
        q=Polygon([P(*z[:2]) for z in p.exterior.coords],[[P(*z[:2]) for z in i.coords] for i in p.interiors])
        q=q.simplify(tol)
        if q.is_empty or q.area<am:continue
        for rr in [q.exterior]+[i for i in q.interiors if Polygon(i).area>am]:
            pts=[(round(u,1),round(v,1)) for u,v in rr.coords][:-1]
            f=lambda v:('%g'%v)
            S.append('M'+' '.join(f(u)+' '+f(v) for u,v in pts)+'Z')
    out[n]=[a,d,round(kx*k,4),round(k,4),x,y,round(w,1),round(h,1),''.join(S)]
    print(n,round(w),round(h),len(out[n][-1]))
# Brasil em km (projeção equirretangular em torno de 14 S)
gs,f=topo(D+'countries-50m.json','countries');br=f([g for g in gs if g[0]=='Brazil'][0][2])
br=max(br.geoms,key=lambda p:p.area) if hasattr(br,'geoms') else br
kx=math.cos(math.radians(14));K=.0485 # px por km
q=Polygon([(u*111.2*kx*K,-v*111.2*K) for u,v,*_ in br.exterior.coords]).simplify(.7)
mx,my=q.bounds[0],q.bounds[1];br_s='M'+' '.join('%g %g'%(round(u-mx,1),round(v-my,1)) for u,v in q.exterior.coords[:-1])+'Z'
print('brasil',q.bounds[2]-mx,q.bounds[3]-my,len(br_s))
js='/* Mapas: litoral do Natural Earth (domínio público), recortado e simplificado. [lon0,lat1,px por grau lon,px por grau lat,x,y,larg,alt,terra] */\nconst ILMP={\n'+',\n'.join(f" {k}:{json.dumps(v[:-1],separators=(',',':'))[:-1]},'{v[-1]}']" for k,v in out.items())+'};\n'
js+=f"const ILBR='{br_s}';\n"
open('mapas.js','w').write(js);print(len(js))
