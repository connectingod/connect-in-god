# leva o relevo de hoje para o do século I: tira a altura das casas atuais e refaz os vales e o chão junto aos muros. Grava A.npy
import numpy as np,os
from scipy.ndimage import gaussian_filter,map_coordinates
from PIL import Image
r=np.load(os.path.join(os.path.dirname(os.path.abspath(__file__)),'relevo.npz'));H=r['h']/10.;xs=r['xs'].astype(float);zs=r['zs'].astype(float);P=10.;np.save('xs.npy',xs);np.save('zs.npy',zs)
LA0,LO0=31.7780,35.2354;KY=110880.;KX=94630.
geo=lambda la,lo:((lo-LO0)*KX,-(la-LA0)*KY)
X,Z=np.meshgrid(xs,zs)
S=gaussian_filter(H,1.8)
def amostra(A,x,z):return map_coordinates(A,[(np.asarray(z)-zs[0])/P,(np.asarray(x)-xs[0])/P],order=1,mode='nearest')
# casas de hoje somam altura na cidade velha e no monte Siao: tira ~8 m
def den(cx,cz,rx,rz,s):return 1/(1+np.exp((np.sqrt(((X-cx)/rx)**2+((Z-cz)/rz)**2)-1)*s))
S=S-8*den(-390,60,560,820,9)
a=np.deg2rad(11.5);ca,sa=np.cos(a),np.sin(a)
loc=lambda lx,lz:(lx*ca+lz*sa,-lx*sa+lz*ca)  # rotacao +11.5 em y: (1,0,0)->(cos,0,-sin); (0,0,1)->(sin,0,cos)
C=[]
def pt(la,lo,h):C.append((*geo(la,lo),h))
def pl(lx,lz,h):C.append((*loc(lx,lz),h))
def lin(L,n=5):
    for (a1,b1,h1),(a2,b2,h2) in zip(L,L[1:]):
        for k in range(n):t=k/n;pt(a1+(a2-a1)*t,b1+(b2-b1)*t,h1+(h2-h1)*t)
    pt(*L[-1])
# vale central (Tiropeon), da porta de Damasco a Siloe
lin([(31.7816,35.2303,745),(31.7800,35.2314,740),(31.7788,35.2322,736),(31.7775,35.2329,732),(31.7765,35.2335,729),(31.7755,35.2341,725),(31.7747,35.2342,715),(31.7735,35.2345,694),(31.7720,35.2348,662),(31.7707,35.2351,636)])
# Cedrom
lin([(31.7845,35.2388,712),(31.7820,35.2389,700),(31.7797,35.2389,688),(31.7780,35.2387,680),(31.7765,35.2383,672),(31.7750,35.2376,656),(31.7731,35.2369,640),(31.7715,35.2366,626),(31.7700,35.2362,617),(31.7690,35.2360,609),(31.7677,35.2355,601)])
# Hinom
lin([(31.7768,35.2262,757),(31.7750,35.2261,748),(31.7730,35.2259,736),(31.7712,35.2261,722),(31.7698,35.2270,708),(31.7688,35.2288,690),(31.7682,35.2310,668),(31.7680,35.2330,645),(31.7683,35.2348,620)])
# junto aos muros da esplanada, por fora
for lz,h in((245,727),(160,729),(70,731),(15,735),(-120,739),(-200,742)):pl(-145,lz,h)
for lx,h in((-100,726.5),(-30,725),(15,725),(60,722),(120,714),(150,706)):pl(lx,263,h)
for lx,h in((-60,730.5),(-30,731.2),(15,731),(60,728.8)):pl(lx,247,h)
for lz,h in((245,705),(160,710),(60,716),(-60,722),(-160,722),(-224,721)):pl(200+(lz<0)*8,lz,h)
for lx,h in((180,724),(110,730),(40,738),(-60,745),(-127,747)):pl(lx,-265,h)
# cristas e lugares
for la,lo,h in((31.7752,35.2360,715),(31.7743,35.2359,706),(31.7732,35.2356,689),(31.7718,35.2354,663),(31.7711,35.2355,650),(31.7703,35.2351,632),
 (31.7717,35.2290,768),(31.7714,35.2314,748),(31.7762,35.2280,769),(31.7745,35.2281,771),(31.7730,35.2283,771),(31.7745,35.2300,768),(31.7760,35.2303,765),(31.7760,35.2318,755),(31.7745,35.2318,757),(31.7730,35.2315,757),(31.7730,35.2330,728),(31.7718,35.2333,712),
 (31.7785,35.2297,756),(31.7785,35.2288,764),(31.7795,35.2285,768),(31.7780,35.2310,747),(31.7814,35.2360,737),(31.7825,35.2345,752),(31.7838,35.2300,765),(31.7792,35.2398,698),(31.7780,35.2417,749),(31.7769,35.2391,686)):pt(la,lo,h)
C=np.array(C);d=C[:,2]-amostra(S,C[:,0],C[:,1]);print('correcoes',len(C),d.min().round(1),d.max().round(1))
# interpolacao gaussiana normalizada, resolvendo para acertar os pontos
def campo(s,eps):
    R2=(C[:,0][:,None]-C[:,0])**2+(C[:,1][:,None]-C[:,1])**2;K=np.exp(-R2/(2*s*s));w=np.linalg.solve(K+np.eye(len(C))*eps,d)
    F=np.zeros_like(S)
    for (x,z,_),k in zip(C,w):
        i0=np.searchsorted(xs,x-4*s);i1=np.searchsorted(xs,x+4*s);j0=np.searchsorted(zs,z-4*s);j1=np.searchsorted(zs,z+4*s)
        F[j0:j1,i0:i1]+=k*np.exp(-((X[j0:j1,i0:i1]-x)**2+(Z[j0:j1,i0:i1]-z)**2)/(2*s*s))
    return F
F=campo(62,.35);A=S+F
e=amostra(A,C[:,0],C[:,1])-C[:,2];print('erro',np.abs(e).mean().round(2),np.abs(e).max().round(1),'faixa',F.min().round(1),F.max().round(1))
A=gaussian_filter(A,.8);np.save('A.npy',A)
