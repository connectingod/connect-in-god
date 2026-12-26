#include "roupa.h"
#include "boneco.h"
// mechas de cabelo comprido repartido ao meio (referencial da cabeça)
Mechas cabeloLongo(int J,float r,float fim,float onda,float abre,int cam,float k,float corte,float meio){Mechas m;m.k=k;for(int c=0;c<cam;c++)for(int s=-1;s<=1;s+=2)for(int j=0;j<=J;j++){float t=(j+(c&1)*.5f)/J;if(t>1)continue;float g0=mix(34,179,t)*M_PI/180;auto pt=[&](float g,float y,float e){float yy=cl((y-.035f)/.232f,-1,1);float ra=y<.035f?1:sqrtf(1-yy*yy);float a=.222f*ra+e,b=.232f*ra+e;return V(s*sinf(g)*a,y,-.02f+cosf(g)*b);};
  float o=.016f+.010f*c+.007f*hsh(j*3.3f+c*17+s);V p0(s*(.004f+.004f*c),.275f-.006f*c-.055f*powf(max(0.f,1-t*2.6f),1.6f)-.03f*ss(.6,1,t),mix(.135f,-.13f,powf(t,.8f)));float g1=g0,g2=max(g0,(float)(82*M_PI/180)),g3=max(g0,(float)(98*M_PI/180));
  float L=fim+.05f*hsh(j*5.1f+c*3+s*2)-.04f*(t>.5f);
  vector<V>q{p0,pt(mix(g0,g1,.5f)*.96f,.215f,o),pt(mix(g1,g2,.55f),.105f,o),pt(g2,.0f,o+.004f),pt(g3,-.13f,o+.008f+abre*.35f)};if(L<-.24f)q.push_back(pt(g3,(-.13f+L)*.5f,o+.005f+abre*.8f));q.push_back(pt(g3+.05f*s*0,L,o+abre));
  Chain h=curva(q,r*.62f,r*(.95f+.3f*hsh(j+c*9.f)),r*.22f,24,onda,9.f+3*hsh(j*2.2f+c),j*1.9f+c*2+s);m.c.push_back(h);}
 return m;}
vector<Parte> moises(string&meta){vector<Parte>P;
 static Rosto R;R.velho=1;R.pele=hex(0xb98663);R.labio=hex(0xa8695a);R.iris=hex(0x4a3524);R.palp=.255;R.sorri=.9;R.maxi=1.04;R.olharx=-.04;R.olhary=.02;
 static M H=rotm(V(-.005,1.690,.055),-8,2,3);
 static V oD(-.215,1.300,-.005),cD(-.405,1.060,.075),pD(-.465,1.150,.315);static M mD;mD.o=pD;mD.y=nor(V(-.12,.10,1));mD.x=nor(V(0,1,0)-mD.y*mD.y.y);mD.z=cross(mD.x,mD.y);
 static V oE(.215,1.300,-.005),cE(.420,1.020,.080),pE(.335,.945,.300);static M mE;mE.o=pE;mE.y=nor(V(-.75,-.02,.55));mE.z=nor(V(0,1,.05)-mE.y*dot(mE.y,V(0,1,.05)));mE.x=cross(mE.y,mE.z);
 static Mao fD{1.20,1.35,.9,.95,.02,1.10},fE{.55,.75,.5,.7,.03,1.10};
 // braço direito com juntas (26/12/2026): ele ergue a vara sobre o mar
 static Br BD{oD,cD,pD,mD,fD,1},BE{oE,cE,pE,mE,fE,-1},BM{oD+V(.02,.012,0),cD,pD,mD,fD,1};
 static M pe1=rotm(V(.115,.012,.215),14,0,0),pe2=rotm(V(-.115,.012,.215),-14,0,0);
 // tábuas
 static M tb=rotm(V(.262,1.155,.372),14,-10,-10);
 static F tabuas=[](V p){V q=tb.in(p);float d=1e9;for(int s=-1;s<=1;s+=2){V a=q-V(s*.0745f,0,s*.004f);float x=max(fabsf(a.x)-.058f,0.f);float top=a.y>.115f?sqrtf(powf(max(a.y-.115f,0.f)*1.15f,2)+a.x*a.x)-.070f:fabsf(a.x)-.070f;float f=smax(max(top,-(a.y+.185f)),fabsf(a.z)-.020f,.012f);
   for(int i=0;i<5;i++){float y=.105f-.058f*i;float w=.044f-(i==0?.012f:0);for(int c=0;c<(i?5:3);c++){float cx=((c-(i?2:1))*.0185f);uint32_t hh=(uint32_t)(hsh(i*7.1f+c*3.7f+s)*997);V u(a.x-cx,a.y-y,fabsf(a.z)-.0195f);float z=.0040f;float g=1e9;if(hh%3!=0)g=min(g,cap(u,V(-.0045,.013,0),V(-.0045,-.013,0),z,z));if(hh%2)g=min(g,cap(u,V(-.0045,.012,0),V(.005,.006,0),z,z));if(hh%5>1)g=min(g,cap(u,V(-.0045,-.001,0),V(.005,-.006,0),z,z));if(hh%3==0){g=min(g,cap(u,V(.004,.013,0),V(-.004,-.013,0),z,z));g=min(g,cap(u,V(-.005,.004,0),V(.005,.004,0),z,z));}f=smax(f,-g,.0014f);}}d=min(d,f);}return d+.0035f*fbm(p*26.f,3);};
 P.push_back({"tabuas","pedra",V(.02,.90,.18),V(.52,1.46,.56),.0032,tabuas,[](V p,V n){V q=tb.in(p);float fund=ss(.0205,.0178,fabsf(q.z))*(fabsf(q.y)<.16&&fabsf(n.z)>.2);return mix(hex(0xb7ab98),hex(0x6f6455),fund*.75f)*(1+.24f*fbm(p*18.f));}});
 static F pele=[](V p){float d=cabeca(H.in(p),R);
  float b=smin(cap(p,cE,pE,.050,.036),mao(mE.in(p),fE,-1),.03);d=min(d,b);
  return min(d,min(pe(pe1.in(p)),pe(pe2.in(p))));};
 P.push_back({"pele","pele",V(-.62,0,-.32),V(.62,2.0,.62),.0042,pele,[](V p,V n){V q=H.in(p);if(len(q)<.42&&q.y>-.30)return corPele(q,n,R);return R.pele*(1+.10f*fbm(p*25.f));}});
 P.push_back({"jadp","pele",V(-.62,.92,-.02),V(-.33,1.32,.62),.0042,[](V p){return smin(cap(p,cD,pD,.050,.036),mao(mD.in(p),fD,1),.03);},[](V p,V n){return R.pele*(1+.10f*fbm(p*25.f));}});
 P.push_back({"pisca","pele",V(-.4,1.35,-.1),V(.4,2.0,.4),.0034,[](V p){return pisca(H.in(p),R);},[](V p,V n){V c=R.pele;return V(c.x*.93f,c.y*.82f,c.z*.76f);}});
 P.push_back({"piscac","escuro",V(-.4,1.35,-.1),V(.4,2.0,.4),.0026,[](V p){return piscaC(H.in(p),R);},[](V,V){return hex(0x4a3a32);}});
 P.push_back({"cilios","escuro",V(-.4,1.4,-.2),V(.4,2.0,.4),.0024,[](V p){return cilios(H.in(p),R);},[](V,V){return hex(0x4a3a32);}});
 // cabelo e barba
 static Mechas cb;if(cb.c.empty()){Mechas t=cabeloLongo(21,.0235f,-.31f,.011f,.030f,2,.0065f,0,0);cb.k=.0065f;int n=t.c.size()/4;for(size_t i=0;i<t.c.size();i++)if((int)(i%n)>n*.36f)cb.c.push_back(t.c[i]);
   auto cr=[](float g,float y,float e){float yy=cl((y-.035f)/.232f,-1,1);float ra=y<.035f?1:sqrtf(1-yy*yy);return V(sinf(g)*(.222f*ra+e),y,-.02f+cosf(g)*(.232f*ra+e));};
   for(int c=0;c<2;c++)for(int s=-1;s<=1;s+=2)for(int i=0;i<=12;i++){float u=(i+.5f*c)/12.f;if(u>1.02f)continue;float a=u*1.42f;V r0(s*(.012f+.196f*sinf(a)),.222f-.175f*powf(u,1.7f),.150f-.085f*u*u);float g=s*mix(168,104,powf(u,.7f))*M_PI/180,o=.014f+.012f*c+.008f*hsh(i*3.7f+c*5+s);
     V p1=r0+V(s*.012f*u,.034f-.022f*u,-.050f)+V(0,.006f*hsh(i*9.f+s),0),p2(s*(.030f+.185f*sinf(a*.98f)),.262f-.150f*powf(u,1.5f)+.6f*o*(1-u),-.030f-.015f*u);p2=p2+nor(p2)*(o*.7f);
     vector<V>q{r0,p1,p2,cr(g,.085f-.06f*u,o),cr(g,-.09f,o+.010f),cr(g,-.20f,o+.018f),cr(g,-.31f-.05f*hsh(i*5.f+c),o+.026f)};cb.c.push_back(curva(q,.0135f,.0245f,.0055f,28,.010f,9.f+3*hsh(i*2.f+c),i*1.7f+s));}}
 static Mechas bb;if(bb.c.empty()){bb.k=.0075;for(int c=0;c<3;c++){int N=c==2?11:19;for(int i=0;i<=N;i++){float u=2.f*i/N-1+(c==1?1.f/N:0);if(fabsf(u)>1)continue;float a=u*(c==2?46:82)*M_PI/180;float au=fabsf(u);V r0(.196f*sinf(a),-.186f+.200f*powf(au,2.1f)+(c==1?.030f:0),.010f+.160f*cosf(a)-.02f*au);if(c==2)r0=V(.080f*sinf(a)*1.2f,-.168f+.012f*au,.198f-.05f*au*au);
    float lg=-.60f+.20f*powf(au,1.4f)+.05f*hsh(i*3.7f+c*5)-(c==2?.02f:0);V t(.088f*u,lg,.205f-.055f*au+.02f*(c==2));V m1=mix(r0,t,.33)+V(.030f*u,-.01f,.045f*(1-.5f*au)),m2=mix(r0,t,.68)+V(.022f*u,0,.030f);
    bb.c.push_back(curva({r0,m1,m2,t},.020f,.0235f,.0055f,20,.010f,10.f+3*hsh(i*1.3f+c),i*2.1f+c));}}
   for(int s=-1;s<=1;s+=2)for(int i=0;i<5;i++){float o=i/4.f;bb.c.push_back(curva({V(s*(.006f+.004f*i),-.080f-.006f*i,.226f-.003f*i),V(s*(.045f+.008f*o),-.098f-.012f*o,.214f+.004f*o),V(s*(.092f+.014f*o),-.150f-.012f*o,.186f),V(s*(.112f+.012f*o),-.235f-.035f*o,.182f)},.0105f,.0135f,.004f,16,.004f,8,i));}
   for(int s=-1;s<=1;s+=2)for(int i=0;i<5;i++){float y=.075f-.035f*i;bb.c.push_back(curva({V(s*.212f,y,.055f-.004f*i),V(s*.216f,y-.06f,.066f),V(s*.206f,y-.13f,.075f)},.014f,.018f,.008f,8,.003f,6,i));}}
 static F cabelo=[](V p){V q=H.in(p);float l=len(q-V(0,-.12f,0));if(l>.72f)return l-.60f;float d=ell(q,V(0,.045,-.030),V(.226,.236,.240));d=smax(d,-(q.y-mix(-.24f,.205f,ss(-.10,.17,q.z))),.03);d=smin(d,ell(q,V(0,-.18,-.12),V(.20,.17,.12)),.05);return cb.d(q,d);};
 static F barba=[](V p){V q=H.in(p);float l=len(q-V(0,-.28f,.10f));if(l>.52f)return l-.42f;float d=ell(q,V(0,-.285,.125),V(.125,.150,.085));d=smax(d,q.y+.185f,.03);return bb.d(q,d);};
 static C grisa=[](V p,V n){V q=H.in(p);bool B=len(q-V(0,-.28f,.10f))<.40f&&q.z>.02f;float t=(B?bb:cb).tom(q);return mix(hex(0x8f867c),hex(0xe6dfd3),cl(.12f+.80f*t+.22f*n.y));};
 P.push_back({"cabelo","cabelo",V(-.42,1.26,-.40),V(.42,2.08,.36),.0046,cabelo,grisa});
 P.push_back({"barba","cabelo",V(-.32,1.02,-.02),V(.32,1.86,.44),.0040,barba,grisa});
 P.push_back({"sobr","cabelo",V(-.4,1.6,-.1),V(.4,2.0,.4),.0028,[](V p){return sobr(H.in(p),R,.0165,.008,.010);},[](V,V){return hex(0xd9d2c7);}});
 // túnica clara
 static Saia T;T.rx={{.0,.345},{.45,.285},{.93,.222},{1.15,.232},{1.28,.215},{1.36,.150},{1.42,.100}};T.rz={{.0,.305},{.45,.250},{.93,.180},{1.15,.182},{1.28,.158},{1.36,.125},{1.42,.098}};T.y0=.025;T.y1=1.415;
 T.dob=[](float th,float y){float w=th+.25f*sinf(2*th+.4f)+.15f*sinf(3*th+1.f);float b=ss(.96,.25,y);return b*(.026f*prega(w,9,.6f+y*.9f)+.012f*prega(w,15,2.f-y*1.6f))+.012f*ss(.95,1.10,y)*ss(1.34,1.2,y)*prega(w,10,y*4);};
 static F tun=[](V p){float d=T.d(p);d=smax(d,-max(T.d(p,-.03f),p.y-.12f),.01);float b=manga(p,oE,cE,mix(cE,pE,.80),.085,.066,.058,.0,.005,2);
   V n2=nor(pE-cE);b=smax(b,dot(p-mix(cE,pE,.80),n2),.012);return smin(d,b,.03);};
 static V LI=hex(0xe4d3b1),VI=hex(0x86342c),OU=hex(0xd9a441);
 P.push_back({"tunica","pano",V(-.56,.0,-.38),V(.56,1.46,.40),.0056,tun,[](V p,V n){return LI*(1+.10f*fbm(p*22.f));}});
 P.push_back({"jadt","pano",V(-.60,.92,-.06),V(-.30,1.26,.40),.0050,[](V p){return mangaA(p,BD,.80,.066,.058,.0,.005,1);},[](V p,V n){return LI*(1+.10f*fbm(p*22.f));}});
 // faixa da cintura
 P.push_back({"cinto","pano",V(-.30,.60,-.26),V(.30,1.05,.34),.0046,[](V p){float th=T.ang(p);float y=p.y-.930f-.014f*sinf(th+.6f);float d=max(T.d(p,.022f+.007f*sinf(y*150+th*2)),fabsf(y)-.052f);d=smax(d,-T.d(p,-.004),.004);V k(-.050,.925,.206);d=smin(d,ell(p,k,V(.036,.040,.024)),.012);for(int i=0;i<2;i++){Chain c=curva({k,k+V(-.012+.03*i,-.12,.040),k+V(-.030+.055*i,-.265-.03*i,.062)},.017,.022,.026,8);d=smin(d,c.d(p)+.004f*sinf(p.x*300),.008);}return d*.85f;},[](V p,V){return mix(hex(0x3d5a73),hex(0x5d8099),cl(.5f+.7f*sinf(p.y*190)));}});
 // manto
 static Saia N;N.rx={{.10,.405},{.45,.350},{.93,.282},{1.15,.285},{1.28,.258},{1.36,.180},{1.43,.128}};N.rz={{.10,.360},{.45,.312},{.93,.240},{1.15,.236},{1.28,.198},{1.36,.152},{1.43,.120}};N.y0=.105;N.y1=1.430;
 N.dob=[](float th,float y){float w=th+.22f*sinf(2*th+1.4f)+.12f*sinf(3*th+.3f);float b=ss(1.25,.25,y);return b*(.034f*prega(w,8,2.f+y*.8f)+.012f*prega(w,14,y*1.7f));};
 static auto abre=[](V p){float a=fabsf(N.ang(p)-.02f);float w=mix(.74f,.36f,ss(.1,1.25,p.y))+.05f*sinf(p.y*7);return (w-a)*mix(.36f,.17f,ss(.1,1.35,p.y));};
 static F mgA=[](V p){return manga(p,oD+V(.02,.012,0),cD,mix(cD,pD,.58),.112,.098,.104,.10,.008,1);},mgB=[](V p){return manga(p,oE+V(-.02,.012,0),cE,mix(cE,pE,.60),.112,.098,.104,.10,.008,2.4);};
 static V n1=nor(pD-cD),n2=nor(pE-cE);static F ctA=[](V p){return dot(p-mix(cD,pD,.56),n1);},ctB=[](V p){return dot(p-mix(cE,pE,.58),n2);};
 static F manto=[](V p){float d=max(N.d(p),-N.d(p,-.024f));d=smax(d,abre(p),.014);float cb_=ctB(p);
   float b=smax(mgB(p),cb_,.012);
   b=smax(b,-max(mgB(p)+.016f,-cb_-.13f),.006);
   float m=b;m=smax(m,-N.d(p,-.024f),.01);return smin(d,m,.05);};
 static F barraM=[](V p){float y=p.y;float d=1e9;if(y<.32f){float f=min(fabsf(y-.165f)-.013f,min(fabsf(y-.205f)-.0045f,fabsf(y-.128f)-.0045f));d=max(max(fabsf(manto(p))-.0048f,f),-N.d(p,-.010f));}
   if(y>.70f&&y<1.4f){float b=ctB(p);if(len(p-mix(cE,pE,.55))<.155f)d=min(d,max(fabsf(mgB(p))-.0048f,min(fabsf(b+.030f)-.010f,fabsf(b+.054f)-.0042f)));}return d;};
 P.push_back({"manto","pano",V(-.62,.07,-.46),V(.62,1.48,.48),.0056,manto,[](V p,V n){return VI*(1+.14f*fbm(p*20.f));}});
 P.push_back({"barra","pano",V(-.62,.07,-.46),V(.62,1.48,.48),.0050,barraM,[](V p,V){return hex(0xe9cf9a);}});
 // manga direita do manto: braço, antebraço e o galão da boca, que vão com as juntas
 static auto mgF=[](V p){V n=nor(pD-cD),e=mix(cD,pD,.58);return mangaS(p,cD,mix(cD,pD,.29),e+n*.03f,.098,.101,.104,.10,.008,1);};
 auto vm=[](V p,V n){return VI*(1+.14f*fbm(p*20.f));};
 P.push_back({"jsdm","pano",V(-.60,.86,-.22),V(-.02,1.48,.26),.0056,[](V p){return smin(mangaC(p,BM,.112,.098,.008,1),sph(p,BM.o+V(.045,.0,-.005),.108),.04f);},vm});
 P.push_back({"jadm","pano",V(-.64,.80,-.10),V(-.24,1.30,.40),.0056,[](V p){return mangaA(p,BD,.58,.098,.104,.10,.008,1);},vm});
 P.push_back({"jadb","pano",V(-.64,.80,-.10),V(-.24,1.30,.40),.0050,[](V p){float a=ctA(p)-.004f;return max(fabsf(mgF(p))-.0048f,min(fabsf(a+.030f)-.010f,fabsf(a+.054f)-.0042f));},[](V p,V){return hex(0xe9cf9a);}});
 // sandálias
 P.push_back({"couro","couro",V(-.24,-.01,.10),V(.24,.12,.46),.0044,[](V p){float d=1e9;for(auto&f:{pe1,pe2}){V w=f.in(p);d=min(d,min(sola(w),tiras(w)));}return d;},[](V p,V){return hex(0x6f4526)*(1+.2f*fbm(p*30.f));}});
 // cajado nodoso
 static V g=mD.out(V(0,.110,.038));static Chain vara=curva({V(g.x-.030,-.0,g.z+.050),V(g.x-.012,.55,g.z+.022),g,V(g.x+.012,1.62,g.z-.018),V(g.x+.010,1.96,g.z-.03)},.0230,.0235,.0265,30,.006,14,1);
 static Chain gan=curva({V(g.x+.010,1.95,g.z-.03),V(g.x-.010,2.075,g.z-.03),V(g.x-.085,2.150,g.z-.028),V(g.x-.150,2.095,g.z-.022),V(g.x-.142,2.015,g.z-.018)},.0265,.0240,.0150,22);
 P.push_back({"jadcaj","madeira",V(-.80,-.02,.20),V(-.36,2.22,.62),.0044,[](V p){float d=smin(vara.d(p),gan.d(p),.02);for(float y:{.42f,.93f,1.50f,1.84f}){V k;float m=1e9;for(auto&w:vara.p)if(fabsf(w.y-y)<m){m=fabsf(w.y-y);k=w;}d=smin(d,sph(p,k+V(.016f*sinf(y*9),0,.016f*cosf(y*9)),.019f),.022f);}return d+.0024f*sinf(atan2f(p.z-g.z,p.x-g.x)*5+p.y*12+2*nz(p*9.f));},[](V p,V){return mix(hex(0x5e3b20),hex(0x9a6a3d),cl(.5f+.8f*fbm(V(p.x*40,p.y*7,p.z*40))));}});
 // base de rocha
 static F base=[](V p){float a=atan2f(p.z,p.x);float R0=.650f+.020f*sinf(4*a+2)+.012f*sinf(7*a);float d=cyl(p-V(0,-.085,0),R0,.082,.022);return d;};
 P.push_back({"base","chao",V(-.74,-.20,-.74),V(.74,.10,.74),.0070,[](V p){float d=base(p);float l=.016f*fabsf(sinf(p.y*46+2.5f*fbm(p*5.f)));d+=.030f*fabsf(fbm(p*V(6,9,6),3))*ss(.0,-.05,p.y)+l*ss(-.02,-.05,p.y);d+=-.010f*fbm(p*10.f,3)*ss(-.03,0,p.y)*.6f;
    for(auto&k:{V(-.40,.005,-.18),V(-.30,.0,-.36),V(.10,.0,-.46),V(-.10,-.005,.50)}){V q=p-k;float r=k.y>.004?.105f:.070f;d=smin(d,box(rotm(V(),k.x*200,k.z*40,k.x*60).in(q),V(r,r*.62f,r*.8f),.03)+.02f*fbm(p*12.f,3),.02f);}return d*.8f;},[](V p,V n){V c=mix(hex(0x9c6a48),hex(0xd9a877),cl(.5f+.9f*fbm(p*V(5,16,5))));return mix(c,hex(0xe6c79c),ss(.6,1,n.y)*.55f)*(1+.12f*fbm(p*40.f));}});
 // sarça que queima
 static V sb(.435,-.01,.020);static vector<Chain>gl;static vector<pair<V,V>>fo;if(gl.empty())for(int i=0;i<11;i++){float a=i*2.399f,inc=.25f+.55f*hsh(i*3.f);V d(cosf(a)*inc,1,sinf(a)*inc);float L=.20f+.10f*hsh(i*7.f);V t=sb+nor(d)*L;V m=sb+nor(d)*(L*.5f)+V(0,.02,0);gl.push_back(curva({sb+V(cosf(a)*.012f,0,sinf(a)*.012f),m,t},.0105,.0075,.0035,8));for(int j=0;j<6;j++){float u=.40f+.12f*j;V b=mix(sb,t,u)+V(0,.02f*(1-u),0);float q=j*2.4f+i;V n=nor(V(cosf(q),.5,sinf(q)));fo.push_back({b+n*.018f,n});}}
 P.push_back({"galhos","madeira",V(.18,-.03,-.24),V(.70,.36,.28),.0040,[](V p){float d=1e9;for(auto&c:gl)d=smin(d,c.d(p),.008f);return d;},[](V,V){return hex(0x5b3a22);}});
 P.push_back({"folhas","chao",V(.15,-.0,-.27),V(.73,.40,.31),.0040,[](V p){float d=1e9;for(auto&f:fo){V q=p-f.first;float l=len(q);if(l>.05f){d=min(d,l-.024f);continue;}M m=frame(V(),f.second,V(.3,1,.2));V w=m.in(q);d=min(d,ell(w,V(0,.006,0),V(.0135,.022,.0055)));}return d;},[](V p,V){return mix(hex(0x5c7a34),hex(0x9fae52),cl(.5f+nz(p*30.f)));}});
 static vector<Chain>fg;if(fg.empty())for(int i=0;i<10;i++){float a=i*2.399f,r=.030f+.075f*hsh(i*4.f);V b=sb+V(cosf(a)*r,.07f+.10f*hsh(i*2.f),sinf(a)*r);float h=.13f+.11f*hsh(i*5.f);fg.push_back(curva({b,b+V(.018f*sinf(i*2.f),h*.45f,.012f*cosf(i*3.f)),b+V(-.012f*sinf(i*2.f),h,.0)},.030,.0235,.0020,12));}
 P.push_back({"fogo","fogo",V(.20,.02,-.24),V(.68,.52,.28),.0046,[](V p){float d=1e9;for(auto&c:fg)d=smin(d,c.d(p),.028f);return d;},[](V p,V){float t=cl((p.y-.08f)/.34f);return mix(mix(hex(0xffc93c),hex(0xff7a14),ss(.05,.40,t)),hex(0xe02a0c),ss(.35,.95,t));}});
 char b[900];snprintf(b,900,"{\"olhos\":[[%f,%f,%f],[%f,%f,%f]],\"r\":%f,\"frente\":[%f,%f,%f],\"cima\":[%f,%f,%f],\"iris\":\"#5a4230\",\"olhar\":[%f,%f],\"azr\":-8,\"fogo\":[%f,%f,%f]}",H.out(OE(-1)).x,H.out(OE(-1)).y,H.out(OE(-1)).z,H.out(OE(1)).x,H.out(OE(1)).y,H.out(OE(1)).z,RO,H.z.x,H.z.y,H.z.z,H.y.x,H.y.y,H.y.z,R.olharx,R.olhary,sb.x,sb.y+.25,sb.z);meta=b;meta.pop_back();meta+=rigJ(BD,BE)+"}";return P;}
