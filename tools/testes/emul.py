"""Simulador oficial do Firestore (Google), ligado aos nossos testes (26/12/2026). Precisa do Java 25 (apt-get install openjdk-25-jre-headless faketime) e do arquivo
baixado por `npx firebase setup:emulators:firestore` (o ambiente tem de liberar storage.googleapis.com). Com o faketime, o relógio do simulador anda junto com o do
teste, porque as regras usam request.time. Tudo roda nesta máquina: nada é enviado ao Firebase de verdade."""
import os,glob,json,base64,subprocess,time,urllib.request,urllib.error,atexit,socket,re
from urllib.parse import quote
AQUI=os.path.dirname(os.path.abspath(__file__));PROJ='connect-in-god';DONO='dono@exemplo.com'
def _java():
    for j in sorted(glob.glob('/usr/lib/jvm/*/bin/java'),reverse=True):
        if '25' in j:return j
    return 'java'
def enc(v):
    if v is None:return {'nullValue':None}
    if isinstance(v,bool):return {'booleanValue':v}
    if isinstance(v,int):return {'integerValue':str(v)}
    if isinstance(v,float):return {'integerValue':str(int(v))} if v.is_integer() else {'doubleValue':v}
    if isinstance(v,str):return {'stringValue':v}
    if isinstance(v,(list,tuple)):return {'arrayValue':{'values':[enc(x) for x in v]}}
    return {'mapValue':{'fields':{k:enc(x) for k,x in v.items()}}}
def dec(v):
    (k,x),=v.items()
    return {'nullValue':lambda:None,'booleanValue':lambda:x,'integerValue':lambda:int(x),'doubleValue':lambda:x,'stringValue':lambda:x,'timestampValue':lambda:x,
        'arrayValue':lambda:[dec(q) for q in x.get('values',[])],'mapValue':lambda:{q:dec(y) for q,y in x.get('fields',{}).items()}}[k]()
def cracha(u):
    """a sessão da pessoa, como o Firebase mandaria (sem assinatura: só o simulador aceita)"""
    if not u:return None
    if u=='dono':return 'owner'
    b=lambda o:base64.urlsafe_b64encode(json.dumps(o).encode()).decode().rstrip('=');t=int(time.time());anon=bool(u.get('isAnonymous'))
    p={'iss':'https://securetoken.google.com/'+PROJ,'aud':PROJ,'auth_time':t,'user_id':u['uid'],'sub':u['uid'],'iat':t,'exp':t+3600,'firebase':{'identities':{},'sign_in_provider':'anonymous' if anon else 'google.com'}}
    if u.get('email'):p['email']=u['email'];p['email_verified']=u.get('verificado',True)
    return b({'alg':'none','typ':'JWT'})+'.'+b(p)+'.'
def regras_txt(arq=None,generico=True):
    """as regras publicadas; com generico, o endereço do administrador é trocado por um de teste"""
    s=open(arq or os.environ.get('REGRAS',AQUI+'/../firestore.rules'),encoding='utf8').read()
    return re.sub(r'(token\.email == ")[^"]+(")',r'\g<1>'+DONO+r'\g<2>',s) if generico else s
class Emul:
    def __init__(s,porta=None,generico=True,relogio=False,log='/tmp/emul.txt'):
        # relogio: usa o faketime (uns 0,5 s por pedido, 20 vezes mais lento); sem ele, hora() desloca o request.time dentro das regras
        s.relogio=relogio;s.txt=regras_txt(None,generico);s._off=0
        s.porta=porta or s._livre();s.rc='/tmp/emul-hora-%d'%s.porta;open(s.rc,'w').write('+0\n');arq='/tmp/emul-%d.rules'%s.porta;open(arq,'w',encoding='utf8').write(s.txt)
        jar=sorted(glob.glob(os.path.expanduser('~/.cache/firebase/emulators/cloud-firestore-emulator-*.jar')))
        if not jar:raise SystemExit('Falta o simulador: npx firebase setup:emulators:firestore')
        fk=glob.glob('/usr/lib/*/faketime/libfaketime.so.1');env={k:v for k,v in os.environ.items() if k!='JAVA_TOOL_OPTIONS'}
        if fk and relogio:env.update(LD_PRELOAD=fk[0],FAKETIME_TIMESTAMP_FILE=s.rc,FAKETIME_CACHE_DURATION='1',DONT_FAKE_MONOTONIC='1',FAKETIME_DONT_FAKE_MONOTONIC='1')
        s.p=subprocess.Popen([_java(),'-Xmx700m','-jar',jar[-1],'--host','127.0.0.1','--port',str(s.porta),'--rules',arq],stdout=open(log,'w'),stderr=subprocess.STDOUT,env=env);atexit.register(s.fecha)
        for _ in range(160):
            time.sleep(.25)
            try:urllib.request.urlopen(f'http://127.0.0.1:{s.porta}/',timeout=1);return
            except urllib.error.HTTPError:return
            except Exception:
                if s.p.poll() is not None:raise SystemExit(open(log).read()[-1500:])
        raise SystemExit('o simulador não abriu')
    def _livre(s):
        k=socket.socket();k.bind(('127.0.0.1',0));p=k.getsockname()[1];k.close();return p
    def fecha(s):
        try:s.p.terminate();s.p.wait(5)
        except Exception:pass
    def hora(s,ms):
        """acerta o relógio do simulador (ms) ou devolve ao de verdade (None)"""
        off=0 if ms is None else ms/1000-time.time()
        if s.relogio:
            t='%+.3f'%off
            if getattr(s,'_h',None)!=t:open(s.rc,'w').write(t+'\n');s._h=t;time.sleep(1.6)  # o faketime relê a hora a cada segundo
        elif abs(off-s._off)>20:s._off=off;c,j=s.poe_regras(s.txt.replace('request.time',"(request.time + duration.value(%d, 's'))"%off));assert c==200,j
    def pede(s,m,cam,corpo=None,u=None):
        h={'Content-Type':'application/json'};c=cracha(u)
        if c:h['Authorization']='Bearer '+c
        r=urllib.request.Request(f'http://127.0.0.1:{s.porta}{cam}',method=m,headers=h,data=None if corpo is None else json.dumps(corpo).encode())
        try:
            with urllib.request.urlopen(r,timeout=30) as x:t=x.read();return x.status,json.loads(t) if t.strip() else {}
        except urllib.error.HTTPError as e:
            t=e.read()
            try:j=json.loads(t);j=j[0] if isinstance(j,list) else j
            except Exception:j={'texto':t[:300].decode('utf8','replace')}
            return e.code,j
    BASE=f'/v1/projects/{PROJ}/databases/(default)/documents';NOME=f'projects/{PROJ}/databases/(default)/documents'
    def get(s,p,u):
        c,j=s.pede('GET',s.BASE+'/'+quote(p),u=u);return c,{k:dec(v) for k,v in j.get('fields',{}).items()} if c==200 else None if c==404 else j
    def set(s,p,d,u,campos=None):
        w={'update':{'name':s.NOME+'/'+p,'fields':{k:enc(v) for k,v in d.items()}}}
        if campos is not None:w['updateMask']={'fieldPaths':['`%s`'%k for k in campos]}
        return s.pede('POST',s.BASE+':commit',{'writes':[w]},u)
    def apaga(s,p,u):return s.pede('POST',s.BASE+':commit',{'writes':[{'delete':s.NOME+'/'+p}]},u)
    def _q(s,p,W):
        OP={'==':'EQUAL','>':'GREATER_THAN','<':'LESS_THAN'};q={'from':[{'collectionId':p.split('/')[-1]}]};f=[{'fieldFilter':{'field':{'fieldPath':w['f']},'op':OP[w['op']],'value':enc(w['v'])}} for w in W if 'f' in w]
        if f:q['where']=f[0] if len(f)==1 else {'compositeFilter':{'op':'AND','filters':f}}
        o=[{'field':{'fieldPath':w['or']},'direction':'DESCENDING' if w['d']=='desc' else 'ASCENDING'} for w in W if 'or' in w]
        if o:q['orderBy']=o
        for w in W:
            if 'lim' in w:q['limit']=w['lim']
        return s.BASE+('/'+quote(p.rsplit('/',1)[0]) if '/' in p else ''),q
    def lista(s,p,W,u):
        b,q=s._q(p,W);c,j=s.pede('POST',b+':runQuery',{'structuredQuery':q},u)
        return c,[[x['document']['name'].split('/')[-1],{k:dec(v) for k,v in x['document'].get('fields',{}).items()}] for x in j if 'document' in x] if c==200 else j
    def conta(s,p,W,u):
        b,q=s._q(p,W);c,j=s.pede('POST',b+':runAggregationQuery',{'structuredAggregationQuery':{'structuredQuery':q,'aggregations':[{'alias':'n','count':{}}]}},u)
        return c,int(j[0]['result']['aggregateFields']['n']['integerValue']) if c==200 else j
    def limpa(s):return s.pede('DELETE',f'/emulator/v1/projects/{PROJ}/databases/(default)/documents',u='dono')
    def poe_regras(s,txt):return s.pede('PUT',f'/emulator/v1/projects/{PROJ}:securityRules',{'rules':{'files':[{'name':'firestore.rules','content':txt}]}},'dono')
    def cobertura(s):return s.pede('GET',f'/emulator/v1/projects/{PROJ}:ruleCoverage',u='dono')[1]
