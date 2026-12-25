"""SDK de verdade do Firebase (pacote npm 10.12.2) sem acesso ao servidor: quanto demora e como falha cada chamada."""
import asyncio,time
from playwright.async_api import async_playwright
D=__import__('os').environ.get('FIREBASE','/tmp/fb/x/package/')
async def main():
    async with async_playwright() as pw:
        b=await pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);c=await b.new_context();p=await c.new_page();err=[]
        p.on('pageerror',lambda e:err.append(str(e)[:200]));p.on('console',lambda m:err.append(m.type+': '+m.text[:200]) if m.type in('error','warning') else None)
        async def rota(r):
            u=r.request.url
            if 'gstatic.com/firebasejs/10.12.2/' in u:return await r.fulfill(path=D+u.rsplit('/',1)[1].split('?')[0],content_type='text/javascript',headers={'Access-Control-Allow-Origin':'*'})
            if u.startswith('http://127.0.0.1'):return await r.continue_()
            return await r.abort()
        await c.route('**/*',rota);await p.goto('http://127.0.0.1:8131/index.html');await p.wait_for_function('window.FBX',timeout=30000)
        print('FBX',await p.evaluate("Object.keys(FBX).filter(k=>FBX[k]===undefined)"),'faltando')
        r=await p.evaluate("""async()=>{const F=FBX,t0=()=>performance.now(),o={},med=async(n,f)=>{const a=t0();let v;try{v=await Promise.race([f().then(x=>'ok '+(x&&x.docs?x.docs.length+' docs':typeof x)),new Promise(z=>setTimeout(()=>z('PARADO aos 14 s'),14000))])}catch(e){v='erro '+(e.code||e.message)}o[n]=v+' em '+Math.round(t0()-a)+' ms'};
          const col=F.collection(F.fs,'palavras','x','curtidas');
          await Promise.all([med('getDocsFromServer',()=>F.getDocs(col)),med('count',()=>F.count(col)),med('getDoc',()=>F.getDoc(F.doc(F.fs,'members','a'))),med('query >',()=>F.getDocs(F.query(col,F.where('at','>',5)))),med('setDoc',()=>F.setDoc(F.doc(F.fs,'members','a'),{x:1})),med('id novo',async()=>{const d=F.doc(F.collection(F.fs,'feedback'));if(!/^[A-Za-z0-9]{20}$/.test(d.id))throw new Error('id '+d.id);return d})]);return o}""")
        for k,v in r.items():print('  ',k,'→',v)
        print('avisos',list(dict.fromkeys(err))[:6]);await b.close()
asyncio.run(main())
