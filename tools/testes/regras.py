"""Avaliador das regras do Firestore (o subconjunto da linguagem usado em tools/firestore.rules), para o banco de mentira recusar o mesmo que o de verdade."""
import re,datetime,os
TOK=re.compile(r"\s*(?:(//[^\n]*)|(\d+(?:\.\d+)?)|('(?:[^'\\]|\\.)*'|\"(?:[^\"\\]|\\.)*\")|(\|\||&&|==|!=|<=|>=|\$\(|[A-Za-z_]\w*|[{}()\[\].,:;<>!+\-*/%=]))")
class Err(Exception):pass
class TS:
    def __init__(s,ms):s.ms=ms
class Dur:
    def __init__(s,ms):s.ms=ms
class Conj(set):pass
class Regras:
    def __init__(s,txt):
        s.t=[];i=0
        while i<len(txt):
            m=TOK.match(txt,i)
            if not m:
                if txt[i:].strip()=='':break
                raise SyntaxError(txt[i:i+60])
            i=m.end()
            if m.group(1) is None:s.t.append(('n',m.group(2)) if m.group(2) else ('s',m.group(3)) if m.group(3) else ('o',m.group(4)))
        s.i=0;s.M=[];s.arq()
    def v(s,k=0):return s.t[s.i+k][1] if s.i+k<len(s.t) else None
    def c(s,x=None):
        a=s.v()
        if x is not None and a!=x:raise SyntaxError(f'esperava {x}, veio {a} em {[z[1] for z in s.t[s.i-6:s.i+4]]}')
        s.i+=1;return a
    def arq(s):
        s.c('rules_version');s.c('=');s.i+=1;s.c(';');s.c('service');
        while s.v()!='{':s.i+=1
        s.c('{');s.corpo([],{})
    def corpo(s,cam,fun):
        fun=dict(fun)
        while s.v()!='}':
            if s.v()=='match':
                s.c();p=[]
                while s.v()=='/':
                    s.c('/')
                    if s.v()=='{':
                        s.c();n=s.c();r=False
                        if s.v()=='=':
                            while s.v()!='}':s.i+=1
                            r=True
                        s.c('}');p.append(('*' if r else '?',n))
                    else:p.append(('=',s.c()))
                s.c('{');s.corpo(cam+p,fun);
            elif s.v()=='function':
                s.c();n=s.c();s.c('(');a=[]
                while s.v()!=')':
                    a.append(s.c())
                    if s.v()==',':s.c()
                s.c(')');s.c('{');s.c('return');e=s.ou();s.c(';');s.c('}');fun[n]=(a,e)
            else:
                s.c('allow');ops=[s.c()]
                while s.v()==',':s.c();ops.append(s.c())
                e=('lit',True)
                if s.v()==':':s.c();s.c('if');e=s.ou()
                s.c(';');s.M.append((cam,ops,e,fun))
        s.c('}')
    def ou(s):
        a=[s.e()]
        while s.v()=='||':s.c();a.append(s.e())
        return a[0] if len(a)==1 else ('ou',a)
    def e(s):
        a=[s.ig()]
        while s.v()=='&&':s.c();a.append(s.ig())
        return a[0] if len(a)==1 else ('e',a)
    def ig(s):
        a=s.cmp()
        while s.v() in('==','!='):o=s.c();a=(o,a,s.cmp())
        return a
    def cmp(s):
        a=s.som()
        while s.v() in('<','<=','>','>=','in','is'):
            o=s.c();a=(o,a,s.c() if o=='is' else s.som())
        return a
    def som(s):
        a=s.mul()
        while s.v() in('+','-'):o=s.c();a=(o,a,s.mul())
        return a
    def mul(s):
        a=s.un()
        while s.v() in('*','/','%'):o=s.c();a=(o,a,s.un())
        return a
    def un(s):
        if s.v()=='!':s.c();return ('nao',s.un())
        if s.v()=='-':s.c();return ('neg',s.un())
        a=s.pri()
        while s.v() in('.','(','['):
            o=s.c()
            if o=='.':a=('p',a,s.c())
            elif o=='(':a=('f',a,s.args(')'))
            else:a=('i',a,s.args(']')[0])
        return a
    def args(s,f):
        L=[]
        while s.v()!=f:
            L.append(s.ou())
            if s.v()==',':s.c()
        s.c(f);return L
    def pri(s):
        k,x=s.t[s.i]
        if k=='n':s.c();return ('lit',float(x) if '.' in x else int(x))
        if k=='s':s.c();return ('lit',re.sub(r'\\(.)',r'\1',x[1:-1]))
        if x=='(':s.c();a=s.ou();s.c(')');return a
        if x=='[':s.c();return ('l',s.args(']'))
        if x=='{':s.c();s.c('}');return ('lit',{})
        if x=='/':
            seg=[]
            while s.v()=='/':
                s.c()
                if s.v()=='$(':s.c();seg.append(s.ou());s.c(')')
                else:seg.append(('lit',s.c()))
            return ('cam',seg)
        s.c();return ('lit',{'true':True,'false':False,'null':None}[x]) if x in('true','false','null') else ('id',x)
    # ---------- avaliação ----------
    def pode(s,op,path,auth,novo,velho,ler,agora):
        """op: get, list, create, update, delete"""
        P=['databases','(default)','documents']+path.split('/')
        s.ler=ler;s.motivos=[]
        for cam,ops,e,fun in s.M:
            V={};k=0;ok=True
            for j,(t,n) in enumerate(cam):
                if t=='*':V[n]='/'.join(P[k:]);k=len(P);break
                if k>=len(P) or t=='=' and P[k]!=n:ok=False;break
                if t=='?':V[n]=P[k]
                k+=1
            if not ok or k!=len(P):continue
            if not(op in ops or op in('get','list') and 'read' in ops or op in('create','update','delete') and 'write' in ops):continue
            V['request']={'auth':auth,'time':TS(agora),'resource':None if novo is None else {'data':novo}};V['resource']=None if velho is None else {'data':velho}
            try:
                if s.ev(e,V,fun) is True:return True
                s.motivos.append('falso')
            except Err as x:s.motivos.append(str(x))
        return False
    def ev(s,n,V,F):
        k=n[0];r=lambda x:s.ev(x,V,F)
        if k=='lit':return n[1]
        if k=='l':return [r(x) for x in n[1]]
        if k=='cam':return '/'+'/'.join(str(r(x)) for x in n[1])
        if k in('ou','e'):
            er=None
            for x in n[1]:
                try:v=r(x)
                except Err as q:er=q;continue
                if not isinstance(v,bool):er=Err('não é bool');continue
                if v==(k=='ou'):return v
            if er:raise er
            return k=='e'
        if k=='nao':return not r(n[1])
        if k=='neg':return -r(n[1])
        if k=='id':
            if n[1] in V:return V[n[1]]
            if n[1] in('timestamp','duration'):return n[1]
            raise Err('nome '+n[1])
        if k in('==','!='):a,b=r(n[1]),r(n[2]);q=type(a)==type(b) and a==b if isinstance(a,bool) or isinstance(b,bool) else a==b;return q==(k=='==')
        if k=='in':a,b=r(n[1]),r(n[2]);return a in b
        if k=='is':
            a=r(n[1]);t=n[2];B=isinstance(a,bool)
            return {'string':isinstance(a,str),'int':isinstance(a,int) and not B,'float':isinstance(a,float),'number':isinstance(a,(int,float)) and not B,'bool':B,'map':isinstance(a,dict),'list':isinstance(a,list),'timestamp':isinstance(a,TS)}[t]
        if k in('<','<=','>','>=','+','-','*','/','%'):
            a,b=r(n[1]),r(n[2])
            if isinstance(a,TS):
                if k=='+' and isinstance(b,Dur):return TS(a.ms+b.ms)
                a=a.ms;b=b.ms
            if type(a) not in(int,float,str) or type(b) not in(int,float,str) or isinstance(a,str)!=isinstance(b,str):raise Err('tipos '+k)
            if k=='/':return a//b if isinstance(a,int) and isinstance(b,int) else a/b
            return {'<':lambda:a<b,'<=':lambda:a<=b,'>':lambda:a>b,'>=':lambda:a>=b,'+':lambda:a+b,'-':lambda:a-b,'*':lambda:a*b,'%':lambda:a%b}[k]()
        if k=='p':
            a=r(n[1])
            if isinstance(a,dict) and n[2] in a:return a[n[2]]
            raise Err('sem campo '+n[2])
        if k=='i':
            a=r(n[1]);b=r(n[2])
            try:return a[b]
            except Exception:raise Err('índice')
        if k=='f':
            f=n[1];A=n[2]
            if f[0]=='id':
                if f[1] in('exists','get'):
                    p=r(A[0]).split('/documents/',1)[1];d=s.ler(p)
                    if f[1]=='exists':return d is not None
                    if d is None:raise Err('get de documento que não existe')
                    return {'data':d}
                if f[1] not in F:raise Err('função '+f[1])
                a,e=F[f[1]];return s.ev(e,{**{q:V[q] for q in V if q in('request','resource','database','uid','pid','cid','id','h','nid','lid')},**dict(zip(a,[r(x) for x in A]))},F)
            o=r(f[1]);m=f[2];x=[r(q) for q in A]
            if o=='timestamp':return TS(int(datetime.datetime(x[0],x[1],x[2],tzinfo=datetime.timezone.utc).timestamp()*1000))
            if o=='duration':return Dur(x[0]*{'h':36e5,'m':6e4,'s':1e3,'d':864e5}[x[1]])
            if m=='toMillis':return o.ms
            if m=='size':return len(o.encode('utf-16-le'))//2 if isinstance(o,str) else len(o)  # como no simulador do Google e no JavaScript: emoji vale 2
            if m=='keys':return Conj(o)
            if m=='get':return o.get(x[0],x[1])
            if m=='matches':return re.fullmatch(x[0],o,re.S) is not None
            if m=='hasOnly':return set(o)<=set(x[0])
            if m=='hasAll':return set(o)>=set(x[0])
            if m=='hasAny':return bool(set(o)&set(x[0]))
            if m=='diff':return ('dif',o,x[0])
            if m=='affectedKeys':a,b=o[1],o[2];return Conj(q for q in set(a)|set(b) if q not in a or q not in b or a[q]!=b[q] or type(a[q])!=type(b[q]))
            raise Err('método '+m)
        raise Err(k)
def regra_de(arq=os.environ.get('REGRAS',os.path.join(os.path.dirname(os.path.abspath(__file__)),'../firestore.rules'))):
    R=Regras(open(arq,encoding='utf-8').read())
    def f(u,op,p,novo,velho,banco):
        auth=None if not u else {'uid':u['uid'],'token':{'email':u.get('email'),'email_verified':bool(u.get('email')),'firebase':{'sign_in_provider':'anonymous' if u.get('isAnonymous') else 'google.com'}}}
        if auth and not u.get('email'):del auth['token']['email']
        if op=='list':
            w=(novo or {}).get('where') or [];pseudo={x['f']:x['v'] for x in w if x.get('op')=='=='};ok=R.pode('list',p+'/x',auth,None,pseudo,banco.d.get,banco.agora())
        else:ok=R.pode(op,p,auth,novo,velho,banco.d.get,banco.agora())
        if not ok:banco.negados.append((u and u['uid'],op,p,R.motivos[-1:],novo if op in('create','update') else None))
        return ok
    f.R=R;return f
if __name__=='__main__':
    R=regra_de().R;print('blocos',len(R.M));[print('/'.join(n if t=='=' else '{'+n+'}' for t,n in c[3:]),o) for c,o,_,_ in R.M]
