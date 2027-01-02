#include "corpo.h"
// Levi, terceiro filho de Jacó e Lia: a espada lembra Siquém (Gn 34:25; 49:5); a roupa de linho, os levitas, descendentes dele, que serviram no tabernáculo (Nm 3:6-8)
// Na ação ele finca a espada longe de si, toca o linho, e sobem os nomes dos três filhos: Gérson, Coate e Merari (Nm 3:17). Símbolo nosso: a roupa é dos descendentes, e nada da matança de Siquém é mostrado
// "so_lamina" e "so_cabo" são a espada, com a ponta na origem
vector<Parte> levi(string&meta){vector<Parte>P;static Homem*h=new Homem;static const float L=.850f;
 if(h->cb.c.empty()){h->w=1.03f;h->gb=1.10f;h->comp=true;h->mt=.62f;h->mr=.094f;h->mb=.090f;h->R.velho=.62;h->R.pele=hex(0xc08c64);h->R.labio=hex(0xa4604e);h->R.iris=hex(0x46586a);h->R.palp=.20;h->R.sorri=.75;h->R.maxi=1.06;h->R.olharx=.0;h->R.olhary=.0;
  h->H=rotm(V(.0,1.662,.040),0,4,0);V cD(-.372,1.085,.060),pD(-.068,1.106,.292),cE(.372,1.090,.060),pE(.072,1.142,.286);
  h->D={V(-.214,1.290,.0),cD,pD,maoCima(pD,V(.72,-.10,.60),V(.0,-1,.05)),{.38,.46,.36,.30,.07,1.12},1};h->E={V(.214,1.290,.0),cE,pE,maoCima(pE,V(-.72,-.10,.60),V(.0,-1,.05)),{.38,.46,.36,.30,.07,1.12},-1};
  h->sob=0x55555a;h->cil=0x2a2526;h->sg=.0185f;h->sy=.008f;h->sa=.012f;h->c0=0x3d3d42;h->c1=0xc4c5ca;h->b0=0x5a5a60;h->b1=0xe6e6ea;h->nuca=-.24f;h->cheia=.9f;
  h->cb.k=.0072f;topoH(h->cb,.012f,.0262f,.010f,.022f);nucaH(h->cb,-.120f,-.300f,.016f,.0255f,.020f,3,66);h->bb=barbaH(-.420f,.0150f,.014f,.030f,4);
  h->t0=0x1d3a80;h->t1=0x4468b8;h->de=0xd9dfe8;h->fp=2.1f;h->gola=.096f;}
 static const Mao pu{1.2,1.36,.98,.92,.03,1.12};(void)pu;
 peleP(P,h);rostoP(P,h);tunicaP(P,h);cintoP(P,h,1,0x8d96a6,0xe9edf3);pesP(P,h,0x5a3a22);
 // as mesmas mãos, fechadas em volta do cabo ("ab": trocam com as abertas)
 for(int k=0;k<2;k++){static Br q[2];q[k]=k?h->E:h->D;V ei=nor(V(0,1,0));q[k].m=punhoH(q[k].w,V(k?-.55f:.55f,0,.83f),ei,k?-1:1);q[k].h={1.2,1.36,.98,.92,.03,1.12};V lo,hi;caixaB(q[k],lo,hi);P.push_back({string("ja")+(k?"e":"d")+"ab","pele",lo,hi,.0036,[k](V p){return peleA(p,q[k],h->gb);},[](V p,V n){return h->R.pele*(1+.07f*fbm(p*25.f));}});}
 P.push_back({"so_lamina","ferro",V(-.06,-.01,-.03),V(.06,L+.02f,.03),.0034,[](V p){return laminaE(p,L,.045f);},[](V p,V n){return mix(hex(0xaeb8c4),hex(0xe9eef4),cl(.55f+.5f*nz(p*V(40,6,40))));}});
 P.push_back({"so_cabo","ouro",V(-.14,L-.05f,-.05),V(.14,L+.22f,.05),.0032,[](V p){return caboE(p,L);},[](V p,V n){return corCabo(L)(p,n);}});
 // cabide de madeira com a roupa de linho e a faixa
 static M CA=rotm(V(.600f,0,-.300f),-20,0,0);
 P.push_back({"ch_cabide","madeira",V(.20,-.01,-.66),V(.98,1.40,.06),.0044,[](V p){V q=CA.in(p);V a(fabsf(q.x),q.y,q.z);float d=cap(q,V(0,.02,0),V(0,1.315,0),.0200f,.0170f);d=min(d,cap(a,V(0,1.205,0),V(.165,1.188,0),.0170f,.0140f));d=smin(d,ell(q,V(0,1.335,0),V(.030,.034,.030)),.008f);for(int k=0;k<2;k++){V b=k?V(q.z,q.y,q.x):q;V c(fabsf(b.x),b.y,b.z);d=smin(d,cap(c,V(0,.090,0),V(.190,.018,0),.0185f,.0155f),.012f);}return (d+.0016f*fbm(q*V(40,9,40),2))*.9f;},[](V p,V n){return mix(hex(0x6c4426),hex(0xb98250),cl(.5f+.8f*fbm(p*V(40,8,40))+.2f*n.y));}});
 static Saia N;N.rx={{.34,.212},{.60,.190},{.86,.150},{1.02,.166},{1.14,.160},{1.20,.118},{1.25,.070}};N.rz={{.34,.150},{.60,.128},{.86,.092},{1.02,.096},{1.14,.084},{1.20,.064},{1.25,.050}};N.y0=.34;N.y1=1.240;
 N.dob=[](float th,float y){float w=th+.25f*sinf(2*th+.4f);return ss(.90f,.50f,y)*(.024f*prega(w,9,1.1f+y*1.5f)+.009f*prega(w,15,.2f-y*2.f))+.006f*prega(w,7,y*5);};
 static auto mgL=[](V p){V a(fabsf(p.x),p.y,p.z);return mangaS(a,V(.128,1.170,0),V(.208,1.050,.004),V(.236,.875,.010),.056f,.058f,.064f,.0f,.006f,1.3f);};
 static F li=[](V p){V q=CA.in(p);if(len(q-V(0,.80f,0))>.70f)return len(q-V(0,.80f,0))-.60f;float d=N.d(q);float o=q.y-.375f-.010f*sinf(5*N.ang(q));d=smax(d,-o,.010f);d=smax(d,-max(N.d(q,-.018f),q.y-.50f),.008f);V a(fabsf(q.x),q.y,q.z);float m=smax(mgL(q),.905f-a.y,.008f);m=smax(m,-max(mgL(q)+.012f,a.y-.96f),.005f);d=smin(d,m,.028f);V g(q.x,(q.y-1.250f)*.8f,q.z-.030f);d=smax(d,-(len(g)-.058f),.010f);return d;};
 P.push_back({"ch_linho","pano",V(.22,.32,-.64),V(.98,1.28,.04),.0050,li,[](V p,V n){return mix(hex(0xe6e0d0),hex(0xfffdf6),cl(.55f+.5f*fbm(p*20.f)+.22f*n.y));}});
 P.push_back({"ch_faixal","pano",V(.26,.42,-.60),V(.94,.96,.02),.0036,[](V p){V q=CA.in(p);float th=N.ang(q),y=q.y-.860f-.006f*sinf(th);float d=smax(fabsf(N.d(q,.010f))-.0085f,fabsf(y)-.030f,.006f);V k(.040,.855,.100);d=smin(d,ell(q,k,V(.022,.025,.018)),.008f);for(int i=0;i<2;i++){float u=cl((.855f-q.y)/(.27f+.05f*i));float xc=k.x+(-.016f+.040f*i)+(.024f*i-.008f)*u,zc=.110f+.040f*u;float w=.016f+.006f*u;d=min(d,max(max(fabsf(q.x-xc)-w,fabsf(q.z-zc)-.0060f),max(q.y-.855f,.855f-.27f-.05f*i-q.y)));}return d*.8f;},[](V p,V n){return mix(hex(0x6a2f92),hex(0xa764cc),cl(.5f+.5f*n.y+.3f*nz(p*40.f)));}});
 // pedras onde a espada fica fincada
 static const V PE(-.560f,0,.235f);struct Pq{V c,h;float a,s;};static vector<Pq>pq={{V(-.105,.050,.015),V(.085,.070,.075),20,1},{V(.095,.045,.030),V(.080,.062,.070),-25,2},{V(-.010,.046,-.095),V(.095,.066,.070),8,3},{V(.0,.036,.110),V(.075,.050,.055),-12,4},{V(-.085,.020,.125),V(.045,.032,.040),40,5},{V(.140,.020,-.070),V(.050,.034,.046),15,6}};
 P.push_back({"ch_pedras","chao",V(PE.x-.26,-.04,PE.z-.24),V(PE.x+.26,.20,PE.z+.24),.0050,[](V p){V q=p-PE;float d=1e9;for(auto&k:pq)d=min(d,pedraP(q,k.c,k.h,k.a,k.s));return d*.84f;},[](V p,V n){return mix(hex(0x8f8474),hex(0xe3dac6),cl(.38f+.8f*fbm(p*12.f,4)+.32f*n.y));}});
 // chão de areia clara, com umas touceiras
 P.push_back({"base","chao",V(-.98,-.22,-.98),V(.98,.08,.98),.0072,[](V p){return chaoH(p,.900f,3.3f,.180f,.004f+.010f*sinf(p.x*7+2*sinf(p.z*4))+.003f*nz(p*V(14,0,14)))*.84f;},[](V p,V n){V t=mix(hex(0xcfae7e),hex(0xf6e6c2),cl(.45f+.8f*fbm(p*V(8,8,8),4)+.15f*n.y));V l=mix(hex(0xa07e54),hex(0xd0aa78),cl(.45f+.8f*fbm(p*V(7,14,7))));return mix(l,t,ss(-.052f,-.020f,p.y+.010f*nz(p*20.f)));}});
 static Cap ca=capimP(46,3.f,.44f,.84f,[](float x,float z){return (fabsf(x)<.30f&&z>-.30f)||len(V(x-PE.x,0,z-PE.z))<.27f||len(V(x-.60f,0,z+.30f))<.25f;});
 P.push_back({"capim","chao",V(-.94,-.02,-.94),V(.94,.20,.94),.0038,[](V p){return ca.d(p);},[](V p,V n){return mix(hex(0x8d8c44),hex(0xd6d08a),cl(.45f+.45f*nz(p*40.f)));}});
 string x=",\"cena\":[\"entrega\",\"servico\",14.4],\"curva\":[0.93,0.115,0],\"joelho\":[0.42,0.02,0.11]";char b[500];V g0=h->D.m.out(V(0,.066f,.014f)*1.12f);(void)g0;V gd=V(0,0,0);{M m=punhoH(h->D.w,V(.55f,0,.83f),V(0,1,0),1);gd=m.out(V(0,.086f,.0345f)*1.12f);}
 V ro=CA.out(V(-.05f,1.02f,.110f));snprintf(b,500,",\"espada\":{\"p\":[0.0,0.012,0.355],\"q\":[%f,0.030,%f],\"g\":[%f,%f,%f],\"c\":%f},\"roupa\":[%f,%f,%f,%f,%f],\"poe\":{\"so_lamina\":[0,0.012,0.355,0,1,0],\"so_cabo\":[0,0.012,0.355,0,1,0]}",PE.x,PE.z,gd.x,gd.y,gd.z,L+.085f,ro.x,ro.y,ro.z,CA.o.x,CA.o.z);x+=b;
 x+=rigP(h);meta=metaJ(h->R,h->H,"#46586a",x.c_str());return P;}
