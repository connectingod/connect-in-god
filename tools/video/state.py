T0=datetime.datetime.fromisoformat('2027-01-16T10:00:00-03:00')
ms=lambda d:int(d.timestamp()*1000)
days=[f'2027-01-{d:02d}' for d in range(1,17)]
S={'read':list(range(16)),'days':days,'best':16,'catchN':0,'skip':0,'r27':True,
 'notes':{'0':'Deus criou tudo com propósito.','3':'Fé em meio à espera.','7':'Deus guarda os seus.','12':'Perdão restaura famílias.'},
 'books':[{'id':'b1','t':'Maturidade','a':'Luciano Subirá','p':208,'m':0,'s':'Lido'},{'id':'b2','t':'Conhecimento Revelado','a':'Luciano Subirá','p':135,'m':0,'s':'A ler'}],
 'sermons':[],'preg':[],'jej':[{'id':'j1','ini':ms(T0-datetime.timedelta(days=5,hours=2)),'fim':ms(T0-datetime.timedelta(days=4,hours=2)),'tipo':'Total','mot':''}],
 'live':None,'goals':[{'id':'g1','t':'Ler a Bíblia inteira','st':''},{'id':'g2','t':'Jejuar uma vez por mês','st':'y'},{'id':'g3','t':'Memorizar um salmo por mês','st':''}],
 'prof':{'name':'Gabriel','full':'Gabriel Souza','photo':'','life':{'b':19,'c':3,'n':5,'t':'Confia no SENHOR com todo o teu coração, e não te apoies em teu próprio entendimento.'}},'hl':{'0-0-1':'y','0-0-27':'g'}}
init="""(()=>{try{if(location.port!=='8765')return;const S=%s;localStorage.setItem('cig-v1',JSON.stringify(S));
for(const k of ['cig-tour','cig-tour27','cig-msg-2027-01-16','cig-cal']) localStorage.setItem(k,'1');localStorage.setItem('cig-first','2027-01-01');}catch(e){}})()"""%json.dumps(S)
