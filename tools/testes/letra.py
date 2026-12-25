"""Letra da leitura no máximo, 320 px e palavras enormes sem espaço: nada pode sair da tela."""
from base import *;import dados
AUD=open(AQUI+'/auditor.js').read()
async def main():
    C=Conta()
    async with async_playwright() as pw:
        nav=await navegador(pw);D=dados.rico();D['prof'].update(name='Maria Fernanda Aparecida Lima',full='Maria Fernanda Aparecida dos Santos Lima de Oliveira Souza',user='maria.fernanda_santo',fs=28);D['notes']['2']='Palavramuitocompridasemespaconenhumparaversequebraalinhaoupassadatela '*3
        D['goals'].append({'id':'g9','t':'Umobjetivocomumapalavraenormesemespaconenhumquepoderiapassardatela','st':'','cat':'esp','pz':12,'v':{'b':18,'c':119,'n':105,'t':'Tua palavra é lâmpada para meus pés e luz para meu caminho.','tr':'bl'}});D['sermons'][0]['t']='Umtitulodesermaocomumapalavraenormesemespaconenhum e continua';D['preg'][0]['igreja']='Primeira Igreja Batista Missionária do Bairro Nova Esperança de Iguaba Grande';D['books'][0]['t']='Umlivrocomumtituloenormesemnenhumespacoparaquebrar'
        a=await celular(nav,'2026-12-23T16:00:00-03:00',D,dados.semente(Banco()),w=320,h=568);R=[];F=[]
        for t in['hoje','plano','conq','jejum','perfil','mais','livros','est','pulpito','grifos','notas','obj','cartas','cfg','vsal']:
            await a.vai(t);await a.passa(400);await a.limpa();R+=[(t,)+tuple(r) for r in await a.js(AUD,'#v-'+t) if r[0] not in('toque pequeno','letra pequena','botão ou campo sem nome') and r[1] not in('.sr','.on.ok','.on')]
            if t in('perfil','notas','obj','livros'):await a.foto('letra-'+t);F.append('letra-'+t)
        await a.vai('pulpito');await a.js("document.getElementById('sg-p').click()");await a.passa(400);R+=[('pregações',)+tuple(r) for r in await a.js(AUD,'#v-pulpito') if r[0] not in('toque pequeno','letra pequena','botão ou campo sem nome')];await a.foto('letra-preg');F.append('letra-preg')
        for n,x,s in[('leitura','openDay(4)','#sheet'),('sermao','openSer("s1")','#ser'),('prega','rPrg','#prg-sh'),('cfg-lvl','lvlsOpen()','#lvs'),('coment',"document.querySelector('#pvso [data-pvs]:not([data-pvs=lk])').click()",'#pvc-sh'),('card',"document.getElementById('vv-card').click()",'#cm')]:
            if n!='prega':await a.limpa();await a.x(x)
            else:await a.js("document.getElementById('se-prg').click()")
            await a.passa(1000,2);R+=[(n,)+tuple(r) for r in await a.js(AUD,s) if r[0] not in('toque pequeno','letra pequena','botão ou campo sem nome') and r[1]!='#mf-gl'];await a.foto('letra-'+n);F.append('letra-'+n)
        C.ok('nada fora da tela',not R,R[:14]);C.ok('sem erro',not a.erros,a.erros[:3]);junta(F,'letra',.36);await nav.close()
    C.fim()
asyncio.run(main())
