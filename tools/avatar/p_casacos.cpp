#include "molde.h"
// ---------- blusas de frio
static Pt punhos(float t0,float t1,float r0,float r1,float e,const char*mat="canelado"){Pt u=parte("punho",mat,V(-.47,.74,-.12),V(.47,.96,.14),.0036f,[=](V p){float a=anelM(p,t0,t1,r0,r1,e);return a;});uvM(u,2);return u;}
static Pt cinta(const Blu*b,float o,float y0,float y1,float e,const char*mat="canelado"){Pt u=parte("barra",mat,V(-.26,y0-.02f,-.24),V(.26,y1+.02f,.26),.0044f,[=](V p){return cintaT(p,*b,o,y0,y1,e);});uvT(u);return u;}
static void frio(Blu&b,Man&m,float o,float barra){b=Blu();b.o=o;b.barra=barra;b.bojo=.010f;b.solta=0;b.dob=1.25f;m=Man();m.fim=1.80f;m.r0=FE?.052f:.061f;m.r1=FE?.045f:.052f;m.r2=FE?.036f:.042f;m.queda=.006f;m.bojo=.007f;m.dob=1.25f;}
// capuz caído: rolo em volta do pescoço e bolsa nas costas
struct Capuz{Fio r;float o;float d(V p)const{float a=r.d(p);float z0=-(.100f+o);float b=ell(p,V(0,1.140f,z0-.028f),V(.104f,.094f,.044f));b=smin(b,ell(p,V(0,1.066f,z0-.026f),V(.050f,.046f,.030f)),.04f);float x=smin(a,b,.026f);
  V q=esp(p);x-=(.0040f*(cris(q.x*56-(p.y-1.10f)*30,1.4f)-.45f))*ss(z0+.03f,z0-.03f,p.z);return x*.88f;}};
static Capuz capuz(const Blu&b,float g=1){Capuz c;c.o=b.o;c.r.fecha=true;c.r.r.clear();const int N=48;for(int i=0;i<N;i++){float a=2*PI*i/N,k=.5f-.5f*cosf(a);V A=noPano(b,b.o,a,yDec(b,a,0));V er(sinf(a),0,cosf(a));c.r.p.push_back(A+er*(.010f+.022f*k)*g+V(0,.004f-.020f*k,0));c.r.r.push_back(mix(.0155f,.0330f,ss(0,.85f,k))*g);}return c;}
Peca moletom(string&){moldes();static Blu b;static Man m;frio(b,m,.0330f,.742f);b.yF=1.158f;golaL(b);Peca P;
 P.push_back(pano("pano","malha",TLO,THI,.0046f,[](V p){return blusa(p,b,&m);},&b,&m));P.push_back(cinta(&b,.0290f,.694f,.748f,.0060f));P.push_back(punhos(1.755f,1.965f,FE?.0385f:.0440f,FE?.0345f:.0395f,.0060f));
 static Capuz c;c=capuz(b);Pt h=parte("capuz","malha",V(-.22,1.02,-.26),V(.22,1.34,.20),.0046f,[](V p){return c.d(p);});uvB0(h,&b);P.push_back(h);
 Pt k=parte("bolso","malha",V(-.16,.74,.04),V(.16,.94,.26),.0040f,[](V p){if(p.z<0)return .1f;float s=blusaC(p,b.o+.0030f,b);float x=fabsf(p.x);float q=max(max(fabsf(p.y-.835f)-.072f,x-.118f),(x*.80f+(p.y-.835f)*.60f)-.108f);return smax(fabsf(s)-.0042f,q,.004f);});uvB0(k,&b);P.push_back(k);
 static Fio f[2];for(int i=0;i<2;i++){float s=i?1:-1;vector<V>K_;for(int j=0;j<=6;j++){float u=j/6.f;K_.push_back(naFrente(b,b.o+.0075f,s*(.034f+.010f*u+(i?.004f:0)*u),mix(1.150f,i?1.020f:1.035f,u),1));}f[i]=fio(K_,.0048f,20);}
 Pt o=parte("cordao","malha",V(-.08,.98,.06),V(.08,1.18,.26),.0026f,[](V p){float d=1e9;for(int i=0;i<2;i++){d=min(d,f[i].d(p));V a=f[i].p.back();d=min(d,cap(p,a+V(0,.004f,0),a-V(0,.018f,0),.0066f,.0066f));}return d;});P.push_back(o);return P;}
Peca sueter(string&){moldes();static Blu b;static Man m;frio(b,m,.0280f,.738f);b.yF=1.150f;golaL(b);Peca P;P.push_back(pano("pano","trico",TLO,THI,.0046f,[](V p){return blusa(p,b,&m);},&b,&m));P.push_back(cinta(&b,.0240f,.696f,.744f,.0060f));P.push_back(punhos(1.755f,1.965f,FE?.0365f:.0420f,FE?.0335f:.0385f,.0060f));
 Pt g=parte("gola","canelado",GLO,GHI,.0032f,[](V p){return golaF(p,b,.030f,.0072f,.0020f);});uvG(g);P.push_back(g);return P;}
Peca golaalta(string&){moldes();static Blu b;static Man m;b=Blu();b.o=.0165f;b.barra=.690f;b.justo=FE?.55f:.40f;b.solta=.002f;b.yF=1.205f;b.gx=FE?.074f:.090f;golaL(b);m=Man();m.fim=1.94f;m.r0=FE?.047f:.055f;m.r1=FE?.037f:.043f;m.r2=FE?.025f:.029f;m.queda=.002f;Peca P;P.push_back(pano("pano","canelado",TLO,THI,.0046f,[](V p){return blusa(p,b,&m);},&b,&m));
 Pt g=parte("gola","canelado",V(-.16,1.14,-.16),V(.16,1.34,.16),.0034f,[](V p){V w=p-V(0,1.246f,-.016f);{float y=w.y*cosf(.10f)-w.z*sinf(-.10f)*-1;w.y=p.y-1.246f+.10f*w.z;}float r=len(V(w.x,0,w.z*.98f));float R=(FE?.0720f:.0860f)+.10f*max(-w.y-.005f,0.f);float d=smax(fabsf(r-R)-.0090f,fabsf(w.y)-.034f,.009f);float d2=smax(fabsf(r-R-.0060f-.05f*max(.012f-w.y,0.f))-.0080f,fabsf(w.y-.010f)-.023f,.008f);return smin(d,d2,.004f);});uvG(g);P.push_back(g);return P;}
// ---------- por cima da camisa
// zíper: trilho e dentes, na beira da frente aberta
static Pt ziper(const Blu*b,float y0,float y1){Pt z=parte("ziper","prata",V(-.14,y0-.01f,.03),V(.14,y1+.01f,.28),.0024f,[=](V p){if(p.z<0)return .1f;float s=blusaC(p,b->o-.0035f,*b);float x=fabsf(p.x)-vao(*b,p.y)-.0012f;return max(max(fabsf(s)-.0052f,fabsf(x)-.0036f),max(y0-p.y,p.y-y1));});z.tom=[](V p,V){return fmodf(p.y*86.f,1.f)<.5f?.72f:.26f;};z.ocl=false;return z;}
static void sobre(Blu&b,Man&m,float o,float barra,float ab,float abB){b=Blu();b.o=o;b.barra=barra;b.solta=.002f;b.abre=ab;b.abreB=abB;b.dob=1.1f;m=Man();m.fim=1.90f;m.r0=FE?.051f:.060f;m.r1=FE?.043f:.050f;m.r2=FE?.034f:.040f;m.queda=.005f;m.dob=1.15f;}
Peca jeans_(string&){moldes();static Blu b;static Man m;sobre(b,m,.0390f,.748f,.036f,.046f);m.fim=1.80f;b.yF=1.168f;b.gx=FE?.082f:.098f;golaL(b);Peca P;
 Pt c=pano("pano","sarja",TLO,THI,.0046f,[](V p){float d=blusa(p,b,&m);float x=fabsf(p.x);// costuras: pala e recortes
   float g=gau(p.y-1.060f,.0040f)*(fabsf(p.x)<.19f)+gau(x-(.098f-.12f*(1.06f-p.y)),.0040f)*(p.z>0&&p.y<1.058f)+gau(x-(.105f-.10f*(1.06f-p.y)),.0040f)*(p.z<0&&p.y<1.058f);return d+.0011f*g;},&b,&m);c.h=.0036f;P.push_back(c);
 P.push_back(cinta(&b,.0390f,.706f,.752f,.0062f,"sarja"));P.push_back(punhos(1.775f,1.945f,FE?.0440f:.0500f,FE?.0420f:.0480f,.0062f,"sarja"));
 static Colar k;k=colar(b,.42f,.020f,.050f,V(FE?.082f:.094f,1.098f,0),.0085f,.0052f);Pt g=parte("gola","sarja",GLO,GHI,.0032f,[](V p){return colarD(p,k);});uvB0(g,&b);P.push_back(g);
 Pt s=parte("bolso","sarja",V(-.17,.94,.02),V(.17,1.08,.28),.0036f,[](V p){V q=esp(p);float d=remendo(q,b,.0040f,.0036f,.100f,1.036f,.036f,.0165f,.004f);if(q.z>0)d=min(d,smax(fabsf(blusaC(p,b.o+.0040f,b))-.0036f,max(fabsf(q.x-.100f)-.036f,max(-(p.y-1.012f+.35f*fabsf(q.x-.100f)*-1)-.012f,p.y-1.030f)),.002f));return d;});uvB0(s,&b);P.push_back(s);
 Pt o=parte("botao","cobre",V(-.17,.69,.02),V(.17,1.07,.28),.0022f,[](V p){static vector<V>K_;
  #pragma omp critical(bj)
  if(K_.empty()||K_[0].y!=(FE?.7281f:.728f)){K_.clear();K_.push_back(naFrente(b,b.o+.0080f,.058f,FE?.7281f:.728f));for(int i=0;i<4;i++){float y=.795f+.078f*i;K_.push_back(naFrente(b,b.o+.0020f,vao(b,y)+.013f,y,1));}K_.push_back(naFrente(b,b.o+.0085f,.100f,1.022f,1));}
  float d=1e9;V q=esp(p);for(V k:K_)d=min(d,ell(q,k,V(.0078f,.0078f,.0046f)));return d;});o.erro=.8f;P.push_back(o);return P;}
Peca couro_(string&){moldes();static Blu b;static Man m;sobre(b,m,.0390f,.752f,.030f,.040f);b.yF=1.170f;b.gx=FE?.082f:.098f;golaL(b);Peca P;
 P.push_back(pano("pano","couro",TLO,THI,.0046f,[](V p){float d=blusa(p,b,&m);V q=esp(p);float t=parB(q);float x=fabsf(p.x);float g=gau(p.y-1.075f,.0028f)*(x<.17f)*(p.z<0);d+=.0022f*g;d-=.0030f*(distB(q)<.13f&&t>.10f&&t<1.9f)*0;return d;},&b,&m));
 P.push_back(cinta(&b,.0370f,.704f,.756f,.0062f,"canelado"));
 static Colar k;k=colar(b,.44f,.022f,.048f,V(FE?.080f:.092f,1.104f,0),.0085f,.0056f);Pt g=parte("gola","couro",GLO,GHI,.0032f,[](V p){return colarD(p,k);});uvB0(g,&b);P.push_back(g);P.push_back(ziper(&b,.712f,1.150f));
 Pt s=parte("bolso","prata",V(-.17,.80,.02),V(.17,.94,.28),.0024f,[](V p){V q=esp(p);if(p.z<0)return .1f;float s=blusaC(p,b.o+.0012f,b);V a(.082f,.905f,0),c(.122f,.835f,0);float h;V w(q.x,q.y,0);float d=capt(w,a,c,h);return max(fabsf(s)-.0040f,d-.0040f);});s.tom=[](V p,V){return fmodf(p.y*86.f,1.f)<.5f?.72f:.26f;};P.push_back(s);return P;}
Peca college(string&){moldes();static Blu b;static Man m;sobre(b,m,.0380f,.752f,.026f,.034f);b.bojo=.009f;m.fim=1.80f;m.bojo=.008f;m.r2=FE?.038f:.044f;b.yF=1.160f;golaL(b);Peca P;
 P.push_back(pano("pano","la",TLO,THI,.0046f,[](V p){return blusa(p,b,&m,.009f,0,1);},&b,&m));P.push_back(pano("manga","couro",TLO,THI,.0046f,[](V p){return blusa(p,b,&m,.009f,0,2);},&b,&m));
 P.push_back(cinta(&b,.0340f,.700f,.757f,.0066f));P.push_back(punhos(1.760f,1.965f,FE?.0420f:.0475f,FE?.0370f:.0420f,.0066f));
 Pt g=parte("gola","canelado",GLO,GHI,.0034f,[](V p){float d=golaF(p,b,.036f,.0076f,.0020f);if(p.z>0)d=smax(d,(vao(b,p.y)-fabsf(p.x))*.9f,.004f);return d;});uvG(g);P.push_back(g);
 Pt o=parte("botao","plast",V(-.10,.70,.02),V(.10,1.16,.28),.0022f,[](V p){static vector<V>K_;
  #pragma omp critical(bc)
  if(K_.empty()||K_[0].y!=(FE?.7281f:.728f)){K_.clear();for(int i=0;i<6;i++){float y=(FE?.7281f:.728f)+.076f*i;K_.push_back(naFrente(b,b.o+(i?.0020f:.0050f),vao(b,y)+.014f,y,1));}}
  float d=1e9;if(p.x<0)return .05f-p.x;for(V k:K_)d=min(d,ell(p,k,V(.0086f,.0086f,.0050f)));return d;});P.push_back(o);return P;}
Peca aberta(string&){moldes();static Blu b;static Man m;sobre(b,m,.0350f,.655f,.050f,.066f);b.solta=.008f;m.fim=1.16f;m.r1=FE?.046f:.054f;b.yF=1.176f;b.gx=FE?.080f:.095f;golaL(b);Peca P;
 P.push_back(pano("pano","algodao",TLO,THI,.0046f,[](V p){float d=blusa(p,b,&m);if(p.z>0&&p.y<1.16f&&p.y>b.barra+.003f)d-=.0026f*ss(.0360f,.0330f,fabsf(p.x)-vao(b,p.y));return d;},&b,&m));
 static Colar k;k=colar(b,.50f,.022f,.044f,V(FE?.086f:.098f,1.108f,0),.0075f,.0042f);Pt g=parte("gola","algodao",GLO,GHI,.0030f,[](V p){return colarD(p,k);});uvB0(g,&b);P.push_back(g);
 Pt u=parte("punho","algodao",V(-.44,.86,-.13),V(.44,1.06,.14),.0036f,[](V p){float r=FE?.0790f:.0880f;return smin(anelM(p,.985f,1.175f,r,r-.002f,.0056f),anelM(p,1.02f,1.150f,r+.0070f,r+.0055f,.0050f),.004f);});uvM(u,1.2f);P.push_back(u);
 Pt o=parte("botao","osso",V(-.12,.62,.02),V(.12,1.14,.28),.0021f,[](V p){static vector<V>K_;
  #pragma omp critical(ba)
  if(K_.empty()||K_[0].y!=(FE?.7001f:.700f)){K_.clear();for(int i=0;i<6;i++){float y=(FE?.7001f:.700f)+.078f*i;K_.push_back(naFrente(b,b.o+.0040f,vao(b,y)+.017f,y,1));}}
  float d=1e9;if(p.x<0)return .05f-p.x;for(V k:K_)d=min(d,botao(p,k,.0078f));return d;});o.erro=.8f;P.push_back(o);return P;}
// ---------- blazer: lapela em tira dobrada para fora
static float lapX(const Blu&b,float y){return max(.004f,(y-b.vd)/b.vi+.002f);}
static void lapela(const Blu&b,Tira*t,Tira&g,float larg,float yn,float sobe,float e,float golaL_){for(int k=0;k<2;k++){float s=k?1:-1;t[k]=Tira();const int N=16;for(int i=0;i<=N;i++){float u=(float)i/N;float ya=mix(b.vd+.004f,yn+.030f,u),yb=mix(b.vd+.004f,yn-.006f,powf(u,.95f));float w=larg*powf(ss(0,.92f,u),.75f)*(1.0f);t[k].a.push_back(naFrente(b,b.o+sobe*.5f,s*lapX(b,ya),ya));t[k].b.push_back(naFrente(b,b.o+sobe,s*(lapX(b,yb)+w),yb));}t[k].e=e;t[k].fim();}
 g=Tira();const int N=46;for(int i=0;i<=N;i++){float s=(float)i/N*2-1;float yf=yn+.034f;float xf=lapX(b,yf);float a0=atan2f(xf,naFrente(b,b.o,xf,yf).z+.012f);float a=PI+s*(PI-a0);V A=noPano(b,b.o,a,yDec(b,a,0));for(int q=0;q<3;q++)A=noPano(b,b.o,a,yDec(b,a,A.x));V er(sinf(a),0,cosf(a));float f=ss(.62f,1.f,fabsf(s));V T_=A+V(0,.020f*(1-f),0)+er*.005f;V q=A;float an=0;for(int k=0;k<60&&an<golaL_;k++){V n=noPano(b,b.o+sobe+.001f,a,q.y-.0022f);an+=len(n-q);q=n;}V D=naFrente(b,b.o+sobe+.001f,(sinf(a)>0?1:-1)*(xf+golaL_*1.02f),yf-.016f);q=mix(q,D,powf(f,1.6f));if(f>.05f&&q.z>0){V m=naFrente(b,b.o+sobe+.001f,q.x,q.y);q=mix(q,m,ss(.05f,.4f,f));}g.a.push_back(T_);g.b.push_back(q);}g.e=e;g.fim();}
Peca blazer(string&){moldes();static Blu b;static Man m;sobre(b,m,.0345f,.655f,0,0);b.justo=FE?.55f:.42f;b.dob=.55f;b.solta=.002f;m.dob=.65f;b.vd=.878f;b.vi=3.55f;b.yF=1.176f;b.gx=FE?.082f:.096f;b.fr=[](float y){return y<.815f?.0f+.115f*powf(cl((.815f-y)/.16f),1.9f):-.02f;};golaL(b);m.r0=FE?.050f:.0590f;m.r1=FE?.040f:.047f;m.r2=FE?.030f:.036f;m.fim=1.90f;Peca P;
 P.push_back(pano("pano","la",TLO,THI,.0046f,[](V p){float d=blusa(p,b,&m);if(p.z>0)d+=.0030f*gau(p.x+.013f-.10f*powf(cl((.815f-p.y)/.16f),1.9f),.0024f)*(p.y<.885f&&p.y>.80f);d+=.0018f*gau(fabsf(p.x)-(.075f+.20f*cl(1.0f-p.y)*.12f),.0024f)*(p.z>0&&p.y<.99f&&p.y>.75f);return d;},&b,&m));
 static Tira t[2],g;lapela(b,t,g,FE?.056f:.064f,1.078f,.0085f,.0042f,.044f);Pt l=parte("gola","la",GLO,GHI,.0030f,[](V p){return min(g.d(p),min(t[0].d(p),t[1].d(p)));});uvB0(l,&b);P.push_back(l);
 Pt k=parte("bolso","la",V(-.18,.72,.02),V(.18,1.06,.28),.0034f,[](V p){V q=esp(p);float d=remendo(q,b,.0030f,.0034f,.098f,.796f,.040f,.0125f,.003f);float s=blusaC(p,b.o+.0028f,b);if(p.z>0)d=min(d,smax(fabsf(s)-.0030f,box(V(p.x-.088f,p.y-.985f-.12f*(p.x-.088f),0),V(.028f,.0065f,.01f),.002f),.002f));return d;});uvB0(k,&b);P.push_back(k);
 Pt o=parte("botao","fosco",V(-.46,.74,-.12),V(.46,.92,.28),.0022f,[](V p){static vector<V>K_;
  #pragma omp critical(bz)
  if(K_.empty()||K_[0].y!=(FE?.8601f:.860f)){K_.clear();for(int i=0;i<2;i++)K_.push_back(naFrente(b,b.o+.0045f,-.002f,(FE?.8601f:.860f)-.052f*i,1));}
  float d=1e9;if(fabsf(p.x)<.05f)for(V k:K_)d=min(d,botao(p,k,.0110f,.0050f));else d=fabsf(p.x)-.02f;return d;});o.erro=.8f;P.push_back(o);
 Pt h=parte("lenco","seda",V(.04,.96,.02),V(.13,1.04,.28),.0026f,[](V p){float s=blusaC(p,b.o+.0040f,b);float x=p.x-.088f,y=p.y-.990f-.12f*x;float q=max(-y,y-(.020f-.55f*fabsf(fmodf(fabsf(x+.0f)+.0065f,.0130f)-.0065f)*1.6f));return smax(fabsf(s)-.0034f,max(q,fabsf(x)-.0225f),.0015f);});P.push_back(h);return P;}
// ---------- sobretudo
Peca sobretudo(string&){moldes();static Blu b;static Man m;sobre(b,m,.0440f,.405f,0,0);b.dob=.8f;b.solta=.014f;b.vd=.930f;b.vi=2.95f;b.yF=1.172f;b.gx=FE?.086f:.100f;b.fr=[](float y){return y<.80f?.006f+.060f*powf(cl((.80f-y)/.40f),1.3f):-.02f;};golaL(b);m.r0=FE?.055f:.064f;m.r1=FE?.047f:.054f;m.r2=FE?.040f:.046f;m.fim=1.90f;m.dob=.8f;Peca P;
 P.push_back(pano("pano","la",V(-.50,.36,-.30),V(.50,1.34,.32),.0050f,[](V p){float d=blusa(p,b,&m,.011f);if(p.z>0)d+=.0016f*gau(p.x+.050f,.0034f)*(p.y<.94f);return d;},&b,&m));
 static Tira t[2],g;lapela(b,t,g,FE?.070f:.080f,1.082f,.0100f,.0056f,.056f);Pt l=parte("gola","la",V(-.26,.90,-.26),GHI,.0032f,[](V p){return min(g.d(p),min(t[0].d(p),t[1].d(p)));});uvB0(l,&b);P.push_back(l);
 Pt k=parte("bolso","la",V(-.20,.66,.02),V(.20,.82,.30),.0036f,[](V p){V q=esp(p);return remendo(q,b,.0032f,.0044f,.112f,.752f,.042f,.0165f,.004f);});uvB0(k,&b);P.push_back(k);
 Pt o=parte("botao","fosco",V(-.09,.62,.02),V(.09,.94,.32),.0024f,[](V p){static vector<V>K_;
  #pragma omp critical(bs)
  if(K_.empty()||K_[0].y!=(FE?.8951f:.895f)){K_.clear();for(int i=0;i<3;i++)K_.push_back(naFrente(b,b.o+.0050f,.036f,(FE?.8951f:.895f)-.092f*i,1));}
  float d=1e9;V q=esp(p);for(V k:K_)d=min(d,botao(q,k,.0145f,.0058f));return d;});o.erro=.8f;P.push_back(o);return P;}
// ---------- corta-vento de duas cores, com capuz
Peca vento(string&){moldes();static Blu b;static Man m;sobre(b,m,.0390f,.735f,.020f,.026f);b.bojo=.010f;m.fim=1.84f;m.bojo=.006f;m.r2=FE?.036f:.042f;b.yF=1.166f;golaL(b);Peca P;static auto lin=[](V p){V q=esp(p);return p.y-(1.010f-.10f*fabsf(sinf(RB.ang(p)))*0);};
 P.push_back(pano("pano","nylon",TLO,THI,.0046f,[](V p){return smax(blusa(p,b,&m),lin(p)*.8f,.0025f);},&b,&m));P.push_back(pano("manga","nylon",TLO,THI,.0046f,[](V p){return smax(blusa(p,b,&m),-lin(p)*.8f,.0025f);},&b,&m));
 P.push_back(cinta(&b,.0350f,.700f,.742f,.0056f,"nylon"));P.push_back(punhos(1.800f,1.940f,FE?.0400f:.0450f,FE?.0370f:.0420f,.0056f,"nylon"));
 static Capuz c;c=capuz(b,.92f);Pt h=parte("capuz","nylon",V(-.22,1.02,-.26),V(.22,1.34,.20),.0046f,[](V p){float d=c.d(p);if(p.z>0)d=smax(d,(vao(b,p.y)-fabsf(p.x))*.9f,.006f);return d;});uvB0(h,&b);P.push_back(h);P.push_back(ziper(&b,.704f,1.160f));return P;}
// ---------- colete acolchoado
Peca colete(string&){moldes();static Blu b;sobre(b,*new Man(),.0300f,.700f,.022f,.030f);b.cava=true;b.cx=FE?.040f:.046f;b.cy=1.118f;b.cr=FE?.074f:.082f;b.ch=FE?.092f:.104f;b.dob=.4f;b.yF=1.176f;golaL(b);Peca P;static auto gomo=[](V p){return .0135f*powf(fabsf(sinf((p.y-.700f)*PI/.062f)),.60f)*ss(1.215f,1.190f,p.y);};
 P.push_back(pano("pano","nylon",V(-.28,.62,-.26),V(.28,1.34,.28),.0044f,[](V p){return (blusa(p,b,0)-gomo(p))*.80f;},&b,0));
 Pt g=parte("gola","nylon",GLO,GHI,.0036f,[](V p){float a=angN(p);V w=p;static Fio f;
  #pragma omp critical(co)
  if(f.p.empty()||f.r[0]!=(FE?.0131f:.013f)){f=Fio();f.fecha=true;f.r={FE?.0131f:.013f};for(V q:b.L.p){V er=nor(V(q.x,0,q.z+.012f));f.p.push_back(q+er*-.002f+V(0,.010f,0));}}
  float d=1e9;for(int k=0;k<2;k++){Fio*z=&f;float m=1e9;for(size_t i=0;i<z->p.size();i++){V a_=z->p[i]+V(0,.019f*k,0),b_=z->p[(i+1)%z->p.size()]+V(0,.019f*k,0);m=min(m,cap(p,a_,b_,.0125f,.0125f));}d=min(d,m);}if(p.z>0)d=smax(d,(vao(b,p.y)-fabsf(p.x))*.9f,.005f);return d;});uvG(g);P.push_back(g);P.push_back(ziper(&b,.706f,1.200f));return P;}
// ---------- cardigã
Peca cardiga(string&){moldes();static Blu b;static Man m;sobre(b,m,.0330f,.700f,0,0);b.bojo=.006f;m.fim=1.80f;m.bojo=.006f;b.vd=.930f;b.vi=3.1f;b.yF=1.166f;b.fr=[](float y){return y<.95f?.012f:.012f;};golaL(b);Peca P;
 static auto bei=[](V p){float x=fabsf(p.x);float e=p.y<b.vd+.03f?vao(b,p.y):max(vao(b,p.y),(p.y-b.vd)/b.vi);return e;};
 P.push_back(pano("pano","trico",TLO,THI,.0046f,[](V p){return blusa(p,b,&m);},&b,&m));P.push_back(cinta(&b,.0300f,.662f,.707f,.0062f));P.push_back(punhos(1.755f,1.965f,FE?.0390f:.0440f,FE?.0345f:.0395f,.0060f));
 Pt g=parte("gola","canelado",V(-.24,.64,-.24),GHI,.0034f,[](V p){float s=blusaC(p,b.o+.0020f,b);if(s>.05f)return s;float d=b.L.d0(p)-.0150f;if(p.z>0&&p.y<b.vd+.05f)d=min(d,fabsf(fabsf(p.x)-.0230f)-.0130f);d=max(d,.664f-p.y);return smax(fabsf(s)-.0070f,d,.004f)*.85f;});uvG(g);P.push_back(g);
 Pt o=parte("botao","fosco",V(-.06,.66,.02),V(.06,.96,.28),.0022f,[](V p){static vector<V>K_;
  #pragma omp critical(bk)
  if(K_.empty()||K_[0].y!=(FE?.6901f:.690f)){K_.clear();for(int i=0;i<4;i++)K_.push_back(naFrente(b,b.o+.0095f,.0230f,(FE?.6901f:.690f)+.075f*i,1));}
  float d=1e9;if(p.x<0)return .05f-p.x;for(V k:K_)d=min(d,botao(p,k,.0090f));return d;});o.erro=.8f;P.push_back(o);return P;}
