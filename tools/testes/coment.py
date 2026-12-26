"""Comentários em partes (26/12/2026): 180 comentários e respostas, com curtidas. Confere que nada some nem se repete ao pedir os anteriores,
que resposta nova a comentário antigo traz o comentário, que as curtidas batem com o banco, e que apagar, curtir de novo e reabrir funcionam. python3 coment.py"""
from base import *;import dados,random
from regras import regra_de
from dia1 import BC,VID
P='palavras/pv-2027-01-01/';EU=GOOGLE['uid']
class C:
    n=0;f=[]
    def ok(s,nome,v,x=''):
        s.n+=1;print('  ok  ' if v else 'FALHOU',nome,'' if v else f'-> {x}')
        if not v:s.f.append(nome)
def enche(b):
    r=random.Random(7);t0=dados.ms('2027-01-01T07:00');D=b.d;ids=[]
    for i in range(180):
        u=f'u{i%60:04d}';c=dict(uid=u,nome=f'P{i%60}',user=f'pessoa{i%60}',texto=f'Comentário número {i}',at=t0+i*2e4)
        if i>20 and r.random()<.35:
            pai=r.choice(ids[-60:]);q=D[P+'comentarios/'+pai];c['pai']=pai;c['raiz']=q.get('raiz') or pai
        k=f'k{i:03d}';ids.append(k);D[P+'comentarios/'+k]=c
        for j in r.sample(range(60),r.randrange(0,6)):D[P+f'ccurtidas/{k}_u{j:04d}']={'cid':k,'at':c['at']+5}
    # resposta nova ao primeiro comentário de todos
    D[P+'comentarios/novo']=dict(uid='u0003',nome='P3',user='pessoa3',texto='Resposta de hoje ao primeiro',at=t0+181*2e4,pai='k000',raiz='k000')
    for i in range(60):D[f'usuarios/pessoa{i}']={'uid':f'u{i:04d}','at':1};D[f'avatares/u{i:04d}']={'foto':'data:image/jpeg;base64,/9j/4AAQSkZJRg==','at':1}
LST="[...document.querySelectorAll('#pvc-b .pvc-it')].map(e=>[e.id.slice(4),+((e.querySelector(':scope>.pvc-bd>.pvc-a [data-pvl] span')||{}).textContent||0),(e.querySelector(':scope>.pvc-bd>.pvc-a [data-pvl]')||{getAttribute:()=>''}).getAttribute('aria-pressed')])"
def real(b,c):return sum(1 for k,v in b.d.items() if k.startswith(P+'ccurtidas/') and v['cid']==c)
def total(b):return sum(1 for k in b.d if k.startswith(P+'comentarios/'))
async def main():
    async with async_playwright() as pw:
        nav=await navegador(pw);k=C();b=BC(regra_de());enche(b);b.d['usuarios/testesilva']={'uid':EU,'at':1};b.contas[EU]=dict(GOOGLE);D=dados.rico('2026-12-30',40,8)
        async def abre(LS=None,q='2027-01-01T09:00:00-03:00'):
            a=Aparelho(nav,b,dict(GOOGLE));await a.liga(q,None if LS else D,LS or {**BASE_LS('2027-01-01'),'cig-tour27':''},espera=11);await a.x("PALAVRAS.push("+VID+");rPalavra()");await avisos(a);await a.limpa();await a.passa(5000,4);return a
        cl=lambda a,s:a.js("s=>{const e=document.querySelector(s);if(!e)throw Error('não achei '+s);e.click()}",s)
        a=await abre();barra=await a.js("document.querySelector('#pvso [data-pvs=cm]').innerText");k.ok('a barra diz o total',str(total(b)) in barra,barra)
        b.zera();await cl(a,'#pvso [data-pvs=cm]');await a.passa(5000,5);L=await a.js(LST);r=b.zera();k.ok('primeira parte com poucos pedidos',r[0]<110 and 25<=len(L)<60,[r,len(L)])
        k.ok('resposta de hoje traz o comentário antigo',any(x[0]=='novo' for x in L) and L[0][0]=='k000',L[:3]);k.ok('curtidas batem',all(x[1]==real(b,x[0]) for x in L),[(x,real(b,x[0])) for x in L if x[1]!=real(b,x[0])][:4]);await a.foto('coment-1')
        n=0
        while await a.js("!!document.getElementById('pvc-an')") and n<20:
            v0=[x[0] for x in L];await cl(a,'#pvc-an');await a.passa(2500,3);L=await a.js(LST);n+=1
            if not set(v0)<=set(x[0] for x in L):k.ok('nada some ao pedir anteriores',False,n);break
        ids=[x[0] for x in L];k.ok(f'todos os comentários, sem repetir ({n} vezes)',len(ids)==len(set(ids))==total(b),[len(ids),len(set(ids)),total(b)])
        tops=[i for i in ids if not b.d[P+'comentarios/'+i].get('pai')];k.ok('em ordem',tops==sorted(tops),tops[:5]);k.ok('todas as curtidas batem',all(x[1]==real(b,x[0]) for x in L),[(x,real(b,x[0])) for x in L if x[1]!=real(b,x[0])][:4])
        # curtir, descurtir e curtir
        for alvo in('k005','k179'):
            n0=real(b,alvo)
            for v in(1,0,1):
                await cl(a,f'[data-pvl="{alvo}"]');await a.passa(900,2);z=[x for x in await a.js(LST) if x[0]==alvo][0];k.ok(f'{alvo}: '+('curte' if v else 'descurte'),z[1]==n0+v==real(b,alvo) and z[2]==('true' if v else 'false'),[z,n0,real(b,alvo)])
        # comenta, responde e apaga
        await a.js("(()=>{const e=document.getElementById('pvc-t');e.value='Meu comentário';e.dispatchEvent(new Event('input',{bubbles:true}))})()");await cl(a,'#pvc-go');await a.passa(3000,3);t1=total(b);barra=await a.js("document.querySelector('#pvso [data-pvs=cm]').innerText");k.ok('comentar soma na barra',str(t1) in barra,[barra,t1])
        meu=[i for i in b.d if i.startswith(P+'comentarios/') and b.d[i]['uid']==EU][0].split('/')[-1];await cl(a,f'[data-pvd="{meu}"]');await a.passa(900,2)
        if await a.js("document.getElementById('modal').classList.contains('on')"):await a.js("[...document.querySelectorAll('#modal button')].pop().click()");await a.passa(1500,2)
        k.ok('apagar o meu',total(b)==t1-1 and meu not in [x[0] for x in await a.js(LST)],[total(b),t1]);barra=await a.js("document.querySelector('#pvso [data-pvs=cm]').innerText");k.ok('e a barra acompanha',str(t1-1) in barra,barra)
        LS=await a.js("Object.fromEntries(Object.entries(localStorage))");k.ok('guardado no aparelho sem crescer demais',len(LS['cig-cm'])<60000,len(LS['cig-cm']));k.ok('sem erro',not a.erros,a.erros[:3]);await a.c.close()
        # reabre: outro apagou um antigo e um recente, e chegaram dois
        t=dados.ms('2027-01-01T12:00')
        for i in('k100','k178'):
            for q in [q for q in b.d if q.startswith(P+'comentarios/') and (q.endswith(i) or b.d[q].get('raiz')==i or b.d[q].get('pai')==i)]:del b.d[q]
        for i in range(2):b.d[P+f'comentarios/z{i}']=dict(uid='u0005',nome='P5',user='pessoa5',texto=f'Chegou {i}',at=t+i)
        c=await abre(LS,'2027-01-01T13:00:00-03:00');b.zera();await cl(c,'#pvso [data-pvs=cm]');await c.passa(5000,5);L=await c.js(LST);ids=[x[0] for x in L];r=b.zera()
        k.ok('reabriu: chegaram os novos e saíram os apagados','z0' in ids and 'z1' in ids and 'k178' not in ids and 'k100' not in ids,ids[-6:]);k.ok('curtida minha continua marcada',[x[2] for x in L if x[0]=='k179']==['true'],[x for x in L if x[0]=='k179'])
        n=0
        while await c.js("!!document.getElementById('pvc-an')") and n<20:await cl(c,'#pvc-an');await c.passa(2500,3);n+=1
        L=await c.js(LST);ids=[x[0] for x in L];org=[i for i in (q.split('/')[-1] for q in b.d if q.startswith(P+'comentarios/')) if not b.d[P+'comentarios/'+i].get('raiz') or P+'comentarios/'+b.d[P+'comentarios/'+i]['raiz'] in b.d]
        k.ok('no fim, exatamente o que está no banco',sorted(ids)==sorted(org),[len(ids),len(org),list(set(org)^set(ids))[:5]]);k.ok('curtidas batem',all(x[1]==real(b,x[0]) for x in L),[(x,real(b,x[0])) for x in L if x[1]!=real(b,x[0])][:4]);k.ok('sem erro na volta',not c.erros,c.erros[:3])
        # sem nada novo, reabrir custa quase nada
        LS=await c.js("Object.fromEntries(Object.entries(localStorage))");await c.c.close();c=await abre(LS,'2027-01-01T20:00:00-03:00');b.zera();await cl(c,'#pvso [data-pvs=cm]');await c.passa(4000,4);r=b.zera();k.ok('reabrir sem novidade custa pouco',r[0]<=12,r);await c.js("document.getElementById('pvc-x').click()");await c.passa(600)
        # sininho: comentário antigo que não está na parte guardada
        b.d[f'notificacoes/{EU}/itens/r_k030']={'tipo':'resposta','de':'u0007','nome':'P7','pid':'pv-2027-01-01','cid':'k030','rid':'k030','trecho':'x','at':int(await c.js('Date.now()'))};await c.x('ntFetch()');await c.passa(1500,2);await c.x("nvTab='av';show('nov')");await c.passa(900);await cl(c,'#v-nov [data-ntc], #v-nov [data-nti], #v-nov .nt-it button, #v-nov .nt-it');await c.passa(5000,5);k.ok('o sininho abre no comentário antigo','k030' in [x[0] for x in await c.js(LST)],await c.js("document.getElementById('pvc-sh').className"));await c.foto('coment-2');await c.c.close()
        # celular novo, sem a lista das minhas curtidas: curtir o que já estava curtido não some nem soma duas vezes
        d=await abre();k.ok('curtidas voltam com o backup',await d.x("cclTem('pv-2027-01-01','k179')"));await d.x('S.ccl=[]');await cl(d,'#pvso [data-pvs=cm]');await d.passa(5000,5);n0=real(b,'k179');z=[x for x in await d.js(LST) if x[0]=='k179'];await cl(d,'[data-pvl="k179"]');await d.passa(2500,3);z2=[x for x in await d.js(LST) if x[0]=='k179'];k.ok('já curtido em outro celular',z2[0][1]==n0==real(b,'k179') and z2[0][2]=='true',[z,z2,n0]);k.ok('sem erro no celular novo',not d.erros,d.erros[:3]);await nav.close()
    print(k.n,'conferências,',len(k.f),'falhas',k.f)
if __name__=='__main__':asyncio.run(main())
