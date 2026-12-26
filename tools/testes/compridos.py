"""Nomes, títulos e textos compridos sem espaço (WWWW, links, kkkk) em 320 e 390 de largura: nada pode sair da tela. python3 compridos.py"""
from base import *;import dados
from regras import regra_de
async def main():
    async with async_playwright() as pw:
        nav=await navegador(pw)
        for W in(320,390):
            b=dados.semente(Banco(regra_de()),'2026-12-26');EU=GOOGLE['uid'];b.contas[EU]=dict(GOOGLE);P='palavras/pv-t/';t=dados.ms('2026-12-26T10:00')
            b.d[P+'comentarios/a']={'uid':'uA','nome':'W'*30,'user':'w'*20,'texto':'x'*300,'at':t};b.d[P+'comentarios/b']={'uid':'uB','nome':'M'*30,'user':'m'*20,'texto':'@'+'w'*20+' '+'W'*270,'at':t+1,'pai':'a','raiz':'a'}
            b.d[f'notificacoes/{EU}/itens/r_b']={'tipo':'resposta','de':'uA','nome':'W'*30,'pid':'pv-t','cid':'a','rid':'b','trecho':'W'*90,'at':t+5}
            D=dados.rico('2026-12-26',40,8);D['prof'].update(name='W'*30,full='Wanderleiamariaaparecidadosanjos '+'Albuquerque'*3,user='w'*20);D['sermons'][0].update(t='W'*80,b='W'*60);D['goals'][0]['t']='W'*90;D['books'][0].update(t='W'*70,a='W'*50);D['cartas'][0]['t']='W'*400;D['notes']['0']='W'*400
            D['preg'][0].update(msg='W'*70,igreja='W'*60,culto='W'*40);D['jej'][0]['mot']='W'*120;D['orc']=[{'id':'o1','t':'W'*400,'d':'2026-12-20','at':t,'up':t,'rd':'','rt':''}]
            a=Aparelho(nav,b,dict(GOOGLE));a.w=W
            await a.liga('2026-12-26T12:00:00-03:00',D,BASE_LS('2026-12-26'),espera=11);await a.p.set_viewport_size({'width':W,'height':700});await a.limpa()
            await a.x("PALAVRAS.push({id:'pv-t',src:'videos/x.mp4',poster:'',titulo:'T',sub:'S',de:'2026-12-20T00:00:00-03:00',ate:'2027-01-08T00:00:00-03:00',oficial:true})")
            bad=[]
            async def ve(n):
                r=await a.js("(()=>{const W=innerWidth,o=[],c=document.querySelector('.sheet.on:not([hidden])')||document.querySelector('.view.on')||document.body;if(document.documentElement.scrollWidth>W+1)o.push('página '+document.documentElement.scrollWidth);if(c.scrollWidth>c.clientWidth+1)o.push(c.id+' '+c.scrollWidth+'>'+c.clientWidth);const T=document.createTreeWalker(c,4);let n;while(n=T.nextNode()){if(!n.data.trim()||!/W{6}|w{6}|M{6}|Albuq|x{20}/.test(n.data))continue;const g=document.createRange();g.selectNodeContents(n);const e=n.parentElement;let h=false;for(let p=e;p&&p!==c;p=p.parentElement){const s=getComputedStyle(p);if(/hidden|clip|auto|scroll/.test(s.overflowX))h=true;if(s.display==='none')h=true}if(h)continue;for(const r of g.getClientRects())if(r.right>W+1){o.push(e.tagName+'.'+String(e.className.baseVal??e.className).slice(0,20)+' '+Math.round(r.right));break}}return [...new Set(o)].slice(0,6)})()")
                if r:bad.append((n,r));await a.foto(f'long-{W}-{n}')
            for v in('hoje','plano','conq','jejum','perfil','mais','cfg','notas','cartas','objs','livros','pulpito','grifos','sec','est','rtano','sug','nov'):
                try:await a.x("show('%s')"%v)
                except Exception as e:bad.append((v,'x'));continue
                await a.passa(500);await ve(v)
            await a.x("nvTab='av';rNov()");await a.passa(600);await ve('avisos')
            await a.x("pvTroca('pv-t');pvcAbre();pvSoLoad('pv-t',true)");await a.passa(2500,3);await ve('comentários');await a.foto(f'long-{W}-com');await a.limpa()
            await a.js("document.querySelector('#v-pulpito')");print(W,bad,a.erros[:2]);await a.c.close()
        await nav.close()
asyncio.run(main())
