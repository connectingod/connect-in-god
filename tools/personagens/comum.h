#pragma once
// peças comuns dos personagens feitos a partir do grupo 1: olhos, cachos, barba, tecido de cabeça e JSON
#include "roupa.h"
inline void olhosP(vector<Parte>&P,const Rosto&R,const M&H,uint32_t cil,uint32_t sob,float g,float alto=.012f,float arco=.015f){
 V a=H.o+V(-.40,-.34,-.15),b=H.o+V(.40,.34,.40);const Rosto*r=&R;const M*h=&H;
 P.push_back({"pisca","pele",a,b,.0034,[=](V p){return pisca(h->in(p),*r);},[=](V,V){V c=r->pele;return V(c.x*.93f,c.y*.82f,c.z*.76f);}});
 P.push_back({"piscac","escuro",a,b,.0026,[=](V p){return piscaC(h->in(p),*r);},[=](V,V){return hex(cil);}});
 P.push_back({"cilios","escuro",a,b,.0023,[=](V p){return cilios(h->in(p),*r);},[=](V,V){return hex(cil);}});
 P.push_back({"sobr","cabelo",a,b,.0027,[=](V p){return sobr(h->in(p),*r,g,alto,arco);},[=](V,V){return hex(sob);}});}
inline string metaJ(const Rosto&R,const M&H,const char*iris,const char*extra=""){char b[900];V a=H.out(OE(-1)),c=H.out(OE(1));snprintf(b,900,"{\"olhos\":[[%f,%f,%f],[%f,%f,%f]],\"r\":%f,\"frente\":[%f,%f,%f],\"cima\":[%f,%f,%f],\"iris\":\"%s\",\"olhar\":[%f,%f]",a.x,a.y,a.z,c.x,c.y,c.z,RO,H.z.x,H.z.y,H.z.z,H.y.x,H.y.y,H.y.z,iris,R.olharx,R.olhary);return string(b)+extra+"}";}
// cachos em espiral
struct Cachos{vector<pair<V,V>>c;vector<float>r;float vol=.0062f,k=.010f,gira=150;void poe(V p,V n,float g){c.push_back({p,nor(n)});r.push_back(g);}
 float d(V q,float d)const{for(size_t i=0;i<c.size();i++){V w=q-c[i].first;float l=len(w)-r[i];if(l>d+.03f)continue;V n=c[i].second,u=nor(cross(n,V(.21,1,.33))),v=cross(n,u);float a=atan2f(dot(w,v),dot(w,u)),ro=sqrtf(max(dot(w,w)-dot(w,n)*dot(w,n),0.f));l+=vol*sinf(a+ro*gira*(i&1?1:-1)+i)*ss(0,.012,ro);d=smin(d,l*.8f,k);}return d;}
 float tom(V q)const{float m=1e9;int j=0;for(size_t i=0;i<c.size();i++){float l=len(q-c[i].first)-r[i];if(l<m){m=l;j=i;}}return hsh(j*12.7f+3);}};
// mão com palma para cima (y = direção dos dedos), punho em o
inline M maoCima(V o,V y,V cima){M m;m.o=o;m.y=nor(y);m.z=nor(cima-m.y*dot(m.y,cima));m.x=cross(m.y,m.z);return m;}
// braço nu: ombro, cotovelo, punho, mão
inline float bracoP(V p,V o,V c,V w,const M&m,const Mao&h,float lado,float g=1){float b=smin(cap(p,o,c,.058f*g,.048f*g),cap(p,c,w,.048f*g,.034f*g),.03);return smin(b,mao(m.in(p),h,lado),.03);}
// pedra solta: caixa arredondada com relevo
inline float pedraP(V p,V c,V h,float yaw,float s){M m=rotm(c,yaw,5*sinf(s*13),6*sinf(s*17));return box(m.in(p),h,min(h.x,min(h.y,h.z))*.55f)+.010f*fbm(p*16.f+V(s*9,0,0),3);}
// manga sem emenda no cotovelo (as dobras de cada trecho se misturam)
inline float mangaS(V p,V a,V b,V c,float r0,float r1,float r2,float queda,float amp,float fase){float h1,h2;float d1=capt(p,a,b,h1),d2=capt(p,b,c,h2);float ra=mix(r0,r1,h1),rb=mix(r1,r2,h2);
 auto G=[&](V t,float u,V q){V w=p-q;float an=atan2f(dot(w,cross(t,V(0,1,.01))),w.y+1e-5f);return amp*(sinf(u*34+an*1.0f+fase)*.55f+sinf(u*21-an*2+fase*2)*.45f)*ss(0,.2,u)*(1-.35f*ss(.7,1,u));};
 float g=mix(G(nor(b-a),h1*.5f,a+(b-a)*h1),G(nor(c-b),.5f+h2*.5f,b+(c-b)*h2),ss(-.05f,.05f,d1-d2));float d=smin(d1-ra,d2-rb,.05);
 if(queda>0){V b2=b+V(0,-queda*.45f,0),c2=c+V(0,-queda,0);d=smin(d,cap(p,b2,c2,r1*.8f,r2*.62f),.09);}
 return (d-g)*.85f;}
// corte da boca da manga: vale só perto do antebraço (t = ponto do corte entre cotovelo e punho), para não cortar o braço dobrado
inline float corteM(V p,V o,V c,V w,float t){float h;float d1=capt(p,o,c,h),d2=capt(p,c,w,h);return min(dot(p-mix(c,w,t),nor(w-c)),d1-d2+.035f);}
// barrado da manga: distância até a boca, só onde o corte é o plano reto (fora dele devolve -1, para a faixa não virar mancha perto do cotovelo)
inline float bandaM(V p,V o,V c,V w,float t){float h;float d1=capt(p,o,c,h),d2=capt(p,c,w,h),a=dot(p-mix(c,w,t),nor(w-c));return a<d1-d2+.035f&&d1-d2>.022f?a:-1.f;}
// triângulo com espessura (pano esticado)
inline float tri(V p,V a,V b,V c,float e){V ba=b-a,pa=p-a,cb=c-b,pb=p-b,ac=a-c,pc=p-c,n=cross(ba,ac);auto sg=[](float x){return x<0?-1.f:1.f;};auto d2=[](V v){return dot(v,v);};
 float s=sg(dot(cross(ba,n),pa))+sg(dot(cross(cb,n),pb))+sg(dot(cross(ac,n),pc));float r=s<2?min(min(d2(ba*cl(dot(ba,pa)/d2(ba))-pa),d2(cb*cl(dot(cb,pb)/d2(cb))-pb)),d2(ac*cl(dot(ac,pc)/d2(ac))-pc)):dot(n,pa)*dot(n,pa)/d2(n);return sqrtf(max(r,0.f))-e;}
