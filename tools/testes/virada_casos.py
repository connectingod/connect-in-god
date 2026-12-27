"""Virada para 2027, por tipo de pessoa (27/12/2026): ordem das janelas na primeira abertura, cadastro novo em janeiro e painel do líder.
Vídeos verdadeiros de janeiro: rodar com VIDEO=0 e olhar #h-pv e #h-rc nas datas."""
import asyncio,json,os
from base import *;import dados
from regras import regra_de
LSB={'cig-cloud':'1','cig-cloud-ask':'1','cig-ou-sil':'1','cig-dono':GOOGLE['uid'],'cig-tour':'1','cig-intro':'1','cig-first':'2026-12-01'}
ABERTA="""()=>{const o=(s,f)=>document.querySelector(s+'.on')?[f()]:[];return [...o('#modal',()=>['m',document.getElementById('m-t').textContent]),...o('#tour',()=>['t','passo a passo']),...o('#an',()=>['a','imagem']),...[...document.querySelectorAll('.sheet.on')].filter(e=>e.id!=='an').map(e=>['s',e.id])]}"""
VIRA,AJ,TOUR,IMG='O plano de 2027 começou, Teste!','Seu plano foi ajustado, Teste!','passo a passo','imagem'
def banco():
    b=Banco(regra_de());b.d['usuarios/testesilva']={'uid':GOOGLE['uid'],'at':1};b.contas[GOOGLE['uid']]=dict(GOOGLE);return b
async def janelas(a):
    v=[];q=0
    for _ in range(70):
        if q>5:break
        L=await a.p.evaluate(ABERTA)
        if not L:q+=1;await a.passa(1200,2);continue
        q=0;k,t=L[0]
        if len(L)>1:v.append('JUNTAS')
        if not v or v[-1]!=t:v.append(t)
        await a.js({'m':"document.getElementById('m-ok').click()",'t':"(document.getElementById('tr-ok')||document.getElementById('tr-next')).click()",'a':"document.getElementById('an-x').click()",'s':"document.querySelector('.sheet.on .x').click()"}[k]);await a.passa(700)
    return v
async def main(so=os.environ.get('SO','')):
    n=0;F=[]
    def ok(t,c,x=''):
        nonlocal n;n+=1;print('  ok  ' if c else 'FALHOU',t,'' if c else x)
        if not c:F.append(t)
    async with async_playwright() as pw:
        nav=await navegador(pw)
        async def caso(nome,prof,q,quer,noite=False):
            b=banco();D=dados.rico('2026-12-31',75,10);D['prof'].update({'nasc':'2005-06-15','bat':'',**prof});a=Aparelho(nav,b,dict(GOOGLE))
            await a.liga(q+':00-03:00',None,{**LSB,'cig-v1':json.dumps(D)},espera=11);v=await janelas(a);ok(nome,v==quer,v)
            ls=await a.js("Object.fromEntries(Object.entries(localStorage))");ok(nome+': sem erro',not a.erros and not b.negados,[a.erros[:2],b.negados[:2]]);await a.c.close()
            if not noite:return
            a=Aparelho(nav,b,dict(GOOGLE));await a.liga(q[:11]+'21:00:00-03:00',None,ls,espera=11);v=await janelas(a);ok(nome+': à noite não repete',v==[],v);await a.c.close()
        if so=='painel':caso=lambda *a:asyncio.sleep(0)
        ATR='Feliz aniversário, Teste, com um pouquinho de atraso!';BAT='Feliz aniversário de batismo, Teste!'
        await caso('dia 1º',{},'2027-01-01T08:00',[VIRA,TOUR,IMG])
        await caso('primeira abertura no dia 3',{},'2027-01-03T08:00',[VIRA,AJ,TOUR,IMG],True)
        await caso('aniversário no dia 1º',{'nasc':'2005-01-01'},'2027-01-01T08:00',[VIRA,TOUR,'Feliz aniversário, Teste!',IMG])
        await caso('aniversário em 29/12, atrasado',{'nasc':'2005-12-29'},'2027-01-01T08:00',[VIRA,TOUR,ATR,IMG])
        await caso('batismo no dia 1º',{'bat':'2020-01-01'},'2027-01-01T08:00',[VIRA,TOUR,BAT,IMG])
        await caso('tudo junto no dia 2',{'nasc':'2005-12-30','bat':'2020-01-02'},'2027-01-02T08:00',[VIRA,AJ,TOUR,ATR,BAT,IMG],True)
        # painel: quem ainda não abriu o app em 2027 aparece zerado
        for q,quer in(('2026-12-31T20:00',False),('2027-01-01T09:00',True)):
            b=banco();dados.semente(b,'2026-12-30');b.contas[ADMIN['uid']]=dict(ADMIN);a=Aparelho(nav,b,dict(ADMIN),google=dict(ADMIN));await a.liga(q+':00-03:00',dados.rico('2026-12-31',75,10),{**LSB,'cig-dono':ADMIN['uid']},espera=11);await a.limpa();await a.x("show('adm')");await a.passa(3000,4)
            r=json.loads(await a.x("JSON.stringify(ADM.rows.map(r=>[r.xp,r.leituras,r.seq,Object.keys(r.meses||{}).length]))"));ok('painel em '+q,len(r)>3 and all(x==[0,0,0,0] for x in r)==quer,r);await a.c.close()
        await nav.close()
    print(n,'conferências,',len(F),'falhas',F)
asyncio.run(main())
