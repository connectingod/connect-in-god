// Nabucodonosor: chapéu alto e pontudo dos reis da Babilônia, barba em cachos, veste longa com franjas e xale. O cetro é da página
#include "corpo.h"
// barba comprida em fileiras de cachos (referencial da cabeça); serve também para a estátua
float barbaCachos(V q,float fim){float ax=fabsf(q.x);float y=q.y;float t=cl((-.14f-y)/(-.14f-fim));float w=mix(.150f,.098f,t),z0=mix(.105f,.150f,t);float d=ell(V(q.x,0,q.z-z0),V(0,0,0),V(w,1,mix(.115f,.070f,t)));d=smax(d,max(fim-y,y+.150f),.025f);
 float a=atan2f(q.x,q.z-z0+.05f);float u=a*9.5f,v=(y-fim)*26.f;int j=(int)floorf(v);float fu=u+(j&1?.5f:0);fu=fu-floorf(fu)-.5f;float fv=v-floorf(v)-.5f;float r=sqrtf(fu*fu*1.1f+fv*fv);d-=.012f*ss(.52f,.12f,r)-.004f*cosf(r*22.f)*ss(.5f,.3f,r);
 // faixa do rosto e bigode
 float f=1e9;for(int i=0;i<6;i++){float h=i/5.f;float A=mix(86.f,30.f,h)*M_PI/180;V c(.200f*sinf(A),-.170f+.200f*powf(1-h,2.f),.018f+.158f*cosf(A));f=smin(f,sph(V(ax,q.y,q.z),c,.027f),.012f);}
 V s(ax,q.y,q.z);f=smin(f,cap(s,V(.006f,-.084f,.226f),V(.060f,-.106f,.206f),.0125f,.012f),.008f);f=smin(f,cap(s,V(.060f,-.106f,.206f),V(.098f,-.150f,.176f),.012f,.016f),.01f);
 f=smin(f,cap(s,V(0,-.182f,.188f),V(.070f,-.176f,.170f),.026f,.028f),.02f);return smin(d,f,.018f);}
vector<Parte> rei(string&meta){vector<Parte>P;auto poe=[&](int cam,Parte q){camadaDe[q.nome]=cam;P.push_back(q);};
 static Corpo B;B.f=1.10f;B.KH=.690f;B.H=rotm(V(0,1.625f,.034f),0,0,0);Rosto&R=B.R;R.velho=.55;R.pele=hex(0xb47d57);R.labio=hex(0x985a4a);R.iris=hex(0x3f2b1b);R.palp=.30;R.sorri=.10;R.maxi=1.08;
 B.mD=Mao{.95,1.10,.75,.80,.02,1.02};B.mE=Mao{.24,.30,.20,.20,.06,1.02};
 poePele(B,poe,.0050f,false,false);
 static V HC=hex(0x17100b),HL=hex(0x46301f);
 // cabelo comprido, em cachos na nuca
 static F cabelo=[](V p){V q=B.hd(p);float l=len(q-V(0,-.05f,-.05f));if(l>.46f)return (l-.38f)*B.KH;float an=atan2f(q.x,q.z+.026f),c=cosf(an);float d=ell(q,V(0,.045,-.030),V(.231,.238,.244));float lm=c>0?mix(-.05f,.150f,ss(.1f,.7f,c)):mix(-.05f,-.30f,ss(0,.4f,-c));d=smax(d,lm-q.y,.015f);float m=ell(q,V(0,-.200f,-.135f),V(.205f,.120f,.105f));float u=an*7.f,v=q.y*24.f;int j=(int)floorf(v);float fu=u+(j&1?.5f:0);fu=fu-floorf(fu)-.5f;float fv=v-floorf(v)-.5f;m-=.013f*ss(.55f,.1f,sqrtf(fu*fu+fv*fv));m=smax(m,q.z+.035f,.02f);d=smin(d,m,.04f);return d*B.KH*.8f;};
 poe(0,{"cabelo","cabelo",V(-.22,1.32,-.24),V(.22,1.84,.21),.0046,cabelo,[](V p,V n){V q=B.hd(p);return mix(HC,HL,cl(.15f+.45f*n.y+.35f*nz(q*46.f)));}});
 poe(0,{"barba","cabelo",V(-.20,1.24,-.02),V(.20,1.72,.30),.0042,[](V p){V q=B.hd(p);float l=len(q-V(0,-.24f,.10f));if(l>.42f)return (l-.34f)*B.KH;return barbaCachos(q,-.44f)*B.KH*.75f;},[](V p,V n){V q=B.hd(p);return mix(HC,HL,cl(.16f+.40f*n.y+.40f*nz(q*50.f)));}});
 poe(0,{"sobr","cabelo",V(-.24,1.4,-.1),V(.24,1.9,.34),.0024,[](V p){return sobr(B.hd(p),B.R,.0160,-.002,.012)*B.KH;},[](V,V){return hex(0x150d08);}});
 // chapéu alto, com faixa dourada e fita atrás
 static M W=rotm(V(0,.085f,-.028f),0,-8,0);
 static F chap=[](V p){V q=B.hd(p),u=W.in(q);float r=sqrtf(u.x*u.x+u.z*u.z*.955f);float t=cl(u.y/.50f);float R0=mix(.254f,.100f,powf(t,1.35f));float d=(r-R0)*.90f;d=smax(d,max(-u.y,u.y-.50f),.022f);d=smin(d,cap(u,V(0,.49f,0),V(0,.60f,0),.034f,.012f),.03f);float b=max(fabsf(r-.256f)-.011f,fabsf(u.y-.030f)-.034f);d=smin(d,b,.004f);for(float y:{.175f,.300f,.405f})d=min(d,sqrtf(powf(r-mix(.254f,.100f,powf(y/.5f,1.35f))-.004f,2)+powf(u.y-y,2))-.0105f);for(float y:{-.004f,.064f})d=min(d,sqrtf(powf(r-.266f,2)+powf(u.y-y,2))-.0075f);{const int n=16;float a=atan2f(u.x,u.z)*n/(2*M_PI);a=(a-floorf(a)-.5f)*2*M_PI/n*.262f;d=smin(d,sqrtf(a*a+powf(u.y-.030f,2)+powf(r-.268f,2))-.0165f,.004f);}
   d=smax(d,-ell(q,V(0,-.02f,.0f),V(.212f,.220f,.222f)),.008f);return d*B.KH*.85f;};
 poe(6,{"chapeu","pano",V(-.24,1.60,-.26),V(.24,2.14,.26),.0044,chap,[](V p,V){V u=W.in(B.hd(p));if(u.y<.070f)return hex(0xdca545);if(u.y>.47f)return hex(0xdca545);for(float y:{.175f,.300f,.405f})if(fabsf(u.y-y)<.0085f)return hex(0xdca545);return hex(0x243b7a);}});
 // veste longa com franjas em três faixas e xale atravessado
 static Saia T;T.rx={{.07,.262},{.30,.258},{.70,.232},{.94,.200},{1.12,.220},{1.26,.212},{1.34,.164},{1.42,.096}};T.rz={{.07,.232},{.30,.224},{.70,.196},{.94,.162},{1.12,.172},{1.26,.158},{1.34,.128},{1.42,.092}};T.y0=.07;T.y1=1.415;
 T.dob=[](float th,float y){float w=th+.2f*sinf(2*th+.7f);return ss(.96,.3,y)*(.008f*prega(w,9,1.1f)+.004f*prega(w,17,2.f))+.006f*ss(.98,1.12,y)*ss(1.34,1.2,y)*prega(w,8,.5f+y*4);};
 static auto degrau=[](V p){float d=0;for(float y:{.090f,.340f,.600f})d=max(d,.017f*ss(y+.215f,y+.02f,p.y)*(p.y>y-.004f));return d;};
 static F ves=[](V p){float th=T.ang(p);float d=T.d(p)-degrau(p)-.0035f*sinf(th*76)*ss(.0f,.01f,degrau(p));d=smax(d,-max(T.d(p,-.020f),p.y-.45f),.008f);d=smax(d,-cap(p,V(0,1.375,.020),V(0,1.60,.05),.080,.100),.010);for(int l=-1;l<=1;l+=2){V q=esp(p,l);if(q.x<.05f||q.y<.85f)continue;d=smin(d,mangaV(q,JS+V(-.022,.010,0),JE,mix(JE,JW,.40f),.092f,.078f,.084f,.005f,l*1.f,.012f,.10f),.042f);}return d*.92f;};
 static V AZ=hex(0x2b3f86),OU=hex(0xd9a546),VI=hex(0x7a2440);
 poe(1,{"tunica","pano",V(-.50,.03,-.30),V(.50,1.47,.32),.0056,ves,[](V p,V){float th=T.ang(p);if(p.y<.86f){for(float y:{.090f,.340f,.600f}){if(p.y>y-.02f&&p.y<y+.135f)return sinf(th*76)>-.2f?OU:OU*.5f;}}V q=esp(p,p.x>0?1:-1);float s=dot(q-JE,nor(JW-JE))/len(JW-JE);if(p.y>.8f&&q.x>.28f&&s>.22f)return s>.30f?OU:AZ;return AZ*(1+.08f*fbm(p*20.f));}});
 // xale: faixa larga do ombro esquerdo ao quadril direito, com franja
 static auto diag=[](V p){return dot(p-V(0,1.10f,0),nor(V(.62f,-.78f,0)*-1.f+V(0,0,0)));};
 poe(2,{"tunicax","pano",V(-.32,.70,-.28),V(.32,1.47,.30),.0050,[](V p){float o=T.d(p);V n=nor(V(-.70f,.72f,0));float s=dot(p-V(0,1.08f,0),n);float d=max(fabsf(o-.012f)-.0095f,fabsf(s)-.085f);d=smax(d,-cap(p,V(0,1.375,.020),V(0,1.60,.05),.084,.104),.008);float fr=max(fabsf(o-.011f)-.0070f-.0025f*sinf(p.x*230),fabsf(s+.105f)-.030f);return min(d,fr)*.85f;},[](V p,V){V n=nor(V(-.70f,.72f,0));float s=dot(p-V(0,1.08f,0),n);if(s<-.078f)return sinf(p.x*230)>-.2f?OU:OU*.5f;if(s<-.060f||s>.068f)return OU;return VI;}});
 (void)diag;
 poe(3,{"cinto","ouro",V(-.27,.86,-.24),V(.27,1.02,.26),.0046,[](V p){float th=T.ang(p);float o=T.d(p,.006f);float d=max(fabsf(o-.014f)-.010f,fabsf(p.y-.940f)-.034f);const int n=18;float k=th*n/(2*M_PI);k=(k-floorf(k)-.5f)*2*M_PI/n*.22f;return min(d,sqrtf(k*k+powf(p.y-.94f,2)+powf(o-.024f,2))-.016f)*.8f;},[](V p,V){return hex(0xe0aa48);}});
 for(int l=-1;l<=1;l+=2){poe(0,{l<0?"bracolD":"bracolE","ouro",l<0?V(-.60,.78,-.10):V(.36,.78,-.10),l<0?V(-.36,1.02,.14):V(.60,1.02,.14),.0042,[l](V p){V q=esp(p,l);float a=B.braco(p,l);float s=dot(q-JE,nor(JW-JE))/len(JW-JE),L=len(JW-JE);return min(max(fabsf(a-.006f)-.0055f,fabsf((s-.82f)*L)-.018f),sqrtf(powf(a-.010f,2)+powf((s-.82f)*L,2))-.010f)*.85f;},[](V p,V){return hex(0xe0aa48);}});
  poe(0,{l<0?"sandD":"sandE","couro",l<0?V(-.24,-.02,-.13):V(.02,-.02,-.13),l<0?V(-.02,.18,.24):V(.24,.18,.24),.0050,[l](V p){V t=(l>0?B.pE:B.pD).in(p);t.x*=l>0?-1.f:1.f;float so=box(t-V(0,.006,.060),V(.052,.012,.122),.012f);so=smax(so,ell(t,V(0,.0,.060),V(.060,.07,.132)),.012f);float c=cap(t,V(0,.044,.002),V(.002,.036,.118),.046f,.040f);c=smin(c,cap(t,V(0,.12,-.004),V(0,.05,0),.046,.048),.03f);c=smax(c,t.y-.140f,.008f);c=smax(c,-t.y+.014f,.01f);return smin(so,c,.004f)*.95f;},[](V p,V){return hex(0x5d2a30);}});}
 meta="{"+B.olhos("#3f2b1b")+"}";return P;}
