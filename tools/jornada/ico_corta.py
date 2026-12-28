from PIL import Image
for n in('moeda','moedas','gema','gemas','bau','bauab'):
    i=Image.open(f'/tmp/ar/gr/ico_{n}.png');i=i.crop(i.getbbox());w,h=i.size;t=max(w,h)+6;q=Image.new('RGBA',(t,t) if n in('moeda','gema') else (w+6,h+6));q.paste(i,((q.width-w)//2,(q.height-h)//2))
    if n in('moeda','gema'):q=q.resize((120,120),1)
    q.save(f'/tmp/ar/site/i-{n}.webp',quality=90);print(n,q.size)
