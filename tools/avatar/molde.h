#pragma once
// moldes de roupa: tronco solto, mangas, golas, tiras. "o" é a folga em volta do corpo
#include "av.h"
// ---------- voltas do molde (a estampa se repete num divisor destas medidas)
const float VT=.96f, VM=.32f, VP=.48f, VS=1.44f;        // tronco, manga, perna, saia
extern Perfil RB;                                       // perfil de roupa solta: cai reto do peito
void moldes();
inline float gau(float x,float s){x/=s;return expf(-x*x);}
// triângulo com espessura
inline float tri(V p,V a,V b,V c,float e){V ba=b-a,pa=p-a,cb=c-b,pb=p-b,ac=a-c,pc=p-c,n=cross(ba,ac);auto sg=[](float x){return x<0?-1.f:1.f;};auto d2=[](V v){return dot(v,v);};
 float s=sg(dot(cross(ba,n),pa))+sg(dot(cross(cb,n),pb))+sg(dot(cross(ac,n),pc));float r=s<2?min(min(d2(ba*cl(dot(ba,pa)/d2(ba))-pa),d2(cb*cl(dot(cb,pb)/d2(cb))-pb)),d2(ac*cl(dot(ac,pc)/d2(ac))-pc)):dot(n,pa)*dot(n,pa)/max(d2(n),1e-14f);return sqrtf(max(r,0.f))-e;}
// tira de pano entre duas linhas de pontos
struct Tira{vector<V>a,b;float e=.004f;vector<V>c;vector<float>r;void fim(){c.clear();r.clear();for(size_t i=0;i+1<a.size();i++){V m=(a[i]+b[i]+a[i+1]+b[i+1])*.25f;c.push_back(m);r.push_back(max(max(len(a[i]-m),len(b[i]-m)),max(len(a[i+1]-m),len(b[i+1]-m))));}}
 float d(V p)const{float m=1e9;for(size_t i=0;i+1<a.size();i++){if(len(p-c[i])-r[i]>m+e)continue;m=min(m,tri(p,a[i],b[i],a[i+1],0));m=min(m,tri(p,b[i],b[i+1],a[i+1],0));}return m-e;}};
// linha de pontos com raio
struct Fio{vector<V>p;vector<float>r;bool fecha=false;float d(V q)const{float m=1e9;size_t n=p.size();for(size_t i=0;i+(fecha?0:1)<n;i++){size_t j=(i+1)%n;m=min(m,cap(q,p[i],p[j],r.size()>1?r[i]:r[0],r.size()>1?r[j]:r[0]));}return m;}
 float d0(V q,int*k=0)const{float m=1e9;size_t n=p.size();for(size_t i=0;i+(fecha?0:1)<n;i++){float h;float x=capt(q,p[i],p[(i+1)%n],h);if(x<m){m=x;if(k)*k=i;}}return m;}};
inline Fio fio(vector<V>k,float r,int n=24,bool fecha=false){Fio f;f.fecha=fecha;int m=k.size()-(fecha?0:1);auto K_=[&](int i){int z=k.size();return fecha?k[((i%z)+z)%z]:k[max(0,min(i,z-1))];};for(int i=0;i<(fecha?n:n+1);i++){float t=(float)i/n*m;int s=min((int)t,m-1);t-=s;V a=K_(s-1),b=K_(s),d=K_(s+1),e=K_(s+2);f.p.push_back(.5f*((2*b)+(d-a)*t+(2*a-5*b+4*d-e)*(t*t)+(3*b-a-3*d+e)*(t*t*t)));}f.r={r};return f;}
// dobras do tronco: caimento do peito para a barra, tensão na axila e sobra na cintura
inline float dobT(V p,float th){float y=p.y;float a=.0062f*ss(1.04f,.76f,y)*(cris(th*5+1.9f*sinf(y*7+1)+.7f,1.3f)-.45f)+.0042f*ss(1.0f,.80f,y)*(cris(th*8-y*9+2.1f*sinf(th*2+y*5),1.5f)-.42f);
 float ax=fabsf(p.x);float k=expf(-(powf((ax-.120f)/.045f,2)+powf((y-1.045f)/.055f,2)));a+=.0040f*k*sinf((ax*.72f+y)*118.f+(p.x>0?.8f:0));
 float c=ss(.35f,.95f,fabsf(sinf(th)))*expf(-powf((y-.905f)/.060f,2));a+=.0052f*c*(cris(y*88+th*2.2f+(p.x>0?1.4f:0),1.4f)-.40f);return a;}
struct Blu{float o=.022f,barra=.715f,solta=.004f,dob=1;           // folga, altura da barra, quanto abre embaixo, força das dobras
 float yF=1.146f,yB=0,gx=0,yS=1.24f,vd=0,vi=1.7f;               // decote: altura na frente e atrás, meia largura no ombro (0 = padrão); vd bico, vi inclinação do bico
 float justo=0,bojo=0;                                             // quanto segue o corpo; sobra acima da barra de ribana
 float abre=0,abreB=0;function<float(float)> fr;                   // frente aberta: meia largura no alto e embaixo, ou a função da altura
 bool cava=false;float cx=.030f,cy=1.120f,cr=.062f,ch=.100f;       // cava sem manga
 Fio L;};                                                         // linha do decote sobre o pano
inline float yDec(const Blu&b,float a,float x){float c=cosf(a);float y=b.yS-(b.yS-(c>0?b.yF:b.yB))*powf(fabsf(c),c>0?.95f:1.1f);if(b.vd>0&&cosf(a)>-.1f)y=smin(y,b.vd+fabsf(x)*b.vi,.016f);return y;}
inline float angN(V p){return atan2f(p.x,p.z+.012f);}
inline float soltoT(V p,float o,const Blu&b,float dob=1){float th=RB.ang(p);float s=o+b.solta*ss(.95f,.72f,p.y)+dob*b.dob*dobT(p,th);if(b.bojo>0)s+=b.bojo*gau(p.y-b.barra-.034f,.030f)-(b.o-.012f)*.55f*ss(b.barra+.016f,b.barra-.004f,p.y);float d=RB.d(p,s,1.32f);if(b.justo>0)d=mix(d,TR.d(p,s,1.32f),b.justo*ss(.68f,.80f,p.y));return d;}
inline float ombroT(V p,float o,float d,const Blu&b){V q=esp(p);d=smin(d,sph(q,B.S+V(FE?-.004f:.002f,-.006f,0),(FE?.0490f:.0590f)+o),.055f);d=smin(d,cap(q,V(.018f,1.225f,-.020f),V(B.S.x-.030f,1.170f,-.012f),(FE?.040f:.050f)+o,(FE?.030f:.038f)+o),.045f);
 if(FE)d=smin(d,ell(q,V(.052f,1.028f,.066f),V(.058f+o,.058f+o,.050f+o)),.060f);else d=smin(d,ell(q,V(.066f,1.060f,.070f),V(.076f+o,.052f+o,.046f+o)),.055f);return d;}
inline float blusaC(V p,float o,const Blu&b,float dob=1){return ombroT(p,o,soltoT(p,o,b,dob),b);}
// acha a superfície: de dentro para fora na direção (sen a, cos a) e altura y
inline V noPano(const Blu&b,float o,float a,float y,float dob=0){float lo=.0f,hi=.34f;V c(0,y,-.012f),u(sinf(a),0,cosf(a));for(int i=0;i<18;i++){float m=(lo+hi)/2;(blusaC(c+u*m,o,b,dob)<0?lo:hi)=m;}return c+u*lo;}
inline V naFrente(const Blu&b,float o,float x,float y,float dob=0,bool tras=false){float lo=.0f,hi=.34f;for(int i=0;i<18;i++){float m=(lo+hi)/2;(blusaC(V(x,y,tras?-m:m),o,b,dob)<0?lo:hi)=m;}return V(x,y,tras?-lo:lo);}
inline void golaL(Blu&b,int n=72){if(b.gx<=0)b.gx=FE?.083f:.098f;{float lo=1.05f,hi=1.36f;for(int i=0;i<18;i++){float m=(lo+hi)/2;(blusaC(V(b.gx,m,-.012f),b.o,b,0)<0?lo:hi)=m;}b.yS=lo;if(b.yB<=0)b.yB=lo-.009f;}b.L=Fio();b.L.fecha=true;b.L.r={0};for(int i=0;i<n;i++){float a=2*PI*i/n;V p=noPano(b,b.o,a,yDec(b,a,0));for(int k=0;k<3;k++)p=noPano(b,b.o,a,yDec(b,a,p.x));b.L.p.push_back(p);}}
inline float decote(V p,const Blu&b){return (yDec(b,angN(p),p.x)-p.y)*.75f;}       // negativo onde não há pano
// ---------- manga: t vai de 0 (ombro) a 1 (cotovelo) e 2 (punho)
struct Man{float fim=.60f,r0=.0f,r1=.0f,r2=.0f,dob=1,queda=.006f,bojo=0;};
inline float dobM(V p,V q,float t,float an,const Man&m){float s=p.x>0?0:1.7f;float a=.0052f*expf(-powf((t-1.0f)/.17f,2))*(cris(t*46+an*1.0f+s,1.3f)-.42f)*(1.15f-.55f*cosf(an));a+=.0034f*ss(.12f,.45f,t)*(cris(an*3+t*4.5f+s,1.4f)-.42f);if(m.fim>1.5f)a+=.0040f*ss(1.45f,1.85f,t)*(cris(t*36+an+s,1.2f)-.45f);a+=.0032f*expf(-powf((t-.18f)/.14f,2))*sinf(t*34+an*1.5f+s);return a*m.dob;}
inline float angM(V q,bool ante){V u=ante?B.f:B.u,c=ante?B.E:B.S;V w=q-c;w=w-u*dot(w,u);V ex=nor(cross(u,V(0,0,1)));V ez=cross(ex,u);return atan2f(dot(w,ex),dot(w,ez));}
inline float mangaC(V p,float o,const Man&m,float dob=1){V q=esp(p);float h1,h2;float d1=capt(q+V(0,m.queda*.5f,0),B.S,B.E,h1),d2=capt(q+V(0,m.queda,0),B.E,B.W,h2);float ra=mix(m.r0,m.r1,h1)+o,rb=mix(m.r1,m.r2,h2)+o;float t=parB(q);if(m.bojo>0){float x=m.fim-t;float g=m.bojo*gau(x-.13f,.13f)-m.bojo*.55f*gau(x,.05f);if(t<1)ra+=g;else rb+=g;}float d=m.fim<=1?d1-ra:smin(d1-ra,d2-rb,.03f);float an=m.fim<=1||t<1?angM(q,false):angM(q,true);return d-dob*dobM(p,q,t,an,m);}
inline float cortM(V p,float fim){V q=esp(p);if(fim<=1){return dot(q-mix(B.S,B.E,fim),B.u);}float d1,d2,h;d1=capt(q,B.S,B.E,h);d2=capt(q,B.E,B.W,h);return min(dot(q-mix(B.E,B.W,fim-1),B.f),d1-d2+.030f);}
// faixa em volta do braço entre t0 e t1 (punho, barra da manga): raio r0 a r1
inline float anelM(V p,float t0,float t1,float r0,float r1,float e){V q=esp(p);V a=t0<=1?mix(B.S,B.E,t0):mix(B.E,B.W,t0-1),b=t1<=1?mix(B.S,B.E,t1):mix(B.E,B.W,t1-1);V u=nor(b-a);float L=len(b-a),x=dot(q-a,u),r=len(q-a-u*x);float R=mix(r0,r1,cl(x/L));return smax(fabsf(r-R)-e,max(-x,x-L),min(.004f,e*.8f));}
inline float boca(float fora,float dentro,float corte,float fundo,float r=.004f){float d=smax(fora,corte,r);return smax(d,-max(dentro,-corte-fundo),r*.8f);}
inline float vao(const Blu&b,float y){if(b.fr)return b.fr(y);return mix(b.abreB,b.abre,ss(b.barra,1.12f,y));}
inline float cavaD(V q,const Blu&b){float c=ell(q,V(B.S.x+b.cx,b.cy,-.002f),V(b.cr,b.ch,.140f));return smin(c,max((B.S.x+b.cx-b.cr)-q.x,b.cy-q.y),.02f);}
// de que lado da costura do ombro: positivo na manga
inline float ladoM(V p,const Blu&b,const Man&m){V q=esp(p);float pl=dot(q-V(B.S.x+(FE?.006f:.008f),1.150f,0),V(.930f,-.367f,0));float cv=blusaC(p,b.o,b,0)-mangaC(p,b.o,m,0);return smin(pl,cv+.010f,.010f);}
// qual: 0 inteira, 1 só o tronco, 2 só as mangas (as duas metades se encontram na costura)
inline float blusa(V p,const Blu&b,const Man*m,float esp_=.009f,float extra=0,int qual=0){float corte_=-9;float t=blusaC(p,b.o+extra,b);float den=blusaC(p,b.o+extra-esp_,b);float d=boca(t,den,b.barra-p.y,.050f,.006f);
 if(b.cava){V q=esp(p);d=smax(d,-cavaD(q,b),.006f);}
 if(m){float mg=mangaC(p,b.o+extra,*m);float s=boca(mg,mangaC(p,b.o+extra-esp_,*m),cortM(p,m->fim),.046f,.005f);float cv=(d<.02f||s<.02f)?ladoM(p,b,*m):1;if(qual)corte_=(qual==1?cv:-cv)*.8f;d=smin(d,s,.026f);d+=.0018f*gau(cv,.0045f);}
 d=smax(d,-decote(p,b),.005f);if((b.abre>0||b.fr)&&p.z>0){float v=vao(b,p.y);d=smax(d,-max(den,fabsf(p.x)-v-.060f),.005f);d=smax(d,(v-fabsf(p.x))*.9f,.007f);}if(qual)d=smax(d,corte_,.0025f);return d;}
inline int cartaB(V p,const Blu&b,const Man*m){if(!m)return 0;return ladoM(p,b,*m)>0?(p.x<0?1:2):0;}
inline UV uvB(V p,int k,const Blu&b,const Man*m){if(k==0){float a=RB.ang(p);return {a*VT/(2*PI),p.y-b.barra+.055f*ss(1.09f,1.19f,p.y)};}V q=esp(p);float t=parB(q);float a=(t<1||m->fim<=1)?angM(q,false):angM(q,true);float L1=len(B.E-B.S),L2=len(B.W-B.E);float x=t<1?t*L1:L1+(t-1)*L2,f=m->fim<1?m->fim*L1:L1+(m->fim-1)*L2;return {a*VM/(2*PI)*(k==1?-1:1),f-x};}
inline Pt pano(string n,string mat,V lo,V hi,float h,F f,const Blu*b,const Man*m){Pt p=parte(n,mat,lo,hi,h,f);p.carta=[=](V x){return cartaB(x,*b,m);};p.uv=[=](V x,int k){return uvB(x,k,*b,m);};p.volta=VT;p.voltaM=VM;if(m)p.lado=[=](V x){return ladoM(x,*b,*m);};return p;}
// coordenada simples: volta em torno do tronco (escala e) e altura
inline void uvT(Pt&p,float volta=VT){p.uv=[=](V x,int){return UV{RB.ang(x)*volta/(2*PI),x.y-.7f};};p.volta=volta;}
inline void uvM(Pt&p,float fim){p.carta=[](V x){return x.x<0?1:2;};p.uv=[=](V x,int k){V q=esp(x);float t=parB(q);float a=angM(q,t>=1);return UV{a*VM/(2*PI)*(k==1?-1:1),(fim-t)*.2f};};p.volta=VM;}
static const V TLO(-.50f,.60f,-.26f),THI(.50f,1.32f,.28f);
// gola: faixa de largura constante centrada na linha do decote
inline float golaF(V p,const Blu&b,float larg,float esp_,float sobe=.0015f,float cx=0){float s=blusaC(p,b.o+sobe,b,0);if(s>.05f)return s;float d=b.L.d0(p);return smax(fabsf(s)-esp_,d-larg*.5f,.004f)*.9f;}
// botão no pano
inline float botao(V p,V c,float r,float e=.0045f){V w=p-c;w.z-=0;float a=ell(w,V(0,0,0),V(r,r,e));float f=1e9;for(int k=0;k<4;k++)f=min(f,len(V(w.x-(k&1?.25f:-.25f)*r,w.y-(k&2?.25f:-.25f)*r,0))-r*.12f);return smax(a,-max(f,-w.z+.0005f),.001f);}

// barra de ribana em volta do quadril, entre y0 e y1
inline float cintaT(V p,const Blu&b,float o,float y0,float y1,float e){float s=RB.d(p,o,1.32f);if(b.justo>0)s=mix(s,TR.d(p,o,1.32f),b.justo*ss(.68f,.80f,p.y));float d=smax(fabsf(s)-e,max(y0-p.y,p.y-y1),.004f);if(b.fr||b.abre>0)if(p.z>0)d=smax(d,(vao(b,p.y)-fabsf(p.x))*.9f,.004f);return d;}
// relevo num pedaço da frente do tronco: polígono arredondado em (x,y)
inline float remendo(V p,const Blu&b,float sobe,float e,float cx,float cy,float hx,float hy,float r,float dob=1){if(p.z<0)return .1f;float s=blusaC(p,b.o+sobe,b,dob);float q=box(V(p.x-cx,p.y-cy,0),V(hx,hy,.01f),r);return smax(fabsf(s)-e,q,.002f);}
struct Colar{Tira pe,aba;float a0;};
// gola de camisa: pé que envolve o pescoço e aba dobrada, em tiras; a0 é onde começa na frente, ponta o bico
inline Colar colar(const Blu&b,float a0,float alt,float larg,V ponta,float sobe,float e,float solta=.006f){Colar c;c.a0=a0;const int N=44;for(int i=0;i<=N;i++){float s=(float)i/N*2-1,a=PI+s*(PI-a0);V A=noPano(b,b.o,a,yDec(b,a,0));A=noPano(b,b.o,a,yDec(b,a,A.x));V er(sinf(a),0,cosf(a));float f=ss(.55f,1.f,fabsf(s));V T_=A+V(0,alt*(1-.25f*f),0)+er*(.004f);
   V C;{V q=A;float an=0;for(int k=0;k<60&&an<larg;k++){V n=noPano(b,b.o+sobe,a,q.y-.0022f);an+=len(n-q);q=n;}C=q;}
   if(f>0){V D=naFrente(b,b.o+sobe+.002f,(sinf(a)>0?1:-1)*ponta.x,ponta.y);float g=powf(f,2.2f);C=mix(C,D,g);V m=naFrente(b,b.o+sobe+.002f,C.x,C.y);if(g>.02f&&C.z>0)C=mix(C,m,ss(.02f,.3f,g));}
   c.pe.a.push_back(A-V(0,.006f,0));c.pe.b.push_back(T_);c.aba.a.push_back(T_);c.aba.b.push_back(C);}
 c.pe.e=e;c.aba.e=e;c.pe.fim();c.aba.fim();return c;}
inline float colarD(V p,const Colar&c){return smin(c.pe.d(p),c.aba.d(p),.006f);}
static const V GLO(-.24,.90,-.24),GHI(.24,1.34,.26);
inline void uvG(Pt&g){g.uv=[](V p,int){return UV{angN(p)*.624f/(2*PI),p.y};};g.volta=.624f;}
inline void uvB0(Pt&c,const Blu*b){c.uv=[=](V p,int){return UV{RB.ang(p)*VT/(2*PI),p.y-b->barra};};c.volta=VT;}
