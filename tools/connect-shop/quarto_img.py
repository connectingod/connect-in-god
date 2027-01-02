# quarto_img.py: corta as camadas do quarto, prepara os cartões da loja e escreve site/quarto.js com o lugar de cada uma
import glob,os,json,sys
from PIL import Image,ImageDraw,ImageChops
import numpy as np
Q='/home/claude/previa/ren/q/';S='/home/claude/previa/site/img/';J='/home/claude/connect-in-god/';M=json.load(open(Q+'medidas.json'));R={};W,H=900,1170
sv=lambda i,n,q=84:i.save(S+n+'.webp',quality=q,method=6)
def abre(n):return Image.open(Q+n+'.png').convert('RGBA')
def camada(n):
    """recorta a peça e guarda o lugar dela em R"""
    i=abre(n);a=np.array(i.getchannel('A')).astype(float);ys,xs=np.where(a>0);l,t,r,d=xs.min(),ys.min(),xs.max(),ys.max() # a sombra fraca some antes da beirada do recorte
    Y,X=np.mgrid[0:a.shape[0],0:a.shape[1]];k=i.width*.05;g=np.minimum.reduce([(X-l)/k,(r-X)/k,(Y-t)/k,np.where(d>=i.height-2,1,(d-Y)/k)]).clip(0,1);f=np.clip((a-110)/60,0,1);a=a*(f+(1-f)*g)-np.where(a<40,2,0);a=a.clip(0,255).astype(np.uint8);i.putalpha(Image.fromarray(a));ys,xs=np.where(a>9);b=(max(0,xs.min()-2),max(0,ys.min()-2),min(i.width,xs.max()+3),min(i.height,ys.max()+3));R[n]=[round(b[0]/i.width*100,3),round(b[1]/i.height*100,3),round((b[2]-b[0])/i.width*100,3),round((b[3]-b[1])/i.height*100,3)];sv(i.crop(b),'q-'+n,84)
def cartao(n):i=abre(n);i=i.crop(i.getchannel('A').point(lambda x:255 if x>8 else 0).getbbox());i.thumbnail((330,330),Image.LANCZOS);sv(i,n)
# quarto_img.py mus-violao,mus-piano : só as peças novas, direto em jogos/play e na página (QR e QM), sem refazer o resto
if len(sys.argv)>1:
    import re
    S=J+'jogos/play/';N=sys.argv[1].split(',');F=J+'jogos/connect-play.html';h=open(F,encoding='utf-8').read();m=re.search(r'const QR=(\{.*?\}),QM=(\{.*?\});\n',h);A,B=json.loads(m[1]),json.loads(m[2])
    for n in N:camada(n);cartao('mi-'+n)
    dif=[k for k in B if k in M and B[k]!=M[k]];assert not dif,('medidas.json não bate com a página',dif)
    A.update(R);B.update(M);o=lambda d:json.dumps(d,separators=(',',':'));h=h[:m.start()]+'const QR='+o(A)+',QM='+o(B)+';\n'+h[m.end():];open(F,'w',encoding='utf-8').write(h);print(len(N),'peças',sum(os.path.getsize(S+p+n+'.webp') for n in N for p in('q-','mi-'))//1024,'KB');sys.exit()
for f in glob.glob(Q+'*.png'):
    n=os.path.basename(f)[:-4]
    if n.startswith(('mi-','par-','pis-')):continue
    if n.startswith('bri-'):sv(Image.open(f).convert('RGB').resize((500,650),Image.LANCZOS),'q-'+n,72);continue
    camada(n)
for n in('caiada','azul','tijolo','ripas','gamer'):sv(abre('par-'+n).convert('RGB'),'q-par-'+n,80)
a,d=M['chao']
for n in('tabuas','xadrez','luz'):
    i=abre('pis-'+n);w,h=i.size;m=Image.new('L',(w*2,h*2),0);ImageDraw.Draw(m).polygon([(a[0]*w*.02,a[1]*h*.02),(d[0]*w*.02,d[1]*h*.02),(w*2+w*.9*(d[1]>0),h*2+h*.55),(-w*.9,h*2+h*.55)],fill=255)
    i.putalpha(m.resize((w,h),Image.LANCZOS));sv(i,'q-pis-'+n,80)
open('/home/claude/previa/site/quarto.js','w').write('/* lugar de cada camada do quarto, em % (gerado por quarto_img.py) */\nconst QR='+json.dumps(R,separators=(',',':'))+',QM='+json.dumps(M,separators=(',',':'))+';\n')
# cartões
T=json.load(open(Q+'telas.json')) if os.path.exists(Q+'telas.json') else {};ar=Image.open(J+'jogos/jornada/mini-3.webp').convert('RGBA')
def quad(i,t,pts,esc):
    w,h=i.size;s=3;b=Image.new('RGBA',(w*s,h*s));D=[(x*w*s,y*h*s) for x,y in pts];tw,th=t.size;A=[]
    for (x,y),(u,v) in zip(D,((0,0),(tw,0),(tw,th),(0,th))):A+=[[x,y,1,0,0,0,-u*x,-u*y],[0,0,0,x,y,1,-v*x,-v*y]]
    c=np.linalg.solve(np.array(A,float),np.array([0,0,tw,0,tw,th,0,th],float));p=t.transform(b.size,Image.PERSPECTIVE,tuple(c),Image.BICUBIC);m=Image.new('L',b.size,0);ImageDraw.Draw(m).polygon(D,fill=255);p.putalpha(ImageChops.multiply(m,p.getchannel('A')));i.alpha_composite(p.resize((w,h),Image.LANCZOS))
for f in glob.glob(Q+'mi-*.png'):
    n=os.path.basename(f)[:-4];i=Image.open(f).convert('RGBA')
    if n[3:] in T:
        t=ar.crop((0,110,560,425))
        if n=='mi-tv-tubo':t=ImageChops.multiply(t.convert('L').convert('RGBA').resize((56,42)).resize((560,420),Image.NEAREST),Image.new('RGBA',(560,420),(120,255,180,255)))
        quad(i,t,T[n[3:]],1)
    b=i.getchannel('A').point(lambda x:255 if x>8 else 0).getbbox();i=i.crop(b);i.thumbnail((330,330),Image.LANCZOS)
    if not n.startswith('mi-luz'):sv(i,n)
sys.path.insert(0,'/home/claude/previa/ren')
import monta
L=abre('luz-lampada')
for n in('caiada','azul','tijolo','ripas','gamer'):i=abre('par-'+n).convert('RGB');sv(i.crop((int(W*.10),int(H*.22),int(W*.62),int(H*.52))).resize((360,270),Image.LANCZOS),'mi-par-'+n,80)
for n in('cimento','tabuas','xadrez','luz'):i=abre('par-caiada' if n=='cimento' else 'pis-'+n).convert('RGB');sv(i.crop((int(W*.20),int(H*.64),int(W*.84),int(H*.99))).resize((360,256),Image.LANCZOS),'mi-pis-'+n,80)
B=dict(par='caiada',pis='tabuas',cena='noite',tap='redondo',est='madeira',rack='madeira',tv='grande',vg='antigo',cad='pufe')
for n in('lampada','fita','hex','neon'):i=monta.junta(dict(B,luz=n,bri=[n] if n!='lampada' else []),900);sv(i.crop((int(W*.14),int(H*.03),int(W*.80),int(H*.42))).resize((360,277),Image.LANCZOS),'mi-luz-'+n,80)
print(len(R),'camadas',sum(os.path.getsize(f) for f in glob.glob(S+'q-*')+glob.glob(S+'mi-*'))//1024,'KB')
