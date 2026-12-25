"""Campos com valores fora do comum: datas no futuro, números negativos, textos enormes, espaços e emojis."""
from base import *;import dados
from regras import regra_de
from p5 import poe,cl,toast
async def main():
    C=Conta()
    async with async_playwright() as pw:
        nav=await navegador(pw);q='2027-03-10T14:00:00-03:00';D=dados.rico('2027-03-10',68,10);D['r27']=True;D['ini27']=0;b=Banco(regra_de());b.d['usuarios/testesilva']={'uid':GOOGLE['uid'],'at':1};b.d['usuarios/ocupado']={'uid':'x','at':1};b.contas[GOOGLE['uid']]=dict(GOOGLE);a=await celular(nav,q,D,b);X=a.x
        # perfil: batismo
        await a.vai('perfil');await X('peAbre(4)');await a.passa(400);print('campo do batismo:',await a.js("(e=>[e.min,e.max])(document.getElementById('pf-bat'))"));await poe(a,'#pf-bat','2031-05-05');await a.js("[...document.querySelectorAll('#pe-sh .pfx')][3].querySelector('button')?.click()");await a.passa(700);bt=(await a.S())['prof']['bat'];print('   batismo em 2031 ->',bt,'|',await toast(a));await a.js("document.getElementById('pe-x').click()");await a.passa(300);print('   mostra:',(await a.js("(document.querySelector('.pf-bt')||{innerText:''}).innerText")).replace('\n',' '))
        # perfil: nome, apelido e @
        async def nome(f,n,u):
            await X('peAbre(2)');await a.passa(400);await poe(a,'#pf-full',f);await poe(a,'#pf-name',n);await poe(a,'#pf-user',u);await a.passa(900,2);await cl(a,'#pf-sv-n',1800);t=await toast(a);p=(await a.S())['prof'];await a.js("document.getElementById('pe-x').click()");await a.passa(200);return [p['full'],p['name'],p['user'],t]
        print('nome só um:',await nome('Maria','Mari','testesilva'));print('@ ocupado:',await nome('Maria Lima','Mari','ocupado'));print('@ com espaço e acento:',await nome('Maria Lima','Mari','joão silva'));print('muito longo:',[str(x)[:70]+f'({len(str(x))})' for x in await nome('M'*90+' Lima','X'*60,'testesilva')]);print('emojis:',await nome('😀 Lima','😀','testesilva'));r=await nome('Maria Lima','Mari','novo.nome');C.ok('troca nome e @',r[:3]==['Maria Lima','Mari','novo.nome'],r);C.ok('nada recusado no perfil',not b.negados,[x[:4] for x in b.negados[:3]]);await a.passa(4000,2);C.ok('registro do painel aceito pelas regras',b.d.get('members/'+GOOGLE['uid'],{}).get('user')=='novo.nome',[b.negados[:2],b.d.get('members/'+GOOGLE['uid'],{}).get('user')])
        # livros
        await a.vai('livros')
        async def livro(t,p):
            await a.js("""([t,p])=>{const b=document.querySelector('#v-livros [data-ao="2"]')||(document.querySelector('#v-livros [data-tlo="2"]').click(),document.querySelector('#v-livros [data-ao="2"]'));let f=[...document.querySelectorAll('#v-livros form')].find(f=>f.offsetParent);if(!f){b.click();f=[...document.querySelectorAll('#v-livros form')].find(f=>f.offsetParent)}const i=f.querySelectorAll('input');i[0].value=t;i[1].value='';i[2].value=p;f.requestSubmit()}""",[t,p]);await a.passa(500);return await toast(a)
        for p in('-50','abc','999999','0','1.5'):
            n=len((await a.S())['books']);r=await livro('Livro '+p,p);S=(await a.S())['books'];print('   páginas',p,'->',S[-1]['p'] if len(S)>n else 'recusado',r);await a.js("[...document.querySelectorAll('#v-livros form')].filter(f=>f.offsetParent).forEach(f=>f.reset())")
        print('   total de páginas mostrado:',(await a.js("document.querySelector('#v-livros .j3').innerText")).replace('\n',' '))
        i=(await a.S())['books'][-1]['id'];await poe(a,f'select[data-s="{i}"]','Lido');await a.passa(800);await poe(a,'#es-fm','2030-01-01');await a.passa(300);await a.js("(document.querySelector('#es-sh .btn.hot')||document.querySelector('#es-sh button:last-child')).click()");await a.passa(700);print('   data de conclusão em 2030 ->',[x.get('fim') for x in (await a.S())['books'] if x['id']==i],await toast(a));await a.limpa()
        # objetivo enorme
        await a.vai('obj');await cl(a,'#og-new');await poe(a,'#og-in','palavra '*200);await cl(a,'#og-sv',600);g=(await a.S())['goals'][-1]['t'];print('objetivo de 1.600 letras ->',len(g));await a.foto('p10-obj');await a.limpa()
        # carta com data no futuro e no passado
        await a.vai('hoje')
        for d in('2027-12-25','2026-05-01','2028-01-05',''):
            await X('ctEscreve()');await a.passa(400);await poe(a,'#ct-t','texto');await poe(a,'#ct-d',d);await a.passa(200);print('   carta com data',d or '(vazia)','-> botão',await a.js("document.getElementById('ct-ok').disabled?'travado':'liberado'"),await a.js("[document.getElementById('ct-d').min,document.getElementById('ct-d').max,document.getElementById('ct-ab').textContent]"));await a.js("document.getElementById('ct-x').click()");await a.passa(300);await avisos(a)
        # comentário e suporte no limite
        await a.vai('sug');await poe(a,'#sg-x','a'*3000);await cl(a,'#sg-go',1500);F=[v for k,v in b.d.items() if k.startswith('feedback')];C.ok('suporte corta em 1.500 e o banco aceita',len(F)==1 and len(F[0]['texto'])<=1500,[len(F),b.negados[-1:]])
        C.ok('sem erro',not a.erros,a.erros);await a.c.close();await nav.close()
    C.fim()
asyncio.run(main())
