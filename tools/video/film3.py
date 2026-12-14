import json,datetime,os,shutil,math
from playwright.sync_api import sync_playwright
OUT='/tmp/vid/f3';FPS=30;PRE=0.5
exec(open('/tmp/vid/state.py').read())
FONTCSS=open('/tmp/vid/fontcss.css').read()
AUD_END=84.84;END=PRE+AUD_END+1.6
ez=lambda t:t*t*(3-2*t)
eo=lambda t:1-(1-t)**3
def main():
  with sync_playwright() as p:
    b=p.chromium.launch();ctx=b.new_context(viewport={'width':1080,'height':1920},device_scale_factor=1)
    ctx.route('**/fonts.googleapis.com/**',lambda r:r.fulfill(status=200,content_type='text/css',body=FONTCSS))
    ctx.route('**/www.gstatic.com/**',lambda r:r.abort())
    ctx.add_init_script(init)
    pg=ctx.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.clock.install(time=T0)
    pg.goto('http://localhost:8766/w3.html');pg.wait_for_timeout(3500)
    F=[f for f in pg.frames if '8765' in f.url][0]
    F.evaluate("""()=>{document.querySelectorAll('.modal.on,.an.on,.tour.on').forEach(m=>m.classList.remove('on'));
      const st=document.createElement('style');st.textContent='.tapdot{position:fixed;z-index:99999;width:56px;height:56px;margin:-28px 0 0 -28px;border-radius:50%;background:rgba(255,200,58,.55);border:4px solid #fff;pointer-events:none;box-shadow:0 0 0 0 rgba(255,200,58,.5)}*{transition:none!important;animation-duration:0s!important}';document.head.appendChild(st)}""")
    shutil.rmtree(OUT,ignore_errors=True);os.makedirs(OUT)
    G={'f':0}
    def shot_():
        pg.evaluate("()=>{if(window.scrollY)window.scrollTo(0,0);const s=document.getElementById('scr');if(s.scrollTop)s.scrollTop=0}")
        pth=f"{OUT}/{G['f']:05d}.jpg";pg.screenshot(path=pth,type='jpeg',quality=90);G['f']+=1;return pth
    def cam(z,oy,ox=50):pg.evaluate("([z,oy,ox])=>{const f=document.getElementById('app');const Fx=741*ox/100,Fy=1368*oy/100;f.style.transformOrigin='0 0';f.style.transform='translate('+(Fx*(1-z))+'px,'+(Fy*(1-z))+'px) scale('+(1.9*z)+')'}",[z,oy,ox])
    def cap(small,h1):pg.evaluate("([s,h])=>{document.getElementById('cs').textContent=s;document.getElementById('ch').innerText=h}",[small,h1])
    def flash(v):pg.evaluate("v=>document.getElementById('fl').style.opacity=v",v)
    W="document.scrollingElement"
    def tab(v):closeall();F.evaluate(f"document.querySelector('#tabs button[data-v={v}]').click()");pg.wait_for_timeout(250)
    def jclick(sel):F.evaluate("s=>{const e=document.querySelector(s);if(e)e.click()}",sel);pg.wait_for_timeout(120)
    def closeall():F.evaluate("()=>{const s=document.getElementById('sheet');if(s&&s.classList.contains('on')){const x=document.getElementById('sh-x');x&&x.click()}document.querySelectorAll('.modal.on').forEach(m=>m.classList.remove('on'))}")
    def go(k):F.evaluate(f"document.querySelector('[data-go={k}]').click()");pg.wait_for_timeout(250)
    def full(html):pg.evaluate("h=>{document.body.classList.add('full');document.getElementById('full').innerHTML=h}",html);pg.wait_for_timeout(150)
    def app():pg.evaluate("document.body.classList.remove('full')")
    def to(sel,block='center'):
        F.evaluate("([s,b])=>{const e=document.querySelector(s);if(!e)return;const r=e.getBoundingClientRect(),se=document.scrollingElement;se.scrollTop=se.scrollTop+r.top-(b==='start'?70:(innerHeight/2-r.height/2))}",[sel,block])
        pg.evaluate("()=>{window.scrollTo(0,0);document.getElementById('scr').scrollTop=0;document.getElementById('phone').scrollTop=0}");pg.wait_for_timeout(80)
    def top():F.evaluate(f"{W}.scrollTop=0")
    def tap(sel,k):
        # k in 0..1 progress of tap anim
        F.evaluate("""([sel,k])=>{let d=document.getElementById('__tap');const e=document.querySelector(sel);if(!e){if(d)d.remove();return}
          const r=e.getBoundingClientRect();if(!d){d=document.createElement('div');d.id='__tap';d.className='tapdot';document.body.appendChild(d)}
          d.style.left=(r.left+r.width/2)+'px';d.style.top=(r.top+r.height/2)+'px';const s=0.6+0.8*k;d.style.transform='scale('+s+')';d.style.opacity=k<.7?1:(1-k)/.3}""",[sel,k])
    def untap():F.evaluate("()=>{const d=document.getElementById('__tap');if(d)d.remove()}")
    def scr(el,v):F.evaluate(f"(()=>{{const e={el};e.scrollTop={v}}})()")
    def gets(el):return F.evaluate(f"(()=>{{const e={el};return e.scrollTop}})()")
    def shot(a0,a1,z=(1,1),oy=(50,50),act=None,punch=True,fl=False):
        n=round((PRE+a1)*FPS)-G['f'] if a1 is not None else 1
        for i in range(n):
            t=i/max(1,n-1);e=ez(t)
            zz=z[0]+(z[1]-z[0])*e;yy=oy[0]+(oy[1]-oy[0])*e
            if punch and i<7:zz*=1+0.03*(1-eo(i/7))
            cam(zz,yy)
            if fl:flash(max(0,0.7*(1-i/5)) if i<6 else 0)
            if act:act(i,n,t)
            shot_()
        flash(0)
    def scroll_act(el,dist,t0=0,t1=1):
        st={}
        def f(i,n,t):
            if 's' not in st:st['s']=gets(el)
            u=min(1,max(0,(t-t0)/(t1-t0)));scr(el,st['s']+dist*ez(u))
        return f
    # ---- INTRO 0 -> 3.61
    full('<img id="lg" src="logo.png"><div id="nm"><div class="n">Connect in God</div><div class="y">2027</div></div><p id="tx">A Bíblia inteira<br>em um ano</p>')
    def intro(i,n,t):
        pg.evaluate("t=>{const e=x=>1-Math.pow(1-Math.min(1,Math.max(0,x)),3);const s=(id,a)=>{const el=document.getElementById(id);const k=e(a);el.style.transform='scale('+(0.6+0.4*k)+') translateY('+(40*(1-k))+'px)';el.style.opacity=k};s('lg',t*4);s('nm',t*4-0.5);s('tx',t*4-1.2)}",t)
    shot(0,3.61,act=intro,punch=False)
    app();tab('hoje');top()
    # encontro diario
    cap('SEU ENCONTRO DIÁRIO','Um encontro diário\ncom Deus')
    shot(3.61,6.95,z=(1.0,1.06),oy=(30,25),fl=True)
    # 15 min: reader
    jclick('#h-open');pg.wait_for_timeout(700);cap('15 MINUTOS POR DIA','A Bíblia completa\ndentro do app')
    shot(6.95,9.4,z=(1.0,1.05),oy=(40,45),act=scroll_act("document.getElementById('sheet')",500))
    jclick('#sh-x');pg.wait_for_timeout(300)
    # fim do ano: plano fast scroll
    tab('plano');top();cap('365 DIAS','De Gênesis\na Apocalipse')
    shot(9.4,12.96,z=(1.0,1.0),act=scroll_act(W,2600,0.05,1))
    # tela hoje
    tab('hoje');top();cap('TELA HOJE','A leitura do dia')
    shot(12.96,16.14,z=(1.0,1.08),oy=(25,22))
    # toque ler agora -> marcar
    cap('TELA HOJE','Leia e marque\ncomo lido')
    st={}
    def lerag(i,n,t):
        if t<0.3:tap('#h-open',t/0.3)
        elif 'o' not in st:
            untap();jclick('#h-open');pg.wait_for_timeout(500);st['o']=1;st['s']=0
        else:
            u=(t-0.3)/0.7
            scr("document.getElementById('sheet')",int(3000*ez(min(1,u*1.25))))
            if u>0.75:tap('#sh-done',min(1,(u-0.75)/0.25))
    shot(16.14,20.15,z=(1.0,1.0),oy=(40,40),act=lerag)
    untap();jclick('#sh-x');pg.wait_for_timeout(300)
    # cada passo conta: level card
    to('#lvl');cap('CADA PASSO CONTA','Ganhe XP\na cada passo')
    shot(20.15,21.74,z=(1.0,1.1),oy=(45,45),fl=True)
    # XP breakdown in conquistas
    tab('conq');top();to('#c-lvl','start')
    shot(21.74,25.93,z=(1.05,1.08),oy=(20,30),act=scroll_act(W,260,0.2,0.9))
    # levels modal
    tab('hoje');top();to('#lvl');F.evaluate("document.querySelector('#lvl [data-lvls]').click()");pg.wait_for_timeout(300);cap('NÍVEIS','De Semeador a\nColuna da fé')
    shot(25.93,30.15,z=(1.0,1.06),oy=(30,60),act=scroll_act("document.querySelector('#lvs .mbox')",600,0.3,0.95))
    F.evaluate("document.getElementById('lvs').classList.remove('on')")
    # conquistas selos
    tab('conq');top();to('#c-at','start');cap('CONQUISTAS','Selos dos livros\nda Bíblia')
    shot(30.15,34.49,z=(1.0,1.12),oy=(20,25),fl=True)
    # medalhas
    top();to('#c-badges','start');cap('CONQUISTAS','Medalhas de\nsequência')
    shot(34.49,38.39,z=(1.0,1.06),oy=(30,30),act=scroll_act(W,500,0.1,0.8))
    # constancia: streak
    tab('hoje');top();to('.card.streak');cap('CONSTÂNCIA','Não é sobre pontos.\nÉ sobre constância.')
    shot(38.39,43.2,z=(1.0,1.15),oy=(50,48),fl=True)
    # plano mostra
    tab('plano');top();cap('CONSTÂNCIA','Veja onde você\ntem sido fiel')
    shot(43.2,49.39,z=(1.0,1.04),oy=(25,25),act=scroll_act(W,600,0.1,0.9))
    # ficou para tras
    top();cap('FICOU PARA TRÁS?','Coloque em dia e\nsiga em frente')
    shot(49.39,53.85,z=(1.0,1.1),oy=(15,20))
    # jejum
    tab('jejum');top();cap('JEJUM','Registre seus jejuns')
    shot(53.85,55.53,z=(1.0,1.08),oy=(25,22),fl=True)
    # anotacoes typing
    tab('hoje');top();jclick('#h-open');pg.wait_for_timeout(500);F.evaluate("()=>{const sh=document.getElementById('sheet'),n=document.querySelector('#sheet .notes');sh.scrollTop=sh.scrollTop+n.getBoundingClientRect().top-120;document.getElementById('sh-note').value=''}");pg.evaluate("()=>window.scrollTo(0,0)");cap('ANOTAÇÕES','O que Deus\nfalou com você')
    txt='Deus é fiel em cada detalhe da minha vida.'
    def typ(i,n,t):F.evaluate("([v])=>{const e=document.getElementById('sh-note');e.value=v}",[txt[:int(len(txt)*min(1,t*1.15))]])
    shot(55.53,57.53,z=(1.1,1.15),oy=(25,28),act=typ)
    F.evaluate("document.getElementById('sh-note').value=''");jclick('#sh-x');pg.wait_for_timeout(300)
    # objetivos
    tab('mais');go('obj');top();cap('OBJETIVOS','Seus alvos\npara 2027')
    shot(57.53,59.9,z=(1.0,1.08),oy=(25,25))
    # versiculo de vida picker
    tab('mais');go('perfil');top();to('#pf-life');F.evaluate("document.querySelector('[data-lp]').click()");pg.wait_for_timeout(300);cap('VERSÍCULO DE VIDA','Escolha o seu\nversículo de vida')
    shot(59.9,62.39,z=(1.0,1.15),oy=(30,30),act=scroll_act("document.getElementById('lp-g')",500,0.2,1))
    F.evaluate("document.getElementById('lp').classList.remove('on')")
    # backup
    to('#cl-card');cap('BACKUP AUTOMÁTICO','Seu progresso\nguardado o ano todo')
    shot(62.39,67.45,z=(1.0,1.12),oy=(45,48),fl=True)
    # tela inicial
    full('<img id="a1" src="logo.png"><p id="a2">Coloque o app na<br>tela inicial do celular</p><div id="a3" class="u">connectingod.github.io/connect-in-god</div><div id="a4" class="eb">COMECE EM 1º DE JANEIRO</div>')
    def pop(ids,step=0.15):
        def f(i,n,t):pg.evaluate("([t,ids,st])=>{ids.forEach((id,k)=>{const x=Math.min(1,Math.max(0,(t-k*st)/0.25));const e=1-Math.pow(1-x,3);const el=document.getElementById(id);el.style.opacity=e;el.style.transform='translateY('+(50*(1-e))+'px) scale('+(0.85+0.15*e)+')'})}",[t,ids,step])
        return f
    shot(67.45,73.93,act=pop(['a1','a2','a3','a4']),punch=False,fl=True)
    full('<div id="b1" class="v">“Buscai ao Senhor e à sua força; buscai a presença dele continuamente.”</div><div id="b2" class="r">Salmos 105:4</div><div style="height:40px"></div><img id="b3" src="logo.png" style="width:180px;height:180px;border-radius:44px"><div id="b4"><div class="n" style="font-size:64px">Connect in God</div><div class="y" style="font-size:44px">2027</div></div>')
    shot(73.93,END-PRE,act=pop(['b1','b2','b3','b4'],0.1),punch=False)
    print('frames',G['f'],'end',END,'errs',errs);b.close()
main()
