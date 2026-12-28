// núcleo de escultura: formas por distância, malha por "surface nets"
#pragma once
#include <cmath>
#include <vector>
#include <functional>
#include <string>
#include <algorithm>
#include <cstdio>
#include <cstdint>
#include <cstring>
#include <omp.h>
using namespace std;
struct V{float x,y,z;V(float a=0,float b=0,float c=0):x(a),y(b),z(c){}};
inline V operator+(V a,V b){return V(a.x+b.x,a.y+b.y,a.z+b.z);}inline V operator-(V a,V b){return V(a.x-b.x,a.y-b.y,a.z-b.z);}
inline V operator*(V a,float s){return V(a.x*s,a.y*s,a.z*s);}inline V operator*(float s,V a){return a*s;}inline V operator*(V a,V b){return V(a.x*b.x,a.y*b.y,a.z*b.z);}
inline float dot(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;}inline float len(V a){return sqrtf(dot(a,a));}inline V nor(V a){float l=len(a);return l>1e-9f?a*(1/l):V(0,1,0);}
inline V cross(V a,V b){return V(a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x);}
inline float cl(float x,float a=0,float b=1){return x<a?a:x>b?b:x;}inline float mix(float a,float b,float t){return a+(b-a)*t;}inline V mix(V a,V b,float t){return a+(b-a)*t;}
inline float ss(float a,float b,float x){float t=cl((x-a)/(b-a));return t*t*(3-2*t);}
inline float smin(float a,float b,float k){float h=max(k-fabsf(a-b),0.f)/k;return min(a,b)-h*h*k*.25f;}
inline float smax(float a,float b,float k){return -smin(-a,-b,k);}
inline float sph(V p,V c,float r){return len(p-c)-r;}
inline float ell(V p,V c,V r){p=p-c;float k0=len(V(p.x/r.x,p.y/r.y,p.z/r.z)),k1=len(V(p.x/(r.x*r.x),p.y/(r.y*r.y),p.z/(r.z*r.z)));return k1<1e-6f?-min(r.x,min(r.y,r.z)):k0*(k0-1)/k1;}
inline float cap(V p,V a,V b,float ra,float rb){V pa=p-a,ba=b-a;float h=cl(dot(pa,ba)/max(dot(ba,ba),1e-9f));return len(pa-ba*h)-mix(ra,rb,h);}
inline float capt(V p,V a,V b,float&h){V pa=p-a,ba=b-a;h=cl(dot(pa,ba)/max(dot(ba,ba),1e-9f));return len(pa-ba*h);}
inline float box(V p,V h,float r){V q(fabsf(p.x)-h.x+r,fabsf(p.y)-h.y+r,fabsf(p.z)-h.z+r);return len(V(max(q.x,0.f),max(q.y,0.f),max(q.z,0.f)))+min(max(q.x,max(q.y,q.z)),0.f)-r;}
inline float cyl(V p,float r,float h,float rd){float dx=sqrtf(p.x*p.x+p.z*p.z)-r+rd,dy=fabsf(p.y)-h+rd;return min(max(dx,dy),0.f)+sqrtf(max(dx,0.f)*max(dx,0.f)+max(dy,0.f)*max(dy,0.f))-rd;}
inline float tor(V p,float R,float r){float q=sqrtf(p.x*p.x+p.z*p.z)-R;return sqrtf(q*q+p.y*p.y)-r;}
inline float hsh(float n){float s=sinf(n)*43758.5453f;return s-floorf(s);}
inline float hs3(int x,int y,int z){uint32_t h=x*374761393u+y*668265263u+z*2147483647u;h=(h^(h>>13))*1274126177u;return ((h^(h>>16))&0xffffff)/16777215.f;}
inline float nz(V p){int x=floorf(p.x),y=floorf(p.y),z=floorf(p.z);float fx=p.x-x,fy=p.y-y,fz=p.z-z;fx=fx*fx*(3-2*fx);fy=fy*fy*(3-2*fy);fz=fz*fz*(3-2*fz);
 auto l=[&](int i,int j,int k){return hs3(x+i,y+j,z+k);};
 return mix(mix(mix(l(0,0,0),l(1,0,0),fx),mix(l(0,1,0),l(1,1,0),fx),fy),mix(mix(l(0,0,1),l(1,0,1),fx),mix(l(0,1,1),l(1,1,1),fx),fy),fz)*2-1;}
inline float fbm(V p,int o=4){float s=0,a=.5;for(int i=0;i<o;i++){s+=a*nz(p);p=p*2.03f+V(7.1,3.3,1.7);a*=.5;}return s;}
// referencial: origem o, eixos x y z (ortonormais); in() leva do mundo para o local
struct M{V o,x,y,z;M():o(0,0,0),x(1,0,0),y(0,1,0),z(0,0,1){}V in(V p)const{p=p-o;return V(dot(p,x),dot(p,y),dot(p,z));}V out(V p)const{return o+x*p.x+y*p.y+z*p.z;}V dir(V p)const{return x*p.x+y*p.y+z*p.z;}};
inline M rotm(V o,float yaw,float pit,float rol){float a=yaw*M_PI/180,b=pit*M_PI/180,c=rol*M_PI/180;M m;m.o=o;auto R=[&](V p){float X=p.x*cosf(c)-p.y*sinf(c),Y=p.x*sinf(c)+p.y*cosf(c);p.x=X;p.y=Y;Y=p.y*cosf(b)-p.z*sinf(b);float Z=p.y*sinf(b)+p.z*cosf(b);p.y=Y;p.z=Z;X=p.x*cosf(a)+p.z*sinf(a);Z=-p.x*sinf(a)+p.z*cosf(a);return V(X,p.y,Z);};m.x=R(V(1,0,0));m.y=R(V(0,1,0));m.z=R(V(0,0,1));return m;}
inline M frame(V o,V y,V zh){M m;m.o=o;m.y=nor(y);m.x=nor(cross(m.y,zh));m.z=cross(m.x,m.y);return m;}
struct Chain{vector<V>p;vector<float>r;V lo,hi;void fim(){lo=V(1e9,1e9,1e9);hi=V(-1e9,-1e9,-1e9);for(size_t i=0;i<p.size();i++){float q=r[i];lo=V(min(lo.x,p[i].x-q),min(lo.y,p[i].y-q),min(lo.z,p[i].z-q));hi=V(max(hi.x,p[i].x+q),max(hi.y,p[i].y+q),max(hi.z,p[i].z+q));}}
 float bb(V q)const{V d(max(max(lo.x-q.x,q.x-hi.x),0.f),max(max(lo.y-q.y,q.y-hi.y),0.f),max(max(lo.z-q.z,q.z-hi.z),0.f));return len(d);}
 float d(V q)const{float m=1e9;for(size_t i=0;i+1<p.size();i++)m=min(m,cap(q,p[i],p[i+1],r[i],r[i+1]));return m;}};
inline Chain curva(vector<V>k,float r0,float r1,float r2,int n=10,float onda=0,float freq=0,float fase=0){Chain c;int m=k.size()-1;for(int i=0;i<=n;i++){float t=(float)i/n*m;int s=min((int)t,m-1);t-=s;V a=k[max(s-1,0)],b=k[s],d=k[s+1],e=k[min(s+2,m)];V q=.5f*((2*b)+(d-a)*t+(2*a-5*b+4*d-e)*(t*t)+(3*b-a-3*d+e)*(t*t*t));float u=(float)i/n;
  if(onda>0){V tg=nor(d-b),l=nor(cross(tg,V(.3,.1,1)));V l2=cross(tg,l);q=q+l*(onda*sinf(freq*u+fase)*ss(0,.25,u))+l2*(onda*.6f*cosf(freq*u*.9f+fase*1.7f)*ss(0,.25,u));}
  c.p.push_back(q);c.r.push_back(u<.5?mix(r0,r1,u*2):mix(r1,r2,u*2-1));}c.fim();return c;}
struct Mechas{vector<Chain>c;float k=.01;float tom(V p)const{float m=1e9;int j=0;for(size_t i=0;i<c.size();i++){if(c[i].bb(p)>m)continue;float d=c[i].d(p);if(d<m){m=d;j=i;}}return hsh(j*12.7f+3);}float d(V p,float m=1e9)const{for(auto&h:c){if(h.bb(p)>m+k)continue;m=smin(m,h.d(p),k);}return m;}};
inline float pf(float y,const vector<pair<float,float>>&k){if(y<=k[0].first)return k[0].second;for(size_t i=0;i+1<k.size();i++)if(y<k[i+1].first){float t=(y-k[i].first)/(k[i+1].first-k[i].first);float m0=i?(k[i+1].second-k[i-1].second)/(k[i+1].first-k[i-1].first):(k[i+1].second-k[i].second)/(k[i+1].first-k[i].first),m1=i+2<k.size()?(k[i+2].second-k[i].second)/(k[i+2].first-k[i].first):(k[i+1].second-k[i].second)/(k[i+1].first-k[i].first);float h=k[i+1].first-k[i].first;
  return (2*t*t*t-3*t*t+1)*k[i].second+(t*t*t-2*t*t+t)*h*m0+(-2*t*t*t+3*t*t)*k[i+1].second+(t*t*t-t*t)*h*m1;}return k.back().second;}
inline V hex(uint32_t h){auto f=[](float c){c/=255;return c<=.04045f?c/12.92f:powf((c+.055f)/1.055f,2.4f);};return V(f(h>>16&255),f(h>>8&255),f(h&255));}
typedef function<float(V)>F;typedef function<V(V,V)>C;
struct Parte{string nome,mat;V lo,hi;float h;F f;C c;};
inline V grad(const F&f,V p,float e){return nor(V(f(V(p.x+e,p.y,p.z))-f(V(p.x-e,p.y,p.z)),f(V(p.x,p.y+e,p.z))-f(V(p.x,p.y-e,p.z)),f(V(p.x,p.y,p.z+e))-f(V(p.x,p.y,p.z-e))));}
struct Malha{vector<V>p,n,c;vector<uint32_t>t;};
inline Malha malha(const Parte&P){Malha m;float h=P.h;int nx=ceil((P.hi.x-P.lo.x)/h)+1,ny=ceil((P.hi.y-P.lo.y)/h)+1,nz_=ceil((P.hi.z-P.lo.z)/h)+1;size_t N=(size_t)nx*ny*nz_;vector<float>g(N);const int B=6;
 auto at=[&](int i,int j,int k)->float&{return g[(size_t)k*ny*nx+(size_t)j*nx+i];};auto pos=[&](float i,float j,float k){return V(P.lo.x+i*h,P.lo.y+j*h,P.lo.z+k*h);};
 #pragma omp parallel for schedule(dynamic) collapse(2)
 for(int bk=0;bk<nz_;bk+=B)for(int bj=0;bj<ny;bj+=B)for(int bi=0;bi<nx;bi+=B){float d=P.f(pos(bi+B*.5f,bj+B*.5f,bk+B*.5f));bool longe=fabsf(d)>B*h*1.9f;
  for(int k=bk;k<min(bk+B,nz_);k++)for(int j=bj;j<min(bj+B,ny);j++)for(int i=bi;i<min(bi+B,nx);i++)at(i,j,k)=longe?d:P.f(pos(i,j,k));}
 vector<int>id(N,-1);
 for(int k=0;k<nz_-1;k++)for(int j=0;j<ny-1;j++)for(int i=0;i<nx-1;i++){int mk=0;float v[8];for(int c=0;c<8;c++){v[c]=at(i+(c&1),j+(c>>1&1),k+(c>>2&1));if(v[c]<0)mk|=1<<c;}if(mk==0||mk==255)continue;
  V s;int n=0;for(int a=0;a<8;a++)for(int b=0;b<3;b++){int o=a|(1<<b);if(o==a)continue;if((v[a]<0)!=(v[o]<0)){float t=v[a]/(v[a]-v[o]);s=s+V((a&1)+(b==0?t:0),(a>>1&1)+(b==1?t:0),(a>>2&1)+(b==2?t:0));n++;}}
  id[(size_t)k*ny*nx+(size_t)j*nx+i]=m.p.size();s=s*(1.f/n);m.p.push_back(pos(i+s.x,j+s.y,k+s.z));}
 auto I=[&](int i,int j,int k){return id[(size_t)k*ny*nx+(size_t)j*nx+i];};auto q=[&](int a,int b,int c,int d,bool f){if(a<0||b<0||c<0||d<0)return;if(f){m.t.insert(m.t.end(),{(uint32_t)a,(uint32_t)b,(uint32_t)c,(uint32_t)a,(uint32_t)c,(uint32_t)d});}else m.t.insert(m.t.end(),{(uint32_t)a,(uint32_t)c,(uint32_t)b,(uint32_t)a,(uint32_t)d,(uint32_t)c});};
 for(int k=1;k<nz_-1;k++)for(int j=1;j<ny-1;j++)for(int i=1;i<nx-1;i++){bool s=at(i,j,k)<0;if(s!=(at(i+1,j,k)<0))q(I(i,j-1,k-1),I(i,j,k-1),I(i,j,k),I(i,j-1,k),s);if(s!=(at(i,j+1,k)<0))q(I(i-1,j,k-1),I(i-1,j,k),I(i,j,k),I(i,j,k-1),s);if(s!=(at(i,j,k+1)<0))q(I(i-1,j-1,k),I(i,j-1,k),I(i,j,k),I(i-1,j,k),s);}
 int nv=m.p.size();
 #pragma omp parallel for schedule(dynamic,256)
 for(int i=0;i<nv;i++)for(int r=0;r<3;r++){float d=P.f(m.p[i]);V n=grad(P.f,m.p[i],h*.5f);m.p[i]=m.p[i]-n*cl(d,-h*.5f,h*.5f);}
 return m;}
