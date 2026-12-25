"""O app com o SDK de verdade do Firebase, sem internet, para quem já está conectado: abre, funciona e não mostra erro."""
import asyncio,json,sys
from playwright.async_api import async_playwright
import dados
D=__import__('os').environ.get('FIREBASE','/tmp/fb/x/package/');K='AIzaSyAr4qfb-Owmao72N8SqOMleUtSluBtsHOM';PORTA='8131';NOVO='novo' in sys.argv
async def main():
    async with async_playwright() as pw:
        b=await pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);c=await b.new_context(viewport={'width':390,'height':844},locale='pt-BR',timezone_id='America/Sao_Paulo');err=[];ped=[]
        async def rota(r):
            u=r.request.url
            if 'gstatic.com/firebasejs/10.12.2/' in u:return await r.fulfill(path=D+u.rsplit('/',1)[1].split('?')[0],content_type='text/javascript',headers={'Access-Control-Allow-Origin':'*'})
            if u.startswith('http://127.0.0.1'):return await r.continue_()
            ped.append(u[:90]);return await r.abort()
        await c.route('**/*',rota);p=await c.new_page()
        # conta guardada pelo Firebase no celular, como fica depois de entrar com o Google
        await p.goto(f'http://127.0.0.1:{PORTA}/version.json')
        user={'uid':'uTESTE0000000000000000000001','email':'teste@gmail.com','emailVerified':True,'displayName':'Teste Silva','isAnonymous':False,'providerData':[{'providerId':'google.com','uid':'1','displayName':'Teste Silva','email':'teste@gmail.com','phoneNumber':None,'photoURL':None}],'stsTokenManager':{'refreshToken':'r','accessToken':'a.b.c','expirationTime':4102444800000},'createdAt':'1','lastLoginAt':'1','apiKey':K,'appName':'[DEFAULT]'}
        await p.evaluate("""([k,u])=>new Promise((ok,no)=>{const r=indexedDB.open('firebaseLocalStorageDb',1);r.onupgradeneeded=()=>r.result.createObjectStore('firebaseLocalStorage',{keyPath:'fbase_key'});r.onerror=no;r.onsuccess=()=>{const t=r.result.transaction('firebaseLocalStorage','readwrite');t.objectStore('firebaseLocalStorage').put({fbase_key:k,value:u});t.oncomplete=()=>{r.result.close();ok()}}})""",[f'firebase:authUser:{K}:[DEFAULT]',user])
        S=dados.rico('2026-12-25',77,14)
        if NOVO:await p.evaluate("()=>new Promise(z=>{const r=indexedDB.deleteDatabase('firebaseLocalStorageDb');r.onsuccess=r.onerror=r.onblocked=z})")
        else:await p.evaluate("([s,l])=>{localStorage.setItem('cig-v1',s);for(const k in l)localStorage.setItem(k,l[k])}",[json.dumps(S),{'cig-acc':'1','cig-cloud':'1','cig-cloud-ask':'1','cig-tour27':'1','cig-cal':'1','cig-tour':'1','cig-v-tour':'1'}])
        p.on('pageerror',lambda e:err.append('erro: '+str(e)[:240]));p.on('console',lambda m:err.append(m.type+': '+m.text[:160]) if m.type=='error' and 'ERR_FAILED' not in m.text else None)
        await p.goto(f'http://127.0.0.1:{PORTA}/index.html')
        for i in range(8):
            await p.wait_for_timeout(2500);x=await p.evaluate("""()=>({gate:!document.getElementById('gate').hidden,intro:!document.getElementById('intro').hidden,janela:[...document.querySelectorAll('.modal.on,.sheet.on,#tour.on,#an.on')].map(e=>e.id+':'+e.innerText.slice(0,60).replace(/\\n/g,' ')),tela:document.querySelector('.view.on,[id^=v-]:not([hidden])')?.id,uid:window.FBX&&FBX.auth.currentUser&&FBX.auth.currentUser.uid,toast:document.getElementById('toast').classList.contains('on')?document.getElementById('toast').textContent:''})""");print(round((i+1)*2.5,1),x)
        if NOVO:
            for q in('gt-new','gt-ck','gt-go'):await p.evaluate("i=>document.getElementById(i).click()",q);await p.wait_for_timeout(1800)
            await p.wait_for_timeout(6000);print('entrada:',await p.evaluate("[...document.querySelectorAll('.gt-s')].filter(e=>!e.hidden).map(e=>e.id+' '+(document.getElementById('gt-msg').hidden?'':document.getElementById('gt-msg').textContent)+' '+document.getElementById('gt-gl').textContent).join()"))
        await p.screenshot(path='/tmp/t/real2.png');print('erros',list(dict.fromkeys(err))[:8]);print('pedidos',len(ped),sorted(set(x.split('?')[0] for x in ped))[:8]);await b.close()
asyncio.run(main())
