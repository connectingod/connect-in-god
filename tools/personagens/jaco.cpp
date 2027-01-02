#include "homem.h"
// Jacó em Betel: pôs em pé a pedra em que dormiu e derramou azeite sobre ela (Gn 28:18). Rosto sem barba por causa de "e eu liso" (27:11), que no texto fala da pele
// Na ação anoitece, ele dorme com a cabeça na pedra, a escada de luz aparece (28:12), amanhece, e ele levanta e unge a pedra. Deus não é desenhado, e os anjos são só luzes
// Na origem: "so_coluna" (a pedra, em pé), "so_azeite" (o azeite que escorre nela) e "so_jarro" (a botija). Ele se deita pela dobra do joelho ("joelho")
vector<Parte> jaco(string&meta){vector<Parte>P;
 static Rosto R;R.jovem=.35;R.pele=hex(0xc68d62);R.labio=hex(0xab5b4a);R.iris=hex(0x52613a);R.palp=.165;R.sorri=1.20;R.maxi=1.03;R.olharx=.10;R.olhary=-.02;
 static M H=rotm(V(.0,1.650,.034),10,4,2);
 static V oD(-.206,1.278,.0),cD(-.378,1.070,.045),pD(-.172,1.126,.196);static V oE(.206,1.278,.0),cE(.405,1.160,.030),pE(.540,1.352,.120);
 static Br bD{oD,cD,pD,maoCima(pD,V(.93,.30,.06),V(.06,-.10,-1)),{.14,.18,.14,.12,.05,1.05},1},bE{oE,cE,pE,maoCima(pE,V(.02,.70,.71),V(-.97,.06,.10)),{.52,.62,.45,.35,.09,1.05},-1};
 static C cm=[](V p,V n){return R.pele*(1+.06f*fbm(p*25.f));};
 P.push_back({"jcpele","pele",V(-.34,1.27,-.32),V(.34,1.98,.42),.0042,[](V p){return smax(cabeca(H.in(p),R),1.346f-p.y,.02f);},[](V p,V n){V q=H.in(p);if(len(q)<.42&&q.y>-.30)return corPele(q,n,R);return R.pele;}});
 P.push_back({"pele","pele",V(-.24,1.02,-.18),V(.24,1.52,.20),.0050,[](V p){return smin(ell(p,V(0,1.18,.0),V(.178,.17,.122)),cap(p,V(0,1.30,-.012),V(0,1.425,-.010),.072f,.067f),.06f);},cm});
 olhosP(P,R,H,0x1c110b,0x2c1a10,.0145,.014,.016);
 // cabelo castanho-escuro, comprido até o pescoço, com uma tira de pano na testa
 static Mechas cb;if(cb.c.empty()){cb.k=.0072f;topoH(cb,.010f,.0262f,.006f,-.020f);nucaH(cb,-.070f,-.275f,.016f,.0252f,.014f,3,66);}
 static auto tir=[](V q){V f(q.x,q.y-.150f-.30f*(q.z-.10f),q.z+.022f);return f;};
 P.push_back({"cabelog","cabelo",V(-.38,1.26,-.38),V(.38,2.02,.36),.0044,[](V p){return cabH(H.in(p),cb,-.21f);},[](V p,V n){return mix(hex(0x1f110a),hex(0x6b4128),cl(.06f+.54f*cb.tom(H.in(p))+.36f*n.y));}});
 static F tira=[](V p){V q=H.in(p);if(len(q)>.42f)return len(q)-.34f;V f=tir(q);float a=atan2f(f.x,f.z);float s=min(cabH(q,cb,-.21f),ell(q,V(0,.035,-.02),V(.224,.234,.234)));float l=fabsf(s-.006f)-.0095f+.0016f*sinf(f.y*210+a*3);float d=smax(l,fabsf(f.y)-.0190f,.005f);return d*.85f;};
 P.push_back({"jctira","pano",V(-.34,1.60,-.34),V(.34,1.90,.34),.0038,tira,[](V p,V n){return mix(hex(0x2c4a6e),hex(0x54779f),cl(.5f+.6f*fbm(p*24.f)+.2f*n.y));}});
 // túnica clara, comprida, e manto azul-acinzentado nas costas
 static Saia T;T.rx={{.055,.322},{.45,.280},{.93,.202},{1.12,.220},{1.25,.212},{1.33,.156},{1.40,.102}};T.rz={{.055,.288},{.45,.244},{.93,.166},{1.12,.176},{1.25,.156},{1.33,.126},{1.40,.097}};T.y0=.060;T.y1=1.380;
 T.dob=[](float th,float y){float w=th+.24f*sinf(2*th+2.1f)+.13f*sinf(3*th+.7f);return ss(.95,.35,y)*(.029f*prega(w,9,2.2f+y*1.1f)+.011f*prega(w,15,1.f-y*2.f))+.007f*ss(.96,1.1,y)*ss(1.34,1.2,y)*prega(w,9,y*4);};
 static auto gol=[](V p){V g(p.x,(p.y-1.400f)*.9f,p.z-.045f);return len(g)-.090f;};
 static F tun=[](V p){float d=T.d(p);d=smax(d,-max(T.d(p,-.028f),p.y-.20f),.01);d=smax(d,-gol(p),.012);for(int s=-1;s<=1;s+=2)d=smin(d,sph(p,V(s*.196f,1.266f,0),.0790f),.04f);return d;};
 static C ct=[](V p,V n){return hex(0xe9d3a6)*(1+.11f*fbm(p*22.f));};static C cr=[](V,V){return hex(0x3a5c82);};
 P.push_back({"tunicag","pano",V(-.36,.03,-.34),V(.36,1.44,.36),.0052,tun,ct});
 P.push_back({"debrug","pano",V(-.36,.03,-.34),V(.36,1.44,.36),.0040,[](V p){float f=1e9;if(p.y<.34f){f=min(min(fabsf(p.y-.100f)-.0135f,fabsf(p.y-.136f)-.0042f),fabsf(p.y-.220f)-.0042f);float an=T.ang(p)*20.f/(2*M_PI);float u=(an-floorf(an)-.5f)*2*M_PI/20*pf(p.y,T.rx);f=min(f,((fabsf(u)*.85f+fabsf(p.y-.178f))-.0200f)*.8f);}if(p.y>1.2f)f=min(f,fabsf(gol(p)-.011f)-.0090f);return max(fabsf(tun(p))-.0050f,f);},cr});
 for(int k=0;k<2;k++){static Br*B[2]={&bD,&bE};string l=k?"e":"d";float x=k?1:-1;V a(x>0?.04:-.54,.90,-.16),b(x>0?.72:.10,1.60,.44);
  P.push_back({"ja"+l+"p","pele",a,b,.0037,[k](V p){return peleA(p,*B[k],.98f);},cm});
  P.push_back({"js"+l+"m","pano",a,b,.0050,[k](V p){return mangaC(p,*B[k],.0850f,.0740f,.006f,k*2+1.f);},ct});
  P.push_back({"ja"+l+"m","pano",a,b,.0050,[k](V p){return mangaA(p,*B[k],.50f,.0730f,.0870f,.036f,.005f,k*2+2.f);},ct});
  P.push_back({"ja"+l+"b","pano",a,b,.0040,[k](V p){return max(fabsf(mangaA(p,*B[k],.50f,.0730f,.0870f,.036f,.005f,k*2+2.f))-.0050f,fabsf(cortA(p,*B[k],.50f)+.019f)-.0105f);},cr});}
 P.push_back({"cintog","couro",V(-.28,.84,-.24),V(.28,1.02,.26),.0040,[](V p){float th=T.ang(p);float y=p.y-.930f-.008f*sinf(th);float d=smax(fabsf(T.d(p,.018f))-.0095f,fabsf(y)-.030f,.006f);return d*.82f;},[](V p,V){return hex(0x6d3a1c)*(1+.22f*fbm(p*26.f));}});
 static Saia W;W.rx={{.20,.372},{.55,.322},{.93,.262},{1.15,.266},{1.28,.252},{1.36,.176},{1.42,.118}};W.rz={{.20,.338},{.55,.286},{.93,.216},{1.15,.206},{1.28,.180},{1.36,.146},{1.42,.112}};W.y0=.20;W.y1=1.400;
 W.dob=[](float th,float y){float w=th+.22f*sinf(2*th+.9f);return ss(1.25,.45,y)*(.026f*prega(w,11,.5f+y*1.3f)+.009f*prega(w,19,2.f-y*2.f));};
 static auto bei=[](V p){float a=fabsf(W.ang(p));float lim=mix(1.62f,1.04f,ss(.95f,1.30f,p.y));return (lim-a)*pf(p.y,W.rx);};
 static F man=[](V p){float s=W.d(p);float d=smax(fabsf(s)-.0115f,bei(p),.010f);d=smax(d,max(.225f+.010f*sinf(4*W.ang(p))-p.y,-(gol(p)-.020f)),.010f);return smax(d,-min(cap(p,oD+V(-.02f,-.02f,.02f),cD+V(-.02f,0,.02f),.104f,.098f),cap(p,oE+V(.02f,-.02f,.02f),cE+V(.02f,0,.02f),.104f,.098f)),.012f)*.84f;};
 P.push_back({"mantog","pano",V(-.42,.17,-.40),V(.42,1.45,.24),.0052,man,[](V p,V n){return mix(hex(0x2f4d70),hex(0x54769b),cl(.45f+.6f*fbm(p*18.f)+.25f*n.y));}});
 P.push_back({"mantogb","pano",V(-.42,.17,-.40),V(.42,1.45,.24),.0040,[](V p){float s=W.d(p);if(fabsf(s)>.05f)return fabsf(s)-.02f;float e=p.y-.225f-.010f*sinf(4*W.ang(p));float f=min(fabsf(bei(p)+.022f)-.0085f,fabsf(e-.034f)-.0110f);f=max(f,max(bei(p)+.006f,.006f-e));float d=max(fabsf(man(p))-.0045f,f);return d*.85f;},[](V,V){return hex(0xe9d3a0);}});
 // bolsa de couro no lado esquerdo, de onde sai a botija
 static M MO=rotm(V(.262f,.812f,.118f),62,0,-5);
 P.push_back({"bolsag","couro",V(.12,.68,-.04),V(.40,.98,.27),.0038,[](V p){V q=MO.in(p);float w=.080f+.014f*ss(.05f,-.06f,q.y);float d=box(q,V(w,.074,.032),.026f);float ab=smax(box(q-V(0,.022f,.010f),V(w+.006f,.056,.032),.020f),-(q.y+.030f-.55f*q.x*q.x*9),.006f);d=min(d,ab);d=smin(d,sph(q,V(0,-.030,.044),.0095f),.003f);for(int s=-1;s<=1;s+=2)d=min(d,box(q-V(s*.048f,.100f,-.006f),V(.0105f,.050f,.006f),.004f));return d*.9f;},[](V p,V){V q=MO.in(p);bool ab=q.y>-.026f+.55f*q.x*q.x*9&&q.z>.006f;if(len(q-V(0,-.030,.044))<.0135f)return hex(0xe0b050);return (ab?hex(0x7c4823):hex(0x9c6034))*(1+.22f*fbm(p*26.f));}});
 P.push_back({"couro","couro",V(-.20,-.01,.20),V(.20,.09,.40),.0042,[](V p){V a(fabsf(p.x),p.y,p.z);float d=ell(a,V(.092,.034,.284),V(.046,.030,.076));return smax(d,.010f-p.y,.006f);},[](V p,V){return hex(0x6f4526);}});
 // a pedra, em pé, com a base na origem; e o azeite que escorre do alto
 static const float PH=1.060f;
 static F ped=[](V p){float y=cl(p.y/PH);V q(p.x-.030f*sinf(y*2.6f+.3f),p.y-PH*.5f,p.z+.018f*sinf(y*3.4f));float d=box(q,V(mix(.205f,.150f,y*y),PH*.5f,mix(.140f,.112f,y)),.030f);
  struct Co{V n;float k;};static const Co co[]={{V(.62,.78,.10),.462},{V(-.80,.52,.20),.372},{V(.25,.45,.86),.300},{V(.95,.05,.32),.188},{V(-.55,.10,.83),.196},{V(-.96,-.10,-.20),.182},{V(.30,-.30,.90),.242},{V(.40,.70,-.60),.418},{V(-.35,.25,-.90),.215}};for(auto&c:co)d=smax(d,dot(q,nor(c.n))-c.k,.018f);
  d+=.026f*fbm(p*V(7,5,7)+V(4,1,2),4)+.007f*fbm(p*24.f,2);return d;};
 P.push_back({"so_coluna","chao",V(-.28,-.05,-.22),V(.28,1.16,.22),.0052,[](V p){return ped(p)*.80f;},[](V p,V n){V c=mix(hex(0x7d6f5c),hex(0xcdbb9a),cl(.42f+1.0f*fbm(p*V(9,8,9),4)+.28f*n.y));return mix(c,hex(0x8c9a5e),ss(.25f,.02f,p.y+.10f*nz(p*9.f))*.35f);}});
 static auto fio=[](V p){float a=atan2f(p.x,p.z)+.22f*sinf(p.y*11+p.x*9);float u=a*11/(2*M_PI);int i=floorf(u);float f=u-i-.5f;float h=.03f+.56f*powf(hsh((i+11)*3.7f+2),2.2f);float lw=.24f+.20f*hsh((i+11)*5.1f),q=fabsf(f)/lw;float w=q<1?sqrtf(1-q*q):-.5f*min(q-1,1.f);return h*w-.030f;};
 P.push_back({"so_azeite","gema",V(-.26,.40,-.20),V(.26,1.16,.20),.0042,[](V p){float s=ped(p);if(s>.05f)return s-.02f;float y=PH-p.y+.25f*fabsf(p.x)*0;float d=smax(s-.0085f,(y-.085f-max(fio(p),0.f))*.55f,.010f);return smax(d,-s-.030f,.004f)*.8f;},[](V p,V n){return mix(hex(0x8a5410),hex(0xe0a22c),cl(.40f+.40f*n.y+.3f*fbm(p*12.f)));}});
 // botija de azeite, na origem: a boca para +y
 P.push_back({"so_jarro","chao",V(-.14,-.13,-.11),V(.14,.24,.11),.0034,[](V p){p=p*(1/1.2f);float r=len(V(p.x,0,p.z));static const K J={{-.085,.030},{-.070,.050},{-.020,.0665},{.030,.056},{.068,.026},{.100,.0185},{.128,.0215},{.142,.0320}};float pr=pf(cl(p.y,-.085f,.142f),J);float d=smax((r-pr)*.82f,max(-.084f-p.y,p.y-.142f),.006f);d=smax(d,-max((r-max(pr-.0095f,.008f))*.82f,.02f-p.y),.003f);Chain c=curva({V(.024,.104,0),V(.062,.108,0),V(.074,.070,0),V(.058,.026,0)},.0085,.0080,.0085,12);d=smin(d,c.d(p),.006f);return d*1.12f;},[](V p,V n){return mix(hex(0x9c4a26),hex(0xd07a48),cl(.5f+.5f*fbm(p*18.f)+.25f*n.y));}});
 // lugar da botija na mão e a direção da boca
 static V JC=bE.m.out(V(-.004f,.066f,.078f)*1.05f),JD=nor(V(-.34,-.94,.04));
 // chão pedregoso de Betel, com o bordão e a trouxa de viagem
 static const V BX(.100f,0,0);static auto alt=[](V q){return .050f*expf(-(powf((q.x+.50f)/.34f,2)+powf((q.z+.56f)/.26f,2)));};
 P.push_back({"base","chao",V(-.94,-.22,-1.04),V(1.14,.12,1.04),.0072,[](V p){V q=p-BX;return chaoH(q,.955f,2.9f,.180f,.002f+alt(q)+.008f*nz(q*V(5,0,5)))*.84f;},[](V p,V n){V q=p-BX;V c=mix(hex(0xb5a383),hex(0xe9dcbf),cl(.45f+.8f*fbm(p*V(7,7,7),4)+.15f*n.y));V g=mix(hex(0x7f9450),hex(0xbccb80),cl(.5f+.8f*fbm(p*V(9,9,9))));c=mix(c,g,ss(.05f,.28f,fbm(p*V(3.4,3.4,3.4)+V(2,0,7),3)+.08f)*.85f);V t=mix(hex(0x7d664a),hex(0xb89a72),cl(.45f+.8f*fbm(p*V(7,14,7))));return mix(t,c,ss(-.048f,-.018f,q.y-alt(q)*.8f+.010f*nz(p*20.f)));}});
 struct Pq{V c,h;float a,s;};static vector<Pq>pq={{V(-.500,.150,-.520),V(.170,.170,.120),22,1},{V(-.255,.095,-.640),V(.110,.090,.090),-16,2},{V(-.660,.070,-.300),V(.085,.075,.075),40,3},{V(.50,.050,-.62),V(.110,.060,.080),12,4},{V(.86,.030,.20),V(.060,.045,.055),-30,5},{V(.72,.020,.52),V(.050,.034,.042),10,6},{V(-.40,.025,.56),V(.060,.040,.050),35,7},{V(-.58,.018,.34),V(.036,.026,.032),-8,8},{V(.10,.016,.74),V(.040,.026,.034),18,9}};
 P.push_back({"ch_pedras","chao",V(-.84,-.05,-.84),V(1.0,.40,.84),.0052,[](V p){float d=1e9;for(auto&k:pq){float l=len(p-k.c)-.24f;if(l>d)continue;d=min(d,l>.05f?l:pedraP(p,k.c,k.h,k.a,k.s));}return d*.84f;},[](V p,V n){return mix(hex(0x968c7c),hex(0xe4dac4),cl(.38f+.8f*fbm(p*12.f,4)+.32f*n.y));}});
 static Chain bo=curva({V(-.700,-.01,-.120),V(-.640,.40,-.250),V(-.565,.90,-.385),V(-.520,1.20,-.475)},.0175,.0185,.0220,24);
 P.push_back({"ch_bordao","madeira",V(-.78,-.04,-.58),V(-.44,1.30,-.06),.0042,[](V p){float d=bo.d(p);V t=bo.p.back();d=smin(d,ell(p,t,V(.030,.036,.030)),.014f);return (d+.0026f*fbm(p*V(34,9,34),3))*.85f;},[](V p,V){return mix(hex(0x6a4224),hex(0xb58350),cl(.5f+.85f*fbm(p*V(40,7,40))));}});
 static const V TX(-.335f,.095f,-.395f);
 P.push_back({"ch_trouxa","pano",V(-.54,-.02,-.58),V(-.12,.30,-.20),.0046,[](V p){V q=p-TX;float a=atan2f(q.z,q.x);float d=ell(q,V(0,-.006,0),V(.150,.100,.122))+.005f*sinf(a*9+q.y*16)*ss(.02f,.09f,q.y);d=smin(d,ell(q,V(0,.100,0),V(.038,.026,.034)),.022f);for(int i=0;i<4;i++){float g=i*1.57f+.6f;Chain c=curva({V(0,.108,0),V(.050*cosf(g),.140,.050*sinf(g)),V(.090*cosf(g),.118,.090*sinf(g))},.013,.023,.008,6);d=smin(d,c.d(q),.010f);}return max(d,-p.y+.002f)*.82f;},[](V p,V n){V q=p-TX;float a=atan2f(q.z,q.x);return mix(hex(0xa8642c),hex(0xdca35a),cl(.45f+.5f*fbm(p*20.f)+.25f*n.y+.0f*a));}});
 static Cap ca;static vector<V>fl;if(ca.c.empty())for(int i=0;i<64;i++){float a=hsh(i*1.9f+5)*6.283f,r=.40f+.50f*sqrtf(hsh(i*3.7f+4));V b=BX+V(r*cosf(a),0,r*sinf(a));if((fabsf(b.x)<.36f&&fabsf(b.z)<.38f)||len(b-V(.455,0,.19))<.26f||len(b-TX*V(1,0,1))<.20f)continue;bool no=false;for(auto&k:pq)if(len((b-k.c)*V(1,0,1))<k.h.x*1.15f)no=true;if(no)continue;b.y=alt(b-BX);for(int j=0;j<4;j++){float g=j*1.7f+i;V t=b+V(.030f*cosf(g),.050f+.045f*hsh(i*5.f+j),.030f*sinf(g));ca.c.push_back(curva({b-V(0,.01,0),mix(b,t,.5f)+V(0,.010f,0),t},.0070,.0055,.0018,4));if(j==0&&i%3==0)fl.push_back(t+V(0,.008f,0));}}
 P.push_back({"capim","chao",V(-.90,-.02,-.98),V(1.10,.22,.98),.0036,[](V p){float d=ca.d(p);for(auto&f:fl)d=min(d,ell(p,f,V(.0150,.0085,.0150)));return d;},[](V p,V){for(auto&f:fl)if(len(p-f)<.0165f)return len(V(p.x-f.x,0,p.z-f.z))<.0055f?hex(0xf3c23c):hex(0xfffaf0);return mix(hex(0x6c7d34),hex(0xb2c76a),cl(.45f+.45f*nz(p*40.f)));}});
 char b[700];snprintf(b,700,",\"betel\":{\"p\":[0.455,0.0,0.190],\"h\":%f,\"j\":[%f,%f,%f],\"d\":[%f,%f,%f],\"bx\":0.100},\"poe\":{\"so_coluna\":[0.455,0.0,0.190,0,1,0],\"so_azeite\":[0.455,0.0,0.190,0,1,0],\"so_jarro\":[%f,%f,%f,%f,%f,%f]},\"joelho\":[0.420,-0.020,0.100]",PH,JC.x,JC.y,JC.z,JD.x,JD.y,JD.z,JC.x,JC.y,JC.z,JD.x,JD.y,JD.z);string x=b;
 x+=rigJ(bD,bE,",\"c\":[0.0,1.385,-0.010],\"cn\":[\"jcpele\",\"pisca\",\"piscac\",\"cilios\",\"sobr\",\"cabelog\",\"jctira\"]");meta=metaJ(R,H,"#52613a",x.c_str());return P;}
