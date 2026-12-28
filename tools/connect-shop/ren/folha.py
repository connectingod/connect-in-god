import sys,glob,os
from PIL import Image,ImageDraw
fs=sys.argv[2:];n=int(os.environ.get('N',8));T=int(os.environ.get('T',200));R=-(-len(fs)//n);o=Image.new('RGB',(n*T,R*(T+14)),(74,38,84));d=ImageDraw.Draw(o)
for k,f in enumerate(fs):
    i=Image.open(f).convert('RGBA');i.thumbnail((T,T));x,y=k%n*T,k//n*(T+14);o.paste(i,(x+(T-i.width)//2,y),i);d.text((x+4,y+T),os.path.basename(f)[:-4],fill='white')
o.save(sys.argv[1]);print(o.size)
