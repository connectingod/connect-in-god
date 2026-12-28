#include "molde.h"
Perfil RB;
void moldes(){if(!FE){RB.rx={{.55,.170},{.70,.166},{.80,.160},{.90,.157},{1.00,.161},{1.06,.166},{1.105,.162},{1.15,.135},{1.185,.097},{1.23,.073}};RB.rz={{.55,.126},{.70,.123},{.80,.118},{.90,.115},{1.00,.118},{1.06,.120},{1.105,.112},{1.15,.093},{1.185,.081},{1.23,.072}};}
 else{RB.rx={{.55,.168},{.70,.163},{.80,.152},{.90,.133},{1.00,.133},{1.06,.142},{1.105,.139},{1.15,.115},{1.185,.081},{1.23,.060}};RB.rz={{.55,.128},{.70,.124},{.80,.115},{.90,.103},{1.00,.108},{1.06,.110},{1.105,.099},{1.15,.081},{1.185,.070},{1.23,.060}};}
 RB.cz=TR.cz;for(auto&k:RB.cz)k.second*=.5f;}
// ---------- camiseta, gola V, oversized
static Peca tee(float o,float barra,float fim,float yF,float vd,float r,float queda){moldes();static Blu b;static Man m;b=Blu();b.o=o;b.barra=barra;b.yF=yF;b.vd=vd;b.solta=.006f;golaL(b);m=Man();m.fim=fim;m.r0=(FE?.050f:.059f);m.r1=(FE?.047f:.055f)+r;m.queda=queda;Peca P;
 P.push_back(pano("pano","malha",TLO,THI,.0046f,[](V p){return blusa(p,b,&m);},&b,&m));
 Pt g=parte("gola","canelado",V(-.17,.96,-.17),V(.17,1.30,.19),.0030f,[](V p){return golaF(p,b,.022f,.0052f);});uvG(g);P.push_back(g);return P;}
Peca camiseta(string&){return tee(.0200f,.705f,.64f,1.146f,0,0,.008f);}
Peca golav(string&){return tee(.0180f,.710f,.58f,1.140f,1.072f,0,.006f);}
Peca larga(string&){return tee(.0330f,.655f,.96f,1.148f,0,.016f,.014f);}
Peca regata(string&){moldes();static Blu b;b=Blu();b.o=.0165f;b.barra=.705f;b.yF=1.105f;b.gx=FE?.092f:.106f;b.cava=true;b.cx=FE?.032f:.038f;b.cy=1.125f;b.cr=FE?.062f:.068f;b.ch=FE?.092f:.108f;golaL(b);Peca P;
 P.push_back(pano("pano","malha",V(-.24,.60,-.22),V(.24,1.30,.26),.0044f,[](V p){return blusa(p,b,0);},&b,0));
 Pt g=parte("gola","malha",V(-.22,.95,-.20),V(.22,1.30,.22),.0030f,[](V p){float s=blusaC(p,b.o+.0012f,b,0);if(s>.05f)return s;float d=b.L.d0(p)-.0075f;V q=esp(p);float c=fabsf(cavaD(q,b))-.0070f;c=max(c,-decote(p,b));return smax(fabsf(s)-.0048f,min(d,c),.003f)*.85f;});uvG(g);P.push_back(g);return P;}
// ---------- camisa de botão de manga curta, com a gola aberta (praia)
Peca botao_(string&){moldes();static Blu b;static Man m;b=Blu();b.o=.0290f;b.barra=.680f;b.solta=.010f;b.yF=1.160f;b.vd=1.040f;b.vi=2.3f;golaL(b);m=Man();m.fim=.80f;m.r0=FE?.050f:.059f;m.r1=FE?.056f:.064f;m.queda=.012f;Peca P;
 P.push_back(pano("pano","algodao",TLO,THI,.0046f,[](V p){float d=blusa(p,b,&m);if(p.z>0&&p.y<1.05f&&p.y>b.barra+.003f)d-=.0032f*ss(.0205f,.0170f,fabsf(p.x-.004f))*ss(.0f,.004f,p.z);return d;},&b,&m));
 static Tira t[2];static Tira g;{g=Tira();const int N=40;for(int i=0;i<=N;i++){float s=(float)i/N*2-1,a=PI+s*(PI-.55f);V A=noPano(b,b.o,a,yDec(b,a,0));A=noPano(b,b.o,a,yDec(b,a,A.x));V er(sinf(a),0,cosf(a));float f=ss(.60f,1.f,fabsf(s));V T_=A+V(0,.018f*(1-f*.8f),0)+er*.004f;V q=A;float an=0,L=mix(.046f,.070f,f);for(int k=0;k<50&&an<L;k++){V n=noPano(b,b.o+.008f,a,q.y-.0022f);an+=len(n-q);q=n;}g.a.push_back(T_);g.b.push_back(q);}g.e=.0042f;g.fim();
  for(int k=0;k<2;k++){float s=k?1:-1;t[k]=Tira();const int N=12;for(int i=0;i<=N;i++){float u=(float)i/N;float y=mix(1.048f,1.148f,u);float x0=(y-b.vd)/b.vi+.002f;float x1=x0+.010f+.062f*powf(u,.80f);t[k].a.push_back(naFrente(b,b.o+.004f,s*x0,y));t[k].b.push_back(naFrente(b,b.o+.0085f,s*x1,y+.016f*u));}t[k].e=.0042f;t[k].fim();}}
 Pt c=parte("gola","algodao",GLO,GHI,.0030f,[](V p){return min(g.d(p),min(t[0].d(p),t[1].d(p)));});c.uv=[](V p,int){return UV{RB.ang(p)*VT/(2*PI),p.y-b.barra};};c.volta=VT;P.push_back(c);
 Pt o=parte("botao","osso",V(-.04,.60,.05),V(.04,1.06,.24),.0021f,[](V p){static vector<V>K_;
  #pragma omp critical(bt)
  if(K_.empty()||K_[0].x!=(FE?.0041f:.004f)){K_.clear();for(int i=0;i<5;i++)K_.push_back(naFrente(b,b.o+.005f,FE?.0041f:.004f,.728f+.074f*i,1));}
  float d=1e9;for(V k:K_)d=min(d,botao(p,k,.0088f));return d;});o.erro=.8f;P.push_back(o);
 Pt k=parte("bolso","algodao",V(.02,.92,.04),V(.14,1.08,.24),.0036f,[](V p){float s=blusaC(p,b.o+.0022f,b);V w(p.x-.078f,p.y-1.000f,0);float q=box(V(w.x,w.y,0),V(.032f,.036f,.01f),.006f);return smax(fabsf(s)-.0030f,q,.002f);});k.uv=[](V p,int){return UV{RB.ang(p)*VT/(2*PI),p.y-b.barra};};k.volta=VT;P.push_back(k);return P;}
// ---------- camisa social de manga comprida
Peca social(string&){moldes();static Blu b;static Man m;b=Blu();b.o=.0215f;b.barra=.675f;b.solta=.004f;b.justo=FE?.45f:.30f;b.yF=1.180f;b.gx=FE?.074f:.088f;golaL(b);m=Man();m.fim=1.80f;m.r0=FE?.049f:.058f;m.r1=FE?.040f:.046f;m.r2=FE?.026f:.031f;m.queda=.004f;m.bojo=.004f;Peca P;
 P.push_back(pano("pano","algodao",TLO,THI,.0046f,[](V p){float d=blusa(p,b,&m);if(p.z>0&&p.y<1.18f&&p.y>b.barra+.003f)d-=.0030f*ss(.0190f,.0160f,fabsf(p.x));return d;},&b,&m));
 static Colar c;c=colar(b,.20f,.024f,.040f,V(FE?.045f:.050f,1.108f,0),.0065f,.0038f);
 Pt g=parte("gola","algodao",GLO,GHI,.0030f,[](V p){return colarD(p,c);});g.uv=[](V p,int){return UV{RB.ang(p)*VT/(2*PI),p.y-b.barra};};g.volta=VT;P.push_back(g);
 Pt u=parte("punho","algodao",V(-.46,.76,-.12),V(.46,.96,.14),.0034f,[](V p){return anelM(p,1.74f,2.00f,FE?.0375f:.0435f,FE?.0345f:.0400f,.0048f);});uvM(u,2);P.push_back(u);
 Pt o=parte("botao","osso",V(-.46,.62,-.12),V(.46,1.20,.24),.0021f,[](V p){static vector<V>K_;
  #pragma omp critical(bt2)
  if(K_.empty()||K_[0].x!=(FE?.0001f:.0f)){K_.clear();for(int i=0;i<7;i++)K_.push_back(naFrente(b,b.o+.0045f,FE?.0001f:0,.712f+.074f*i,1));}
  float d=1e9;if(fabsf(p.x)<.03f)for(V k:K_)d=min(d,botao(p,k,.0076f));else d=fabsf(p.x)-.02f;return d;});o.erro=.8f;P.push_back(o);return P;}
// ---------- polo
Peca polo(string&){moldes();static Blu b;static Man m;b=Blu();b.o=.0195f;b.barra=.700f;b.solta=.004f;b.justo=.15f;b.yF=1.165f;b.gx=FE?.077f:.091f;b.vd=1.112f;b.vi=3.4f;golaL(b);m=Man();m.fim=.62f;m.r0=FE?.050f:.059f;m.r1=FE?.045f:.053f;m.queda=.006f;Peca P;
 P.push_back(pano("pano","malha",TLO,THI,.0046f,[](V p){float d=blusa(p,b,&m);if(p.z>0)d-=.0034f*ss(.0205f,.0175f,fabsf(p.x))*ss(1.036f,1.040f,p.y);return d;},&b,&m));
 static Colar c;c=colar(b,.24f,.020f,.044f,V(FE?.048f:.054f,1.112f,0),.0070f,.0046f);
 Pt g=parte("gola","canelado",GLO,GHI,.0030f,[](V p){return colarD(p,c);});uvG(g);P.push_back(g);
 Pt u=parte("punho","canelado",V(-.36,.95,-.12),V(.36,1.18,.12),.0034f,[](V p){return anelM(p,.560f,.690f,FE?.0655f:.0735f,FE?.0640f:.0720f,.0058f);});uvM(u,.69f);P.push_back(u);
 Pt o=parte("botao","osso",V(-.03,1.02,.05),V(.03,1.16,.24),.0020f,[](V p){static vector<V>K_;
  #pragma omp critical(bt3)
  if(K_.empty()||K_[0].x!=(FE?.0001f:.0f)){K_.clear();for(int i=0;i<2;i++)K_.push_back(naFrente(b,b.o+.0050f,FE?.0001f:0,1.056f+.032f*i,1));}
  float d=1e9;for(V k:K_)d=min(d,botao(p,k,.0076f));return d;});o.erro=.8f;P.push_back(o);return P;}
