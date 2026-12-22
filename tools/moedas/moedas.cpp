// Relevo das moedas da Bíblia, desenhado em código (nenhuma foto): cada face é um mapa de alturas feito de formas, traços e letras.
// Uso: ./moedas <pasta>  -> grava <moeda>-<f|v>.raw (4 mapas de N/2 x N/2: normal x, normal y, altura, desgaste). gera.sh junta tudo em 3d/moeda-<nome>.webp
// 1 = raio da moeda; y para cima; alturas na mesma unidade
#include <cstdio>
#include <cmath>
#include <vector>
#include <string>
#include <functional>
#include <algorithm>
#include <initializer_list>
using namespace std;typedef float f_;
struct P2{float x,y;P2(float a=0,float b=0):x(a),y(b){}P2 operator+(P2 o)const{return P2(x+o.x,y+o.y);}P2 operator-(P2 o)const{return P2(x-o.x,y-o.y);}P2 operator*(float k)const{return P2(x*k,y*k);}};
static float dot(P2 a,P2 b){return a.x*b.x+a.y*b.y;}static float len(P2 a){return sqrtf(dot(a,a));}static float cl(float x,float a=0,float b=1){return x<a?a:x>b?b:x;}static float ss(float a,float b,float x){float t=cl((x-a)/(b-a));return t*t*(3-2*t);}static float mix(float a,float b,float t){return a+(b-a)*t;}static P2 mix(P2 a,P2 b,float t){return a+(b-a)*t;}
static P2 dir(float g){g*=M_PI/180;return P2(cosf(g),sinf(g));}
static float hsh(int x,int y){unsigned n=x*374761393u+y*668265263u;n=(n^(n>>13))*1274126177u;return ((n^(n>>16))&0xffff)/65535.f;}
static float nz(float x,float y){int i=floorf(x),j=floorf(y);x-=i;y-=j;x=x*x*(3-2*x);y=y*y*(3-2*y);return mix(mix(hsh(i,j),hsh(i+1,j),x),mix(hsh(i,j+1),hsh(i+1,j+1),x),y)*2-1;}
static float fbm(float x,float y,int o=4){float s=0,a=.5;while(o--){s+=a*nz(x,y);x=x*2.03f+7.1f;y=y*2.03f-3.7f;a*=.5f;}return s;}
typedef vector<P2> L2;
static L2 curva(const L2&p,bool fecha=false,int m=10){L2 r;int n=p.size();if(n<3)return p;int S=fecha?n:n-1;for(int i=0;i<S;i++){auto g=[&](int k){return fecha?p[(k%n+n)%n]:p[max(0,min(n-1,k))];};P2 a=g(i-1),b=g(i),c=g(i+1),d=g(i+2);for(int k=0;k<m;k++){float t=(float)k/m,t2=t*t,t3=t2*t;r.push_back((b*2+(c-a)*t+(a*2-b*5+c*4-d)*t2+(b*3-a-c*3+d)*t3)*.5f);}}if(!fecha)r.push_back(p.back());return r;}
static void borra(vector<float>&a,int N,int r);
struct Face{int N;vector<float>h,b;vector<char>m;// m: recorte dos traços (vazio = livre)
 function<P2(P2)> T=[](P2 p){return p;};float E=1;Face(int n):N(n),h(n*n,0),b(n*n,0){}
 void base(){b=h;}// fotografa a altura atual: os próximos traços sobem a partir dela
 template<class F>void area(P2 lo,P2 hi,F f){int i0=max(0,int((lo.x*.5f+.5f)*N)-1),i1=min(N-1,int((hi.x*.5f+.5f)*N)+1),j0=max(0,int((lo.y*.5f+.5f)*N)-1),j1=min(N-1,int((hi.y*.5f+.5f)*N)+1);
  #pragma omp parallel for schedule(dynamic,8)
  for(int j=j0;j<=j1;j++)for(int i=i0;i<=i1;i++)f(P2((i+.5f)/N*2-1,(j+.5f)/N*2-1),h[j*N+i],b[j*N+i]);}
 static float cup(float t){t=cl(t);return sqrtf(1-(1-t)*(1-t));}
 L2 tr(const L2&p){L2 r;for(P2 q:p)r.push_back(T(q));return r;}
 // forma fechada, abaulada na beira (raio) até a altura alt
 void forma(const L2&pts,float alt,float raio,float mais=0,bool reta=false){L2 p=reta?tr(pts):curva(tr(pts),true);raio*=E;P2 lo(9,9),hi(-9,-9);for(P2 q:p){lo.x=min(lo.x,q.x);lo.y=min(lo.y,q.y);hi.x=max(hi.x,q.x);hi.y=max(hi.y,q.y);}
  area(lo,hi,[&](P2 q,float&H,float&B){bool d=false;float m=1e9;for(size_t i=0,j=p.size()-1;i<p.size();j=i++){P2 a=p[i],c=p[j];if((a.y>q.y)!=(c.y>q.y)&&q.x<(c.x-a.x)*(q.y-a.y)/(c.y-a.y)+a.x)d=!d;P2 e=c-a,w=q-a;float t=cl(dot(w,e)/max(dot(e,e),1e-12f));P2 r=w-e*t;m=min(m,dot(r,r));}if(d){float v=alt*cup(sqrtf(m)/raio);H=mais?max(H,B*mais+v):max(H,v);}});}
 static bool dentro(const L2&p,P2 q,float&m){bool d=false;m=1e9;for(size_t i=0,j=p.size()-1;i<p.size();j=i++){P2 a=p[i],c=p[j];if((a.y>q.y)!=(c.y>q.y)&&q.x<(c.x-a.x)*(q.y-a.y)/(c.y-a.y)+a.x)d=!d;P2 e=c-a,w=q-a;float t=cl(dot(w,e)/max(dot(e,e),1e-12f));P2 r=w-e*t;m=min(m,dot(r,r));}m=sqrtf(m);return d;}
 void recorta(const L2&pts,float folga){L2 p=curva(tr(pts),true);m.assign(N*N,0);area(P2(-1,-1),P2(1,1),[&](P2 q,float&H,float&){float d;if(dentro(p,q,d)||d<folga)m[&H-h.data()]=1;});}
 // volume grande: abaulado sem arestas no meio
 void volume(const L2&pts,float alt,float raio,float beira);
 // traço de largura variável que sobe (alt>0) ou cava (alt<0) a partir da base
 void traco(const L2&pts,vector<float>w,float alt,bool reto=false){L2 p=reto?tr(pts):curva(tr(pts));int n=p.size();vector<float>W(n);float mw=0;for(int i=0;i<n;i++){float u=(float)i/(n-1)*(w.size()-1);int k=min((int)u,(int)w.size()-2);W[i]=(w.size()<2?w[0]:mix(w[k],w[k+1],u-k))*E;mw=max(mw,W[i]);}P2 lo(9,9),hi(-9,-9);for(P2 q:p){lo.x=min(lo.x,q.x-mw);lo.y=min(lo.y,q.y-mw);hi.x=max(hi.x,q.x+mw);hi.y=max(hi.y,q.y+mw);}
  area(lo,hi,[&](P2 q,float&H,float&B){float m=0;for(int i=0;i+1<n;i++){P2 e=p[i+1]-p[i],w=q-p[i];float t=cl(dot(w,e)/max(dot(e,e),1e-12f)),r=mix(W[i],W[i+1],t);P2 d=w-e*t;float k=1-dot(d,d)/(r*r+1e-9f);m=max(m,k);}if(m>0&&(this->m.empty()||this->m[&H-h.data()])){float v=sqrtf(m);if(alt>0)H=max(H,B+alt*v);else H=min(H,B+alt*m);}});}
 // morro (ou cova) suave
 void monte(P2 c,float rx,float ry,float g,float alt){c=T(c);rx*=E;ry*=E;P2 u=dir(g),v(-u.y,u.x);float R=max(rx,ry);area(c-P2(R,R),c+P2(R,R),[&](P2 q,float&H,float&){P2 d=q-c;float a=dot(d,u)/rx,e=dot(d,v)/ry,k=1-a*a-e*e;if(k>0)H+=alt*k*k*(3-2*k);});}
 void bola(P2 c,float r,float alt){c=T(c);r*=E;area(c-P2(r,r),c+P2(r,r),[&](P2 q,float&H,float&B){P2 d=q-c;float k=1-dot(d,d)/(r*r);if(k>0)H=max(H,B+alt*sqrtf(k));});}
 // folha pontuda com nervura
 void folha(P2 o,float g,float L,float w,float alt,float mais=1){P2 u=dir(g),v(-u.y,u.x);L2 p;for(int i=0;i<=10;i++){float t=i/10.f;p.push_back(o+u*(L*t)+v*(w*powf(max(0.f,sinf(M_PI*powf(t,.85f))),.8f)));}for(int i=9;i>0;i--){float t=i/10.f;p.push_back(o+u*(L*t)-v*(w*powf(max(0.f,sinf(M_PI*powf(t,.85f))),.8f)));}forma(p,alt,w*.95f,mais,true);vector<float>g0=b;b=h;traco({o+u*(L*.08f),o+u*(L*.92f)},{w*.16f,w*.05f},-alt*.42f,true);b=g0;}
 void ruido(function<float(P2)> f){area(P2(-1,-1),P2(1,1),[&](P2 q,float&H,float&){H+=f(q);});}
};
void Face::volume(const L2&pts,float alt,float raio,float beira){L2 p=curva(tr(pts),true);raio*=E;beira*=E;vector<float>v(N*N,0),k(N*N,0),D(N*N,0);area(P2(-1,-1),P2(1,1),[&](P2 q,float&H,float&){float d;if(dentro(p,q,d)){int i=&H-h.data();v[i]=alt*cup(d/raio);k[i]=1;D[i]=d;}});for(int z=0;z<2;z++){borra(v,N,N/38);borra(k,N,N/38);for(int i=0;i<N*N;i++){if(D[i]>0){v[i]/=max(k[i],.02f);k[i]=1;}else v[i]=k[i]=0;}}for(int i=0;i<N*N;i++)if(D[i]>0)h[i]=max(h[i],v[i]*cup(D[i]/beira));}
// letras em traços. Minúsculas valem gregas: y ípsilon, l lambda, s sigma, k capa, x csi, d delta, w ômega, b beta
struct Gl{float w;vector<pair<L2,bool>>t;};
static Gl letra(char c){auto R=[](L2 p){return make_pair(p,true);};auto S=[](L2 p){return make_pair(p,false);};L2 cc={{.62,.80},{.50,.96},{.30,1},{.10,.86},{.02,.5},{.10,.14},{.30,0},{.50,.04},{.63,.20}},pp={{.06,1},{.36,1},{.54,.92},{.57,.74},{.52,.56},{.34,.48},{.06,.48}},oo={{.36,1},{.10,.86},{.01,.5},{.10,.14},{.36,0},{.62,.14},{.71,.5},{.62,.86},{.36,1}};
 switch(c){case 'T':return {.7,{R({{0,1},{.7,1}}),R({{.35,1},{.35,0}})}};case 'I':return {.14,{R({{.07,1},{.07,0}})}};case 'C':return {.64,{S(cc)}};case 'G':return {.66,{S(cc),R({{.63,.18},{.63,.45},{.42,.45}})}};case 'A':return {.72,{R({{0,0},{.36,1},{.72,0}}),R({{.14,.34},{.58,.34}})}};case 'E':return {.55,{R({{.55,1},{.05,1},{.05,0},{.55,0}}),R({{.05,.5},{.46,.5}})}};
 case 'S':return {.58,{S({{.54,.84},{.38,1},{.16,.95},{.08,.76},{.20,.58},{.42,.44},{.52,.25},{.42,.05},{.20,0},{.04,.16}})}};case 'R':return {.62,{R({{.06,0},{.06,1}}),S(pp),R({{.32,.48},{.62,0}})}};case 'P':return {.58,{R({{.06,0},{.06,1}}),S(pp)}};case 'D':return {.64,{R({{.05,0},{.05,1}}),S({{.05,1},{.32,1},{.56,.82},{.63,.5},{.56,.18},{.32,0},{.05,0}})}};case 'V':return {.72,{R({{0,1},{.36,0},{.72,1}})}};case 'F':return {.55,{R({{.55,1},{.05,1},{.05,0}}),R({{.05,.5},{.46,.5}})}};case 'O':return {.72,{S(oo)}};
 case 'N':return {.66,{R({{.05,0},{.05,1},{.61,0},{.61,1}})}};case 'M':return {.84,{R({{0,0},{.12,1},{.42,.2},{.72,1},{.84,0}})}};case 'X':return {.62,{R({{0,0},{.62,1}}),R({{0,1},{.62,0}})}};case 'y':return {.7,{R({{0,1},{.35,.5},{.7,1}}),R({{.35,.5},{.35,0}})}};case 'l':return {.72,{R({{0,0},{.36,1},{.72,0}})}};case 's':return {.62,{R({{.6,1},{.05,1},{.36,.5},{.05,0},{.62,0}})}};case 'k':return {.6,{R({{.05,0},{.05,1}}),R({{.56,1},{.05,.46},{.6,0}})}};
 case 'x':return {.62,{R({{.05,1},{.6,1}}),R({{.14,.5},{.5,.5}}),R({{.05,0},{.6,0}})}};case 'd':return {.72,{R({{0,0},{.36,1},{.72,0},{0,0}})}};case 'w':return {.72,{S({{.04,0},{.26,.02},{.07,.36},{.08,.80},{.36,1},{.64,.80},{.65,.36},{.46,.02},{.68,0}})}};case 'b':return {.6,{R({{.05,0},{.05,1}}),S({{.05,1},{.36,1},{.50,.78},{.36,.54},{.05,.54}}),S({{.05,.54},{.42,.54},{.60,.27},{.42,0},{.05,0}})}};case 'L':return {.55,{R({{.05,1},{.05,0},{.55,0}})}};}return {.34,{}};}
// texto em volta: a0 e a1 em graus a partir do alto, no sentido do relógio; fora=true: alto das letras para fora; fora=false: para dentro (lê-se ao contrário do relógio, de a0 para a1 decrescente)
static void volta(Face&F,string s,float r,float H,float a0,float a1,float w,float alt,bool fora=true){float tot=0;vector<Gl>G;for(char c:s){G.push_back(letra(c));tot+=G.back().w;}float arc=fabsf(a1-a0)*M_PI/180*r/H,vao=(arc-tot)/max(1,(int)s.size()-1),u=0,sg=a1>a0?1:-1;F.base();
 for(Gl&g:G){float m=a0*M_PI/180+sg*(u+g.w/2)*H/r;P2 ra(sinf(m),cosf(m)),tg(cosf(m),-sinf(m));P2 up=fora?ra:ra*-1,ri=tg*sg;for(auto&t:g.t){L2 p;for(P2 q:t.first)p.push_back(ra*r+up*((q.y-.5f)*H)+ri*((q.x-g.w/2)*H));F.traco(p,{w,w},alt,t.second);
   // pontas alargadas, como nas letras cunhadas
   if(t.second&&w<.02f)for(P2 q:{p.front(),p.back()})F.bola(q,w*1.28f,alt*.96f);}u+=g.w+vao;}}
static void contas(Face&F,float r,int n,float t,float alt){F.base();for(int i=0;i<n;i++){float a=i*2*M_PI/n;F.bola(P2(sinf(a)*r,cosf(a)*r),t,alt*(.85f+.3f*hsh(i,n)));}}
// rosto de perfil para a direita: o = raiz do nariz, u = distância da raiz do nariz à ponta do queixo
static void rosto(Face&F,P2 o,float u,bool jovem){auto q=[&](float x,float y){return o+P2(x,y)*u;};float k=u/.48f;
 F.monte(q(-.62,-.38),.46f*u,.40f*u,0,.022f*k);F.monte(q(-.40,-.075),.27f*u,.165f*u,8,-.044f*k);F.monte(q(-.30,.13),.36f*u,.12f*u,-6,.020f*k);F.monte(q(-.62,-.66),.30f*u,.22f*u,30,-(jovem?.008f:.016f)*k);
 // globo do olho, pálpebras, íris e sobrancelha
 F.base();F.monte(q(-.30,-.075),.17f*u,.115f*u,6,.034f*k);F.base();F.traco({q(-.53,-.125),q(-.40,-.010),q(-.27,.028),q(-.185,.004),q(-.150,-.055)},{.014f*u,.028f*u,.034f*u,.026f*u,.012f*u},.020f*k);F.traco({q(-.50,-.135),q(-.37,-.175),q(-.25,-.165),q(-.175,-.125)},{.010f*u,.020f*u,.020f*u,.010f*u},.012f*k);F.base();F.bola(q(-.215,-.068),.042f*u,.011f*k);F.base();F.traco({q(-.213,-.066),q(-.211,-.064)},{.017f*u,.017f*u},-.018f*k,true);
 F.base();F.traco({q(-.62,.055),q(-.46,.175),q(-.24,.175),q(-.055,.095)},{.018f*u,.036f*u,.034f*u,.016f*u},.013f*k);
 // nariz: dorso, asa e narina
 F.base();F.traco({q(-.075,.10),q(-.045,.0),q(.045,-.13),q(.135,-.275)},{.004f*u,.030f*u,.046f*u,.058f*u},.013f*k);F.monte(q(.030,-.375),.098f*u,.082f*u,20,.030f*k);F.base();F.traco({q(-.070,-.315),q(-.082,-.375),q(-.050,-.425)},{.006f*u,.013f*u,.008f*u},-.011f*k);F.traco({q(.055,-.430),q(.100,-.418)},{.014f*u,.020f*u},-.020f*k,true);
 // boca
 F.base();F.traco({q(-.020,-.555),q(-.11,-.578),q(-.185,-.612)},{.036f*u,.034f*u,.012f*u},.012f*k);F.traco({q(-.030,-.690),q(-.105,-.702),q(-.172,-.655)},{.046f*u,.042f*u,.014f*u},.017f*k);F.base();F.traco({q(.040,-.632),q(-.09,-.630),q(-.205,-.634)},{.014f*u,.018f*u,.018f*u},-.034f*k);if(!jovem){F.traco({q(-.17,-.42),q(-.25,-.50),q(-.29,-.60)},{.010f*u,.030f*u,.010f*u},-.0045f*k);}
 F.monte(q(-.090,-.890),.21f*u,.165f*u,0,.017f*k);F.monte(q(-.075,-.780),.12f*u,.045f*u,0,-.010f*k);}
static void orelha(Face&F,P2 c,float s,float g){P2 u=dir(g+90),v=dir(g);auto q=[&](float x,float y){return c+v*(x*s)+u*(y*s);};F.base();F.forma({q(-.40,.75),q(.10,1),q(.55,.55),q(.40,-.10),q(.12,-.85),q(-.25,-.95),q(-.36,-.4),q(-.52,.2)},.020f,s*.3f,1);F.monte(c+u*(s*.08f),.42f*s,.72f*s,g,-.030f);F.base();F.traco({q(.30,-.15),q(.52,.45),q(.10,.92),q(-.38,.72),q(-.50,.15),q(-.30,-.35)},{.10f*s,.15f*s,.15f*s,.14f*s,.12f*s,.06f*s},.020f);F.traco({q(-.02,.42),q(.18,.10),q(.02,-.30),q(-.18,-.62)},{.05f*s,.10f*s,.10f*s,.17f*s},.016f);}
// mecha em vírgula
static void mecha(Face&F,P2 o,float g,float L,float dob,float w,float alt){L2 p;P2 q=o;float a=g;p.push_back(q);for(int i=0;i<5;i++){q=q+dir(a)*(L/5);a+=dob/5*(.5f+.25f*i);p.push_back(q);}F.traco(p,{w*.75f,w,w*1.05f,w*.85f,w*.55f,w*.16f},alt);
 vector<float>s=F.b;F.b=F.h;F.traco(p,{w*.10f,w*.16f,w*.15f,w*.08f,.001f},-alt*.33f);F.b=s;}
static void coroa(Face&F,const L2&eixo,int n,float L,float w,float alt){L2 p=curva(eixo,false,20);vector<float>b0=F.h;borra(b0,F.N,F.N/60);for(float&x:b0)x+=.012f;F.b=b0;F.traco(eixo,{.016f,.012f},alt*.9f);for(int i=0;i<n;i++){float t=(i+.15f)/n;int k=min((int)(t*(p.size()-1)),(int)p.size()-2);P2 d=p[k+1]-p[k];float g=atan2f(d.y,d.x)*180/M_PI;for(int s=-1;s<=1;s+=2){F.b=F.h;F.b=b0;F.folha(p[k]+dir(g+s*90)*.006f,g+s*(25+6*hsh(i,s+3)),L*(.92f+.16f*hsh(i*3,s)),w,alt*(1+.18f*i/n));}}
 F.b=b0;P2 d=p.back()-p[p.size()-3];F.folha(p.back(),atan2f(d.y,d.x)*180/M_PI,L*.8f,w*.9f,alt*1.15f);}

static void denarioF(Face&F){F.E=.90f;F.T=[](P2 p){return P2(p.x*.90f-.030f,p.y*.90f+.012f);};
 // pescoço e busto, mais baixos que o rosto
 F.volume({{.20,-.12},{.205,-.30},{.225,-.44},{.29,-.57},{.43,-.69},{.41,-.735},{.27,-.745},{.08,-.775},{-.12,-.775},{-.27,-.715},{-.28,-.665},{-.215,-.58},{-.185,-.45},{-.19,-.30},{-.22,-.16},{0,.05}},.098f,.30f,.07f);
 F.monte({.03,-.42},.075f,.36f,28,.022f);F.monte({.02,-.68},.22f,.07f,8,.012f);F.monte({.195,-.36},.05f,.10f,8,.010f);F.monte({.17,-.58},.09f,.12f,30,-.014f);
 F.volume({{.16,.76},{.29,.70},{.385,.56},{.43,.44},{.468,.36},{.497,.285},{.503,.245},{.545,.185},{.598,.108},{.606,.070},{.580,.044},{.520,.028},{.505,.012},{.518,-.030},{.516,-.055},{.494,-.068},{.506,-.092},{.490,-.122},{.482,-.142},{.515,-.180},{.520,-.215},{.490,-.250},{.400,-.262},{.29,-.232},{.16,-.165},{.02,-.120},{-.12,-.16},{-.25,-.20},{-.36,-.10},{-.45,.04},{-.515,.22},{-.49,.42},{-.39,.57},{-.22,.69},{-.02,.765}},.160f,.42f,.10f);
 rosto(F,{.503,.245},.485f,false);
 // cabelo: atrás da coroa, franja, têmpora e nuca
 F.recorta({{.16,.76},{.29,.70},{.385,.56},{.36,.40},{.20,.20},{.02,.10},{-.02,-.05},{-.12,-.22},{-.25,-.24},{-.36,-.12},{-.45,.04},{-.515,.22},{-.49,.42},{-.39,.57},{-.22,.69},{-.02,.765}},.016f);
 F.base();{vector<float>b0=F.b;P2 c(-.265f,.36f);for(int k=4;k>=0;k--){float r=.035f+.095f*k;int n=k?5+4*k:4;for(int i=0;i<n;i++){float a=360.f*(i+.5f*(k&1))/n+20;P2 o=c+dir(a)*r;P2 e=c+dir(a+22)*(r+.12f);float lim=(e.x+.02f)*.80f-(e.y-.42f)*.62f;if(lim>.045f||(e.x>-.16f&&e.y<.18f)||e.y<-.10f)continue;for(size_t z=0;z<F.b.size();z++)F.b[z]=b0[z];mecha(F,o,a-34,.175f,100,.043f,.032f+.004f*(4-k));}}F.b=b0;}
 {float A[][6]={{.05,.40,-62,.17,70,.034},{.10,.47,-55,.19,75,.036},{.15,.54,-48,.20,80,.036},{.20,.61,-42,.20,80,.036},{.25,.665,-38,.18,70,.034},{.30,.68,-40,.14,60,.030},{.01,.33,-72,.16,60,.032},{-.02,.27,-80,.17,55,.030}};for(auto&a:A)mecha(F,{a[0],a[1]},a[2],a[3],a[4],a[5],.028f);}
 {float A[][6]={{-.40,-.02,-70,.17,60,.032},{-.33,.02,-68,.19,65,.034},{-.26,.04,-72,.21,70,.034},{-.19,.03,-78,.20,75,.032},{-.36,-.10,-62,.16,85,.028},{-.28,-.13,-66,.15,90,.028},{-.20,-.14,-74,.13,90,.026}};for(auto&a:A)mecha(F,{a[0],a[1]},a[2],a[3],a[4],a[5],.024f);}
 F.m.clear();orelha(F,{-.075,.090},.112f,-12);
 // coroa de louros, laço e fitas
 coroa(F,{{-.43,-.03},{-.33,.13},{-.21,.27},{-.08,.41},{.04,.55},{.14,.68}},8,.160f,.041f,.034f);
 F.base();F.traco({{-.46,-.05},{-.43,-.19},{-.36,-.30},{-.31,-.42},{-.235,-.505}},{.020f,.024f,.022f,.024f,.014f},.034f);F.traco({{-.47,-.05},{-.525,-.17},{-.475,-.28},{-.50,-.38},{-.455,-.46}},{.020f,.024f,.022f,.022f,.012f},.034f);F.traco({{-.45,-.04},{-.53,.02},{-.565,-.03},{-.52,-.075},{-.46,-.055}},{.014f,.016f,.018f,.016f,.012f},.034f);F.base();F.bola({-.455,-.045},.034f,.030f);
 F.E=1;F.T=[](P2 p){return p;};volta(F,"TI CAESAR DIVI",.850f,.128f,141,14,.0165f,.036f,false);volta(F,"AVG F AVGVSTVS",.850f,.128f,-12,-139,.0165f,.036f,false);contas(F,.955f,96,.0165f,.022f);}
static void denarioV(Face&F){F.E=.97f;F.T=[](P2 p){return P2(p.x*.97f+.01f,p.y*.97f+.01f);};
 // cetro, trono e chão
 F.base();F.traco({{-.40,.63},{-.40,-.63}},{.013f,.013f},.040f,true);F.bola({-.40,.645},.026f,.044f);for(float x:{-.255f,.150f}){F.traco({{x,-.235f},{x,-.645f}},{.015f,.011f},.036f,true);for(float y:{-.29f,-.40f,-.50f,-.605f})F.bola({x,y},.027f,.042f);}F.traco({{-.33,-.215},{.27,-.215}},{.021f,.021f},.044f,true);F.traco({{-.30,-.265},{.22,-.265}},{.010f,.010f},.030f,true);F.traco({{-.215,-.20},{-.205,.02},{-.25,.10},{-.33,.13}},{.016f,.016f,.015f,.020f},.040f);
 F.traco({{-.56,-.672},{.60,-.672}},{.011f,.011f},.032f,true);F.forma({{.34,-.655},{.56,-.655},{.55,-.590},{.36,-.590}},.034f,.03f,0,true);
 // corpo: saia sobre as pernas, tronco, manto
 F.forma({{-.20,-.02},{-.02,-.02},{.16,-.03},{.33,-.045},{.415,-.09},{.435,-.18},{.47,-.33},{.535,-.47},{.56,-.545},{.50,-.575},{.38,-.57},{.30,-.545},{.285,-.44},{.27,-.32},{.245,-.225},{.10,-.205},{-.10,-.20},{-.21,-.185},{-.235,-.10}},.078f,.11f);
 F.forma({{-.225,.375},{-.12,.42},{-.01,.40},{.055,.32},{.045,.20},{.02,.10},{.06,.0},{.02,-.08},{-.13,-.09},{-.205,-.02},{-.195,.10},{-.235,.23}},.086f,.11f);F.monte({-.055,.255},.085f,.075f,0,.016f);F.monte({.005,.245},.06f,.065f,0,.014f);
 F.base();for(int i=0;i<7;i++){float t=i/6.f;F.traco({P2(mix(-.17f,.05f,t),mix(-.10f,-.03f,t)),P2(mix(.0f,.24f,t),mix(-.175f,-.045f,t)),P2(mix(.20f,.385f,t),mix(-.20f,-.10f,t)),P2(mix(.29f,.425f,t),mix(-.33f,-.24f,t)),P2(mix(.325f,.520f,t),mix(-.54f,-.50f,t))},{.006f,.011f,.013f,.012f,.010f},.013f);}
 for(int i=0;i<6;i++){float t=i/5.f;F.traco({P2(mix(-.19f,.0f,t),mix(.34f,.37f,t)),P2(mix(-.17f,.015f,t),.20f),P2(mix(-.15f,.0f,t),.07f),P2(mix(-.17f,.02f,t),-.07f)},{.006f,.010f,.011f,.008f},.012f);}F.traco({{-.21,.02},{-.08,.075},{.05,.05}},{.016f,.018f,.014f},.018f);
 // braço erguido com o cetro e braço com o ramo
 F.base();F.traco({{-.19,.345},{-.30,.345},{-.385,.375}},{.045f,.036f,.028f},.052f);F.traco({{-.385,.375},{-.405,.46},{-.395,.545}},{.028f,.024f,.022f},.054f);F.bola({-.392,.565},.034f,.056f);F.traco({{.025,.33},{.075,.21},{.105,.115}},{.040f,.034f,.028f},.030f);F.base();F.traco({{.10,.12},{.20,.055},{.29,.045}},{.028f,.024f,.020f},.030f);F.bola({.305,.048},.028f,.040f);F.base();F.traco({{.27,.02},{.36,.115},{.465,.25}},{.009f,.008f,.006f},.036f);for(int i=0;i<5;i++){P2 o=mix(P2(.33f,.085f),P2(.455f,.235f),i/4.f);F.folha(o,49+44,.075f,.015f,.034f);F.folha(o,49-44,.075f,.015f,.034f);}F.folha({.46,.245},52,.08f,.015f,.034f);
 // cabeça de perfil, coque e diadema
 F.forma({{-.135,.40},{-.06,.40},{-.045,.455},{-.02,.475},{.0,.50},{-.005,.525},{.018,.545},{.004,.585},{-.01,.635},{-.06,.672},{-.125,.668},{-.165,.62},{-.165,.55},{-.145,.49}},.084f,.075f);F.base();F.bola({-.045,.572},.016f,.012f);F.traco({{-.02,.503},{-.05,.500}},{.006f,.006f},-.014f,true);for(int i=0;i<5;i++)F.traco({P2(-.015f-.032f*i,.655f+.010f*sinf(i)),P2(-.055f-.028f*i,.60f-.004f*i),P2(-.105f-.016f*i,.555f-.010f*i),P2(-.165f,.525f-.006f*i)},{.010f,.014f,.013f,.010f},.017f);F.forma({{-.155,.53},{-.20,.535},{-.225,.50},{-.20,.46},{-.16,.475}},.074f,.045f);F.base();F.traco({{-.17,.47},{-.165,.42},{-.185,.385}},{.012f,.010f,.006f},.03f);
 F.traco({{.51,-.555},{.575,-.575},{.625,-.578}},{.030f,.026f,.014f},.040f);
 F.E=1;F.T=[](P2 p){return p;};volta(F,"PONTIF",.842f,.135f,128,48,.0170f,.036f,false);volta(F,"MAXIM",.842f,.135f,-58,-132,.0170f,.036f,false);contas(F,.955f,96,.0165f,.022f);}
static void sicloF(Face&F){F.E=.90f;F.T=[](P2 p){return P2(p.x*.93f+.035f,p.y*.93f-.01f);};
 F.volume({{.16,-.33},{.17,-.46},{.24,-.60},{.36,-.70},{.40,-.76},{.30,-.86},{.05,-.92},{-.25,-.88},{-.44,-.78},{-.50,-.70},{-.42,-.56},{-.37,-.40},{-.36,-.20},{0,0}},.104f,.34f,.09f);F.monte({-.10,-.55},.18f,.36f,-60,.016f);
 F.volume({{.40,.70},{.47,.56},{.495,.42},{.510,.31},{.525,.27},{.575,.17},{.625,.055},{.630,.015},{.600,-.012},{.540,-.022},{.530,-.040},{.552,-.085},{.545,-.112},{.520,-.125},{.545,-.155},{.535,-.200},{.505,-.235},{.530,-.290},{.545,-.345},{.505,-.415},{.400,-.445},{.24,-.405},{.05,-.320},{-.15,-.30},{-.38,-.32},{-.54,-.16},{-.66,.05},{-.72,.28},{-.65,.54},{-.46,.73},{-.18,.83},{.12,.835},{.30,.79}},.176f,.48f,.12f);
 rosto(F,{.522,.275},.690f,true);
 // cabelo em cachos
 F.recorta({{.40,.70},{.50,.56},{.48,.44},{.30,.42},{.12,.20},{.06,.02},{-.10,-.10},{-.16,-.30},{-.38,-.33},{-.54,-.16},{-.66,.05},{-.72,.28},{-.65,.54},{-.46,.73},{-.18,.83},{.12,.835},{.30,.79}},.022f);
 F.base();{vector<float>b0=F.b;auto cacho=[&](float x,float y,float r,float g,int s){F.b=b0;L2 p;for(int i=0;i<=11;i++){float a=g+s*i*36.f,q=r*(1-.075f*i);p.push_back(P2(x,y)+dir(a)*q);}F.traco(p,{r*.18f,r*.36f,r*.40f,r*.36f,r*.26f},.046f);{vector<float>s_=F.b;F.b=F.h;F.traco(p,{r*.03f,r*.07f,r*.07f,r*.05f,r*.02f},-.014f);F.b=s_;}};
  for(int j=0;j<9;j++)for(int i=0;i<13;i++){float x=-.70f+.092f*(i+.5f*(j&1)),y=-.28f+.128f*j;float t=(x+.60f)/.95f;bool atras=y>-.13f+t*.88f;bool nuca=x<-.24f&&y<.0f&&x<-.18f-.5f*(-y);if(!(atras||nuca))continue;cacho(x+.02f*sinf(i*3.1f+j),y+.02f*sinf(j*2.3f+i),.060f,(i*77+j*131)%360,(i+j)&1?1:-1);}
  float C[][5]={{-.62,.30,.085,200,1},{-.59,.12,.080,190,1},{-.60,.47,.082,150,1},{-.48,.60,.084,130,1},{-.33,.70,.085,110,1},{-.17,.755,.080,95,1},{-.0,.77,.078,80,1},{.15,.765,.070,70,1},{-.44,.42,.080,160,1},{-.45,.25,.080,190,1},{-.44,.08,.076,200,1},{-.29,.54,.080,130,1},{-.12,.62,.074,110,1},{.03,.66,.066,90,1},{-.50,-.06,.076,200,1},{-.41,-.20,.072,210,1},{-.33,-.06,.066,200,1},{-.27,-.22,.062,230,1},{-.27,.33,.070,160,1},{-.13,.46,.064,130,1},
   {.43,.60,.070,40,-1},{.34,.68,.068,60,-1},{.37,.49,.062,20,-1},{.27,.54,.060,20,-1},{.19,.43,.060,10,-1},{.12,.32,.058,350,-1},{.05,.21,.054,340,-1},{.02,.09,.046,320,-1}};for(auto&c:C)cacho(c[0],c[1],c[2]*1.12f,c[3],(int)c[4]);F.b=b0;}F.m.clear();
 orelha(F,{-.125,.060},.125f,-10);
 coroa(F,{{-.60,-.13},{-.47,.03},{-.33,.19},{-.16,.35},{.03,.51},{.21,.65}},8,.205f,.050f,.044f);
 F.base();F.traco({{-.60,-.14},{-.645,-.26},{-.60,-.36},{-.625,-.46}},{.022f,.028f,.024f,.012f},.036f);F.traco({{-.58,-.14},{-.555,-.28},{-.50,-.38},{-.52,-.50}},{.022f,.026f,.024f,.012f},.036f);F.base();F.bola({-.595,-.135},.040f,.030f);
 // pele de leão amarrada no pescoço
 F.volume({{-.52,-.62},{-.36,-.60},{-.12,-.66},{.12,-.72},{.30,-.70},{.40,-.76},{.30,-.86},{.05,-.92},{-.25,-.88},{-.44,-.80},{-.53,-.72}},.130f,.10f,.05f);F.base();for(int i=0;i<5;i++)F.traco({P2(-.50f+.02f*i,-.645f-.045f*i),P2(-.20f,-.675f-.045f*i),P2(.10f,-.745f-.035f*i),P2(.28f,-.745f-.025f*i)},{.010f,.017f,.017f,.010f},.018f);F.base();F.bola({.30,-.735},.055f,.040f);F.traco({{.33,-.74},{.42,-.70},{.47,-.735}},{.026f,.024f,.012f},.036f);F.traco({{.31,-.77},{.38,-.82},{.36,-.87}},{.026f,.024f,.012f},.036f);
 F.E=1;F.T=[](P2 p){return p;};contas(F,.945f,78,.0205f,.026f);}
static void sicloV(Face&F){F.E=.93f;F.T=[](P2 p){return P2(p.x*.93f+.02f,p.y*.93f+.0f);};
 // palma atrás do ombro
 F.base();F.traco({{.02,.22},{.22,.43},{.40,.655}},{.013f,.011f,.007f},.040f);for(int i=0;i<7;i++){P2 o=mix(P2(.14f,.345f),P2(.385f,.635f),i/6.f);F.folha(o,50+36,.105f,.014f,.034f);F.folha(o,50-36,.105f,.014f,.034f);}F.folha({.395,.65},52,.10f,.014f,.034f);
 // proa de navio com esporão
 F.forma({{-.56,-.70},{-.47,-.665},{.42,-.70},{.50,-.735},{.44,-.80},{-.40,-.80},{-.47,-.765},{-.58,-.755}},.050f,.05f);F.base();F.traco({{-.44,-.735},{.44,-.755}},{.008f,.008f},-.020f,true);F.traco({{-.44,-.69},{-.53,-.62},{-.50,-.56}},{.020f,.017f,.010f},.044f);
 // asa de trás, cauda e asa da frente
 F.forma({{-.30,.34},{-.38,.20},{-.40,-.05},{-.37,-.30},{-.32,-.44},{-.25,-.30},{-.18,.10}},.052f,.07f);F.base();for(int i=0;i<5;i++)F.traco({P2(-.28f-.012f*i,.26f-.09f*i),P2(-.36f+.005f*i,.05f-.09f*i),P2(-.335f+.008f*i,-.20f-.05f*i)},{.010f,.013f,.006f},.014f);
 F.forma({{.20,-.30},{.36,-.27},{.60,-.44},{.68,-.545},{.56,-.60},{.42,-.56},{.26,-.45}},.058f,.07f);F.base();for(int i=0;i<5;i++){float t=i/4.f;F.traco({P2(.24f,-.31f-.10f*t),P2(.44f,-.39f-.10f*t),P2(mix(.665f,.55f,t),mix(-.53f,-.595f,t))},{.010f,.015f,.012f},.014f);}
 // corpo com pernas emplumadas
 F.volume({{-.10,.52},{.02,.46},{.10,.30},{.18,.08},{.26,-.14},{.27,-.34},{.24,-.50},{.17,-.53},{.12,-.42},{.06,-.33},{.0,-.38},{-.045,-.53},{-.12,-.55},{-.17,-.42},{-.23,-.20},{-.285,.05},{-.29,.26},{-.24,.44}},.100f,.17f,.09f);
 F.base();{vector<float>b0=F.b;for(int j=9;j>=0;j--)for(int i=0;i<6;i++){float y=.36f-.082f*j,x=-.245f+.070f*(i+.5f*(j&1))+.012f*j;float xe=-.29f+.035f*max(0,j-4),xd=.03f+.026f*j;if(x<xe||x>xd||(j>7&&fabsf(x-.03f)<.07f))continue;F.b=b0;F.folha({x,y+.045f},-90+10*sinf(i*2.1f+j),.105f,.031f,.017f+.0012f*(9-j));}F.b=b0;}
 for(float x:{-.085f,.205f}){F.base();F.traco({{x,-.50f},{x-.005f,-.645f}},{.026f,.021f},.044f,true);for(int k=-1;k<=1;k++)F.traco({{x-.01f,-.635f},{x-.045f+k*.048f,-.685f}},{.017f,.010f},.050f,true);}
 // asa da frente: penas curtas no ombro e longas até a ponta
 F.forma({{-.06,.34},{.07,.37},{.20,.27},{.40,.06},{.57,-.16},{.69,-.37},{.66,-.42},{.50,-.35},{.30,-.23},{.10,-.10},{-.05,.05},{-.11,.21}},.118f,.13f);
 F.base();{vector<float>b0=F.b;for(int i=0;i<8;i++){float t=i/7.f;F.b=b0;P2 a=mix(P2(.10f,.26f),P2(.02f,.02f),t),c=mix(P2(.695f,-.375f),P2(.26f,-.20f),t);F.traco({a,mix(a,c,.5f)+P2(.02f,.03f)*(1-t),c},{.018f,.026f,.024f,.012f},.018f+.001f*(7-i));}F.b=b0;for(int j=2;j>=0;j--)for(int i=0;i<5;i++){P2 o=P2(.02f,.31f)+P2(.075f,-.075f)*(float)j+P2(-.030f,-.062f)*(float)i+P2(.04f,0);F.b=b0;F.folha(o,-42,.115f,.034f,.022f+.003f*(2-j));}F.b=b0;}
 // cabeça e pescoço
 F.forma({{.02,.40},{.035,.52},{.02,.66},{-.05,.765},{-.16,.795},{-.27,.765},{-.34,.71},{-.41,.665},{-.455,.60},{-.455,.535},{-.425,.545},{-.385,.595},{-.31,.605},{-.255,.56},{-.27,.46},{-.29,.36},{-.12,.30}},.112f,.15f);F.base();F.traco({{-.30,.735},{-.32,.67},{-.305,.61}},{.010f,.012f,.010f},-.020f);F.traco({{-.30,.655},{-.38,.625}},{.006f,.004f},-.018f);F.traco({{-.165,.725},{-.225,.715},{-.285,.69}},{.012f,.018f,.012f},.022f);F.base();F.bola({-.232,.680},.028f,.016f);F.base();F.traco({{-.234,.680},{-.232,.680}},{.011f,.011f},-.018f,true);
 F.base();{vector<float>b0=F.b;for(int j=5;j>=0;j--)for(int i=0;i<5;i++){float y=.66f-.062f*j,x=-.20f+.050f*(i+.5f*(j&1));if(x>.0f+.0f*j||(j<1&&x<-.13f))continue;F.b=b0;F.folha({x,y+.03f},-86+8*sinf(i+j),.088f,.021f,.013f+.001f*(5-j));}F.b=b0;}
 // clava
 F.base();F.traco({{-.565,.10},{-.545,-.12},{-.53,-.34}},{.046f,.034f,.017f},.050f);F.base();for(int i=0;i<6;i++)F.bola({-.562f+(i%2?.030f:-.030f)*(1-.07f*i),.09f-.055f*i},.020f-.0014f*i,.020f);
 F.E=1;F.T=[](P2 p){return p;};volta(F,"TyPOy IEPAs",.838f,.128f,9,113,.0180f,.036f);volta(F,"kAI AsylOy",.838f,.128f,226,333,.0180f,.036f);contas(F,.945f,78,.0205f,.026f);}
static void gasto(Face&F,float sem,float k,float corte){F.area(P2(-1,-1),P2(1,1),[&](P2 q,float&H,float&){float g=ss(-.1f,.55f,fbm(q.x*2.2f+sem,q.y*2.2f-sem));H=mix(H,min(H,corte),k*g);});}
static void leptoF(Face&F){F.T=[](P2 p){return P2(p.x+.03f,p.y-.02f);};F.base();F.traco({{0,.33},{.004,.0},{0,-.36}},{.044f,.052f,.056f},.078f);F.traco({{-.225,.245},{0,.232},{.22,.24}},{.036f,.044f,.036f},.074f);F.bola({-.235,.245},.050f,.074f);F.bola({.23,.24},.050f,.074f);F.traco({{0,.34},{.066,.40},{0,.465},{-.066,.40},{0,.34}},{.024f,.026f,.026f,.026f,.024f},.066f);
 for(int s=-1;s<=1;s+=2){F.traco({P2(0,-.40),P2(s*.13f,-.385f),P2(s*.25f,-.31f),P2(s*.325f,-.19f),P2(s*.335f,-.10f)},{.058f,.054f,.048f,.042f,.026f},.078f);F.traco({P2(s*.325f,-.17f),P2(s*.225f,-.185f)},{.030f,.010f},.066f,true);F.traco({P2(s*.325f,-.17f),P2(s*.405f,-.225f)},{.030f,.010f},.066f,true);}
 {L2 p;for(int i=0;i<=40;i++)p.push_back(dir(i*9)*(.572f+.012f*sinf(i*.9f)));F.traco(p,{.022f,.022f},.042f,true);}F.T=[](P2 p){return p;};volta(F,"bAsIlEws AlExANdPOy",.765f,.185f,-168,164,.0250f,.050f);gasto(F,3.1f,.62f,.030f);}
static void leptoV(Face&F){F.T=[](P2 p){return P2(p.x-.02f,p.y+.015f);};F.base();for(int i=0;i<8;i++){float a=i*45+4*sinf(i*2.7f);F.traco({dir(a)*.06f,dir(a)*(.565f+.03f*sinf(i*1.9f))},{.062f,.020f},.080f,true);float b=a+22.5f;F.bola(dir(b)*.47f,.034f,.042f);}F.bola({0,0},.125f,.104f);
 {L2 p;for(int i=0;i<=40;i++)p.push_back(dir(i*9-90)*(.700f+.010f*sinf(i*1.3f)));F.traco(p,{.040f,.044f,.040f},.056f,true);}F.base();F.bola({0,-.70},.066f,.030f);F.traco({{-.02,-.73},{-.08,-.80},{-.07,-.87}},{.026f,.024f,.012f},.046f);F.traco({{.02,-.73},{.09,-.79},{.10,-.86}},{.026f,.024f,.012f},.046f);F.T=[](P2 p){return p;};contas(F,.885f,52,.030f,.036f);gasto(F,8.4f,.55f,.034f);}
static void realF(Face&F){F.base();{L2 p;for(int i=0;i<=72;i++)p.push_back(dir(i*5)*.735f);F.traco(p,{.012f,.012f},-.020f,true);p.clear();for(int i=0;i<=72;i++)p.push_back(dir(i*5)*.955f);F.traco(p,{.040f,.040f},.040f,true);}
 F.forma({{.02,.50},{.17,.50},{.17,-.22},{.30,-.22},{.30,-.34},{-.14,-.34},{-.14,-.22},{.0,-.22},{.0,.29},{-.13,.21},{-.18,.31}},.050f,.030f,0,true);F.base();float x=-.33f;for(char c:string("REAL")){Gl g=letra(c);for(auto&t:g.t){L2 p;for(P2 q:t.first)p.push_back({x+q.x*.19f,-.60f+q.y*.17f});F.traco(p,{.0165f,.0165f},.036f,t.second);}x+=(g.w+.24f)*.19f;}
 for(int i=0;i<24;i++){float a=i*15;F.traco({dir(a)*.80f,dir(a)*.885f},{.012f,.012f},.018f,true);}}
static void borra(vector<float>&a,int N,int r){vector<float>t(N*N);for(int v=0;v<2;v++){
  #pragma omp parallel for
  for(int j=0;j<N;j++){double s=0;for(int i=-r;i<=r;i++)s+=a[j*N+min(max(i,0),N-1)];for(int i=0;i<N;i++){t[j*N+i]=s/(2*r+1);s+=a[j*N+min(i+r+1,N-1)]-a[j*N+max(i-r,0)];}}
  #pragma omp parallel for
  for(int i=0;i<N;i++){double s=0;for(int j=-r;j<=r;j++)s+=t[min(max(j,0),N-1)*N+i];for(int j=0;j<N;j++){a[j*N+i]=s/(2*r+1);s+=t[min(j+r+1,N-1)*N+i]-t[max(j-r,0)*N+i];}}}}
static void grava(string arq,Face&F,float sem,float asp){int N=F.N,M=N/2;auto&h=F.h;{vector<float>a=h;borra(a,N,1);h=a;}
 F.area(P2(-1,-1),P2(1,1),[&](P2 q,float&H,float&){H=max(H,0.f)+asp*(.0060f*fbm(q.x*5+sem,q.y*5)+.0016f*fbm(q.x*34+sem,q.y*34,3)-.010f*powf(cl(fbm(q.x*13-sem,q.y*13+sem)*1.6f-.35f),1.5f));});
 vector<float>b1=h,b2=h;borra(b1,N,N/110);borra(b2,N,N/34);vector<unsigned char>o(M*M*4);
 #pragma omp parallel for
 for(int j=0;j<M;j++)for(int i=0;i<M;i++){float nx=0,ny=0,al=0,cv=0;for(int k=0;k<4;k++){int x=2*i+(k&1),y=2*j+(k>>1);auto H=[&](int a,int b){return h[min(max(b,0),N-1)*N+min(max(a,0),N-1)];};float gx=(H(x+1,y)-H(x-1,y))*N/4,gy=(H(x,y+1)-H(x,y-1))*N/4,l=1/sqrtf(1+gx*gx+gy*gy);nx-=gx*l/4;ny-=gy*l/4;float a=H(x,y);al+=a/4;cv+=(.52f+(a-b1[y*N+x])*13.f+(a-b2[y*N+x])*9.f+a*1.6f)/4;}
  float x=(i+.5f)/M*2-1,y=(j+.5f)/M*2-1,r=sqrtf(x*x+y*y);float k=ss(.995f,.955f,r);nx*=k;ny*=k;cv=mix(.70f,cv,k)+.10f*fbm(x*3+sem,y*3)+.05f*fbm(x*40,y*40+sem,3);al*=k;int J=(M-1-j)*M+i;
  auto B=[](float v){return (unsigned char)(cl(v)*255+.5f);};o[J]=B(nx*.5f+.5f);o[J+M*M]=B(ny*.5f+.5f);o[J+2*M*M]=B(al/.30f);o[J+3*M*M]=B(cv);}
 FILE*f=fopen(arq.c_str(),"wb");fwrite(o.data(),1,o.size(),f);fclose(f);}
int main(int c,char**v){string d=v[1],q=c>2?v[2]:"";const int N=1536;struct It{const char*n;void(*f)(Face&);float s,a;}L[]={{"denario-f",denarioF,1.7,.7},{"denario-v",denarioV,2.9,.7},{"siclo-f",sicloF,4.1,.7},{"siclo-v",sicloV,5.3,.7},{"lepto-f",leptoF,6.6,2.4},{"lepto-v",leptoV,7.7,2.4},{"real-f",realF,8.8,.06}};
 for(auto&i:L)if(q.empty()||string(i.n).find(q)==0){Face F(N);i.f(F);grava(d+"/"+i.n+".raw",F,i.s,i.a);printf("%s\n",i.n);}}
