import json,re,os
from PIL import Image,ImageEnhance
import numpy as np
O='/tmp/ar/out/';S='/tmp/ar/site/';PE=[]
MI={1:(430,1500,800),2:(450,1500,860),3:(450,1430,860),4:(450,1420,860),5:(470,1420,840),6:(450,1240,860),7:(450,1430,860),8:(450,1330,860)}
for i in range(1,9):
    f=O+f'a{i}.png'
    if not os.path.exists(f):
        f=O+f'a{i}_r.png';m=Image.open(f).convert('RGB')
        if abs(m.width/m.height-.45)>.01:m=Image.new('RGB',(900,2000),(90,110,140))
        m=m.resize((900,2000),Image.LANCZOS)
    else:m=Image.open(f).convert('RGB')
    if i in(2,3,4,5,7):m=ImageEnhance.Color(m).enhance(1.06)
    if i==1:m=ImageEnhance.Brightness(ImageEnhance.Color(m).enhance(1.12)).enhance(1.10)
    m.save(S+f'arena-{i}.webp',quality=84,method=6);x,y,l=MI[i];m.crop((x-l//2,y-l//2,x+l//2,y+l//2)).resize((560,560),Image.LANCZOS).save(S+f'mini-{i}.webp',quality=82,method=6)
    J=json.load(open(O+f'a{i}.json'))['pedras'];PE.append([[round(a/9,2),round(b/20,2)] for a,b in J])
pe=[]
for a in range(4):
    for p in(0,1):
        f=O+f'av{a}{p}.png';m=Image.open(f).convert('RGBA');al=np.array(m)[...,3];y=np.where(al.max(1)>40)[0];pe.append((a,p,y.min(),y.max()));m.save(S+f'av{a}{p}.webp',quality=90,method=6)
print(pe);base=max(q[3] for q in pe if q[1]==0);PEH=round((600-base)/420*100+6.0,2)
for q in(1,2):
    f=O+f'nuv{q}.png'
    if os.path.exists(f):
        m=Image.open(f).convert('RGBA');a=np.array(m).astype(float);h,w=a.shape[:2];yy=np.linspace(-1,1,h)[:,None];a[...,3]*=np.clip((1-np.abs(yy))/.14,0,1);print('nuvem',w,h,'alfa por faixa',[int(a[k*h//8:(k+1)*h//8,:,3].mean()) for k in range(8)]);Image.fromarray(a.astype('uint8')).save(S+f'nuvem-{q}.webp',quality=86,method=6)
h=open(S+'index.html',encoding='utf-8').read();h=re.sub(r'/\*PEDRAS\*/.*?/\*FIM\*/',lambda _:'/*PEDRAS*/'+json.dumps(PE)+'/*FIM*/',h,1);h=re.sub(r'/\*PE\*/.*?/\*FIM\*/',lambda _:f'/*PE*/{PEH}/*FIM*/',h,1);open(S+'index.html','w',encoding='utf-8').write(h)
print(PEH,sum(os.path.getsize(S+f) for f in os.listdir(S))//1024,'KB')
