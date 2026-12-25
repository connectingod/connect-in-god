"""Quantas leituras e gravações o app gasta por abertura, para comparar com o limite gratuito do Firestore (50 mil leituras e 20 mil gravações por dia)."""
from base import *;import dados,collections
class BC(Banco):
    def __init__(s,*a):super().__init__(*a);s.lei=collections.Counter();s.gra=collections.Counter()
    def fala(s,u,k,a):
        r=super().fala(u,k,a);p=a[0];c=p.split('/')[0]+('/'+p.split('/')[2] if p.count('/')>1 else '')
        if k=='get':s.lei[c]+=1
        elif k=='lista':s.lei[c]+=max(1,len(r.get('L',[])))
        elif k=='conta':s.lei[c]+=max(1,(r.get('n',0)+999)//1000)
        elif k in('set','del'):s.gra[c]+=1
        return r
def enche(b,n,vid):
    t=dados.ms('2026-12-23T09:00');D=b.d;P=f'palavras/{vid}/'
    for i in range(n):
        u=f'u{i:04d}';D['members/'+u]={'nome':f'Pessoa {i}','apelido':f'P{i}','user':f'pessoa{i}','ultimo':t,'leituras':3,'dias':3,'seq':1,'xp':30,'nivel':1};D['usuarios/pessoa%d'%i]={'uid':u,'at':t};D['avatares/'+u]={'foto':'data:image/jpeg;base64,/9j/4AAQSkZJRg==','at':t};D[P+'vistas/'+u]={'at':t}
        if i%10<6:D[P+'curtidas/'+u]={'at':t}
        if i%2:D[P+f'comentarios/k{i}']={'uid':u,'nome':f'P{i}','user':f'pessoa{i}','texto':'Que palavra boa!','at':t-i*6e4}
        if i%10<8 and n>1:D[P+f'ccurtidas/k{(i//4)*2+1}_{u}']={'cid':f'k{(i//4)*2+1}','at':t}
async def main():
    async with async_playwright() as pw:
        nav=await navegador(pw)
        for n in(20,50,100,200):
            b=BC();enche(b,n,'palavra-2026-12-14');b.d['usuarios/testesilva']={'uid':GOOGLE['uid'],'at':1};b.contas[GOOGLE['uid']]=dict(GOOGLE);D=dados.rico()
            a=await celular(nav,'2026-12-23T08:00:00-03:00',D,b);await a.passa(6000,4);r0=dict(b.lei);g0=dict(b.gra);tot=sum(b.lei.values());b.lei.clear();b.gra.clear()
            # segunda abertura no mesmo dia, no mesmo celular
            LS=await a.js("Object.fromEntries(Object.entries(localStorage))");await a.c.close();c=Aparelho(nav,b,dict(GOOGLE));await c.liga('2026-12-23T12:00:00-03:00',None,LS,espera=11);await c.passa(6000,4);r1=dict(b.lei);g1=dict(b.gra);b.lei.clear();b.gra.clear()
            # 10 minutos com o app aberto
            await c.limpa();await c.passa(600000,20);r2=dict(b.lei);g2=dict(b.gra);b.lei.clear();b.gra.clear()
            # volta ao app depois de 20 min
            await c.js("(()=>{Object.defineProperty(document,'hidden',{configurable:true,get:()=>window.__h});window.__h=true;document.dispatchEvent(new Event('visibilitychange'))})()");await c.p.clock.fast_forward(20*60*1000);await c.js("(()=>{window.__h=false;document.dispatchEvent(new Event('visibilitychange'))})()");await c.passa(9000,5);r3=dict(b.lei)
            print(f'{n} pessoas | 1ª abertura {tot} {r0} grava {g0}\n   | 2ª abertura {sum(r1.values())} {r1} grava {g1}\n   | 10 min aberto {sum(r2.values())} {r2} grava {g2}\n   | volta depois de 20 min {sum(r3.values())} {r3}');await c.c.close()
        await nav.close()
if __name__=="__main__":asyncio.run(main())
