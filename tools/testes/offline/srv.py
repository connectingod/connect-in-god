import http.server,ssl,sys,os,threading,time,json,socketserver,re
RAIZ=sys.argv[1];FB=sys.argv[2] if len(sys.argv)>2 else 'stub'
P={'atraso':0,'subst':{},'quebra':False};LOG=[]
class H(http.server.SimpleHTTPRequestHandler):
    protocol_version='HTTP/1.1'
    def log_message(s,*a):pass
    def end_headers(s):
        s.send_header('Cache-Control','max-age=0' if not s.path.startswith('/_') else 'no-store');super().end_headers()
    def translate_path(s,p):return RAIZ+'/'+p.split('?')[0].split('#')[0].replace('/connect-in-god/','',1).lstrip('/')
    def do_GET(s):
        if s.path.startswith('/_set'):
            import urllib.parse as u
            q=dict(u.parse_qsl(u.urlparse(s.path).query));P['atraso']=float(q.get('atraso',P['atraso']));P['v']=q.get('v',P.get('v',''));P['erro']=q.get('erro','');P['semfb']=q.get('semfb','')
            b=json.dumps(LOG).encode();LOG.clear();s.send_response(200);s.send_header('Content-Length',str(len(b)));s.end_headers();s.wfile.write(b);return
        LOG.append(s.path)
        pg=s.path.split('?')[0] in('/connect-in-god/','/connect-in-god/index.html')
        if pg:time.sleep(P['atraso'])
        if P.get('erro') and pg:s.send_response(503);s.send_header('Content-Length','2');s.end_headers();s.wfile.write(b'no');return
        if P.get('v') and (pg or 'version.json' in s.path):
            b=open(RAIZ+('/index.html' if pg else '/version.json'),encoding='utf-8').read()
            b=re.sub(r"const APP_V='[^']*'",f"const APP_V='{P['v']}'",b) if pg else '{"v":"%s"}'%P['v'];b=b.encode()
            s.send_response(200);s.send_header('Content-Type','text/html; charset=utf-8' if pg else 'application/json');s.send_header('Content-Length',str(len(b)));s.end_headers();s.wfile.write(b);return
        if pg and os.environ.get('GANCHO'):  # os testes que olham por dentro do app também com o sw.js ligado
            b=open(RAIZ+'/index.html',encoding='utf-8').read();assert b.count('\nboot();\n')==1;b=b.replace('\nboot();\n','\nwindow.__x=c=>eval(c);boot();\n').encode()
            s.send_response(200);s.send_header('Content-Type','text/html; charset=utf-8');s.send_header('Content-Length',str(len(b)));s.end_headers();s.wfile.write(b);return
        super().do_GET()
AQ=os.path.dirname(os.path.abspath(__file__))
FN=os.environ.get('FONTES','/tmp/offline')+'/node_modules/@fontsource/'
class G(http.server.BaseHTTPRequestHandler):
    protocol_version='HTTP/1.1'
    def log_message(s,*a):pass
    def do_GET(s):
        LOG.append('FORA '+s.headers['Host']+s.path);h=s.headers['Host'];b=None
        if P.get('semfb') and 'www.gstatic' in h:s.close_connection=True;s.connection.close();return
        if 'fonts.googleapis' in h:
            css=''
            for w in(400,500,600,700,800):css+="/* latin-ext */\n@font-face{font-family:'Outfit';font-weight:%d;src:url(https://fonts.gstatic.com/s/outfit/ext-%d.woff2) format('woff2');unicode-range:U+0100-02BA}\n/* latin */\n@font-face{font-family:'Outfit';font-weight:%d;src:url(https://fonts.gstatic.com/s/outfit/outfit-latin-%d-normal.woff2) format('woff2')}\n"%(w,w,w,w)
            for w,i in((400,'normal'),(600,'normal'),(400,'italic')):css+="/* latin */\n@font-face{font-family:'Literata';font-style:%s;font-weight:%d;src:url(https://fonts.gstatic.com/s/literata/literata-latin-%d-%s.woff2) format('woff2')}\n"%(i,w,w,i)
            b=css.encode();t='text/css'
        elif 'fonts.gstatic' in h:
            f=s.path.split('/')[-1];p=FN+f.split('-')[0]+'/files/'+f
            if os.path.exists(p):b=open(p,'rb').read();t='font/woff2'
        elif 'www.gstatic' in h:b=open(AQ+'/'+FB+'/'+s.path.split('/')[-1],'rb').read();t='text/javascript'
        s.send_response(200 if b else 404);b=b or b'';s.send_header('Access-Control-Allow-Origin','*');s.send_header('Content-Type',t if b else 'text/plain');s.send_header('Content-Length',str(len(b)));s.end_headers();s.wfile.write(b)
class S(socketserver.ThreadingMixIn,http.server.HTTPServer):daemon_threads=True;allow_reuse_address=True
g=S(('127.0.0.1',8443),G);cx=ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER);cx.load_cert_chain('/tmp/offline/c.pem','/tmp/offline/k.pem');g.socket=cx.wrap_socket(g.socket,server_side=True,do_handshake_on_connect=False)
threading.Thread(target=g.serve_forever,daemon=True).start();S(('127.0.0.1',8200),H).serve_forever()
