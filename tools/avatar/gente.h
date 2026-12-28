#pragma once
#include "nuc.h"
// ---------- cabeça (origem no centro do crânio; +z frente, +y alto; altura do queixo ao topo ~0,50)
struct Rosto{float fem=0,velho=0,jovem=0;float olho=1;float sorri=.5;V pele;V labio;float sarda=0;V iris;float palp=.32;float maxi=1;float testa=0;float olharx=0,olhary=0;};
inline V OE(float s){return V(s*.086f,.004f,.150f);}
const float RO=.060f;
inline float palpY(float x,const Rosto&R){return RO*(1-2*R.palp)+(R.fem>.5?.20f:.05f)*x-(R.fem>.5?7.0f:7.5f)*x*x;}
inline float cabeca(V p,const Rosto&R){float ax=fabsf(p.x);V q(ax,p.y,p.z);float f=R.fem,v=R.velho,jv=R.jovem;
 float d=ell(p,V(0,.035,-.02),V(.222,.232,.232));
 d=smin(d,ell(p,V(0,-.095,.035),V(mix(.166,.152,f)*R.maxi,.143,mix(.166,.158,f))),.10);
 d=smin(d,sph(q,V(mix(.098,.100,f)-.004*v,-.058+.006*v,.128),mix(.062,.064,f)-.004*v),.07);
 d=smin(d,ell(p,V(0,-.200,.134+.006*(1-f)),V(mix(.062,.043,f)*R.maxi,.036,.044)),.07);
 // testa e sobrancelha
 d=smin(d,cap(q,V(.030,.068,.196),V(.128,.066,.158),.022+.006*v-.006*f,.018-.004*f),.045);
 // cavidade dos olhos
 d=smax(d,-ell(q,V(.086,.002,.232),V(.060,.046,.050)),.045);
 // nariz
 float nl=mix(1,.82,f)*mix(1,.92,jv)+.08*v;
 d=smin(d,cap(p,V(0,.030,.196),V(0,-.052*nl,.236+.022*nl),.0165+.003*v,.0270*nl),.034);
 d=smin(d,ell(q,V(.0235*nl,-.062*nl,.226+.006*nl),V(.0165,.0135,.019)*nl),.016);
 d=smax(d,-ell(q,V(.0125*nl,-.0755*nl,.234+.010*nl),V(.0075,.005,.009)),.008);
 // boca
 float my=-.129,sm=R.sorri;float cx=ax/.072;float zf=.2045-.30*ax*ax*4;
 d=smin(d,ell(p,V(0,my,.170),V(.075,.045,.040)),.05);
 d=smin(d,cap(q,V(0,my+.0115,zf),V(.048,my+.020*sm*.45+.0060,zf-.0185),mix(.0095,.0110,f),.0055),.014);
 d=smin(d,cap(q,V(0,my-.0145,zf-.001),V(.038,my+.012*sm-.0075,zf-.014),mix(.0120,.0140,f),.0060),.014);
 {float y=p.y-(my+.020*sm*cx*cx);float g=expf(-y*y/(2*.0032f*.0032f))*ss(.078,.058,ax)*(p.z>.10);d+=.0052f*g;V ct(.076,my+.020*sm*1.10,zf-.026);d+=.0050f*expf(-dot(q-ct,q-ct)/(2*.0085f*.0085f));d-=.0045f*sm*expf(-dot(q-ct-V(.020,.012,-.010),q-ct-V(.020,.012,-.010))/(2*.016f*.016f));}
 // orelhas
 {V e=q-V(.222,-.008,-.012);float an=.28;V r(e.x*cosf(an)-e.z*sinf(an),e.y,e.x*sinf(an)+e.z*cosf(an));float o=ell(r,V(0,0,0),V(.020,.058,.038));o=smax(o,-ell(r,V(.018,.006,.006),V(.016,.036,.021)),.012);o=smin(o,sph(r,V(.002,-.048,.012),.013),.012);d=smin(d,o,.014);}
 // idade
 if(v>0){float kv=ss(0,.75,v);auto rr=[&](float r){return r*kv-.0022f*(1-kv);};for(int i=0;i<3;i++){float y=.118+.030*i;V c0(0,y-.004,.215-.020*i),c1(.085-.012*i,y+.004,.186-.024*i);d=smax(d,-(cap(q,c0,c1,rr(.0036f),rr(.0015f))),.012);}
  d=smax(d,-cap(q,V(.052,-.070,.214),V(.088,-.128,.176),.0040,.0015),.022);
  d=smax(d,-cap(q,V(.128,.016,.186),V(.160,.030,.152),.0022,.0010),.010);d=smax(d,-cap(q,V(.128,-.004,.184),V(.160,-.012,.150),.0022,.0010),.010);
  d=smin(d,cap(q,V(.052,-.056,.205),V(.112,-.050,.188),.008,.007),.014);}
 // pescoço
 d=smin(d,cap(p,V(0,-.13,-.035),V(0,-.40,-.045),mix(.088,.070,f),mix(.098,.074,f)),.05);
 // pálpebras
 for(int s=-1;s<=1;s+=2){V o=OE(s);V e=p-o;float re=len(e);float casca=fabsf(re-(RO+.0035))-.0048;
  float ex=e.x*s;float cima=-(e.y-palpY(ex,R));float baixo=(e.y+RO*.72f-6.5f*ex*ex);
  float up=smax(casca,cima,.004);float dn=smax(casca,baixo,.004);float fr=-(e.z+.004);up=smax(up,fr,.01);dn=smax(dn,fr,.01);d=smin(d,up,.016);d=smin(d,dn,.018);
  d=smax(d,-(re-(RO+.0002)),.0012);}
 return d;}
inline V corPele(V p,V n,const Rosto&R){float ax=fabsf(p.x);V c=R.pele;V verm=V(c.x*1.02,c.y*.62,c.z*.52);
 float b=expf(-(powf((ax-.118)/.052,2)+powf((p.y+.060)/.045,2)))*(p.z>.05);float nr=expf(-(powf(p.x/.034,2)+powf((p.y+.054)/.034,2)))*(p.z>.2);float or_=ss(.19,.225,ax)*(fabsf(p.y)<.09);
 c=mix(c,verm,cl(b*.50f+nr*.42f+or_*.40f));
 float my=-.129,sm=R.sorri;float cx=ax/.072,lin=my+.020*sm*cx*cx;float up=lin+.0190f*(1-.75f*cx*cx)-(ax<.012?.0035f*(1-ax/.012f):0),dn=lin-.0255f*(1-.80f*cx*cx);
 if(p.z>.12&&ax<.072){float a=ss(up+.0025,up-.0025,p.y)*ss(dn-.0035,dn+.0035,p.y);c=mix(c,R.labio,a*.92f);float g=expf(-powf((p.y-lin)/.0026f,2))*ss(.080,.064,ax);c=mix(c,R.labio*.40f,g*.80f);}
 if(R.sarda>0&&p.z>.09&&p.y>-.10&&p.y<.03){V q=p*95.f;float s=nz(q)*.5f+.5f;float a=ss(.80,.90,s)*expf(-powf((p.y+.045)/.045f,2))*ss(.21,.12,ax);c=mix(c,V(c.x*.72,c.y*.50,c.z*.40),a*R.sarda);}
 return c;}
inline float cilios(V p,const Rosto&R){float d=1e9;float f=R.fem;for(int s=-1;s<=1;s+=2){V e=p-OE(s);e.x*=s;float r=RO+.0062;auto L=[&](float t){float x=t*r*.93f;float y=palpY(x,R)-.0015f;float z2=r*r-x*x-y*y;return V(x,y,sqrtf(max(z2,0.f)));};
  V a=L(-.88);for(int i=1;i<=8;i++){V b=L(-.88+1.76*i/8);float w0=mix(.0016,.0048,ss(0,.8,(i-1)/8.f)),w1=mix(.0016,.0048,ss(0,.8,i/8.f));if(f<.5){w0*=.62;w1*=.62;}d=min(d,cap(e,a,b,w0,w1));a=b;}
  if(f>.5){V o=L(.84);d=min(d,cap(e,o,o+V(.017,.013,-.006),.0046,.0010));V o2=L(.62);d=min(d,cap(e,o2,o2+V(.011,.013,.000),.0036,.0010));}}
 return d;}
inline float sobr(V p,const Rosto&R,float g,float alto=0,float arco=.012){V q(fabsf(p.x),p.y,p.z);float d=1e9;V a(.036,.074+alto,.2170),b(.090,.082+alto+arco,.2060),c(.146,.062+alto,.158);const int n=8;V u=a;for(int i=1;i<=n;i++){float t=(float)i/n;V w=a*((1-t)*(1-t))+b*(2*t*(1-t))+c*(t*t);float r0=g*(.80f+.5f*(i-1)/n-.95f*powf((i-1)/(float)n,2)),r1=g*(.80f+.5f*t-.95f*t*t);V uu=u,ww=w;d=min(d,cap(q,uu,ww,r0,r1));u=w;}
 d+=.055f*g*sinf((p.x*(p.x<0?-1.f:1.f)*1.0f+p.y*.9f)*330.f);return d*.9f;}
inline float pisca(V p,const Rosto&R){float d=1e9;for(int s=-1;s<=1;s+=2){V e=p-OE(s);float re=len(e);float ex=e.x*s;float c=fabsf(re-(RO+.0030f))-.0040f;c=smax(c,-(e.z-.012f),.006f);c=smax(c,e.y-palpY(ex,R)-.008f,.006f);c=smax(c,-(e.y+RO*.74f-6.5f*ex*ex),.006f);d=min(d,c);}return d;}
inline float piscaC(V p,const Rosto&R){float d=1e9;for(int s=-1;s<=1;s+=2){V e=p-OE(s);e.x*=s;float r=RO+.0070f;auto L=[&](float t){float x=t*r*.90f,y=-RO*.50f+5.0f*x*x;return V(x,y,sqrtf(max(r*r-x*x-y*y,0.f)));};V a=L(-.9);for(int i=1;i<=8;i++){V b=L(-.9+1.8*i/8);d=min(d,cap(e,a,b,R.fem>.5?.0040f:.0026f,R.fem>.5?.0040f:.0026f));a=b;}if(R.fem>.5){V o=L(.86);d=min(d,cap(e,o,o+V(.015,-.010,-.004),.0040,.0010));}}return d;}
// ---------- mão: punho na origem, dedos para +y, palma para +z, polegar para +x*lado
struct Mao{float c1=.5,c2=.5,c3=.4;float pol=.3;float abre=.10;float esc=1;float ind=1;};
inline float mao(V p,const Mao&H,float lado){p=p*(1/H.esc);p.x*=lado;float d=box(p-V(0,.052,0),V(.040,.044,.0165),.0165);d=smin(d,cap(p,V(0,-.05,0),V(0,.03,0),.027,.030),.03);d=smin(d,sph(p,V(.026,.030,.010),.020),.022);
 const float L[4]={.034,.040,.037,.029},X[4]={.031,.0105,-.0105,-.0305},Y[4]={.096,.101,.098,.090};
 for(int i=0;i<4;i++){float tot=0;V a(X[i],Y[i]-.012,0);float ab=(1.5f-i)*H.abre;float r=.0128-.0008*(i==3);float g[3]={H.c1,H.c2,H.c3};float seg=1e9;for(int s=0;s<3;s++){tot+=g[s]*(i==0?H.ind:1);float l=L[i]*(s==0?1.05:s==1?.80:.62);V dr(sinf(ab)*cosf(tot),cosf(ab)*cosf(tot),sinf(tot));V b=a+dr*l;seg=smin(seg,cap(p,a,b,r,r*.92f),.006);a=b;r*=.94;}d=smin(d,seg,.0095);}
 {V a(.030,.018,.008);float t=H.pol;V d1=nor(V(.80*cosf(t),.55,.75*sinf(t)+.12));V b=a+d1*.040;V d2=nor(V(.35*cosf(t),.75,.95*sinf(t)));V c=b+d2*.034;float s=smin(cap(p,a,b,.0165,.0142),cap(p,b,c,.0142,.0118),.006);d=smin(d,s,.013);}
 return d*H.esc;}
// pé de sandália: calcanhar na origem, ponta para +z
inline float pe(V p){float d=cap(p,V(0,.034,0),V(0,.026,.120),.036,.030);d=smin(d,cap(p,V(0,.10,-.004),V(0,.03,0),.036,.036),.04);for(int i=0;i<5;i++){float x=.026-.0135*i;d=smin(d,sph(p,V(x,.018,.150-.0045*i-(i==4?.004:0)),.0135-.0011*i),.012);}d=smax(d,-p.y+.006,.006);return d;}
inline float sola(V p){V q=p-V(0,.004,.062);q.x*=1.0;float d=box(q,V(.046,.010,.112),.010);d=smax(d,ell(p,V(0,.004,.062),V(.056,.05,.122)),.01);return d;}
inline float tiras(V p){float a=pe(p)-.0045;float t1=fabsf(p.z-.088+.25*p.y)-.009,t2=fabsf(p.y-.078)-.008,t3=fabsf(p.z-.046+.55*(p.y-.03))-.008;return max(a,min(t1,min(t2,t3)));}
