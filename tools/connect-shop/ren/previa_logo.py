"""Prévia da logo nas medalhas (med) e no selo da barraca (loja), sugerida em 2/1/2027 e ainda sem resposta do Roger. Pede /home/claude/previa/ren/outfit800.ttf. Saída: medl-*.png e barracal.png."""
import sys,os
R=os.path.dirname(os.path.abspath(__file__))+'/';sys.path.insert(0,R);q=sys.argv[1]
if q=='med':
    s=open(R+'trof.py',encoding='utf-8').read().split("if __name__=='__main__'")[0]
    s=s.replace("    quadro(s,'med-'+q,","    marca(.86,(0,.02),-.02,-.10,M('cgb','#fffaf2',.28,0,.6) if q!='prata' else M('cgb','#ffffff',.28,0,.6),M('cgz','#ff5a3c',.25,.1,.5))\n    quadro(s,'medl-'+q,");g={'__file__':R+'trof.py','__name__':'x'};exec(compile(s,'t','exec'),g)
    g['medalha']('ouro');g['medalha']('prata',('#5a35a8','#e9e2ff'));g['medalha']('bronze',('#1c63b8','#dff0ff'))
else:
    s=open(R+'loja.py',encoding='utf-8').read().split("AR=(int(sys")[0]
    a="prisma(estr(.17,.078,5,0,.47),-.58,-.625,OU,.014,2)";assert a in s
    s=s.replace(a,"marca(.38,(0,.47),-.58,-.625,M('cgb','#fffaf2',.35,0,.5),M('cgz','#ffc83a',.3,.1,.5))").replace("s,'barraca'","s,'barracal'")
    g={'__file__':R+'loja.py','__name__':'x'};sys.argv=['x'];exec(compile(s,'t','exec'),g);g['AR']=(960,768,48);g['barraca']()
