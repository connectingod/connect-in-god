#include "comum.h"
// Abraão: olha para o céu e conta as estrelas (Gn 15:5), a outra mão no peito; areia (Gn 22:17) e altar de pedras (Gn 12:8)
vector<Parte> abraao(string&meta){vector<Parte>P;
 static Rosto R;R.velho=.80;R.pele=hex(0xa06a45);R.labio=hex(0x96574a);R.iris=hex(0x4a3018);R.palp=.17;R.sorri=1.0;R.maxi=1.0;R.olharx=-.13;R.olhary=.22;
 static M H=rotm(V(-.012,1.675,.020),-13,-13,6);
 static V oD(-.215,1.300,-.005),cD(-.445,1.290,.050),pD(-.505,1.550,.125);static M mD;mD.o=pD;mD.y=nor(V(-.20,1,.14));mD.z=nor(V(.55,.10,1)-mD.y*dot(mD.y,V(.55,.10,1)));mD.x=cross(mD.y,mD.z);
 static V oE(.215,1.300,-.005),cE(.405,1.045,.060),pE(.200,1.105,.262);static M mE;mE.o=pE;mE.y=nor(V(-.93,.36,.06));mE.z=nor(V(-.05,.05,-1)-mE.y*dot(mE.y,V(-.05,.05,-1)));mE.x=cross(mE.y,mE.z);
 static Mao fD{1.15,1.40,.95,.95,.03,1.10,.05},fE{.10,.16,.12,.10,.05,1.10};
 static M pe1=rotm(V(.115,.026,.215),15,0,0),pe2=rotm(V(-.115,.026,.200),-15,0,0);
 static F pele=[](V p){float d=cabeca(H.in(p),R);d=min(d,min(bracoP(p,mix(oD,cD,.4f),cD,pD,mD,fD,-1,1.0),bracoP(p,mix(oE,cE,.4f),cE,pE,mE,fE,1,1.0)));return min(d,min(pe(pe1.in(p)),pe(pe2.in(p))));};
 P.push_back({"pele","pele",V(-.72,0,-.32),V(.60,2.0,.58),.0042,pele,[](V p,V n){V q=H.in(p);if(len(q)<.42&&q.y>-.30)return corPele(q,n,R);V c=R.pele;V v(c.x*1.05,c.y*.74,c.z*.64);float pal=0;{V w=mD.in(p);pal=ss(.0,.012,w.z)*ss(-.01,.03,w.y);}return mix(c,V(c.x*1.22,c.y*1.05,c.z*1.0),pal*.6f)*(1+.08f*fbm(p*25.f))+(v-c)*(.35f*ss(.08,.03,len(p-cD)));}});
 olhosP(P,R,H,0x2f2620,0x6d655d,.0150,.026,.024);
 // barba grisalha, comprida média, mechas largas
 static Mechas bb;if(bb.c.empty()){bb.k=.0075;for(int c=0;c<3;c++){int N=c==2?9:17;for(int i=0;i<=N;i++){float u=2.f*i/N-1+(c==1?1.f/N:0);if(fabsf(u)>1)continue;float a=u*(c==2?44:84)*M_PI/180;float au=fabsf(u);V r0(.194f*sinf(a),-.182f+.215f*powf(au,2.1f)+(c==1?.030f:0),.010f+.160f*cosf(a)-.02f*au);if(c==2)r0=V(.080f*sinf(a)*1.2f,-.166f+.012f*au,.198f-.05f*au*au);
    float lg=-.435f+.16f*powf(au,1.6f)+.035f*hsh(i*3.7f+c*5);V t(.115f*u,lg,.190f-.060f*au+.015f*(c==2));V m1=mix(r0,t,.36)+V(.034f*u,0,.044f*(1-.5f*au)),m2=mix(r0,t,.72)+V(.030f*u,0,.030f);
    bb.c.push_back(curva({r0,m1,m2,t+V(-.010f*u,-.012f,-.012f)},.021f,.026f,.0075f,20,.013f,11.f+3*hsh(i*1.3f+c),i*2.1f+c));}}
   for(int s=-1;s<=1;s+=2)for(int i=0;i<5;i++){float o=i/4.f;bb.c.push_back(curva({V(s*(.006f+.004f*i),-.080f-.006f*i,.226f-.003f*i),V(s*(.046f+.008f*o),-.095f-.012f*o,.215f+.004f*o),V(s*(.090f+.014f*o),-.135f-.014f*o,.190f),V(s*(.112f+.014f*o),-.190f-.030f*o,.182f)},.0110f,.0145f,.0045f,16,.004f,8,i));}}
  static F barba=[](V p){V q=H.in(p);float l=len(q-V(0,-.20f,.10f));if(l>.44f)return l-.36f;float d=ell(q,V(0,-.245,.115),V(.130,.120,.080));d=smax(d,q.y+.185f,.03);return bb.d(q,d);};
 P.push_back({"barba","cabelo",V(-.34,1.14,-.10),V(.32,1.86,.42),.0040,barba,[](V p,V n){V q=H.in(p);float t=bb.tom(q);float br=ss(.10,.0,fabsf(q.x))*ss(-.17,-.24,q.y);V c=mix(hex(0x4d453e),hex(0xa39a8f),cl(.08f+.75f*t+.25f*n.y));return mix(c,hex(0xe0d9ce),br*.75f);}});
 // pano da cabeça com cordão
 static Saia D;D.rx={{-.66,.330},{-.48,.318},{-.34,.284},{-.20,.262},{-.05,.252},{.08,.246}};D.rz={{-.66,.245},{-.48,.232},{-.34,.222},{-.20,.238},{-.05,.250},{.08,.246}};D.oz={{-.66,-.095},{-.40,-.075},{-.20,-.045},{.08,-.030}};D.y0=-.60;D.y1=.075;
 D.dob=[](float th,float y){float w=th+.18f*sinf(2*th+1.f);return ss(.0,-.45,y)*(.030f*prega(w,11,.6f+y*3)+.010f*prega(w,17,y*5));};
 static F lencoO=[](V q){float e=ell(q,V(0,.040,-.030),V(.257,.262,.262));float topo=smax(e,.0f-q.y,.02f);return smin(topo,D.d(q),.012);};
 static F lenco=[](V p){V q=H.in(p);float l=len(q-V(0,-.15f,-.05f));if(l>.66f)return l-.58f;float o=lencoO(q);float ab=(q.z-mix(-.045f,.120f,ss(-.30,.20,q.y)));
   float a=fabsf(atan2f(q.x,q.z+.04f));float ang=(1.30f-a)*.235f;(void)ab;float f=min(.150f-.55f*q.x*q.x-q.y,max(ang,q.z-.050f));
   float d=smax(o,f,.012f);float in=min(ell(q,V(0,.040,-.030),V(.240,.246,.246)),max(D.d(q,-.017f),q.y-.02f));d=smax(d,-in,.008f);return d*.85f;};
 P.push_back({"lenco","pano",V(-.52,.94,-.50),V(.46,2.04,.42),.0050,lenco,[](V p,V n){return hex(0xf0e4cb)*(1+.09f*fbm(p*20.f));}});
 P.push_back({"cordao","couro",V(-.40,1.55,-.42),V(.40,2.04,.40),.0036,[](V p){V q=H.in(p);float e=ell(q,V(0,.040,-.030),V(.257,.262,.262));float a=atan2f(q.x,q.z);float d=1e9;for(int k=0;k<2;k++){float y=q.y-(.176f+.027f*k)-.10f*(q.z-.10f)*.55f;d=min(d,len(V(e-.007f,y,0))-.0140f+.0022f*sinf(a*52+atan2f(y,e)*2));}return d*.8f;},[](V,V){return hex(0x8a3f24);}});
 // túnica clara até os pés
 static Saia T;T.rx={{.0,.350},{.45,.288},{.93,.216},{1.15,.226},{1.28,.212},{1.36,.150},{1.42,.100}};T.rz={{.0,.310},{.45,.252},{.93,.176},{1.15,.180},{1.28,.158},{1.36,.125},{1.42,.098}};T.y0=.040;T.y1=1.415;
 T.dob=[](float th,float y){float w=th+.25f*sinf(2*th+1.9f)+.15f*sinf(3*th+.4f);float b=ss(.96,.25,y);return b*(.030f*prega(w,9,2.6f+y*.9f)+.012f*prega(w,15,1.f-y*1.6f))+.013f*ss(.95,1.10,y)*ss(1.36,1.2,y)*prega(w,9,y*4+1);};
 static V n1=nor(pD-cD),n2=nor(pE-cE);
 static F mgD=[](V p){V c2=mix(cD,pD,.30f);return mangaS(p,oD,mix(oD,cD,.55f),mix(oD,cD,1.05f)+V(0,-.01,0),.092,.092,.104,.12,.008,1);};
 static V nd=nor(cD-oD);static F ctD=[](V p){return dot(p-mix(oD,cD,.98f),nd);};
 static F tun=[](V p){float d=T.d(p);d=smax(d,-max(T.d(p,-.03f),p.y-.12f),.01);float c=ctD(p);float a=smax(mgD(p),c,.012);a=smax(a,-max(mgD(p)+.015f,-c-.12f),.006);float b=mangaS(p,oE,cE,mix(cE,pE,.72),.080,.064,.056,.0,.005,2);b=smax(b,dot(p-mix(cE,pE,.72),n2),.012);V g(p.x,(p.y-1.440f)*.9f,p.z-.050f);d=smax(d,-(len(g)-.090f),.012);return smin(d,min(a,b),.04);};
 P.push_back({"tunica","pano",V(-.66,.0,-.38),V(.56,1.50,.40),.0056,tun,[](V p,V n){return hex(0xeadcbf)*(1+.09f*fbm(p*22.f));}});
 P.push_back({"debrum","pano",V(-.66,.02,-.38),V(.40,1.50,.40),.0042,[](V p){float f=1e9;if(p.y<.3f)f=min(fabsf(p.y-.105f)-.016f,fabsf(p.y-.140f)-.0045f);if(len(p-cD)<.24f)f=min(f,min(fabsf(ctD(p)+.026f)-.013f,fabsf(ctD(p)+.054f)-.0045f));float dg=len(V(p.x,(p.y-1.440f)*.9f,p.z-.050f))-.090f;if(p.y>1.2f)f=min(f,fabsf(dg-.013f)-.0100f);return max(fabsf(tun(p))-.0050f,f);},[](V,V){return hex(0xb5532d);}});
 // cinto listrado
 P.push_back({"cinto","pano",V(-.30,.80,-.26),V(.30,1.06,.32),.0044,[](V p){float th=T.ang(p);float y=p.y-.935f-.014f*sinf(th+.6f);float d=max(T.d(p,.020f+.006f*sinf(y*150+th*2)),fabsf(y)-.055f);return smax(d,-T.d(p,-.004),.004)*.85f;},[](V p,V){float th=T.ang(p);float y=p.y-.935f-.014f*sinf(th+.6f);return fabsf(y)<.014f?hex(0xe0a93f):hex(0xb5532d);}});
 // manta de lã jogada sobre o ombro esquerdo, em diagonal
 static Saia N;N.rx={{.20,.392},{.45,.352},{.93,.274},{1.15,.272},{1.28,.250},{1.36,.182},{1.43,.130}};N.rz={{.20,.350},{.45,.312},{.93,.232},{1.15,.226},{1.28,.194},{1.36,.152},{1.43,.122}};N.y0=.20;N.y1=1.440;
 N.dob=[](float th,float y){float w=th+.22f*sinf(2*th+2.4f)+.12f*sinf(3*th+1.3f);float b=ss(1.25,.30,y);return b*(.034f*prega(w,8,.7f+y*.8f)+.012f*prega(w,14,y*1.7f));};
 static auto diag=[](V p){return p.y-(1.130f+1.10f*p.x+.35f*max(p.x-.05f,0.f)+.012f*sinf(p.x*26+p.z*9));};
 static F mgE=[](V p){return mangaS(p,oE+V(-.02,.014,0),cE,mix(cE,pE,.50),.108,.098,.104,.12,.009,2.4);};static F ctE=[](V p){return dot(p-mix(cE,pE,.46),n2);};
 static F manta=[](V p){float d=max(N.d(p),-N.d(p,-.024f));float e=diag(p);d=smax(d,e*.62f,.014);float rl=len(V(N.d(p)-.004f,(e+.030f)*.66f,0))-.030f-.006f*sinf((p.x*2+p.z)*34);rl=max(rl,-(1.45f-p.y));rl=max(rl,p.y-1.44f);d=smin(d,rl,.018f);float c=ctE(p);float b=smax(mgE(p),c,.012);b=smax(b,-max(mgE(p)+.016f,-c-.13f),.006);b=smax(b,-N.d(p,-.024f),.01);return smin(d,b,.05);};
 static V CA=hex(0x7a4a2c);
 P.push_back({"manto","pano",V(-.48,.16,-.44),V(.62,1.52,.46),.0056,manta,[](V p,V n){return CA*(1+.15f*fbm(p*20.f));}});
 P.push_back({"listras","pano",V(-.48,.16,-.44),V(.62,1.52,.46),.0046,[](V p){float a=N.ang(p);float f=1e9;float c=ctE(p);float me=mgE(p);bool man=me<N.d(p);if(!man&&me>.035f){float u=a*9/(2*M_PI);u=(u-floorf(u)-.5f)*2*M_PI/9*pf(p.y,N.rx);f=min(fabsf(u)-.024f,fabsf(fabsf(u)-.044f)-.0058f);f=max(f,diag(p)*.62f+.075f);}else if(man&&len(p-mix(cE,pE,.35))<.26f)f=min(fabsf(c+.045f)-.020f,fabsf(fabsf(c+.045f)-.036f)-.0052f);float d=max(fabsf(manta(p))-.0048f,f);return max(d,-N.d(p,-.012f));},[](V p,V){return hex(0xe6c48c);}});
 // franja da manta
 P.push_back({"franja","pano",V(-.48,.08,-.44),V(.48,.26,.44),.0040,[](V p){float a=N.ang(p);V q(p.x,.215f,p.z);float s=N.d(q,-.012f);float u=a*64/(2*M_PI);u=(u-floorf(u)-.5f)*2*M_PI/64*pf(.21f,N.rx);float r=.0085f+.0045f*ss(.165,.130,p.y);return max(len(V(u,s,0))-r,max(p.y-.225f,.115f+.012f*sinf(floorf(a*64/(2*M_PI))*2.3f)-p.y))*.8f;},[](V,V){return hex(0xe6c48c);}});
 P.push_back({"couro","couro",V(-.26,-.0,.08),V(.26,.14,.46),.0044,[](V p){float d=1e9;for(auto&f:{pe1,pe2}){V w=f.in(p);d=min(d,min(sola(w),tiras(w)));}return d;},[](V p,V){return hex(0x5f3b22)*(1+.2f*fbm(p*30.f));}});
 // areia com ondas do vento
 static auto areia=[](V p){float a=p.x*.94f+p.z*.34f;float w=a*30+1.6f*nz(p*V(3.2,0,3.2))+.8f*sinf(p.z*5);float s=.5f+.5f*sinf(w);return .013f*powf(s,1.6f)+.030f*nz(p*V(2.1,0,2.1)+V(3,0,1));};
 P.push_back({"base","chao",V(-.74,-.20,-.74),V(.74,.09,.74),.0066,[](V p){float a=atan2f(p.z,p.x),r=sqrtf(p.x*p.x+p.z*p.z);float R0=.655f+.012f*sinf(5*a+1)+.008f*sinf(9*a+2);float topo=p.y-.012f-areia(p)*ss(.66,.55,r);float d=smax(max(r-R0,-p.y-.168f),topo*.85f,.045f);if(p.y<-.03f)d+=.0032f*sinf(p.y*150+3*nz(p*4.f))*ss(-.03,-.06,p.y);return d*.85f;},[](V p,V n){V c=mix(hex(0xc58f55),hex(0xf0cd92),cl(.45f+.5f*n.y+.4f*fbm(p*8.f)));if(p.y<-.03f)c=mix(c,mix(hex(0xa8703f),hex(0xe3b376),.5f+.5f*sinf(p.y*150+3*nz(p*4.f))),ss(-.03,-.06,p.y));return c*(1+.10f*nz(p*120.f));}});
 // altar de pedras sem lavrar
 struct Pd{V c,h;float a,s;};static const Pd al[]={{V(.415,.060,.090),V(.085,.052,.070),12,1},{V(.545,.055,.165),V(.060,.046,.070),-30,2},{V(.420,.058,.245),V(.080,.050,.062),-8,3},{V(.545,.056,.010),V(.052,.046,.060),24,4},{V(.440,.150,.120),V(.072,.044,.066),-14,5},{V(.525,.146,.200),V(.058,.042,.060),22,6},{V(.430,.148,.235),V(.050,.040,.048),4,7},{V(.525,.148,.070),V(.046,.042,.050),-10,2.4},{V(.480,.222,.150),V(.105,.028,.098),9,5.5}};
 P.push_back({"altar","chao",V(.28,-.03,-.10),V(.68,.32,.36),.0044,[](V p){float d=1e9;for(auto&k:al){float l=len(p-k.c)-.16f;if(l>d)continue;d=min(d,l>.05f?l:pedraP(p,k.c,k.h,k.a,k.s));}return d*.85f;},[](V p,V n){int j=0;float m=1e9;int i=0;for(auto&k:al){float l=pedraP(p,k.c,k.h,k.a,k.s);if(l<m){m=l;j=i;}i++;}V c=mix(hex(0x8f8577),hex(0xc9bda9),cl(hsh(j*3.7f)*.7f+.35f*n.y));return c*(1+.25f*fbm(p*22.f));}});
 // tufos de capim seco
 static vector<Chain>cp;if(cp.empty())for(V b:{V(-.50,.0,.20),V(-.36,.0,.46),V(.10,.0,-.52),V(-.40,.0,-.32)})for(int j=0;j<9;j++){float q=j*2.4f+b.x*9;float h=.07f+.07f*hsh(j*3.f+b.z*7);V t=b+V(cosf(q)*.06f,h,sinf(q)*.06f);cp.push_back(curva({b+V(cosf(q)*.010f,-.02f,sinf(q)*.010f),mix(b,t,.5f)+V(0,.018f,0),t},.0066,.0052,.0016,5));}
 P.push_back({"capim","chao",V(-.64,-.04,-.64),V(.24,.18,.58),.0038,[](V p){float d=1e9;for(auto&c:cp){float b=c.bb(p);if(b<d)d=min(d,max(b,0.f)>.03f?b:c.d(p));}return d;},[](V p,V){return mix(hex(0x8d7a3c),hex(0xd9c67a),cl(p.y*9+.3f*nz(p*20.f)));}});
 meta=metaJ(R,H,"#5a3a1e",",\"ceu\":1");return P;}
