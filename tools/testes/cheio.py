"""Celular sem espaço: a gravação falha, o app avisa e a mudança vai para o backup da conta."""
from base import *;import dados
from regras import regra_de
async def main():
    C=Conta();U_=GOOGLE['uid']
    async with async_playwright() as pw:
        nav=await navegador(pw);b=Banco(regra_de());b.d['usuarios/testesilva']={'uid':U_,'at':1};b.contas[U_]=dict(GOOGLE);D=dados.rico()
        a=await celular(nav,'2026-12-25T16:00:00-03:00',D,b);await a.passa(5000,3);await a.js("(()=>{const o=Storage.prototype.setItem;window.__cheio=true;Storage.prototype.setItem=function(k,v){if(window.__cheio&&k==='cig-v1')throw new DOMException('cheio','QuotaExceededError');return o.call(this,k,v)}})()")
        await a.js("document.body.dispatchEvent(new PointerEvent('pointerdown',{bubbles:true}))");await a.x("S.notes={...S.notes,5:'anotação com o celular cheio'};save('progress',10)");await a.passa(1200,2);t=await a.js("document.getElementById('toast').classList.contains('on')?document.getElementById('toast').textContent:''");C.ok('avisa',"sem espaço" in t,t);await a.passa(6000,3)
        await a.x("save('progress',10)");await a.passa(1200,2);t=await a.js("document.getElementById('toast').classList.contains('on')?document.getElementById('toast').textContent:''");C.ok('não repete a toda hora',t=='',t)
        d=await a.x("bkRead("+json.dumps(b.d['backups/'+U_]['data'])+").then(d=>d.notes[5]||'')");C.ok('foi para o backup',d=='anotação com o celular cheio',d);LS=await a.js("Object.fromEntries(Object.entries(localStorage))");C.ok('no celular ficou a versão de antes','5' not in json.loads(LS['cig-v1'])['notes']);C.ok('sem erro',not a.erros,a.erros);await a.c.close()
        c=Aparelho(nav,b,dict(GOOGLE));await c.liga('2026-12-25T20:00:00-03:00',None,LS,espera=11);await c.passa(6000,4);S=await c.S();C.ok('reabriu com espaço: a anotação volta da conta',S['notes'].get('5')=='anotação com o celular cheio',S['notes'].keys());C.ok('sem erro',not c.erros,c.erros);await nav.close()
    C.fim()
if __name__=="__main__":asyncio.run(main())
