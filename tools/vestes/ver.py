# ver.py arquivo.bin saida.png amostras  "camadas|az|el|dist|alvo_y" ...   (montagem lado a lado)
import sys;sys.path.insert(0,'/tmp/p3')
# precisa da pasta /tmp/p3 pronta (tools/personagens/prepara.sh); rodar na pasta de trabalho do gera.sh, depois dele
import ver,json,bpy
from PIL import Image
CAM={'pele':0,'pisca':0,'piscac':0,'cilios':0,'cabelo':0,'barba':0,'sobr':0,'tunica':1,'cinto':2,'manto':3,'mantob':3,'efode':4,'efodeb':4,'ecinto':5,'mitra':6,'calcoes':9}
arq,sai,am=sys.argv[1:4];R=ver.le(arq);J=json.load(open('a.json'));ims=[]
for k in sys.argv[4:]:
    p=k.split('|');cs=set(p[0]);s=ver.cena()
    for r in R:
        if str(CAM[r[0]]) in cs and not r[0].startswith('pisca'):
            r=list(r)
            if r[1] in('obra','obra2'):r[4]=r[4]*0+[.35,.09,.32]
            ver.poe(*r)
    if '0' in cs:ver.olhos(J)
    al=(float(p[5]) if len(p)>5 else 0,float(p[4]),0)
    ver.foto(s,'/tmp/_v.png',al,float(p[1]),float(p[2]),float(p[3]),560,760,am=int(am));ims.append(Image.open('/tmp/_v.png').convert('RGBA'))
M=Image.new('RGB',(560*len(ims),760),'#b9c4cc')
for i,x in enumerate(ims):M.paste(x,(560*i,0),x)
M.save(sai)
