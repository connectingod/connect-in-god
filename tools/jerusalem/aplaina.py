# aplaina o palácio, os tanques e a pedreira do Gólgota e abaixa o terreno sob a esplanada. Lê A.npy e grava B.npy
import numpy as np
from scipy.ndimage import gaussian_filter
from lugares import *
A=np.load('A.npy');xs=np.load('xs.npy');zs=np.load('zs.npy');X,Z=np.meshgrid(xs,zs)
am=lambda x,z:float(A[int(round((z-zs[0])/10)),int(round((x-xs[0])/10))])
sm=lambda e0,e1,t:(lambda u:u*u*(3-2*u))(np.clip((t-e0)/(e1-e0),0,1))
def chato(R,h,borda=26,m=4):
    global A
    t=1-sm(0,borda,ret(X,Z,R,m));A=A*(1-t)+h*t
chato(PAL,769.5,24,6);chato(HAS,753,22,4);chato(SIL,635.5,22,6);chato(BET,737,30,6);chato(ISR,731,18,6);chato(AMI,765,20,5)
chato((-30,862,40,10,.42),635,20,4)
# pedreira do Golgota: fundo plano a 752, com a rocha feita a parte
chato(GOL,753.5,34,-8)
# por dentro da esplanada o terreno desce, para nao furar o piso
dE=np.where(dentro(X,Z,ESP),-1,1)*dist_seg(X,Z,ESP+[ESP[0]]);t=1-sm(-16,-4,dE);A=A*(1-t)+np.minimum(A,728)*t
np.save('B.npy',A);print(A.min(),A.max())
