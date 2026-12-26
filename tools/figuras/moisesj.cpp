// Moisés com juntas, para as ilustrações em 3D (Êxodo 14): cabelo e barba do personagem de tools/personagens, túnica clara, manto vermelho e faixa azul. O cajado é feito pela página
#include "corpo.h"
vector<Parte> moisesj(string&meta){vector<Parte>P;auto poe=[&](int cam,Parte q){camadaDe[q.nome]=cam;P.push_back(q);};
 static Corpo B;B.f=.96f;B.KH=.700f;B.H=rotm(V(0,1.624f,.034f),0,0,0);Rosto&R=B.R;R.velho=1;R.pele=hex(0xb98663);R.labio=hex(0xa8695a);R.iris=hex(0x4a3524);R.palp=.27;R.sorri=.75;R.maxi=1.04;
 B.mD=Mao{1.20,1.35,.9,.95,.02,1.0};B.mE=Mao{.10,.14,.10,.12,.09,1.0};
 poePele(B,poe,.0048f,false);
 for(auto&q:P)if(q.nome=="bracoD"||q.nome=="bracoE"){int l=q.nome=="bracoD"?-1:1;F g=q.f;q.f=[g,l](V p){V a=esp(p,l);float L=len(JW-JE),s=dot(a-JE,nor(JW-JE))/L;return smax(g(p),(.35f-s)*L,.004f);};}
 for(auto&q:P)if(q.nome=="pernaD"||q.nome=="pernaE"){F g=q.f;q.f=[g](V p){return smax(g(p),p.y-.215f,.004f);};}
 static Mechas cb;if(cb.c.empty()){Mechas t=cabeloLongo(21,.0235f,-.26f,.011f,.026f,2,.0065f,0,0);cb.k=.0065f;int n=t.c.size()/4;for(size_t i=0;i<t.c.size();i++)if((int)(i%n)>n*.36f)cb.c.push_back(t.c[i]);
   auto cr=[](float g,float y,float e){float yy=cl((y-.035f)/.232f,-1,1);float ra=y<.035f?1:sqrtf(1-yy*yy);return V(sinf(g)*(.222f*ra+e),y,-.02f+cosf(g)*(.232f*ra+e));};
   for(int c=0;c<2;c++)for(int s=-1;s<=1;s+=2)for(int i=0;i<=12;i++){float u=(i+.5f*c)/12.f;if(u>1.02f)continue;float a=u*1.42f;V r0(s*(.012f+.196f*sinf(a)),.222f-.175f*powf(u,1.7f),.150f-.085f*u*u);float g=s*mix(168,104,powf(u,.7f))*M_PI/180,o=.014f+.012f*c+.008f*hsh(i*3.7f+c*5+s);
     V p1=r0+V(s*.012f*u,.034f-.022f*u,-.050f)+V(0,.006f*hsh(i*9.f+s),0),p2(s*(.030f+.185f*sinf(a*.98f)),.262f-.150f*powf(u,1.5f)+.6f*o*(1-u),-.030f-.015f*u);p2=p2+nor(p2)*(o*.7f);
     vector<V>q{r0,p1,p2,cr(g,.085f-.06f*u,o),cr(g,-.09f,o+.010f),cr(g,-.18f,o+.016f),cr(g,-.26f-.04f*hsh(i*5.f+c),o+.022f)};cb.c.push_back(curva(q,.0135f,.0245f,.0055f,28,.010f,9.f+3*hsh(i*2.f+c),i*1.7f+s));}}
 static Mechas bb;if(bb.c.empty()){bb.k=.0075;for(int c=0;c<3;c++){int N=c==2?11:19;for(int i=0;i<=N;i++){float u=2.f*i/N-1+(c==1?1.f/N:0);if(fabsf(u)>1)continue;float a=u*(c==2?46:82)*M_PI/180;float au=fabsf(u);V r0(.196f*sinf(a),-.186f+.200f*powf(au,2.1f)+(c==1?.030f:0),.010f+.160f*cosf(a)-.02f*au);if(c==2)r0=V(.080f*sinf(a)*1.2f,-.168f+.012f*au,.198f-.05f*au*au);
    float lg=-.52f+.20f*powf(au,1.4f)+.04f*hsh(i*3.7f+c*5)-(c==2?.02f:0);V t(.088f*u,lg,.195f-.055f*au+.02f*(c==2));V m1=mix(r0,t,.33)+V(.030f*u,-.01f,.045f*(1-.5f*au)),m2=mix(r0,t,.68)+V(.022f*u,0,.030f);
    bb.c.push_back(curva({r0,m1,m2,t},.020f,.0235f,.0055f,20,.010f,10.f+3*hsh(i*1.3f+c),i*2.1f+c));}}
   for(int s=-1;s<=1;s+=2)for(int i=0;i<5;i++){float o=i/4.f;bb.c.push_back(curva({V(s*(.006f+.004f*i),-.080f-.006f*i,.226f-.003f*i),V(s*(.045f+.008f*o),-.098f-.012f*o,.214f+.004f*o),V(s*(.092f+.014f*o),-.150f-.012f*o,.186f),V(s*(.112f+.012f*o),-.235f-.035f*o,.182f)},.0105f,.0135f,.004f,16,.004f,8,i));}
   for(int s=-1;s<=1;s+=2)for(int i=0;i<5;i++){float y=.075f-.035f*i;bb.c.push_back(curva({V(s*.212f,y,.055f-.004f*i),V(s*.216f,y-.06f,.066f),V(s*.206f,y-.13f,.075f)},.014f,.018f,.008f,8,.003f,6,i));}}
 static F cabelo=[](V p){V q=B.hd(p);float l=len(q-V(0,-.12f,0));if(l>.72f)return (l-.60f)*B.KH;float d=ell(q,V(0,.045,-.030),V(.226,.236,.240));d=smax(d,-(q.y-mix(-.24f,.205f,ss(-.10,.17,q.z))),.03);d=smin(d,ell(q,V(0,-.15,-.12),V(.19,.15,.11)),.05);return cb.d(q,d)*B.KH;};
 static F barba=[](V p){V q=B.hd(p);float l=len(q-V(0,-.28f,.10f));if(l>.52f)return (l-.42f)*B.KH;float d=ell(q,V(0,-.285,.125),V(.125,.150,.085));d=smax(d,q.y+.185f,.03);return bb.d(q,d)*B.KH;};
 static C grisa=[](V p,V n){V q=B.hd(p);bool b=len(q-V(0,-.28f,.10f))<.40f&&q.z>.02f;float t=(b?bb:cb).tom(q);return mix(hex(0x8f867c),hex(0xe6dfd3),cl(.12f+.80f*t+.22f*n.y));};
 poe(0,{"cabelo","cabelo",V(-.32,1.30,-.28),V(.32,1.92,.26),.0046,cabelo,grisa});
 poe(0,{"barba","cabelo",V(-.24,1.18,-.02),V(.24,1.76,.34),.0040,barba,grisa});
 poe(0,{"sobr","cabelo",V(-.24,1.4,-.1),V(.24,1.9,.34),.0024,[](V p){return sobr(B.hd(p),B.R,.0165,.008,.010)*B.KH;},[](V,V){return hex(0xd9d2c7);}});
 static Saia T;T.rx={{.13,.262},{.40,.246},{.70,.222},{.94,.188},{1.12,.206},{1.26,.200},{1.34,.156},{1.42,.092}};T.rz={{.13,.232},{.40,.214},{.70,.188},{.94,.152},{1.12,.162},{1.26,.148},{1.34,.121},{1.42,.088}};T.y0=.13;T.y1=1.412;
 T.dob=[](float th,float y){float w=th+.24f*sinf(2*th+.7f)+.12f*sinf(3*th+2.f);float b=ss(.98,.4,y);return b*(.020f*prega(w,9,1.1f+y*1.0f)+.008f*prega(w,15,2.f-y*2.f))+.006f*ss(.98,1.12,y)*ss(1.34,1.2,y)*prega(w,8,.5f+y*4);};
 static auto vao=[](V p){return .062f+.070f*ss(1.30f,.20f,p.y)+.020f*ss(1.28f,1.40f,p.y);};
 poe(1,{"tunica","pano",V(-.56,.10,-.02),V(.56,1.46,.30),.0056,[](V p){float d=T.d(p,-.012f);d=smax(d,.140f-p.y,.008f);d=smax(d,-T.d(p,-.032f),.006f);d=smax(d,-cap(p,V(0,1.375,.020),V(0,1.60,.05),.074,.096),.010);d=max(d,max(fabsf(p.x)-.225f,.0f-p.z));for(int l=-1;l<=1;l+=2){V q=esp(p,l);if(q.x<.3f)continue;d=min(d,mangaV(q,mix(JE,JW,.30f),mix(JE,JW,.62f),mix(JE,JW,.92f),.058f,.053f,.055f,.003f,l*1.f,.010f,.05f));}return d;},[](V p,V){return hex(0xe4d3b1)*(1+.08f*fbm(p*22.f));}});
 static F capa=[](V p){float d=T.d(p,.010f);d=smax(d,-T.d(p,-.008f),.005f);d=smax(d,-cap(p,V(0,1.372,.022),V(0,1.60,.05),.080,.100),.010);for(int l=-1;l<=1;l+=2){V q=esp(p,l);if(q.x<.05f||q.y<.70f)continue;d=smin(d,mangaV(q,JS+V(-.022,.010,0),JE+V(0,-.004f,0),mix(JE,JW,.58f),.092f,.090f,.110f,.005f,l*1.f,.012f,.05f),.042f);}
   if(p.z>0&&fabsf(p.x)<.22f)d=smax(d,vao(p)-fabsf(p.x),.010f);return d;};
 static auto orla=[](V p){float f=fabsf(p.y-.172f)-.022f;if(p.z>0&&fabsf(p.x)<.26f)f=min(f,fabsf(fabsf(p.x)-vao(p)-.017f)-.015f);if(p.y>.70f){V q=esp(p,p.x>0?1:-1);float s=dot(q-JE,nor(JW-JE))/len(JW-JE);if(cap(q,JE,JW,0,0)<.15f)f=min(f,(fabsf(s-.50f)-.060f)*.26f);}return f;};
 poe(2,{"tunicap","pano",V(-.56,.10,-.30),V(.56,1.47,.32),.0056,capa,[](V p,V){V c=hex(0x9a3a30)*(1+.10f*fbm(p*20.f));float f=orla(p);return mix(hex(0xe8dcc2),c,ss(-.002f,.002f,f));}});
 poe(3,{"cinto","pano",V(-.20,.62,.04),V(.20,1.02,.26),.0046,[](V p){float o=T.d(p,-.012f);float d=max(fabsf(o-.010f)-.010f-.003f*sinf(p.y*150),fabsf(p.y-.940f)-.040f);d=max(d,fabsf(p.x)-.150f);for(int i=0;i<2;i++){V k(-.035,.93,.158);Chain c=curva({k,k+V(-.010+.028*i,-.11,.024),k+V(-.024+.05*i,-.235-.03*i,.034)},.013,.017,.020,8);d=smin(d,c.d(p),.008);}return d*.8f;},[](V p,V){return mix(hex(0x3d5a73),hex(0x5d8099),cl(.5f+.7f*sinf(p.y*190)));}});
 for(int l=-1;l<=1;l+=2)poe(0,{l<0?"sandD":"sandE","couro",l<0?V(-.24,-.02,-.12):V(.02,-.02,-.12),l<0?V(-.02,.16,.22):V(.24,.16,.22),.0044,[l](V p){V t=(l>0?B.pE:B.pD).in(p);float a=peA(t,l>0?-1.f:1.f)-.0045f;float t1=fabsf(t.z-.088+.25*t.y)-.009,t2=fabsf(t.y-.082)-.008,t3=fabsf(t.z-.046+.55*(t.y-.03))-.008;return min(sola(t),max(a,min(t1,min(t2,t3))));},[](V p,V){return hex(0x6b4226)*(1+.2f*fbm(p*30.f));}});
 meta="{"+B.olhos("#4a3524")+"}";return P;}
