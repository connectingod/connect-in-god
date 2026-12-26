"""Salmo 119 sem o nome da letra na citação (versículo de vida, card, pesquisa) e com ele na leitura; textos que mudam em 2027."""
from base import *;import dados
async def main():
    C=Conta()
    async with async_playwright() as pw:
        nav=await navegador(pw);D=dados.rico('2027-03-10',66,12);D['r27']=True;D['prof']['life'].update(t='Nun: Tua palavra é lâmpada para meus pés e luz para meu caminho.',tr='blivre')
        a=await celular(nav,'2027-03-10T14:00:00-03:00',D,dados.semente(Banco(),'2027-03-10'),w=320,h=568,espera=9);T='Tua palavra é lâmpada para meus pés, e luz para meu caminho.'
        S=await a.S();C.ok('versículo de vida salvo antes perde a letra',S['prof']['life']['t'].startswith('Tua palavra'),S['prof']['life'])
        for r in('Salmos 119:105','Salmos 119:1','Salmos 119:176','Salmos 105:15','Cantares 1:2'):print('   ',r,'|',await a.x(f"vrText('{r}','blivre')"))
        import json as J
        L=J.load(open(RAIZ+'/books/19.json'))[118];n=0
        for i in range(0,176,8):
            t=await a.x(f"vrText('Salmos 119:{i+1}','blivre')");n+=t.split(' ')[0].strip(':')!=L[i].split(']')[0][1:] and '[' not in t and t[0].isupper()
        C.ok('as 22 letras saem da citação',n==22,n);C.ok('KJA continua com texto',len(await a.x("vrText('Salmos 119:105','kja')"))>20)
        C.ok('em Cantares sai o nome de quem fala',(await a.x("vrText('Cantares 1:2','blivre')")).startswith('Beije-me'));C.ok('palavra suprida continua',(await a.x("vrText('Salmos 105:15','blivre')")).startswith('Dizendo:'))
        await a.x('lrOpen(18,119)');await a.passa(1500,3);C.ok('na leitura a letra continua',await a.js("/Nun: Tua palavra/.test(document.getElementById('sh-text').innerText)"));await a.limpa()
        await a.vai('pvl');v=await a.js("document.getElementById('v-pvl').innerText");await a.vai('rec');r=await a.js("document.getElementById('v-rec').innerText");C.ok('sem promessa vencida nos vídeos','1º de janeiro' not in v+r and 'em breve' in v and 'em breve' in r,(v[:90],r[:90]))
        await a.vai('cfg');await a.js("document.getElementById('tema-sel').scrollIntoView({block:'center'})");await a.foto('119-cfg');C.ok('Automático cabe no botão em 320 px',await a.js("[...document.querySelectorAll('#tema-sel button')].every(b=>b.querySelector('span').getBoundingClientRect().width<=b.clientWidth-6)"))
        C.ok('sem erro',not a.erros,a.erros[:3]);await nav.close()
    C.fim()
if __name__=='__main__':asyncio.run(main())
