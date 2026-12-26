"""Som da porta do Meu secreto: toque de verdade em Fechar a porta e Abrir a porta, em iPad e iPhone, contando se o som saiu.
Com ATRASO, o aparelho leva esse tempo (ms) para acordar o áudio. Não dá para medir aqui o silencioso nem o alto-falante."""
from base import *;import dados,sys
ESPIA="""(()=>{window.__s=[];const A=AudioBufferSourceNode.prototype,st=A.start;A.start=function(...x){if(this.buffer&&this.buffer.length>40000)window.__s.push([Math.round(this.buffer.length/441)/100,this.context.state]);return st.apply(this,x)};const at=%d;if(at){const r=AudioContext.prototype.resume;AudioContext.prototype.resume=function(){return new Promise(ok=>setTimeout(()=>ok(r.call(this)),at))};const d=Object.getOwnPropertyDescriptor(BaseAudioContext.prototype,'state');Object.defineProperty(AudioContext.prototype,'state',{get(){this.__n=this.__n||performance.now();return performance.now()-this.__n<at?'suspended':d.get.call(this)}})}})()"""
async def main():
    C=Conta()
    async with async_playwright() as pw:
        nav=await navegador(pw)
        for nome,w,h,at in(('iPad',820,1180,0),('iPad deitado',1180,820,0),('iPhone',390,844,0),('iPad lento',820,1180,1800)):
            a=await celular(nav,'2027-06-15T15:00:00-03:00',dados.rico('2027-06-15',160,12),Banco(),w=w,h=h,escala=1);p=a.p;await p.evaluate(ESPIA%at);await a.p.clock.resume()
            await a.x("S.prof.nasc='2000-05-05';S.prof.genero=S.prof.genero||'M';show('sec')");await p.wait_for_timeout(900)
            async def toca(s):
                e=p.locator(s);await e.evaluate("e=>e.scrollIntoView({block:'center'})");await p.wait_for_timeout(150);b=await e.bounding_box();await p.mouse.click(b['x']+b['width']/2,b['y']+b['height']/2);await p.wait_for_timeout(2600 if at else 900)
            await toca('#sc-p');s=await p.evaluate('__s');C.ok(f'{nome}: som ao fechar',[x[0] for x in s]==[1.05],s)
            await p.wait_for_timeout(900);await toca('#sp-x');s=await p.evaluate('__s');C.ok(f'{nome}: som ao abrir',[x[0] for x in s]==[1.05,1.25],s)
            await a.x("S.prof.som=false");await p.wait_for_timeout(900);await toca('#sc-p');s=await p.evaluate('__s');C.ok(f'{nome}: Sons do app desligado fica mudo',len(s)==2,s);await a.x("S.prof.som=true;$('sp').classList.remove('on')")
            await a.x("show('cfg')");await toca('#som-tt');await p.wait_for_timeout(600);t=await p.evaluate("document.getElementById('som-tn').textContent");C.ok(f'{nome}: o teste das Configurações responde','foi tocado' in t or at,t);C.ok(f'{nome}: sem erro',not a.erros,a.erros[:3]);await a.c.close()
        await nav.close()
    C.fim()
asyncio.run(main())
