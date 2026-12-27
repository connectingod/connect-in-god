"""Aviso do backup em Configurações (27/12/2026): some quando está tudo salvo, tenta de novo sozinho e só pede internet quando falta mesmo."""
from base import *;import dados
from regras import regra_de
U=GOOGLE['uid'];K='backups/'+U
async def main():
    C=Conta()
    async with async_playwright() as pw:
        nav=await navegador(pw)
        async def novo():
            b=Banco(regra_de());b.d['usuarios/testesilva']={'uid':U,'at':1};b.contas[U]=dict(GOOGLE);a=await celular(nav,'2027-01-10T16:00:00-03:00',dados.rico(),b);await a.passa(9000,5);await a.limpa();await a.vai('cfg');await a.passa(500);return b,a
        tx=lambda a:a.js("document.getElementById('cl-txt').textContent")
        cor=lambda a:a.js("document.getElementById('cl-dot').className")
        falha=lambda a,q,v:a.js("([q,v])=>{const F=window.FBX;F['_'+q]=F['_'+q]||F[q];F[q]=v?((r,...x)=>String(r&&(r.path||r.p||JSON.stringify(r))).includes('backups')?Promise.reject({code:'unavailable'}):F['_'+q](r,...x)):F['_'+q]}",[q,v])
        rede=lambda a,v:a.js("v=>{Object.defineProperty(navigator,'onLine',{value:v,configurable:true});dispatchEvent(new Event(v?'online':'offline'))}",v)
        async def muda(a,t):await a.js("dispatchEvent(new Event('pointerdown'))");await a.x("(S.notes['0']="+json.dumps(t)+",save('progress'),1)")
        tem=lambda a,b:a.x("bkRead("+json.dumps(b.d[K]['data'])+").then(d=>d.notes['0'])")
        # 1. conferência falha uma vez, sem nada a enviar
        b,a=await novo();await muda(a,'base');await a.passa(6000,3);C.ok('começa verde',(await tx(a)).startswith('Backup ativo') and await cor(a)=='ok',await tx(a))
        n=b.d[K]['at'];await falha(a,'getDoc',True);await a.x("(clOk=false,clVai(),1)");await a.passa(12000,4);C.ok('conferência falhou: amarelo, com internet diz tentando de novo',await tx(a)=='Backup pendente · tentando de novo' and await cor(a)=='pend',await tx(a));await a.foto('avb-1')
        await falha(a,'getDoc',False);await a.passa(63000,6);C.ok('volta ao verde sozinho',(await tx(a)).startswith('Backup ativo') and await cor(a)=='ok',await tx(a));C.ok('sem gravar à toa',b.d[K]['at']==n)
        # 2. envio falha
        await falha(a,'setDoc',True);await muda(a,'segunda');await a.passa(6000,3);C.ok('envio falhou: amarelo',await tx(a)=='Backup pendente · tentando de novo',await tx(a))
        await a.passa(62000,5);C.ok('segunda tentativa também falha: segue amarelo',await cor(a)=='pend');C.ok('conta ainda com o texto antigo',await tem(a,b)=='base')
        # a conferência que dá certo não pode esconder o envio que falta
        await a.x("(clOk=false,clVe(),1)");await a.passa(1500,2);C.ok('conferir não esconde o envio que falta',await cor(a)=='pend',await tx(a))
        await falha(a,'setDoc',False);await a.passa(125000,8);C.ok('envia sozinho',await tem(a,b)=='segunda',await tem(a,b));C.ok('e fica verde',(await tx(a)).startswith('Backup ativo') and await cor(a)=='ok',await tx(a))
        # 3. sem internet
        await falha(a,'setDoc',True);await rede(a,False);await muda(a,'terceira');await a.passa(6000,3);C.ok('sem internet: pede a conexão',await tx(a)=='Backup pendente · conecte-se à internet',await tx(a))
        await falha(a,'setDoc',False);await rede(a,True);await a.passa(6000,3);C.ok('a internet voltou: envia na hora',await tem(a,b)=='terceira' and await cor(a)=='ok',[await tem(a,b),await tx(a)])
        # 4. envio parado, sem dar erro
        a.sinal=True;await muda(a,'quarta');await a.passa(15000,4);await a.passa(16000,4);C.ok('envio parado há 20 s: amarelo',await tx(a)=='Backup pendente · tentando de novo',await tx(a));a.sinal=False;await a.p.wait_for_timeout(500);await a.passa(6000,3);C.ok('chegou: verde',await tem(a,b)=='quarta' and await cor(a)=='ok',[await tem(a,b),await tx(a)])
        # 5. mais de um dia sem mudança
        await a.x("(clLast=Date.now()-3*864e5,clLs('cig-cloud-at',clLast),clLs('cig-cloud-suj','0'),rCloud(),1)");C.ok('três dias sem mudar nada: verde',await cor(a)=='ok',await tx(a))
        await a.x("(clLs('cig-cloud-suj','1'),rCloud(),1)");C.ok('três dias com algo por enviar: amarelo',await cor(a)=='pend',await tx(a));C.ok('sem erro',not a.erros and not b.negados,(a.erros[:2],b.negados[:2]));await a.c.close()
        # 6. passou do tamanho: não fica tentando
        b,a=await novo();n=len(b.log);await a.js("dispatchEvent(new Event('pointerdown'))");await a.x("(window.__bk=1,S.notes['0']=Array.from({length:1600000},()=>String.fromCharCode(33+Math.random()*90)).join(''),save('progress'),1)");await a.passa(9000,4);await a.p.wait_for_timeout(1500);await a.passa(130000,6)
        C.ok('tamanho: diz o motivo',(await tx(a)).startswith('Backup parado'),await tx(a));C.ok('tamanho: não fica enviando',not [x for x in b.log[n:] if K in str(x)and x[1] in('create','update')]);await a.c.close();await nav.close()
    C.fim()
asyncio.run(main())
