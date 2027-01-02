#include "gente.h"
#include <map>
// peças que a página põe em outro lugar (tijolos de Josué, leões e pavão de Salomão, altar de Elias, águas de Eliseu, peixe de Jonas, cabeça do leão de Daniel, braços e pernas com juntas, quem João batiza, barco de Pedro, mesa e cadeira de Mateus), some e aparece (água) ou gira (vento de Jó): não fazem sombra nem escondem as outras
static bool solto(const string&n){return n.substr(0,3)=="so_"||n.substr(0,3)=="rt_"||n=="galhoi"||(n.size()>3&&n[0]=='j'&&strchr("sap",n[1])&&(n[2]=='d'||n[2]=='e'))||n.substr(0,2)=="bz"||(n.size()==4&&n.substr(0,2)=="ov")||n=="marp"||n=="cartat"||n=="faixaz"||n=="marh"||n=="juncoh"||n=="papiroh"||n.substr(0,3)=="cst"||n=="rolol"||n=="chamat"||n=="chamal1"||n=="mandi"||n=="trigoi"||n=="folhan"||n=="anem"||n=="lirio"||n=="portac"||n=="ferroc"||n=="troncof"||n=="concham"||n.substr(0,5)=="mesam"||n=="moedasm"||n=="balanca"||n=="livrom"||n=="cadeiram"||n=="barcop"||n=="barcob"||n=="barcov"||n.substr(0,6)=="tijolo"||n=="haste"||n.substr(0,5)=="palma"||n=="espiga"||n=="jorro"||n.substr(0,5)=="vento"||n=="peixe"||n=="queixo"||n=="nadad"||n=="peixeb"||n=="cauda"||(n.substr(0,4)=="fera"&&n.size()==5)||n=="flora"||(n.substr(0,3)=="mbd"&&n.size()<5)||(n.substr(0,3)=="mbe"&&n.size()<5)||n=="panom"||n=="panomb"||n=="sardin"||n=="rede"||n=="pedraa"||n=="lenha"||n=="rego"||n=="labar"||n=="coluna"||n=="rioe"||n=="riod"||n.substr(0,4)=="leao"||n.substr(0,5)=="pavao"||(n.substr(0,4)=="pena"&&n.size()<6);}
// peças que se revezam (Maria: "panom*" são os panos dobrados e "mn*" o menino enrolado neles; Ana: "ora*" são os braços em oração, "tem*" os braços com o menino; Noemi: "ob*" é Obede e "jcpelm" o rosto triste): um par não esconde nem sombreia o outro
static int vez(const string&n){return n=="orap"||n=="oram"||n=="orab"||n.substr(0,5)=="panom"?1:(n.substr(0,2)=="mn"&&n.size()==3)||(n.substr(0,3)=="tem"&&n.size()==4)||(n.substr(0,2)=="ob"&&n.size()==3)||n=="jcpelm"?2:0;}
#include "lista.h"
#define X(n) vector<Parte> n(string&);
PERSONAGENS
#undef X
static vector<Parte> faz(const string&q,string&m){
#define X(n) if(q==#n)return n(m);
PERSONAGENS
#undef X
 fprintf(stderr,"personagem desconhecido: %s\n",q.c_str());exit(1);}
int main(int c,char**v){string q=v[1],meta;float esc=c>3?atof(v[3]):1;string so=c>4?v[4]:"";auto P=faz(q,meta);
 if(so=="--pinta"){FILE*i=fopen(v[5],"rb"),*o=fopen(v[2],"wb");char nm[32];while(fread(nm,1,32,i)==32){uint32_t a[2];fread(a,4,2,i);vector<V>p(a[0]),n(a[0]),c(a[0]);vector<float>ao(a[0]);vector<uint32_t>t(a[1]*3);fread(p.data(),12,a[0],i);fread(t.data(),4,t.size(),i);Parte*Q=0;for(auto&x:P)if(x.nome==nm)Q=&x;
   #pragma omp parallel for schedule(dynamic,256)
   for(int k=0;k<(int)a[0];k++){n[k]=grad(Q->f,p[k],Q->h*.8f);c[k]=Q->c(p[k],n[k]);V u=nor(cross(n[k],fabsf(n[k].y)<.9f?V(0,1,0):V(1,0,0))),w=cross(n[k],u);float oc=0,ws=0;const float H[4]={.014f,.040f,.095f,.190f};for(int d=0;d<7;d++){V r=d==0?n[k]:nor(n[k]*.62f+u*(.78f*cosf(d*1.0472f))+w*(.78f*sinf(d*1.0472f)));for(int j=0;j<4;j++){V q=p[k]+r*H[j]+n[k]*.002f;float D=1e9;for(auto&x:P){if(&x!=Q&&(solto(x.nome)||solto(Q->nome)))continue;{int a=vez(x.nome),b=vez(Q->nome);if((a==2&&b!=2)||(a==1&&b==2))continue;}if(x.nome.substr(0,5)=="pisca"||x.nome=="risoc"||x.nome=="fogo"||x.nome=="chamal1"||x.nome=="funda"||x.nome=="pedra0"||x.nome.substr(0,4)=="asaD"||x.nome.substr(0,4)=="asaE")continue;float m=.0f;if(q.x<x.lo.x-m||q.y<x.lo.y-m||q.z<x.lo.z-m||q.x>x.hi.x+m||q.y>x.hi.y+m||q.z>x.hi.z+m)continue;D=min(D,x.f(q));if(D<0)break;}float e=(d?1.f:1.6f)*(j==0?.7f:1);oc+=e*cl((H[j]*.62f-D)/(H[j]*.62f));ws+=e;}}ao[k]=cl(1-1.25f*oc/ws);}
   fwrite(nm,1,32,o);fwrite(a,4,2,o);fwrite(p.data(),12,a[0],o);fwrite(n.data(),12,a[0],o);fwrite(c.data(),12,a[0],o);fwrite(ao.data(),4,a[0],o);fwrite(t.data(),4,t.size(),o);}fclose(o);return 0;}
 FILE*f=fopen(v[2],"wb");vector<Malha>MM;int k=0;for(auto&p:P)p.h*=esc;
 for(auto&p:P){if(so.size()&&so.find(","+p.nome+",")==string::npos)continue;double t=omp_get_wtime();Malha m=malha(p);size_t t0=m.t.size()/3;
  // tira o que fica escondido dentro das outras partes
  vector<char>in(m.p.size(),0);
  #pragma omp parallel for schedule(dynamic,512)
  for(int i=0;i<(int)m.p.size();i++)for(auto&o:P){if(&o==&p||o.mat=="olho"||o.nome.substr(0,5)=="pisca"||p.nome.substr(0,5)=="pisca"||o.nome=="risoc"||p.nome=="risoc"||solto(o.nome)||solto(p.nome)||(vez(o.nome)&&vez(o.nome)!=vez(p.nome))||o.nome.substr(0,3)=="asa"||p.nome.substr(0,3)=="asa")continue;V a=m.p[i];if(a.x<o.lo.x||a.y<o.lo.y||a.z<o.lo.z||a.x>o.hi.x||a.y>o.hi.y||a.z>o.hi.z)continue;if(o.f(a)<-.012f){in[i]=1;break;}}
  vector<int>mp(m.p.size(),-1);Malha n;for(size_t i=0;i<m.t.size();i+=3){uint32_t*x=&m.t[i];if(in[x[0]]&&in[x[1]]&&in[x[2]])continue;for(int j=0;j<3;j++){if(mp[x[j]]<0){mp[x[j]]=n.p.size();n.p.push_back(m.p[x[j]]);}n.t.push_back(mp[x[j]]);}}
  m=n;m.n.resize(m.p.size());m.c.resize(m.p.size());
  #pragma omp parallel for schedule(dynamic,512)
  for(int i=0;i<(int)m.p.size();i++){m.n[i]=grad(p.f,m.p[i],p.h*.6f);m.c[i]=p.c(m.p[i],m.n[i]);}
  char nm[32]={0};strncpy(nm,p.nome.c_str(),15);strncpy(nm+16,p.mat.c_str(),15);fwrite(nm,1,32,f);uint32_t a[2]={(uint32_t)m.p.size(),(uint32_t)m.t.size()/3};fwrite(a,4,2,f);fwrite(m.p.data(),12,a[0],f);fwrite(m.n.data(),12,a[0],f);fwrite(m.c.data(),12,a[0],f);fwrite(m.t.data(),4,m.t.size(),f);
  fprintf(stderr,"%-10s %7u v %7u t (de %zu) %.1fs\n",p.nome.c_str(),a[0],a[1],t0,omp_get_wtime()-t);k++;}
 fclose(f);if(c>5){f=fopen(v[5],"w");fputs(meta.c_str(),f);fclose(f);}
}
