"""Voltar: de cada tela, abre as outras pelos botões e confere se o voltar leva para onde a pessoa estava."""
from base import *;import dados
async def main():
    C=Conta()
    async with async_playwright() as pw:
        nav=await navegador(pw);a=await celular(nav,'2026-12-23T16:00:00-03:00',dados.rico(),dados.semente(Banco()),escala=1);R=[];n=0
        for o in['hoje','plano','conq','jejum','perfil','mais','livros','pulpito','ilus','cfg','notas','cartas','priv','sug','nov','rtano','vsal']:
            await a.vai(o);await a.limpa();ks=await a.js("o=>[...document.querySelectorAll('#v-'+o+' [data-go]')].filter(e=>e.offsetParent).map(e=>e.dataset.go)",o)
            for k in dict.fromkeys(ks):
                await a.js("t=>[...document.querySelectorAll('.tabs [data-v]')].find(e=>e.dataset.v===t)?.click()",'hoje');await a.passa(150)
                if o!='hoje':await a.vai(o)
                await a.limpa();await a.js("([o,k])=>[...document.querySelectorAll('#v-'+o+' [data-go]')].find(e=>e.offsetParent&&e.dataset.go===k).click()",[o,k]);await a.passa(350);v=await a.js("document.querySelector('.view.on').id.slice(2)")
                if v!=k:R.append([o,k,'abriu',v]);continue
                b=await a.js("()=>{const v=document.querySelector('.view.on'),b=[...v.querySelectorAll('.vbk,.vbar .x,[id$=\"-x\"]')].find(e=>e.offsetParent);if(!b)return 'sem voltar';b.click();return ''}");await a.passa(350);w=await a.js("document.querySelector('.view.on').id.slice(2)");n+=1
                if b:
                    if k not in('hoje','plano','conq','jejum','perfil'):R.append([o,k,b])
                elif w!=o:R.append([o,k,'voltou para',w])
        C.ok(f'{n} idas e voltas',not R,R);C.ok('sem erro',not a.erros,a.erros);await nav.close()
    C.fim()
asyncio.run(main())
