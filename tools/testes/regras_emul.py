"""As regras do banco no simulador oficial do Google (26/12/2026). Sorteia pedidos válidos e estragados (campo a mais, a menos, de outro tipo, comprido demais, de outra pessoa),
manda para o simulador e para o nosso avaliador (regras.py) e compara a resposta. Depois confere uma lista fixa do que tem de passar e do que tem de ser recusado.
python3 regras_emul.py [quantos] [semente]"""
import sys,random,json,copy,datetime,collections
from emul import *
from regras import regra_de
N=int(sys.argv[1]) if len(sys.argv)>1 and sys.argv[1].isdigit() else 6000;R=random.Random(int(sys.argv[2]) if len(sys.argv)>2 else 1)
ms=lambda q:int(datetime.datetime.fromisoformat(q+'-03:00').timestamp()*1000)
U={'ana':{'uid':'uAna','email':'ana@exemplo.com'},'bia':{'uid':'uBia','email':'bia@exemplo.com'},'anon':{'uid':'uAnon','isAnonymous':True},'dono':{'uid':'uDono','email':DONO},'fora':None,
   'bloq':{'uid':'uBloq','email':'c@exemplo.com'},'silc':{'uid':'uSilC','email':'d@exemplo.com'},'silt':{'uid':'uSilT','email':'e@exemplo.com'},'silv':{'uid':'uSilV','email':'f@exemplo.com'}}
AG=int(__import__('time').time()*1000);SEED={}
for h,u in(('ana','uAna'),('bia.b','uBia'),('caio','uBloq'),('silc','uSilC'),('silt','uSilT'),('silv','uSilV'),('anonimo','uAnon')):SEED['usuarios/'+h]={'uid':u,'at':1}
HD={u:h for h,u in(('ana','uAna'),('bia.b','uBia'),('caio','uBloq'),('silc','uSilC'),('silt','uSilT'),('silv','uSilV'),('anonimo','uAnon'))}
for u,t,al,ate in(('uBloq','bloqueio','tudo',0),('uSilC','silencio','comentarios',AG+864e5),('uSilT','silencio','tudo',AG+864e5),('uSilV','silencio','tudo',AG-864e5)):SEED['moderacao/'+u]={'tipo':t,'alcance':al,'motivo':'Linguagem ofensiva','at':1,'ate':int(ate),'nome':'X'}
P='palavras/v1/';SEED[P+'comentarios/r1']={'uid':'uAna','nome':'Ana','user':'ana','texto':'Primeiro','at':1};SEED[P+'comentarios/r2']={'uid':'uBia','nome':'Bia','user':'bia.b','texto':'Segundo','at':2}
SEED[P+'comentarios/s1']={'uid':'uBia','nome':'Bia','user':'bia.b','texto':'Resposta','at':3,'pai':'r1','raiz':'r1'};SEED[P+'comentarios/s2']={'uid':'uAna','nome':'Ana','user':'ana','texto':'Resposta da resposta','at':4,'pai':'s1','raiz':'r1'}
SEED[P+'comentarios/velho']={'uid':'uBia','nome':'Bia','texto':'Resposta antiga, sem raiz','at':3,'pai':'r1'}
SEED[P+'ccurtidas/r1_uBia']={'cid':'r1','at':1};SEED[P+'curtidas/uBia']={'at':1};SEED[P+'vistas/uBia']={'at':1}
SEED['oracoes/an']={'temas':['familia'],'outro':'','texto':'Pela família','anon':True,'at':1,'status':'novo'};SEED['oracoes/da']={'temas':['cura'],'texto':'Pela saúde','anon':False,'at':1,'status':'lido','uid':'uAna','nome':'Ana Souza','apelido':'Ana','user':'ana'}
SEED['feedback/fa']={'uid':'uAna','nome':'Ana Souza','tipo':'sugestao','texto':'Uma ideia','at':1,'status':'nova'};SEED['feedback/fb']={'uid':'uBia','nome':'Bia Lima','tipo':'problema','texto':'Não toca','at':1,'status':'lida','resp':'Oi','respAt':2}
SEED['members/uAna']={'nome':'Ana Souza','ultimo':1,'leituras':10};SEED['avatares/uBia']={'foto':'data:image/jpeg;base64,AAAA','at':1};SEED['backups/uAna']={'data':'CIG2:abc','at':1,'v':1};SEED['backups/uAna/fotos/fmy5uvsfqgb4e']={'d':'AAAA','at':1};SEED['backups/uBia/fotos/fmy5uvsfqgb4f']={'d':'AAAA','at':1};SEED['notificacoes/uAna/itens/c_r1_uBia']={'tipo':'curtida','de':'uBia','nome':'Bia','pid':'v1','cid':'r1','at':1}
def let(n):return ''.join(R.choice(['a','é','ç','Ã','z',' ','😀','"']) for _ in range(max(0,n)))
def alvo():
    """(caminho, documento válido para quem) de cada coleção"""
    k=R.choice(['members','curtidas','vistas','ccurtidas','comentarios','comentarios','respostas','respostas','avatares','notif','notif','usuarios','backups','fotos','oracoes','oracoes','oracoesup','oracoesadm','feedback','feedback','feedbackadm','moderacao'])
    q=R.choice(list(U));u=U[q];uid=u['uid'] if u else 'uAna'
    if k=='members':return q,'members/'+uid,{'nome':'Ana Souza','apelido':'Ana','ultimo':AG,'leituras':R.choice([0,10,41,365]),'dias':3,'seq':2,'xp':50,'nivel':1,'aparelho':'iPhone','inicio':1,'meses':{'1':{'l':1}},'personagem':'Davi','versao':'20261226184748','conta':'google','email':'x@y.com','user':HD.get(uid,'ana'),'genero':'F','faixa':'18a24',**R.choice([{},{'nasc':'2004-05-06'},{'nasc':R.choice(['06/05/2004','2004-13-01','2004-5-6',20040506,'','2004-05-06x'])}])}
    if k in('curtidas','vistas'):return q,P+k+'/'+uid,{'at':AG}
    if k=='ccurtidas':c=R.choice(['r1','r2','s1']);return q,P+f'ccurtidas/{c}_{uid}',{'cid':c,'at':AG}
    if k=='comentarios':return q,P+'comentarios/n%d'%R.randrange(40),{'uid':uid,'nome':'Ana','user':HD.get(uid,'ana'),'texto':'Amém, irmãos!','at':AG}
    if k=='respostas':p,z=R.choice([('r1','r1'),('s1','r1'),('s2','r1'),('r2','r2'),('velho','r1'),('s1','r2'),('s1','s1'),('naotem','r1'),('r1','naotem'),('r2','r1')]);return q,P+'comentarios/m%d'%R.randrange(40),{'uid':uid,'nome':'Ana','user':HD.get(uid,'ana'),'texto':'@bia.b sim','at':AG,'pai':p,'raiz':z}
    if k=='avatares':return q,'avatares/'+uid,{'foto':'data:image/jpeg;base64,'+'A'*R.choice([4,400,29970,29977,29978]),'at':AG}
    if k=='notif':
        if R.random()<.5:c=R.choice(['r1','r2','s1']);return q,f"notificacoes/{SEED[P+'comentarios/'+c]['uid']}/itens/c_{c}_{uid}",{'tipo':'curtida','de':uid,'nome':'Bia','pid':'v1','cid':c,'trecho':'Primeiro','at':AG}
        c,r=R.choice([('r1','s1'),('s1','s2'),('r1','s2'),('r1','naotem')]);return q,f"notificacoes/{SEED[P+'comentarios/'+c]['uid']}/itens/r_{r}",{'tipo':'resposta','de':uid,'nome':'Bia','pid':'v1','cid':c,'rid':r,'trecho':'x','at':AG}
    if k=='usuarios':return q,'usuarios/'+R.choice(['ana','novo','a','ab','abc','a..b','.abc','abc.','Abc','a b','joão','x'*20,'x'*21,'a_b.c','__','a.b.c','1234']),{'uid':uid,'at':AG}
    if k=='fotos':return q,'backups/'+R.choice([uid,uid,uid,'uAna'])+'/fotos/'+R.choice(['fmy5uvsfqgb4e','fmy5novaaaaaa','f1234567','f12345678','Fmy5uvsfqgb4e','xmy5uvsfqgb4e','f'+'a'*20,'f'+'a'*21,'fabc-12345678']),{'d':'A'*R.choice([4,4000,409999,410000,410001]),'at':AG}
    if k=='backups':return q,'backups/'+uid,{'data':'CIG2:'+'x'*R.choice([10,2000]),'at':AG,'v':1}
    if k=='oracoes':
        d={'temas':R.sample(['cura','libertacao','familia','financas','espiritual','trabalho','salvacao','outros'],R.randrange(1,9)),'outro':'','texto':'Orem por nós','anon':True,'at':AG,'status':'novo'}
        if R.random()<.5:d.update(anon=False,uid=uid,nome='Ana Souza',apelido='Ana',user='ana')
        return q,'oracoes/o%d'%R.randrange(60),d
    if k=='oracoesup':i=R.choice(['an','da']);return q,'oracoes/'+i,{**E_.get('oracoes/'+i,SEED['oracoes/'+i]),'sit':R.choice(['bencao','melhora','nada']),'sitTx':'Deus respondeu','sitAt':AG+R.randrange(9)}
    if k=='oracoesadm':i=R.choice(['an','da']);return R.choice(['dono','dono',q]),'oracoes/'+i,{**E_.get('oracoes/'+i,SEED['oracoes/'+i]),'status':R.choice(['lido','orando','arquivado','nada']),'orei':True,'oreiAt':AG,'quarta':True}
    if k=='feedback':return q,'feedback/g%d'%R.randrange(60),{'uid':uid,'nome':'Ana Souza','apelido':'Ana','tipo':R.choice(['sugestao','problema','elogio','denuncia','revisao','outro']),'texto':'Não abre','at':AG,'aparelho':'iPhone','versao':'1','status':'nova',**({'ref':{'pid':'v1','cid':'r1','autor':'uBia','nome':'Bia'}} if R.random()<.3 else {})}
    if k=='feedbackadm':i=R.choice(['fa','fb']);return R.choice(['dono','dono',q]),'feedback/'+i,{**E_.get('feedback/'+i,SEED['feedback/'+i]),'status':R.choice(['lida','arquivada','x']),'resp':let(R.choice([3,2500])),'respAt':AG}
    return R.choice(['dono','dono',q]),'moderacao/'+R.choice(['uBia','uNovo']),{'tipo':R.choice(['bloqueio','silencio']),'alcance':'tudo','motivo':'Ofensa a outros','at':AG,'ate':R.choice([0,AG+int(864e5),AG-1]),'nome':'Bia'}
LIM=[1,2,3,4,5,19,20,21,29,30,31,40,41,59,60,61,89,90,91,100,101,299,300,301,500,501,1000,1001,1500,1501]
def estraga(d):
    d=copy.deepcopy(d)
    for _ in range(R.choice([1,1,1,2])):
        k=R.choice(list(d)) if d else None;m=R.random()
        if m<.16 or k is None:d[R.choice(['a_mais','admin','status','uid','email','pai','raiz','resp','rid'])]=R.choice(['x',1,True])
        elif m<.32:d.pop(k)
        elif m<.52:d[k]=R.choice(['texto',7,1.5,True,None,[],['cura'],{},{'a':1},-1,''])
        elif m<.8 and isinstance(d[k],str):d[k]=let(R.choice(LIM))
        elif m<.9 and k in('uid','de'):d[k]=R.choice(['uAna','uBia','uDono'])
        elif isinstance(d[k],list):d[k]=d[k]+[R.choice(['cura','inventado',1])]*R.choice([1,8])
    return d
E_={}
def main():
    global E_
    E=Emul();arq='/tmp/emul-%d.rules'%E.porta;f=regra_de(arq);K=type('B',(),{'negados':[],'agora':lambda s:AG})();K.d=E_;dif=[];C=collections.Counter();erros=[]
    def nosso(u,op,p,novo=None,W=None):return f(u,op,p,{'where':W} if op=='list' else novo,E_.get(p),K)
    def semeia():
        E.limpa();E_.clear();E_.update(copy.deepcopy(SEED));L=list(SEED.items())
        for i in range(0,len(L),200):
            c,j=E.pede('POST',E.BASE+':commit',{'writes':[{'update':{'name':E.NOME+'/'+p,'fields':{k:enc(v) for k,v in d.items()}}} for p,d in L[i:i+200]]},'dono');assert c==200,j
    semeia()
    def compara(q,op,p,novo=None,W=None):
        u=U[q];a=nosso(u,op,p,novo,W)
        if op=='get':c,j=E.get(p,u)
        elif op=='list':c,j=E.lista(p,W,u)
        elif op=='delete':c,j=E.apaga(p,u)
        else:c,j=E.set(p,novo,u)
        b=c in(200,404);C[(p.split('/')[0]+('/'+p.split('/')[2] if p.count('/')>1 else ''),op,'aceito' if b else 'recusado')]+=1
        if c not in(200,403,404):erros.append((c,q,op,p,str(j)[:200]))
        if a!=b:dif.append((q,op,p,novo or W,'nosso '+('aceita' if a else 'recusa'),'Google '+('aceita' if b else 'recusa'),str(j)[-300:] if not b else ''))
        if b and op in('create','update'):E_[p]=json.loads(json.dumps(novo))
        if b and op=='delete':E_.pop(p,None)
        return b
    for n in range(N):
        if n%700==699:semeia()
        z=R.random()
        if z<.72:
            q,p,d=alvo()
            if R.random()<.55:d=estraga(d)
            if R.random()<.12:q=R.choice(list(U))
            compara(q,'update' if p in E_ else 'create',p,d)
        elif z<.84:compara(R.choice(list(U)),'get',R.choice(list(E_)+['oracoes/naotem','feedback/naotem','members/uBia','usuarios/livre','backups/uBia','palavras/v1','outra/coisa']))
        elif z<.92:compara(R.choice(list(U)),'delete',R.choice(list(E_)))
        else:
            c=R.choice(['members','feedback','oracoes','usuarios','avatares','backups','backups/uAna/fotos','backups/uBia/fotos','moderacao',P+'comentarios',P+'curtidas',P+'vistas',P+'ccurtidas','notificacoes/uAna/itens','notificacoes/uBia/itens']);q=R.choice(list(U));uid=(U[q] or {'uid':'uAna'})['uid']
            W=R.choice([[],[],[{'f':'uid','op':'==','v':uid}],[{'f':'uid','op':'==','v':'uBia'}],[{'f':'at','op':'>','v':1}],[{'or':'at','d':'desc'},{'lim':25}],[{'f':'at','op':'<','v':9},{'or':'at','d':'desc'},{'lim':25}],[{'f':'cid','op':'==','v':'r1'}]]);compara(q,'list',c,None,W)
    print(N,'pedidos sorteados;',sum(v for k,v in C.items() if k[2]=='aceito'),'aceitos e',sum(v for k,v in C.items() if k[2]=='recusado'),'recusados pelo Google;',len(dif),'respostas diferentes do nosso avaliador;',len(erros),'erros de outro tipo')
    vis=collections.Counter()
    for d in dif:
        k=(d[1],d[2].split('/')[0],d[4]);vis[k]+=1
        if vis[k]<=3:print('  DIFERENTE',d[0],d[1],d[2],json.dumps(d[3],ensure_ascii=False)[:420],'|',d[4],'|',d[5],'|',d[6])
    for e in erros[:5]:print('  ERRO',e)
    if '-v' in sys.argv:
        for k,v in sorted(C.items()):print('   ',*k,v)
    nc=cobre(E);E.fecha();return len(dif)+len(erros)+fixa()
def cobre(E):
    '''partes das regras que nenhum pedido chegou a avaliar'''
    cob=E.cobertura();L=E.txt.split('\n');nunca=[]
    def anda(r):
        for x in r if isinstance(r,list) else [r]:
            if not x.get('values') and 'sourcePosition' in x:
                p=x['sourcePosition'];nunca.append((p.get('line'),L[p.get('line',1)-1].strip()[:80]))
            else:anda(x.get('children',[]))
    anda(cob.get('report',[]));print('partes das regras que nenhum pedido avaliou:',len(nunca),nunca[:10]);return nunca
def fixa():
    '''o que tem de passar e o que tem de ser recusado, com o relógio do simulador controlado (faketime). O relógio só anda para a frente: o simulador não volta no tempo'''
    E=Emul(relogio=True);f=[];n=0;H=ms('2027-02-10T12:00')
    def ok(nome,c,quer):
        nonlocal n;n+=1;c=c[0] if isinstance(c,tuple) else c;v=c in(200,404)
        if v!=quer:f.append(nome);print('FALHOU',nome,'->',c)
    A,B,AN,D=U['ana'],U['bia'],U['anon'],U['dono'];M={'nome':'Ana Souza','ultimo':1}
    # leituras: só depois de 1º/1/2027 às 0h de Brasília, com folga de 2 dias
    for q,l,v in(('2026-12-26T12:00',365,True),('2026-12-31T23:58',365,True),('2027-01-01T00:02',365,False),('2027-01-01T00:02',2,True),('2027-01-01T00:02',3,False),('2027-02-10T11:00',42,True),('2027-02-10T11:00',44,False)):E.hora(ms(q));ok(f'{l} leituras em {q}',E.set('members/uAna',{**M,'leituras':l},A),v)
    # silenciamento: vale até a hora marcada e termina sozinho
    E.hora(H);ok('usuário',E.set('usuarios/ana',{'uid':'uAna','at':1},A),True);ok('silencia',E.set('moderacao/uAna',{'tipo':'silencio','alcance':'comentarios','motivo':'Ofensa','at':1,'ate':H+3600000,'nome':'Ana'},D),True)
    C={'uid':'uAna','nome':'Ana','user':'ana','texto':'Amém','at':1};S={'uid':'uAna','nome':'Ana Souza','tipo':'problema','texto':'Ajuda','at':1,'status':'nova'}
    ok('silenciada não comenta',E.set(P+'comentarios/a',C,A),False);ok('mas fala com o suporte',E.set('feedback/a',S,A),True);E.hora(H+3590000);ok('ainda silenciada',E.set(P+'comentarios/a',C,A),False);E.hora(H+3620000);ok('prazo acabou: comenta',E.set(P+'comentarios/a',C,A),True)
    ok('silencia tudo',E.set('moderacao/uAna',{'tipo':'silencio','alcance':'tudo','motivo':'Ofensa','at':1,'ate':H+9000000,'nome':'Ana'},D),True);ok('sem suporte',E.set('feedback/b',S,A),False);ok('pede revisão',E.set('feedback/c',{**S,'tipo':'revisao'},A),True);ok('grava backup',E.set('backups/uAna',{'data':'x','at':1,'v':1},A),True)
    ok('bloqueia',E.set('moderacao/uAna',{'tipo':'bloqueio','alcance':'tudo','motivo':'Ofensa','at':1,'ate':0,'nome':'Ana'},D),True)
    for nome,p,d in(('perfil','members/uAna',M),('backup','backups/uAna',{'data':'x','at':1,'v':1}),('foto do Púlpito','backups/uAna/fotos/fmy5uvsfqgb4e',{'d':'AAAA','at':1}),('curtida',P+'curtidas/uAna',{'at':1}),('vista',P+'vistas/uAna',{'at':1}),('comentário',P+'comentarios/b',C),('foto','avatares/uAna',{'foto':'data:image/jpeg;base64,AA','at':1}),('oração','oracoes/a',{'temas':['cura'],'texto':'Orem por mim','anon':True,'at':1,'status':'novo'}),('suporte','feedback/d',S),('@','usuarios/outro',{'uid':'uAna','at':1})):ok('bloqueada não grava: '+nome,E.set(p,d,A),False)
    ok('bloqueada pede revisão',E.set('feedback/e',{**S,'tipo':'revisao'},A),True);ok('bloqueada lê o motivo',E.get('moderacao/uAna',A),True);ok('bloqueada não se libera',E.apaga('moderacao/uAna',A),False);ok('o dono libera',E.apaga('moderacao/uAna',D),True);ok('volta a comentar',E.set(P+'comentarios/b',C,A),True)
    # privacidade
    ok('dono sem e-mail confirmado não é dono',E.lista('members',[],{**D,'verificado':False}),False);ok('dono lista pessoas',E.lista('members',[],D),True)
    for q,u in(('Bia',B),('sem conta',AN),('ninguém',None)):
        ok(q+' não lê o backup da Ana',E.get('backups/uAna',u),False);ok(q+' não lê o perfil da Ana',E.get('members/uAna',u),False);ok(q+' não lista pessoas',E.lista('members',[],u),False);ok(q+' não lista orações',E.lista('oracoes',[],u),False);ok(q+' não lê a mensagem da Ana',E.get('feedback/a',u),False);ok(q+' não lista @',E.lista('usuarios',[],u),False);ok(q+' não lista fotos',E.lista('avatares',[],u),False)
    ok('dono não lê backups',E.get('backups/uAna',D),False);ok('dono não lista backups',E.lista('backups',[],D),False);ok('sem conta não vê comentários',E.lista(P+'comentarios',[],AN),False);ok('tamanho do backup: 999.999',E.set('backups/uAna',{'data':'x'*999999,'at':1,'v':1},A),True);ok('tamanho do backup: 1 milhão',E.set('backups/uAna',{'data':'x'*1000000,'at':1,'v':1},A),False)
    # fotos do Púlpito no backup (26/12/2026)
    f1='backups/uAna/fotos/fmy5uvsfqgb4e';X={'d':'A'*400000,'at':1};ok('foto: Ana grava',E.set(f1,X,A),True);ok('foto: grava de novo',E.set(f1,X,A),True);ok('foto: Ana lê',E.get(f1,A),True);ok('foto: Ana conta',E.conta('backups/uAna/fotos',[],A),True);ok('foto: Ana lista 3',E.lista('backups/uAna/fotos',[{'lim':3}],A),True);ok('foto grande demais',E.set(f1,{'d':'A'*410001,'at':1},A),False);ok('foto com campo a mais',E.set(f1,{**X,'nome':'x'},A),False);ok('foto com id estranho',E.set('backups/uAna/fotos/outra-coisa',X,A),False)
    for q,u in(('Bia',B),('o dono do painel',D),('sem conta',AN),('ninguém',None)):ok(q+' não lê a foto da Ana',E.get(f1,u),False);ok(q+' não lista as fotos',E.lista('backups/uAna/fotos',[],u),False);ok(q+' não grava na pasta da Ana',E.set('backups/uAna/fotos/fmy5uvsfqgb4z',X,u),False);ok(q+' não apaga a foto',E.apaga(f1,u),False)
    ok('foto: Ana apaga',E.apaga(f1,A),True);ok('foto que não existe: lê',E.get(f1,A),True);ok('foto que não existe: apaga',E.apaga(f1,A),True)
    # o que o app faz desde 26/12: em partes, contagem e curtida repetida
    ok('comentários em partes',E.lista(P+'comentarios',[{'or':'at','d':'desc'},{'lim':25}],B),True);ok('comentários anteriores',E.lista(P+'comentarios',[{'f':'at','op':'<','v':9},{'or':'at','d':'desc'},{'lim':25}],B),True);ok('só os novos',E.lista(P+'comentarios',[{'f':'at','op':'>','v':0},{'or':'at','d':'desc'},{'lim':25}],B),True)
    ok('curtir comentário',E.set(P+'ccurtidas/a_uBia',{'cid':'a','at':1},B),True);ok('curtir de novo é recusado',E.set(P+'ccurtidas/a_uBia',{'cid':'a','at':2},B),False);c=E.conta(P+'ccurtidas',[{'f':'cid','op':'==','v':'a'}],B);ok('contar curtidas de um comentário',c,True);ok('dá 1',200 if c[1]==1 else 0,True);ok('contar sem conta Google',E.conta(P+'ccurtidas',[],AN),False);ok('avisa a curtida',E.set('notificacoes/uAna/itens/c_a_uBia',{'tipo':'curtida','de':'uBia','nome':'Bia','pid':'v1','cid':'a','at':1},B),True);ok('aviso inventado',E.set('notificacoes/uAna/itens/c_b_uBia',{'tipo':'curtida','de':'uBia','nome':'Bia','pid':'v1','cid':'b','at':1},B),False)
    E.hora(ms('2027-12-31T23:00'));ok('365 leituras em 31/12',E.set('members/uAna',{**M,'leituras':365},A),True);ok('368 leituras em 31/12',E.set('members/uAna',{**M,'leituras':368},A),False)
    print('lista fixa:',n,'conferências,',len(f),'falhas',f);E.fecha();return len(f)
if __name__=='__main__':sys.exit(1 if (fixa() if 'fixa' in sys.argv else main()) else 0)
