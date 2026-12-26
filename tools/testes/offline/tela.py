import asyncio,sys,json,datetime as D,subprocess,time,urllib.request
from playwright.async_api import async_playwright
import os
AQ=os.path.dirname(os.path.abspath(__file__));R=os.path.abspath(AQ+'/../../..');U='http://localhost:8200/connect-in-god/'
AGORA=D.datetime(2027,3,17,8,10,tzinfo=D.timezone(D.timedelta(hours=-3)))
d0=D.date(2027,1,1);dias=[(d0+D.timedelta(i)).isoformat() for i in range(75)];ms=lambda a,m,d,h=9,mi=0:int(D.datetime(a,m,d,h,mi,tzinfo=D.timezone(D.timedelta(hours=-3))).timestamp()*1000)
B=json.load(open(R+'/books/19.json'));J=json.load(open(R+'/books/43.json'));PF=json.load(open(R+'/books/50.json'));GN=json.load(open(R+'/books/1.json'));JS=json.load(open(R+'/books/6.json'));RT=json.load(open(R+'/books/8.json'));EX=json.load(open(R+'/books/2.json'))
hl=lambda b,bk,c,n,k,dd:{f'{b}-{c}-{n}':{'c':k,'t':bk[c-1][n-1].replace('[','').replace(']',''),'at':ms(2027,*dd)}}
S={'read':list(range(75)),'days':dias,'best':75,'r27':True,'ini27':0,'notes':{'0':'Deus criou tudo com ordem e propósito. Começar o ano por aqui me lembrou que Ele também tem um plano para mim.','8':'José não guardou mágoa dos irmãos.','23':'O tabernáculo mostra que Deus quer estar perto.','40':'Bênção sacerdotal: orar essas palavras pela minha família.','62':'Esforça-te e tem bom ânimo. Guardar esta semana.','72':'Rute escolheu ficar. Fidelidade nas coisas pequenas.','74':'Ana orou em silêncio, e Deus ouviu.'},
'books':[{'id':'b1','t':'O Peregrino','a':'John Bunyan','p':240,'m':0,'s':'Lido','fim':'2027-01-22','cor':'#7a2f2a','ct':'#f3dca4','lb':'n'},{'id':'b2','t':'Confissões','a':'Agostinho','p':320,'m':0,'s':'Lido','fim':'2027-02-02','cor':'#22365a','ct':'#f3efe8','lb':'f'},{'id':'b3','t':'A Imitação de Cristo','a':'Tomás de Kempis','p':200,'m':1,'s':'Lido','fim':'2027-02-19','cor':'#3f6b4f','ct':'#ffffff','lb':'m'},{'id':'b4','t':'Em Seus Passos','a':'Charles Sheldon','p':260,'m':1,'s':'Lido','fim':'2027-02-28','cor':'#c8765b','ct':'#ffffff','lb':'l'},{'id':'b5','t':'Graça Abundante','a':'John Bunyan','p':180,'m':2,'s':'Lido','fim':'2027-03-10','cor':'#d8b25c','ct':'#3b1e12','lb':'f'},{'id':'b6','t':'Ortodoxia','a':'G. K. Chesterton','p':250,'m':2,'s':'Lendo'},{'id':'b7','t':'Pensamentos','a':'Blaise Pascal','p':300,'m':3,'s':'A ler'}],
'sermons':[{'id':'s1','t':'O bom pastor','b':'Salmos 23','n':'Começar perguntando quem cuida de nós.','tp':['O pastor conhece as ovelhas','O pastor guia no vale','O pastor prepara a mesa'],'tc':['b','g','o'],'cor':'b','up':ms(2027,3,1)},{'id':'s2','t':'Esforça-te','b':'Josué 1:9','n':'','tp':['A ordem','A promessa'],'tc':['p','k'],'cor':'p','up':ms(2027,3,12)}],
'preg':[{'id':'p1','ser':'s1','msg':'O bom pastor','txt':'Salmos 23','data':'2027-02-13','igreja':'Igreja do Centro','culto':'Culto de jovens','pub':'40','ac':'','s':1980,'link':'','fo':''}],
'jej':[{'id':'j1','ini':ms(2027,1,8,6),'fim':ms(2027,1,8,18),'tipo':'Parcial','mot':'Começo do ano'},{'id':'j2','ini':ms(2027,2,12,6),'fim':ms(2027,2,12,15),'tipo':'Parcial','mot':'Família'}],
'live':None,'goals':[{'id':'g1','t':'Ler a Bíblia inteira','st':'','cat':'esp','pz':12},{'id':'g2','t':'Ler 12 livros','st':'','cat':'est','pz':12},{'id':'g3','t':'Servir no ministério infantil','st':'y','at':'2027-02-20','cat':'min','pz':3},{'id':'g4','t':'Culto em família toda semana','st':'','cat':'fam','pz':6}],
'cartas':[{'id':'c1','escrita':'2027-01-05','abre':'2027-02-05','txt':'Querida Maria, comece devagar e não desista.','lida':1},{'id':'c2','escrita':'2027-02-06','abre':'2027-03-06','txt':'Você já leu mais do que imaginava.','lida':1},{'id':'c3','escrita':'2027-03-07','abre':'2027-04-07','txt':'x','lida':0}],
'pv':[],'orc':[{'id':'o1','t':'Senhor, cuida da minha família.','d':'2027-02-01','at':1,'up':1,'rd':'2027-03-01','rt':'Deus respondeu com paz em casa.'},{'id':'o2','t':'Direção para os estudos.','d':'2027-03-10','at':2,'up':2,'rd':'','rt':''}],
'est':{'m':'marinho','p':'gelo','a':'nenhum','d':['janela','planta','biblia','luminaria','arca','globo'],'ok':1,'vi':[]},
'prof':{'name':'Maria','full':'Maria Exemplo Silva','photo':'','user':'maria.exemplo','genero':'F','nasc':'2000-05-10','pers':'ester','capa':'sol','persW':'Teve coragem na hora certa.','bat':'2018-06-10','fs':18,'som':True,'life':{'b':18,'c':23,'n':1,'t':B[22][0],'tr':'blivre'}},'cal':1,'hl':{}}
for x in[hl(18,B,23,1,'y',(3,2)),hl(18,B,23,4,'b',(3,2)),hl(0,GN,1,1,'g',(1,1)),hl(0,GN,1,3,'y',(1,1)),hl(1,EX,14,14,'o',(1,20)),hl(5,JS,1,9,'k',(3,1)),hl(7,RT,1,16,'p',(3,14))]:S['hl'].update(x)
async def app(b,when=AGORA,seed=S,tema='light',**k):
    c=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=2,is_mobile=True,has_touch=True,locale='pt-BR',timezone_id='America/Sao_Paulo',ignore_https_errors=True,color_scheme=tema,**k)
    g=await c.new_page();g.on('pageerror',lambda e:print('ERRO',str(e)[:200]))
    src=open(R+'/index.html',encoding='utf-8').read();assert src.count('\nboot();\n')==1;src=src.replace('\nboot();\n','\nwindow.__x=c=>eval(c);boot();\n')
    async def rt(r):
        if r.request.resource_type=='document' and r.request.url.split('?')[0]==U:await r.fulfill(body=src,content_type='text/html; charset=utf-8')
        else:await r.continue_()
    await g.route('**/connect-in-god/**',rt)
    await g.clock.install(time=when)
    await g.add_init_script("if(!localStorage.getItem('cig-v1')){localStorage.setItem('cig-v1',%s);localStorage.setItem('cig-acc','{\"e\":\"pessoa@exemplo.com\",\"at\":1}');for(const k of ['cig-cloud','cig-cons','cig-tour','cig-tour27','cig-dono-x','cig-testb-x','cig-ou-sil','cig-lv-x','cig-msg-2027-03-17'])localStorage.setItem(k,'1')}"%json.dumps(json.dumps(seed)))
    await g.goto(U);await g.wait_for_timeout(1200);await g.mouse.click(190,300);await g.wait_for_timeout(9000);await g.evaluate("document.querySelectorAll('link[rel=stylesheet]').forEach(l=>l.media='all')");await g.wait_for_timeout(700);await g.evaluate("Promise.all(['400 16px Outfit','500 16px Outfit','600 16px Outfit','700 16px Outfit','800 16px Outfit','400 16px Literata','600 16px Literata','italic 400 16px Literata'].map(f=>document.fonts.load(f)))");await limpa(g);return g
async def limpa(g):
    await g.evaluate("document.querySelectorAll('.modal.on').forEach(m=>m.classList.remove('on'));document.getElementById('intro').hidden=true;document.body.style.overflow='';document.getElementById('toast').classList.remove('on')")
async def x(g,c):return await g.evaluate("c=>{const r=window.__x(c);return r&&r.then?null:(typeof r==='object'?null:r)}",c)
async def foto(g,n,w=700):
    os.makedirs('/tmp/t',exist_ok=True)
    await g.wait_for_timeout(w);await g.evaluate("document.getElementById('toast').classList.remove('on')");await g.wait_for_timeout(250);await g.screenshot(path=f'/tmp/t/{n}.png')
def srv():
    p=subprocess.Popen([sys.executable,AQ+'/srv.py',R,'stub'])
    for _ in range(50):
        try:urllib.request.urlopen('http://localhost:8200/_set?atraso=0');return p
        except Exception:time.sleep(.1)
ARGS=['--disable-features=LocalNetworkAccessChecks,LocalNetworkAccessChecksWebSockets','--ignore-certificate-errors','--no-proxy-server','--use-angle=swiftshader','--enable-unsafe-swiftshader','--host-resolver-rules=MAP www.gstatic.com 127.0.0.1:8443,MAP fonts.googleapis.com 127.0.0.1:8443,MAP fonts.gstatic.com 127.0.0.1:8443']
