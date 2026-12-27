/* Controle do Connect Play: desenho original, traçado em C (caminhos de luz sobre formas matemáticas).
   Uso: ./controle largura altura amostras icone.gray saida.rgba  (icone.gray = icon.png em cinza, 256x256) */
#include <math.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <pthread.h>
typedef struct{float x,y,z;}V;
#define F static inline float
#define VV static inline V
VV v(float x,float y,float z){V r={x,y,z};return r;}
VV add(V a,V b){return v(a.x+b.x,a.y+b.y,a.z+b.z);} VV sub(V a,V b){return v(a.x-b.x,a.y-b.y,a.z-b.z);} VV mul(V a,float k){return v(a.x*k,a.y*k,a.z*k);}
F dot(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;} F len(V a){return sqrtf(dot(a,a));} VV nor(V a){return mul(a,1/len(a));} VV cross(V a,V b){return v(a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x);}
F cl(float x,float a,float b){return x<a?a:x>b?b:x;} F mx(float a,float b){return a>b?a:b;} F mn(float a,float b){return a<b?a:b;}
F smin(float a,float b,float k){float h=mx(k-fabsf(a-b),0)/k;return mn(a,b)-h*h*k*.25f;} F smax(float a,float b,float k){return -smin(-a,-b,k);}
F elip(V p,V r){V a=v(p.x/r.x,p.y/r.y,p.z/r.z),b=v(a.x/r.x,a.y/r.y,a.z/r.z);float k=len(a),q=len(b);return q<1e-6f?-r.z:k*(k-1)/q;}
F caixa(V p,float x,float y,float z,float r){V q=v(fabsf(p.x)-x+r,fabsf(p.y)-y+r,fabsf(p.z)-z+r);V m=v(mx(q.x,0),mx(q.y,0),mx(q.z,0));return len(m)+mn(mx(q.x,mx(q.y,q.z)),0)-r;}
F cone(V p,V a,V b,float r1,float r2){V pa=sub(p,a),ba=sub(b,a);float h=cl(dot(pa,ba)/dot(ba,ba),0,1);return len(sub(pa,mul(ba,h)))-(r1+(r2-r1)*h);}
F cil(V p,float r,float h,float c){float d=sqrtf(p.x*p.x+p.y*p.y)-r+c,e=fabsf(p.z)-h+c;float a=mx(d,0),b=mx(e,0);return sqrtf(a*a+b*b)+mn(mx(d,e),0)-c;}
F toro(V p,float R,float r){float q=sqrtf(p.x*p.x+p.y*p.y)-R;return sqrtf(q*q+p.z*p.z)-r;}
enum{BR,PR,AN,BT,CZ,DI,PI_,CO,B1,B2,B3,B4};
/* versão colorida: um canal por vez (CANAL=0, 1 ou 2, com o icone.gray daquele canal). Sem CANAL, o preto e branco de sempre */
static int CN=-1;
static const float COR[12][3]={[BR]={.80f,.765f,.75f},[PR]={.075f,.020f,.045f},[PI_]={.050f,.016f,.034f},[BT]={.86f,.115f,.045f},[CZ]={.93f,.50f,.022f},[DI]={.03f,.03f,.03f},[CO]={.045f,.014f,.030f},
  [B1]={.86f,.115f,.045f},[B2]={.09f,.26f,.86f},[B3]={.93f,.50f,.022f},[B4]={.03f,.50f,.27f}};
/* corpo sem os furos */
F corpo(V p){V q=v(fabsf(p.x),p.y,p.z);
  float d=caixa(v(q.x,q.y-.1f,q.z+.02f),1.0f,.47f,.25f,.23f);
  d=smin(d,elip(sub(q,v(.86f,.14f,0)),v(.52f,.5f,.3f)),.22f);
  d=smin(d,cone(q,v(1.0f,.0f,-.02f),v(1.24f,-.80f,-.14f),.36f,.25f),.3f);
  d=smax(d,q.z-.245f-.05f*mx(0,1-((q.x-.86f)*(q.x-.86f)+(q.y-.14f)*(q.y-.14f))*4),.08f);
  /* recorte de baixo, entre os cabos */
  d=smax(d,-(elip(sub(q,v(0,-.90f,0)),v(.70f,.42f,1.6f))),.16f);
  return d;}
static float mapa(V p,int*m){
  float b=elip(p,v(1.75f,1.3f,.62f));if(b>.35f){if(m)*m=BR;return b*.7f;}
  V q=v(fabsf(p.x),p.y,p.z);float d=corpo(p);int k;
  /* rebaixos */
  V s=v(q.x-.45f,p.y+.29f,p.z);float c=p.x<0?-1:1;V w=v(q.x-.88f,p.y-.17f,p.z);
  d=smax(d,-cil(v(s.x,s.y,s.z-.26f),.238f,.14f,.02f),.03f);
  d=smax(d,-(len(v(w.x,w.y,(w.z-.80f)))-.625f),.02f);
  /* faixa que separa a parte de borracha, e a emenda das duas metades */
  float fx=-(p.y+.36f)*.92f-.4f*(q.x-1.0f),li=mx(0,1-fabsf(fx)/.012f);d+=.012f*li*li;
  float em=mx(0,1-fabsf(p.z+.06f)/.011f);d+=.012f*em*em;
  k=fx>0?PR:BR;if(k==PR&&fabsf(d)<.02f){float u=sinf(p.x*95+p.y*42),t=sinf(p.y*95-p.x*42);d+=.0016f*(u*t);}
  if(w.x*w.x+w.y*w.y<.318f*.318f&&p.z>.1f)k=CO;
  {float e=toro(v(w.x,w.y,w.z-.262f),.322f,.014f);if(e<d){d=e;k=AN;}}
  /* disco com o CG */
  {float e=cil(v(p.x,p.y-.2f,p.z-.262f),.165f,.03f,.012f);if(e<d){d=e;k=DI;}e=toro(v(p.x,p.y-.2f,p.z-.27f),.182f,.017f);if(e<d){d=e;k=AN;}}
  /* botões pequenos */
  {V t=v(q.x-.335f,p.y-.33f,p.z-.262f);float a=t.x*.9f+t.y*.43f,g=-t.x*.43f+t.y*.9f;float e=caixa(v(a,g,t.z),.075f,.026f,.03f,.024f);if(e<d){d=e;k=BT;}}
  /* manches */
  {float e=toro(v(s.x,s.y,s.z-.262f),.247f,.02f);if(e<d){d=e;k=AN;}
   V h=v(s.x+.018f*c,s.y-.02f,s.z);e=cil(v(h.x,h.y,h.z-.26f),.085f,.16f,.02f);if(e<d){d=e;k=PI_;}
   float r=sqrtf(h.x*h.x+h.y*h.y);e=cil(v(h.x,h.y,h.z-.445f),.182f,.045f,.032f);e=smax(e,-(len(v(h.x,h.y,h.z-.95f))-.482f),.02f);if(fabsf(e)<.03f&&r>.15f)e+=.004f*(.5f+.5f*cosf(atan2f(h.y,h.x)*44));if(e<d){d=e;k=PI_;}}
  if(c<0){/* a cruz do app no lugar do direcional */
   V t=v(p.x+.88f,p.y-.17f,p.z-.262f);float a=caixa(v(t.x,t.y+.045f,t.z),.066f,.262f,.085f,.034f),g=caixa(v(t.x,t.y-.058f,t.z),.184f,.066f,.085f,.034f);float e=smin(a,g,.02f);if(e<d){d=e;k=CZ;}
  }else{float R=.178f;for(int i=0;i<4;i++){float ox=i==0?R:i==1?-R:0,oy=i==2?R:i==3?-R:0;V t=v(w.x-ox,w.y-oy,w.z-.272f);float e=cil(t,.093f,.062f,.03f);e=smax(e,len(v(t.x,t.y,t.z+.28f))-.352f,.02f);if(e<d){d=e;k=B1+i;}e=toro(v(t.x,t.y,t.z+.02f),.104f,.011f);if(e<d){d=e;k=AN;}}}
  /* gatilhos de cima */
  {V t=v(q.x-.86f,p.y-.585f,p.z+.05f);float a=t.x*.95f-t.y*.3f,g=t.x*.3f+t.y*.95f;float e=caixa(v(a,g,t.z),.3f,.085f,.115f,.07f);if(e<d){d=e;k=BT;}
   e=caixa(v(a+.02f,g+.02f,t.z+.25f),.24f,.12f,.13f,.09f);if(e<d){d=e;k=PI_;}}
  if(m)*m=k;return d*.8f;}
static unsigned char IC[256*256];
static V CA,CX,CY,CZ_;static int W,H,N;static float*OUT;
typedef struct{unsigned s;}R;static inline float rn(R*r){r->s^=r->s<<13;r->s^=r->s>>17;r->s^=r->s<<5;return (r->s&0xffffff)/16777216.f;}
F sv(float a,float b,float x){x=cl((x-a)/(b-a),0,1);return x*x*(3-2*x);}
/* estúdio: caixas de luz em volta (direções do mundo) */
F painel(V d,V c,V u,float a,float b,float bo){V n=nor(c),r=nor(cross(u,n)),t=cross(n,r);float k=dot(d,n);if(k<=0)return 0;float x=dot(d,r)/k,y=dot(d,t)/k;return sv(a+bo,a-bo,fabsf(x))*sv(b+bo,b-bo,fabsf(y));}
static float ceu(V d){float l=.035f+.05f*sv(-.2f,1,d.y);V up=v(0,1,0);
  l+=4.6f*painel(d,v(-.85f,1.0f,.55f),up,.55f,.42f,.08f);          /* luz principal, alto à esquerda */
  l+=11.f*painel(d,v(1.25f,.1f,-.5f),up,.26f,1.3f,.05f);         /* contorno, atrás à direita */
  l+=10.f*painel(d,v(-1.2f,-.1f,-.6f),up,.22f,1.2f,.05f);
  l+=6.f*painel(d,v(.1f,-1.2f,-.45f),v(0,0,1),1.1f,.16f,.05f);      /* contorno de baixo */           /* contorno, atrás à esquerda */
  l+=1.5f*painel(d,v(.65f,-.2f,1.f),up,.12f,.9f,.05f);             /* fio de luz na frente */
  return l;}
static V giro(V p){return p;}
static V normal(V p){float e=.0012f;V a=v(1,-1,-1),b=v(-1,-1,1),c=v(-1,1,-1),d=v(1,1,1);return nor(add(add(mul(a,mapa(add(p,mul(a,e)),0)),mul(b,mapa(add(p,mul(b,e)),0))),add(mul(c,mapa(add(p,mul(c,e)),0)),mul(d,mapa(add(p,mul(d,e)),0)))));}
static int marcha(V o,V d,float mxt,float*T,int*m){float t=0;for(int i=0;i<150;i++){float h=mapa(add(o,mul(d,t)),m);if(h<.0006f){*T=t;return 1;}t+=h;if(t>mxt)return 0;}*T=t;return mapa(add(o,mul(d,t)),m)<.004f;}
static V MM[3];/* objeto -> mundo */
static V mundo(V d){return v(dot(MM[0],d),dot(MM[1],d),dot(MM[2],d));}
static V lobo(V n,R*r,float ru){V a=fabsf(n.x)>.7f?v(0,1,0):v(1,0,0),t=nor(cross(a,n)),b=cross(n,t);float f=6.2831853f*rn(r),u=rn(r);if(ru<0){float s=sqrtf(u);return nor(add(add(mul(t,s*cosf(f)),mul(b,s*sinf(f))),mul(n,sqrtf(1-u))));}
  float al=ru*ru,c=sqrtf((1-u)/(1+(al*al-1)*u)),s=sqrtf(1-c*c);return nor(add(add(mul(t,s*cosf(f)),mul(b,s*sinf(f))),mul(n,c)));}
static float traca(V o,V d,R*r,float*al){float L=0,k=1;*al=1;
  for(int b=0;b<5;b++){float t;int m;if(!marcha(o,d,b?4:9,&t,&m)){if(!b){*al=0;return 0;}return L+k*ceu(mundo(d));}
    V p=add(o,mul(d,t)),n=normal(p);if(dot(n,d)>0)n=mul(n,-1);
    int mc=m;if(m>=B1)m=CZ;
    float cor=.60f,ru=.27f,f0=.05f,em=0;
    if(m==PR){cor=.035f;ru=.62f;f0=.04f;}else if(m==PI_){cor=.028f;ru=.5f;f0=.045f;}else if(m==AN){cor=.0f;ru=.16f;f0=.75f;}else if(m==BT){cor=.022f;ru=.14f;f0=.06f;}else if(m==CO){cor=.02f;ru=.2f;f0=.05f;}else if(m==CZ){cor=.84f;ru=.18f;f0=.06f;em=.06f;}
    else if(m==DI){cor=.03f;ru=.22f;f0=.05f;if(n.z>.7f){float x=(p.x/.165f*.5f*1.02f+.5f)*255,y=(.5f-(p.y-.2f)/.165f*.5f*1.02f)*255;int X=(int)cl(x,0,254),Y=(int)cl(y,0,254);float fx=x-X,fy=y-Y;float g=((IC[Y*256+X]*(1-fx)+IC[Y*256+X+1]*fx)*(1-fy)+(IC[(Y+1)*256+X]*(1-fx)+IC[(Y+1)*256+X+1]*fx)*fy)/255.f;if(CN>=0){g=powf(g,2.2f);cor=.02f+.85f*g;em=.42f*g;}else{cor=.03f+.8f*g;em=.55f*g;}}}
    if(CN>=0&&m!=AN&&m!=DI){cor=COR[mc][CN];if(m==CZ)em=.10f*cor;}
    L+=k*em;V hv=lobo(n,r,ru);float c=mx(0,-dot(d,hv)),fr=f0+(1-f0)*powf(1-c,5);
    float pp=cl(fr,.08f,.95f);if(m==AN)pp=1;
    if(rn(r)<pp){d=sub(d,mul(hv,2*dot(d,hv)));if(dot(d,n)<=0)return L;k*=fr/pp;}else{d=lobo(n,r,-1);k*=cor*(1-fr)/(1-pp);}
    o=add(p,mul(n,.003f));if(b>1){float q=cl(k*1.6f,.05f,1);if(rn(r)>q)return L;k/=q;}}
  return L;}
static int LIN=0;static pthread_mutex_t MU=PTHREAD_MUTEX_INITIALIZER;
static void*trab(void*_){for(;;){pthread_mutex_lock(&MU);int y=LIN++;pthread_mutex_unlock(&MU);if(y>=H)return 0;
  for(int x=0;x<W;x++){R r={(unsigned)(y*W+x)*2654435761u^0x9e3779b9u};if(!r.s)r.s=1;for(int i=0;i<4;i++)rn(&r);float s=0,s2=0,a=0;int n=0;
    for(;n<N;n++){if(n==16&&a==0)break;float u=(x+rn(&r)-.5f*W)/H*2,w=-(y+rn(&r)-.5f*H)/H*2,al;V d=nor(add(add(mul(CX,u*.222f),mul(CY,w*.222f)),CZ_));float l=traca(CA,d,&r,&al);l=mn(l,14);s+=l;a+=al;}
    OUT[2*(y*W+x)]=s/n;OUT[2*(y*W+x)+1]=a/n;}}}
int main(int c,char**g){if(getenv("CANAL"))CN=atoi(getenv("CANAL"));W=atoi(g[1]);H=atoi(g[2]);N=atoi(g[3]);FILE*f=fopen(g[4],"rb");if(!f||fread(IC,1,65536,f)!=65536)return 1;fclose(f);
  float ax=(c>6?atof(g[6]):-27)*.0174533f,ay=(c>7?atof(g[7]):18)*.0174533f,az=(c>8?atof(g[8]):16)*.0174533f,cy=c>9?atof(g[9]):-.22f;
  /* objeto -> mundo = Rz * Rx * Ry */
  float A=cosf(ay),B=sinf(ay),C=cosf(ax),D=sinf(ax),E=cosf(az),G=sinf(az);
  V r0=v(A,0,B),r1=v(D*B,C,-D*A),r2=v(-C*B,D,C*A);
  MM[0]=sub(mul(r0,E),mul(r1,G));MM[1]=add(mul(r0,G),mul(r1,E));MM[2]=r2;
  #define INV(q) v(MM[0].x*(q).x+MM[1].x*(q).y+MM[2].x*(q).z,MM[0].y*(q).x+MM[1].y*(q).y+MM[2].y*(q).z,MM[0].z*(q).x+MM[1].z*(q).y+MM[2].z*(q).z)
  V cam=v(0,cy,5.4f),X=v(1,0,0),Y=v(0,1,0),Z=v(0,0,-1);CA=INV(cam);CX=INV(X);CY=INV(Y);CZ_=INV(Z);(void)giro;
  OUT=malloc(sizeof(float)*2*W*H);pthread_t t[2];for(int i=0;i<2;i++)pthread_create(t+i,0,trab,0);for(int i=0;i<2;i++)pthread_join(t[i],0);
  f=fopen(g[5],"wb");fwrite(OUT,sizeof(float),2*W*H,f);fclose(f);return 0;}
