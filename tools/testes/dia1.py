"""Movimento de um dia cheio (1º de janeiro) no banco: uma pessoa faz tudo o que dá para fazer, com o grupo já tendo comentado e curtido.
Conta leituras (com as que as regras fazem a cada gravação) e gravações por etapa, e projeta o dia para grupos maiores.
Limite gratuito: 50 mil leituras, 20 mil gravações e 20 mil exclusões por dia. python3 dia1.py [pessoas]"""
from base import *;import dados,collections,sys
from regras import regra_de
class BC(Banco):
    def __init__(s,*a):super().__init__(*a);s.lei=collections.Counter();s.gra=collections.Counter();s.exc=0
    def fala(s,u,k,a):
        r=super().fala(u,k,a);p=a[0];c=p.split('/')[0]+('/'+p.split('/')[2] if p.count('/')>1 else '')
        if k=='get':s.lei[c]+=1
        elif k=='lista':s.lei[c]+=max(1,len(r.get('L',[])))
        elif k=='conta':s.lei[c]+=max(1,(r.get('n',0)+999)//1000)
        elif k=='del':s.exc+=1
        elif k=='set':
            s.gra[c]+=1;x={'palavras/comentarios':2,'notificacoes/itens':3}.get(c,1)
            if c=='palavras/comentarios' and a[1].get('pai'):x+=1+(a[1]['pai']!=a[1]['raiz'])
            s.lei['(regras)']+=x
        return r
    def zera(s):r=(sum(s.lei.values()),sum(s.gra.values()),s.exc,dict(s.lei),dict(s.gra));s.lei.clear();s.gra.clear();s.exc=0;return r
VID="{id:'pv-2027-01-01',src:'videos/palavra-2026-12-14.mp4',poster:'videos/palavra-2026-12-14.jpg',titulo:'Palavra da semana',sub:'Primeira do ano',de:'2027-01-01T00:00:00-03:00',ate:'2027-01-08T00:00:00-03:00',oficial:true}"
REC="{id:'rec-2027-01',mes:'2027-01',src:'videos/palavra-2026-12-14.mp4',poster:'videos/palavra-2026-12-14.jpg'}"
def enche(b,n,quando):
    """n pessoas; metade comenta a Palavra e um quarto as recomendações; cada uma curte uns 3 comentários"""
    t=dados.ms(quando);D=b.d
    for i in range(n):
        u=f'u{i:04d}';D['members/'+u]={'nome':f'Pessoa {i}','apelido':f'P{i}','user':f'pessoa{i}','ultimo':t,'leituras':1,'dias':1,'seq':1,'xp':10,'nivel':1};D['usuarios/pessoa%d'%i]={'uid':u,'at':t};D['avatares/'+u]={'foto':'data:image/jpeg;base64,/9j/4AAQSkZJRg==','at':t}
        for vid,de,lk in(('pv-2027-01-01',2,3),('rec-2027-01',4,1)):
            P=f'palavras/{vid}/';D[P+'vistas/'+u]={'at':t}
            if i%10<6:D[P+'curtidas/'+u]={'at':t}
            if i%de==0:D[P+f'comentarios/k{i}']={'uid':u,'nome':f'P{i}','user':f'pessoa{i}','texto':'Que palavra boa! Falou comigo.','at':t-i*6e3}
            for j in range(lk):c=((i*7+j*3)%max(1,n//de))*de;D[P+f'ccurtidas/k{c}_{u}']={'cid':f'k{c}','at':t-i*3e3}
async def dia(nav,n):
    b=BC(regra_de());enche(b,n,'2027-01-01T08:00');b.d['usuarios/testesilva']={'uid':GOOGLE['uid'],'at':1};b.contas[GOOGLE['uid']]=dict(GOOGLE);D=dados.rico('2026-12-30',40,8);R=[]
    a=Aparelho(nav,b,dict(GOOGLE));await a.liga('2027-01-01T09:00:00-03:00',D,{**BASE_LS('2027-01-01'),'cig-tour27':''},espera=11);x=a.x;cl=lambda s:a.js("s=>{const e=document.querySelector(s);if(!e)throw Error('não achei '+s);e.click()}",s)
    async def et(nome):
        r=b.zera();R.append((nome,)+r[:3]);DET[nome]=r[3:]
    DET={}
    await x("PALAVRAS.push("+VID+");RECS.push("+REC+");rPalavra();rRecH()")
    await avisos(a);await a.limpa();await a.passa(6000,4);await et('abre o app')
    await x('openDay(0)');await a.passa(1500,2);await a.js("document.querySelector('#sh-text .vs').click()");await a.passa(700);await a.js("document.querySelector('#vsm [data-hc=y]').click()");await a.passa(900)
    for i in range(6):await a.js("k=>{const e=document.getElementById('sh-note');e.value+=' Escrevendo a anotação do dia, parte '+k+'.';e.dispatchEvent(new Event('input',{bubbles:true}))}",i);await a.passa(6000,2)
    await a.js("document.getElementById('sheet').scrollTop=1e7");await a.passa(130000,8);await a.js("document.getElementById('sheet').scrollTop=1e7");await a.passa(900,2);await cl('#sh-done');await a.passa(9000,4);await avisos(a);await a.limpa();await a.passa(6000,3);await et('lê, grifa e anota')
    await a.vai('hoje');await cl('#pv-pl');await a.passa(4000,3);await cl('#pvso [data-pvs=lk]');await a.passa(2000,2);await et('vê e curte a Palavra')
    for v in range(3):
        await cl('#pvso [data-pvs=cm]');await a.passa(5000,4)
        if v==0:
            await et('abre os comentários (1ª vez)');await a.js("(()=>{const e=document.getElementById('pvc-t');e.value='Amém! Que começo de ano.';e.dispatchEvent(new Event('input',{bubbles:true}))})()");await cl('#pvc-go');await a.passa(4000,3);await et('comenta')
            for k in range(3):await a.js("k=>{const L=[...document.querySelectorAll('#pvc-b [data-pvl]')].filter(e=>e.getAttribute('aria-pressed')!=='true');if(L[k])L[k].click()}",k);await a.passa(1500,2)
            await et('curte 3 comentários')
        elif v==1:await et('reabre os comentários')
        await cl('#pvc-x');await a.passa(1200,2)
    await et('reabre de novo')
    if not a.erros:pass
    await cl('#h-rc [data-rcp]');await a.passa(4000,3);await et('abre as recomendações');await cl('#rcso [data-pvs=cm]');await a.passa(5000,4);await et('comentários das recomendações');await cl('#pvc-x');await a.passa(700);await cl('#rcp-x');await a.passa(700)
    LS=await a.js("Object.fromEntries(Object.entries(localStorage))");er=list(a.erros);await a.c.close()
    c=Aparelho(nav,b,a.conta);await c.liga('2027-01-01T19:00:00-03:00',None,LS,espera=11);await c.x("PALAVRAS.push("+VID+");RECS.push("+REC+");rPalavra();rRecH()");await avisos(c);await c.limpa();await c.passa(6000,4);await et('reabre o app à noite')
    await c.js("document.querySelector('#pvso [data-pvs=cm]').click()");await c.passa(5000,4);await et('comentários à noite');await c.limpa();await c.passa(600000,20);await et('10 min com o app aberto');er+=c.erros;await c.c.close()
    return R,DET,er,b.negados
async def main(*ns):
    async with async_playwright() as pw:
        nav=await navegador(pw)
        for n in map(int,ns or('50','200')):
            R,DET,er,neg=await dia(nav,n);L=sum(r[1] for r in R);G=sum(r[2] for r in R)
            print(f'== {n} pessoas: cada uma gasta {L} leituras e {G} gravações no dia; o grupo, {L*n:,} de 50.000 leituras e {G*n:,} de 20.000 gravações'.replace(',','.'))
            for r in R:print(f'   {r[0]:34}{r[1]:6} leituras {r[2]:4} gravações {r[3]:3} exclusões',DET[r[0]] if '-v' in os.environ.get('V','') else '')
            if er or neg:print('   ERROS',er[:3],neg[:3])
        await nav.close()
if __name__=='__main__':asyncio.run(main(*sys.argv[1:]))
