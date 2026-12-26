"""Segurança: textos com código em todos os campos que vêm do banco não podem rodar no painel nem no celular dos outros."""
from base import *;import dados
from p5 import poe,cl
from p8 import VER
X='<img src=x onerror="window.__xss=(window.__xss||0)+1">';Y='"><img src=x onerror=window.__xss=1>';Z="');window.__xss=1;//"
def suja(v,k=''):
    if isinstance(v,str):return v if k in('tipo','status','genero','conta','sit') else X+v+Y+Z
    if isinstance(v,dict):return {a:suja(b,a) for a,b in v.items()}
    if isinstance(v,list):return [suja(b) for b in v]
    return v
async def main():
    C=Conta()
    async with async_playwright() as pw:
        nav=await navegador(pw)
        def banco():
            b=dados.semente(Banco());n={}
            for k,v in b.d.items():
                w=dict(v)
                for a in v:
                    if a not in('uid','de','cid','pid','rid','pai','raiz','at','meses','autor') and not(k.startswith('oracoes') and a=='temas'):w[a]=suja(v[a],a)
                if k.startswith('feedback') and 'ref' in v:w['ref']={**v['ref'],'nome':X}
                n[k]=w
            for u in('uA','uB','uC',GOOGLE['uid']):n['avatares/'+u]={'foto':'data:image/jpeg;base64,AAAA"><img src=x onerror=window.__xss=1>','at':1}
            n['moderacao/uB']={'tipo':'silencio','alcance':'tudo','motivo':X,'nome':X,'at':1,'ate':1e15};n['notificacoes/'+GOOGLE['uid']+'/itens/r_c5']={**n['notificacoes/'+GOOGLE['uid']+'/itens/r_c5'],'nome':X,'trecho':X}
            b.d=n;return b
        a=await celular(nav,'2026-12-23T16:00:00-03:00',dados.rico(),banco(),ADMIN)
        for t,f in(('adm','loadAdm()'),('admsg','loadMsg()'),('adpo','loadPo()')):
            await a.vai(t);await a.x(f);await a.passa(2000,3)
            for s in('#mg-list [data-mgo]','#v-adpo [data-pof]','#v-admsg [data-mf]'):
                for i in range(await a.js("s=>document.querySelectorAll(s).length",s)):await a.js("([s,i])=>{const e=document.querySelectorAll(s)[i];e&&e.click()}",[s,i]);await a.passa(150)
            if t=='adm':
                await a.x("admVai('pes');admGA=new Set([0,1,2,3]);rAdm()");await a.passa(400)
                for u in('uA','uB'):
                    await cl(a,f'[data-adp="{u}"]',300)
                    for i in range(4):await a.js("i=>{const e=document.querySelectorAll('#adp-sh [data-adt]')[i];e&&e.click()}",i);await a.passa(150)
                    await a.limpa()
                await a.x("mdAbrir('silencio','uA','<img src=x onerror=window.__xss=1>')");await a.passa(300);await a.limpa()
            C.ok('painel '+t+': nada roda',not await a.js("window.__xss"),await a.js("window.__xss"))
        await a.vai('nov')
        for i in range(4):await a.js("i=>{const e=document.querySelectorAll('#nv-tb button')[i];e&&!e.hidden&&e.click()}",i);await a.passa(400)
        C.ok('sininho do administrador: nada roda',not await a.js("window.__xss"));print('   erros',a.erros[:3]);await a.c.close()
        b=banco();b.d['moderacao/'+GOOGLE['uid']]={'tipo':'silencio','alcance':'comentarios','motivo':X,'nome':X,'at':1,'ate':int(1.9e12)};S=dados.rico();a=await celular(nav,'2026-12-23T16:00:00-03:00',S,b);await a.passa(3000,3);await avisos(a);await a.vai('hoje');await a.passa(2000,3);await cl(a,'#pvso [data-pvs]:not([data-pvs=lk])',1500);C.ok('comentários: nada roda',not await a.js("window.__xss") and len(await a.js(VER,'#pvc-b'))>50);await a.limpa();await a.x('ntFetch(true)');await a.passa(1200);await a.vai('nov');await a.js("document.querySelectorAll('#nv-tb button')[1].click()");await a.passa(500);await a.vai('sug');await a.x('sgFetch(true)');await a.passa(900);C.ok('avisos e suporte: nada roda',not await a.js("window.__xss"));print('   erros',a.erros[:3]);await a.c.close()
        # dados do próprio aparelho (também entram por backup)
        S=dados.rico()
        for k in('notes','books','sermons','preg','goals','cartas'):S[k]=suja(S[k]) if not isinstance(S[k],dict) else {i:suja(v) for i,v in S[k].items()}
        for k in('sermons','preg','goals','books','cartas'):
            for i,v in enumerate(S[k]):
                v['id']=f'{k[0]}{i}'
                if k=='preg':v['data']='2026-12-20';v['ser']='s0'
                if k=='cartas':v['escrita']='2026-12-04';v['abre']='2026-12-23'
                if k=='books':v['s']='Lido' if i<3 else 'A ler';v['fim']='2026-12-05' if i<3 else ''
                if k=='goals':v['cat']='esp'
        S['prof'].update(name=X,persW=X);a=await celular(nav,'2026-12-23T16:00:00-03:00',S,Banco())
        for t in['hoje','plano','conq','jejum','perfil','livros','est','pulpito','obj','notas','grifos','cartas','cfg']:await a.vai(t);await a.passa(300)
        for x in("openSer('s0')","rPrg&&0","pnAbre(null,'novo')","eaAbre()","ctEscreve()"):
            await a.limpa()
            try:await a.x(x)
            except Exception as e:print('   ',x,str(e)[:100])
            await a.passa(400)
        C.ok('dados do aparelho: nada roda',not await a.js("window.__xss"),await a.js("window.__xss"));print('   erros',a.erros[:3]);await nav.close()
    C.fim()
asyncio.run(main())
