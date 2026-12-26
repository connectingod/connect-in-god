"""Acessibilidade (26/12/2026): passa o axe-core (npm i axe-core; caminho em AXE) em todas as telas e janelas e confere o foco do teclado: ao abrir uma janela o foco entra nela,
não sai para a tela de trás e volta ao botão que a abriu. AXE=/pasta/node_modules/axe-core/axe.min.js python3 leitor.py [dark]"""
from base import *;import dados,sys,os,collections
from regras import regra_de
AXE=open(os.environ.get('AXE','/tmp/r/pt/node_modules/axe-core/axe.min.js'),encoding='utf8').read()
RODA="""async s=>{const r=await axe.run(s?document.querySelector(s):document,{resultTypes:['violations'],rules:{region:{enabled:false},'landmark-one-main':{enabled:false},'page-has-heading-one':{enabled:false}}});return r.violations.map(v=>[v.id,v.impact,v.help,v.nodes.length,v.nodes.slice(0,4).map(n=>n.target.join(' ')+' :: '+n.html.slice(0,150)+' :: '+((n.any[0]||n.all[0]||n.none[0]||{}).message||'').slice(0,140))])}"""
VS=['hoje','plano','conq','jejum','perfil','mais','livros','est','pulpito','busca','grifos','ilus','ler','notas','obj','cartas','rtano','sec','lembrete','cfg','nov','sug','priv','pvl','rec','vsal']
JS=[('leitura','openDay(4)','#sheet'),('carta','ctEscreve()','#ct-sh'),('arrumar','eaAbre()','#ea-sh'),('personalizar','epAbre()','#ep-sh'),('pregação',"pnAbre(null,'novo')",'#pn-sh'),('níveis','lvlsOpen()','#lvs'),('passo a passo','boasVindas()','#tour'),('oração',"document.querySelector('#h-po button,#h-po').click()",'#po-sh'),('editar perfil','peAbre(2)','#pe-sh'),('personagens','pgAbre()','#pg-sh'),('caderno',"orAbre('n')",'#or-sh'),('porta','spAbre()','#sp'),('ilustração',"openIl('arca-noe')",'#il-sh'),('objetivo','ogAbre()','#og'),('sermão',"openSer('s1')",'#ser'),('versículo',"(()=>{openDay(4)})()",'#sheet'),('comentários',"(()=>{pvTroca(PALAVRAS[0].id);PVS.ok=true;pvcAbre();pvSoLoad(PALAVRAS[0].id,true)})()",'#pvc-sh'),('confirmação',"modal('cf_apagar','Título','Texto','Sim',()=>{},'Não')",'#modal')]
async def main():
    async with async_playwright() as pw:
        nav=await navegador(pw);b=dados.semente(Banco(regra_de()),'2026-12-26');b.contas[GOOGLE['uid']]=dict(GOOGLE);a=Aparelho(nav,b,dict(GOOGLE));await a.liga('2026-12-26T16:00:00-03:00',dados.rico('2026-12-26',75,12),{**BASE_LS('2026-12-26'),**({'cig-tema':'dark'} if 'dark' in sys.argv else {})},espera=11);await a.limpa()
        await a.p.evaluate(AXE);await a.x("PALAVRAS.push({id:'palavra-2026-12-14',src:'videos/x.mp4',poster:'',titulo:'T',sub:'Sub',de:'2026-12-14T00:00:00-03:00',ate:'2027-01-08T00:00:00-03:00',oficial:true})")
        T=collections.OrderedDict()
        def junta(n,R):
            for i,imp,h,q,ex in R:
                e=T.setdefault(i,[imp,h,0,[],[]]);e[2]+=q;e[3].append(n);e[4]+=[x for x in ex if x not in e[4]]
        for v in VS:
            try:await a.x("show('%s')"%v)
            except Exception as e:print('sem tela',v,str(e)[:60]);continue
            await a.passa(700);await a.limpa();junta(v,await a.js(RODA,None))
        F=[]
        for n,x,s in JS:
            await a.x("show('hoje')");await a.limpa();await a.passa(200);await a.js("document.querySelector('#h-go,#nv').focus()")
            try:await a.x(x)
            except Exception as e:print('não abriu',n,str(e)[:90]);continue
            await a.passa(1200,2)
            if n=='versículo':await a.js("document.querySelector('#sh-text .vs').click()");await a.passa(500);s='#vsm'
            if not await a.js("s=>{const e=document.querySelector(s);return !!e&&e.offsetHeight>0}",s):print('fechada',n,s);continue
            junta('janela '+n,await a.js(RODA,s))
            # foco: dentro ao abrir; depois de 40 Tab continua dentro
            d=await a.js("s=>!!(document.activeElement&&document.activeElement.closest(s))",s);fora=0
            for i in range(40):
                await a.p.keyboard.press('Tab')
                if not await a.js("s=>{const e=document.activeElement;return !e||e===document.body||!!e.closest(s)}",s):fora+=1
            esc=await a.js("s=>[document.getElementById('scr').getAttribute('aria-hidden')==='true',!document.querySelector(s).closest('[aria-hidden=true]')]",s)
            F.append((n,'foco entra' if d else 'FOCO FICA ATRÁS',f'{fora} de 40 Tab caem atrás' if fora else 'preso na janela','trás escondido' if all(esc) else 'TRÁS À MOSTRA %s'%esc))
        # abrir pelo botão, fechar pelo X: o foco volta ao botão, e nada fica escondido
        await a.limpa();await a.x("show('hoje')");await a.passa(300)
        for b1,x in(('#h-open','#sheet .x'),('#h-po','#po-x')):
            await a.js("s=>{const e=document.querySelector(s);(e.tagName==='BUTTON'?e:e.querySelector('button')).click()}",b1);await a.passa(900,2);await a.js("s=>document.querySelector(s).click()",x);await a.passa(700,2);print('volta do foco',b1,await a.js("s=>[!!document.activeElement.closest(s),[...document.querySelectorAll('#scr[aria-hidden],body>.tabs[aria-hidden],.sheet[aria-hidden]')].length]",b1))
        for i,(imp,h,q,on,ex) in T.items():print(f'\n[{imp}] {i}: {h} · {q} vezes em {len(set(on))}: {", ".join(dict.fromkeys(on))[:200]}');[print('    ',e[:330]) for e in ex[:6]]
        print();[print('foco',*f,sep=' | ') for f in F];print('erros',a.erros[:3]);await nav.close()
if __name__=='__main__':asyncio.run(main())
