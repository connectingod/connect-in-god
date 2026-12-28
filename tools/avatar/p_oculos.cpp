#include "cabelo.h"
// ---------- óculos: a lente é um desenho em (x,y) em volta do centro do olho, sobre uma folha curva na frente do rosto. x cresce para fora
struct Oc{function<float(float,float)> f;float r=.0070f;bool fio=false;float cz=.250f,cv=1.00f,cy=-.003f;float yh=.020f,xh=.158f;bool barra=false;float py=.010f;};
static Oc OC;
static float zF(float x,float y){return OC.cz-OC.cv*x*x+.05f*y;}
static float folha(V u){return (u.z-zF(u.x,u.y))*(1.f/sqrtf(1.f+4.f*OC.cv*OC.cv*u.x*u.x));}
static float sd2(V u){return OC.f(fabsf(u.x)-.0890f,u.y-OC.cy);}
static float aroD(V u){float s=sd2(u),z=folha(u);if(OC.fio)return sqrtf(s*s+z*z)-OC.r;return smax(fabsf(s-.001f)-OC.r,fabsf(z)-OC.r*.80f,OC.r*.75f);}
static float ponte(V u){float ax=fabsf(u.x);if(ax>.075f)return .05f;float xi=.0f;for(int i=0;i<12;i++){float x=.0f+.006f*i;if(OC.f(x-.0890f,OC.py-OC.cy)<.002f){xi=x;break;}xi=x;}xi=max(xi,.012f);if(OC.fio){float d=1e9;V a(xi,OC.py,zF(xi,OC.py)),b(xi*.55f,OC.py+.010f,zF(xi*.55f,OC.py)+.004f),c(0,OC.py+.0125f,zF(0,OC.py)+.005f);V q(ax,u.y,u.z);d=min(cap(q,a,b,OC.r,OC.r*.95f),cap(q,b,c,OC.r*.95f,OC.r*.95f));if(OC.barra){float y=OC.py+.034f;V e(xi+.022f,y-.004f,zF(xi+.022f,y)),g(0,y,zF(0,y)+.003f);d=min(d,cap(q,e,g,OC.r,OC.r));}return d;}
 float y=u.y-OC.py-.006f+1.6f*u.x*u.x*4;return smax(max(fabsf(y)-.0105f,ax-xi-.006f),fabsf(folha(u)-.002f)-OC.r*.85f,.006f);}
static Fio HA;
static void hasteF(){V a(OC.xh,OC.yh,zF(OC.xh,OC.yh)-.002f);HA=fio({a,V(OC.xh+.016f,OC.yh+.002f,a.z-.034f),V(.200f,.024f,.118f),V(.2215f,.030f,.045f),V(.2335f,.036f,-.004f),V(.2330f,.022f,-.036f),V(.2250f,-.014f,-.050f)},1,26);}
static float hasteD(V u){V q(fabsf(u.x),u.y,u.z);if(OC.fio)return HA.d0(q)-OC.r*.92f;float m=1e9;for(size_t i=0;i+1<HA.p.size();i++){V a=HA.p[i],b=HA.p[i+1];float h;V k(1,.55f,1);m=min(m,capt(q*k,a*k,b*k,h));}return (m-.0052f);}
static Pt oc(string n,string mat,F f,float h=.0030f){Pt p=pel(n,V(-.26,-.10,-.08),V(.26,.11,.27),h,f);p.erro=.7f;return p;}
static Peca faz_(const Oc&o,string mt){OC=o;hasteF();Peca P;Pt a=oc("aro",mt,[](V u){return smin(aroD(u),ponte(u),.004f);});a.mat=mt;a.lo.z=B.HC.z+.10f;P.push_back(a);Pt h=oc("haste",mt,hasteD);h.mat=mt;P.push_back(h);
 Pt l=oc("lente","lente",[](V u){return smax(sd2(u)-.0005f,fabsf(folha(u)+.0010f)-.0020f,.0010f);},.0032f);l.mat="lente";l.lo.z=B.HC.z+.12f;l.tom=[](V x,V){V u=Hc(x);return cl(.5f+(u.y-OC.cy)/.12f);};l.ocl=false;P.push_back(l);return P;}
Peca o_quadrado(string&){Oc o;o.f=[](float x,float y){return box(V((x+.002f)/(1+1.5f*y),y,0),V(.0660f,.0490f,1),.0230f);};o.r=.0085f;return faz_(o,"plast");}
Peca o_aviador(string&){Oc o;o.fio=true;o.barra=true;o.r=.0036f;o.f=[](float x,float y){float a=ell(V(x+.002f,y-.010f,0),V(),V(.0640f,.0460f,1)),b=len(V(x-.006f,y+.018f,0))-.0440f;return smin(a,b,.045f)*1.0f;};o.py=.006f;o.yh=.024f;return faz_(o,"ouro");}
Peca o_redondo(string&){Oc o;o.fio=true;o.r=.0040f;o.f=[](float x,float y){return len(V(x,y,0))-.0600f;};o.xh=.150f;o.yh=.016f;return faz_(o,"ouro");}
Peca o_gatinho(string&){Oc o;o.r=.0085f;o.f=[](float x,float y){float a=ell(V(x+.002f,y+.004f,0),V(),V(.0660f,.0470f,1));float b=cap(V(x,y,0),V(.020f,.026f,0),V(.068f,.046f,0),.020f,.0065f);return smin(a,b,.030f);};o.xh=.162f;o.yh=.036f;return faz_(o,"plast");}
Peca o_grande(string&){Oc o;o.r=.0075f;o.f=[](float x,float y){return box(V(x/(1+.6f*y),y+.004f,0),V(.0740f,.0660f,1),.0480f);};o.xh=.162f;o.yh=.022f;return faz_(o,"plast");}
Peca o_coracao(string&){Oc o;o.r=.0070f;o.f=[](float x,float y){const float s=.124f;x=fabsf(x)/s;y=(y+.066f)/s;if(y+x>1)return (len(V(x-.25f,y-.75f,0))-.35355f)*s;float m=max(x+y,0.f)*.5f;return sqrtf(min(x*x+(y-1)*(y-1),(x-m)*(x-m)+(y-m)*(y-m)))*(x>y?1.f:-1.f)*s;};o.py=.022f;o.xh=.156f;o.yh=.026f;return faz_(o,"plast");}
Peca o_hexa(string&){Oc o;o.fio=true;o.r=.0040f;o.f=[](float x,float y){const float r=.0565f;float kx=-.866025f,ky=.5f,kz=.57735f;float a=fabsf(x),b=fabsf(y);float t=2*min(kx*a+ky*b,0.f);a-=t*kx;b-=t*ky;a-=cl(a,-kz*r,kz*r);b-=r;return sqrtf(a*a+b*b)*(b<0?-1.f:1.f)-.004f;};o.xh=.150f;o.yh=.012f;return faz_(o,"ouro");}
// escudo de esporte: uma lente só, que abraça o rosto
Peca o_esporte(string&){Oc o;o.cv=1.55f;o.cz=.254f;o.r=.0060f;o.xh=.172f;o.yh=.016f;OC=o;hasteF();static auto S=[](V u){float ax=fabsf(u.x);float cy=-.004f+.12f*ax;float h=.0570f-.110f*ax;float d=box(V(u.x,u.y-cy,0),V(.1700f,h,1),.026f);float na=ell(V(u.x,u.y,0),V(0,-.056f,0),V(.034f,.046f,1));return smax(d,-na,.012f);};Peca P;
 Pt a=oc("aro","plast",[](V u){float s=S(u);float top=max(fabsf(s)-.0062f,-(u.y-.030f-.05f*fabsf(u.x)));return smax(top,fabsf(folha(u))-.0062f,.005f);});a.mat="plast";a.lo.z=B.HC.z+.05f;P.push_back(a);Pt h=oc("haste","plast",hasteD);h.mat="plast";P.push_back(h);
 Pt l=oc("lente","lente",[](V u){return smax(S(u)-.001f,fabsf(folha(u))-.0030f,.0016f);},.0034f);l.mat="lente";l.lo.z=B.HC.z+.05f;l.tom=[](V x,V){V u=Hc(x);return cl(.5f+(u.y+.004f)/.12f);};l.ocl=false;P.push_back(l);return P;}
