# itens.py: peças da loja em tamanho grande
from loja import *
def one(n,az,el=10,T=(420,420),am=48,f=None):
    s=limpa()
    if f:f()
    else:p(n,(0,0,0),alt=1,az=0)
    foto(s,'it-'+n,T,az=az,el=el,am=am)
if __name__=='__main__' and len(sys.argv)>1:
    one('purpura',30,f=lambda:purpura((0,0,0),1))
elif __name__=='__main__':
    for n,az in(('leao',-28),('jumento',22),('camelo',30),('corvo',12),('pomba',30),('pavao',38),('pandeiro',-14),('cantaro',20),('coroa',20),('chifre',160),('balanca',20),('barco',24),('paes',10),('espigas',10),('trono',24),('tenda',20),('tabuas',20),('estante',18)):one(n,az)
    one('ovelha',30,f=lambda:ovelha((0,0,0),1,0))
    one('purpura',30,f=lambda:purpura((0,0,0),1))
    one('tocha',20,f=lambda:p('tocha',(0,0,0),alt=1))
    one('candeia',30,f=lambda:(peca('timoteo',[('lampat',F)],(0,0,0),larg=1),peca('timoteo',[('chamat',FO)],(.0,-.52,.42),alt=.62)))
    def tap():
        A=M('ta','#b8321f',.85);B=M('tb','#ffc83a',.85);Cc=M('tc','#1d6f7a',.85);D_=M('td','#fff0da',.85)
        for (w,h,z,m) in((1.0,.64,.0,A),(.93,.57,.012,B),(.88,.52,.024,A),(.60,.30,.036,Cc),(.54,.24,.048,D_)):cx(-w,w,-h,h,z,z+.02,m,.008)
        for i in(-1,0,1):
            P=[(i*.33+x*.12,z*.17) for x,z in((0,1),(1,0),(0,-1),(-1,0))];V=[(x,y,.069) for x,y in P]+[(x,y,.083) for x,y in P];me=bpy.data.meshes.new('l');me.from_pydata(V,[],[(4,5,6,7)[::-1],(0,1,2,3)]+[(k,(k+1)%4,(k+1)%4+4,k+4) for k in range(4)]);ob(acerta(me),A)
        for sx in(-1,1):
            for k in range(17):y=-.60+k*.075;cx(sx*1.0,sx*1.10,y-.012,y+.012,.0,.012,D_,.002)
    one('tapete',28,el=38,f=tap)
    def lira():
        md=M('lm','#a8602a',.4,0,.4);ou=M('lo','#ffc733',.22,.65,.5);co=M('lc','#fff0da',.4)
        prisma(arred([(-.42,-.62),(.42,-.62),(.50,-.10),(-.50,-.10)],.14,8),.12,-.12,md,.04,4)
        for sx in(-1,1):tubo([(sx*.40,0,-.14,.06),(sx*.62,0,.25,.06),(sx*.40,0,.62,.055),(sx*.56,0,1.02,.05),(sx*.66,0,1.06,.045)],1,md);torno([(0,.0),(.075,.0),(.085,.05),(0,.09)],ou,32,'z',(sx*.66,0,1.04))
        tubo([(-.60,0,.86,.05),(-.2,0,.92,.05),(.2,0,.92,.05),(.60,0,.86,.05)],1,ou)
        for i in range(7):x=(i-3)*.10;tubo([(x,-.13,-.40,.010),(x,-.10,0,.010),(x,-.03,.5,.010),(x,0,.90,.010)],1,co)
        cx(-.36,.36,-.17,-.11,-.44,-.36,ou,.012);torno([(0,.13),(.10,.13),(.12,.12),(.12,.10)],ou,48,'y',(0,0,-.24))
    one('lira',-24,f=lira)
    def vaso():
        te=M('vt','#1d6f7a',.35,0,.6);ou=M('vo','#ffc733',.25,.6,.4);torno([(0,0),(.30,0),(.46,.16),(.50,.40),(.40,.62),(.34,.68),(.38,.74),(.34,.74),(.30,.68),(0,.60)],te,96,'z');torno([(.505,.34),(.525,.36),(.525,.44),(.50,.46)],ou,96,'z')
        q=le('abraao');peca('eliseu',[('juncos',F)],(0,0,.56),alt=1.1)
    one('planta',20,f=vaso)
