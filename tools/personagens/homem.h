#pragma once
// peças de homem prontas para os personagens do Quem sou eu? (desde o grupo 1: Isaque, Ismael, Jacó e Esaú)
// cabelo e barba em mechas, pernas com juntas, chão em disco, pedras, capim e sandálias. Cada personagem escolhe as medidas e as cores
#include "boneco.h"
#include <array>
// ponto do crânio: g em graus (0 frente, 90 esquerda do boneco, 180 atrás), altura y, afastamento o
inline V craP(float g,float y,float o){g*=(float)M_PI/180;float yy=cl((y-.035f)/.232f,-1,1);float ra=y<.035f?1:sqrtf(1-yy*yy);return V(sinf(g)*(.222f*ra+o),y,-.02f+cosf(g)*(.232f*ra+o));}
// lados e nuca: fl, fundo das mechas ao lado do rosto; fn, na nuca; onda, r grossura, vol quanto abre embaixo
inline void nucaH(Mechas&m,float fl,float fn,float onda,float r,float vol,int cam=3,float ini=72){for(int c=0;c<cam;c++)for(int i=0;i<21;i++){float g=-180+360.f*(i+.5f*(c&1))/21;float ag=fabsf(g);if(ag<ini)continue;float o=.006f+.008f*c+.006f*hsh(i*3.3f+c*17);float fim=mix(fl,fn,ss(ini+4,128,ag))+.030f*hsh(i*5.1f+c*3);
  m.c.push_back(curva({craP(g*.72f,.250f,.004f),craP(g*.95f,.196f,o),craP(g+3*sinf(i*3.f),mix(fim,.196f,.5f),o+.009f+vol*.4f),craP(g+5*sinf(i*2.f),fim,o+.006f+vol)},r*.75f,r,r*.24f,20,onda,8.f+3*hsh(i*2.2f+c),i*1.9f+c*2));}}
// topo jogado para trás (como o de Estêvão); alto levanta a frente
inline void topoH(Mechas&m,float onda,float r,float alto=0,float lado=.012f){for(int c=0;c<2;c++)for(int i=0;i<15;i++){float u=(i+.5f*c)/7.f-1;if(fabsf(u)>1.02f)continue;float au=fabsf(u);V r0(.126f*u+lado,.196f-.055f*au*au*au+.014f*c,.150f-.066f*au*au);V r1=r0+V(.020f*u,.052f-.018f*au+alto,.026f-.010f*au),r2(.146f*u,.272f-.045f*u*u+.012f*c+alto*.5f,.010f),r3(.168f*u,.226f-.05f*u*u,-.135f);m.c.push_back(curva({r0,r1,r2,r3},r*.55f,r,r*.40f,20,onda,7.f+2*hsh(i*2.2f+c),i*1.9f+c*2));}}
// franja que cai do alto para a testa; cai, até onde desce; lado, para onde puxa
inline void franjaH(Mechas&m,float onda,float r,float cai=.128f,float lado=.03f){for(int c=0;c<2;c++)for(int i=0;i<13;i++){float u=(i+.5f*c)/6.f-1;if(fabsf(u)>1.02f)continue;float au=fabsf(u),h=hsh(i*3.1f+c*7);V a(.070f*u,.262f,-.060f),b(.118f*u,.274f-.030f*u*u+.008f*c,.060f),d(.160f*u+lado*.5f,.214f-.040f*u*u+.008f*c,.168f-.050f*u*u),e(.172f*u+lado,cai-.030f*au*au+.030f*h+.012f*c,.212f-.072f*u*u+.006f*c);m.c.push_back(curva({a,b,d,e},r*.6f,r,r*.22f,20,onda,7.f+3*h,i*1.7f+c*2));}
 for(int c=0;c<2;c++)for(int i=0;i<15;i++){float u=(i+.5f*c)/7.f-1;if(fabsf(u)>1.02f)continue;V a(.060f*u,.266f,.010f),b(.120f*u,.274f-.040f*u*u+.010f*c,-.070f),d(.168f*u,.214f-.05f*u*u,-.160f),e(.176f*u,.140f-.05f*u*u,-.205f);m.c.push_back(curva({a,b,d,e},r*.6f,r,r*.5f,18,onda,7.f+2*hsh(i*2.2f+c),i*1.9f+c*2));}}
inline float cabH(V q,const Mechas&m,float nuca=-.17f){if(len(q-V(0,-.03f,0))>.52f)return len(q-V(0,-.03f,0))-.46f;float d=ell(q,V(0,.045,-.030),V(.227,.236,.238));d=smax(d,-(q.y-mix(nuca,.196f,ss(-.10,.18,q.z))),.03);return m.d(q,d);}
// barba em mechas: lg, altura da ponta no queixo (-.238 rala, -.34 cheia); r grossura; vol, para a frente
inline Mechas barbaH(float lg,float r,float onda,float vol=0,int cam=2,bool bigode=true){Mechas b;b.k=.0065f;for(int c=0;c<cam;c++){int N=22;for(int i=0;i<=N;i++){float u=2.f*i/N-1+(c&1?1.f/N:0);if(fabsf(u)>1)continue;float a=u*85*M_PI/180,au=fabsf(u),e=c*.010f;V r0((.193f+e*.4f)*sinf(a),-.186f+.225f*powf(au,3.0f)+(c&1?.004f:0)-.016f*(c/2),.010f+(.160f+e)*cosf(a)-.02f*au);float f=lg+(-.145f-lg)*.95f*powf(au,1.7f)+.016f*hsh(i*3.7f+c*5)+.014f*(c/2);V t((.116f+vol*.3f)*u,f,.150f-.045f*au+vol*(1-au*.6f));b.c.push_back(curva({r0,mix(r0,t,.4f)+V(.014f*u,0,(.016f+vol*.5f)*(1-.5f*au)),t},r,r*1.15f,r*.36f,14,onda,9.f+3*hsh(i*1.3f+c),i*2.1f+c));}}
 for(int i=0;i<9;i++){float u=(i-4)/4.f;V r0(.066f*u,-.168f+.008f*fabsf(u),.196f-.022f*u*u),t(.060f*u,min(-.232f,lg+.030f),.172f-.02f*u*u+vol*.8f);b.c.push_back(curva({r0,mix(r0,t,.5f)+V(0,0,.010f+vol*.3f),t},r,r*1.05f,r*.4f,12,onda,8,i*1.3f));}
 for(int s=-1;s<=1;s+=2)for(int i=0;i<6;i++){float o=i/5.f;b.c.push_back(curva({V(s*(.206f-.004f*o),.046f-.030f*o,.030f+.040f*o),V(s*(.206f-.006f*o),-.030f-.020f*o,.044f+.040f*o),V(s*(.187f-.014f*o),-.105f-.012f*o,.062f+.038f*o),V(s*(.158f-.034f*o),-.196f-.020f*o,.070f+.052f*o)},r*.75f,r,r*.55f,14,onda,8,i*1.7f));}
 if(bigode)for(int s=-1;s<=1;s+=2)for(int i=0;i<4;i++){float o=i/3.f;b.c.push_back(curva({V(s*(.007f+.004f*i),-.081f-.004f*i,.226f-.003f*i),V(s*(.044f+.006f*o),-.084f-.010f*o,.217f+.003f*o),V(s*(.082f+.010f*o),-.092f-.010f*o,.194f),V(s*(.092f+.014f*o),-.100f-.022f*o,.184f)},r*.58f,r*.74f,r*.24f,14,.003f,8,i));}
 return b;}
inline float barH(V q,const Mechas&m,float cheia=0){float l=len(q-V(0,-.18f,.09f));if(l>.44f)return l-.36f;float d=ell(q,V(0,-.196f-.030f*cheia,.100f-.012f*cheia),V(.136f+.016f*cheia,.060f+.045f*cheia,.074f+.030f*cheia));d=smax(d,q.y+.178f-.10f*cheia*powf(min(fabsf(q.x)/.180f,1.2f),2.4f),.03);d=m.d(q,d);for(int s=-1;s<=1;s+=2)d=smin(d,cap(q,V(s*.186f,-.120f,.066f),V(s*.100f,-.188f,.150f),.016f,.018f),.020f);return d;}
// perna: do quadril até o pé m (boneco com juntas: "jpdp" e "jpep")
inline float pernaH(V p,const M&m,float s,float g=1,float hx=.126f,float hy=.60f){V t=m.out(V(0,.085,-.002)),j(s*hx,hy,.0f);float a=cap(p,j,t,.078f*g,.045f*g);a=smin(a,ell(p,mix(j,t,.42f)+V(0,0,-.030),V(.058,.115,.058)*g),.03);return smin(a,pe(m.in(p)),.03);}
// chão em disco, com a beirada irregular; alto(x,z) dá o relevo de cima
inline float bordaH(V p,float R1,float f){float a=atan2f(p.z,p.x);return sqrtf(p.x*p.x+p.z*p.z)-(R1+.010f*sinf(5*a+f)+.007f*sinf(9*a+f*2.3f));}
inline float chaoH(V p,float R1,float f,float fundo,float topo){float r=bordaH(p,R1,f);float d=smax(max(r,-p.y-fundo),p.y-topo,.030f);if(p.y<topo-.045f)d+=.015f*fabsf(fbm(p*V(8,13,8),3));return d;}
struct Cap{vector<Chain>c;float d(V p)const{float d=1e9;for(auto&k:c){float b=k.bb(p);if(b<d)d=min(d,max(b,0.f)>.03f?b:k.d(p));}return d;}};
// punho fechado em volta de uma haste (lança, vara, arco): o punho, dir para onde vão os dedos, eixo a haste, l lado (1 direita, -1 esquerda). O centro da haste é m.out(V(0,.086,.0345)) com Mao {1.2,1.36,.98,.92,.03,1.10}
inline M punhoH(V o,V dir,V eixo,float l){M m;m.o=o;m.y=nor(dir-eixo*dot(dir,eixo));m.x=eixo*l;m.z=cross(m.x,m.y);return m;}
// distância de o até a superfície de f na direção d, vindo de fora (t1): para assentar pedras, botões e placas na roupa
inline float raioH(const F&f,V o,V d,float t1=.6f){float t=t1;for(int i=0;i<4000&&t>0;i++){float q=f(o+d*t);if(q<.0005f)return t;t-=max(q*.5f,.0006f);}return 0;}
// olhos fechados de quem sorri ("risoc"): aparecem quando o visor põe feliz = true. Entra na lista "cn"
inline void risoP(vector<Parte>&P,const Rosto&R,const M&H,uint32_t cor){const M*h=&H;P.push_back({"risoc","escuro",H.o+V(-.40,-.34,-.15),H.o+V(.40,.34,.40),.0026,[=](V p){V q=h->in(p);float d=1e9;for(int s=-1;s<=1;s+=2){V e=q-OE(s);e.x*=s;float r=RO+.0075f;auto L=[&](float t){float x=t*r*.90f,y=.006f-7.5f*x*x;return V(x,y,sqrtf(max(r*r-x*x-y*y,0.f)));};V a=L(-.92);for(int i=1;i<=8;i++){V b=L(-.92+1.84*i/8);d=min(d,cap(e,a,b,.0046f,.0046f));a=b;}}return d;},[=](V,V){return hex(cor);}});}
// coroa: aro em volta da cabeça; a é o ângulo e r a distância até ele
inline void anelH(V q,float&a,float&r){a=atan2f(q.x/.252f,q.z/.262f);r=(sqrtf(q.x*q.x/(.252f*.252f)+q.z*q.z/(.262f*.262f))-1)*.257f;}
