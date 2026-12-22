#include "roupa.h"
Mechas cabeloLongo(int J,float r,float fim,float onda,float abre,int cam,float k,float corte,float meio);
vector<Parte> ester(string&meta){vector<Parte>P;
 static Rosto R;R.fem=1;R.pele=hex(0xc58f6c);R.labio=hex(0xa8423f);R.iris=hex(0x3f6b4a);R.palp=.17;R.sorri=.9;R.olharx=.02;R.olhary=.06;
 static M H=rotm(V(.004,1.600,.030),-10,-3,4);
 static V oD(-.172,1.250,-.005),cD(-.320,1.035,.090),pD(-.335,1.120,.330);static M mD;mD.o=pD;mD.y=nor(V(-.10,.22,1));mD.z=nor(V(.12,1,.0)-mD.y*dot(mD.y,V(.12,1,.0)));mD.x=cross(mD.y,mD.z);
 static V oE(.172,1.250,-.005),cE(.335,1.010,.085),pE(.165,1.085,.245);static M mE;mE.o=pE;mE.y=nor(V(-.90,.42,.10));mE.z=nor(V(-.10,.05,-1)-mE.y*dot(mE.y,V(-.10,.05,-1)));mE.x=cross(mE.y,mE.z);
 static Mao fD{.18,.30,.25,.20,.10,.94},fE{.10,.18,.14,.10,.05,.94};
 static F pele=[](V p){float d=cabeca(H.in(p),R);float t=smin(ell(p,V(0,1.18,.0),V(.150,.14,.105)),cap(p,V(-.13,1.255,-.01),V(.13,1.255,-.01),.050,.050),.05);d=smin(d,t,.05);
  float a=smin(cap(p,cD,pD,.040,.027),mao(mD.in(p),fD,-1),.024),b=smin(cap(p,cE,pE,.040,.027),mao(mE.in(p),fE,1),.024);return min(d,min(a,b));};
 P.push_back({"pele","pele",V(-.55,.86,-.32),V(.55,1.92,.62),.0040,pele,[](V p,V n){V q=H.in(p);if(len(q)<.42&&q.y>-.30){V c=corPele(q,n,R);float ax=fabsf(q.x);V e(ax-.092f,q.y-.052f,0);float s=expf(-(e.x*e.x/(.042f*.042f)+e.y*e.y/(.020f*.020f)))*(q.z>.10);return mix(c,hex(0x9c5a4a),s*.45f);}return R.pele;}});
 P.push_back({"pisca","pele",V(-.4,1.35,-.1),V(.4,2.0,.4),.0034,[](V p){return pisca(H.in(p),R);},[](V p,V n){V c=R.pele;return V(c.x*.93f,c.y*.82f,c.z*.76f);}});
 P.push_back({"piscac","escuro",V(-.4,1.35,-.1),V(.4,2.0,.4),.0026,[](V p){return piscaC(H.in(p),R);},[](V,V){return hex(0x120c0c);}});
 P.push_back({"cilios","escuro",V(-.4,1.35,-.2),V(.4,1.9,.4),.0022,[](V p){return cilios(H.in(p),R);},[](V,V){return hex(0x120c0c);}});
 P.push_back({"sobr","cabelo",V(-.4,1.5,-.1),V(.4,1.9,.4),.0026,[](V p){return sobr(H.in(p),R,.0082,.012,.020);},[](V,V){return hex(0x24140f);}});
 // cabelo escuro, comprido e ondulado
 static Mechas cb=cabeloLongo(22,.0235f,-.78f,.017f,.020f,2,.0065f,0,0);
 static F cabelo=[](V p){V q=H.in(p);if(q.y<-1.0f||len(V(q.x,0,q.z))>.62f)return max(-q.y-.9f,len(V(q.x,0,q.z))-.5f);float d=ell(q,V(0,.045,-.030),V(.226,.236,.240));d=smax(d,-(q.y-mix(-.24f,.205f,ss(-.10,.17,q.z))),.03);d=smin(d,cap(q,V(0,-.12,-.16),V(0,-.66,-.175),.140,.105)*.8f,.05);return cb.d(q,d);};
 static C escu=[](V p,V n){V q=H.in(p);float t=cb.tom(q);return mix(hex(0x1a0e0b),hex(0x5e3524),cl(.08f+.62f*t+.28f*n.y));};
 P.push_back({"cabelo","cabelo",V(-.46,.62,-.52),V(.46,1.98,.40),.0046,cabelo,escu});
 // coroa persa, com ameias
 static M K0=rotm(V(0,.182,-.028),0,-9,0);
 static auto anel=[](V q,float&a,float&r){a=atan2f(q.x/.222f,q.z/.228f);r=sqrtf(q.x*q.x/(.222f*.222f)+q.z*q.z/(.228f*.228f));};
 static F coroa=[](V p){V q=K0.in(H.in(p));float a,r;anel(q,a,r);float al=.055f*q.y;float e=fabsf((r-1-al*4)*.224f)-.0072f;float b=max(e,fabsf(q.y-.006f)-.030f);float am=a*12/(2*M_PI);float c=(am-floorf(am)-.5f)*2*M_PI/12*.225f;float mer=min(max(fabsf(c)-.040f,fabsf(q.y-.048f)-.016f),min(max(fabsf(c)-.0265f,fabsf(q.y-.064f)-.020f),max(fabsf(c)-.013f,fabsf(q.y-.080f)-.022f)));mer=max(mer,e+.0012f);float d=smin(b,mer,.004f);
   for(float y:{-.024f,.036f}){float o=len(V((r-1-.055f*y*4)*.224f-.004f,q.y-y,0))-.0072f;d=smin(d,o,.003f);}return d*.8f;};
 P.push_back({"coroa","ouro",V(-.36,1.62,-.36),V(.36,2.02,.36),.0032,coroa,[](V p,V){return hex(0xf2b83e);}});
 static vector<pair<V,V>>ge;if(ge.empty())for(int i=0;i<12;i++){float a=(i+.5f-6)*2*M_PI/12+M_PI/12*0;a=(i+.5f)*2*M_PI/12;V n(sinf(a),0,cosf(a));ge.push_back({V(n.x*.2335f,.006,n.z*.2395f),n});}
 static auto gema=[](V p,int par){V q=K0.in(H.in(p));float d=1e9;for(int i=par;i<12;i+=2){V w=q-ge[i].first;float l=len(w);if(l>.05f){d=min(d,l-.03f);continue;}V n=ge[i].second,t(n.z,0,-n.x);V u(dot(w,t),w.y,dot(w,n));d=min(d,ell(u,V(),par?V(.0125,.0125,.0085):V(.0165,.0130,.0090)));}return d;};
 P.push_back({"rubi","gema",V(-.36,1.62,-.36),V(.36,1.98,.36),.0026,[](V p){return gema(p,0);},[](V,V){return hex(0x7a2fc0);}});
 P.push_back({"turq","gema",V(-.36,1.62,-.36),V(.36,1.98,.36),.0026,[](V p){return gema(p,1);},[](V,V){return hex(0x18a7a0);}});
 // brincos e colar
 P.push_back({"joias","ouro",V(-.40,1.05,-.10),V(.40,1.70,.36),.0030,[](V p){V q=H.in(p);V e(fabsf(q.x)-.214f,q.y+.070f,q.z-.022f);float d=sph(e,V(0,0,0),.0085);d=min(d,ell(e,V(.002,-.030,0),V(.0085,.017,.0085)));d=min(d,sph(e,V(.002,-.054,0),.0065));
    if(p.y<1.36f&&p.y>1.1f&&p.z>-.06f){float a=atan2f(p.x,p.z+.02f),s=pele(p);for(int k=0;k<2;k++){float y0=1.318f-.022f*k-(.040f+.030f*k)*powf(max(cosf(a),0.f),2);float r=sqrtf(p.x*p.x+(p.z+.02f)*(p.z+.02f));float u=a*(k?17:21)/(M_PI)*1.f;u=(u-floorf(u)-.5f)*M_PI/(k?17:21)*r;d=min(d,len(V(u*.9f,p.y-y0,s-.003f))-(k?.0088f:.0070f));}}return d*.8f;},[](V,V){return hex(0xf2b83e);}});
 // vestido
 static Saia T;T.rx={{.0,.420},{.25,.345},{.55,.255},{.80,.180},{.955,.132},{1.10,.158},{1.19,.172},{1.27,.165},{1.32,.150}};T.rz={{.0,.385},{.25,.315},{.55,.232},{.80,.160},{.955,.112},{1.10,.142},{1.19,.138},{1.27,.110},{1.32,.100}};T.y0=.012;T.y1=1.262;
 T.dob=[](float th,float y){float w=th+.26f*sinf(2*th+.9f)+.14f*sinf(3*th+2.f);float b=ss(.90,.20,y);return b*(.036f*prega(w,9,.9f+y*1.0f)+.013f*prega(w,16,2.f-y*1.6f));};
 static F mgA=[](V p){return manga(p,oD+V(.02,-.012,0),cD,mix(cD,pD,.78),.062,.056,.078,.075,.005,1);},mgB=[](V p){return manga(p,oE+V(-.02,-.012,0),cE,mix(cE,pE,.70),.062,.056,.076,.070,.005,2.2);};
 static V n1=nor(pD-cD),n2=nor(pE-cE);static F ctA=[](V p){return dot(p-mix(cD,pD,.74),n1);},ctB=[](V p){return dot(p-mix(cE,pE,.64),n2);};
 static auto dec=[](V p){return p.y-(1.225f+.045f*ss(.06,.15,fabsf(p.x))-.030f*ss(.0,.09,p.z)*ss(.10,.0,fabsf(p.x)));};
 static F ves=[](V p){float d=T.d(p);V b(fabsf(p.x)-.066f,p.y-1.125f,p.z-.092f);d=smin(d,len(b)-.058f,.05f);d=smax(d,dec(p),.010f);d=smax(d,-max(T.d(p,-.03f),p.y-.10f),.01f);float ca=ctA(p),cb_=ctB(p);float a=smax(mgA(p),ca,.010),b2=smax(mgB(p),cb_,.010);a=smax(a,-max(mgA(p)+.012f,-ca-.10f),.005);b2=smax(b2,-max(mgB(p)+.012f,-cb_-.10f),.005);float lm=p.y-1.272f+.25f*max(.15f-fabsf(p.x),0.f);a=smax(a,lm,.01f);b2=smax(b2,lm,.01f);return smin(d,min(a,b2),.025);};
 static V MF=hex(0xf1e6d3);
 P.push_back({"vestido","seda",V(-.50,-.01,-.46),V(.50,1.32,.50),.0054,ves,[](V p,V n){return MF*(1+.05f*fbm(p*20.f));}});
 P.push_back({"pontos","ouro",V(-.46,.20,-.10),V(.46,.86,.46),.0036,[](V p){float a=T.ang(p),y=p.y;float v=y*13.5f;int lv=(int)floorf(v);float u=a*5.2f+(lv&1)*.5f;float cu=u-floorf(u)-.5f,cv=v-lv-.5f;float r=len(V(cu*pf(y,T.rx)/5.2f,cv/13.5f,0));float t=T.d(p);return max(len(V(r,t,0))-.0078f,max(y-.83f,.215f-y))*.7f;},[](V,V){return hex(0xeab54a);}});
 P.push_back({"debrum","ouro",V(-.50,-.01,-.46),V(.50,1.34,.50),.0042,[](V p){float d=1e9;float y=p.y;if(y<.24f){float f=min(fabsf(y-.050f)-.020f,min(fabsf(y-.096f)-.0052f,fabsf(y-.160f-.018f*sinf(T.ang(p)*24))-.0052f));d=max(fabsf(T.d(p))-.0048f,f);}if(y>1.10f&&fabsf(p.x)<.135f&&p.z>-.02f)d=min(d,max(fabsf(ves(p))-.0050f,fabsf(dec(p)+.010f)-.0105f));if(y>.75f&&y<1.25f){if(len(p-mix(cD,pD,.66))<.14f)d=min(d,max(fabsf(mgA(p))-.0048f,min(fabsf(ctA(p)+.024f)-.012f,fabsf(ctA(p)+.050f)-.0040f)));if(len(p-mix(cE,pE,.60))<.118f&&ctB(p)>-.075f&&dot(p-pE,V(0,1,0))<.075f)d=min(d,max(fabsf(mgB(p))-.0048f,min(fabsf(ctB(p)+.024f)-.012f,fabsf(ctB(p)+.050f)-.0040f)));}return d;},[](V,V){return hex(0xeab54a);}});
 P.push_back({"cinto","ouro",V(-.24,.40,-.20),V(.24,1.02,.40),.0038,[](V p){float th=T.ang(p);float y=p.y-.950f+.018f*cosf(th);float d=max(T.d(p,.012f+.0035f*cosf(th*30)),fabsf(y)-.026f);d=smax(d,-T.d(p,-.004),.004);V k(0,.932,.128);d=smin(d,ell(p,k,V(.036,.034,.016)),.006);return d*.85f;},[](V,V){return hex(0xeab54a);}});
 P.push_back({"fivela","gema",V(-.06,.88,.08),V(.06,.99,.18),.0024,[](V p){return ell(p,V(0,.932,.140),V(.021,.019,.012));},[](V,V){return hex(0x7a2fc0);}});
 // manto púrpura com cauda
 static Saia N;N.rx={{.0,.560},{.10,.500},{.35,.405},{.70,.300},{.95,.235},{1.15,.228},{1.26,.206},{1.33,.140}};N.rz={{.0,.560},{.10,.490},{.35,.385},{.70,.280},{.95,.215},{1.15,.196},{1.26,.150},{1.33,.105}};N.oz={{.0,-.060},{.35,-.040},{.95,-.010},{1.33,-.005}};N.y0=.012;N.y1=1.296;
 N.dob=[](float th,float y){float w=th+.20f*sinf(2*th+2.2f)+.10f*sinf(3*th+.6f);float b=ss(1.22,.15,y);return b*(.044f*prega(w,9,1.4f+y*.7f)+.014f*prega(w,17,y*1.5f));};
 static auto abre=[](V p){float a=fabsf(N.ang(p));float w=mix(1.42f,1.02f,ss(.0,1.2,p.y));if(p.y>1.10f)w=mix(w,1.02f,ss(1.10,1.24,p.y));return (w-a)*mix(.50f,.17f,ss(.0,1.3,p.y));};
 static F bra=[](V p){return min(manga(p,oD,cD,mix(cD,pD,.5),.070,.066,.080,.08,0,0),manga(p,oE,cE,mix(cE,pE,.5),.070,.066,.080,.08,0,0))-.012f;};
 static F manto=[](V p){float d=max(N.d(p),-N.d(p,-.021f));d=smax(d,abre(p),.012);return smax(d,-bra(p),.02f);};
 P.push_back({"manto","seda",V(-.66,-.01,-.72),V(.66,1.38,.40),.0058,manto,[](V p,V n){bool dentro=N.d(p)<-.012f;V c=dentro?hex(0xb98ad6):hex(0x5b2391);return c*(1+.10f*fbm(p*18.f));}});
 P.push_back({"bordam","ouro",V(-.66,-.01,-.72),V(.66,1.38,.40),.0046,[](V p){float a=abre(p);float f=fabsf(a+.020f)-.0125f;float y=p.y;f=min(f,max(min(fabsf(y-.052f)-.020f,fabsf(y-.098f)-.0050f),a));float d=max(max(fabsf(manto(p))-.0046f,f),-N.d(p,-.012f));return d;},[](V,V){return hex(0xeab54a);}});
 P.push_back({"broche","ouro",V(-.26,1.12,-.06),V(.26,1.36,.24),.0030,[](V p){static V c[2];static bool f=[]{for(int s=0;s<2;s++){float a=(s?1:-1)*.98f;V dr(sinf(a),0,cosf(a));V k=V(0,1.240f,0)+dr*.10f;for(int i=0;i<40;i++)k=k-dr*(N.d(k)*.9f);c[s]=k;}return true;}();(void)f;float d=1e9;for(int s=0;s<2;s++){V q=p-c[s];V n=nor(V(s?.60f:-.60f,.42f,.68f));float h=dot(q,n);V w=q-n*h;float r=len(w);V t=nor(cross(n,V(0,1,0)));d=min(d,smax(r-.030f+.0030f*cosf(10*atan2f(dot(w,cross(t,n)),dot(w,t))),fabsf(h)-.011f,.006f));d=min(d,len(q-n*.013f)-.011f);}return d*.85f;},[](V,V){return hex(0xeab54a);}});
 // piso: mosaico
 static auto r2=[](V p){return sqrtf(p.x*p.x+p.z*p.z);};
 static auto lad=[](V p,int cor){float r=r2(p),a=atan2f(p.z,p.x);float d=1e9;struct An{float a,b;int n;float f;};static const An A[4]={{.0,.14,1,0},{.14,.33,12,0},{.33,.52,16,.5},{.52,.640,32,0}};for(int k=0;k<4;k++){const An&q=A[k];float u=a/(2*M_PI)*q.n+q.f;int i=((int)floorf(u)%q.n+q.n)%q.n;int c=k==0?2:k==1?(i%2?0:1):k==2?(i%2?3:0):(i%4==0?2:i%2?1:0);if(c!=cor)continue;float w=(u-floorf(u)-.5f)*2*M_PI/q.n*r;float hw=M_PI/q.n*r;float s=max(max(r-q.b+.004f,q.a+.004f-r),q.n>1?fabsf(w)-hw+.004f:-1e9f);d=min(d,smax(s,fabsf(p.y+.012f)-.012f,.004f));}return d;};
 const uint32_t CO[4]={0xefe6d8,0x6b2340,0xd9c6b8,0x2f7f7a};for(int k=0;k<4;k++){static int kk[4]={0,1,2,3};int q=kk[k];uint32_t co=CO[k];P.push_back({"piso"+to_string(k),"piso",V(-.68,-.04,-.68),V(.68,.012,.68),.0046,[q](V p){return lad(p,q);},[co](V p,V){float v=fbm(p*7.f+V(3,1,co%7),5);float ve=expf(-powf(v*9,2));return mix(hex(co)*(1+.18f*fbm(p*14.f)),co==0xefe6d8?hex(0xbfae9e):hex(0xe9d6c6),ve*.30f);}});}
 P.push_back({"rejunte","ouro",V(-.70,-.20,-.70),V(.70,.01,.70),.0060,[](V p){float d=cyl(p-V(0,-.030,0),.652,.024,.006);float r=r2(p);float q=len(V(r-.655f,p.y+.022f,0))-.017f;d=min(d,q);q=len(V(r-.655f,p.y+.150f,0))-.017f;d=min(d,q);return d;},[](V,V){return hex(0xe0a93f);}});
 P.push_back({"base","piso",V(-.70,-.20,-.70),V(.70,.0,.70),.0070,[](V p){float a=atan2f(p.z,p.x);float d=cyl(p-V(0,-.088,0),.640,.070,.006);float r=r2(p);float u=a*24/(2*M_PI);u=(u-floorf(u)-.5f)*2*M_PI/24*r;float ro=sqrtf(u*u+powf(p.y+.086f,2));d=smax(d,-(len(V(ro-.030f,r-.642f,0))-.0055f),.003f);d=smax(d,-(len(V(ro,r-.645f,0))-.011f),.003f);return d;},[](V p,V){return hex(0x4a1d5c)*(1+.15f*fbm(p*9.f));}});
 char b[900];snprintf(b,900,"{\"olhos\":[[%f,%f,%f],[%f,%f,%f]],\"r\":%f,\"frente\":[%f,%f,%f],\"cima\":[%f,%f,%f],\"iris\":\"#5b3a22\",\"olhar\":[%f,%f],\"azr\":-10}",H.out(OE(-1)).x,H.out(OE(-1)).y,H.out(OE(-1)).z,H.out(OE(1)).x,H.out(OE(1)).y,H.out(OE(1)).z,RO,H.z.x,H.z.y,H.z.z,H.y.x,H.y.y,H.y.z,R.olharx,R.olhary);meta=b;return P;}
