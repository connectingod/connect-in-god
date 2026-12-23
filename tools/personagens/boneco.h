#pragma once
// boneco com juntas: braços (ombro e cotovelo), pernas (quadril) e cabeça são peças separadas, que a página gira.
// Nomes: "jsd*"/"jse*" braço direito/esquerdo, "jad*"/"jae*" antebraço, "jpd*"/"jpe*" perna; as peças da cabeça vão na lista "cn" do JSON
#include "comum.h"
struct Br{V o,c,w;M m;Mao h;float l;};
inline V palmaB(const Br&b){return b.m.out(V(0,.066f,.014f)*b.h.esc);}
inline float peleS(V p,const Br&b,float g=1){return cap(p,b.o,b.c,.0580f*g,.0480f*g);}
inline float peleA(V p,const Br&b,float g=1){return smin(cap(p,b.c,b.w,.0482f*g,.0340f*g),mao(b.m.in(p),b.h,b.l),.028f);}
// manga curta: do ombro até t do braço, aberta na ponta
inline float mangaO(V p,const Br&b,float t,float r0,float r1,float amp,float fase){V n=nor(b.c-b.o),e=mix(b.o,b.c,t);float ca=dot(p-e,n);float d=mangaS(p,b.o,mix(b.o,b.c,t*.5f),e+n*.05f,r0,(r0+r1)*.5f,r1,0,amp,fase);d=smax(d,ca,.010f);return smax(d,-max(cap(p,mix(b.o,b.c,t*.5f),e+n*.09f,r1-.016f,r1-.014f),-ca-.075f),.005f);}
// braço inteiro da manga comprida (termina em bola no cotovelo) e antebraço até t, aberto na ponta
inline float mangaC(V p,const Br&b,float r0,float r1,float amp,float fase){return mangaS(p,b.o,mix(b.o,b.c,.5f),b.c,r0,(r0+r1)*.5f,r1,0,amp,fase);}
inline float mangaA(V p,const Br&b,float t,float r1,float r2,float queda,float amp,float fase){V n=nor(b.w-b.c),e=mix(b.c,b.w,t);float ca=dot(p-e,n);auto mg=[&](V p){return mangaS(p,b.c,mix(b.c,b.w,t*.5f),e+n*.03f,r1,(r1+r2)*.5f,r2,queda,amp,fase);};float d=smax(mg(p),ca,.010f);return smax(d,-max(mg(p)+.014f,-ca-.08f),.005f);}
inline float cortA(V p,const Br&b,float t){return dot(p-mix(b.c,b.w,t),nor(b.w-b.c));}
inline float cortO(V p,const Br&b,float t){return dot(p-mix(b.o,b.c,t),nor(b.c-b.o));}
// JSON do esqueleto: pontos de giro, palma e para onde a palma olha
inline string rigJ(const Br&D,const Br&E,const char*mais=""){char b[900];V a=palmaB(D),c=palmaB(E);snprintf(b,900,",\"rig\":{\"sd\":[%f,%f,%f],\"ad\":[%f,%f,%f],\"md\":[%f,%f,%f],\"nd\":[%f,%f,%f],\"se\":[%f,%f,%f],\"ae\":[%f,%f,%f],\"me\":[%f,%f,%f],\"ne\":[%f,%f,%f]%s}",D.o.x,D.o.y,D.o.z,D.c.x,D.c.y,D.c.z,a.x,a.y,a.z,D.m.z.x,D.m.z.y,D.m.z.z,E.o.x,E.o.y,E.o.z,E.c.x,E.c.y,E.c.z,c.x,c.y,c.z,E.m.z.x,E.m.z.y,E.m.z.z,mais);return b;}
