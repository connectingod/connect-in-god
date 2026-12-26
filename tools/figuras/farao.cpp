// Faraó dos sonhos (Gênesis 41): pano listrado na cabeça, barba postiça, colar largo, saiote de linho e braceletes, como nas pinturas egípcias. O texto não diz o nome nem descreve o rei
#include "corpo.h"
vector<Parte> farao(string&meta){vector<Parte>P;auto poe=[&](int cam,Parte q){camadaDe[q.nome]=cam;P.push_back(q);};
 static Corpo B;B.f=1.04f;B.KH=.700f;B.H=rotm(V(0,1.624f,.034f),0,0,0);Rosto&R=B.R;R.velho=.18;R.pele=hex(0xb87d52);R.labio=hex(0x9c5a49);R.iris=hex(0x3c2817);R.palp=.24;R.sorri=.55;R.maxi=1.03;
 B.mD=B.mE=Mao{.34,.42,.30,.25,.05,1.0};
 poePele(B,poe,.0048f,true);
 // traço preto em volta dos olhos e sobrancelhas
 poe(0,{"sobr","cabelo",V(-.24,1.4,-.1),V(.24,1.9,.34),.0024,[](V p){return sobr(B.hd(p),B.R,.0120,.003,.012)*B.KH;},[](V,V){return hex(0x15100d);}});
 poe(0,{"kohl","escuro",V(-.24,1.5,.0),V(.24,1.76,.34),.0020,[](V p){V q=B.hd(p);q.x=fabsf(q.x);float d=1e9;float r=RO+.0062f;auto L=[&](float t){float x=t*r*.93f,y=-RO*.72f+6.5f*x*x+.004f;return V(.086f+x,.004f+y,.150f+sqrtf(max(r*r-x*x-y*y,0.f)));};V a=L(-.7);for(int i=1;i<=7;i++){V b=L(-.7f+1.55f*i/7);d=min(d,cap(q,a,b,.0022f,.0030f));a=b;}d=min(d,cap(q,a,V(.186f,.004f,.140f),.0034f,.0014f));return d*B.KH;},[](V,V){return hex(0x15100d);}});
 // nemes: o pano listrado
 static auto larg=[](float y){return pf(y,{{-.30f,.305f},{-.20f,.330f},{-.10f,.325f},{.0f,.300f},{.10f,.262f},{.18f,.205f},{.26f,.100f},{.30f,.02f}});};
 static F nemes=[](V p){V q=B.hd(p);float ax=fabsf(q.x);float l=len(q-V(0,-.05f,0));if(l>.62f)return (l-.52f)*B.KH;
   float d=ell(q,V(0,.045f,-.028f),V(.243f,.246f,.252f));d=smax(d,.02f-q.y,.03f);
   // abas que abrem atrás das orelhas até os ombros
   float zc=-.045f+.10f*ss(.0f,-.28f,q.y)-.30f*powf(max(ax-.20f,0.f),1.2f);float w=max(ax-larg(q.y),max(-.275f-q.y,q.y-.24f));float ab=smax(w*.8f,fabsf(q.z-zc)-.052f+.10f*max(ax-.24f,0.f),.022f);d=smin(d,ab,.03f);
   // as duas pontas na frente
   float u=cl((-.22f-q.y)/.36f);float xc=mix(.205f,.150f,u);float pt=smax(max(fabsf(ax-xc)-mix(.078f,.060f,u),max(q.y+.18f,-.575f-q.y)),fabsf(q.z-mix(.045f,.232f,ss(0,.75f,u)))-.017f,.012f);d=smin(d,pt*.8f,.025f);
   // rabicho atrás
   d=smin(d,cap(q,V(0,-.10f,-.215f),V(0,-.40f,-.225f),.052f,.030f),.05f);
   // abertura do rosto
   float ro=smax(ell(q,V(0,-.060f,.150f),V(.212f,.205f,.230f)),-(q.z-.0f),.02f);d=smax(d,-ro,.010f);
   // relevo das listras
   float s=q.y>-.18f||q.z<.0f?(q.y+.30f*ax*(q.z>-.1f?1.f:.2f)):q.y;d-=.0032f*sinf(s*150.f);return d*B.KH*.8f;};
 poe(4,{"nemes","linho",V(-.27,1.20,-.24),V(.27,1.88,.30),.0044,nemes,[](V p,V){V q=B.hd(p);float ax=fabsf(q.x);float s=q.y>-.18f||q.z<.0f?(q.y+.30f*ax*(q.z>-.1f?1.f:.2f)):q.y;float k=sinf(s*150.f*.5f);return k>0?hex(0x274c9a):hex(0xe8b548);}});
 poe(5,{"testa","ouro",V(-.22,1.66,-.16),V(.22,1.84,.32),.0034,[](V p){V q=B.hd(p);float a=atan2f(q.x,q.z);float e=ell(q,V(0,.045f,-.028f),V(.250f,.253f,.259f));float y=q.y-.128f+.05f*fabsf(sinf(a));float d=smax(fabsf(e)-.0075f,fabsf(y)-.020f,.005f);if(q.z<.02f)d=max(d,.02f-q.z);
   // a serpente da coroa
   Chain c=curva({V(0,.120f,.232f),V(0,.165f,.262f),V(0,.200f,.248f),V(0,.232f,.264f),V(0,.238f,.300f)},.013f,.016f,.012f,10);d=smin(d,c.d(q),.008f);d=smin(d,ell(q,V(0,.196f,.256f),V(.030f,.042f,.012f)),.010f);return d*B.KH*.85f;},[](V,V){return hex(0xf0b93f);}});
 // barba postiça
 poe(5,{"barbap","escuro",V(-.06,1.26,.06),V(.06,1.50,.24),.0030,[](V p){V q=B.hd(p);Chain c=curva({V(0,-.222f,.152f),V(0,-.33f,.176f),V(0,-.425f,.196f),V(0,-.462f,.224f)},.021f,.026f,.022f,12);return (c.d(q)-.0026f*sinf(q.y*230))*B.KH*.85f;},[](V p,V){return hex(0x1d2740);}});
 // colar largo
 static Saia T;T.rx={{.86,.186},{1.0,.184},{1.12,.196},{1.24,.200},{1.32,.176},{1.41,.094}};T.rz={{.86,.146},{1.0,.140},{1.12,.142},{1.24,.140},{1.32,.112},{1.41,.090}};T.y0=.87;T.y1=1.42;
 static F colo=[](V p){return smin(B.tronco(p),cap(p,V(0,1.32,-.02),V(0,1.50,.0),.080f,.064f),.05f);};
 static auto co=[](V p){V g(p.x*.80f,(p.y-1.440f)*.92f,(p.z-.010f)*1.0f);return len(g);};
 poe(3,{"cintocolar","ouro",V(-.26,1.10,-.20),V(.26,1.47,.24),.0036,[](V p){float s=colo(p),r=co(p);float d=smax(fabsf(s-.006f)-.0080f,r-.232f,.004f);d=smax(d,.082f-r,.004f);for(float k:{.092f,.126f,.160f,.194f,.226f})d=smin(d,len(V(s-.0135f,r-k,0))-.0052f,.004f);return d*.8f;},[](V p,V){float r=co(p);float a=atan2f(p.x,p.z);float k=(r-.092f)/.034f;int f=(int)floorf(k);float u=k-f;if(u<.22f||u>.80f||f>3)return hex(0xf0b93f);float t=a*(16+4*f);t-=floorf(t);if(t<.16f)return hex(0xf0b93f);return f%3==0?hex(0x1f4fa8):f%3==1?hex(0xb23a2c):hex(0x2f8f88);}});
 // saiote pregueado
 static Saia S;S.rx={{.42,.262},{.60,.246},{.80,.214},{.95,.184}};S.rz={{.42,.226},{.60,.212},{.80,.180},{.95,.146}};S.y0=.43;S.y1=.965;S.dob=[](float th,float y){return ss(.95f,.6f,y)*(.010f*cosf(th*30)+.012f*prega(th+.2f*sinf(2*th),7,1.f+y));};
 poe(1,{"saiote","pano",V(-.32,.40,-.28),V(.32,.98,.30),.0052,[](V p){float d=S.d(p);return smax(d,-max(S.d(p,-.018f),p.y-.78f),.01f);},[](V p,V){return hex(0xf6f0e2)*(1+.04f*fbm(p*20.f));}});
 static auto fr=[](V p){float w=mix(.110f,.058f,ss(.42,.94,p.y));return max(fabsf(p.x)-w,max(p.y-.945f,.400f-p.y));};
 poe(2,{"saiotea","pano",V(-.18,.36,.06),V(.18,.97,.33),.0042,[](V p){if(p.z<.05f)return .05f;return smax(fabsf(S.d(p,.016f))-.0085f,fr(p),.006f)*.85f;},[](V p,V){float e=fr(p);if(e>-.018f)return hex(0xe8b548);float k=sinf((p.y+.4f*fabsf(p.x))*95.f);return k>.0f?hex(0x274c9a):k>-.35f?hex(0xe8b548):hex(0xb23a2c);}});
 poe(3,{"cinto","ouro",V(-.24,.88,-.20),V(.24,1.02,.24),.0038,[](V p){float o=S.d(p);float d=max(fabsf(o-.014f)-.010f,fabsf(p.y-.945f)-.028f);for(float k:{-.027f,.027f})d=smin(d,len(V(o-.022f,p.y-.945f-k,0))-.0060f,.003f);return d*.8f;},[](V,V){return hex(0xe8b548);}});
 for(int l=-1;l<=1;l+=2){poe(1,{l<0?"bracolD":"bracolE","ouro",l<0?V(-.60,.84,-.10):V(.24,.84,-.10),l<0?V(-.24,1.24,.12):V(.60,1.24,.12),.0034,[l](V p){V q=esp(p,l);auto an=[&](V a,V b,float t,float r,float h){V n=nor(b-a),o=q-mix(a,b,t);float k=dot(o,n);V w=o-n*k;return smax(fabsf(len(w)-r)-.0060f,fabsf(k)-h,.004f);};return min(an(JS,JE,.62f,.0600f,.018f),an(JE,JW,.78f,.0480f,.026f))*.85f;},[](V,V){return hex(0xf0b93f);}});
  poe(0,{l<0?"sandD":"sandE","couro",l<0?V(-.24,-.02,-.12):V(.02,-.02,-.12),l<0?V(-.02,.16,.22):V(.24,.16,.22),.0044,[l](V p){V t=(l>0?B.pE:B.pD).in(p);float a=peA(t,l>0?-1.f:1.f)-.0045f;float t1=fabsf(t.z-.088+.25*t.y)-.009,t2=fabsf(t.y-.082)-.008;return min(sola(t),max(a,min(t1,t2)));},[](V p,V){return hex(0xd9a441);}});}
 meta="{"+B.olhos("#3c2817")+"}";return P;}
