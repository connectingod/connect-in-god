# imagens.py: apara a sombra na borda e converte o que trofeu.py fez para trofeu/, na raiz do app. Uso: python3 imagens.py
import os,numpy as np
from PIL import Image
AQ=os.path.dirname(os.path.abspath(__file__));D=os.path.abspath(AQ+'/../../trofeu');E=os.environ.get('SAIDA','/tmp/tf/');os.makedirs(D,exist_ok=True)
a=np.asarray(Image.open(E+'trofeu.png').convert('RGBA')).astype(float);h,w=a.shape[:2]
# a sombra é preta e transparente: some aos poucos antes da borda, para não aparecer o retângulo da imagem
Y,X=np.mgrid[0:h,0:w];b=np.minimum.reduce([X,w-1-X,(h-1-Y)*1.6]);m=np.clip(b/130,0,1);m=m*m*(3-2*m);s=a[...,:3].max(-1)<26;a[...,3]=np.where(s&(Y>h*.62),a[...,3]*m,a[...,3])
i=Image.fromarray(a.astype('uint8'));i.resize((900,round(900*h/w)),Image.LANCZOS).save(D+'/trofeu.webp',quality=88,method=6)
# o mesmo troféu na sombra, para quem ainda não terminou: bronze escuro, com a forma bem à vista
g=a[...,:3]/255;lu=(g@[.35,.5,.15])[...,None];ap=a.copy();t=np.clip(lu**.85,0,1);ap[...,:3]=np.clip((t*[.46,.34,.33]+g*.10+[.035,.02,.03])*255,0,255)
Image.fromarray(ap.astype('uint8')).resize((720,round(720*h/w)),Image.LANCZOS).save(D+'/trofeu-apagado.webp',quality=80,method=6)
Image.open(E+'nicho.png').convert('RGB').resize((900,864),Image.LANCZOS).save(D+'/nicho.webp',quality=80,method=6)
for f in sorted(os.listdir(D)):print(f,os.path.getsize(D+'/'+f)//1024,'KB')
