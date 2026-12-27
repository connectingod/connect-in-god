"""Vídeos de mentira para os testes: ficam no lugar dos oficiais. VIDEO=0 testa o app como está publicado."""
import os,re,subprocess
AQUI=os.path.dirname(os.path.abspath(__file__))
VIDEO=os.environ.get('VIDEO','1')!='0'
ARQ='videos/palavra-2026-12-14'
def _item(i,de,ate,oficial):
    return "{id:'%s',src:'%s.mp4',poster:'%s.jpg',titulo:'Palavra da semana',sub:'Vídeo de teste',de:'%sT00:00:00-03:00',ate:'%sT00:00:00-03:00'%s}"%(i,ARQ,ARQ,de,ate,',oficial:true' if oficial else '')
PALAVRAS='const PALAVRAS=['+','.join([_item('palavra-2026-12-14','2026-12-14','2027-01-01',False),_item('pv-2027-07-05','2027-07-05','2027-07-12',True),_item('pv-2027-07-12','2027-07-12','2027-07-19',True)])+'];'
RECS='const RECS=['+','.join("{id:'rec-%s',mes:'%s',src:'%s.mp4',poster:'%s.jpg'}"%(m,m,ARQ,ARQ) for m in('2027-06','2027-07'))+'];'
def poe(t):
    """troca os vídeos do index.html pelos de mentira"""
    if not VIDEO:return t
    for n,v in(('PALAVRAS',PALAVRAS),('RECS',RECS)):
        t,k=re.subn(r'const '+n+r'=\[[\s\S]*?\];',lambda m:v,t,count=1);assert k==1,n
    return t
def arquivo(u):
    """caminho do vídeo ou do pôster pedido pelo app, ou None"""
    if not VIDEO or '/'+ARQ+'.' not in u:return None
    ext=u.split('?')[0].split('.')[-1];p=os.path.join(AQUI,'fontes','video.'+ext)
    if not os.path.exists(p):
        fonte=['-f','lavfi','-i','testsrc2=s=640x360:r=15:d=20']
        saida=['-frames:v','1'] if ext=='jpg' else ['-f','lavfi','-i','sine=f=220:d=20','-c:v','libx264','-pix_fmt','yuv420p','-c:a','aac','-shortest','-movflags','+faststart']
        subprocess.run(['ffmpeg','-y','-loglevel','error',*fonte,*saida,p],check=True)
    return p
