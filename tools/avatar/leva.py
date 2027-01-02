# leva.py js : refaz só o avatar.js, sem mexer nas peças (mudança de código ou de preço)
# leva.py [pasta de trabalho] : monta jogos/avatar/ (motor, peças, miniaturas), as imagens grandes das recompensas e carimba a versão (AVV) na Jornada e no Connect Play
import sys,os,glob,shutil,hashlib,re
W=sys.argv[1] if len(sys.argv)>1 else '/tmp/av';A=os.path.dirname(os.path.abspath(__file__));R=os.path.dirname(os.path.dirname(A));D=R+'/jogos/avatar';J=R+'/jogos/jornada';os.makedirs(D,exist_ok=True)
js='/* Avatar em 3D da Jornada. Gerado por tools/avatar/leva.py a partir de tools/avatar/web: mudar lá, não aqui. */\n'
for n in('motor','tecido','estampa','itens','boneco','vida'):js+=open(f'{A}/web/{n}.js',encoding='utf-8').read().rstrip()+'\n'
open(D+'/avatar.js','w',encoding='utf-8').write(js)
if W=='js':sys.exit(print('avatar.js refeito; publicar.sh carimba a versão'))
usa=set(re.findall(r"add\('\w+', '(\w+)'",js))|set(re.findall(r"\['([cb]_\w+)', '",js))|{'corpo'}
novo={'avatar.js'}
for f in sorted(glob.glob(W+'/fim/*.bin')):
    b=os.path.basename(f);p=b[2:-4]
    if p not in usa:print('sem uso:',b);continue
    shutil.copy(f,f'{D}/{b}');novo.add(b)
for p in usa:
    if not any(x in novo for x in(f'0-{p}.bin',f'1-{p}.bin',f'x-{p}.bin')):print('FALTA',p)
for f in glob.glob(W+'/mini/*.webp'):shutil.copy(f,D);novo.add(os.path.basename(f))
for f in os.listdir(D):
    if f not in novo:os.remove(f'{D}/{f}');print('saiu',f)
from PIL import Image
for n,o in(('moedas','moedas'),('gemas','gemas'),('bau','bau'),('bauab','bauab')):
    f=f'{W}/ico/i_{n}.png'
    if os.path.exists(f):Image.open(f).save(f'{J}/g-{o}.webp',quality=88,method=6)
h=hashlib.sha1()
for f in sorted(os.listdir(D)):h.update(f.encode()+open(f'{D}/{f}','rb').read())
v=h.hexdigest()[:8]
for f,e in((R+'/jogos/jornada.html',r"(/\*AVV\*/')\w+('/\*FIM\*/)"),(R+'/jogos/connect-play.html',r"(/\*AVV\*/')\w+('/\*FIM\*/)")):
    s=open(f,encoding='utf-8').read();s,n=re.subn(e,lambda m:m[1]+v+m[2],s);print(os.path.basename(f),n,'carimbo');open(f,'w',encoding='utf-8').write(s)
print('versão',v,len(novo),'arquivos',sum(os.path.getsize(f'{D}/{f}') for f in novo)//1024,'KB')
