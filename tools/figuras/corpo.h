// corpo em pose neutra (em pé, braços abertos para baixo), para o app dobrar pelas juntas (3d/figura.js). 1 unidade = 88 cm; +z é a frente
#pragma once
#include "../personagens/roupa.h"
#include <map>
extern map<string,int> camadaDe;
Mechas cabeloLongo(int J,float r,float fim,float onda,float abre,int cam,float k,float corte,float meio);
// juntas do lado esquerdo da pessoa (x > 0); o direito é o espelho
const V JS(.200f,1.300f,-.005f),JE(.362f,1.075f,-.010f),JW(.500f,.855f,.020f),JQ(.088f,.840f,.0f),JJ(.100f,.455f,.015f),JT(.108f,.085f,-.012f);
inline V esp(V p,int l){return V(p.x*l,p.y,p.z);}
inline M quadroMao(int l){V d=nor(JW-JE),n=nor(V(-.85f,-.53f,.0f)-d*dot(V(-.85f,-.53f,.0f),d));M m;m.o=esp(JW,l);m.y=esp(d,l);m.z=esp(n,l);m.x=cross(m.y,m.z);return m;}
// pé descalço, com os dedos separados; lado 1: dedão para +x
inline float peA(V p,float lado){p.x*=lado;float d=cap(p,V(-.002,.036,-.002),V(.002,.027,.104),.036,.033);d=smin(d,cap(p,V(0,.10,-.004),V(0,.03,0),.036,.036),.04);d=smin(d,ell(p,V(-.002,.020,.108),V(.045,.019,.030)),.018f);
 static const float X[5]={.0275f,.0065f,-.0085f,-.0220f,-.0345f},Z[5]={.156f,.159f,.153f,.144f,.133f},Rr[5]={.0142f,.0102f,.0096f,.0090f,.0084f};
 float t=1e9;for(int i=0;i<5;i++){V a(X[i]*.94f,.0215f,Z[i]-.040f),b(X[i],.0150f+(i?.002f:0),Z[i]);t=smin(t,smin(cap(p,a,b,Rr[i]*.86f,Rr[i]*.92f),sph(p,V(X[i],Rr[i]+.002f,Z[i]),Rr[i]),.006f),.0022f);}
 d=smin(d,t,.0055f);return smax(d,-p.y+.004f,.005f);}
struct Corpo{Rosto R;float KH=.735f,f=1;M H=rotm(V(0,1.632f,.036f),0,0,0);Mao mD,mE;M qD=quadroMao(-1),qE=quadroMao(1),pD=rotm(V(-.112f,0,-.004f),-9,0,0),pE=rotm(V(.112f,0,-.004f),9,0,0);
 V hd(V p)const{return H.in(p)*(1/KH);}
 float cab(V p)const{return cabeca(hd(p),R)*KH;}
 float braco(V p,int l)const{V q=esp(p,l);float d=smin(cap(q,JS,JE,.054f*f,.044f*f),cap(q,JE,JW,.044f*f,.0315f),.03f);
  V u=nor(JE-JS),w=nor(JW-JE),fr=V(0,0,1);d=smin(d,sph(q,JS+V(.004f,.004f,0),.062f*f),.045f);d=smin(d,ell(q,mix(JS,JE,.55f)+fr*.012f*f,V(.050f,.075f,.052f)*f),.035f);if(f>1.1f){d=smin(d,ell(q,mix(JS,JE,.50f)-fr*.020f,V(.046f,.070f,.044f)*f),.030f);}
  d=smin(d,ell(q,mix(JE,JW,.28f)+w*0.f,V(.046f,.070f,.046f)*(.5f+.5f*f)),.035f);(void)u;const M&m=l>0?qE:qD;return smin(d,mao(m.in(p),l>0?mE:mD,(float)-l),.025f);}
 float perna(V p,int l)const{V q=esp(p,l);float g=.5f+.5f*f;float a=smin(cap(q,JQ,JJ,.086f*g,.055f*g),cap(q,JJ,JT,.052f*g,.034f),.03f);a=smin(a,ell(q,mix(JQ,JJ,.42f)+V(.004f,0,.018f),V(.072f,.130f,.070f)*g),.04f);V pa=mix(JJ,JT,.33f)+V(0,0,-.022f);a=smin(a,ell(q,pa,V(.049f,.095f,.050f)*g),.03f);a=smin(a,ell(q,JJ+V(0,.004f,.040f),V(.034f,.040f,.022f)),.025f);
  const M&m=l>0?pE:pD;V t=m.in(p);return smin(a,peA(t,l>0?-1.f:1.f),.028f);}
 float tronco(V p)const{V q(fabsf(p.x),p.y,p.z);float d=ell(p,V(0,1.205f,-.005f),V(.186f,.150f,.118f)*(.6f+.4f*f));d=smin(d,ell(p,V(0,1.02f,0),V(.150f,.150f,.108f)),.09f);d=smin(d,ell(p,V(0,.87f,-.005f),V(.168f,.110f,.122f)),.07f);d=smin(d,cap(q,V(.0f,1.33f,-.02f),V(.185f,1.305f,-.012f),.066f,.056f*f),.05f);
  d=smin(d,ell(q,V(.078f,1.235f,.085f),V(.080f,.052f,.044f)*(.55f+.45f*f)),.035f);d=smax(d,-cap(p,V(0,1.19f,.135f),V(0,.92f,.125f),.006f,.004f),.022f);for(float y:{1.105f,1.045f,.985f})d=smax(d,-cap(q,V(0,y,.128f),V(.055f,y,.118f),.0035f,.002f),.016f);d=smax(d,-sph(p,V(0,.945f,.124f),.007f),.010f);return d;}
 string olhos(const char*iris)const{char b[500];auto w=[&](float s){V o=OE(s);return H.o+(H.x*o.x+H.y*o.y+H.z*o.z)*KH;};V a=w(-1),c=w(1);snprintf(b,500,"\"olhos\":[[%f,%f,%f],[%f,%f,%f]],\"r\":%f,\"frente\":[%f,%f,%f],\"cima\":[%f,%f,%f],\"iris\":\"%s\",\"olhar\":[%f,%f]",a.x,a.y,a.z,c.x,c.y,c.z,RO*KH,H.z.x,H.z.y,H.z.z,H.y.x,H.y.y,H.y.z,iris,R.olharx,R.olhary);return b;}
};
// partes de pele separadas por membro, para cada uma ter as suas juntas
inline void poePele(const Corpo&C,function<void(int,Parte)> poe,float h=.0046f,bool tr=true,bool pernas=true){static vector<Corpo> G;if(G.capacity()<16)G.reserve(16);G.push_back(C);const Corpo*c=&G.back();
 auto cor=[c](V p,V n){V q=c->hd(p);if(len(q)<.42f&&q.y>-.30f)return corPele(q,n,c->R);V k=c->R.pele,v(k.x*1.02f,k.y*.70f,k.z*.60f);float m=0;V a=esp(p,p.x>0?1:-1);for(V j:{JE,JJ})m=max(m,ss(.085f,.03f,len(a-j)));V t=c->pE.in(a);if(p.y<.1f)m=max(m,ss(.06f,.0f,fabsf(t.z-.15f))*.7f);V u=c->qE.in(a);if(u.y>.085f)m=max(m,.45f*ss(.085f,.16f,u.y));return mix(k,v,m*.42f);};
 poe(0,{"cabeca","pele",V(-.22,1.34,-.22),V(.22,1.90,.30),.0036f,[c](V p){return c->cab(p);},cor});
 for(int l=-1;l<=1;l+=2){poe(0,{l<0?"bracoD":"bracoE","pele",l<0?V(-.66,.64,-.14):V(.10,.64,-.14),l<0?V(-.10,1.40,.16):V(.66,1.40,.16),h,[c,l](V p){return c->braco(p,l);},cor});
  if(pernas)poe(0,{l<0?"pernaD":"pernaE","pele",l<0?V(-.24,-.01,-.13):V(-.02,-.01,-.13),l<0?V(.02,.95,.19):V(.24,.95,.19),h,[c,l](V p){return c->perna(p,l);},cor});}
 if(tr)poe(0,{"tronco","pele",V(-.27,.74,-.16),V(.27,1.42,.17),h,[c](V p){return c->tronco(p);},cor});
 V a0(-.24,1.40,-.1),a1(.24,1.90,.34);poe(0,{"pisca","pele",a0,a1,.0028f,[c](V p){return pisca(c->hd(p),c->R)*c->KH;},[c](V p,V n){V k=c->R.pele;return V(k.x*.93f,k.y*.82f,k.z*.76f);}});
 poe(0,{"piscac","escuro",a0,a1,.0021f,[c](V p){return piscaC(c->hd(p),c->R)*c->KH;},[](V,V){return hex(0x3a2c24);}});
 poe(0,{"cilios","escuro",a0,a1,.0020f,[c](V p){return cilios(c->hd(p),c->R)*c->KH;},[](V,V){return hex(0x3a2c24);}});}

// cabelo curto em mechas que descem do redemoinho; lim(ângulo) dá a altura em que a mecha para (referencial da cabeça)
inline Mechas cabeloCurto(int n,float r,float comp,float sem,function<float(float)> lim){Mechas m;m.k=.0085f;for(int i=0;i<n;i++){float y=1-1.55f*(i+.5f)/n,ro=sqrtf(max(0.f,1-y*y)),a=i*2.399963f;V d(ro*sinf(a),y,ro*cosf(a));auto pt=[&](V u,float e){u=nor(u);return V(u.x*(.226f+e),.040f+u.y*(.232f+e),-.026f+u.z*(.234f+e));};
  float an=atan2f(d.x,d.z);V p0=pt(d,.004f);if(p0.y<lim(an)+.012f)continue;V tg=nor(V(d.x*1.0f+.5f*sinf(i*7.1f+sem)*.6f,-.75f,d.z*1.f+.35f*cosf(i*3.7f+sem)));V p1=pt(d+tg*(comp*.5f),.020f+.010f*hsh(i*3.3f+sem)),p2=pt(d+tg*comp,.010f+.016f*hsh(i*5.1f+sem));if(p2.y<lim(atan2f(p2.x,p2.z+.026f)))p2.y=lim(atan2f(p2.x,p2.z+.026f));
  m.c.push_back(curva({p0,p1,p2},r*.95f,r*(1.f+.25f*hsh(i*1.9f)),r*.28f,8,.004f,6,i));}return m;}
// manga aberta na ponta: a -> b -> c, com o vão de dentro
inline float mangaV(V p,V a,V b,V c,float r0,float r1,float r2,float amp,float fase,float esp_=.012f,float fundo=.09f){V n=nor(c-b);float s=manga(p,a,b,c,r0,r1,r2,.0f,amp,fase);s=smax(s,dot(p-c,n),.008f);float q=max(cap(p,c-n*fundo,c+n*.10f,r2-esp_*1.6f,r2-esp_*.2f),-dot(p-(c-n*fundo),n));return smax(s,-q,.006f);}
