#pragma once
#include "gente.h"
typedef vector<pair<float,float>> K;
struct Saia{K rx,rz,ox,oz;float y0,y1;function<float(float,float)>dob;float fino=.82;
 float d(V p,float fora=0)const{float ty=cl(p.y,y0-.02f,y1+.02f);float a=pf(ty,rx)+fora,b=pf(ty,rz)+fora;float x=p.x-(ox.size()?pf(ty,ox):0),z=p.z-(oz.size()?pf(ty,oz):0);float th=atan2f(x/a,z/b);float r=sqrtf(x*x/(a*a)+z*z/(b*b));float g=dob?dob(th,ty):0;float m=min(a,b);float s=(r-1)*mix(m,sqrtf((x*x+z*z)/max(r*r,1e-5f)),.8f)-g;return smax(s*fino,max(y0-p.y,p.y-y1),.018f);}
 float ang(V p)const{float a=pf(p.y,rx),b=pf(p.y,rz);return atan2f((p.x-(ox.size()?pf(p.y,ox):0))/a,(p.z-(oz.size()?pf(p.y,oz):0))/b);}};
// dobra: vales estreitos e cristas largas
inline float prega(float th,int n,float fase,float larg=.55){float s=.5f+.5f*cosf(n*th+fase);return powf(s,larg)-.62f;}
// manga: do ombro ao punho, com queda
inline float manga(V p,V a,V b,V c,float r0,float r1,float r2,float queda,float amp,float fase){float h1,h2;float d1=capt(p,a,b,h1),d2=capt(p,b,c,h2);float ra=mix(r0,r1,h1),rb=mix(r1,r2,h2);V t=d1<d2?nor(b-a):nor(c-b);float u=d1<d2?h1*.5f:.5f+h2*.5f;V q=d1<d2?a+(b-a)*h1:b+(c-b)*h2;V w=p-q;float an=atan2f(dot(w,cross(t,V(0,1,.01))),w.y+1e-5f);
 float g=amp*(sinf(u*34+an*1.0f+fase)*.55f+sinf(u*21-an*2+fase*2)*.45f)*ss(0,.2,u)*(1-.35f*ss(.7,1,u));float d=smin(d1-ra,d2-rb,.05);
 if(queda>0){V b2=b+V(0,-queda*.45f,0),c2=c+V(0,-queda,0);d=smin(d,cap(p,b2,c2,r1*.8f,r2*.62f),.09);}
 return (d-g)*.85f;}
