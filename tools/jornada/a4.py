from kit import *
# 4. Templo de Salomão (1Rs 6 e 7; 2Cr 3 e 4)
s=cena(sol=3.7,cor='#fff0d0',az=-36,elev=47,ang=2.5,ceu='#a4cfff',chao='#e6cfa8',amb=.70,look=None,exp=-.30);import kit;kit.FOGO=1.15
R=np.random.RandomState(11);LU=lugares(3)
OU=mat('ouro2',.30,metal=.52,bump=.10,esc=14);BR=mat('bronze',.30,metal=.78,bump=.12,esc=10);PE=mat('pedrab',.62,bump=.16,esc=5,spec=.35);MA=mat('marmore',.16,coat=.6,spec=.5)
G='#ffae2a';Bz='#d8803a';P1='#f3e2c2';P2='#e2c79c'
# chão: canteiros nas laterais e calçada no meio
alt=lambda X,Y:.05*nz(P3(X,Y,1))-.02
def ct(X,Y,Z):return mix(np.broadcast_to(C('#b89a6c'),(*X.shape,3)),mix(np.broadcast_to(C('#5a8a30'),(*X.shape,3)),C('#9fc04a'),ss(-.3,.4,fbm(P3(X*.7,Y*.7,2),4))[...,None]),((np.abs(X)>3.1)&(Y>17))[...,None]*1.)
terreno(alt,ct,mat('terra',.95,bump=.4,esc=7,spec=.1),x=(-5.6,5.6),n=(200,600))
cj=lambda Y:np.where(Y<17,9,3.05)
piso((-5.4,5.4),(-3,17),(.9,.9),['#e6cfa4','#d9bd8c','#efdcb8'],PE,1,z=.06);piso((-3.0,3.0),(17,42),(.75,.75),['#e6cfa4','#d9bd8c','#efdcb8'],PE,2,z=.06,vao=lambda X,Y:abs(X)>3.0);caixas([((sg*2.22+.14*((j%2)*2-1),17.3+j*.28,.066),(.125,.125,.012),0,['#1f7fb0','#f6ecd6','#c8452f','#f6ecd6'][(j+k*2)%4],.01) for sg in(-1,1) for j in range(88) for k in(0,)],PE,k=1,cv=.08)
BW=2.15
L=[]
for sg in(-1,1):
    for i in range(34):
        y=17+i*.75;L.append(((sg*3.12,y+.37,.16),(.16,.36,.20),0,P2,.05));L.append(((sg*3.12,y+.37,.40),(.20,.37,.045),0,P1,.03))
    L.append(((sg*4.3,16.95,.16),(1.3,.16,.20),0,P2,.05));L.append(((sg*4.3,16.95,.40),(1.34,.20,.045),0,P1,.03))
caixas(L,PE,cv=.06)
# filete de ouro no chão
caixas([((sg*2.55,29.5,.065),(.045,12.5,.012),0,G,.01) for sg in(-1,1)]+[((0,17.2+0*k,.065),(2.55,.045,.012),0,G,.01) for k in(0,)],OU,cv=0)
N=11000;x=R.uniform(3.35,5.3,N)*R.choice([-1,1],N);y=R.uniform(17.3,41,N);capim(np.stack([x,y,0*x-.02],1),FO(),('#3f7a28','#b4d25c'),.22)
i=R.choice(N,230);flores(np.stack([x,y,0*x],1)[i],['#ffffff','#fff2b0','#ff7a8c','#ffffff'],.075,alt=.30)
for q,h,sd in [((-4.4,18.6),2.9,1),((4.4,18.9),2.9,2),((-4.45,26.0),2.9,5),((4.45,27.4),2.9,6),((-4.4,33.4),2.8,8),((4.4,35.4),2.8,9)]:cipreste((*q,0),h,sd)
for q,sd in [((-4.3,22.2),3),((4.3,23.0),4),((-4.35,29.8),7),((4.3,31.4),10)]:arvore((*q,0),1.35,.68,sd,('#2f6428','#94c048'),'#d8262a')
# casa: corpo, câmaras em três andares, pórtico
y0=8.2;D=3.9;H=4.1;B=[((0,y0+.55+(D-.55)/2,H/2),(BW,(D-.55)/2,H/2),0,P1,.05)]
for k,(w,h) in enumerate(((.95,1.05),(.80,1.95),(.65,2.75))):
    for sg in(-1,1):B.append(((sg*(BW+w/2),y0+.65+.05*k+(D-.65)/2,h/2-.01*k),(w/2,(D-.65)/2,h/2),0,P2 if k%2 else P1,.04))
B+=[((sg*1.98,y0+.05,2.2),(.46,.52,2.2),0,P1,.05) for sg in(-1,1)]+[((0,y0+.05,4.0),(2.47,.545,.46),0,P1,.05)]
caixas(B,PE,cv=.02,suja=.05)
# fiadas marcadas na pedra
L=[]
for sg in(-1,1):
    for j in range(12):
        for i in range(2):L.append(((sg*1.98+(-.23+.46*i)*(1),y0-.475,.18+j*.335),(.218,.012,.152),0,[P1,'#fff6e2','#efe0c0'][(i+j)%3],.012))
caixas(L,PE,cv=.05,k=1)
A=[]
A+=[((0,y0-.47,3.62),(2.50,.05,.06),0,G),((0,y0+.05,4.50),(2.58,.62,.06),0,G),*[((sg*(BW-.02),y0+.6+(D-.6)/2,H+.05),(.08,(D-.6)/2,.08),0,G) for sg in(-1,1)],((0,y0+D,H+.05),(BW+.06,.08,.08),0,G)]
A+=[((sg*(BW+w+.0),y0+.65+(D-.65)/2,h+.03),(.05,(D-.65)/2+.05,.045),0,G) for sg in(-1,1) for w,h in((.95,1.05),(.80,1.95),(.65,2.75))]+[((sg*(BW+w/2),y0+.60,h+.03),(w/2+.04,.05,.045),0,G) for sg in(-1,1) for w,h in((.95,1.05),(.80,1.95),(.65,2.75))]
for i in range(9):x=-2.28+.57*i;A.append(((x,y0-.36,4.72),(.16,.14,.18),0,G,.03))
for i in range(7):
    for sg in(-1,1):A.append(((sg*(BW-.02),y0+.95+i*.46,H+.22),(.07,.13,.12),0,G,.03))
caixas(A,OU,r=.02,cv=.03)
caixas([((0,y0+D/2+.3,H+.02),(2.05,D/2-.32,.03),0,'#fffaf0',.01)]+[((-1.64+.82*i,y0+1.05+.68*j,H+.055),(.39,.32,.012),0,['#fffaf0','#f3e6cc'][(i+j)%2],.01) for i in range(5) for j in range(5)],MA,cv=.03)
caixas([((sg*(BW+w),y0+1.2+i*.78,h-.32),(.02,.14,.17),0,'#5a3a1c',.02) for sg in(-1,1) for w,h in((.95,1.05),(.80,1.95),(.65,2.75)) for i in range(5)]+[((sg*(BW+.24),y0+.66,z),(.13,.02,.17),0,'#5a3a1c',.02) for sg in(-1,1) for z in(1.55,2.45)],mat('escuro',.95))
# portas de ouro com palmeiras e flores entalhadas
caixas([((0,y0+.52,1.75),(1.4,.05,1.65),0,'#c98a2a',.02)],OU);D_=[((sg*.62,y0+.47,1.62),(.59,.05,1.62),0,'#ffc850',.03) for sg in(-1,1)]+[((sg*.62,y0+.405,z),(.48,.03,.46),0,'#f0a92e',.03) for sg in(-1,1) for z in(.66,1.70,2.74)]+[((sg*1.32,y0+.42,1.75),(.10,.10,1.62),0,G,.03) for sg in(-1,1)]+[((0,y0+.42,3.34),(1.42,.12,.09),0,G,.03)];caixas(D_,OU,cv=.02)
e,f=esfera(10);Q=[]
for sg in(-1,1):
    for z in(.66,1.70,2.74):
        c=np.array([sg*.62,y0+.365,z]);Q.append((e*np.array([.028,.03,.18])+c+np.array([0,0,-.10]),f))
        for a in np.linspace(-1.35,1.35,7):Q.append((e*np.array([.040,.030,.17])@ry(a).T+c+np.array([math.sin(a)*.17,0,.08+math.cos(a)*.17]),f))
junta(Q,'#fff0b0',OU);luz((0,y0-.6,2.3),45,'#ffd27a',.3)
# escadaria
L=[]
for i in range(7):L.append(((0,y0-.35-.27*i,(.62-.088*i)/2),(2.62+.10*i,.36,(.62-.088*i)/2),0,[P1,'#fff6e2'][i%2],.02))
caixas(L,PE,cv=.02);caixas([((sg*3.36,y0-1.15,.42),(.22,1.15,.42),0,P2,.05) for sg in(-1,1)]+[((sg*3.36,y0-1.15,.87),(.26,1.2,.04),0,G,.02) for sg in(-1,1)],PE,cv=.02)
# colunas Jaquim e Boaz (1Rs 7:15-22)
for sg in(-1,1):
    o=(sg*1.34,y0-.86,.58);L=[];p,f=torno([(0,0),(.40,0),(.40,.10),(.33,.14),(.345,.20),(.29,.26),(.265,.4),(.245,2.55),(.29,2.60),(.29,2.68),(.24,2.72)],48,o,f=lambda r,z,a:r*(1+np.where((z>.3)&(z<2.5),.045*np.cos(a*16),0)));L.append((p,f,C(Bz)*(.8+.35*ss(0,3,p[:,2]))[:,None]))
    p,f=torno([(.22,2.70),(.36,2.80),(.42,2.98),(.38,3.16),(.26,3.25)],48,o,f=lambda r,z,a:r*(1+.05*np.sign(np.sin(a*12+z*34))*np.sign(np.sin(a*12-z*34))));L.append((p,f,C('#f09a48')))
    for j in range(14):
        a=j*2*math.pi/14;V,U=np.meshgrid(np.linspace(0,1,9),np.linspace(-1,1,7));r=.22+.30*V**1.5;w=.085*np.sin(np.pi*np.clip(V*.85+.15,0,1));q=np.stack([r*np.cos(a+U*w/.30),r*np.sin(a+U*w/.30),3.20+.42*V-.10*V**4-.03*U*U],-1).reshape(-1,3)+np.array(o);L.append((q,grade(9,7),C('#ffb864')))
    e_,g=esfera(8)
    for z,r in((2.80,.40),(3.12,.42)):
        for j in range(18):a=j*2*math.pi/18;L.append((e_*.052+np.array([o[0]+r*math.cos(a),o[1]+r*math.sin(a),o[2]+z]),g,C('#ffc070')))
    junta(L,None,BR)
# mar de fundição sobre doze bois (1Rs 7:23-26)
mx,my=-2.85,3.7
for g in range(4):
    for j in(-1,0,1):a=g*math.pi/2+j*.42+.0;r=.86;bicho('boi',(mx+r*math.cos(a),my+r*math.sin(a),.06),math.degrees(a),.72)
p,f=torno([(0,.92),(.55,.92),(.95,1.06),(1.24,1.36),(1.34,1.66),(1.43,1.86),(1.55,1.95),(1.50,2.0),(1.38,1.95),(1.27,1.75),(1.15,1.45),(0,1.40)],96,(mx,my,0),f=lambda r,z,a:r*(1+.022*np.where(z>1.8,np.cos(a*20),0)));z=p[:,2];junta([(p,f,C(Bz)*(.85+.4*ss(.9,1.9,z))[:,None])],None,BR)
L=[]
for zz,r in((1.44,1.285),(1.58,1.335)):
    for j in range(44):a=j*2*math.pi/44+zz;L.append((e*.050+np.array([mx+r*math.cos(a),my+r*math.sin(a),zz]),esfera(10)[1],C('#ffb060')))
junta(L,None,BR)
X,Y=np.meshgrid(np.linspace(0,1,30),np.linspace(0,2*np.pi,90));malha(np.stack([mx+1.32*X*np.cos(Y),my+1.32*X*np.sin(Y),1.80+.012*np.sin(X*26+1)],-1),grade(30,90),mix(np.tile(C('#1f9fd0'),(2700,1)),C('#a8f0f6'),(X.ravel()**6)[:,None]),mat('agua',.06,coat=1,spec=.6))
# altar de bronze com fogo (2Cr 4:1)
ax,ay=2.85,3.7;caixas([((ax,ay,.20),(1.25,1.25,.17),0,P2,.05),((ax,ay,.48),(1.05,1.05,.14),0,P1,.05)],PE);caixas([((ax,ay,1.02),(.86,.86,.42),0,Bz,.04),((ax,ay,1.42),(.98,.98,.07),0,'#f09a48',.03),((ax,ay,.72),(.93,.93,.06),0,'#f09a48',.03)]+[((ax-.60+.40*i,ay-.875,1.07),(.15,.02,.24),0,'#f0a050',.02) for i in range(4)],BR,cv=.04)
L=[]
for sx in(-1,1):
    for sy in(-1,1):o=np.array([ax+sx*.84,ay+sy*.84,1.45]);p,g=tubo([o,o+[sx*.05,sy*.05,.17],o+[sx*.17,sy*.17,.34]],[.12,.09,.02],0,0,n=8,cru=True);L.append((p,g,C('#f09a48')))
junta(L,None,BR)
for i in range(7):a=i*.9;tubo([(ax+.6*math.cos(a),ay+.6*math.sin(a),1.52),(ax,ay,1.60),(ax-.6*math.cos(a),ay-.6*math.sin(a),1.52)],.075,C('#5a3a22'),mat('pau',.75,bump=.3,esc=10),n=6)
for dx,dy,h in((0,0,1.15),(-.38,.1,.8),(.38,-.05,.85),(.05,-.35,.7)):chama((ax+dx,ay+dy,1.52),h,int(h*10))
luz((ax,ay-.3,2.4),70,'#ff9a40',.3)
# dez bacias, cedros, romãzeiras e lírios
for sg in(-1,1):
    for j in range(3):x,y=sg*(3.55),9.6+1.5*j;p,f=torno([(0,0),(.26,0),(.26,.06),(.09,.14),(.09,.42),(.16,.48),(.36,.62),(.40,.72),(.34,.70),(.10,.58),(0,.58)],36,(x,y,.06),1.05);junta([(p,f,C('#e8903f'))],None,BR)
for q,h,sd in [((-4.75,8.2),3.3,1),((4.75,8.2),3.3,2),((-4.8,12.6),3.7,3),((4.8,12.6),3.7,4),((-3.6,14.9),3.0,5),((3.6,14.9),3.0,6)]:cedro((*q,0),h,sd)
for sg in(-1,1):arvore((sg*4.75,1.0,0),1.25,.62,12+sg,('#2f6428','#94c048'),'#d8262a')
for q in[(-1.0,1.7),(1.0,1.7)]:
    p,f=torno([(0,0),(.34,0),(.30,.10),(.40,.42),(.46,.50),(.38,.50),(.34,.40),(0,.40)],36,(*q,.06));junta([(p,f,C(G))],None,OU);copa([((*q,.72),.36)],FO(),('#2f6428','#94c048'),420,.10,3);flores([(q[0]+.28*math.cos(a),q[1]+.28*math.sin(a)-.05,.70) for a in np.linspace(0,6.2,9)],['#ffffff'],.10,alt=.26)
for q,a in[((-.5,4.0),.4),((.35,3.3),2.6),((.0,5.2),-.8),((-.9,3.0),1.4),((3.35,17.3),3.0),((-3.4,17.3),.2),((1.2,4.6),3.5)]:pomba((*q,.07 if q[1]<10 else .47),1.05,a)
discos(3,'#fbf6ea',G,m=MA,ma=OU,gema=['#d8262a','#1f6fd0','#1fa060'])
fim(s,3,'a4')
