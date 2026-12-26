# tons, limpeza do grão e recorte: python3 monta.py bruto.rgba largura altura saida.png
import sys,numpy as np,cv2
W,H=int(sys.argv[2]),int(sys.argv[3]);o=np.fromfile(sys.argv[1],np.float32).reshape(H,W,2);l,a=o[...,0],np.clip(o[...,1],0,1)
x=l/np.maximum(a,1e-3)*.78;x=x*(2.51*x+.03)/(x*(2.43*x+.59)+.14);x=np.clip(x,0,1)**(1/2.2)
g=(x*255).astype(np.uint8);g=cv2.fastNlMeansDenoising(g,None,9,5,15);A=(a*255+.5).astype(np.uint8)
cv2.imwrite(sys.argv[4],cv2.merge([g,g,g,A]))
