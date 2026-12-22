#include "comum.h"
Mechas cabeloLongo(int J,float r,float fim,float onda,float abre,int cam,float k,float corte,float meio);
// Ana: ora junto ao pilar do templo em Siló (1Sm 1:9-13) e, no movimento, aparece com o menino nos braços (1:20, 1:27).
// Os dois pares de braços são peças separadas: "ora*" (mãos juntas) e "tem*" (com o menino). A túnica pequena é de 2:19.
struct BrA{V o,c,w;M m;Mao h;float l,t,q;};
static float peleB(V p,const BrA&b){return smin(cap(p,b.c,b.w,.040f,.027f),mao(b.m.in(p),b.h,b.l),.024f);}
static float mangB(V p,const BrA&b){float ca=corteM(p,b.o,b.c,b.w,b.t);auto mg=[&](V p){return mangaS(p,b.o,b.c,mix(b.c,b.w,b.t+.06f),.066,.062,.078,b.q,.006,b.l*2);};float a=smax(mg(p),ca,.010f);return smax(a,-max(mg(p)+.013f,-ca-.07f),.005f);}
static float bandB(V p,const BrA&b){float m=bandaM(p,b.o,b.c,b.w,b.t);return max(fabsf(mangB(p,b))-.0048f,min(fabsf(m+.020f)-.0105f,fabsf(m+.044f)-.0042f));}
vector<Parte> ana(string&meta){vector<Parte>P;
 static Rosto R;R.fem=1;R.jovem=.25;R.pele=hex(0xc58d66);R.labio=hex(0xa84f48);R.iris=hex(0x4d3a1e);R.palp=.205;R.sorri=1.0;R.olharx=.03;R.olhary=-.05;
 static M H=rotm(V(.0,1.600,.038),8,6,-4);
 static BrA oD{V(-.176,1.232,-.002),V(-.268,1.012,.100),V(-.052,1.128,.275),maoCima(V(-.036,1.128,.275),V(.10,.93,.36),V(1,-.08,-.05)),{.08,.10,.08,.22,.015,.95},1,.42f,.045f},
  oE{V(.176,1.232,-.002),V(.268,1.012,.100),V(.052,1.128,.275),maoCima(V(.036,1.128,.275),V(-.10,.93,.36),V(-1,-.08,-.05)),{.08,.10,.08,.22,.015,.95},-1,.42f,.045f},
  tD{V(-.176,1.232,-.002),V(-.312,1.005,.085),V(-.120,.945,.285),maoCima(V(-.120,.945,.285),V(.93,.10,.16),V(-.10,.95,-.30)),{.35,.45,.35,.10,.05,.95},1,.50f,.05f},
  tE{V(.176,1.232,-.002),V(.330,1.010,.085),V(.120,.935,.300),maoCima(V(.120,.935,.300),V(-.95,.10,.05),V(.05,.80,-.60)),{.45,.60,.50,.10,.05,.95},-1,.50f,.05f};
 static F pele=[](V p){float d=cabeca(H.in(p),R);float t=smin(ell(p,V(0,1.18,.0),V(.150,.14,.105)),cap(p,V(-.13,1.255,-.01),V(.13,1.255,-.01),.050,.050),.05);return smin(d,t,.05);};
 P.push_back({"pele","pele",V(-.30,1.02,-.32),V(.30,1.95,.40),.0040,pele,[](V p,V n){V q=H.in(p);if(len(q)<.42&&q.y>-.30)return corPele(q,n,R);return R.pele;}});
 P.push_back({"orap","pele",V(-.36,.92,.0),V(.36,1.36,.42),.0036,[](V p){return min(peleB(p,oD),peleB(p,oE));},[](V,V){return R.pele;}});
 P.push_back({"temp","pele",V(-.42,.80,.0),V(.42,1.12,.44),.0036,[](V p){return min(peleB(p,tD),peleB(p,tE));},[](V,V){return R.pele;}});
 olhosP(P,R,H,0x1e120c,0x33201a,.0088,.021,.024);
 // cabelo castanho-escuro, aparecendo na frente do véu
 static Mechas cb=cabeloLongo(20,.0245f,-.46f,.020f,.018f,2,.0068f,0,0);
 static F lenE=[](V p){V q=H.in(p);return ell(q,V(0,.044,-.034),V(.263,.271,.271))+.0050f*sinf(q.y*38+2.0f*cosf(atan2f(q.x,-q.z)*2))*ss(.18,-.10,q.y);};
 static auto lenA=[](V p){V q=H.in(p);return dot(q-V(0,.165f,.075f),nor(V(0,-.46,1)))-.010f*cosf(q.x*9);};
 static Saia S;S.rx={{.66,.330},{.86,.318},{1.04,.305},{1.16,.296},{1.25,.278},{1.33,.248},{1.46,.246},{1.60,.258}};S.rz={{.66,.235},{.86,.220},{1.04,.208},{1.16,.198},{1.25,.186},{1.33,.182},{1.46,.226},{1.60,.256}};S.oz={{.66,-.085},{1.20,-.055},{1.40,-.034},{1.60,-.004}};S.y0=.665;S.y1=1.600;S.dob=[](float th,float y){float w=th+.2f*sinf(2*th+1.f);return ss(1.46,1.06,y)*(.027f*prega(w,11,1.6f+y*4)+.009f*prega(w,18,y*7));};
 static F lenO=[](V p){float e=smax(lenE(p),1.56f-p.y,.03f);return smin(e,S.d(p),.05f);};
 static auto lenC=[](V p){float a=fabsf(atan2f(p.x,p.z+.05f));float b=(mix(1.50f,.92f,ss(1.08,1.27,p.y))-a)*.24f;return mix(max(b,-.4f),lenA(p),ss(1.38,1.53,p.y));};
 static F lenco=[](V p){V q=H.in(p);float d=lenO(p);float in=smin(smax(ell(q,V(0,.044,-.034),V(.248,.256,.256)),1.55f-p.y,.03f),S.d(p,-.016f),.05f);d=smax(d,-in,.006f);d=smax(d,lenC(p),.012f);
  if(p.y<1.19f){float br=1e9;for(auto*b:{&oD,&oE,&tD,&tE})br=min(br,min(cap(p,mix(b->o,b->c,.55f),b->c,.092f,.092f),cap(p,b->c,b->w,.09f,.09f)));d=smax(d,-br,.02f);}return d*.8f;};
 static F cabelo=[](V p){V q=H.in(p);if(len(q-V(0,-.15f,0))>.64f)return len(q-V(0,-.15f,0))-.56f;float d=ell(q,V(0,.045,-.030),V(.226,.236,.240));d=smax(d,-(q.y-mix(-.24f,.205f,ss(-.10,.17,q.z))),.03);d=smin(d,cap(q,V(0,-.12,-.13),V(0,-.36,-.130),.135,.095)*.85f,.05);d=cb.d(q,d);return smax(d,lenO(p)+mix(.019f,.001f,ss(-.004f,.035f,lenC(p))),.008f);};
 P.push_back({"cabelo","cabelo",V(-.38,1.06,-.40),V(.38,1.98,.38),.0045,cabelo,[](V p,V n){float t=cb.tom(H.in(p));return mix(hex(0x20120b),hex(0x6a4129),cl(.08f+.60f*t+.32f*n.y));}});
 P.push_back({"lenco","pano",V(-.42,.62,-.46),V(.42,1.98,.32),.0050,lenco,[](V p,V n){return hex(0xf3e8d0)*(1+.06f*fbm(p*20.f));}});
 P.push_back({"debrum","pano",V(-.42,.62,-.46),V(.42,1.98,.32),.0038,[](V p){float f=fabsf(lenC(p)+.022f)-.0075f;if(p.y<.80f)f=min(f,max(min(fabsf(p.y-.702f)-.0095f,fabsf(p.y-.730f)-.0036f),lenC(p)));return max(max(fabsf(lenco(p))-.0046f,f),-lenO(p)-.010f);},[](V,V){return hex(0xc98a3a);}});
 // vestido lilás
 static Saia T;T.rx={{.055,.352},{.35,.300},{.68,.226},{.955,.143},{1.10,.166},{1.19,.180},{1.27,.170},{1.32,.150}};T.rz={{.055,.318},{.35,.270},{.68,.202},{.955,.123},{1.10,.150},{1.19,.143},{1.27,.112},{1.32,.100}};T.y0=.060;T.y1=1.300;
 T.dob=[](float th,float y){float w=th+.26f*sinf(2*th+.9f)+.14f*sinf(3*th+2.1f);float b=ss(.92,.30,y);return b*(.034f*prega(w,9,1.4f+y*1.1f)+.013f*prega(w,16,.6f-y*1.6f))+.007f*ss(.95,1.08,y)*prega(w,9,y*4);};
 static auto gola=[](V p){return len(V(p.x,(p.y-1.300f)*.85f,p.z-.080f))-.076f;};
 static F ves=[](V p){float d=T.d(p);V b(fabsf(p.x)-.064f,p.y-1.122f,p.z-.092f);d=smin(d,len(b)-.057f,.05f);for(int s=-1;s<=1;s+=2)d=smin(d,sph(p,V(s*.176f,1.232f,-.002f),.0655f),.04f);d=smax(d,-gola(p),.012);return smax(d,-max(T.d(p,-.028f),p.y-.20f),.01f);};
 static C lil=[](V p,V n){return hex(0x8573ad)*(1+.11f*fbm(p*20.f));};static C bar=[](V,V){return hex(0xf0dfb8);};
 P.push_back({"vestido","pano",V(-.44,.03,-.40),V(.44,1.34,.44),.0054,ves,lil});
 P.push_back({"bordam","pano",V(-.44,.03,-.40),V(.44,1.34,.44),.0040,[](V p){float f=1e9,y=p.y;if(y<.35f){float an=T.ang(p)*20.f/(2*M_PI);float u=(an-floorf(an)-.5f)*2*M_PI/20*pf(y,T.rx);f=min(fabsf(y-.106f)-.014f,min(fabsf(y-.140f)-.0045f,min(fabsf(y-.210f)-.0045f,(len(V(u,y-.175f,0))-.0105f)*.8f)));f=max(fabsf(T.d(p))-.0050f,f);}if(y>1.1f&&fabsf(p.x)<.13f&&p.z>0)f=min(f,max(fabsf(ves(p))-.0050f,fabsf(gola(p)-.012f)-.0095f));return f;},bar});
 for(int k=0;k<2;k++){static BrA*B[4]={&oD,&oE,&tD,&tE};V lo(-.44,k?.82:.90,-.12),hi(.44,1.34,.40);
  P.push_back({k?"temm":"oram","pano",lo,hi,.0046,[k](V p){return min(mangB(p,*B[k*2]),mangB(p,*B[k*2+1]));},lil});
  P.push_back({k?"temb":"orab","pano",lo,hi,.0036,[k](V p){return min(bandB(p,*B[k*2]),bandB(p,*B[k*2+1]));},bar});}
 P.push_back({"cinto","pano",V(-.24,.54,-.22),V(.24,1.03,.34),.0040,[](V p){float th=T.ang(p);float y=p.y-.950f+.010f*cosf(th);float d=max(T.d(p,.015f+.004f*sinf(y*180+th*2)),fabsf(y)-.032f);d=smax(d,-T.d(p,-.004f),.004);V k(.085,.942,.118);d=smin(d,ell(p,k,V(.026,.026,.020)),.01);for(int i=0;i<2;i++){Chain c=curva({k,k+V(-.012+.026*i,-.12,.044),k+V(-.030+.050*i,-.28-.04*i,.078)},.012,.017,.021,8);d=smin(d,c.d(p)+.003f*sinf(p.x*300),.008f);}return d*.85f;},[](V p,V){return mix(hex(0xb5762a),hex(0xe8b868),cl(.5f+.7f*sinf(p.y*190)));}});
 P.push_back({"couro","couro",V(-.20,-.01,.22),V(.20,.09,.42),.0042,[](V p){V a(fabsf(p.x),p.y,p.z);float d=ell(a,V(.092,.034,.310),V(.046,.030,.076));return smax(d,.010f-p.y,.006f);},[](V p,V){return hex(0x7a4a2a);}});
 // o menino Samuel, enrolado em panos, dormindo
 static V nA(.165,1.075,.232),nB(-.128,1.010,.290),nC(.248,1.122,.205);static V ny=nor(nA-nB),nz_=nor(V(-.12,.60,.80)-ny*dot(ny,V(-.12,.60,.80)));static M Mb=frame(nC,ny,nz_);
 static F bebe=[](V p){V q=Mb.in(p);float d=ell(q,V(0,.004,-.004),V(.074,.080,.076));d=smin(d,ell(q,V(0,-.030,.018),V(.062,.046,.056)),.03f);V a(fabsf(q.x),q.y,q.z);d=smin(d,sph(a,V(.034,-.028,.048),.024),.02f);d=smin(d,sph(q,V(0,-.016,.076),.0105),.010f);return d;};
 // ponto da superfície do rosto do menino, visto de frente
 static auto naf=[](float x,float y,float e){float z=.13f;for(int i=0;i<40;i++){float d=bebe(Mb.out(V(x,y,z)));if(d<.0004f)break;z-=d*.9f;}return V(x,y,z+e);};
 static vector<pair<V,V>>olh,boc;if(olh.empty()){for(int s=-1;s<=1;s+=2)for(int i=0;i<7;i++){auto pt=[&](float u){return naf(s*.031f+(u-.5f)*.030f,.006f-.0105f*sinf(M_PI*u),.0008f);};olh.push_back({pt(i/7.f),pt((i+1)/7.f)});}for(int i=0;i<6;i++){auto pt=[&](float u){return naf((u-.5f)*.026f,-.040f-.0060f*sinf(M_PI*u),.0006f);};boc.push_back({pt(i/6.f),pt((i+1)/6.f)});}}
 static F manta=[](V p){V q=Mb.in(p);float h;float c=capt(p,nA,nB,h);float d=c-mix(.092f,.062f,h);d=smin(d,ell(q,V(0,.006,-.010),V(.092,.098,.088)),.04f);float s=dot(p-nA,nor(nB-nA));d+=.0045f*sinf(s*62+atan2f(p.y-1.03f,p.z-.26f)*1.4f);float ro=len(V(q.x*1.02f,(q.y+.012f)*.92f,q.z-.090f))-.068f;d=smax(d,-ro,.010f);return d*.8f;};
 P.push_back({"temr","pele",V(.13,1.00,.09),V(.36,1.24,.33),.0032,bebe,[](V p,V n){V q=Mb.in(p);V c=hex(0xdba47c);float b=ss(.030,.008,len(V(fabsf(q.x)-.036f,q.y+.030f,(q.z-.060f)*.5f)));c=mix(c,hex(0xe08a72),b*.6f);return mix(c,hex(0x5a3a26),ss(.050,.066,q.y-.10f*(q.z-.03f)));}});
 P.push_back({"temt","escuro",V(.13,1.00,.09),V(.36,1.24,.36),.0018,[](V p){V q=Mb.in(p);float d=1e9;for(auto&k:olh)d=min(d,cap(q,k.first,k.second,.0030,.0030));for(auto&k:boc)d=min(d,cap(q,k.first,k.second,.0024,.0024));return d;},[](V p,V){V q=Mb.in(p);return q.y<-.03f?hex(0xa04a40):hex(0x3a2417);}});
 P.push_back({"temv","pano",V(-.26,.90,.08),V(.38,1.26,.40),.0044,manta,[](V p,V n){float s=dot(p-nA,nor(nB-nA));return mix(hex(0xe9d9b6),hex(0xfff6e2),cl(.5f+.5f*sinf(s*62+atan2f(p.y-1.03f,p.z-.26f)*1.4f)));}});
 P.push_back({"temf","pano",V(-.26,.90,.08),V(.24,1.20,.40),.0036,[](V p){float h;float c=capt(p,nA,nB,h);float s=dot(p-nA,nor(nB-nA))-.012f*sinf(atan2f(p.y-1.03f,p.z-.26f)*2);return max(fabsf(manta(p))-.0050f,min(fabsf(s-.095f)-.0085f,fabsf(s-.215f)-.0085f));},[](V,V){return hex(0x8573ad);}});
 // pilar do templo
 static V pl(.455,0,-.330);
 P.push_back({"pilar","madeira",V(.24,-.03,-.56),V(.68,2.02,-.10),.0060,[](V p){V q=p-pl;float a=atan2f(q.z,q.x),r=len(V(q.x,0,q.z));float R0=.092f-.008f*cl(q.y/1.8f)+.0022f*fbm(V(cosf(a)*3,q.y*1.3f,sinf(a)*3),4)+.0012f*sinf(a*23+3*fbm(V(a,q.y*2,0),2));float d=max(r-R0,max(.10f-q.y,q.y-1.80f))*.85f;float t=ell(q,V(0,1.800f,0),V(.128f,.085f,.128f));t=smax(t,1.755f-q.y,.010f);t+=.006f*cosf(a*8)*ss(1.76f,1.82f,q.y);d=smin(d,t,.012f);return min(d,box(q-V(0,1.895f,0),V(.150,.030,.150),.010f));},[](V p,V n){V q=p-pl;return mix(hex(0x7a4526),hex(0xbf7d48),cl(.45f+.9f*fbm(V(atan2f(q.z,q.x)*4,q.y*2.2f,1),4)+.2f*n.y));}});
 P.push_back({"pilarp","chao",V(.24,-.03,-.56),V(.68,.20,-.10),.0060,[](V p){V q=p-pl;float d=box(q-V(0,.045f,0),V(.152,.050,.152),.012f);d=smin(d,cyl(q-V(0,.120f,0),.122f,.030f,.014f),.010f);return d+.0024f*fbm(p*18.f,3);},[](V p,V n){return mix(hex(0xb7a382),hex(0xe9dcc0),cl(.45f+.6f*fbm(p*12.f)+.25f*n.y));}});
 P.push_back({"pilarb","ouro",V(.30,1.50,-.50),V(.62,1.80,-.16),.0038,[](V p){V q=p-pl;float r=len(V(q.x,0,q.z)),d=1e9;for(float y:{1.620f,1.725f})d=min(d,len(V(r-.090f,(q.y-y)*.8f,0))-.0125f);float a=atan2f(q.z,q.x)*10/(2*M_PI);float u=(a-floorf(a)-.5f)*2*M_PI/10*.092f;return min(d,len(V(u,q.y-1.672f,r-.088f))-.0135f)*.85f;},[](V,V){return hex(0xc9893c);}});
 // banco com a túnica pequena, a linha e a agulha
 static V bq(-.470,0,.200);static M bm=rotm(bq,28,0,0);
 P.push_back({"banco","madeira",V(-.68,-.03,-.02),V(-.24,.22,.42),.0044,[](V p){V q=bm.in(p);float d=box(q-V(0,.158f,0),V(.150,.018,.105),.008f);for(int x=-1;x<=1;x+=2)for(int z=-1;z<=1;z+=2)d=min(d,cap(q,V(x*.118f,.150f,z*.076f),V(x*.132f,.0f,z*.090f),.0165,.0145));d=min(d,cap(q,V(-.124,.062,-.080),V(-.124,.062,.080),.009,.009));d=min(d,cap(q,V(.124,.062,-.080),V(.124,.062,.080),.009,.009));return d+.0012f*fbm(p*V(20,60,20),3);},[](V p,V){V q=bm.in(p);return mix(hex(0x80522e),hex(0xb98350),cl(.5f+.8f*fbm(q*V(8,40,50))));}});
 static F tn=[](V p){V q=bm.in(p)-V(-.004,.205,.004);float d=box(q,V(.098,.030,.078),.022f)+.005f*sinf(q.y*130)*ss(.05,.075,max(fabsf(q.x)*.78f,fabsf(q.z)));d=smin(d,box(q-V(0,.030f,.004f),V(.072,.010,.060),.009f),.012f);return d*.8f;};
 P.push_back({"tunicab","pano",V(-.66,.14,.0),V(-.28,.28,.40),.0038,tn,[](V p,V){return hex(0xd9a743)*(1+.10f*fbm(p*24.f));}});
 P.push_back({"tunicac","pano",V(-.66,.14,.0),V(-.28,.29,.40),.0032,[](V p){V q=bm.in(p)-V(-.004,.205,.004);float g=len(V(q.x,(q.z+.030f)*1.3f,0));return max(fabsf(tn(p))-.0042f,q.y>.026f?min(fabsf(g-.026f)-.0055f,fabsf(q.z-.050f)-.0055f):fabsf(q.y+.018f)-.0045f);},[](V,V){return hex(0x8573ad);}});
 P.push_back({"novelo","pano",V(-.36,-.02,.26),V(-.18,.12,.46),.0036,[](V p){V q=p-V(-.275,.040,.365);float d=len(q)-.040f+.0028f*sinf(q.x*170+q.y*95)*.8f;d=min(d,curva({V(-.240,.014,.375),V(-.215,.006,.420),V(-.262,.006,.440),V(-.305,.006,.428)},.0045,.0045,.0040,8).d(p));return d*.8f;},[](V p,V){V q=p-V(-.275,.040,.365);return mix(hex(0x6d5c94),hex(0xa392cb),cl(.5f+.5f*sinf(q.x*170+q.y*95)));}});
 // piso de lajes
 static auto lj=[](V p,float&id){float c=cosf(.32f),s=sinf(.32f);float x=p.x*c-p.z*s,z=p.x*s+p.z*c;float l=.235f;float r=floorf(z/l);x+=.5f*l*1.3f*(((int)r)&1);float w=l*1.3f;float k=floorf(x/w);id=hsh(k*7.3f+r*13.7f);float a=x-k*w,b=z-r*l;return min(min(a,w-a),min(b,l-b))+.004f*nz(p*24.f);};
 P.push_back({"base","chao",V(-.78,-.20,-.78),V(.78,.05,.78),.0066,[](V p){float r=len(V(p.x,0,p.z)),id;float s=lj(p,id);float d=smax(max(r-.725f,-p.y-.165f),p.y+.003f-.006f*id,.014f);d+=.010f*ss(.013,.004,s)*ss(-.03,-.01,p.y);if(p.y<-.040f)d+=.007f*ss(.006,.0,fabsf(p.y+.085f))+.006f*fbm(p*12.f,3);return d*.85f;},[](V p,V n){float id;float s=lj(p,id);V c=mix(hex(0xbba786),hex(0xe9dcbf),cl(.25f+.55f*id+.45f*fbm(p*11.f)));return p.y>-.035f?mix(c,hex(0x86694a),ss(.015,.005,s)*.75f):mix(hex(0xa38c68),hex(0xd8c6a2),cl(.5f+.7f*fbm(p*9.f)));}});
 char x[200];snprintf(x,200,",\"colo\":[%f,%f,%f],\"maos\":[%f,%f,%f]",.03f,1.04f,.27f,0.f,1.17f,.31f);meta=metaJ(R,H,"#5a4022",x);return P;}
