"""Internet fraca: o app desiste em 12 s, a mensagem chega depois. Tentar de novo não pode duplicar, e o que chegou tarde precisa aparecer."""
from base import *;import dados
from regras import regra_de
from p5 import poe,cl,toast
async def main():
    C=Conta()
    async with async_playwright() as pw:
        nav=await navegador(pw)
        async def novo():
            b=Banco(regra_de());b.d['usuarios/testesilva']={'uid':GOOGLE['uid'],'at':1};b.contas[GOOGLE['uid']]=dict(GOOGLE);return b,await celular(nav,'2026-12-23T16:00:00-03:00',dados.rico(),b)
        T=lambda b,p:[v for k,v in b.d.items() if k.startswith(p) and v.get('texto') is not None]
        # comentário: três tentativas sem sinal, depois volta
        b,a=await novo();await a.passa(2500,3);await cl(a,'#pvso [data-pvs]:not([data-pvs=lk])',1500);await poe(a,'#pvc-t','Palavra boa');a.sinal=True
        for i in range(3):await cl(a,'#pvc-go',100);await a.passa(19000,4);t=await toast(a)
        C.ok('avisa que não deu',t.startswith('Não foi possível comentar'),t);C.ok('texto continua no campo',await a.js("document.getElementById('pvc-t').value")=='Palavra boa');a.sinal=False;await a.p.wait_for_timeout(400);await a.passa(3000,4)
        K=[v for k,v in b.d.items() if '/comentarios/' in k];C.ok('um comentário só no banco',len(K)==1,[len(K)]);C.ok('aparece na tela e limpa o campo',await a.js("document.querySelectorAll('#pvc-b [data-pvl]').length")==1 and await a.js("document.getElementById('pvc-t').value")=='',[await a.js("document.querySelectorAll('#pvc-b [data-pvl]').length"),await a.js("document.getElementById('pvc-t').value"),await toast(a)])
        await poe(a,'#pvc-t','Outro comentário');await cl(a,'#pvc-go',1500);C.ok('o próximo comentário vai normal',len([1 for k in b.d if '/comentarios/' in k])==2);await a.c.close()
        # suporte: chega entre a 1ª e a 2ª tentativa
        b,a=await novo();await a.vai('sug');await poe(a,'#sg-x','Mensagem com sinal fraco');a.sinal=True;await cl(a,'#sg-go',100);await a.passa(13000,4);C.ok('suporte avisa que não deu','Não foi possível' in await toast(a),await toast(a));a.sinal=False;await a.p.wait_for_timeout(300);await a.passa(800,2);C.ok('suporte: chegou tarde e avisa','foi enviada' in await toast(a) and len(T(b,'feedback'))==1,[await toast(a),len(T(b,'feedback'))]);C.ok('campo limpo',await a.js("document.getElementById('sg-x').value")=='');await a.c.close()
        # oração: duas tentativas
        b,a=await novo();await a.vai('hoje');await a.js("document.querySelector('#h-po button,#h-po').click()");await a.passa(500);await a.js("[...document.querySelectorAll('#po-sh button')].find(e=>e.innerText.trim().startsWith('Família')).click()");await poe(a,'#po-tx','Pela minha família');await a.js("(()=>{const c=document.getElementById('po-cs');if(!c.checked)c.closest('label').click()})()");a.sinal=True
        for i in range(2):await cl(a,'#po-go',100);await a.passa(19000,4)
        C.ok('oração avisa que não deu','Sem conexão' in await toast(a),await toast(a));C.ok('ainda não está em Meus pedidos',not (await a.S()).get('po'));a.sinal=False;await a.p.wait_for_timeout(400);await a.passa(2500,3);C.ok('um pedido só, e em Meus pedidos',len(T(b,'oracoes'))==1 and len((await a.S()).get('po') or [])==1,[len(T(b,'oracoes')),(await a.S()).get('po')]);C.ok('sem erro',not a.erros,a.erros);await a.c.close();await nav.close()
    C.fim()
asyncio.run(main())
