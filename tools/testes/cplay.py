"""Ajudas para testar o Connect Play (jogos/connect-play.html), usadas por play.py, jogos.py, linha.py e jornada.py."""
async def area(p,abre=True):
    """abre a área pelo cartão do menu e devolve a página dela"""
    if abre:await p.evaluate("__x(\"show('mais')\")");await p.evaluate("document.getElementById('cpl-b').scrollIntoView({block:'center'})");await p.tap('#cpl-b')
    for _ in range(80):
        f=next((f for f in p.frames if 'connect-play' in f.url),None)
        if f and await p.evaluate("document.getElementById('pl-sh').classList.contains('ok')"):return f
        await p.wait_for_timeout(100)
aberta=lambda p:p.evaluate("document.getElementById('pl-sh').classList.contains('on')")
async def parte(p,f,k):await f.tap(f'#ab [data-aba={k}]');await p.wait_for_timeout(250)
async def entra(p,f,jogo):
    """toca no cartão de um jogo ou da trajetória"""
    await f.evaluate("k=>document.querySelector(`[data-jogo=\"${k}\"]`).scrollIntoView({block:'center'})",jogo);await f.tap(f'[data-jogo="{jogo}"]')
Y=lambda f,c:f.evaluate("c=>window.__y(c)",c)
def espia(k,t):
    """deixa o teste ler as variáveis da página (window.__y)"""
    return t.replace('/* ---------- conversa com o app ---------- */','window.__y=c=>eval(c);',1) if 'connect-play' in k else t
LARG="""()=>{const o=[];document.querySelectorAll('#app *,#ab *,#fo.on *,#ce:not([hidden]) *').forEach(e=>{const r=e.getBoundingClientRect();if(r.width&&r.height&&(r.right>innerWidth+1||r.left<-1)&&!e.closest('.ch,.de,.em,.es8,.bj,.qt,.ar,.a,.mv,.ad,.nv img,canvas,.bc')&&!(e.className+'').match(/^(ch|de|em|es8|bj|ar|pz)\\b/))o.push(e.tagName+'.'+(e.className.baseVal??e.className)+' '+Math.round(r.left)+' '+Math.round(r.right))});return o.slice(0,6)}"""
CORTE="""()=>{const o=[];document.querySelectorAll('#app button,#ab button,#ab .tx,#app p,#app h1,#app h2,#app h3,#app small,#app b,#fo.on button,#fo.on p,#fo.on h2').forEach(e=>{const r=e.getBoundingClientRect();if(r.width&&r.height&&getComputedStyle(e).display!=='inline'&&e.scrollWidth>e.clientWidth+1&&e.clientWidth&&!e.closest('.ch,.de,.qt,.ad,.tr')&&!e.matches('.tr,.jg,.it,.q,.pt,.ln'))o.push((e.className||e.tagName)+' '+e.innerText.slice(0,30)+' '+e.scrollWidth+'>'+e.clientWidth)});return o.slice(0,6)}"""
def tema(k):
    """personagens de um tema, como estão em CP_T no index.html: os testes acompanham os personagens novos"""
    import re,os
    t=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','index.html'),encoding='utf-8').read();return re.findall(r"'(\w+)'",re.search(r"^(?:const CP_T=\{| )"+k+r":\{n:'[^']+',L:\[([^\]]*)\]",t,re.M).group(1))
