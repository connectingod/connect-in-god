// Jesus, nas ilustrações em que ele aparece (pedido do Roger, 26/12/2026). A Bíblia não descreve o rosto nem o cabelo dele: é um homem judeu de uns 30 anos, como muitos daquele tempo. Sem auréola e sem faixa azul, para não copiar os quadros
#include "corpo.h"
// jesuscruz: a mesma pessoa só com um pano na cintura, para a crucificação vista de longe (sem ferimento e sem sangue)
static vector<Parte> faz(string&meta,bool cruz){vector<Parte>P;auto poe=[&](int cam,Parte q){camadaDe[q.nome]=cam;P.push_back(q);};
 static Corpo B;B.f=1.0f;B.KH=.700f;B.H=rotm(V(0,1.624f,.034f),0,0,0);Rosto&R=B.R;R.velho=.14f;R.pele=hex(0xb9835c);R.labio=hex(0x9f5f4e);R.iris=hex(0x46301e);R.palp=.26;R.sorri=1.35;R.maxi=1.0;
 B.mD=B.mE=Mao{.24,.32,.22,.20,.05,1.0};
 poePele(B,poe,.0048f,cruz);
 if(cruz)for(auto&q:P)if(q.nome=="tronco"){F g=q.f;q.f=[g](V p){return smin(g(p),cap(p,V(0,1.32,-.02),V(0,1.50,.0),.076f,.062f),.05f);};q.hi=V(.27,1.50,.17);}
 if(!cruz){
 for(auto&q:P)if(q.nome=="bracoD"||q.nome=="bracoE"){int l=q.nome=="bracoD"?-1:1;F g=q.f;q.f=[g,l](V p){V a=esp(p,l);float L=len(JW-JE),s=dot(a-JE,nor(JW-JE))/L;return smax(g(p),(.35f-s)*L,.004f);};}
 for(auto&q:P)if(q.nome=="pernaD"||q.nome=="pernaE"){F g=q.f;q.f=[g](V p){return smax(g(p),p.y-.215f,.004f);};}
 }
 static Mechas cb;if(cb.c.empty()){Mechas t=cabeloLongo(21,.0235f,-.275f,.012f,.018f,2,.0065f,0,0);cb.k=.0120f;int n=t.c.size()/4;for(size_t i=0;i<t.c.size();i++)if((int)(i%n)>n*.36f)cb.c.push_back(t.c[i]);
   auto cr=[](float g,float y,float e){float yy=cl((y-.035f)/.232f,-1,1);float ra=y<.035f?1:sqrtf(1-yy*yy);return V(sinf(g)*(.222f*ra+e),y,-.02f+cosf(g)*(.232f*ra+e));};
   for(int c=0;c<2;c++)for(int s=-1;s<=1;s+=2)for(int i=0;i<=12;i++){float u=(i+.5f*c)/12.f;if(u>1.02f)continue;float a=u*1.42f;V r0(s*(.012f+.196f*sinf(a)),.222f-.175f*powf(u,1.7f),.150f-.085f*u*u);float g=s*mix(168,104,powf(u,.7f))*M_PI/180,o=.014f+.012f*c+.003f*hsh(i*3.7f+c*5+s);
     V p1=r0+V(s*.012f*u,.034f-.022f*u,-.050f)+V(0,.002f*hsh(i*9.f+s),0),p2(s*(.030f+.185f*sinf(a*.98f)),.262f-.150f*powf(u,1.5f)+.6f*o*(1-u),-.030f-.015f*u);p2=p2+nor(p2)*(o*.7f);
     vector<V>q{r0,p1,p2,cr(g,.085f-.06f*u,o),cr(g,-.09f,o+.010f),cr(g,-.17f,o+.012f),cr(g,-.275f-.03f*hsh(i*5.f+c),o+.016f)};cb.c.push_back(curva(q,.0135f,.0245f,.0055f,28,.010f,9.f+3*hsh(i*2.f+c),i*1.7f+s));}}
 static Mechas bb;if(bb.c.empty()){bb.k=.0075;for(int c=0;c<3;c++){int N=c==2?11:19;for(int i=0;i<=N;i++){float u=2.f*i/N-1+(c==1?1.f/N:0);if(fabsf(u)>1)continue;float a=u*(c==2?52:84)*M_PI/180,au=fabsf(u);V r0(.202f*sinf(a),-.176f+.200f*powf(au,2.1f)+(c==1?.026f:0),.010f+.158f*cosf(a)-.02f*au);if(c==2)r0=V(.090f*sinf(a)*1.2f,-.162f+.012f*au,.198f-.05f*au*au);
    float lg=-.300f+.118f*powf(au,1.8f)+.016f*hsh(i*3.7f+c*5);V t(.122f*u,lg,.150f-.075f*au+.016f*(c==2));V m=mix(r0,t,.5)+V(.018f*u,0,.022f);bb.c.push_back(curva({r0,m,t},.0170f,.0185f,.0055f,12,.005f,8.f,i*2.1f+c));}}
   for(int s=-1;s<=1;s+=2)for(int i=0;i<4;i++){float o=i/3.f;bb.c.push_back(curva({V(s*(.006f+.004f*i),-.082f-.006f*i,.226f-.003f*i),V(s*(.045f+.008f*o),-.098f-.010f*o,.212f),V(s*(.082f+.012f*o),-.142f-.010f*o,.188f)},.0082f,.0100f,.004f,12,.003f,8,i));}
   for(int s=-1;s<=1;s+=2)for(int i=0;i<4;i++){float y=.05f-.035f*i;bb.c.push_back(curva({V(s*.211f,y,.052f-.004f*i),V(s*.213f,y-.05f,.062f),V(s*.203f,y-.10f,.070f)},.012f,.015f,.008f,8,.003f,6,i));}}
 static F cabelo=[](V p){V q=B.hd(p);float l=len(q-V(0,-.10f,0));if(l>.66f)return (l-.54f)*B.KH;float d=ell(q,V(0,.047,-.032),V(.235,.249,.250));d=smax(d,-(q.y-mix(-.22f,.205f,ss(-.10,.17,q.z))),.03);d=smin(d,ell(q,V(0,-.13,-.12),V(.18,.14,.10)),.05);return cb.d(q,d)*B.KH;};
 static F barba=[](V p){V q=B.hd(p);float l=len(q-V(0,-.20f,.10f));if(l>.36f)return (l-.28f)*B.KH;float d=ell(q,V(0,-.215,.114),V(.122,.066,.076));d=smax(d,q.y+.175f,.03);return bb.d(q,d)*B.KH;};
 static C cast=[](V p,V n){V q=B.hd(p);bool b=len(q-V(0,-.20f,.10f))<.30f&&q.z>.03f&&q.y<-.05f;float t=(b?bb:cb).tom(q);return mix(hex(0x24170e),hex(0x5e3f28),cl(.10f+.62f*t+.22f*n.y));};
 poe(0,{"cabelo","cabelo",V(-.30,1.34,-.28),V(.30,1.92,.26),.0046,cabelo,cast});
 poe(0,{"barba","cabelo",V(-.21,1.32,-.02),V(.21,1.72,.31),.0040,barba,cast});
 poe(0,{"sobr","cabelo",V(-.24,1.4,-.1),V(.24,1.9,.34),.0024,[](V p){return sobr(B.hd(p),B.R,.0112,.004,.010)*B.KH;},[](V,V){return hex(0x2a1b10);}});
 if(cruz){// pano de linho amarrado na cintura
  static F pano=[](V p){float a=atan2f(p.x,p.z);V q(fabsf(p.x),p.y,p.z);float d=ell(p,V(0,.87f,-.005f),V(.168f,.115f,.122f));d=smin(d,cap(q,V(.086f,.82f,.0f),V(.094f,.60f,.008f),.094f,.090f),.060f);d=d-.016f-.007f*prega(a+.5f*(p.y-.8f)*6.f,11,.4f)*ss(.93f,.84f,p.y);
   d=smax(d,p.y-(.925f+.012f*sinf(a+.6f)),.008f);d=smax(d,(.625f+.020f*sinf(2*a+1.f)+.035f*ss(.02f,-.14f,p.x))-p.y,.008f);d=smin(d,smin(sph(p,V(.186f,.895f,.050f),.030f),cap(p,V(.190f,.89f,.055f),V(.205f,.70f,.075f),.020f,.034f),.02f),.016f);return d*.85f;};
  poe(1,{"calcapano","pano",V(-.32,.56,-.24),V(.32,.98,.26),.0056,pano,[](V p,V){return hex(0xe6dcc6)*(1+.10f*fbm(p*20.f));}});meta="{"+B.olhos("#46301e")+"}";return P;}
 // túnica comprida, de mangas longas
 static Saia T;T.rx={{.13,.262},{.40,.246},{.70,.222},{.94,.188},{1.12,.206},{1.26,.200},{1.34,.156},{1.42,.092}};T.rz={{.13,.232},{.40,.214},{.70,.188},{.94,.152},{1.12,.162},{1.26,.148},{1.34,.121},{1.42,.088}};T.y0=.13;T.y1=1.412;
 T.dob=[](float th,float y){float w=th+.24f*sinf(2*th+.7f)+.12f*sinf(3*th+2.f);float b=ss(.98,.4,y);return b*(.022f*prega(w,9,1.1f+y*1.0f)+.009f*prega(w,15,2.f-y*2.f))+.007f*ss(.98,1.12,y)*ss(1.34,1.2,y)*prega(w,8,.5f+y*4);};
 static F tun=[](V p){float d=T.d(p);d=smax(d,-cap(p,V(0,1.375,.020),V(0,1.60,.05),.078,.098),.010);for(int l=-1;l<=1;l+=2){V q=esp(p,l);if(q.x<.05f||q.y<.75f)continue;d=smin(d,mangaV(q,JS+V(-.022,.010,0),JE+V(0,-.004f,0),mix(JE,JW,.86f),.088f,.076f,.084f,.005f,l*1.f,.012f,.05f),.042f);}return d;};
 poe(1,{"tunica","pano",V(-.54,.10,-.30),V(.54,1.47,.32),.0056,tun,[](V p,V){return hex(0xf1e8d4)*(1+.08f*fbm(p*22.f));}});
 // manto: passa pelo ombro esquerdo e envolve o corpo, deixando livre o braço direito
 static const V NM=nor(V(-.86f,.52f,.0f));
 static auto plano=[](V p){float curva_=.040f*sinf((p.y-1.0f)*7.f);return dot(p-V(-.070f,1.215f,0),NM)-.050f*ss(.05f,-.10f,p.z)+curva_*.3f;};
 static F man=[](V p){float w=plano(p);float pr=.010f*sinf(w*62.f+.9f*sinf(p.y*9.f))*ss(-.002f,-.05f,w)*ss(-.62f,-.20f,w);float d=fabsf(T.d(p,.029f)-pr)-.0105f;d=smax(d,w,.006f);d=smax(d,.335f+.10f*p.x-p.y,.006f);d=smax(d,p.y-1.44f,.01f);
   {V q=p;if(q.x>.05f&&q.y>.72f){float m=mangaV(q,JS+V(-.045,.022,0),mix(JS,JE,.55f),mix(JS,JE,1.12f),.112f,.106f,.120f,.004f,1.3f,.013f,.05f);d=smin(d,m,.040f);}}
   d=smax(d,-cap(p,V(0,1.375,.020),V(0,1.60,.05),.092,.110),.010);d=min(d,max(sqrtf(powf(w+.004f,2)+powf(T.d(p,.029f),2))-.0125f,max(.36f-p.y,p.x-.10f)));return d*.85f;};
 poe(2,{"tunicam","pano",V(-.42,.26,-.36),V(.50,1.52,.38),.0060,man,[](V p,V){float w=plano(p);float f=fabsf(w+.034f)-.007f;V c=hex(0x8a3f36)*(1+.10f*fbm(p*18.f));if(p.x>.18f&&p.y>.8f)return c;return mix(hex(0xe9dcc0),c,ss(-.002f,.002f,f));}});
 for(int l=-1;l<=1;l+=2)poe(0,{l<0?"sandD":"sandE","couro",l<0?V(-.24,-.02,-.12):V(.02,-.02,-.12),l<0?V(-.02,.16,.22):V(.24,.16,.22),.0044,[l](V p){V t=(l>0?B.pE:B.pD).in(p);float a=peA(t,l>0?-1.f:1.f)-.0045f;float t1=fabsf(t.z-.088+.25*t.y)-.009,t2=fabsf(t.y-.082)-.008,t3=fabsf(t.z-.046+.55*(t.y-.03))-.008;return min(sola(t),max(a,min(t1,min(t2,t3))));},[](V p,V){return hex(0x5f3a22)*(1+.2f*fbm(p*30.f));}});
 meta="{"+B.olhos("#46301e")+"}";return P;}
vector<Parte> jesus(string&meta){return faz(meta,false);}
vector<Parte> jesuscruz(string&meta){return faz(meta,true);}
