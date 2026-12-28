#include "molde.h"
// ---------- recompensas do caminho, para as imagens grandes: moedas, gemas e o baú fechado e aberto
static Pt ic(string n,string mat,V lo,V hi,float h,F f){Pt p=parte(n,mat,lo,hi,h,f);p.erro=.5f;return p;}
static float estrela(float x,float y,float R,float r){float a=atan2f(x,y);float s=2*PI/5;a=fabsf(fmodf(a+s*.5f+4*PI,s)-s*.5f);V p(len(V(x,y,0))*sinf(a),len(V(x,y,0))*cosf(a),0);V A_(0,R,0),B_(r*sinf(PI/5),r*cosf(PI/5),0);V e=B_-A_,w=p-A_;float c=(e.x*w.y-e.y*w.x)/len(e);return c;}
// moeda de raio 1 no plano xy; k 0 dourado (aro e estrela), 1 rosto
static float moeda(V p,int k){float r=len(V(p.x,p.y,0)),z=fabsf(p.z);if(k==1)return smax(r-.86f,z-.085f,.01f);float aro=smax(max(r-1.f,.80f-r),z-.130f,.045f);float es=smax(estrela(p.x,p.y,.50f,.215f),z-.122f,.030f);return min(aro,es);}
struct Mo{M m;float e;};
static float moedas(const vector<Mo>&L,V p,int k){float d=1e9;for(auto&o:L){V q=o.m.in(p)*(1/o.e);float b=len(q)-1.05f;if(b>.5f){d=min(d,b*o.e);continue;}d=min(d,moeda(q,k)*o.e);}return d;}
static M deita(V o,float yaw,float inc=0,float rol=0){M a=rotm(o,yaw,-90+inc,rol);return a;}
Peca i_moedas(string&){static vector<Mo>L;L.clear();for(int i=0;i<4;i++)L.push_back({deita(V(-.30f+.012f*(i%2),.045f+.078f*i,-.12f+.01f*(i%3)),20.f*i),.30f});for(int i=0;i<2;i++)L.push_back({deita(V(.40f,.045f+.078f*i,-.10f),35.f*i),.28f});L.push_back({rotm(V(.08f,.335f,.13f),-6,-9,0),.33f});const V a(-.64,-.02,-.46),b(.72,.72,.30);Peca P;P.push_back(ic("ouro","plast",a,b,.0052f,[](V p){return moedas(L,p,0);}));P.push_back(ic("face","plast",a,b,.0056f,[](V p){return moedas(L,p,1);}));return P;}
static float gema(V p){float d=p.y-.34f;for(int i=0;i<8;i++){float a=i*PI/4+.2f,c=sinf(a),s=cosf(a);float u=p.x*c+p.z*s;d=max(d,(u*.62f+(p.y-.13f)*.785f)-.62f*.62f-.0f);d=max(d,(u*.80f-(p.y+.02f)*.60f)-.80f*.62f);float a2=a+PI/8,u2=p.x*sinf(a2)+p.z*cosf(a2);d=max(d,(u2*.80f+(p.y-.08f)*.60f)-.80f*.62f);}return d;}
struct Ge{M m;float e;};
static float gemas(const vector<Ge>&L,V p){float d=1e9;for(auto&o:L){V q=o.m.in(p)*(1/o.e);d=min(d,(gema(q)-.012f)*o.e);}return d;}
static Pt gemP(string n,V a,V b,float h,const vector<Ge>*L){Pt p=ic(n,"gema",a,b,h,[=](V x){return gemas(*L,x);});p.erro=.25f;p.tom=[=](V x,V nn){float m=1e9;float t=.5f;for(auto&o:*L){V q=o.m.in(x)*(1/o.e);float l=len(q);if(l<m){m=l;V w=o.m.in(o.m.o+nn);t=q.y>.02f?.62f+.38f*cl(w.y*.6f+w.x*.3f+w.z*.3f):.12f+.42f*cl(.5f+w.x*.45f+w.z*.35f);}}return t;};return p;}
Peca i_gemas(string&){static vector<Ge>L;L={{rotm(V(-.38f,.40f,-.10f),10,8,12),.44f},{rotm(V(.38f,.38f,-.10f),-20,8,-14),.42f},{rotm(V(0,.32f,.18f),5,10,0),.48f}};Peca P;P.push_back(gemP("gema",V(-.78,-.12,-.52),V(.78,.86,.62),.0062f,&L));return P;}
// baú: caixa de tábuas, cantos e cintas douradas; a é a abertura da tampa em graus
static float tabua(float y,float n){float k=y*n;float f=k-floorf(k);return gau(min(f,1-f)/n,.0040f);}
static Peca bau(float ab){static M T;static float W=.36f,D_=.235f,H=.27f;T=M();T.o=V(0,H,-D_);{float a=ab*PI/180;T.y=V(0,cosf(a),-sinf(a));T.z=V(0,sinf(a),cosf(a));T.x=V(1,0,0);}static bool AB;AB=ab>1;
 static auto CX=[](V p,float g){return box(p-V(0,H*.5f,0),V(W+g,H*.5f+g,D_+g),.012f);};// tampa em coordenadas dela: meio cilindro sobre a caixa
 static auto TA=[](V q,float g){float z=q.z-D_;float r=len(V(0,q.y*1.12f,z))-(D_+g);return smax(max(r,fabsf(q.x)-W-g),-q.y-.002f,.008f);};static auto OCO=[](V q,float g){return smax(len(V(0,max(q.y,0.f)*1.12f,q.z-D_))-(D_-g),fabsf(q.x)-W+g,.004f);};const V a(-.50,-.03,-.70),b(.50,.84,.36);Peca P;
 P.push_back(ic("madeira","madeira",a,b,.0052f,[](V p){float d=CX(p,0);if(p.z>D_-.03f||fabsf(p.x)>W-.03f)d+=.0060f*tabua(p.y,13.f);d=smax(d,-box(p-V(0,H*.5f+.030f,0),V(W-.022f,H*.5f,D_-.022f),.01f),.006f);V q=T.in(p);float t=TA(q,0);float az=atan2f(q.y*1.12f,q.z-D_);t+=.0060f*tabua(az*D_,13.f);t=smax(t,-OCO(q,.022f),.006f);return min(d,t);}));
 P.back().tom=[](V p,V){return cl(.45f+.18f*nz(V(p.x*7,p.y*42,p.z*7)));};
 P.push_back(ic("ouro","plast",a,b,.0050f,[](V p){float s=CX(p,.004f);float ax=fabsf(p.x);float r=1e9;auto fx=[&](float sd,float m,float w){return smax(fabsf(sd)-.0100f,m-w,.006f);};r=min(r,fx(s,fabsf(ax-.235f),.026f));r=min(r,smax(fabsf(s)-.0110f,min(min(.022f+p.y*0+max(p.y-.034f,-1.f),max(H-.026f-p.y,-1.f)),max(W-.034f-ax,D_-.036f-fabsf(p.z))),.006f));r=smax(r,-box(p-V(0,H*.5f+.05f,0),V(W-.020f,H*.5f,D_-.020f),.008f),.004f);
   V q=T.in(p);float t=TA(q,.004f);float qx=fabsf(q.x);r=min(r,fx(t,fabsf(qx-.235f),.026f));r=min(r,smax(fabsf(t)-.0110f,min(W-.030f-qx,q.y-.030f),.006f));if(AB)r=smax(r,-OCO(q,.017f),.004f);
   V f=(AB?p:p)-V(0,H-.028f,D_+.016f);float fe=box(f,V(.044f,.050f,.014f),.012f);fe=smax(fe,-min(len(V(f.x,f.y-.008f,0))-.0110f,max(fabsf(f.x)-.0050f,fabsf(f.y+.012f)-.018f)),.003f);return min(r,fe);}));
 P.push_back(ic("escuro","fosco",V(-.06,.18,.22),V(.06,.32,.28),.0040f,[](V p){return box(p-V(0,H-.030f,D_+.018f),V(.030f,.036f,.0045f),.004f);}));
 if(ab>1){static vector<Mo>L;static vector<Ge>G;L.clear();for(int i=0;i<34;i++){float x=mix(-.245f,.245f,hsh(i*3.1f)),z=mix(-.125f,.125f,hsh(i*7.7f+1));float y=.215f+.085f*(1-powf(fabsf(x)/.32f,2))*(1-powf(fabsf(z)/.26f,2))+.018f*(i%3);L.push_back({deita(V(x,y,z),360*hsh(i*1.9f),70*(hsh(i*5.3f)-.5f),60*(hsh(i*2.7f)-.5f)),.078f});}G={{rotm(V(-.13f,.352f,.05f),20,18,20),.115f},{rotm(V(.05f,.385f,-.05f),-15,10,-10),.120f},{rotm(V(.19f,.355f,.05f),40,20,-24),.110f}};
  const V c(-.38,.14,-.28),e(.38,.52,.30);P.push_back(ic("moeda","plast",c,e,.0040f,[](V p){float d=moedas(L,p,0);return min(d,smax(ell(p,V(0,.19f,0),V(.330f,.095f,.205f)),fabsf(p.x)-W+.03f,.01f));}));P.push_back(ic("face","plast",c,e,.0042f,[](V p){return moedas(L,p,1);}));P.push_back(gemP("gema",c,e,.0034f,&G));}
 return P;}
Peca i_bau(string&){return bau(0);}
Peca i_bauab(string&){return bau(104);}
