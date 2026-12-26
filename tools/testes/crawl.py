"""Toca em tudo: cada botão de cada tela e, depois, cada botão das janelas que se abrem. Recarrega o app antes de cada toque."""
from base import *;import dados,sys,time as T
from regras import regra_de
REG=regra_de()
AUD=open(AQUI+'/auditor.js').read()
ACHA="""(janela)=>{const W=[...document.querySelectorAll('.modal,.sheet,#an,#tour,#il-3d,#blq')].filter(e=>e.classList.contains('on')&&getComputedStyle(e).display!=='none');
 let base;if(janela){let z=-1,t=null;W.forEach((e,i)=>{const q=+getComputedStyle(e).zIndex||0;if(q>=z){z=q;t=e}});base=t}else base=document.querySelector('.view.on');if(!base)return {base:null,L:[]};
 const S='button,a[href],select,summary,textarea,input,[role=button],[tabindex="0"],[data-go]',C={},L=[];window.__L=[];
 for(const e of base.querySelectorAll(S)){const r=e.getBoundingClientRect(),s=getComputedStyle(e);if(!r.width||!r.height||s.visibility==='hidden'||e.disabled||e.closest('[hidden]')||e.matches('.vs')||(e.checkVisibility&&!e.checkVisibility({contentVisibilityAuto:true})))continue;
  const k=e.id?'#'+e.id:e.tagName.toLowerCase()+'.'+String(e.className&&e.className.baseVal===undefined?e.className:'').trim().split(/\\s+/)[0]+'['+Object.keys(e.dataset).sort().join(',')+']'+(Object.keys(e.dataset).length?'':(e.innerText||'').trim().slice(0,12));C[k]=(C[k]||0)+1;
  const n=C[k];e.scrollIntoView({block:'center',inline:'center'});const q=e.getBoundingClientRect(),x=q.left+q.width/2,y=q.top+q.height/2,p=document.elementFromPoint(Math.min(Math.max(x,1),innerWidth-1),Math.min(Math.max(y,1),innerHeight-1));
  const ok=p&&(e===p||e.contains(p)||p.contains(e)&&p.tagName==='LABEL'||p.closest('label')&&p.closest('label').contains(e));
  const i=window.__L.push(e)-1;L.push({i,k,n,t:(e.getAttribute('aria-label')||e.innerText||e.placeholder||e.type||'').trim().replace(/\\s+/g,' ').slice(0,40),tag:e.tagName,tipo:e.type||'',coberto:ok?'':(p?(p.id?'#'+p.id:p.tagName+'.'+String(p.className&&p.className.baseVal===undefined?p.className:p.className&&p.className.baseVal).split(' ')[0]):'nada'),lixo:/del|apag|remov|exclu/i.test(k+e.innerText)})}
 return {base:base.id,L}}"""
TOCA="""i=>{const e=window.__L[i];window.__m=0;window.__w0=[...document.querySelectorAll('.modal.on,.sheet.on')].map(e=>e.id);const ob=window.__ob||(window.__ob=new MutationObserver(m=>{window.__m+=m.length}));ob.observe(document.documentElement,{subtree:true,childList:true,attributes:true,characterData:true});const f=document.activeElement,y=scrollY,ls=JSON.stringify(localStorage);window.__antes=[y,ls,f];
 if(e.tagName==='SELECT'){const o=[...e.options].findIndex((x,j)=>j!==e.selectedIndex&&!x.disabled);if(o>=0){e.selectedIndex=o;e.dispatchEvent(new Event('input',{bubbles:true}));e.dispatchEvent(new Event('change',{bubbles:true}))}}
 else if(e.tagName==='TEXTAREA'||e.tagName==='INPUT'&&/text|search|number|url|tel|email/.test(e.type)){e.focus();const v=e.type==='number'?'12':e.type==='url'?'https://exemplo.com':'Texto de teste';e.value=v;e.dispatchEvent(new Event('input',{bubbles:true}));e.dispatchEvent(new Event('change',{bubbles:true}))}
 else if(e.type==='file')return 'arquivo';
 else{e.focus&&e.focus({preventScroll:true});if(e.click)e.click();else e.dispatchEvent(new MouseEvent('click',{bubbles:true,cancelable:true}))}return ''}"""
DEPOIS="""()=>({m:window.__m,rolou:Math.abs(scrollY-window.__antes[0])>2,gravou:JSON.stringify(localStorage)!==window.__antes[1],w:[...document.querySelectorAll('.modal.on,.sheet.on,#an.on,#tour.on,#il-3d.on')].map(e=>e.id),baixo:(()=>{let z=-1,t=null;const W=[...document.querySelectorAll('.modal.on,.sheet.on')];W.forEach(e=>{const q=+getComputedStyle(e).zIndex||0;if(q>=z){z=q;t=e}});const n=W.filter(e=>!window.__w0.includes(e.id)).map(e=>e.id);return n.length&&!n.includes(t.id)?n[0]+' atrás de '+t.id:''})(),v:(document.querySelector('.view.on')||{}).id,toast:(document.querySelector('#toast.on,.toast.on')||{}).innerText||''})"""
SAIR="""()=>{const W=[...document.querySelectorAll('.modal.on,.sheet.on')];if(!W.length)return null;let z=-1,t=null;W.forEach(e=>{const q=+getComputedStyle(e).zIndex||0;if(q>=z){z=q;t=e}});const X=[...t.querySelectorAll('.x,[id$="-x"],[data-x],[aria-label*="echar"],[aria-label*="oltar"]')].filter(e=>e.getBoundingClientRect().width);const b=[...t.querySelectorAll('button')].filter(e=>e.getBoundingClientRect().width);
 if(!X.length)return {id:t.id,x:'sem X',b:b.map(e=>e.innerText.trim()).slice(0,5)};t.scrollTop=0;const r=X[0].getBoundingClientRect(),p=document.elementFromPoint(r.left+r.width/2,r.top+r.height/2);return {id:t.id,x:p&&(X[0]===p||X[0].contains(p))?'ok':'coberto por '+(p?p.id||p.className:'nada'),pos:[Math.round(r.left),Math.round(r.top)]}}"""
async def main(alvo,quando,quem,saida):
    conta={'adm':ADMIN,'g':GOOGLE,'an':{'uid':'aANON1','isAnonymous':True}}[quem];hoje=quando[:10];R=[];t0=T.time()
    L0={'2026-12-23':75}.get(hoje,max(1,(datetime.date.fromisoformat(hoje)-datetime.date(2027,1,1)).days))
    async with async_playwright() as pw:
        nav=await navegador(pw)
        async def novo(w=390,h=844):
            D=dados.rico(hoje,L0,12)
            if hoje>'2027':D['r27']=True
            if os.environ.get('TR'):D['prof']['tr']=os.environ['TR']  # TR=kja: o app na King James
            a=Aparelho(nav,dados.semente(Banco(REG),hoje),dict(conta),escala=1,w=w,h=h);await a.liga(quando,D,{'cig-acc':json.dumps({'e':'teste@gmail.com','at':1}),'cig-cloud-no':'1','cig-cloud-ask':'1','cig-an-periodo-de-teste-'+hoje:'1','cig-msg-'+hoje:'1','cig-ou-sil':'1','cig-cloud':'1'},espera=6);await a.limpa();return a
        async def vai(a,cam):
            """repete o caminho; devolve o que apareceu depois do último toque"""
            for j,(jan,k,n) in enumerate(cam):
                A=await a.js(ACHA,jan);e=next((x for x in A['L'] if x['k']==k and x['n']==n),None)
                if not e:return None
                ne=len(a.erros);nf=len(a.faltou);q=await a.js(TOCA,e['i']);await a.passa(600);await a.passa(500)
                d=await a.js(DEPOIS);d['erros']=a.erros[ne:];d['faltou']=a.faltou[nf:]
            return d
        async def explora(tela,cam,fundo):
            a=await novo();await a.vai(tela);await a.limpa()
            if cam:
                if await vai(a,cam) is None:await a.c.close();return
            A=await a.js(ACHA,bool(cam));await a.c.close();cont={}
            for e in A['L']:cont[e['k']]=max(cont.get(e['k'],0),e['n'])
            for e in A['L']:
                if e['coberto']:R.append({'tipo':'coberto','tela':tela,'cam':cam,'e':e['k'],'t':e['t'],'por':e['coberto']})
                if e['n'] not in(1,cont[e['k']]) or e['tipo']=='file':continue
                if e['n']>1 and len(cam)>0:continue
                chave=(tela if not cam else A['base'],e['k'],e['n'])
                if chave in visto:continue
                visto.add(chave)
                b=await novo()
                try:
                    await b.vai(tela);await b.limpa();c2=cam+[(bool(cam),e['k'],e['n'])];d=await vai(b,c2)
                    if d is None:R.append({'tipo':'sumiu','tela':tela,'cam':c2});continue
                    jan=d['w'];r={'tipo':'toque','tela':tela,'cam':c2,'t':e['t'],'m':d['m'],'v':d['v'],'w':jan,'gravou':d['gravou'],'rolou':d['rolou'],'erros':d['erros']+['NEGADO '+str(x)[:220] for x in b.banco.negados],'faltou':d['faltou']}
                    if d.get('baixo'):R.append({'tipo':'janela escondida','tela':tela,'cam':c2,'t':e['t'],'por':d['baixo']});print('ESCONDIDA',tela,d['baixo'],e['t'],flush=True)
                    if jan and jan[-1]!=(A['base'] if cam else None):
                        r['sai']=await b.js(SAIR);r['aud']=[x for x in await b.js(AUD,'#'+jan[-1]) if x[0]not in('toque pequeno','letra pequena')]
                    elif d['v']!='v-'+tela:r['aud']=[x for x in await b.js(AUD,'#'+d['v']) if x[0]not in('toque pequeno','letra pequena')]
                    R.append(r)
                    if fundo>0 and jan and (not cam or jan[-1]!=A['base']) and jan[-1] not in abertas:abertas.add(jan[-1]);await b.c.close();b=None;await explora(tela,c2,fundo-1)
                except Exception as x:R.append({'tipo':'falha do teste','tela':tela,'cam':cam,'e':e['k'],'x':str(x)[:200]})
                finally:
                    if b:await b.c.close()
            json.dump(R,open(saida,'w'),ensure_ascii=False);print(tela,len(cam),len(R),int(T.time()-t0),'s',flush=True)
        visto=set();abertas=set()
        for t in alvo.split(','):
            try:await explora(t,[],2)
            except Exception as x:print('FALHOU',t,x,flush=True)
        await nav.close()
asyncio.run(main(*sys.argv[1:5]))
