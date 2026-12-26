"""Abre as 28 ilustrações em 3D uma depois da outra dentro do app, sem recarregar: contextos gráficos e memória que não voltam."""
from base import *;import dados,sys,time as T
async def main(voltas='1'):
    C=Conta()
    async with async_playwright() as pw:
        nav=await navegador(pw);a=await celular(nav,'2026-12-26T16:00:00-03:00',dados.rico('2026-12-26',78,12));av=[];a.p.on('console',lambda m:av.append(m.text[:140]) if m.type in('warning','error') and 'GPU stall' not in m.text else None)
        await a.p.clock.resume();ids=await a.x("Object.keys(IL_3D)");ruim=[];t=[]
        for v in range(int(voltas)):
            for i in ids:
                await a.x(f"openIl('{i}')");await a.p.wait_for_timeout(500)
                if not await a.js("!!document.getElementById('il-3b')"):ruim.append((v,i,'sem botão'));continue
                await a.js("document.getElementById('il-3b').click()");t0=T.time();m=''
                for k in range(70):
                    await a.p.wait_for_timeout(400);m=await a.js("document.getElementById('il-3w').innerText+'|'+!!document.querySelector('#il-3f iframe')")
                    if m=='|true':break
                t.append(round(T.time()-t0,1))
                if m!='|true':ruim.append((v,i,m[:60]))
                await a.p.wait_for_timeout(700);await a.js("document.getElementById('il-3x').click()");await a.p.wait_for_timeout(250)
                if await a.js("!!document.querySelector('#il-3f iframe')"):ruim.append((v,i,'não fechou'))
                await a.js("document.querySelectorAll('.sheet.on .x').forEach(b=>b.click())")
            print('   volta',v+1,'memória',await a.js("performance.memory?Math.round(performance.memory.usedJSHeapSize/1e6)+' MB':''"),'tempo maior',max(t),'s',flush=True)
        C.ok(f'{len(ids)} páginas abriram e fecharam',not ruim,ruim);C.ok('sem aviso de contexto gráfico',not any('context' in x.lower() for x in av),[x for x in av if 'context' in x.lower()][:3]);C.ok('sem erro',not a.erros,a.erros[:3]);print('   avisos',list(dict.fromkeys(av))[:4]);await nav.close()
    C.fim()
if __name__=="__main__":asyncio.run(main(*sys.argv[1:]))
