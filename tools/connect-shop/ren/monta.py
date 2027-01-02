# monta.py: junta as camadas do quarto para conferir antes de ir para a página
import sys,json;from PIL import Image,ImageChops
Q='/home/claude/previa/ren/q/';M=json.load(open(Q+'medidas.json'));S='/home/claude/previa/site/img/'
def junta(c,W=900):
    H=int(W*1.3);g=lambda n:Image.open(Q+n+'.png').convert('RGBA').resize((W,H),Image.LANCZOS)
    b=g('par-'+c['par']);p=g('pis-'+c['pis']) if c.get('pis','cimento')!='cimento' else None
    if p:
        from PIL import ImageDraw
        m=Image.new('L',(W*2,H*2),0);a,d=M['chao'];ImageDraw.Draw(m).polygon([(a[0]*W*.02,a[1]*H*.02),(d[0]*W*.02,d[1]*H*.02),(W*2+600,H*2+0),(-600,H*2)],fill=255);b.paste(p,(0,0),m.resize((W,H)))
    esc=c['luz']!='lampada'
    if esc:b=Image.blend(b,ImageChops.multiply(b,Image.new('RGBA',b.size,(92,62,150,255))),.72)
    for n in c.get('bri',[]):b=ImageChops.screen(b.convert('RGB'),g('bri-'+n).convert('RGB')).convert('RGBA')
    x0,y0,x1,y1=[v*(W if i%2==0 else H)/100 for i,v in enumerate(M['janela'])];v=Image.open(S+f"cena-{c['cena']}.webp").convert('RGBA');h=int(y1-y0)+4;w=int(x1-x0)+4;e=max(w/v.width,h/v.height);v=v.resize((int(v.width*e)+1,int(v.height*e)+1));v=v.crop(((v.width-w)//2,(v.height-h)//2,(v.width+w)//2,(v.height+h)//2));b.paste(v,(int(x0)-2,int(y0)-2))
    for n in('janela','luz-'+c['luz'],'tap-'+c['tap'],'est-'+c['est'],'rack-'+c['rack'],'tv-'+c['tv'],'vg-'+c['vg'],'cad-'+c['cad']):b.alpha_composite(g(n))
    def cola(n,cx,by,larg):
        i=Image.open(S+n+'.webp').convert('RGBA');w=int(larg*W/100);i=i.resize((w,int(i.height*w/i.width)),Image.LANCZOS);b.alpha_composite(i,(int(cx*W/100-w/2),int(by*H/100-i.height)))
    for (x,y),n in zip(M['parede'],('med-ouro','ins-ampulheta-prata','med-bronze')):cola(n,x,y+5,11)
    for (x,y),n in zip(M['est-'+c['est']],('trofeu','ins-pergunta-prata','it-lira','ins-livro-prata','it-cantaro','it-pandeiro')):cola(n,x,y,8.2)
    cola('av-eu',M['avatar'][0]+2,M['avatar'][1]+1,20);cola('it-ovelha',*M['bicho'],19)
    return b.convert('RGB')
A=dict(par='caiada',pis='cimento',luz='lampada',cena='noite',tap='simples',est='tabua',rack='caixote',tv='tubo',vg='antigo',cad='banquinho')
B=dict(par='azul',pis='tabuas',luz='fita',bri=['fita'],cena='lago',tap='redondo',est='madeira',rack='madeira',tv='grande',vg='compacto',cad='escritorio')
C=dict(par='gamer',pis='luz',luz='neon',bri=['neon','rack','telao'],cena='cidade',tap='controle',est='vitrine',rack='led',tv='telao',vg='torre',cad='gamer')
D=dict(par='tijolo',pis='xadrez',luz='hex',bri=['hex'],cena='trigo',tap='tecido',est='ferro',rack='branco',tv='fina',vg='cubo',cad='pufe')
E=dict(par='ripas',pis='tabuas',luz='fita',bri=['fita'],cena='cedros',tap='redondo',est='ferro',rack='led',tv='curva',vg='cubo',cad='trono')
if __name__=='__main__':
    L=[junta(globals()[k],700) for k in sys.argv[1]];o=Image.new('RGB',(len(L)*710,L[0].height));[o.paste(i,(k*710,0)) for k,i in enumerate(L)];o.save('/home/claude/previa/fotos/quarto.png')
