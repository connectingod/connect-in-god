// uso: ./esc <pasta de saída> <sx> <peça> [peça...]   (ESC=1 qualidade, AO=1 sombra, V=1 conversa)
#include "molde.h"
#include "mo/src/meshoptimizer.h"
#include <zlib.h>
#include <unordered_map>
#include <cstdlib>
#include "lista.h"
#define X(n) Peca n(string&);
PECAS
#undef X
static Peca faz(const string&q,string&m){
#define X(n) if(q==#n)return n(m);
PECAS
#undef X
 fprintf(stderr,"peça desconhecida: %s\n",q.c_str());exit(1);}
// roupa que dobra com o corpo; saiao: a que passa de uma perna à outra
static float parab(float v,float a,float b){float h=(b-a)/2,d=fabsf(v-(a+b)/2);return d<h?d*d:h*(2*d-h);}
static bool em(const string&n,const char*l){return (string(" ")+l+" ").find(" "+n+" ")!=string::npos;}
static bool roupa(const string&n){return em(n,"corpo camiseta golav larga regata botao_ social polo moletom sueter golaalta jeans_ couro_ college aberta blazer sobretudo vento colete cardiga calca skinny sarja_ calcasocial jogger pantalona bermuda shortpraia shortesp saiaroda saiajeans saialonga vestido vestidolongo jardineira tunica manto armadura");}
static bool saiao(const string&n){return em(n,"saiaroda saiajeans saialonga vestido vestidolongo tunica manto armadura sobretudo");}
static float env(const char*n,float p){const char*e=getenv(n);return e?atof(e):p;}
struct Buf{vector<uint8_t>b;template<class T>void p(T x){const uint8_t*q=(const uint8_t*)&x;b.insert(b.end(),q,q+sizeof(T));}void al(){while(b.size()%4)b.push_back(0);}};
int main(int c,char**v){string sai=v[1];medidas(atoi(v[2]));moldes();float ESC=env("ESC",1),ERR=env("ERRO",1);bool AO=env("AO",1)>0,VB=env("V",0)>0;
 for(int a=3;a<c;a++){string nome=v[a],meta;double t0=omp_get_wtime();Peca P=faz(nome,meta);Buf D;string J="{"+meta+(meta.size()?",":"")+"\"partes\":[";int VT=0,TT=0;
  for(size_t ip=0;ip<P.size();ip++){Pt&p=P[ip];double t1=omp_get_wtime();Parte q;q.nome=p.nome;q.mat=p.mat;q.lo=p.lo;q.hi=p.hi;q.h=p.h*ESC;q.f=p.f;Malha m=malha(q);if(m.t.empty()){fprintf(stderr,"VAZIA %s/%s\n",nome.c_str(),p.nome.c_str());continue;}
   // tira o que fica bem dentro das outras partes da peça
   {vector<char>in(m.p.size(),0);
    #pragma omp parallel for schedule(dynamic,512)
    for(int i=0;i<(int)m.p.size();i++)for(size_t o=0;o<P.size();o++){if(o==ip||!P[o].ocl)continue;V x=m.p[i];if(x.x<P[o].lo.x||x.y<P[o].lo.y||x.z<P[o].lo.z||x.x>P[o].hi.x||x.y>P[o].hi.y||x.z>P[o].hi.z)continue;if(P[o].f(x)<-.010f){in[i]=1;break;}}
    vector<uint32_t>t;for(size_t i=0;i<m.t.size();i+=3){uint32_t*x=&m.t[i];if(in[x[0]]&&in[x[1]]&&in[x[2]])continue;t.insert(t.end(),x,x+3);}m.t=t;}
   size_t cru=m.t.size()/3,nv=m.p.size();m.n.resize(nv);
   #pragma omp parallel for schedule(dynamic,512)
   for(int i=0;i<(int)nv;i++)m.n[i]=grad(p.f,m.p[i],p.h*.7f);
   // simplifica guiado pela forma e pela normal
   // onde o corpo dobra (quadril, joelho, ombro, cotovelo) a malha precisa de pontos de sobra: triângulo grande vira corda no pulo e a peça de baixo aparece. Cada medida abaixo é uma parábola dentro da dobra e reta fora dela, então só dentro dela o tamanho do triângulo fica limitado (uns 3 cm)
   const bool RP_=roupa(nome)&&(nome!="corpo"||p.nome=="corpo"),SA=saiao(nome),CS=em(nome,"sobretudo manto saiajeans");const int na=RP_?9:3;vector<float>at(nv*na);float ext=1e-6f;{V lo(1e9,1e9,1e9),hi(-1e9,-1e9,-1e9);for(V x:m.p){lo=V(min(lo.x,x.x),min(lo.y,x.y),min(lo.z,x.z));hi=V(max(hi.x,x.x),max(hi.y,x.y),max(hi.z,x.z));}ext=max(ext,max(hi.x-lo.x,max(hi.y-lo.y,hi.z-lo.z)));}
   #pragma omp parallel for schedule(dynamic,512)
   for(int i=0;i<(int)nv;i++){V x=m.p[i];at[i*na]=m.n[i].x;at[i*na+1]=m.n[i].y;at[i*na+2]=m.n[i].z;if(!RP_)continue;V q=esp(x);float L=p.lado?p.lado(x):p.nome=="punho"||p.nome=="manga"?1:nome=="corpo"?.05f-distB(q):-1,br=ss(-.050f,.0f,L);V bi=nor(B.u+B.f);
     auto K_=[&](float l){return .0065f*4/(l*l);};float*A=&at[i*na+3];
     A[0]=(SA&&!CS?0:K_(.026f)*parab(x.y,.655f,.835f))*(1-br);A[1]=SA?K_(.050f)*(parab(x.y,.42f,.86f)+parab(x.y,.18f,.50f))*(1-br):K_(.032f)*parab(x.y,B.J.y-.070f,B.J.y+.070f)*(1-br);
     A[2]=(SA&&!CS?K_(.050f)*parab(x.x,-.12f,.12f):K_(.032f)*parab(x.x,-.075f,.075f))*ss(.88f,.83f,x.y)*ss(SA?.10f:.60f,SA?.30f:.64f,x.y);
     A[3]=p.lado?K_(.024f)*parab(L,-.045f,.030f)*ss(-.09f,-.06f,L)*ss(.07f,.04f,L):0;A[4]=K_(.030f)*parab(dot(q-B.S,B.u),-.070f,.100f)*br;A[5]=K_(.028f)*parab(dot(q-B.E,bi),-.055f,.055f)*br;}
   float DB=env("DOBRA",1)/ext;float pw[9]={.012f,.012f,.012f,DB,DB,DB,DB,DB,DB};vector<uint32_t>r(m.t.size());float er=0;size_t n=meshopt_simplifyWithAttributes(r.data(),m.t.data(),m.t.size(),&m.p[0].x,nv,12,at.data(),na*4,pw,na,0,300,.00095f*p.erro*ERR,meshopt_SimplifyErrorAbsolute|meshopt_SimplifyPrune,&er);r.resize(n);
   // refaz com emendas do molde
   vector<V>Q,N;vector<UV>U;vector<uint32_t>I;{unordered_map<uint64_t,vector<pair<uint32_t,UV>>>H;
    for(size_t i=0;i<n;i+=3){V x[3]={m.p[r[i]],m.p[r[i+1]],m.p[r[i+2]]};V ce=(x[0]+x[1]+x[2])*(1/3.f);int k=p.carta?p.carta(ce):0;UV uc{0,0};if(p.uv)uc=p.uv(ce,k);
     for(int j=0;j<3;j++){UV u{0,0};if(p.uv){u=p.uv(x[j],k);float vo=k>0&&p.voltaM>0?p.voltaM:p.volta;if(vo>0){while(u.u-uc.u>vo*.5f)u.u-=vo;while(u.u-uc.u<-vo*.5f)u.u+=vo;}}
      auto&L=H[(uint64_t)r[i+j]*8+(p.uv?k:0)];int ac=-1;for(auto&e:L)if(fabsf(e.second.u-u.u)<1e-3f&&fabsf(e.second.v-u.v)<1e-3f){ac=e.first;break;}
      if(ac<0){ac=Q.size();Q.push_back(x[j]);U.push_back(u);L.push_back({(uint32_t)ac,u});}I.push_back(ac);}}}
   size_t V_=Q.size();N.resize(V_);vector<float>ao(V_,1),tm(V_,.5f);
   #pragma omp parallel for schedule(dynamic,128)
   for(int k=0;k<(int)V_;k++){N[k]=grad(p.f,Q[k],p.h*.8f);if(p.tom)tm[k]=cl(p.tom(Q[k],N[k]));if(p.lado)tm[k]=cl(.5f+p.lado(Q[k])*10);if(!AO)continue;
     V u=nor(cross(N[k],fabsf(N[k].y)<.9f?V(0,1,0):V(1,0,0))),w=cross(N[k],u);float oc=0,ws=0;const float H[4]={.012f,.034f,.080f,.160f};
     for(int d=0;d<9;d++){V rr=d==0?N[k]:nor(N[k]*.60f+u*(.80f*cosf(d*.7854f))+w*(.80f*sinf(d*.7854f)));for(int j=0;j<4;j++){V x=Q[k]+rr*H[j]+N[k]*.002f;float D=1e9;for(auto&o:P){if(!o.ocl&&&o!=&p)continue;if(x.x<o.lo.x||x.y<o.lo.y||x.z<o.lo.z||x.x>o.hi.x||x.y>o.hi.y||x.z>o.hi.z)continue;D=min(D,o.f(x));if(D<0)break;}if(nome!="corpo"&&D>0){D=min(D,corpoN(x));if(x.y>1.12f)D=min(D,cabN(x));}
       float e=(d?1.f:1.6f)*(j==0?.7f:1);oc+=e*cl((H[j]*.62f-D)/(H[j]*.62f));ws+=e;}}ao[k]=cl(1-1.25f*oc/ws);}
   // ordem boa para a placa de vídeo
   {vector<uint32_t>O(I.size());meshopt_optimizeVertexCache(O.data(),I.data(),I.size(),V_);vector<uint32_t>mp(V_);meshopt_optimizeVertexFetchRemap(mp.data(),O.data(),O.size(),V_);auto R=[&](auto&A){auto Z=A;for(size_t i=0;i<V_;i++)Z[mp[i]]=A[i];A=Z;};R(Q);R(N);R(U);R(ao);R(tm);for(auto&i:O)i=mp[i];I=O;}
   V lo(1e9,1e9,1e9),hi(-1e9,-1e9,-1e9);for(V x:Q){lo=V(min(lo.x,x.x),min(lo.y,x.y),min(lo.z,x.z));hi=V(max(hi.x,x.x),max(hi.y,x.y),max(hi.z,x.z));}
   auto del=[&](function<float(int)>f){int an=0;for(size_t i=0;i<V_;i++){int q=lroundf(f(i));D.p<int16_t>((int16_t)(q-an));an=q;}};
   del([&](int i){return (Q[i].x-lo.x)/max(hi.x-lo.x,1e-6f)*32767;});del([&](int i){return (Q[i].y-lo.y)/max(hi.y-lo.y,1e-6f)*32767;});del([&](int i){return (Q[i].z-lo.z)/max(hi.z-lo.z,1e-6f)*32767;});
   if(p.uv){del([&](int i){return U[i].u*4096;});del([&](int i){return U[i].v*4096;});}
   {vector<int8_t>a(V_),b(V_);for(size_t i=0;i<V_;i++){V n_=N[i];float s=fabsf(n_.x)+fabsf(n_.y)+fabsf(n_.z);float x=n_.x/s,y=n_.y/s;if(n_.z<0){float X=(1-fabsf(y))*(x<0?-1:1),Y=(1-fabsf(x))*(y<0?-1:1);x=X;y=Y;}a[i]=lroundf(x*127);b[i]=lroundf(y*127);}for(auto x:a)D.p(x);for(auto x:b)D.p(x);}
   for(float x:ao)D.p<uint8_t>(lroundf(x*255));for(float x:tm)D.p<uint8_t>(lroundf(x*255));
   D.al();{int an=0;bool g=V_<32000;for(auto i:I){if(g)D.p<int16_t>((int16_t)((int)i-an));else D.p<int32_t>((int)i-an);an=i;}D.al();
    char b[400];snprintf(b,400,"%s{\"n\":\"%s\",\"m\":\"%s\",\"v\":%zu,\"t\":%zu,\"lo\":[%.5f,%.5f,%.5f],\"hi\":[%.5f,%.5f,%.5f],\"g\":%d,\"u\":%d%s}",VT?",":"",p.nome.c_str(),p.mat.c_str(),V_,I.size()/3,lo.x,lo.y,lo.z,hi.x,hi.y,hi.z,g?1:0,p.uv?1:0,p.lado?",\"l\":1":"");J+=b;}
   VT+=V_;TT+=I.size()/3;if(VB)fprintf(stderr,"  %-12s %7zu -> %6zu t %6zu v  %.1fs\n",p.nome.c_str(),cru,I.size()/3,V_,omp_get_wtime()-t1);}
  J+="]}";while(J.size()%4)J+=' ';vector<uint8_t>T;uint32_t L=J.size();T.insert(T.end(),(uint8_t*)&L,(uint8_t*)&L+4);T.insert(T.end(),J.begin(),J.end());T.insert(T.end(),D.b.begin(),D.b.end());
  string f=sai+"/"+to_string(SX)+"-"+nome+".bin";z_stream z{};deflateInit2(&z,9,Z_DEFLATED,31,9,Z_DEFAULT_STRATEGY);vector<uint8_t>O(deflateBound(&z,T.size())+64);z.next_in=T.data();z.avail_in=T.size();z.next_out=O.data();z.avail_out=O.size();deflate(&z,Z_FINISH);FILE*o=fopen(f.c_str(),"wb");fwrite(O.data(),1,z.total_out,o);fclose(o);
  fprintf(stderr,"%-22s %6d t %6d v %5.0f KB  %.1fs\n",(to_string(SX)+"-"+nome).c_str(),TT,VT,z.total_out/1024.,omp_get_wtime()-t0);deflateEnd(&z);}
}
