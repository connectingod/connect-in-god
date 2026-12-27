# versão colorida: python3 monta-cor.py f0.rgba f1.rgba f2.rgba largura altura saida.png
import sys,numpy as np,cv2
W,H=int(sys.argv[4]),int(sys.argv[5]);C=[np.fromfile(sys.argv[1+k],np.float32).reshape(H,W,2) for k in range(3)]
a=np.clip(C[0][...,1],0,1);l=np.dstack([C[k][...,0]/np.maximum(C[k][...,1],1e-3) for k in (2,1,0)])*.78
x=l*(2.51*l+.03)/(l*(2.43*l+.59)+.14);x=np.clip(x,0,1)**(1/2.2)
g=cv2.fastNlMeansDenoisingColored((x*255).astype(np.uint8),None,8,12,5,15)
cv2.imwrite(sys.argv[6],np.dstack([g,(a*255+.5).astype(np.uint8)]))
