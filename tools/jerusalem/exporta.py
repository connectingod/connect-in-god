# junta tudo em 3d/jerusalem.bin, 3d/jerusalem-chao.webp e 3d/jerusalem-longe.webp
import numpy as np,cv2,os
from scipy.ndimage import gaussian_filter,map_coordinates
B=np.load('B.npy');xs=np.load('xs.npy');zs=np.load('zs.npy')
def am(x,z,s):
    X,Z=np.meshgrid(x,z);return map_coordinates(gaussian_filter(B,s),[(Z-zs[0])/10,(X-xs[0])/10],order=1,mode='nearest')
c=am(np.arange(-1400,1401,25),np.arange(-1200,1401,25),.75);f=am(np.arange(-2800,2801,100),np.arange(-2400,2801,100),3.2)
C=np.load('casas.npy');T=np.load('arv.npy');q=lambda a:np.round(a).astype('<i2').ravel()
C[:,2]=np.arctan2(np.sin(C[:,2]),np.cos(C[:,2]))
h=q(np.array([len(C),len(T)]))
D=[h,q((c-740)*100),q((f-740)*100),q(C*np.array([10,10,1000,1,1000,1000,1000])),q(T*np.array([10,10,1000,1]))]
b=np.concatenate(D);D=b.tobytes();P=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','3d','');open(P+'jerusalem.bin','wb').write(D)
for n,o,k in(('chao.png','jerusalem-chao.webp',58),('chao2.png','jerusalem-longe.webp',62)):cv2.imwrite(P+o,cv2.imread(n,cv2.IMREAD_UNCHANGED),[cv2.IMWRITE_WEBP_QUALITY,k])
print(len(C),len(T),c.shape,f.shape,[(x,os.path.getsize(P+x)) for x in os.listdir(P) if x.startswith('jerusalem')])
