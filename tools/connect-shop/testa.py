import asyncio,sys,os
from playwright.async_api import async_playwright
F='/home/claude/previa/fotos/';CSS=''.join("@font-face{font-family:Outfit;font-weight:%s;src:url(/_f/%s)}"%(k,k) for k in('400','500','600','700','800'))
async def abre(b,w=390,h=844,hash='',mov='no-preference'):
    c=await b.new_context(viewport={'width':w,'height':h},device_scale_factor=2,is_mobile=w<600,has_touch=True,locale='pt-BR',reduced_motion=mov);p=await c.new_page();p.erros=[];p.on('pageerror',lambda e:p.erros.append(str(e)));p.on('response',lambda r:p.erros.append(r.url) if r.status>=400 else None)
    async def rota(r):
        u=r.request.url
        if '/_f/' in u:return await r.fulfill(path='/tmp/ft/node_modules/@fontsource/outfit/files/outfit-latin-%s-normal.woff2'%u.split('/')[-1],content_type='font/woff2')
        if 'localhost:8150' not in u:return await r.abort()
        if u.split('#')[0].endswith(':8150/'):return await r.fulfill(body=open('/home/claude/previa/site/index.html').read().replace('</head>','<style>'+CSS+'</style></head>'),content_type='text/html; charset=utf-8')
        await r.continue_()
    await p.route('**/*',rota);await p.goto('http://localhost:8150/'+hash);await p.wait_for_timeout(900);return p
LARGO="[...document.querySelectorAll('#app *,#fo *,#ce *')].filter(e=>{const r=e.getBoundingClientRect();if(!r.width||e.closest('.em,.es8,.bj,.qt,.ch,.de,.st,.ar,.tr,.bc,.f,canvas,svg,#ce'))return 0;const m=(innerWidth-Math.min(innerWidth,480))/2;return r.right>innerWidth-m+1||r.left<m-1}).slice(0,5).map(e=>e.tagName+'.'+e.className+' '+e.textContent.slice(0,30))"
