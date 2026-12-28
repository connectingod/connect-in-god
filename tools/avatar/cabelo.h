#pragma once
// ferramentas dos cabelos, barbas e chapéus: tudo em coordenadas da cabeça (u)
#include "molde.h"
// ---------- cabelo: u é o ponto a partir do centro da cabeça. Um arquivo só (feito em SX=1) serve aos dois corpos
float cabe(V p,bool orelha,bool olho);
static V Hc(V p){return p-B.HC;}
static float cran(V u){return cabe(u,false,false);}
static const V CLO_(-.40f,-.36f,-.40f),CHI_(.40f,.52f,.34f);
static float capa(V u,V g,V c=V(0,.052f,-.022f)){return ell(u,c,V(.216f+g.x,.222f+g.y,.228f+g.z));}
// sulcos dos fios: "s" cresce de lado a lado da mecha
static float fios(float s,float amp){return amp*(.52f*cris(s,1.25f)+.30f*cris(s*2.17f+1.3f+.8f*sinf(s*.31f),1.25f)+.18f*cris(s*4.31f+.7f,1.2f)-.50f);}
// altura da linha do cabelo em volta da cabeça (0 na frente)
static float linha(V u,float yc=.150f,float nuca=-.128f){float th=fabsf(atan2f(u.x,u.z));float y=yc-.006f+.008f*cosf(th*4.f);y=mix(y,.060f,ss(.82f,1.10f,th));y=mix(y,-.018f,ss(1.10f,1.24f,th));y=mix(y,.052f,ss(1.30f,1.40f,th));return mix(y,nuca,ss(1.84f,2.04f,th));}
static float orel(V u,float d,float r=.052f){return fabsf(u.x)>.15f?smax(d,r-len(V(0,(u.y+.006f)*.95f,(u.z+.010f)*1.15f)),.010f):d;}
static int cartaC(V p){V u=Hc(p)-V(0,.03f,-.02f);V a(fabsf(u.x),fabsf(u.y),fabsf(u.z));if(a.y>a.x&&a.y>a.z*.95f)return 0;return a.x>a.z?(u.x<0?1:2):(u.z<0?3:4);}
static UV uvC(V p,int k){V u=Hc(p);if(k==0)return {u.x,u.z};if(k<3)return {u.z,u.y};return {u.x,u.y};}
static Pt pel(string n,V lo,V hi,float h,F f){Pt p=parte(n,"cabelo",B.HC+lo,B.HC+hi,h,[=](V x){return f(Hc(x));});p.carta=cartaC;p.uv=uvC;p.volta=p.voltaM=0;p.erro=.9f;return p;}
static float casq(V u,float g,float yc=.150f,float nuca=-.128f){float d=cran(u)-g;d=max(d,-.05f);d=smax(d,linha(u,yc,nuca)-u.y,.012f);return orel(u,d);}
// casquinha rente à pele, que afina até sumir na beirada
static float rente(V u,float g,float yc=.150f,float nuca=-.128f){float l=u.y-linha(u,yc,nuca);if(fabsf(u.x)>.15f)l=min(l,len(V(0,(u.y+.006f)*.95f,(u.z+.010f)*1.15f))-.052f);float d=cran(u)-.0010f-g*ss(-.002f,.030f,l);d=max(d,-.05f);d=smax(d,linha(u,yc,nuca)-u.y,.004f);return orel(u,d);}
// ---------- mechas soltas: caminhos com raio que afina
struct Mec{vector<Chain>c;float k=.010f;float d(V p,float m=1e9)const{for(auto&h:c){if(h.bb(p)>m+k)continue;m=smin(m,h.d(p),k);}return m;}int perto(V p)const{float m=1e9;int j=0;for(size_t i=0;i<c.size();i++){if(c[i].bb(p)>m)continue;float d=c[i].d(p);if(d<m){m=d;j=i;}}return j;}};
static V fora(V u,float g){for(int i=0;i<4;i++){float d=cran(u);V n=grad(cran,u,.004f);u=u+n*(g-d);}return u;}      // ponto a "g" da pele
static float rnd(float a,float b=0){return hsh(a*12.99f+b*78.2f+1.7f);}
static void tomM(Pt&p,const Mec*m){p.tom=[=](V x,V n){return cl(.36f+.34f*hsh(m->perto(Hc(x))*7.7f+2)+.16f*n.y);};}
static void tomF(Pt&p,function<float(V)>s,float f=.30f){p.tom=[=](V x,V n){return cl(.42f+f*(cris(s(Hc(x)),1.2f)-.45f)+.14f*n.y);};}
// fios que caem do risco: ao longo dele a coordenada anda com z; atrás do redemoinho, com o ângulo
static float sR(V u,float x0,float zc=-.035f){float x=fabsf(u.x-x0*ss(.02f,.16f,u.y)),z=u.z-zc,w=1.7f*sinf(u.y*7.f+u.x*6.f)+.9f*sinf(u.y*15.f-u.x*9.f);if(z>0)return 37.7f-z*98.f+w;return 37.7f+atan2f(-z,x+1e-4f)*24.f+w;}
// pele que aparece entre os fios curtos: 0 na beirada, 1 por dentro; y0 a y1 é o degradê dos lados
static void fade(Pt&p,float yc=.150f,float nuca=-.128f,float y0=-9,float y1=-8,float m=.88f){p.mat="curto";p.tom=[=](V x,V n){V u=Hc(x);float d=u.y-linha(u,yc,nuca);if(fabsf(u.x)>.15f)d=min(d,len(V(0,(u.y+.006f)*.95f,(u.z+.010f)*1.15f))-.052f);return cl(m*ss(-.004f,.034f,d)*mix(.10f,1.f,ss(y0,y1,u.y+.03f*max(0.f,-u.z)*0)));};}
