#include "comum.h"
Mechas cabeloLongo(int J,float r,float fim,float onda,float abre,int cam,float k,float corte,float meio);
// Sara: ri à porta da tenda (Gn 18:12; 21:6), com os pães (Gn 18:6); idosa e bela (Gn 12:11)
vector<Parte> sara(string&meta){vector<Parte>P;
 static Rosto R;R.fem=1;R.velho=.34;R.pele=hex(0xc08a64);R.labio=hex(0xb0524a);R.iris=hex(0x5a3d22);R.palp=.24;R.sorri=1.35;R.olharx=.07;R.olhary=.03;
 static M H=rotm(V(.010,1.605,.040),9,1,-6);
 static V oD(-.175,1.250,-.005),cD(-.325,1.040,.125),pD(-.185,1.262,.285);static M mD;mD.o=pD;mD.y=nor(V(.24,1,-.24));mD.z=nor(V(.70,.05,-1)-mD.y*dot(mD.y,V(.70,.05,-1)));mD.x=cross(mD.y,mD.z);
 static V oE(.175,1.250,-.005),cE(.350,1.000,-.010),pE(.360,1.000,.235);static M mE=maoCima(pE,V(-.10,.02,1),V(0,1,0));
 static Mao fD{.30,.42,.30,.20,.08,.96},fE{.05,.10,.08,.05,.12,.96};
 static F pele=[](V p){float d=cabeca(H.in(p),R);float t=smin(ell(p,V(0,1.18,.0),V(.150,.14,.105)),cap(p,V(-.13,1.255,-.01),V(.13,1.255,-.01),.050,.050),.05);d=smin(d,t,.05);
  float a=smin(cap(p,cD,pD,.040,.027),mao(mD.in(p),fD,1),.024),b=smin(cap(p,cE,pE,.040,.027),mao(mE.in(p),fE,-1),.024);return min(d,min(a,b));};
 P.push_back({"pele","pele",V(-.55,.86,-.32),V(.55,1.92,.62),.0040,pele,[](V p,V n){V q=H.in(p);if(len(q)<.42&&q.y>-.30){V c=corPele(q,n,R);float ax=fabsf(q.x);V e(ax-.125f,q.y+.055f,0);float s=expf(-(e.x*e.x/(.045f*.045f)+e.y*e.y/(.035f*.035f)))*(q.z>.05);return mix(c,hex(0xd0705c),s*.28f);}return R.pele;}});
 olhosP(P,R,H,0x2a1a16,0x8f867e,.0088,.018,.022);
 // véu claro
 static Saia S;S.rx={{1.04,.350},{1.14,.322},{1.24,.286},{1.32,.262},{1.42,.262},{1.54,.272},{1.66,.278}};S.rz={{1.04,.262},{1.14,.240},{1.24,.218},{1.32,.212},{1.42,.228},{1.54,.262},{1.66,.272}};S.oz={{1.04,-.040},{1.30,-.040},{1.45,-.018},{1.66,.008}};S.ox={{1.04,0},{1.30,.004},{1.66,.010}};S.y0=1.045;S.y1=1.655;
 S.dob=[](float th,float y){float w=th+.2f*sinf(2*th+1.f);return ss(1.50,1.10,y)*(.030f*prega(w,10,1.6f+y*5)+.010f*prega(w,17,y*7));};
 static F veuO=[](V p){V q=H.in(p);float e=ell(q,V(0,.042,-.030),V(.282,.286,.284));e=smax(e,1.60f-p.y,.03f);return smin(e,S.d(p),.05f);};
 // olhos fechados de riso, em arco para cima
 P.push_back({"risoc","escuro",V(-.4,1.3,-.1),V(.4,1.95,.4),.0026,[](V p){V q=H.in(p);float d=1e9;for(int s=-1;s<=1;s+=2){V e=q-OE(s);e.x*=s;float r=RO+.0075f;auto L=[&](float t){float x=t*r*.90f,y=.006f-7.5f*x*x;return V(x,y,sqrtf(max(r*r-x*x-y*y,0.f)));};V a=L(-.92);for(int i=1;i<=8;i++){V b=L(-.92+1.84*i/8);d=min(d,cap(e,a,b,.0052f,.0052f));a=b;}V o=L(.88);d=min(d,cap(e,o,o+V(.016,.002,-.006),.0046,.0010));}return d;},[](V,V){return hex(0x2a1a16);}});
 // cabelo prateado repartido ao meio
 static Mechas cb=cabeloLongo(20,.0245f,-.40f,.018f,.022f,2,.0065f,0,0);
 static F cabelo=[](V p){V q=H.in(p);if(len(q)>.62f)return len(q)-.54f;float d=ell(q,V(0,.045,-.030),V(.226,.236,.240));d=smax(d,-(q.y-mix(-.24f,.205f,ss(-.10,.17,q.z))),.03);d=cb.d(q,d);return smax(d,veuO(p)+.014f,.008f);};
 P.push_back({"cabelo","cabelo",V(-.42,1.12,-.36),V(.44,1.98,.38),.0046,cabelo,[](V p,V n){V q=H.in(p);float t=cb.tom(q);return mix(hex(0x7f7872),hex(0xefe9e1),cl(.18f+.62f*t+.30f*n.y));}});
 static auto veuA=[](V p){V q=H.in(p);float topo=dot(q,nor(V(0,-.42,1)))-(.030f+.010f*sinf(q.x*16));float a=fabsf(atan2f(p.x-.005f,p.z+.02f));float w=mix(.86f,1.10f,ss(1.05,1.35,p.y));float baixo=(w-a)*.26f;float t=ss(1.38,1.52,p.y);return mix(max(baixo,-.4f),topo,t);};
 static F veu=[](V p){float d=veuO(p);V q=H.in(p);float in=smin(ell(q,V(0,.042,-.030),V(.267,.271,.269)),S.d(p,-.016f),.05f);d=smax(d,-in,.006f);d=smax(d,veuA(p),.012f);return d*.8f;};
 P.push_back({"veu","pano",V(-.46,1.0,-.42),V(.46,2.00,.40),.0050,veu,[](V p,V n){return hex(0xf6d79a)*(1+.07f*fbm(p*20.f));}});
 P.push_back({"debrum","pano",V(-.46,1.0,-.42),V(.46,2.00,.40),.0040,[](V p){float f=fabsf(veuA(p)+.026f)-.0095f;f=min(f,fabsf(veuA(p)+.046f)-.0036f);if(p.y<1.16f)f=min(f,max(fabsf(p.y-1.078f)-.011f,veuA(p)));float s=veuO(p);return max(max(fabsf(veu(p))-.0046f,f),-s-.010f);},[](V,V){return hex(0xd0743c);}});
 // vestido de baixo e túnica
 static Saia U;U.rx={{.0,.402},{.25,.325},{.50,.240}};U.rz={{.0,.362},{.25,.292},{.50,.215}};U.y0=.012;U.y1=.46;U.dob=[](float th,float y){float w=th+.2f*sinf(2*th);return .034f*prega(w,13,.4f+y)*ss(.6,.1,y)+.012f*prega(w,22,y);};
 P.push_back({"saia","pano",V(-.46,-.01,-.42),V(.46,.50,.42),.0056,[](V p){float d=U.d(p);return smax(d,-max(U.d(p,-.03f),p.y-.10f),.01);},[](V p,V){return hex(0xf0dfc0)*(1+.08f*fbm(p*20.f));}});
 static Saia T;T.rx={{.22,.385},{.45,.322},{.70,.240},{.955,.168},{1.10,.182},{1.19,.184},{1.27,.170},{1.32,.150}};T.rz={{.22,.350},{.45,.290},{.70,.214},{.955,.146},{1.10,.166},{1.19,.152},{1.27,.114},{1.32,.100}};T.y0=.225;T.y1=1.285;
 T.dob=[](float th,float y){float w=th+.26f*sinf(2*th+1.9f)+.14f*sinf(3*th+.7f);float b=ss(.92,.35,y);return b*(.036f*prega(w,9,2.9f+y)+.013f*prega(w,16,1.f-y*1.6f))+.007f*ss(.95,1.08,y)*prega(w,9,y*4);};
 static V n1=nor(pD-cD),n2=nor(pE-cE);
 static F mgA=[](V p){return mangaS(p,oD+V(.02,-.012,0),cD,mix(cD,pD,.62),.066,.066,.092,.085,.007,1);},mgB=[](V p){return mangaS(p,oE+V(-.02,-.012,0),cE,mix(cE,pE,.66),.066,.066,.090,.085,.007,2.2);};
 static F ctA=[](V p){return dot(p-mix(cD,pD,.58),n1);},ctB=[](V p){return dot(p-mix(cE,pE,.60),n2);};
 static F ves=[](V p){float d=T.d(p);V b(fabsf(p.x)-.066f,p.y-1.115f,p.z-.095f);d=smin(d,len(b)-.060f,.06f);d=smax(d,-(len(V(p.x,(p.y-1.300f)*.85f,p.z-.080f))-.082f),.012);d=smax(d,-max(T.d(p,-.03f),p.y-.32f),.01f);float ca=ctA(p),c2=ctB(p);float a=smax(mgA(p),ca,.010),e=smax(mgB(p),c2,.010);a=smax(a,-max(mgA(p)+.014f,-ca-.075f),.005);e=smax(e,-max(mgB(p)+.014f,-c2-.075f),.005);float lm=p.y-1.300f;a=smax(a,lm,.01f);e=smax(e,lm,.01f);return smin(d,min(a,e),.03);};
 P.push_back({"vestido","pano",V(-.52,.20,-.42),V(.52,1.34,.46),.0054,ves,[](V p,V n){return hex(0x2c7f83)*(1+.12f*fbm(p*20.f));}});
 P.push_back({"bordam","pano",V(-.52,.20,-.42),V(.52,1.34,.46),.0040,[](V p){float f=1e9,y=p.y;if(y<.5f){float z=.013f*(2*fabsf(T.ang(p)*7.f-floorf(T.ang(p)*7.f)-.5f)*2-1);f=min(fabsf(y-.268f)-.016f,min(fabsf(y-.302f)-.0045f,min(fabsf(y-.372f)-.0045f,fabsf(y-.337f-z)-.0055f)));f=max(fabsf(T.d(p))-.0048f,f);}
   if(y>1.1f&&fabsf(p.x)<.12f&&p.z>0)f=min(f,max(fabsf(ves(p))-.0050f,fabsf(len(V(p.x,(p.y-1.300f)*.85f,p.z-.080f))-.082f-.012f)-.0100f));
   if(y>.70f&&y<1.32f){if(len(p-mix(cD,pD,.5))<.17f)f=min(f,max(fabsf(mgA(p))-.0048f,min(fabsf(ctA(p)+.024f)-.012f,fabsf(ctA(p)+.050f)-.0042f)));if(len(p-mix(cE,pE,.5))<.17f)f=min(f,max(fabsf(mgB(p))-.0048f,min(fabsf(ctB(p)+.024f)-.012f,fabsf(ctB(p)+.050f)-.0042f)));}return f;},[](V p,V){return hex(0xf0c877);}});
 P.push_back({"cinto","pano",V(-.26,.50,-.24),V(.26,1.03,.36),.0042,[](V p){float th=T.ang(p);float y=p.y-.955f+.014f*cosf(th);float d=max(T.d(p,.014f+.004f*sinf(y*170+th*2)),fabsf(y)-.036f);d=smax(d,-T.d(p,-.004),.004);V k(-.055,.940,.150);d=smin(d,ell(p,k,V(.030,.030,.020)),.01);for(int i=0;i<2;i++){Chain c=curva({k,k+V(-.012+.026*i,-.12,.040),k+V(-.030+.050*i,-.28-.04*i,.075)},.014,.020,.024,8);d=smin(d,c.d(p)+.003f*sinf(p.x*300),.008f);}return d*.85f;},[](V p,V){return mix(hex(0xc8622f),hex(0xe39a4e),cl(.5f+.7f*sinf(p.y*190)));}});
 // colar de contas e brincos
 P.push_back({"joias","ouro",V(-.36,1.08,-.10),V(.40,1.70,.36),.0030,[](V p){V q=H.in(p);V e(fabsf(q.x)-.214f,q.y+.070f,q.z-.022f);float d=sph(e,V(0,0,0),.0085);{V t(e.x,e.y+.026f,e.z);float a=len(V(len(V(0,t.y,t.z))-.018f,t.x,0))-.0045f;d=min(d,a);}return d*.8f;},[](V,V){return hex(0xf2b83e);}});
 P.push_back({"contas","gema",V(-.16,1.12,-.02),V(.16,1.36,.24),.0030,[](V p){float a=atan2f(p.x,p.z+.02f),s=min(pele(p),ves(p));float y0=1.300f-.055f*powf(max(cosf(a),0.f),2);float r=sqrtf(p.x*p.x+(p.z+.02f)*(p.z+.02f));float u=a*19/M_PI;u=(u-floorf(u)-.5f)*M_PI/19*r;return max(len(V(u*.9f,p.y-y0,s-.003f))-.0095f,fabsf(a)-.98f)*.8f;},[](V p,V){int i=(int)floorf(atan2f(p.x,p.z+.02f)*19/M_PI);return (i&1)?hex(0xc23b22):hex(0x2f8f8a);}});
 // cesto com pães
 static V ce=mE.out(V(-.010,.085,.030))+V(.0,.054,.0);
 P.push_back({"cesto","madeira",ce-V(.21,.12,.21),ce+V(.21,.16,.21),.0036,[](V p){V q=p-ce;float r=sqrtf(q.x*q.x+q.z*q.z),a=atan2f(q.z,q.x);float R0=.132f+.24f*(q.y+.055f);float d=smax(max(fabsf(r-R0)-.008f,fabsf(q.y)-.055f),-1.f,.01f);d=min(d,cyl(q+V(0,.052f,0),.128,.008,.006));int k=(int)floorf((q.y+.060f)/.0185f);float yy=q.y+.060f-(k+.5f)*.0185f;if(k>=0&&k<7){float z=len(V(r-R0-.004f-.0055f*sinf(a*14+k*M_PI),yy,0))-.0100f;d=min(d,z);}d=min(d,len(V(r-.161f,q.y-.062f,0))-.0125f+.0028f*sinf(a*60+atan2f(q.y-.062f,r-.161f)*2));return d*.7f;},[](V p,V){V q=p-ce;return mix(hex(0x9a6a35),hex(0xd9ae6c),cl(.5f+.45f*sinf(atan2f(q.z,q.x)*14+q.y*170)+.3f*nz(p*60.f)));}});
 struct Pa{V c;float r,h;float a,b;};static const Pa pa[]={{V(-.058,.052,.040),.074,.030,8,-6},{V(.064,.054,.030),.070,.030,-10,5},{V(.002,.056,-.066),.074,.030,4,8},{V(.012,.096,.020),.076,.030,-7,-8}};
 P.push_back({"paes","chao",ce-V(.20,.05,.20),ce+V(.20,.18,.20),.0036,[](V p){float d=1e9;for(auto&k:pa){V q=rotm(ce+k.c,k.r*900,k.a,k.b).in(p);float e=ell(q,V(),V(k.r,k.h,k.r));for(int i=-1;i<=1;i++)e=smax(e,-cap(q,V(-.045,k.h*1.02f-.10f*i*i*.028f,i*.028f),V(.045,k.h*1.02f-.10f*i*i*.028f,i*.028f),.0050,.0050),.006f);d=min(d,e);}return d*.85f;},[](V p,V n){float m=1e9;float co=0;for(auto&k:pa){V q=rotm(ce+k.c,k.r*900,k.a,k.b).in(p);float e=ell(q,V(),V(k.r,k.h,k.r));if(e<m){m=e;co=ss(-.0005,-.0045,e);}}V c=mix(hex(0xb9702f),hex(0xe0a65a),cl(.45f+.5f*fbm(p*24.f)+.25f*(1-n.y)));return mix(c,hex(0xf6e0b4),co);}});
 // tenda: varas, teto em ponta, sanefa e cortinas presas dos lados
 static const float ZF=-.235f,ZB=-.440f,AX=.530f,YA=2.235f,YE=1.830f;
 static auto teto=[](float x,float z){float u=cl(fabsf(x)/AX,0,1.2f);float v=(z-ZB)/(ZF-ZB);return mix(YA,YE,u)-.050f*sinf(M_PI*min(u,1.f))-.045f*sinf(M_PI*cl(v));};
 P.push_back({"varas","madeira",V(-.68,-.03,-.62),V(.68,2.36,-.14),.0044,[](V p){V a(fabsf(p.x),p.y,p.z);float d=1e9;for(float z:{ZF,ZB}){d=min(d,cap(a,V(AX+.012f,-.02f,z),V(AX,YE+.055f,z),.0205,.0170));}d=min(d,cap(p,V(0,YA-.012f,ZF+.05f),V(0,YA-.012f,ZB-.04f),.0180,.0160));d=min(d,cap(a,V(AX,YE-.005f,ZF),V(0,YA-.014f,ZF),.0150,.0150));d=min(d,cap(a,V(AX,YE-.005f,ZB),V(0,YA-.014f,ZB),.0150,.0150));return d+.0022f*sinf(p.y*14+2*nz(p*9.f));},[](V p,V){return mix(hex(0x6b4526),hex(0xa87848),cl(.5f+.8f*fbm(V(p.x*40,p.y*7,p.z*40))));}});
 static F lona=[](V p){float ax=fabsf(p.x);float y=teto(p.x,p.z);float d=smax(fabsf(p.y-y-.010f)*.80f-.0105f,max(ax-AX-.050f,max(p.z-ZF-.040f,ZB-.035f-p.z)),.008f);
   // sanefa em bicos
   float u=p.x/.115f;u=u-floorf(u)-.5f;float bico=.085f+.055f*sqrtf(max(0.f,1-4*u*u));float yf=teto(p.x,ZF);float s=max(fabsf(p.z-ZF-.045f-.006f*sinf(p.x*40))-.0100f,max(ax-AX-.050f,max(p.y-yf-.015f,yf-bico-p.y)));d=smin(d,s,.012f);
   return d*.8f;};
 static V TE=hex(0x6b3a24),TC=hex(0xe9cf9f);
 P.push_back({"tenda","pano",V(-.70,1.45,-.66),V(.70,2.32,-.12),.0056,lona,[](V p,V n){return TE*(1+.16f*fbm(p*18.f));}});
 P.push_back({"tendal","pano",V(-.70,1.45,-.66),V(.70,2.32,-.12),.0046,[](V p){float u=p.x/.23f;u=(u-floorf(u)-.5f)*.23f;float f=max(min(fabsf(u)-.026f,fabsf(fabsf(u)-.046f)-.0058f),max(p.z-ZF+.004f,teto(p.x,p.z)-p.y));float y=teto(p.x,p.z);float v=p.x/.115f;v=v-floorf(v)-.5f;float bico=.085f+.055f*sqrtf(max(0.f,1-4*v*v));float yf=teto(p.x,ZF);if(p.z>ZF)f=min(f,fabsf(p.y-yf+bico-.018f)-.0075f);return max(fabsf(lona(p))-.0050f,f);},[](V,V){return TC;}});
 // cortinas
 static F cort=[](V p){float s=p.x<0?-1.f:1.f;float ax=fabsf(p.x);float no=.98f;float t=ss(.0f,1.f,cl((p.y-no)/(YE-.06f-no)));float dentro=p.y>no?mix(.455f,.270f,t):mix(.455f,.390f,ss(no,.15f,p.y));float larg=(AX+.030f-dentro)*.5f,cx=AX+.030f-larg;float u=(ax-cx)/larg;
   float amp=.030f*mix(.45f,1.f,cl(fabsf(p.y-no)*3));float z=ZF-.040f+amp*sinf(u*8.5f+s*.6f+(p.y-no)*1.2f*u)+.010f*sinf(u*15+p.y*3);float esp=mix(.026f,.019f,cl(fabsf(p.y-no)*4));float d=smax(fabsf(p.z-z)*.55f-esp*.6f,max(ax-cx-larg,cx-larg-ax)*.9f,.010f);d=smax(d,max(p.y-YE-.10f,.030f-p.y),.01f);return d*.75f;};
 P.push_back({"cortina","pano",V(-.68,-.01,-.42),V(.68,1.98,-.12),.0056,cort,[](V p,V n){float ax=fabsf(p.x);return mix(hex(0xb5532d),hex(0x9a4122),cl(.5f+.9f*fbm(p*16.f)));}});
 P.push_back({"laco","ouro",V(-.68,.88,-.44),V(.68,1.08,-.10),.0036,[](V p){V q(fabsf(p.x)-.522f,p.y-.980f,p.z-ZF+.040f);float a=atan2f(q.z,q.x);float d=len(V(len(V(q.x,0,q.z*1.25f))-.066f,q.y,0))-.0140f+.0026f*sinf(a*20+atan2f(q.y,1.f)*3);return d*.75f;},[](V,V){return hex(0xeab54a);}});
 // chão: areia e tapete
 P.push_back({"base","chao",V(-.76,-.20,-.76),V(.76,.03,.76),.0070,[](V p){float a=atan2f(p.z,p.x),r=sqrtf(p.x*p.x+p.z*p.z);float R0=.690f+.012f*sinf(5*a+2)+.008f*sinf(9*a);float d=smax(max(r-R0,-p.y-.168f),p.y+.012f-.012f*nz(p*V(5,0,5)),.040f);if(p.y<-.04f)d+=.012f*fabsf(fbm(p*V(7,12,7),3));return d*.85f;},[](V p,V n){V c=mix(hex(0xc58f55),hex(0xecc88e),cl(.45f+.45f*n.y+.5f*fbm(p*9.f)));return c*(1+.10f*nz(p*120.f));}});
 static M tp=rotm(V(0,-.002,.10),0,0,0);
 static F tapB=[](V p){V q=tp.in(p);return box(q,V(.455f+.004f*sinf(q.z*30),.0130,.330),.010)+.0010f*sinf(q.x*210)*ss(.0,.012,q.y);};
 P.push_back({"tapete","chao",V(-.56,-.03,-.30),V(.56,.03,.50),.0050,tapB,[](V p,V){return hex(0xa8332b)*(1+.12f*nz(p*90.f));}});
 static auto alto=[](V p,float f){V q=tp.in(p);return max(max(f,fabsf(q.y-.0125f)-.0035f),max(fabsf(q.x)-.449f,fabsf(q.z)-.324f))*.8f;};
 P.push_back({"tapete1","chao",V(-.56,-.03,-.30),V(.56,.03,.50),.0044,[](V p){V q=tp.in(p);float z=fabsf(q.z);float los=fabsf(q.x-roundf(q.x/.22f)*.22f)*.60f+z*.8f;return alto(p,min(fabsf(z-.300f)-.022f,min(fabsf(z-.150f)-.012f,fabsf(los-.056f)-.011f)));},[](V p,V){return hex(0x21406b)*(1+.10f*nz(p*90.f));}});
 P.push_back({"tapete2","chao",V(-.56,-.03,-.30),V(.56,.03,.50),.0044,[](V p){V q=tp.in(p);float z=fabsf(q.z);float zz=.026f*(2*fabsf(q.x*8.8f-floorf(q.x*8.8f)-.5f)*2-1);float los=fabsf(q.x-roundf(q.x/.22f)*.22f)*.60f+z*.8f;float d=alto(p,min(min(fabsf(z-.268f)-.007f,fabsf(z-.215f-zz)*.72f-.0085f),los-.022f));float u=q.z/.030f;u=(u-floorf(u)-.5f)*.030f;return min(d,max(len(V(u,q.y+.002f,0))-.0068f,max(max(fabsf(q.x)-.505f,.440f-fabsf(q.x)),fabsf(q.z)-.318f))*.8f);},[](V p,V){return hex(0xf0c877);}});
 // pontas dos pés
 P.push_back({"couro","couro",V(-.2,-.01,.20),V(.2,.09,.46),.0044,[](V p){V a(fabsf(p.x),p.y,p.z);float d=ell(a,V(.095,.034,.355),V(.046,.028,.075));return smax(d,.012f-p.y,.006f);},[](V p,V){return hex(0x7a4a2a);}});
 meta=metaJ(R,H,"#6a4526","");return P;}
