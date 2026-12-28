# grupo.py: avatares de exemplo e quadros das comemorações, com fundo transparente
import asyncio,sys,json,base64,io,os
from playwright.async_api import async_playwright
from PIL import Image
OUT='/home/claude/previa/site/img/';TMP='/home/claude/previa/ren/av/';os.makedirs(TMP,exist_ok=True)
G={
'eu':dict(sx=0,pele='#c98f62',cab='c_degrade',cabc='#17110f',cima='cm_connect' if 0 else 'cm_cruz',sobre='co_vermelha',baixo='jn_azul',pe='tn_branco'),
'maria':dict(sx=1,pele='#efbe98',cab='c_ondulado',cabc='#4f311f',cima='cm_amarela',int='vs_floral',pe='al_floral',bri='bi_perola'),
'lucas':dict(sx=0,pele='#8a5736',cab='c_black',cabc='#17110f',cima='po_marinho',baixo='sj_caqui',pe='tn_preto',ocu='rd_grau'),
'bia':dict(sx=1,pele='#6a4128',cab='c_boxbraids',cabc='#17110f',cima='lg_leao',baixo='sk_azul',pe='cr_colorido',chap='fx_laranja'),
'pedro':dict(sx=0,pele='#f7d3b6',cab='c_cachos',cabc='#8c3d1c',cima='bt_ondas',baixo='be_caqui',pe='pa_preta',bar='b_curta'),
'ana':dict(sx=1,pele='#c98f62',cab='c_rabo',cabc='#2c1b14',cima='cm_branca',baixo='jd_jeans' if 0 else 'sr_floral',pe='sl_azul',sobre='jq_clara'),
'joao':dict(sx=0,pele='#ab7449',cab='c_raspado',cabc='#17110f',cima='rg_basquete',baixo='se_preto',pe='cr_laranja'),
'rute':dict(sx=1,pele='#e0a57a',cab='c_coque',cabc='#2c1b14',int='vl_azul',pe='sa_couro',cima='cm_branca',baixo='jn_azul'),
'davi':dict(sx=0,pele='#4b2d1e',cab='c_dreads',cabc='#17110f',cima='mo_cruz' if 0 else 'cm_leao',sobre='ab_flanela',baixo='jn_preto',pe='al_vermelho'),
'sarah':dict(sx=1,pele='#f7d3b6',cab='c_chanel',cabc='#e2bd78',cima='so_listra',baixo='cs_marinho',pe='mc_caramelo',ocu='gt_vermelho'),
}
V=[.42,.10,5.35,[0,.84,0],24]
async def m(q):
    async with async_playwright() as pw:
        b=await pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--use-angle=swiftshader','--enable-unsafe-swiftshader']);p=await b.new_page(viewport={'width':500,'height':700});p.on('pageerror',lambda e:print('ERRO',str(e)[:900]))
        await p.goto('http://localhost:8140/web/prova.html');await p.wait_for_function('window.ok',timeout=120000)
        f=lambda w,h,v:p.evaluate("([w,h,v])=>{P.luz(v[0]*.6);return P.foto(w,h,v,1).toDataURL()}",[w,h,v])
        def im(u):return Image.open(io.BytesIO(base64.b64decode(u.split(',')[1])))
        for n in(G if q=='todos' else [x for x in q.split(',') if x in G]):
            await p.evaluate("l=>veste(l)",G[n]);im(await f(520,820,V)).save(TMP+n+'.png');im(await f(300,300,[.30,.04,1.62,[0,1.42,0],24])).save(TMP+n+'-r.png');print(n)
        if q in('todos','anim'):
            await p.evaluate("l=>veste(l)",G['eu'])
            await p.evaluate("""()=>{const S=Math.sin,PI=Math.PI,E=A.entre,ss=A.ss;window.AN={
             pulo:(u)=>A.pulo(b,u,0),
             alegria:(u)=>A.festa(b,u*2,.1+.78*u*1),
             palmas:(u)=>{const q=A.parada(b,0),k=Math.abs(S(u*PI*4)),h=Math.abs(S(u*PI*2)),x=.10+.34*k,br={b:[.30+.16*k,-.62,.62],a:[-.62+.50*k,.42,.66],n:[-1,0,.1],om:.06};const M=b.M.T;return {...q,livre:true,pos:[0,-.012*k,0],peito:[-.04,0,.05*S(u*PI*2)],cabeca:[-.05,0,.10*S(u*PI*2)],quadril:[0,.10*S(u*PI*2),0],D:{...q.D,...br},E:{...q.E,...br}}},
             danca:(u)=>{const q=A.parada(b,0),h=Math.abs(S(u*PI*4)),M=b.M.T,s=S(u*PI*2),pe=d=>[M[0]+.02,M[1]+d,M[2]];return {...q,livre:true,pos:[0,h*.12-(1-h)*.05,0],quadril:[0,0,.10*s],peito:[-.08,0,-.10*s],cabeca:[-.12,0,.12*s],D:{...q.D,b:[.86,.42,.1],a:[.30,.94,.1],n:[0,.1,1],om:.14,p:pe(h*.14),q:[h*.5,0,0]},E:{...q.E,b:[.95,-.05,.25],a:[.55,.62,.55],n:[0,.1,1],om:.06,p:pe(h*.05),q:[h*.3,0,0]}}},
             louvor:(u)=>{const q=A.parada(b,0),k=ss(0,.22,u)*ss(1,.80,u),w=S(u*PI*4)*.10,br=s=>({b:[.62+w*s,.74,.22],a:[.22+w*s,.96,.14],n:[0,.35,1],om:.14});return E(q,{...q,peito:[-.10,0,.04*S(u*PI*4)],cabeca:[-.34,0,.05*S(u*PI*4)],D:{...q.D,...br(1)},E:{...q.E,...br(-1)}},k)},
             reverencia:(u)=>{const q=A.parada(b,0),k=ss(0,.35,u)*ss(1,.70,u);return E(q,{...q,pos:[0,-.02,-.05],quadril:[.42,0,0],barriga:[.26,0,0],peito:[.20,0,0],cabeca:[.16,0,0],D:{...q.D,b:[.30,-.70,.55],a:[-.75,-.10,.55],n:[0,0,-1],om:.03},E:{...q.E,b:[.62,-.60,-.40],a:[.30,-.70,-.55],n:[-1,0,0]}},k)},
             aceno:(u)=>A.acena(b,u*2,u)}}""")
            N=14
            for a in('pulo','alegria','palmas','danca','louvor','reverencia','aceno'):
                o=Image.new('RGBA',(N*300,430))
                for i in range(N):
                    await p.evaluate("([a,u])=>{b.g.rotation.y=a==='danca'?u*Math.PI*2:0;b.pose(AN[a](u),0)}",[a,i/N]);o.paste(im(await f(300,430,[.42,.10,6.0,[0,.93,0],24])),(i*300,0))
                o.save(TMP+'a-'+a+'.png');print(a)
        await b.close()
asyncio.run(m(sys.argv[1]))
