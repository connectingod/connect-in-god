from kit import *
# faixa de nuvens que cobre a emenda entre duas arenas
R=np.random.RandomState(int(sys.argv[1]));s=cena(sol=3.0,cor='#fff2dc',az=-38,elev=50,ang=6,ceu='#a9c4ff',chao='#cfd8ff',amb=.85,look=None,exp=-.05)
yc=(H/2/S)/SE;L=[]
for x in np.arange(-5.4,5.6,1.15):
    for j,(dy,e) in enumerate(((1.15,.42),(.0,.62),(-1.05,.44))):L.append((x+R.uniform(-.4,.4),yc+dy+R.uniform(-.35,.35)*(1+.6*abs(x)/5),.1*j+R.uniform(0,.3),e*R.uniform(.8,1.15),R.uniform(-.25,.25),1+R.randint(3)))
nuvens(L,('#dfe4fb','#ffffff'),sss=.25);s.cycles.transparent_max_bounces=8;foto(s,'nuv'+sys.argv[1],1,int(sys.argv[2]),faixa=(0,1,.38,.62),transp=True)
