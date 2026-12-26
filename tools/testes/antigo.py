from base import *;import dados
AUD=open(AQUI+'/auditor.js').read()
async def main():
    async with async_playwright() as pw:
        for v in ['110.0.1','119.0.2']:
            nav=await pw.chromium.launch(executable_path=AQUI+f'/velhos/chrome-{v}',args=['--no-sandbox','--use-gl=swiftshader'],chromium_sandbox=False)
            for tema in('light','dark'):
                a=await celular(nav,'2026-12-23T16:00:00-03:00',dados.rico(),dados.semente(Banco()),tema=tema,escala=1);R=[];F=[]
                for t in['hoje','plano','conq','jejum','perfil','mais','livros','est','pulpito','busca','grifos','ilus','ler','notas','obj','cartas','rtano','sec','lembrete','cfg','nov','sug','priv','rec','pvl','vsal']:
                    await a.vai(t);await a.passa(500);await a.limpa();R+=[(t,)+tuple(r) for r in await a.js(AUD,'#v-'+t) if r[0] not in('toque pequeno','letra pequena','botão ou campo sem nome') and r[1] not in('.sr','.on.ok','.on')]
                for n,x,s in[('leitura','openDay(4)','#sheet'),('carta','ctEscreve()','#ct-sh'),('arruma','eaAbre()','#ea-sh'),('pregacao',"pnAbre(null,'novo')",'#pn-sh'),('niveis','lvlsOpen()','#lvs'),('ilustra',"openIl('arca-noe')",'#il-sh'),('perfil-ed','peAbre(2)','#pe-sh'),('coment',"document.querySelector('#pvso [data-pvs]:not([data-pvs=lk])').click()",'#pvc-sh')]:
                    await a.limpa()
                    try:await a.x(x)
                    except Exception as e:R.append((n,'ERRO',str(e)[:160]))
                    await a.passa(900,2);await a.foto(f'ant-{v[:3]}-{tema}-{n}');F.append(f'ant-{v[:3]}-{tema}-{n}')
                print(v,tema,'problemas',R[:8],'erros',a.erros[:4],flush=True);junta(F,f'ant-{v[:3]}-{tema}',.5);await a.c.close()
            await nav.close()
asyncio.run(main())
