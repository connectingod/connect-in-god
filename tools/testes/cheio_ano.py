"""Backup e velocidade com um ano inteiro de uso (26/12/2026). Três pessoas: uso normal, intenso (líder que prega) e demais (passa do limite: o app tem de dizer).
O documento do Firestore aceita 1 MB; acima disso a gravação é recusada. Celular antigo não tem CompressionStream e manda sem compactar (CIG1).
python3 cheio_ano.py [normal intenso demais]"""
from base import *;import dados,random,json,glob
from regras import regra_de
R=random.Random(5)
_v=[]
for f in range(1,67):
    for c in json.load(open(f'../../books/{f}.json',encoding='utf8')):
        if isinstance(c,list):_v+=[x for x in c if isinstance(x,str)]
_w=[v.split() for v in _v if len(v)>40]
def txt(n):
    o=[];t=0
    while t<n:
        v=R.choice(_w);k=R.randrange(3,9);i=R.randrange(0,max(1,len(v)-k));p=' '.join(v[i:i+k]);o.append(p);t+=len(p)+1
        if R.random()<.12:o.append('\n')
    return ' '.join(o)[:n]
PF={'normal':dict(notas=(150,160),grifos=120,cartas=(12,900),orc=(25,300),ser=(4,2500),preg=8,livros=8,jej=12,obj=8,foto=60000),
    'intenso':dict(notas=(360,500),grifos=1500,cartas=(30,2000),orc=(200,500),ser=(60,6000),preg=110,livros=35,jej=80,obj=25,foto=90000),
    'demais':dict(notas=(365,1500),grifos=2500,cartas=(40,3000),orc=(365,1500),ser=(110,9000),preg=200,livros=60,jej=150,obj=50,foto=120000)}
HOJE='2027-12-28'
def pessoa(k):
    p=PF[k];D=dados.rico(HOJE,361,361);t0=dados.ms('2027-01-01T08:00');dia=lambda i:dados.datetime.date(2027,1,1)+dados.datetime.timedelta(days=i%361)
    D['notes']={str(i):txt(R.randrange(p['notas'][1]//2,p['notas'][1]*3//2)) for i in range(p['notas'][0])}
    H={}
    while len(H)<p['grifos']:b,c,n=R.randrange(66),R.randrange(1,20),R.randrange(1,25);H[f'{b}-{c}-{n}']={'c':R.choice('ygbpkro'),'t':txt(R.randrange(60,220)),'at':t0+len(H)*9e6}
    D['hl']=H;D['cartas']=[{'id':f'c{i}','t':txt(p['cartas'][1]),'escrita':str(dia(i*6)),'abre':str(dia(i*6+31)),'lida':1} for i in range(p['cartas'][0])]
    D['orc']=[{'id':f'o{i}','t':txt(p['orc'][1]),'d':str(dia(i)),'at':t0+i*864e5,'up':t0+i*864e5,'rd':'','rt':''} for i in range(p['orc'][0])]
    s0=D['sermons'][0];D['sermons']=[{**s0,'id':f's{i}','t':txt(40),'n':txt(p['ser'][1]),'tp':[txt(60) for _ in range(5)],'tc':['']*5,'hs':{}} for i in range(p['ser'][0])]
    g0=D['preg'][0];D['preg']=[{**g0,'id':f'p{i}','ser':f"s{i%p['ser'][0]}",'msg':txt(40),'data':str(dia(i*3))} for i in range(p['preg'])]
    b0=D['books'][0];D['books']=[{**b0,'id':f'b{i}','m':i%12+1,'t':txt(30),'a':txt(18),'s':'Lido','fim':str(dia(i*5))} for i in range(p['livros'])]
    j0=D['jej'][0];D['jej']=[{**j0,'id':f'j{i}','ini':t0+i*432e6,'fim':t0+i*432e6+43e6,'mot':txt(40)} for i in range(p['jej'])]
    o0=D['goals'][0];D['goals']=[{**o0,'id':f'g{i}','t':txt(50)} for i in range(p['obj'])]
    import base64;D['prof']={**D['prof'],'photo':'data:image/jpeg;base64,/9j/'+base64.b64encode(R.randbytes(p['foto']*3//4)).decode()};return D
class B1(Banco):
    def fala(s,u,k,a):
        if k=='set' and len(json.dumps(a[1],ensure_ascii=False).encode())>1048576:s.grande=getattr(s,'grande',0)+1;return {'erro':'invalid-argument'}
        return super().fala(u,k,a)
async def main(*qs):
    async with async_playwright() as pw:
        nav=await navegador(pw)
        for q in qs or PF:
            for antigo in(False,True):
                D=pessoa(q);J=json.dumps(D,ensure_ascii=False);b=B1(regra_de());b.d['usuarios/testesilva']={'uid':GOOGLE['uid'],'at':1};b.contas[GOOGLE['uid']]=dict(GOOGLE)
                a=Aparelho(nav,b,dict(GOOGLE))
                if antigo:await a.c.add_init_script('delete window.CompressionStream;delete window.DecompressionStream') if getattr(a,'c',None) else None
                await a.liga(HOJE+'T09:00:00-03:00',D,{**BASE_LS(HOJE),'cig-tour27':'1'},espera=11)
                if antigo:await a.js('delete window.CompressionStream')
                await avisos(a);await a.limpa();await a.x("S.prof.name='Teste 2';saveLocal();clPush()");await a.passa(8000,4)
                g=b.d.get('backups/'+GOOGLE['uid'],{});r=await a.x("(async()=>({t:(await bkMake()).length,sem:(await bkMake({...S,prof:{...S.prof,photo:''}})).length,ls:JSON.stringify(S).length,falha:clFail,txt:document.getElementById('cl-txt').textContent}))()")
                print(f"{q:8}{'sem compactar' if antigo else 'compactado':14} app no celular {r['ls']/1e3:7.0f} mil letras | backup {r['t']/1e3:6.0f} mil ({r['sem']/1e3:.0f} sem foto) | gravou {len(g.get('data',''))/1e3:.0f} mil | recusados por tamanho {getattr(b,'grande',0)} | {r['txt']}")
                if not antigo:
                    v=await a.x("(()=>{const m={};const T=(n,f)=>{const t=performance.now();for(let i=0;i<3;i++)f();m[n]=+((performance.now()-t)/3).toFixed(1)};T('salvar',()=>{S.x=Math.random();saveLocal()});for(const k of ['hoje','plano','conq','jejum','perfil','notas','cartas','objs','livros','pulpito','grifos','sec','est','rtano'])try{T(k,()=>show(k))}catch(e){m[k]='x '+e.message.slice(0,30)}return m})()");print('        ms por tela:',v)
                # o backup de um celular novo abre num antigo, e o contrário
                print('        abre em celular antigo e novo:',await a.x("(async()=>{const j=JSON.stringify(S),C=window.CompressionStream,D=window.DecompressionStream,o=[];const c1=await bkMake();window.CompressionStream=undefined;const c2=await bkMake();for(const c of [c1,c2])for(const d of [D,undefined]){window.DecompressionStream=d;o.push(JSON.stringify(await bkRead(c))===j)}window.CompressionStream=C;window.DecompressionStream=D;return o.join()})()"))
                if a.erros:print('   ERROS',a.erros[:3])
                await a.c.close()
        await nav.close()
import sys
if __name__=='__main__':asyncio.run(main(*sys.argv[1:]))
