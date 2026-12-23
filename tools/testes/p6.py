"""Púlpito (sermão, tópicos, cor, modo pregação, busca) e vídeos (Palavra da semana e Recomendações de janeiro, com itens de mentira)."""
from base import *;import dados
from regras import regra_de
from p5 import poe,cl,toast
VID="{id:'pv-2027-01-04',src:'videos/palavra-2026-12-14.mp4',poster:'videos/palavra-2026-12-14.jpg',titulo:'Palavra da semana',sub:'Primeira do ano',de:'2027-01-04T00:00:00-03:00',ate:'2027-01-11T00:00:00-03:00',oficial:true}"
async def main():
    C=Conta()
    async with async_playwright() as pw:
        nav=await navegador(pw);q='2027-01-06T14:00:00-03:00';D=dados.novo();D.update(read=[0,1,2,3,4],days=dados.dias('2027-01-05',5),best=5,r27=True,ini27=0)
        b=Banco(regra_de());b.d['usuarios/testesilva']={'uid':GOOGLE['uid'],'at':1};a=await celular(nav,q,D,b);X=a.x
        await a.vai('pulpito');await cl(a,'#s-new');await poe(a,'#se-t','Fé & coragem <b>');await poe(a,'#se-b','Hebreus 11:1');await poe(a,'#ser [data-tp="0"]','Primeiro ponto. Segunda frase do ponto.');await cl(a,'#se-addtp');await poe(a,'#ser [data-tp="1"]','Outro tópico');await poe(a,'#se-n','Anotação livre');await cl(a,'#ser [data-scor=b]');await cl(a,'#ser [data-tc="0"]',300);await a.passa(1200)
        s=(await a.S())['sermons'];C.ok('sermão salvo com dois tópicos e cor',len(s)==1 and s[0]['tp']==['Primeiro ponto. Segunda frase do ponto.','Outro tópico'] and s[0].get('cor')=='b',s)
        await cl(a,'#ser [data-rt="0"]',600)
        if await a.js("!!document.querySelector('#modal.on')"):print('   confirma:',await a.js("document.getElementById('m-t').textContent"));await cl(a,'#m-ok')
        s=(await a.S())['sermons'];C.ok('apagar tópico leva a cor junto',s[0]['tp']==['Outro tópico'] and len(s[0].get('tc') or [])<=1,s[0]);await cl(a,'#se-prg',900);C.ok('modo pregação abre',await a.js("document.getElementById('prg-sh').classList.contains('on')"));await a.foto('p6-prega')
        fs0=await a.js("getComputedStyle(document.getElementById('prg-sh')).fontSize+'|'+(document.querySelector('#prg-sh [style]')||{}).outerHTML?.slice(0,120)");await cl(a,"#prg-sh [data-pt=go]",400);await a.pula(5*6e4);C.ok('cronômetro anda',await a.js("/2[45]:/.test(document.getElementById('prg-sh').innerText)"),await a.js("document.getElementById('prg-sh').innerText.slice(0,120)"));await cl(a,'#prg-x',900);print('   ao sair:',await a.js("[...document.querySelectorAll('.sheet.on,.modal.on')].map(e=>e.id).join()"));
        for _ in range(3):
            if await a.js("!!document.querySelector('#pn-sh.on')"):await cl(a,'#pn-sh .x',500);await avisos(a)
        await cl(a,'#ser-x',500);C.ok('volta para a lista',not await a.js("document.querySelector('.sheet.on')"),await a.js("[...document.querySelectorAll('.sheet.on')].map(e=>e.id).join()"));print('   pregações',(await a.S())['preg'])
        await X("S.sermons=[...S.sermons,...['Páscoa','Natal','Oração','Comunhão','Missões'].map((t,i)=>({id:'z'+i,t,b:'João 3',tp:['x'],n:'',up:i}))];save('pulpito');rSerm()");await poe(a,'#s-q','pascoa');await a.passa(300);C.ok('busca sermão sem acento',await a.js("document.querySelectorAll('#s-list [data-sr]').length")==1);await poe(a,'#s-q','');await a.passa(200)
        # vídeos de janeiro
        await X("PALAVRAS.push("+VID+");RECS.push({id:'rec-2027-01',mes:'2027-01',src:'videos/palavra-2026-12-14.mp4',poster:'videos/palavra-2026-12-14.jpg'},{id:'rec-2027-02',mes:'2027-02',src:'x.mp4',poster:''});rPalavra();rRecH();rPfVs()");await a.vai('hoje');C.ok('Palavra da semana aparece',await a.js("!document.getElementById('h-pv').hidden&&/Primeira do ano/.test(document.getElementById('h-pv').innerText)"));C.ok('Recomendação do mês aparece',await a.js("!document.getElementById('h-rc').hidden"),await a.js("document.getElementById('h-rc').innerText.slice(0,80)"));await a.js("document.getElementById('h-pv').scrollIntoView()");await a.foto('p6-videos')
        await a.passa(2500,3);C.ok('barra de curtir e comentar aparece',await a.js("!!document.querySelector('#pvso:not([hidden]) [data-pvs]')"),await a.js("document.getElementById('h-pv').innerText"))
        await cl(a,'#pv-pl',1500);print('   vistas gravadas',[k for k in b.d if '/vistas/' in k]);x0=await X('xpTot()')
        r=await a.js("""async()=>{const v=document.querySelector('#h-pv video');return {d:v.duration,p:v.paused,e:v.error&&v.error.message}}""");print('   vídeo:',r)
        await cl(a,'#pvso [data-pvs=lk]',1200);C.ok('curtida gravada',any('/curtidas/' in k for k in b.d),[k for k in b.d if k.startswith('palavras')]);await cl(a,'#pvso [data-pvs=lk]',1200);C.ok('descurtir apaga',not any('/curtidas/' in k for k in b.d))
        await cl(a,'#pvso [data-pvs]:not([data-pvs=lk])',900);C.ok('comentários abrem',await a.js("document.getElementById('pvc-sh').classList.contains('on')"));await a.foto('p6-coment');print('   campos',await a.js("[...document.querySelectorAll('#pvc-sh textarea,#pvc-sh button')].map(e=>(e.id||JSON.stringify(e.dataset))+':'+e.innerText.slice(0,18)).join(' | ')"))
        await poe(a,'#pvc-t','Que palavra boa! <img src=x onerror=window.__xss=1>');await cl(a,'#pvc-go',1500);K=[v for k,v in b.d.items() if '/comentarios/' in k];C.ok('comentário gravado com o @',len(K)==1 and K[0].get('user')=='testesilva',[K,await toast(a),b.negados[:2]]);C.ok('texto do comentário não vira código',not await a.js("window.__xss"));await cl(a,'#pvc-x')
        await a.vai('rec');C.ok('tela Recomendações mostra só até o mês atual',await a.js("document.querySelectorAll('#v-rec [data-rcp]').length")==1,await a.js("document.querySelector('#v-rec').innerText.slice(0,200)"));await cl(a,'#v-rec [data-rcp]',1500);C.ok('player das recomendações abre',await a.js("document.getElementById('rcp-sh').classList.contains('on')"));await a.foto('p6-rec');await cl(a,'#rcp-sh [data-rcsv]',500);C.ok('salva o vídeo',(await a.S()).get('rcSalvos')==['rec-2027-01'],(await a.S()).get('rcSalvos'));await cl(a,'#rcp-x',600)
        await a.vai('vsal');C.ok('vídeos salvos conta 1',await a.js("/1/.test(document.getElementById('vs-n2')?.innerText||document.getElementById('v-vsal').innerText)"),await a.js("document.getElementById('v-vsal').innerText.slice(0,160)"));await a.vai('pvl');C.ok('lista da Palavra mostra o vídeo oficial',await a.js("document.querySelectorAll('#v-pvl [data-pvp],#v-pvl [data-pvo],#v-pvl button').length")>1);await a.foto('p6-pvl')
        C.ok('sem erro de código',not a.erros,a.erros);C.ok('nada recusado',not b.negados,b.negados[:4]);await a.c.close();await nav.close()
    C.fim()
if __name__=='__main__':asyncio.run(main())
