"""Aniversários no painel e envio da data de nascimento (27/12/2026). Vai só a data de quem a escreveu depois que o app passou a dizer que o líder a vê (nascL).
Servidor na porta 8131 e fontes em /tmp/ft (npm i @fontsource/outfit). Banco de mentira na página; o que sai dela passa pelas regras (regras.py)."""
import asyncio,os,time
from playwright.async_api import async_playwright
import niver as N
from regras import Regras
from niver import abre,solta,C,FORA,RAIZ
RG=lambda a:Regras(open(a,encoding='utf-8').read())
NOVAS=RG(RAIZ+'/tools/firestore.rules')
def pode(R,op,d,uid='uA',dono='uA'):
    a={'uid':uid,'token':{'firebase':{'sign_in_provider':'google.com'},'email_verified':True}}
    return bool(R.pode(op,'members/'+dono,a,d,d if op=='get' else None,{}.get,int(time.time()*1000)))
FBX="""window.DB={};window.NEGA=0;window.FBX={fs:{},auth:{},doc:(f,...p)=>p.join('/'),collection:(f,...p)=>p.join('/'),query:c=>c,where:()=>0,limit:()=>0,orderBy:()=>0,
 getDoc:k=>Promise.resolve({exists:()=>k in DB,data:()=>DB[k]}),setDoc:(k,d)=>NEGA&&'nasc' in d?Promise.reject({code:'permission-denied'}):(DB[k]=JSON.parse(JSON.stringify(d)),Promise.resolve()),deleteDoc:k=>{delete DB[k];return Promise.resolve()},
 count:()=>Promise.resolve({data:()=>({count:0})}),getDocs:()=>Promise.resolve({docs:[]})};"""
async def pessoa(p,prof):
    await p.evaluate("()=>{"+FBX+"}")
    await p.evaluate("""a=>{window.A=a;__x("fbUser={uid:'uA',isAnonymous:false,email:'',providerData:[]};memIni=1;gatePassed=true;S.prof={...S.prof,full:'Pessoa de Teste',name:'Pessoa',user:'pessoateste',genero:'F',nasc:'',nascL:undefined,...A}")}""",prof)
async def envia(p,nega=0):
    await p.evaluate("n=>{NEGA=n;DB={};__x('pushMem.k=\"\";memV7=true;pushMem()')}",nega);await p.wait_for_timeout(250);return await p.evaluate("DB['members/uA']||null")
async def main():
    # primeiro com a chave dos cadastros anteriores desligada; o fim confere com ela ligada
    import re as _r,tempfile,shutil
    real=N.RAIZ;PG=open(real+'/index.html',encoding='utf-8').read();assert PG.count('const NASC_ANT=')==1
    def com(v):d=tempfile.mkdtemp();open(d+'/index.html','w',encoding='utf-8').write(_r.sub(r'const NASC_ANT=(true|false)','const NASC_ANT='+v,PG));return d
    N.RAIZ=com('false')
    async with async_playwright() as pw:
        b=await pw.chromium.launch(executable_path='/usr/bin/google-chrome')
        c,p=await abre(b,'2026-12-27')
        # quem já tinha cadastro: só a faixa, como foi prometido
        await pessoa(p,{'nasc':'2008-03-10'});d=await envia(p);C('cadastro antigo: só a faixa',d and 'nasc' not in d and d['faixa']=='18a24',d);C('regras aceitam sem a data',pode(NOVAS,'create',d))
        await p.evaluate("__x('rProf()')");x=await p.evaluate("document.getElementById('pf-nasc-p').textContent");C('perfil antigo diz faixa','só a sua faixa' in x,x)
        # salvar o nome sem mexer na data não envia a data
        await p.evaluate("__x(\"$('pf-full').value='Pessoa de Teste Dois';$('pf-name').value='Pessoa';$('pf-user').value='pessoateste';gnSet('pf-gn','F');$('pf-nasc').value='2008-03-10';$('pf-sv-n').click()\")");await p.wait_for_timeout(400)
        d=await envia(p);C('salvar outro campo não envia a data',d['nome']=='Pessoa de Teste Dois' and 'nasc' not in d,d)
        await p.evaluate("__x(\"$('pf-nasc').value='2008-03-11';$('pf-sv-n').click()\")");await p.wait_for_timeout(400);d=await envia(p);C('mudou a data: vai completa',d.get('nasc')=='2008-03-11',d);C('regras aceitam a data',pode(NOVAS,'create',d) and pode(NOVAS,'update',d))
        x=await p.evaluate("document.getElementById('pf-nasc-p').textContent");C('perfil passa a dizer que o líder vê','líder do grupo vê' in x,x)
        # regras antigas ainda no ar: grava sem a data, sem perder o resto
        d2=await envia(p,1);C('regras antigas: grava sem a data',d2 and 'nasc' not in d2 and d2['faixa']=='18a24',d2)
        for v in('10/03/2008','2008-13-01','2008-3-1','1808-03-01','<b>',20080310,''):C('regras recusam '+repr(v),not pode(NOVAS,'create',{**d,'nasc':v}))
        C('regras: campo a mais recusado',not pode(NOVAS,'create',{**d,'idade':18}));C('regras: outra pessoa não lê',not pode(NOVAS,'get',d,uid='uB'));C('regras: a própria lê',pode(NOVAS,'get',d))
        # cadastro novo
        for modo,txt in(('undefined','data de nascimento, nível'),("true",'vê a sua data de nascimento'),("'n'",'vê essa data'),("'gun'",'vê a sua data')):
            await pessoa(p,{'full':'','name':'','genero':''});await p.evaluate("m=>__x(\"$('modal').classList.remove('on');askName(()=>{},\"+m+\")\")",modo);await p.wait_for_timeout(300);x=await p.evaluate("document.getElementById('m-p').textContent")
            C('cadastro '+modo+' avisa',txt in x and 'ninguém: no painel' not in x,x);await p.screenshot(path=f"{FORA}/nasc-cad-{modo.strip(chr(39))}.png")
            await p.evaluate("""__x("$('m-full').value='Pessoa Nova Silva';$('m-in').value='Nova';$('m-user').value='pessoateste';gnSet('m-gn','F');$('m-nasc').value='2010-01-02';S.prof.user='pessoateste';$('m-ok').click()")""");await p.wait_for_timeout(400);d=await envia(p);C('cadastro '+modo+' envia a data',d and d.get('nasc')=='2010-01-02',d)
        await pessoa(p,{'nasc':'2008-03-10','user':''});await p.evaluate("__x(\"$('modal').classList.remove('on');askName(()=>{},'u')\")");await p.evaluate("""__x("$('m-user').value='pessoateste';S.prof.user='pessoateste';$('m-ok').click()")""");await p.wait_for_timeout(400);d=await envia(p);C('completar só o @ não envia a data',d and 'nasc' not in d,d)
        C('nenhum texto antigo',await p.evaluate("!/não aparece para ninguém: no painel/.test([...document.querySelectorAll('section,.modal,.sheet')].filter(e=>e.id!=='v-nov').map(e=>e.textContent).join(' '))"));C('app sem erro',not p.erros,p.erros)
        x=await p.evaluate("document.getElementById('v-priv').textContent");C('privacidade','gênero, data de nascimento, nível' in x and 'nunca veem a sua data' in x and 'Data de nascimento, anotações' not in x);await c.close()
        # quadro do painel, com nomes inventados
        G=[('a','Ana Beatriz Moura','2008-12-27'),('b','Bruno Costa','1999-12-28'),('c','Carla Dias de Albuquerque Vasconcelos','2011-01-01'),('d','Davi Rocha','2009-01-03'),('e','Elisa Prado','1990-01-04'),('f','Fábio Nunes','2004-12-05'),('g','Gabi Lima',None),('h','Hugo Reis','<img src=x onerror=1>')]
        for w,h,t in((390,844,'light'),(320,568,'dark')):
            c,p=await abre(b,'2026-12-27',w,h,t);await p.evaluate("()=>{"+FBX+"}")
            await p.evaluate("""g=>{window.G=g;__x("isAdm=true;ADM.rows=G.map(([id,nome,nasc],i)=>({id,nome,user:'u'+id,ultimo:Date.now()-i*3e5,nivel:1+i,genero:'F',faixa:'18a24',conta:'google',...(nasc?{nasc}:{})}));ADM.at=Date.now();G.forEach(x=>PVS.av[x[0]]='');$('modal').classList.remove('on');show('adm');loadAdm()")}""",G);await p.wait_for_timeout(500)
            x=await p.evaluate("document.getElementById('ad-nv').innerText");s=str(w)
            C(s+' hoje',x.index('Hoje')<x.index('Ana Beatriz') and 'Hoje · faz 18 anos' in x,x);C(s+' próximos',all(q in x for q in('Amanhã · faz 27 anos','Sexta-feira, 1º de janeiro · faz 16 anos','3 de janeiro')),x);C(s+' oitavo dia fora','Elisa' not in x.split('Ver todos')[0],x)
            C(s+' sem data','2 pessoas' in x and 'Gabi' not in x and 'Hugo' not in x,x);await p.screenshot(path=f'{FORA}/nv-{s}.png')
            await p.tap('#ad-nv-m');await p.wait_for_timeout(200);x=await p.evaluate("document.getElementById('ad-nv').innerText");C(s+' mês',x.count('Ana Beatriz')==2 and '5 de dezembro · fez 22 anos' in x,x);await p.screenshot(path=f'{FORA}/nv-{s}-mes.png',full_page=True)
            C(s+' cabe na largura',await p.evaluate("document.documentElement.scrollWidth<=innerWidth"));await p.tap('#ad-nv [data-adp=a]');await p.wait_for_timeout(400);x=await p.evaluate("document.getElementById('adp-sh').innerText");C(s+' ficha','27/12/2008 · 18 anos' in x,x);await p.screenshot(path=f'{FORA}/nv-{s}-ficha.png')
            C(s+' sem erro',not p.erros,p.erros);await c.close()
        # chave dos cadastros anteriores ligada
        N.RAIZ=com('true')
        c,p=await abre(b,'2026-12-27');await pessoa(p,{'nasc':'2008-03-10'});d=await envia(p);C('chave ligada: cadastro antigo vai completo',d and d.get('nasc')=='2008-03-10' and pode(NOVAS,'update',d),d)
        await p.evaluate("__x('rProf()')");x=await p.evaluate("[document.getElementById('pf-nasc-p').textContent,document.getElementById('v-priv').textContent,__x('JSON.stringify(NOVIDADES)')].join('|')");C('chave ligada: textos','líder do grupo vê a sua data' in x and 'só a faixa de idade' not in x and 'não aparece para ninguém' not in x,x[:300]);C('chave ligada: sem erro',not p.erros,p.erros)
        await c.close();N.RAIZ=real
        # contas de data
        for dia,nas,f,i in(('2027-02-27','2004-02-29',1,23),('2028-02-28','2004-02-29',1,24),('2027-12-31','2000-01-01',1,28),('2027-05-05','2000-05-05',0,27),('2027-05-06','2000-05-05',365,28)):
            c,p=await abre(b,dia);r=await p.evaluate("n=>{window.Q=n;return __x('(q=>[q.f,q.i])(nvAn(Q))')}",nas);C(f'{dia} {nas}',r==[f,i],r);await c.close()
        await b.close();print(N.ok,'conferências,',N.fal,'falhas')
asyncio.run(main())
