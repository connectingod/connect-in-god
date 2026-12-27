"""Fotos do Púlpito no backup da conta: envio, outro celular, exclusão, tirar do backup, internet que cai, regras não coladas, fotos de antes e duas contas."""
from base import *;import dados,io
from regras import regra_de
from PIL import Image
Q='2026-12-27T10:00:00-03:00';H='2026-12-27';A=GOOGLE['uid']
BIA={'uid':'uBIA00000000000000000000001','email':'bia@gmail.com','displayName':'Bia Souza'}
def img(n=1,w=1800,h=1300,ruido=False):
    f=f'{FORA}/ft{n}.jpg'
    if ruido:im=Image.frombytes('RGB',(w,h),os.urandom(w*h*3))
    else:
        im=Image.new('RGB',(w,h),(40*n%255,120,200));im.paste((255,200,60),(200*n%900,200,200*n%900+400,700))
    im.save(f,quality=88);return f
def fot(b,u=A):return {k.split('/')[-1]:v for k,v in b.d.items() if k.startswith(f'backups/{u}/fotos/')}
async def toque(a):await a.js("document.body.dispatchEvent(new PointerEvent('pointerdown',{bubbles:true}))")
async def espera(a,c,n=14):
    for _ in range(n):
        if await c():return True
        await a.passa(2500,3)
    return False
def limpo():
    D=dados.rico(H,20,2)
    for x in D['sermons']:x.pop('fo',None)
    for x in D['preg']:x.pop('fo',None)
    return D
async def novo(nav,b,D=None,**k):
    b.contas[A]=dict(GOOGLE);D=D or limpo();b.d['usuarios/'+D['prof']['user']]={'uid':A,'at':1};a=await celular(nav,Q,D,b,**k);await toque(a);await a.x('clPush()');await a.passa(2000,2);return a
async def anexa(a,fs):
    await a.x("(openSer(S.sermons[0].id),1)");await a.passa(700);await a.p.set_input_files('#se-ff',fs);await a.p.wait_for_timeout(1500);await a.passa(800)
frase=lambda a:a.js("document.getElementById('se-fs').innerText.trim()")
fos=lambda a:a.x("S.sermons[0].fo||[]")
async def outro(nav,b,D=None):  # celular novo, com a mesma conta e sem dado nenhum
    a=Aparelho(nav,b,dict(GOOGLE));await a.liga(Q,None,{'cig-acc':json.dumps({'e':'teste@gmail.com','at':1}),'cig-cloud':'1','cig-dono':A,'cig-ou-sil':'1','cig-an-periodo-de-teste-'+H:'1','cig-msg-'+H:'1','cig-tour':'1','cig-tour27':'1','cig-intro':'1'},espera=9);await a.passa(6000,4);await avisos(a);await a.limpa();return a
async def main():
    C=Conta()
    async with async_playwright() as pw:
        nav=await navegador(pw)
        # 1. anexar, enviar, celular novo, apagar
        b=Banco(regra_de());a=await novo(nav,b);await a.x("(openSer(S.sermons[0].id),1)");await a.passa(700);C.ok('avisa antes de anexar',await frase(a)=='Entram no backup da sua conta.',await frase(a))
        await anexa(a,[img(1),img(2),img(3,2000,1500,True)]);ids=await fos(a);C.ok('três fotos no sermão',len(ids)==3,ids);C.ok('diz que falta enviar','ainda não foram' in await frase(a),await frase(a));await a.foto('ft-1')
        async def foi():return len(fot(b))==3
        C.ok('as três foram para a conta',await espera(a,foi),list(fot(b)));C.ok('mesmos ids',set(fot(b))==set(ids));C.ok('cada uma dentro do limite',all(len(v['d'])<=410000 for v in fot(b).values()),[len(v['d']) for v in fot(b).values()])
        C.ok('a do celular não encolheu',await a.x("(async()=>(await FDB.get(S.sermons[0].fo[2])).size)()")>300000);await a.passa(1500,2);C.ok('diz guardadas',await frase(a)=='Guardadas no backup da sua conta.',await frase(a));C.ok('nada recusado',not b.negados and not a.erros,(b.negados[:2],a.erros[:3]))
        n=len(b.log);await a.js("document.getElementById('ser-x').click()");await a.passa(9000,4);C.ok('não reenvia',not [x for x in b.log[n:] if 'fotos' in x[2] and x[1] in('create','update')],b.log[n:][-5:])
        await a.vai('cfg');await a.passa(700);C.ok('Configurações mostra',await a.js("!document.getElementById('ft-card').hidden&&document.getElementById('ft-sw').checked&&document.getElementById('ft-txt').textContent")=='3 fotos guardadas no backup da sua conta.',await a.js("document.getElementById('ft-txt').textContent"));await a.js("document.getElementById('ft-card').scrollIntoView({block:'center'})");await a.foto('ft-2')
        c=await outro(nav,b);S=await c.S();C.ok('celular novo trouxe os dados',len(S['sermons'])>0 and S['sermons'][0].get('fo')==ids)
        async def veio():return await c.x("(async()=>{const k=await FDB.keys();return S.sermons[0].fo.every(i=>k.includes(i))})()")
        C.ok('fotos chegaram ao celular novo',await espera(c,veio));C.ok('imagem abre',await c.x("(async()=>{const u=await fotoURL(S.sermons[0].fo[1]);const i=new Image();i.src=u;await i.decode();return i.naturalWidth})()")==1600)
        await c.x("(openSer(S.sermons[0].id),1)");await c.p.wait_for_timeout(600);await c.passa(900);C.ok('miniaturas à vista',await c.js("[...document.querySelectorAll('#se-fo .fth')].filter(e=>!e.hidden&&e.firstChild.naturalWidth>0).length")==3);C.ok('celular novo: guardadas',await frase(c)=='Guardadas no backup da sua conta.',await frase(c));await c.foto('ft-3')
        await toque(c);await c.js("document.querySelector('#se-fo .fth').click()");await c.p.wait_for_timeout(400);await c.passa(500);await c.js("document.getElementById('fv-rm').click()");await c.passa(400);C.ok('aviso ao remover','e do backup' in await c.js("document.getElementById('m-p').textContent"));await c.js("document.getElementById('m-ok').click()")
        async def saiu():return len(fot(b))==2
        C.ok('removida sai da conta',await espera(c,saiu),list(fot(b)));C.ok('S.fx some depois',await espera(c,lambda:c.x("!S.fx")));C.ok('sem erro no novo',not c.erros and not b.negados,(c.erros[:3],b.negados[:2]))
        await c.js("document.getElementById('se-del').click()");await c.passa(400);await c.js("document.getElementById('m-ok').click()")
        async def zero():return len(fot(b))==0
        C.ok('sermão excluído leva as fotos',await espera(c,zero),list(fot(b)));await c.c.close();await a.c.close()
        # 2. internet que cai no meio e volta
        b=Banco(regra_de());a=await novo(nav,b);a.sinal=True;await anexa(a,[img(4)]);await a.passa(60000,6);C.ok('sem sinal: nada foi',not fot(b));C.ok('sem sinal: diz que falta','1 foto ainda não foi' in await frase(a),await frase(a));a.sinal=False
        async def um():return len(fot(b))==1
        C.ok('voltou o sinal: foi',await espera(a,um));C.ok('uma vez só',len([x for x in b.log if 'fotos/' in x[2] and x[1] in('create','update')])<=2);C.ok('sem erro 2',not a.erros,a.erros[:3])
        # tirar do backup e pôr de novo
        await a.js("document.getElementById('ser-x').click()");await a.vai('cfg');await a.passa(600);await a.js("document.getElementById('ft-sw').click()");await a.passa(400);C.ok('pergunta antes',await a.js("document.getElementById('m-t').textContent")=='Tirar as fotos do backup?');await a.foto('ft-4');await a.js("document.getElementById('m-no').click()");await a.passa(400);C.ok('cancelar mantém',await a.js("document.getElementById('ft-sw').checked") and len(fot(b))==1)
        await a.js("document.getElementById('ft-sw').click()");await a.passa(400);await a.js("document.getElementById('m-ok').click()");C.ok('tiradas da conta',await espera(a,lambda:asyncio.sleep(0,not fot(b))));C.ok('continua no celular',await a.x("(async()=>!!(await FDB.get(S.sermons[0].fo[0])))()"));C.ok('chave desligada',not await a.js("document.getElementById('ft-sw').checked"));C.ok('texto só neste celular',await a.js("document.getElementById('ft-txt').textContent")=='Ficam só neste celular.')
        await anexa(a,[img(5)]);await a.passa(15000,5);C.ok('desligada não envia',not fot(b));await a.js("document.querySelector('[data-ftl]').click()")
        async def dois():return len(fot(b))==2
        C.ok('Incluir no backup envia as duas',await espera(a,dois))
        # desativar o backup inteiro apaga tudo
        await a.js("document.getElementById('ser-x').click()");await a.vai('cfg');await a.js("document.getElementById('cl-off').click()");await a.passa(400);await a.js("document.getElementById('m-ok').click()");await a.passa(5000,4);C.ok('desativar apaga backup e fotos',not [k for k in b.d if k.startswith('backups/'+A)],[k for k in b.d if k.startswith('backups/')]);C.ok('fotos ficam no celular',await a.x("(async()=>(await FDB.keys()).length)()")==2);C.ok('cartão some',await a.js("document.getElementById('ft-card').hidden"));C.ok('sem erro 2b',not a.erros and not b.negados,(a.erros[:3],b.negados[:2]));await a.c.close()
        # 3. quem já tinha fotos: nada vai sem a pessoa escolher
        b=Banco(regra_de());D=limpo();D['sermons'][0]['fo']=['fmantiga01abcd'];D['preg'][0]['fo']='fmantiga02abcd';a=await novo(nav,b,D);await a.x("(async()=>{const c=document.createElement('canvas');c.width=c.height=300;const b=await new Promise(r=>c.toBlob(r,'image/jpeg'));await FDB.put('fmantiga01abcd',b);await FDB.put('fmantiga02abcd',b)})()");await a.passa(20000,6);C.ok('antigas não vão sozinhas',not fot(b));await a.x("(openSer(S.sermons[0].id),1)");await a.p.wait_for_timeout(400);await a.passa(700);C.ok('oferece incluir','Ficam só neste celular.' in await frase(a) and 'Incluir no backup da conta' in await frase(a),await frase(a));await a.foto('ft-5');C.ok('nenhuma janela sobre isso',not await a.js("!!document.querySelector('.modal.on')"))
        await anexa(a,[img(6)]);await a.passa(12000,5);C.ok('foto nova também espera',not fot(b));await a.js("document.querySelector('[data-ftl]').click()")
        async def tres():return len(fot(b))==3
        C.ok('depois de incluir, vão as três',await espera(a,tres),list(fot(b)));C.ok('sem erro 3',not a.erros and not b.negados,(a.erros[:3],b.negados[:2]));await a.c.close()
        # 4. regras novas ainda não coladas
        velha=regra_de()
        def sem(u,o,p,n,v,bb):return False if '/fotos' in p else velha(u,o,p,n,v,bb)
        b=Banco(sem);a=await novo(nav,b);await anexa(a,[img(7)]);await a.passa(15000,5);C.ok('regra antiga: volta a dizer só neste celular',await frase(a)=='Ficam só neste celular.',await frase(a));m=len([x for x in b.log if '/fotos' in x[2]]);C.ok('regra antiga: uma tentativa só',m==1,m);C.ok('backup normal continua',await a.x('clPush()') is True);await a.js("document.getElementById('ser-x').click()");await a.vai('cfg');await a.passa(500);C.ok('cartão escondido',await a.js("document.getElementById('ft-card').hidden"));C.ok('sem erro 4',not [e for e in a.erros if 'permission' not in e],a.erros[:3])
        b.regra=velha;await a.p.goto(U);await a.passa(15000,9);await avisos(a)
        C.ok('regras coladas: vai na próxima abertura',await espera(a,um));await a.c.close()
        # 5. duas pessoas no mesmo celular
        b=Banco(regra_de());a=await novo(nav,b);await anexa(a,[img(8)]);C.ok('foto da Ana na conta',await espera(a,um));await a.js("document.getElementById('ser-x').click()")
        await a.limpa();await a.vai('cfg');await a.js("document.getElementById('ac-out').click()");await a.passa(400);await a.js("document.getElementById('m-ok').click()");await a.passa(5000,5);a.google=dict(BIA);await a.js("document.getElementById('gt-new').click()");await a.passa(300);await a.js("()=>{const c=document.getElementById('gt-ck');if(!c.checked)c.closest('label').click();document.getElementById('gt-go').click()}");await a.passa(5000,5);B=a.conta['uid'];await a.js("()=>{document.querySelector('[data-dn=zero]').click();document.getElementById('dn-ok').click()}");await a.p.wait_for_timeout(700);await a.passa(15000,8)
        C.ok('nada da Ana na conta da Bia',not fot(b,B) and len(fot(b))==1,list(b.d)[:8]);C.ok('sem erro 5',not a.erros,a.erros[:3])
        n=len(b.log);a.google=dict(GOOGLE);await a.limpa();a.conta=None;await a.vai('cfg');await a.js("document.getElementById('ac-out').click()");await a.passa(400);await a.js("document.getElementById('m-ok').click()");await a.passa(4000,4);await a.js("document.getElementById('gt-new').click()");await a.passa(300);await a.js("()=>{const c=document.getElementById('gt-ck');if(!c.checked)c.closest('label').click();document.getElementById('gt-go').click()}");await a.passa(9000,6)
        if await a.js("document.getElementById('dn').classList.contains('on')"):await a.js("()=>{document.querySelector('[data-dn=zero]').click();document.getElementById('dn-ok').click()}");await a.p.wait_for_timeout(700);await a.passa(12000,8)
        C.ok('Ana volta com a foto',len(await fos(a))==1 and await a.x("(async()=>!!(await FDB.get(S.sermons[0].fo[0])))()"));C.ok('sem reenviar',not [x for x in b.log[n:] if '/fotos/' in x[2] and x[1] in('create','update','delete')],[x for x in b.log[n:] if '/fotos/' in x[2]]);C.ok('foto da Ana continua na conta',len(fot(b))==1);await a.c.close()
        # 6. foto do culto na pregação, trocada e cancelada
        b=Banco(regra_de());a=await novo(nav,b);await toque(a);await a.x("(pnAbre(S.preg[0],'edita'),1)");await a.passa(700);await a.js("()=>{const m=document.querySelector('#pn-de [data-pn=mais]');if(m.getAttribute('aria-expanded')!=='true')m.click()}");await a.passa(400);C.ok('culto: diz que entra','Entra no backup' in await a.js("document.getElementById('pn-de').innerText"));await a.p.set_input_files('#pn-ff',img(9));await a.p.wait_for_timeout(900);await a.passa(600);await a.x("(pnSalva(),1)");C.ok('foto do culto na conta',await espera(a,um));f1=list(fot(b))[0]
        await a.x("(pnAbre(S.preg[0],'edita'),1)");await a.passa(700);await a.js("()=>{const m=document.querySelector('#pn-de [data-pn=mais]');if(m.getAttribute('aria-expanded')!=='true')m.click()}");await a.passa(400);await a.js("document.querySelector('[data-pn=fx]').click()");await a.passa(300);await a.p.set_input_files('#pn-ff',img(10));await a.p.wait_for_timeout(900);await a.passa(600);await a.x("(pnSalva(),1)")
        async def troca():return len(fot(b))==1 and f1 not in fot(b)
        C.ok('trocada: a velha sai e a nova entra',await espera(a,troca),list(fot(b)));C.ok('sem erro 6',not a.erros and not b.negados,(a.erros[:3],b.negados[:2]))
        # 7. dado sumiu por defeito: a foto não é apagada da conta na hora
        await a.x("(S.preg.forEach(p=>delete p.fo),localStorage.setItem('cig-cloud-suj','0'),ftSinc())");await a.passa(4000,4);C.ok('defeito não apaga a foto',len(fot(b))==1);await a.pula(4*864e5);await a.x("ftSinc()");await a.passa(3000,3);C.ok('depois de 3 dias, sai',await espera(a,zero));await a.c.close()
        # 8. tela pequena e escuro
        for w,h,t,n in [(320,568,'light','ft-6'),(320,568,'dark','ft-7')]:
            b=Banco(regra_de());D=limpo();D['sermons'][0]['fo']=['fmantiga01abcd'];a=await novo(nav,b,D,w=w,h=h,tema=t);await a.vai('cfg');await a.passa(600);await a.js("document.getElementById('ft-card').scrollIntoView({block:'center'})");await a.foto(n);C.ok(n+' cabe',await a.js("document.documentElement.scrollWidth<=innerWidth"));await a.x("(openSer(S.sermons[0].id),1)");await a.passa(700);await a.js("document.getElementById('se-fs').scrollIntoView({block:'center'})");await a.foto(n+'b');await a.c.close()
        await nav.close()
    C.fim()
if __name__=='__main__':asyncio.run(main())
