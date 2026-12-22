// a figura da estátua de Daniel 3, imaginada: veste reta com franjas, mãos juntas, barba em cachos e gorro cônico. Peça única, sem juntas
#include "corpo.h"
float barbaCachos(V q,float fim);
vector<Parte> idolo(string&meta){vector<Parte>P;static Corpo B;B.f=1.1f;B.KH=.74f;B.H=rotm(V(0,1.640f,.020f),0,0,0);Rosto&R=B.R;R.velho=.0;R.palp=.18;R.sorri=.25;R.maxi=1.12;R.pele=hex(0xffffff);
 static Saia T;T.rx={{.0,.240},{.40,.226},{.80,.214},{1.05,.226},{1.24,.236},{1.33,.186},{1.42,.100}};T.rz={{.0,.216},{.40,.198},{.80,.176},{1.05,.178},{1.24,.168},{1.33,.136},{1.42,.096}};T.y0=.02;T.y1=1.42;
 static F corpo=[](V p){float th=T.ang(p);float dg=0;for(float y:{.06f,.27f,.48f,.69f})dg=max(dg,.016f*ss(y+.20f,y+.02f,p.y)*(p.y>y-.004f)*(p.y<y+.21f));float d=T.d(p)-dg-.0045f*sinf(th*44)*ss(.002f,.01f,dg)*ss(.90f,.80f,p.y);
   // cinto e colar
   d=smin(d,max(fabsf(T.d(p,.004f)-.012f)-.012f,fabsf(p.y-.945f)-.040f),.004f);{float g=len(V(p.x,(p.y-1.44f)*1.05f,p.z-.03f));d=smin(d,max(fabsf(g-.185f)-.024f,T.d(p)-.014f),.006f);}
   // braços dobrados e mãos juntas
   for(int l=-1;l<=1;l+=2){V q=esp(p,l);V S(.205f,1.285f,0),E(.268f,1.050f,.030f),M(.045f,1.085f,.212f);float a=smin(cap(q,S,E,.074f,.062f),cap(q,E,M,.060f,.040f),.03f);a=smin(a,ell(q,V(.030f,1.090f,.222f),V(.056f,.034f,.036f)),.02f);d=smin(d,a,.018f);for(int i=0;i<4;i++)d=smax(d,-cap(q,V(.0f,1.070f+.014f*i,.262f),V(.052f,1.066f+.014f*i,.250f),.0032f,.0026f),.004f);d=min(d,max(cap(q,mix(E,M,.62f),mix(E,M,.80f),.056f,.050f),fabsf(dot(q-mix(E,M,.72f),nor(M-E)))-.022f));}
   // pés
   for(int l=-1;l<=1;l+=2){V q=esp(p,l);d=smin(d,smax(ell(q,V(.085f,.030f,.185f),V(.052f,.040f,.090f)),-p.y,.006f),.01f);}
   return d*.9f;};
 static M W=rotm(V(0,.090f,-.020f),0,-4,0);
 static F cab=[](V p){V q=B.hd(p);float l=len(q-V(0,.1f,0));if(l>.75f)return (l-.62f)*B.KH;float d=cabeca(q,R);for(int s=-1;s<=1;s+=2)d=min(d,sph(q,OE(s),RO));d=smin(d,sobr(q,R,.0150,.000,.012),.006f);d=smin(d,barbaCachos(q,-.46f)*.8f,.006f);
   {float an=atan2f(q.x,q.z+.026f),c=cosf(an);float h=ell(q,V(0,.045,-.030),V(.234,.238,.246));float lm=c>0?mix(-.05f,.150f,ss(.1f,.7f,c)):mix(-.05f,-.30f,ss(0,.4f,-c));h=smax(h,lm-q.y,.015f);float m=ell(q,V(0,-.200f,-.135f),V(.212f,.125f,.110f));float u=an*7.f,v=q.y*24.f;int j=(int)floorf(v);float fu=u+(j&1?.5f:0);fu=fu-floorf(fu)-.5f;float fv=v-floorf(v)-.5f;m-=.013f*ss(.55f,.1f,sqrtf(fu*fu+fv*fv));m=smax(m,q.z+.035f,.02f);d=smin(d,smin(h,m,.04f),.006f);}
   V u=W.in(q);float r=sqrtf(u.x*u.x+u.z*u.z*.955f);float t=cl(u.y/.42f);float g=(r-mix(.256f,.120f,powf(t,1.5f)))*.9f;g=smax(g,max(-u.y,u.y-.42f),.05f);for(float y:{.02f,.075f})g=min(g,sqrtf(powf(r-.255f+.05f*y,2)+powf(u.y-y,2))-.016f);d=min(d,g);return d*B.KH*.8f;};
 camadaDe["idolo"]=0;P.push_back({"idolo","ouro",V(-.36,-.01,-.30),V(.36,2.12,.34),.0052,[](V p){return p.y<1.30f?corpo(p):p.y>1.50f?min(cab(p),corpo(p)):smin(corpo(p),cab(p),.010f);},[](V p,V n){return hex(0xe9b54c)*(1+.06f*fbm(p*9.f));}});
 meta="{}";return P;}
