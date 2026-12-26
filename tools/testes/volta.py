"""Quem usou em dezembro e só abre de novo dias ou meses depois da virada: explica, zera, não acusa sequência perdida e deixa ler."""
from base import *;import dados
from regras import regra_de
T="(()=>{const m=document.querySelector('#modal.on');return m?document.getElementById('m-t').textContent+' | '+document.getElementById('m-p').textContent:''})()"
async def main():
    C=Conta()
    async with async_playwright() as pw:
        nav=await navegador(pw)
        for hoje in('2027-01-02','2027-01-05','2027-01-20','2027-03-15','2027-12-20','2028-01-02'):
            b=Banco(regra_de());b.d['usuarios/testesilva']={'uid':GOOGLE['uid'],'at':1};b.contas[GOOGLE['uid']]=dict(GOOGLE);D=dados.rico('2026-12-28',75,12)
            a=Aparelho(nav,b,dict(GOOGLE));await a.liga(hoje+'T09:00:00-03:00',D,{**BASE_LS(hoje),'cig-tour27':'','cig-msg-'+hoje:''},espera=11);L=[]
            for _ in range(8):
                t=await a.js(T)
                if t:L.append(t[:230]);await a.js("document.getElementById('m-ok').click()")
                elif await a.js("!!document.querySelector('#tour.on')"):L.append('(passo a passo)');await a.js("(document.querySelector('#tr-pu')||[...document.querySelectorAll('#tour button')].find(e=>/Pular/.test(e.innerText))).click()")
                await a.passa(2500,3)
            S=await a.S();print(hoje);[print('    ',x) for x in L];h=await a.js("document.querySelector('#v-hoje').innerText.replace(/\\s+/g,' ').slice(0,420)");print('     HOJE:',h)
            C.ok(hoje+' zerou leituras',S['read']==[] and S['days']==[],(S['read'][:3],S['days'][:3]));C.ok(hoje+' anotações, livros e sermões ficaram',len(S['notes'])==4 and len(S['books'])==6 and len(S['sermons'])==3);C.ok(hoje+' sem erro',not a.erros,a.erros[:2]);C.ok(hoje+' nada recusado',not b.negados,b.negados[:2]);await a.limpa();await a.js("scrollTo(0,0)");await a.foto('volta-'+hoje);await a.c.close()
        junta(['volta-'+h for h in('2027-01-02','2027-01-05','2027-01-20','2027-03-15','2027-12-20','2028-01-02')],'volta',.42);await nav.close()
    C.fim()
if __name__=='__main__':asyncio.run(main())
