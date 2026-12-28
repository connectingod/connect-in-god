import glob,os,json
from PIL import Image
S='/home/claude/previa/site/img/';O='/home/claude/previa/ren/out/';AV='/home/claude/previa/ren/av/';J='/home/claude/connect-in-god/'
os.makedirs(S,exist_ok=True)
def sv(i,n,q=84):i.save(S+n+'.webp',quality=q,method=6)
def corta(i,m=4):
    b=i.getchannel('A').point(lambda x:255 if x>8 else 0).getbbox();return i.crop((max(0,b[0]-m),max(0,b[1]-m),min(i.width,b[2]+m),min(i.height,b[3]+m)))
for f in glob.glob(O+'ins-*.png'):i=Image.open(f);sv(i.resize((200,200),Image.LANCZOS),os.path.basename(f)[:-4])
for q in('ouro','prata','bronze'):i=Image.open(O+f'med-{q}.png');sv(i.resize((336,416),Image.LANCZOS),'med-'+q,86)
sv(corta(Image.open(O+'trofeu.png')).copy(),'trofeu',86);sv(corta(Image.open(O+'podio.png')),'podio',86);sv(corta(Image.open(O+'prateleira.png')),'prateleira',86);sv(corta(Image.open(O+'barraca.png')),'barraca',86)
D={}
for f in glob.glob(O+'it-*.png'):
    n=os.path.basename(f)[:-4]
    if n in('it-planta','it-candeia','it-tabuas','it-tenda'):continue
    i=corta(Image.open(f));i.thumbnail((340,340),Image.LANCZOS);sv(i,n);D[n[3:]]=[i.width,i.height]
for f in glob.glob(O+'ctl-*.png'):i=Image.open(f);sv(i,os.path.basename(f)[:-4],82)
for n in 'eu maria lucas bia pedro ana joao rute davi sarah'.split():
    i=corta(Image.open(AV+n+'.png'));i=i.resize((round(i.width*430/i.height),430),Image.LANCZOS);sv(i,'av-'+n);D['av-'+n]=[i.width,430];sv(Image.open(AV+n+'-r.png').resize((132,132),Image.LANCZOS),'ro-'+n)
for f in glob.glob(AV+'a-*.png'):sv(Image.open(f),os.path.basename(f)[:-4],78)
for f in glob.glob(O+'cena-*.png'):sv(Image.open(f).convert('RGB').resize((900,630),Image.LANCZOS),os.path.basename(f)[:-4],80)
if os.path.exists(O+'tenda.png'):sv(Image.open(O+'tenda.png'),'tenda',84)
for a,b in(('jogos/controle-cor.webp','ctl-original'),('jogos/jornada/g-bau.webp','g-bau'),('jogos/jornada/g-gemas.webp','g-gemas'),('jogos/jornada/g-moedas.webp','g-moedas'),('jogos/jornada/i-moeda.webp','moeda'),('jogos/jornada/i-gema.webp','gema'),('jogos/avatar/p-cm_joao-0.webp','camisa')):open(S+b+'.webp','wb').write(open(J+a,'rb').read())
a=Image.open(J+'jogos/jornada/arena-3.webp').convert('RGB');sv(a.resize((720,1600),Image.LANCZOS),'arena',78)
for k in('abraao',):sv(Image.open(J+f'personagens/{k}.webp').resize((320,360),Image.LANCZOS),'p-'+k)
for k in('noe','davi','paulo'):sv(Image.open(J+f'personagens/m/{k}.webp'),'p-'+k,82)
json.dump(D,open('/home/claude/previa/dim.json','w'));print(D);print(sum(os.path.getsize(f) for f in glob.glob(S+'*'))//1024,'KB',len(glob.glob(S+'*')))
