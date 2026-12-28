#pragma once
// Avatar do Connect Play: corpo, medidas, dobras de tecido e coordenadas de estampa. Unidade: 1 = altura do boneco / 1,78; +z frente, +x lado esquerdo da pessoa, chão em y = 0
#include "gente.h"
#include <map>
typedef vector<pair<float,float>> K;
extern int SX;                       // 0 homem, 1 mulher
extern bool FE;                      // SX==1
const float PI=3.14159265f;
// mão com a palma virada para "cima" (y = direção dos dedos), punho em o
inline M maoCima(V o,V y,V cima){M m;m.o=o;m.y=nor(y);m.z=nor(cima-m.y*dot(m.y,cima));m.x=cross(m.y,m.z);return m;}
// ---------- esqueleto em repouso (lado +x; o outro é espelhado)
struct Esq{V S,E,W,Q,J,T;V u,f;M mao;V HC;};
extern Esq B;
void medidas(int sx);
inline V esp(V p){return V(fabsf(p.x),p.y,p.z);}
// ---------- tronco por perfil
struct Perfil{K rx,rz,cz;float n=2.25f;
 float d(V p,float fora=0,float topo=9,float base=-9)const{float y=cl(p.y,rx[0].first,rx.back().first);float a=pf(y,rx)+fora,b=pf(y,rz)+fora,z=p.z-pf(y,cz);float X=fabsf(p.x)/a,Z=fabsf(z)/b;float r=powf(powf(X,n)+powf(Z,n)+1e-9f,1/n);float R=sqrtf((p.x*p.x+z*z)/max(r*r,1e-6f));float s=(r-1)*mix(min(a,b),R,.8f);return smax(s*.84f,max(base-p.y,p.y-topo),.02f);}
 float ang(V p)const{float y=cl(p.y,rx[0].first,rx.back().first);return atan2f(p.x/pf(y,rx),(p.z-pf(y,cz))/pf(y,rz));}};
extern Perfil TR;                    // tronco nu
float tronco(V p);                   // tronco com ombros e pescoço
float bracoN(V p,float g=0);         // braço inteiro sem a mão (espelhado)
float pernaN(V p,float g=0);         // perna sem o pé (espelhada)
float peA(V u);
float peN(V p);                      // pé inteiro, espelhado
float corpoN(V p);                   // tudo, sem cabeça
float cabN(V p,bool orelha=true);    // cabeça no mundo
// ---------- parâmetros ao longo do braço e da perna
inline float parB(V q,float*rad=0){float h1,h2;float d1=capt(q,B.S,B.E,h1),d2=capt(q,B.E,B.W,h2);if(d1<d2){if(rad)*rad=d1;float L=len(B.E-B.S);return min(dot(q-B.S,B.u)/L,1.f);}if(rad)*rad=d2;return 1+max(dot(q-B.E,B.f)/len(B.W-B.E),0.f);}
inline float distB(V q){float h;return min(capt(q,B.S,B.E,h),capt(q,B.E,B.W,h));}
// ---------- ruído de dobra
inline float cris(float s,float g=1.6f){return powf(.5f+.5f*sinf(s),g);}      // crista: vale largo, alto arredondado
// ---------- peças
struct UV{float u,v;};
struct Pt{string nome;string mat;V lo,hi;float h;F f;
 function<int(V)> carta;              // em que pedaço do molde o ponto cai
 function<UV(V,int)> uv;              // coordenada do tecido, em unidades do corpo
 function<float(V,V)> tom;            // claro e escuro próprios (0 a 1; .5 neutro)
 float erro=1;                        // quanto a forma pode simplificar
 function<float(V)> lado;               // de que lado da costura do ombro: positivo na manga (o motor usa para o tronco não seguir o braço)
 bool ocl=true;                       // faz sombra nas outras partes da peça
 float volta=0,voltaM=0;};                     // comprimento da volta da coordenada u, para a emenda
typedef vector<Pt> Peca;
inline Pt parte(string n,string m,V lo,V hi,float h,F f){Pt p;p.nome=n;p.mat=m;p.lo=lo;p.hi=hi;p.h=h;p.f=f;return p;}
