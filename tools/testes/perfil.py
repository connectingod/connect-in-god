from base import *;import dados
from regras import regra_de
from p5 import poe,cl,toast
async def main():
    C=Conta()
    async with async_playwright() as pw:
        nav=await navegador(pw);D=dados.rico();b=Banco(regra_de());b.d['usuarios/testesilva']={'uid':GOOGLE['uid'],'at':1};a=await celular(nav,'2026-12-23T16:00:00-03:00',D,b);X=a.x
        sv=lambda n:a.js("n=>[...document.querySelectorAll('#pe-sh .pfx')][n-1].querySelector('.pf-sv').click()",n)
        await a.vai('perfil');await X('peAbre(2)');await a.passa(300);await poe(a,'#pf-full','Nome Abandonado');await a.js("document.getElementById('pe-x').click()");await a.passa(200);await X('peAbre(4)');await a.passa(200);await poe(a,'#pf-bat','2020-02-02');await sv(4);await a.passa(500);p=(await a.S())['prof'];C.ok('batismo salvo sem levar o nome abandonado',p['bat']=='2020-02-02' and p['full']=='Teste Silva' and p['pers']=='davi' and p['persW'] and p['user']=='testesilva',p['full'])
        await poe(a,'#pf-bat','2031-01-01');await sv(4);C.ok('batismo no futuro recusado',(await a.S())['prof']['bat']=='2020-02-02' and 'futuro' in await toast(a));await poe(a,'#pf-pers-w','Motivo novo');await sv(3);await a.passa(300);p=(await a.S())['prof'];C.ok('motivo do personagem salvo',p['persW']=='Motivo novo' and p['bat']=='2020-02-02',p)
        await X('peAbre(2)');await a.passa(300);await poe(a,'#pf-full','Ana de Souza');await poe(a,'#pf-name','Ana');await poe(a,'#pf-nasc','2000-05-05');await a.js("document.querySelector('#pf-gn [data-gn=F]').click()");await sv(2);await a.passa(900);p=(await a.S())['prof'];C.ok('nome, apelido e gênero salvos',[p['full'],p['name'],p['genero'],p['bat']]==['Ana de Souza','Ana','F','2020-02-02'],p);C.ok('sem erro',not a.erros and not b.negados,[a.erros,b.negados[:2]]);await nav.close()
    C.fim()
asyncio.run(main())
