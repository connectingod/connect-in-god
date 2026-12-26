"""Uso contínuo: toques reais ao acaso, sem recarregar, como uma pessoa mexendo em tudo. Confere a cada passo se o app continua inteiro.
python3 passeio.py <semente> <toques> [data] [largura x altura] [tema] [g|adm|an]"""
from base import *;import dados,sys,random
from regras import regra_de
ALVOS="""()=>{const cima=[...document.querySelectorAll('.modal.on,.sheet.on,#an.on,#tour.on,#blq.on,#sp.on')].filter(e=>getComputedStyle(e).display!=='none');const V=[];
 for(const e of document.querySelectorAll('button,a[href],select,summary,textarea,input,[role=button],[data-go],label')){const r=e.getBoundingClientRect();if(r.width<4||r.height<4||r.bottom<1||r.top>innerHeight-1||r.right<1||r.left>innerWidth-1||e.disabled)continue;const x=Math.min(Math.max(r.left+r.width/2,2),innerWidth-2),y=Math.min(Math.max(r.top+r.height/2,2),innerHeight-2),p=document.elementFromPoint(x,y);if(!p||!(e===p||e.contains(p)))continue;
 V.push({x,y,tag:e.tagName,tipo:e.type||'',id:e.id||'',t:(e.getAttribute('aria-label')||e.innerText||e.placeholder||'').trim().replace(/\\s+/g,' ').slice(0,30),d:Object.keys(e.dataset).join(),h:e.href||''})}
 return {V,cima:cima.map(e=>e.id),v:(document.querySelector('.view.on')||{}).id}}"""
SAUDE="""()=>{const R=[];const v=document.querySelectorAll('.view.on').length;if(v!==1)R.push('telas abertas: '+v);const W=[...document.querySelectorAll('.modal.on,.sheet.on,#an.on,#tour.on,#sp.on,#blq.on')];
 if(!W.length){const o=getComputedStyle(document.body).overflowY,h=getComputedStyle(document.documentElement).overflowY;if(o==='hidden'||h==='hidden')R.push('página travada, sem janela aberta')}
 if(document.documentElement.scrollWidth>innerWidth+1)R.push('página rola para o lado: '+document.documentElement.scrollWidth);
 const t=document.body.innerText;const m=t.match(/.{0,30}(\\bundefined\\b|\\bNaN\\b|\\[object ).{0,30}/);if(m)R.push('texto estranho: '+m[0]);
 try{const S=JSON.parse(localStorage.getItem('cig-v1'));if(S&&(S.read.some(i=>i<0||i>364||i!==Math.floor(i))||new Set(S.read).size!==S.read.length))R.push('leituras estranhas');if(S&&new Set(S.days).size!==S.days.length)R.push('dias repetidos');if(S)for(const k of['books','sermons','preg','jej','goals','cartas','orc'])if(S[k]&&new Set(S[k].map(x=>x.id)).size!==S[k].length)R.push('códigos repetidos em '+k)}catch(e){R.push('dados ilegíveis '+e)}
 if(document.querySelector('.view.on')&&!document.querySelector('.view.on').innerText.trim())R.push('tela vazia');return R}"""
FORA_=('ac-out','cl-off','ac-in','cl-on','dz','gt-g')
async def main(sem,n,quando='2027-03-10T14:00:00-03:00',tam='390x844',tema='light',quem='g'):
    R=random.Random(int(sem));w,h=map(int,tam.split('x'));hoje=quando[:10];achou=[];ult=[]
    async with async_playwright() as pw:
        nav=await navegador(pw);L=75 if hoje<'2027' else max(1,(datetime.date.fromisoformat(hoje)-datetime.date(2027,1,1)).days-2)
        D=dados.rico(hoje,L,12);D.update({'r27':True} if hoje>'2027' else {});D['prof']['tr']=os.environ.get('TR') or D['prof']['tr'];b=dados.semente(Banco(regra_de()),hoje)
        conta={'g':GOOGLE,'adm':ADMIN,'an':{'uid':'aANON1','isAnonymous':True}}[quem];b.contas[conta['uid']]=dict(conta)
        a=Aparelho(nav,b,dict(conta),w=w,h=h,tema=tema,escala=1);await a.liga(quando,D,{**BASE_LS(hoje),**({'cig-cloud-no':'1'} if quem=='an' else {})},espera=7);await a.limpa();parado=0;visitas=set()
        for i in range(int(n)):
            q=await a.js(ALVOS);V=[z for z in q['V'] if z['id'] not in FORA_ and z['tipo']!='file' and not z['h'].startswith('http')];visitas.add(q['v'])
            for c in q['cima']:visitas.add(c)
            x=R.random();ne=len(a.erros);nn=len(b.negados);passo='?'
            try:
                if x<.12 or not V:
                    dy=R.choice([300,600,900,-500]);passo=f'rola {dy}'
                    await a.js("d=>{const W=[...document.querySelectorAll('.modal.on,.sheet.on')];let e=W.pop();if(e){const r=[e,...e.querySelectorAll('*')].find(z=>z.scrollHeight>z.clientHeight+8&&/auto|scroll/.test(getComputedStyle(z).overflowY));if(r)r.scrollTop+=d}else scrollBy(0,d)}",dy)
                else:
                    X=[z for z in V if q['cima'] and (z['id'].endswith('-x') or 'echar' in z['t'] or 'oltar' in z['t'] or z['t'] in('Cancelar','Agora não','Entendi','Continuar'))]
                    T=[z for z in V if z['d']=='tab' or z['d']=='t' and not q['cima']]
                    z=R.choice(X) if X and x<.3 else R.choice(V);passo=f"{q['cima'][-1:] or q['v']} toca {z['tag']}#{z['id']}[{z['d']}] {z['t']!r}"
                    if z['tag']=='SELECT':
                        await a.js("p=>{const e=document.elementFromPoint(p.x,p.y).closest('select');const o=[...e.options].filter(o=>!o.disabled);e.value=o[p.k%o.length].value;e.dispatchEvent(new Event('input',{bubbles:true}));e.dispatchEvent(new Event('change',{bubbles:true}))}",{'x':z['x'],'y':z['y'],'k':R.randrange(50)})
                    else:
                        await a.p.touchscreen.tap(z['x'],z['y'])
                        if z['tag'] in('INPUT','TEXTAREA') and z['tipo'] not in('checkbox','radio','range','color','date','time','month'):
                            await a.p.keyboard.type(R.choice(['Graça e paz','12','João 3:16','A fé que move','  ','<b>x</b>','2']))
                await a.passa(R.choice([150,400,900,2500]),1)
            except Exception as e:achou.append((i,passo,'TESTE '+str(e)[:160]))
            ult=(ult+[passo])[-6:]
            for e in a.erros[ne:]:achou.append((i,ult[-3:],e[:260]))
            for e in b.negados[nn:]:achou.append((i,ult[-3:],'RECUSADO '+str(e)[:200]))
            for s in await a.js(SAUDE):
                if (s,) not in[(z[2],) for z in achou]:achou.append((i,ult[-3:],s));await a.foto(f'passeio-{sem}-{i}')
            # preso: a mesma janela por muitos passos sem botão de sair
            if q['cima']==[] and x>.97:await a.vai(R.choice(['hoje','plano','conq','jejum','perfil','mais','livros','est','pulpito','busca','grifos','ilus','ler','notas','obj','cartas','rtano','sec','lembrete','cfg','nov','sug','priv','rec','pvl','vsal']+(['adm','admsg','adpo'] if quem=='adm' else [])))
        # no fim: fecha tudo e reabre com os mesmos dados
        S=await a.S();LS=await a.js("Object.fromEntries(Object.entries(localStorage))");t=await a.js("new Date().toISOString()");await a.c.close()
        c=Aparelho(nav,b,a.conta,w=w,h=h,tema=tema,escala=1);await c.liga(t.replace('Z','+00:00'),None,LS,espera=8);S2=await c.S()
        for k in('read','notes','books','sermons','goals','hl','orc','preg','jej'):
            if json.dumps(S.get(k),sort_keys=True)!=json.dumps(S2.get(k),sort_keys=True):achou.append(('reabrir',k,str(S.get(k))[:100]+' virou '+str(S2.get(k))[:100]))
        for e in c.erros:achou.append(('reabrir','',e))
        await nav.close()
    print(f'semente {sem} {quando[:10]} {tam} {tema} {quem}: {n} toques, {len(visitas)} telas e janelas, {len(achou)} achados',flush=True)
    for x in achou[:12]:print('   ',x,flush=True)
if __name__=='__main__':asyncio.run(main(*sys.argv[1:]))
