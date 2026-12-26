#include "roupa.h"
#include "boneco.h"
vector<Parte> davi(string&meta){vector<Parte>P;
 static Rosto R;R.jovem=.9;R.fem=.12;R.pele=hex(0xd9a27c);R.labio=hex(0xb9695a);R.sarda=.85;R.iris=hex(0x6b4a22);R.palp=.17;R.sorri=1.0;R.maxi=.95;R.olharx=.10;R.olhary=.10;
 static M H=rotm(V(.012,1.668,.03),14,-4,-5);
 // braços
 static V oD(-.195,1.300,-.005),cD(-.425,1.375,.030),pD(-.505,1.620,.085);static M mD=frame(pD,V(-.12,1,.12),V(.35,.0,1));
 static V oE(.195,1.300,.000),cE(.395,1.150,.085),pE(.500,1.235,.300);static M mE=frame(pE,V(.30,.28,1),V(-.1,-1,.25));
 static Mao fD{1.25,1.45,1.0,.95,.02,1.06},aE{.10,.16,.12,.05,.16,1.06};
 // braço direito com juntas (26/12/2026): solta a pedra da funda
 static Br BD{oD,cD,pD,mD,fD,1},BE{oE,cE,pE,mE,aE,-1};
 // pernas
 static V qE(.085,.80,.01),jE(.120,.440,.150),tE(.135,.085,.150);static V qD(-.085,.80,-.01),jD(-.115,.430,-.010),tD(-.150,.085,-.165);
 static M fE=rotm(V(.135,.012,.140),14,0,0),fDi=rotm(V(-.150,.012,-.165),-24,0,0);
 static F pele=[](V p){float d=cabeca(H.in(p),R);d=min(d,1e9f);
  auto braco=[&](V o,V c,V w,const M&m,const Mao&h,float lado){float b=smin(cap(p,o,c,.056,.047),cap(p,c,w,.047,.032),.03);b=smin(b,sph(p,mix(o,c,.55)+V(0,.006,0),.052),.03);return smin(b,mao(m.in(p),h,lado),.03);};
  d=min(d,braco(oE,cE,pE,mE,aE,-1));
  auto perna=[&](V q,V j,V t){float a=smin(cap(p,q,j,.088,.056),cap(p,j,t,.054,.036),.03);V pa=mix(j,t,.34)+V(0,0,-.022);a=smin(a,ell(p,pa,V(.050,.095,.050)),.03);return a;};
  float e=smin(perna(qE,jE,tE),pe(fE.in(p)),.03),r=smin(perna(qD,jD,tD),pe(fDi.in(p)),.03);return min(d,min(e,r));};
 P.push_back({"pele","pele",V(-.75,0,-.35),V(.75,2.0,.62),.0042,pele,[](V p,V n){V q=H.in(p);if(len(q)<.42&&q.y>-.30)return corPele(q,n,R);V c=R.pele;V v(c.x*1.02,c.y*.70,c.z*.60);float m=0;for(V k:{cE,jE,jD,cD})m=max(m,ss(.085,.03,len(p-k)));for(auto&f:{fE,fDi})m=max(m,ss(.06,.0,fabsf(f.in(p).z-.15))*.7f);return mix(c,v,m*.42f);}});
 {static auto corB=[](V p,V n){V c=R.pele;V v(c.x*1.02,c.y*.70,c.z*.60);return mix(c,v,ss(.085,.03,len(p-cD))*.42f);};
 P.push_back({"jsdp","pele",V(-.52,1.20,-.10),V(-.12,1.48,.14),.0042,[](V p){return smin(cap(p,oD,cD,.056,.047),sph(p,mix(oD,cD,.55)+V(0,.006,0),.052),.03);},corB});
 P.push_back({"jadp","pele",V(-.70,1.28,-.08),V(-.34,1.86,.26),.0042,[](V p){return smin(cap(p,cD,pD,.047,.032),mao(mD.in(p),fD,1),.03);},corB});}
 P.push_back({"pisca","pele",V(-.4,1.35,-.1),V(.4,2.0,.4),.0034,[](V p){return pisca(H.in(p),R);},[](V p,V n){V c=R.pele;return V(c.x*.93f,c.y*.82f,c.z*.76f);}});
 P.push_back({"piscac","escuro",V(-.4,1.35,-.1),V(.4,2.0,.4),.0026,[](V p){return piscaC(H.in(p),R);},[](V,V){return hex(0x2a1510);}});
 P.push_back({"cilios","escuro",V(-.4,1.4,-.2),V(.4,2.0,.4),.0024,[](V p){return cilios(H.in(p),R);},[](V,V){return hex(0x2a1510);}});
 // cabelo ruivo cacheado
 static Mechas cab;static vector<pair<V,V>>cx;static vector<float>cr;if(cx.empty()){const int N=250;for(int i=0;i<N;i++){float y=1-2*(i+.5f)/N,r=sqrtf(1-y*y),a=i*2.399963f;V n(r*cosf(a),y,r*sinf(a));V c=V(0,.035,-.022)+V(n.x*.236,n.y*.248,n.z*.246);
    float lim=n.z>.25f?mix(.112f,.176f,ss(.25,.85,n.z))+.018f*sinf(n.x*8+1):(n.z>-.15f?mix(-.055f,.118f,ss(-.15,.25,n.z)):-.215f);if(c.y<lim)continue;if(fabsf(c.x)>.185&&fabsf(c.z+.01)<.055&&c.y<.055)continue;
    float g=.043+.016*hsh(i*3.1f);c=c+n*(.012f*hsh(i*7.7f));cx.push_back({c,n});cr.push_back(g);}
    for(auto k:{V(-.105,.178,.176),V(-.045,.196,.196),V(.020,.166,.214),V(.066,.196,.192),V(.125,.168,.160),V(-.155,.140,.140),V(.172,.128,.120)}){cx.push_back({k,nor(k)});cr.push_back(.045);}}
 static F cabelo=[](V p){V q=H.in(p);float d=ell(q,V(0,.045,-.030),V(.228,.236,.236));d=smax(d,-(q.y-mix(-.20f,.178f,ss(-.12,.20,q.z))),.03);if(len(q)>.42)return len(q)-.36f;
  for(size_t i=0;i<cx.size();i++){V w=q-cx[i].first;float l=len(w)-cr[i];if(l>d+.03)continue;V n=cx[i].second;V u=nor(cross(n,V(.21,1,.33)));V v=cross(n,u);float a=atan2f(dot(w,v),dot(w,u)),ro=sqrtf(max(dot(w,w)-dot(w,n)*dot(w,n),0.f));l+=.0062f*sinf(a+ro*150.f*(i&1?1:-1)+i)*ss(0,.012,ro);d=smin(d,l*.8f,.010);}return d;};
 static V RU=hex(0x94401c);
 P.push_back({"cabelo","cabelo",V(-.42,1.42,-.40),V(.45,2.10,.42),.0044,cabelo,[](V p,V n){V q=H.in(p);float t=.5f+.5f*nz(q*38.f);return mix(RU*.62f,V(RU.x*1.35,RU.y*1.5,RU.z*1.5),cl(.25f+.5f*t+.3f*n.y));}});
 P.push_back({"sobr","cabelo",V(-.4,1.6,-.1),V(.4,2.0,.4),.0026,[](V p){return sobr(H.in(p),R,.0125,.012,.020);},[](V,V){return RU*.62f;}});
 // túnica
 static Saia T;T.rx={{.50,.300},{.70,.258},{.94,.182},{1.10,.205},{1.24,.214},{1.32,.176},{1.40,.098}};T.rz={{.50,.268},{.70,.218},{.94,.142},{1.10,.160},{1.24,.152},{1.32,.128},{1.40,.092}};T.oz={{.50,.0},{.94,0},{1.4,-.005}};T.y0=.50;T.y1=1.395;
 T.dob=[](float th,float y){float w=th+.28f*sinf(2*th+.8f)+.16f*sinf(3*th+2.f);float b=ss(.96,.55,y);float c=ss(.98,1.16,y)*ss(1.34,1.20,y);return b*(.030f*prega(w,8,1.1f+y*1.2f)+.014f*prega(w,13,2.f-y*2.f))+c*.010f*prega(w,9,.5f+y*5)+.006f*sinf(y*30+2*th)*ss(.80,.95,y)*ss(1.06,.95,y);};
 static F tun=[](V p){float d=T.d(p);float hem=.012f*sinf(3*T.ang(p)+1);d=smax(d,-(p.y-.515f-hem),.012);
  float oco=T.d(p,-.026);oco=max(oco,p.y-.62f);d=smax(d,-oco,.01);
  V g=V(p.x-.004,(p.y-1.415f)*.9f,p.z-.055f);d=smax(d,-(len(V(g.x,g.y,g.z*.9f))-.088f),.012);
  float s2=manga(p,oE+V(-.05,-.01,0),mix(oE,cE,.45),mix(oE,cE,.86),.082,.084,.096,.03,.006,2);
  V n2=nor(cE-oE);s2=smax(s2,dot(p-mix(oE,cE,.84),n2),.012);
  s2=smax(s2,-max(cap(p,mix(oE,cE,.6),cE+n2*.1f,.070,.082),-dot(p-mix(oE,cE,.70),n2)),.008);
  d=smin(d,sph(p,V(-.182,1.292,0),.0800f),.045f);return smin(d,s2,.045);};
 static F mgD=[](V p){V n1=nor(cD-oD);float s1=manga(p,oD+V(.0,-.004,0),mix(oD,cD,.45),mix(oD,cD,.86),.083,.084,.094,.02,.006,1);s1=smin(s1,sph(p,oD+V(.006,-.004,0),.086f),.03f);s1=smax(s1,dot(p-mix(oD,cD,.84),n1),.012);return smax(s1,-max(cap(p,mix(oD,cD,.6),cD+n1*.1f,.070,.080),-dot(p-mix(oD,cD,.70),n1)),.008);};
 static V AZ=hex(0x305a99),CR=hex(0xead9b4);
 static auto faixa=[](V p){float hem=.012f*sinf(3*T.ang(p)+1);float y=p.y-.515f-hem;bool corpo=fabsf(p.x)<.34&&p.y<.80;float f=1e9;if(corpo)f=min(fabsf(y-.046f)-.0165f,fabsf(y-.084f)-.0048f);float dg=len(V(p.x-.004,(p.y-1.415f)*.9f,(p.z-.055f)*.9f))-.088f;if(p.y>1.2)f=min(f,fabsf(dg-.014f)-.0105f);
   V n2=nor(cE-oE);float b=dot(p-mix(oE,cE,.84),n2);if(len(p-mix(oE,cE,.84))<.135f)f=min(f,fabsf(b+.022f)-.012f);return f;};
 P.push_back({"tunica","pano",V(-.50,.46,-.36),V(.50,1.48,.38),.0052,tun,[](V p,V n){return AZ*(1+.10f*fbm(p*22.f));}});
 P.push_back({"barra","pano",V(-.50,.46,-.36),V(.50,1.48,.38),.0044,[](V p){return smax(fabsf(tun(p))-.0052f,faixa(p),.004f);},[](V p,V n){return CR*(1+.08f*fbm(p*30.f));}});
 P.push_back({"jsdt","pano",V(-.54,1.10,-.20),V(-.06,1.54,.22),.0052,mgD,[](V p,V n){return AZ*(1+.10f*fbm(p*22.f));}});
 P.push_back({"jsdb","pano",V(-.54,1.10,-.20),V(-.20,1.54,.22),.0044,[](V p){float a=dot(p-mix(oD,cD,.84),nor(cD-oD));return smax(fabsf(mgD(p))-.0052f,fabsf(a+.022f)-.012f,.004f);},[](V p,V n){return CR*(1+.08f*fbm(p*30.f));}});
 // couro: cinto, alça, bolsa e sandálias
 static Chain alca=curva({V(-.105,1.395,-.01),V(-.075,1.335,.120),V(.020,1.180,.182),V(.120,1.030,.165),V(.205,.930,.085),V(.235,.870,.010)},.011,.011,.011,26),alc2=curva({V(-.105,1.395,-.01),V(-.080,1.330,-.135),V(.040,1.140,-.178),V(.160,.980,-.130),V(.235,.870,.000)},.011,.011,.011,22);
 static M bo=rotm(V(.268,.795,.035),66,0,-8);
 static F couro=[](V p){float d=max(T.d(p,.013),fabsf(p.y-.945f-.012f*sinf(T.ang(p)))-.024f);d=max(d,-T.d(p,-.02));d=smax(d,-(T.d(p,.0f)+.004f),.004);
  V k=p-V(-.035,.940,.158);d=smin(d,ell(k,V(0,0,0),V(.030,.026,.018)),.008);d=min(d,cap(p,V(-.040,.930,.162),V(-.062,.800,.200),.013,.010));d=min(d,cap(p,V(-.028,.930,.164),V(-.015,.835,.198),.012,.010));
  float a=min(alca.d(p),alc2.d(p));d=min(d,a);
  V q=bo.in(p);float b=box(q,V(.088,.080,.040),.034);b=smin(b,ell(q,V(0,-.03,.0),V(.086,.062,.052)),.03);float ab=box(q-V(0,.030,.012),V(.093,.056,.040),.030);b=min(b,ab);b=smin(b,sph(q,V(0,-.022,.054),.011),.004);d=min(d,b);
  for(auto&f:{fE,fDi}){V w=f.in(p);d=min(d,min(sola(w),tiras(w)));}return d;};
 P.push_back({"couro","couro",V(-.30,-.01,-.34),V(.42,1.44,.36),.0046,couro,[](V p,V n){V c=hex(0x7a4a27);V q=bo.in(p);if(box(q,V(.12,.12,.10),.02)<0){c=hex(0x8d5a30);if(q.y>-.028&&q.y<.09)c=hex(0x74431f);if(sph(q,V(0,-.022,.054),.014)<0)c=hex(0xd9b46a);}return c*(1+.22f*fbm(p*30.f));}});
 // funda: gira presa na mão
 static V mc=mD.out(V(.0,.110,.036));static V po(-.700,2.120,.020);
 static Chain f1=curva({mc,mix(mc,po,.4)+V(-.075,-.01,.02),mix(mc,po,.80)+V(-.055,.0,.012),po+V(-.052,-.030,.0)},.0062,.0056,.0056,22),f2=curva({mc,mix(mc,po,.4)+V(.050,.045,-.02),mix(mc,po,.80)+V(.040,.020,-.012),po+V(.044,.036,.0)},.0062,.0056,.0056,22);
 static M bs=rotm(po,0,0,42);
 static F funda=[](V p){float d=min(f1.d(p),f2.d(p));V q=bs.in(p);float s=max(fabsf(len(V(q.x*.62f,q.y*1.0f,q.z*.95f))-.047f)-.0055f,q.y-.004f)*.8f;return smin(d,s,.012);};
 P.push_back({"funda","couro",V(-1.0,1.60,-.16),V(-.40,2.28,.24),.0036,funda,[](V p,V){return hex(0x6a3f20)*(1+.25f*fbm(p*40.f));}});
 P.push_back({"pedra0","pedra",V(-.90,2.03,-.08),V(-.70,2.24,.12),.0040,[](V p){V q=bs.in(p);return ell(q,V(0,.004,0),V(.050,.036,.040));},[](V p,V){return hex(0xa9a59b)*(1+.2f*fbm(p*24.f));}});
 // pedras lisas no chão
 static V ps[4]={V(.235,.012,.405),V(.330,.010,.365),V(.290,.012,.475),V(.400,.010,.440)};
 P.push_back({"pedras","pedra",V(.14,-.03,.28),V(.50,.09,.56),.0040,[](V p){float d=1e9;for(int i=0;i<4;i++){float a=i*1.3f;V q=p-ps[i];V r(q.x*cosf(a)-q.z*sinf(a),q.y,q.x*sinf(a)+q.z*cosf(a));d=min(d,ell(r,V(0,.012,0),V(.050-.004*i,.031,.040)));}return d;},[](V p,V){int i=(int)(p.x*9+p.z*7);return mix(hex(0xb3aea2),hex(0x8f9094),hsh(i))*(1+.18f*fbm(p*24.f));}});
 // cordeiro
 static M Lb=rotm(V(-.400,.0,.215),36,0,0);static vector<V>la;static vector<float>lr;if(la.empty()){for(int i=0;i<95;i++){float y=1-2*(i+.5f)/95,r=sqrtf(1-y*y),a=i*2.399963f;V n(r*cosf(a),y,r*sinf(a));la.push_back(V(n.x*.098,.190+n.y*.080,n.z*.140-.01));lr.push_back(.027+.010*hsh(i));}
   for(int i=0;i<16;i++){float a=i*2.4f,r=.040f*sqrtf(i/16.f);la.push_back(V(r*cosf(a),.352-.2f*r,.150+r*sinf(a)*.8f));lr.push_back(.020);}}
 static F la_=[](V p){V q=Lb.in(p);float d=ell(q,V(0,.190,-.01),V(.098,.080,.140));d=smin(d,cap(q,V(0,.235,.095),V(0,.300,.140),.054,.044),.03);for(size_t i=0;i<la.size();i++)d=smin(d,sph(q,la[i],lr[i]),.010);d=smin(d,cap(q,V(0,.215,-.155),V(0,.165,-.185),.022,.018),.01);return d;};
 P.push_back({"la","la",V(-.66,.04,-.06),V(-.14,.44,.48),.0042,la_,[](V p,V n){return mix(hex(0xe9dcc4),hex(0xfffaf0),cl(.5f+.5f*n.y+.3f*fbm(p*30.f)));}});
 P.push_back({"cara","pele",V(-.66,-.01,-.10),V(-.10,.46,.52),.0036,[](V p){V q=Lb.in(p);float d=ell(q,V(0,.302,.172),V(.050,.054,.058));d=smin(d,cap(q,V(0,.290,.200),V(0,.268,.240),.038,.029),.03);V a(fabsf(q.x),q.y,q.z);{V e=a-V(.072,.312,.146);V r(e.x*.90f+e.y*.42f,-e.x*.42f+e.y*.90f,e.z);float o=ell(r,V(0,0,0),V(.040,.0165,.022));o=smax(o,-ell(r,V(.004,.004,.014),V(.028,.009,.012)),.006);d=smin(d,o,.012);}d=smax(d,-cap(a,V(.002,.262,.271),V(.013,.268,.266),.0030,.0024),.004);d=smax(d,-cap(a,V(0,.253,.268),V(.018,.248,.255),.0022,.0014),.004);
    for(float z:{-.095f,.080f}){d=min(d,cap(a,V(.052,.150,z),V(.052,.030,z),.0215,.0165));}return d;},[](V p,V n){V q=Lb.in(p);if(q.y<.026)return hex(0x4a3a30);V c=hex(0xf0d8c0);float o=ss(.045,.075,fabsf(q.x))*(q.z<.2&&q.y>.27);c=mix(c,hex(0xe6a893),o*.8f);if(q.z>.250&&q.y>.255)c=mix(c,hex(0xc97b72),ss(.250,.262,q.z));return c;}});
 P.push_back({"olhol","olho",V(-.66,.20,.10),V(-.10,.40,.52),.0024,[](V p){V q=Lb.in(p);return ell(V(fabsf(q.x),q.y,q.z),V(.040,.312,.205),V(.0115,.0145,.0125));},[](V,V){return hex(0x1c1210);}});
 // base: torrão de campo
 static F base=[](V p){float r=sqrtf(p.x*p.x+p.z*p.z),a=atan2f(p.z,p.x);float R0=.655f+.012f*sinf(5*a+1)+.008f*sinf(9*a);float d=cyl(p-V(0,-.085,0),R0,.082,.030);return d-.010f*fbm(p*9.f,3)*ss(.62,.3,r)*0-.006f*fbm(p*16.f,3);};
 P.push_back({"base","chao",V(-.72,-.19,-.72),V(.72,.03,.72),.0070,[](V p){float d=base(p);if(p.y<-.045)d+=.016f*fabsf(fbm(p*V(9,14,9),3));return d;},[](V p,V n){float g=ss(-.050,-.030,p.y+.014f*sinf(atan2f(p.z,p.x)*17)+.012f*nz(p*30.f));V t=mix(hex(0x7a5233),hex(0x9a6d45),.5f+.8f*fbm(p*V(14,30,14)));V v=mix(hex(0x5f8a36),hex(0x93b04a),cl(.5f+1.1f*fbm(p*11.f)));return mix(t,v,g);}});
 static vector<Chain>ca;static vector<V>fl;if(ca.empty()){for(int i=0;i<120;i++){float a=hsh(i*1.7f)*6.283f,r=.63f*sqrtf(hsh(i*3.3f+1));V b(r*cosf(a),-.004,r*sinf(a));if(len(b-V(.13,0,.18))<.15||len(b-V(-.15,0,-.10))<.13||len(b-V(-.40,0,.215))<.17||len(b-V(.32,0,.42))<.12)continue;int n=3+(i%3);for(int j=0;j<n;j++){float q=j*6.283f/n+i;float h=.040+.035*hsh(i*5+j);V t=b+V(cosf(q)*.024,h,sinf(q)*.024);ca.push_back(curva({b+V(cosf(q)*.006,0,sinf(q)*.006),mix(b,t,.5)+V(0,.008,0),t},.0068,.0055,.0018,4));}if(i%9==0)fl.push_back(b+V(.02,.062,.01));}}
 P.push_back({"capim","chao",V(-.70,-.03,-.70),V(.70,.12,.70),.0040,[](V p){float d=1e9;for(auto&c:ca){float b=c.bb(p);if(b<d)d=min(d,max(b,0.f)>.03f?b:c.d(p));}return d;},[](V p,V){return mix(hex(0x4f7a2e),hex(0xb5c95a),cl(p.y*13+.3f*nz(p*20.f)));}});
 P.push_back({"flores","chao",V(-.70,.02,-.70),V(.70,.12,.70),.0034,[](V p){float d=1e9;for(auto&c:fl){V q=p-c;float a=atan2f(q.z,q.x),r=sqrtf(q.x*q.x+q.z*q.z);float pt=len(V(max(r-.012f*(1.1f+.6f*cosf(5*a)),0.f),q.y,0))-.0055f;d=min(d,min(pt*.7f,sph(q,V(0,.004,0),.0075)));}return d;},[](V p,V){float m=1e9;V k;for(auto&c:fl){float l=len(p-c);if(l<m){m=l;k=c;}}return len(p-k-V(0,.004,0))<.0095?hex(0xf5b92e):hex(0xfff6ea);}});
 char b[900];snprintf(b,900,"{\"olhos\":[[%f,%f,%f],[%f,%f,%f]],\"r\":%f,\"frente\":[%f,%f,%f],\"cima\":[%f,%f,%f],\"iris\":\"#6b4a22\",\"olhar\":[%f,%f],\"mao\":[%f,%f,%f]}",H.out(OE(-1)).x,H.out(OE(-1)).y,H.out(OE(-1)).z,H.out(OE(1)).x,H.out(OE(1)).y,H.out(OE(1)).z,RO,H.z.x,H.z.y,H.z.z,H.y.x,H.y.y,H.y.z,R.olharx,R.olhary,mc.x,mc.y,mc.z);meta=b;meta.pop_back();meta+=rigJ(BD,BE)+"}";return P;}
