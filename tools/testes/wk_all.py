"""Todas as telas e as janelas principais no motor do Safari."""
import sys,json,dados;from wk import *;from base import ADMIN,GOOGLE,junta
AUD=open(__import__('os').path.dirname(__import__('os').path.abspath(__file__))+'/auditor.js').read()
nova=sys.argv[1]=='nova';tag=sys.argv[1];w=WK(nova,4461 if nova else 4462,95 if nova else 96,h=870)
D=dados.rico();ls={'cig-v1':json.dumps(D),'cig-tour27':'1','cig-tour':'1','cig-intro':'1','cig-acc':json.dumps({'e':'teste@gmail.com','at':1}),'cig-cloud':'1','cig-msg-2026-12-23':'1','cig-an-periodo-de-teste-2026-12-23':'1','cig-ou-sil':'1'}
cfg('2026-12-23T16:00:00-03:00',ls,GOOGLE);w.quadro('/index.html',390,844,12);print(tag,w.cap.get('browserVersion'),w.js('return [innerWidth,innerHeight]'),w.js('return window.__E'))
FECHA="document.querySelectorAll('.modal.on,.sheet.on,#an.on,#tour.on,#il-3d.on').forEach(e=>e.classList.remove('on'));document.body.style.overflow=''"
w.js(FECHA);F=[]
def olha(n,sel):
    r=w.js('return ('+AUD+')(arguments[0])',sel);r=[x for x in r if x[0] not in('toque pequeno','letra pequena','botão ou campo sem nome')] if isinstance(r,list) else r;e=w.js('const e=window.__E;window.__E=[];return e')
    if r or e:print(n,'AUD',str(r)[:300],'ERROS',str(e)[:300],flush=True)
    w.foto(f'{tag}-{n}');F.append(f'{tag}-{n}')
for t in ['hoje','plano','conq','jejum','perfil','mais','livros','est','pulpito','busca','grifos','ilus','ler','notas','obj','pvl','cartas','vsal','rtano','sec','lembrete','cfg','nov','sug','priv','rec']:
    w.js("window.__X(\"show('\"+arguments[0]+\"')\")",t);time.sleep(.7);olha(t,'#v-'+t)
for n,x,sel in [('leitura','openDay(4)','#sheet'),('versiculo',"document.querySelector('#sh-text .vs').click()",'#vsm'),('niveis','lvlsOpen()','#lvs'),('perfil-ed','peAbre(2)','#pe-sh'),('galeria','pgAbre()','#pg-sh'),('ilustra',"openIl('arca-noe')",'#il-sh'),('arruma',"eaAbre()",'#ea-sh'),('decora','epAbre()','#ep-sh'),('pregacao',"pnAbre(null,'novo')",'#pn-sh'),('carta','ctEscreve()','#ct-sh'),('oracao',"document.querySelector('#h-po button,#h-po').click()",'#po-sh'),('objetivo',"document.getElementById('og-new').click()",'#og'),('retro','rtAbre(0)','#rt-sh'),('passo','boasVindas()','#tour'),('sermao',"document.querySelector('[data-sr]').click()",'#ser')]:
    if n!='versiculo':w.js(FECHA)
    r=w.js("try{window.__X(arguments[0]);return ''}catch(e){return String(e)}",x)
    if r:print(n,'ERRO AO ABRIR',r[:200])
    time.sleep(1.3);olha('j-'+n,sel)
w.fim();print(len(F),'telas')
for i in range(0,len(F),10):junta(F[i:i+10],f'wk-{tag}-{i//10}',.5)
