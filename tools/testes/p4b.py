"""Cards para compartilhar, retrospectiva, estante, Ouvir, instrumental, lembrete, versículo de vida, foto, passo a passo."""
from base import *;import dados
from p5 import poe,cl,toast
FALA="""(()=>{const Q=[];let at=null;const S={speaking:false,pending:false,paused:false,onvoiceschanged:null,getVoices:()=>[{name:'Luciana',lang:'pt-BR',voiceURI:'com.apple.luciana',localService:true,default:true},{name:'Joana',lang:'pt-PT',voiceURI:'joana',localService:true}],speak(u){Q.push(u);if(!at)prox()},cancel(){Q.length=0;const u=at;at=null;S.speaking=false;if(u&&u.onerror)u.onerror({error:'canceled'})},pause(){S.paused=true},resume(){S.paused=false},addEventListener(){}};
 function prox(){at=Q.shift();if(!at){S.speaking=false;return}S.speaking=true;window.__fala=(window.__fala||[]).concat(at.text);const u=at;setTimeout(()=>{if(at!==u)return;u.onstart&&u.onstart({});setTimeout(()=>{if(at!==u)return;at=null;u.onend&&u.onend({});if(!at)prox()},400)},20)}
 Object.defineProperty(window,'speechSynthesis',{value:S,configurable:true});window.SpeechSynthesisUtterance=class{constructor(t){this.text=t}}})();
window.__share=[];navigator.share=async d=>{window.__share.push({t:d.title||d.text||'',f:(d.files||[]).map(f=>[f.name,f.type,f.size])})};navigator.canShare=()=>true;"""
async def main():
    C=Conta()
    async with async_playwright() as pw:
        nav=await navegador(pw);q='2027-03-10T09:00:00-03:00';D=dados.rico('2027-03-10',68,30);D['r27']=True;D['ini27']=0
        a=await celular(nav,q,D,Banco(),antes=FALA) if False else None
        a=Aparelho(nav,Banco(),dict(GOOGLE));await a.liga(q,D,BASE_LS('2027-03-10'),espera=7,antes=FALA);await a.limpa();X=a.x
        # Ouvir
        await a.vai('hoje');C.ok('botão Ouvir na Hoje',await a.js("!document.getElementById('h-ouv').hidden"));await X('openDay(68)');await a.passa(1500,3);await cl(a,'#ou-go',1500);await a.passa(4000,8);n=await a.js("(window.__fala||[]).length");C.ok('voz lê versículo por versículo',n>=5 and await a.js("!!document.querySelector('#sh-text .ou-cur')"),[n,await a.js("(window.__fala||[]).slice(0,3)")]);print('   primeiras falas:',await a.js("(window.__fala||[]).slice(0,2).map(x=>x.slice(0,60))"));print('   barra:',await a.js("[...document.querySelectorAll('#ou-bar button')].map(e=>e.id+':'+(e.getAttribute('aria-label')||e.innerText)).join(' | ')"))
        await a.js("[...document.querySelectorAll('#ou-bar button')].find(e=>/ausar/.test(e.getAttribute('aria-label')||e.innerText)).click()");await a.passa(800);m=await a.js("window.__fala.length");await a.passa(3000,4);C.ok('pausa para de ler',await a.js("window.__fala.length")==m,[m,await a.js("window.__fala.length")]);await a.js("document.getElementById('sh-x').click()");await a.passa(700);C.ok('fechar a leitura cala a voz',not await a.js("speechSynthesis.speaking"));C.ok('ouvir não marca como lida',len((await a.S())['read'])==68)
        # instrumental
        await X('openDay(68)');await a.passa(900,2);await cl(a,'#mf-go',700);print('   instrumental:',await a.js("[...document.querySelectorAll('#mf-p button')].map(e=>e.innerText.trim()||e.getAttribute('aria-label')).join(' | ')"));C.ok('música toca',await X('MF.on'),await X('MF.on'));await a.js("document.getElementById('sh-x').click()");await a.passa(900);t=await a.js("document.querySelector('#modal.on')?document.getElementById('m-t').textContent:''");C.ok('ao fechar pergunta se desliga',bool(t),t);await cl(a,'#m-ok',700);print('   depois:',await X('MF.on'),await a.js("document.getElementById('mf-mini')&&!document.getElementById('mf-mini').hidden"));await a.limpa()
        # cards
        async def card(nome,abre):
            await a.js("window.__share=[]");await abre;await a.passa(1500,3);on=await a.js("document.getElementById('cm').classList.contains('on')");R=[]
            for sel in await a.js("[...document.querySelectorAll('#cm [data-cdm],#cm [data-cdf]')].map(e=>e.dataset.cdm?`[data-cdm=${e.dataset.cdm}]`:`[data-cdf=${e.dataset.cdf}]`)"):
                await cl(a,'#cm '+sel,700);R.append(sel)
            await a.foto('card-'+nome);b=await a.js("(document.getElementById('cm-sh')&&!document.getElementById('cm-sh').hidden)?'cm-sh':[...document.querySelectorAll('#cm button')].find(e=>/ompartilhar/.test(e.innerText))?.id");await cl(a,'#'+b,1800);s=await a.js("window.__share");C.ok('card '+nome+' compartilha uma imagem',on and s and s[0]['f'] and s[0]['f'][0][2]>20000,[on,R,b,s,a.erros[-2:]]);await a.limpa()
        await a.vai('hoje');await card('versiculo',cl(a,'#vv-card'));await a.vai('perfil');await card('vida',cl(a,'#life-card'));await card('mes',X('retroCard(1)'));await a.vai('est');await card('estante',X('estShare()'))
        # foto de perfil: imagem grande vira pequena
        await a.vai('perfil');await X('peAbre(1)');await a.passa(300);await a.js("""async()=>{const c=document.createElement('canvas');c.width=3000;c.height=2000;const x=c.getContext('2d');x.fillStyle='#38a';x.fillRect(0,0,3000,2000);x.fillStyle='#fff';x.beginPath();x.arc(1500,900,500,0,7);x.fill();const b=await new Promise(r=>c.toBlob(r,'image/jpeg',.9));const f=new File([b],'foto.jpg',{type:'image/jpeg'}),d=new DataTransfer();d.items.add(f);const i=[...document.querySelectorAll('input[type=file]')].find(e=>/image/.test(e.accept)&&/pf|foto|crp/.test(e.id));window.__fi=i&&i.id;i.files=d.files;i.dispatchEvent(new Event('change',{bubbles:true}))}""");await a.passa(1500,3);C.ok('ajuste da foto abre',await a.js("document.getElementById('crp').classList.contains('on')"),await a.js("window.__fi"));await a.foto('p4b-foto');await a.js("[...document.querySelectorAll('#crp button')].find(e=>/Usar|Salvar|Pronto|Aplicar/.test(e.innerText)).click()");await a.passa(1200,2);S=await a.S();C.ok('foto salva e pequena',S['prof']['photo'].startswith('data:image/') and len(S['prof']['photo'])<200000,len(S['prof']['photo']))
        # versículo de vida
        await a.limpa();await a.vai('perfil');await cl(a,'#v-perfil [data-lp]',600);C.ok('escolher versículo abre',await a.js("document.getElementById('lp').classList.contains('on')"));
        for t in('Romanos','8','28'):
            await a.js("t=>{const b=[...document.querySelectorAll('#lp button')].filter(e=>e.offsetParent&&e.innerText.trim().split('\\n')[0]===t);(b[0]||{click(){window.__nb=t}}).click()}",t);await a.passa(900,2)
        print('   passos do versículo:',await a.js("[document.getElementById('lp').dataset.st,window.__nb||'',document.getElementById('lp').innerText.replace(/\\s+/g,' ').slice(0,120)]"));await a.js("([...document.querySelectorAll('#lp button')].filter(e=>e.offsetParent&&/Usar|Escolher este|Definir|Salvar/.test(e.innerText))[0]||{click(){}}).click()");await a.passa(700);L=(await a.S())['prof']['life'];C.ok('versículo de vida trocado',L['b']==44 and L['c']==8 and L['n']==28,L)
        # lembrete
        await a.limpa();await a.vai('lembrete');await poe(a,'#cal-h','06:10');await a.passa(300);r=await a.js("""()=>new Promise(res=>{let h='';const o=HTMLAnchorElement.prototype.click;HTMLAnchorElement.prototype.click=function(){h=this.href+' '+this.download};const w=window.open;window.open=u=>{h='open '+u;return null};document.getElementById('cal-ics').click();setTimeout(()=>{HTMLAnchorElement.prototype.click=o;window.open=w;res([h.slice(0,160),document.getElementById('cal-ics').getAttribute('href')||''])},50)})""") if False else None
        print('   hora arredondada:',await a.js("document.getElementById('cal-h').value"))
        C.ok('sem erro de código',not a.erros,a.erros);await a.c.close();await nav.close()
    C.fim()
if __name__=='__main__':asyncio.run(main())
