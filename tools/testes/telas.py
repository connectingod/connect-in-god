"""Celular deitado, tablet, computador e letra grande do sistema: tela a tela."""
from base import *;import dados
AUD=open(AQUI+'/auditor.js').read()
async def main():
    async with async_playwright() as pw:
        nav=await navegador(pw)
        for nome,w,h,mov in(('deitado',844,390,True),('tablet',820,1180,True),('computador',1440,900,False),('dobrável',280,653,True)):
            a=await celular(nav,'2026-12-23T16:00:00-03:00',dados.rico(),dados.semente(Banco()),w=w,h=h,movel=mov,escala=1);R=[]
            for t in['hoje','plano','conq','jejum','perfil','mais','livros','est','pulpito','busca','grifos','ilus','ler','notas','obj','cartas','rtano','sec','lembrete','cfg','nov','sug','priv']:
                await a.vai(t);await a.passa(500);await a.limpa()
                for r in await a.js(AUD,'#v-'+t):
                    if r[0] not in('toque pequeno','letra pequena','botão ou campo sem nome') and r[1] not in('.sr','.on.ok','.on'):R.append((t,)+tuple(r))
                if nome in('deitado','computador') and t in('hoje','est','perfil'):await a.foto(f't6-{nome}-{t}')
            for n,x,s in[('leitura','openDay(4)','#sheet'),('carta','ctEscreve()','#ct-sh'),('arruma','eaAbre()','#ea-sh'),('pregacao',"pnAbre(null,'novo')",'#pn-sh'),('niveis','lvlsOpen()','#lvs'),('passo','boasVindas()','#tour'),('oracao',"document.querySelector('#h-po button,#h-po').click()",'#po-sh')]:
                await a.limpa();await a.x(x);await a.passa(900,2)
                for r in await a.js(AUD,s):
                    if r[0] not in('toque pequeno','letra pequena','botão ou campo sem nome') and r[1]!='#mf-gl':R.append((n,)+tuple(r))
                if nome=='deitado':await a.foto(f't6-{nome}-{n}')
            print(nome,w,'x',h,'problemas',len(R),R[:12],'erros',a.erros[:3],flush=True);await a.c.close()
        await nav.close()
asyncio.run(main())
