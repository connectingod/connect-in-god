import numpy as np;from PIL import Image,ImageFilter
import colorsys
i=Image.open('/home/claude/connect-in-god/jogos/controle-cor.webp').convert('RGBA');A=np.asarray(i).astype(float)/255;R=A[...,:3];mx=R.max(-1);mn=R.min(-1);s=(mx-mn)/np.maximum(mx,1e-3);h=np.zeros_like(mx);d=np.maximum(mx-mn,1e-6);r,g,b=R[...,0],R[...,1],R[...,2];h=np.where(mx==r,((g-b)/d)%6,np.where(mx==g,(b-r)/d+2,(r-g)/d+4))*60
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
corpo=ss(.20,.08,s)*ss(.38,.62,mx)
pega=((h>280)|(h<12))*1.0*ss(.10,.16,s)*ss(.62,.48,s)*ss(.72,.55,mx);pega=np.maximum(pega,ss(.30,.18,mx)*ss(.6,.4,s))
def bl(m):return np.asarray(Image.fromarray((np.clip(m,0,1)*255).astype('uint8')).filter(ImageFilter.GaussianBlur(1.1)))/255
corpo,pega=bl(corpo),bl(pega)
H=lambda c:np.array([int(c[k:k+2],16)/255 for k in(1,3,5)])
S={'mar':('#4fc3f0','#0d3f78'),'oliveira':('#b9d86a','#2c5a24'),'noite':('#4a4fa0','#191c4a'),'real':('#ffd152','#6a1f8f'),'por-do-sol':('#ff9a78','#8a1f4e')}
for n,(a,b_) in S.items():
    L=mx[...,None];x=R.copy();ca=np.clip(H(a)*(.30+.80*L)+np.clip(L-.90,0,1)*2.2,0,1);k=np.clip(mx/.45,0,1.7)[...,None];cb=np.clip(H(b_)*(.35+.80*k),0,1)
    x=x*(1-corpo[...,None])+ca*corpo[...,None];x=x*(1-pega[...,None])+cb*pega[...,None]
    o=Image.fromarray((np.dstack([x,A[...,3]])*255).astype('uint8'));o.save(f'out/ctl-{n}.png')
