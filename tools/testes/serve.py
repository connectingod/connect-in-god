"""Servidor para os motores sem interceptação (WebKit): entrega o app do repositório, trocando só os endereços do Google por simulações."""
import http.server,json,os,re,sys,urllib.parse,threading
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import base
RAIZ=base.RAIZ;BANCO=base.Banco();DEV={};CFG={}
PRE="""<script>(function(){var C=%s;var R=Date,off=C.agora?C.agora-R.now():0;function D(){var a=[].slice.call(arguments);if(!(this instanceof D))return new R(R.now()+off).toString();return a.length?new (Function.prototype.bind.apply(R,[null].concat(a))):new R(R.now()+off)}D.prototype=R.prototype;D.now=function(){return R.now()+off};D.parse=R.parse;D.UTC=R.UTC;window.Date=D;
if(!sessionStorage.getItem('__t')){sessionStorage.setItem('__t','1');localStorage.clear();for(var k in C.ls||{})localStorage.setItem(k,C.ls[k])}
window.__E=[];addEventListener('error',function(e){__E.push('ERRO '+(e.message||'')+' '+(e.lineno||''))});addEventListener('unhandledrejection',function(e){__E.push('PROMESSA '+(e.reason&&e.reason.message||e.reason))});
var P=function(u,b){return fetch(u,{method:'POST',body:JSON.stringify(b)}).then(function(r){return r.json()})};window.__fbAuth=function(m){return P('/__auth',{d:C.d||'a',m:m})};window.__fbDb=function(k,a){return P('/__db',{d:C.d||'a',k:k,a:JSON.parse(a)})}})()</script>"""
def velho(s,v):
    """imita o que falta em versões antigas do Safari: a função desconhecida invalida a regra, como lá"""
    if v<17.5:s=re.sub(r'light-dark\(','x-light-dark(',s)
    if v<16.2:s=s.replace('color-mix(','x-color-mix(')
    if v<15.4:s=re.sub(r':has\(',':x-has(',s)
    return s
class H(http.server.SimpleHTTPRequestHandler):
    def __init__(s,*a,**k):super().__init__(*a,directory=RAIZ,**k)
    def log_message(s,*a):pass
    def manda(s,b,t='text/html; charset=utf-8'):
        b=b.encode() if isinstance(b,str) else b;s.send_response(200);s.send_header('Content-Type',t);s.send_header('Cache-Control','no-store');s.send_header('Content-Length',str(len(b)));s.end_headers();s.wfile.write(b)
    def do_GET(s):
        p=urllib.parse.urlparse(s.path)
        if p.path.startswith('/__fb/'):
            f=p.path.split('/')[-1];return s.manda({'firebase-app.js':base.FB_APP,'firebase-auth.js':base.FB_AUTH,'firebase-firestore.js':base.FB_FS}[f],'text/javascript')
        if p.path=='/__quadro':
            q=urllib.parse.parse_qs(p.query);return s.manda('<!doctype html><body style="margin:0;background:#777;overflow:hidden"><iframe id=q allow="autoplay" style="border:0;display:block;width:%spx;height:%spx" src="%s"></iframe>'%(q['w'][0],q['h'][0],q['u'][0]))
        if p.path=='/__css':return s.manda(base.CSS,'text/css')
        if p.path in('/','/index.html'):
            q=urllib.parse.parse_qs(p.query);h=open(RAIZ+'/index.html',encoding='utf-8').read().replace('https://www.gstatic.com/firebasejs/','/__fb/')
            h=re.sub(r'https://fonts\.googleapis\.com/[^"\']*','/__css',h)
            if 'velho' in q:h=velho(h,float(q['velho'][0]))
            h=h.replace("const APP_V='","window.__X=__c=>eval(__c);const APP_V='",1)
            return s.manda(h.replace('<head>','<head>'+PRE%json.dumps(CFG).replace('</','<\\/'),1))
        return super().do_GET()
    def do_POST(s):
        d=json.loads(s.rfile.read(int(s.headers['Content-Length'])));p=s.path
        if p=='/__cfg':CFG.clear();CFG.update(d);DEV[d.get('d','a')]=d.get('conta');return s.manda('{}','application/json')
        if p=='/__db':return s.manda(json.dumps(BANCO.fala(DEV.get(d['d']),d['k'],d['a'])),'application/json')
        if p=='/__auth':
            m=d['m'];u=DEV.get(d['d'])
            if m=='anon':u={'uid':'aANON0000000000000000000009','isAnonymous':True}
            elif m in('google','liga'):u=dict(base.GOOGLE)
            elif m=='sai':u=None
            DEV[d['d']]=u;return s.manda(json.dumps(u),'application/json')
if __name__=='__main__':
    http.server.ThreadingHTTPServer(('127.0.0.1',int(sys.argv[1]) if len(sys.argv)>1 else 8140),H).serve_forever()
