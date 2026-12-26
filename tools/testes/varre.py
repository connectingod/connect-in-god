"""Primeira varredura: abre cada tela em várias datas, temas e larguras, e depois toca em tudo o que dá para tocar."""
from base import *;import dados,sys
from collections import Counter,defaultdict
AUD=open(AQUI+'/auditor.js').read();CON=open(AQUI+'/contraste.js').read()
TELAS=['hoje','plano','conq','jejum','perfil','mais','livros','est','rec','pulpito','busca','grifos','ilus','ler','notas','obj','pvl','cartas','vsal','rtano','sec','lembrete','cfg','nov','sug','priv','adm','admsg','adpo','adav']
async def telas(nav,quando,D,w,tema,conta,saida):
    b=Banco();a=Aparelho(nav,b,conta,w=w,h=844 if w>350 else 568,tema=tema,escala=1);await a.liga(quando,D,{'cig-acc':json.dumps({'e':conta['email'],'at':1})})
    await a.limpa();cab=f"{quando[:10]} {w}px {tema}"
    for t in TELAS:
        if t in('adm','admsg','adpo','adav') and conta is not ADMIN:continue
        n=len(a.erros);await a.vai(t);await a.passa(700);ok=await a.js("k=>{const v=document.getElementById('v-'+k);return !!v&&v.classList.contains('on')}",t)
        await a.limpa()
        for r in await a.js(AUD,'#v-'+t):saida[(t,r[0],str(r[1]))].append((cab,r[2:]))
        for r in await a.js(CON,'#v-'+t):saida[(t,'contraste baixo',r[1])].append((cab,r[0],r[2],r[3]))
        for e in a.erros[n:]:saida[(t,'erro',e[:160])].append((cab,))
        if not ok:saida[(t,'tela não abriu','')].append((cab,))
    await a.c.close()
async def main():
    S_=defaultdict(list)
    async with async_playwright() as pw:
        nav=await navegador(pw)
        for quando in ['2026-12-23T16:00:00-03:00','2027-01-01T08:00:00-03:00','2027-07-15T21:00:00-03:00','2027-12-31T09:00:00-03:00']:
            h=quando[:10];L={'2026-12-23':75,'2027-01-01':0,'2027-07-15':190,'2027-12-31':364}[h]
            for w,tema in [(390,'light'),(320,'dark')]:
                await telas(nav,quando,{**dados.rico(h,L,min(12,L or 3)),**({'r27':True} if h!='2027-01-01' and h>'2027' else {})},w,tema,ADMIN,S_)
        await telas(nav,'2026-12-23T16:00:00-03:00',dados.novo(),390,'light',GOOGLE,S_)
        await nav.close()
    json.dump([[list(k),v] for k,v in S_.items()],open(FORA+'/telas.json','w'),ensure_ascii=False)
    C=Counter(k[1] for k in S_);print(dict(C))
    for k,v in sorted(S_.items(),key=lambda z:(z[0][1],z[0][0])):
        if k[1] in('erro','rola para o lado','sai da tela','imagem quebrada','texto estranho','tela não abriu','código repetido na tela','texto cortado','botão ou campo sem nome'):print(k,len(v),v[0])
asyncio.run(main())
