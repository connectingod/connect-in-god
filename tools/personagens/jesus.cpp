#include "boneco.h"
#include <array>
// Jesus, no mesmo estilo dos personagens: aparece ao lado de Pedro, Mateus, Marta, Lázaro e Maria Madalena (pedido do Roger, 26/12/2026). Não entra na galeria.
// A Bíblia não descreve o rosto nem a roupa dele: homem judeu de uns 30 anos, túnica clara e manto vermelho-escuro, sem auréola. As cores são as mesmas das ilustrações em 3D (tools/figuras/jesus.cpp)
// Sem base: o chão é da cena de cada personagem. Braços e cabeça giram nas juntas (boneco.h)
vector<Parte> jesus(string&meta){vector<Parte>P;
 static Rosto R;R.jovem=.10;R.pele=hex(0xb98258);R.labio=hex(0xa4594a);R.iris=hex(0x4a3018);R.palp=.170;R.sorri=1.35;R.maxi=1.05;R.olharx=.0;R.olhary=.05;
 static M H=rotm(V(.0,1.652,.030),0,-3,0);
 static V oD(-.206,1.278,.0),cD(-.350,1.068,.080),pD(-.252,1.130,.300);static V oE(.206,1.278,.0),cE(.350,1.068,.080),pE(.252,1.130,.300);
 static Br bD{oD,cD,pD,maoCima(pD,V(-.10,.36,.93),V(.30,.88,-.34)),{.16,.22,.18,.14,.06,1.05},1},bE{oE,cE,pE,maoCima(pE,V(.10,.36,.93),V(-.30,.88,-.34)),{.16,.22,.18,.14,.06,1.05},-1};
 static F pele=[](V p){return cabeca(H.in(p),R);};static C cp=[](V p,V n){V q=H.in(p);if(len(q)<.42&&q.y>-.30)return corPele(q,n,R);return R.pele*(1+.06f*fbm(p*25.f));};
 P.push_back({"jcpele","pele",V(-.34,1.27,-.32),V(.34,1.98,.40),.0042,[](V p){return smax(pele(p),1.346f-p.y,.02f);},cp});
 P.push_back({"pele","pele",V(-.24,1.02,-.18),V(.24,1.52,.20),.0050,[](V p){return smin(ell(p,V(0,1.18,.0),V(.178,.17,.122)),cap(p,V(0,1.30,-.012),V(0,1.425,-.012),.070f,.066f),.06f);},cp});
 olhosP(P,R,H,0x1c110b,0x2e1c11,.0150,.014,.016);
 // cabelo castanho-escuro, repartido no meio, até os ombros, e barba curta
 static Mechas cb,bb;if(cb.c.empty()){cb.k=.0080f;auto topo=[](float x,float z,float o){float zz=cl((z+.030f)/.238f,-1,1),xx=cl(x/.227f,-1,1);return V(x,.045f+(.236f+o)*sqrtf(max(1-xx*xx-zz*zz,0.f)),z);};
   for(int c=0;c<3;c++)for(int s=-1;s<=1;s+=2)for(int i=0;i<13;i++){float u=(i+.5f*(c&1))/12.5f;float z=mix(.112f,-.190f,u),g=mix(74.f,174.f,powf(u,.84f))*M_PI/180;float o=.004f+.008f*c+.005f*hsh(i*3.3f+c*17+s);
     float ra=.221f+o,rb=.228f+o;auto lado=[&](float y,float al){float yy=cl((y-.045f)/.236f,-1,1),e=y<.045f?1:sqrtf(1-yy*yy);return V(s*sinf(g)*ra*e*al,y,-.030f+cosf(g)*rb*e*al);};float h1=hsh(i*5.1f+c*3+s*2),fr=ss(.30f,.0f,u);
     float fim=mix(-.285f,-.335f,ss(0,.6,u))-.050f*h1+.020f*c;float w=.012f*sinf(i*1.7f+c*2.1f+s),al=1+.05f*ss(.0,.5,u);
     V t1=mix(topo(s*.070f,z,o+.004f),lado(.235f,1),.25f*u),t2=mix(topo(s*.140f,z*.94f,o+.003f),lado(.170f,1),.35f+.4f*u);
     cb.c.push_back(curva({topo(s*.005f,z,o-.004f),t1,t2,lado(.070f,1.0f),lado(-.040f,al)+V(s*w,0,0),lado(-.150f,al*1.02f)+V(-s*w,0,.010f*fr),lado(fim*.80f,al*(1.03f+.02f*h1))+V(s*w,0,.012f*fr),lado(fim,al*(.93f+.05f*h1))+V(0,0,.014f*fr)},.0140f,.0225f,.0050f,34,.009f,7.f+3*hsh(i*2.2f+c),i*1.9f+c*2));}
   bb.k=.0060f;for(int c=0;c<2;c++){int N=22;for(int i=0;i<=N;i++){float u=2.f*i/N-1+(c==1?1.f/N:0);if(fabsf(u)>1)continue;float a=u*85*M_PI/180;float au=fabsf(u);V r0(.193f*sinf(a),-.186f+.225f*powf(au,3.0f)+(c==1?.004f:0),.010f+.160f*cosf(a)-.02f*au);
     float lg=-.292f+.120f*powf(au,1.7f)+.012f*hsh(i*3.7f+c*5);V t(.116f*u,lg,.150f-.045f*au);bb.c.push_back(curva({r0,mix(r0,t,.4f)+V(.014f*u,0,.016f*(1-.5f*au)),t},.0145f,.0160f,.0045f,12,.004f,9.f+3*hsh(i*1.3f+c),i*2.1f+c));}}
   for(int i=0;i<9;i++){float u=(i-4)/4.f;V r0(.066f*u,-.168f+.008f*fabsf(u),.196f-.022f*u*u),t(.050f*u,-.284f+.014f*u*u,.166f-.02f*u*u);bb.c.push_back(curva({r0,mix(r0,t,.5f)+V(0,0,.010f),t},.0125f,.0135f,.0050f,10,.004f,8,i*1.3f));}
   for(int s=-1;s<=1;s+=2)for(int i=0;i<6;i++){float o=i/5.f;bb.c.push_back(curva({V(s*(.206f-.004f*o),.046f-.030f*o,.030f+.040f*o),V(s*(.206f-.006f*o),-.030f-.020f*o,.044f+.040f*o),V(s*(.187f-.014f*o),-.105f-.012f*o,.062f+.038f*o),V(s*(.158f-.034f*o),-.196f-.020f*o,.070f+.052f*o)},.0095f,.0125f,.0070f,14,.004f,8,i*1.7f));}
   for(int s=-1;s<=1;s+=2)for(int i=0;i<5;i++){float o=i/4.f;bb.c.push_back(curva({V(s*(.005f+.004f*i),-.080f-.004f*i,.225f-.003f*i),V(s*(.044f+.006f*o),-.083f-.009f*o,.216f+.002f*o),V(s*(.082f+.012f*o),-.096f-.012f*o,.194f),V(s*(.108f+.014f*o),-.158f-.024f*o,.166f)},.0076f,.0100f,.0060f,16,.003f,8,i));}}
 static F cabelo=[](V p){V q=H.in(p);if(len(q)>.44f)return len(q)-.38f;float d=ell(q,V(0,.045,-.030),V(.227,.236,.238));d=smax(d,-(q.y-mix(-.17f,.232f-.55f*fabsf(q.x),ss(-.04,.14,q.z))),.03);float n=smax(ell(q,V(0,-.090f,-.075f),V(.206f,.205f,.170f)),q.z-.010f-.04f*ss(.10f,.20f,fabsf(q.x)),.030f);d=smin(d,n,.04f);return cb.d(q,d);};
 static F barba=[](V p){V q=H.in(p);float l=len(q-V(0,-.16f,.09f));if(l>.40f)return l-.32f;float d=ell(q,V(0,-.196,.100),V(.136,.060,.074));d=smin(d,ell(q,V(0,-.220,.096),V(.118,.058,.070)),.02f);d=smax(d,q.y+.178f,.03);d=bb.d(q,d);for(int s=-1;s<=1;s+=2)d=smin(d,cap(q,V(s*.186f,-.120f,.066f),V(s*.100f,-.188f,.150f),.016f,.018f),.020f);return d;};
 static C cas=[](V p,V n){V q=H.in(p);bool b=q.z>.0f&&q.y<.06f;float t=b?bb.tom(q):cb.tom(q);return mix(hex(0x24140b),hex(0x73482a),cl(.10f+.48f*t+.36f*n.y));};
 P.push_back({"cabelox","cabelo",V(-.36,1.24,-.36),V(.36,2.02,.34),.0044,cabelo,cas});
 P.push_back({"barbax","cabelo",V(-.34,1.28,-.06),V(.34,1.82,.40),.0040,barba,cas});
 // túnica clara e manto vermelho-escuro
 static Saia T;T.rx={{.055,.326},{.45,.282},{.93,.202},{1.12,.220},{1.25,.212},{1.33,.156},{1.40,.102}};T.rz={{.055,.290},{.45,.244},{.93,.166},{1.12,.176},{1.25,.156},{1.33,.126},{1.40,.097}};T.y0=.060;T.y1=1.380;
 T.dob=[](float th,float y){float w=th+.24f*sinf(2*th+.9f)+.13f*sinf(3*th+2.2f);return ss(.95,.35,y)*(.028f*prega(w,9,1.4f+y*1.1f)+.011f*prega(w,15,2.f-y*2.f))+.007f*ss(.96,1.1,y)*ss(1.34,1.2,y)*prega(w,9,y*4);};
 static auto gol=[](V p){V g(p.x,(p.y-1.400f)*.9f,p.z-.045f);return len(g)-.090f;};
 static F tun=[](V p){float d=T.d(p);d=smax(d,-max(T.d(p,-.028f),p.y-.20f),.01);d=smax(d,-gol(p),.012);for(int s=-1;s<=1;s+=2)d=smin(d,sph(p,V(s*.196f,1.266f,0),.0790f),.04f);return d;};
 static C ct=[](V p,V n){return hex(0xf0e6d0)*(1+.11f*fbm(p*22.f));};static C cr=[](V,V){return hex(0xb58a56);};
 P.push_back({"tunicax","pano",V(-.36,.03,-.34),V(.36,1.44,.36),.0052,tun,ct});
 P.push_back({"debrux","pano",V(-.36,.03,-.34),V(.36,1.44,.36),.0040,[](V p){float f=1e9;if(p.y<.30f){float an=T.ang(p)*22.f/(2*M_PI);float z=.012f*(4*fabsf(an-floorf(an)-.5f)-1);f=min(fabsf(p.y-.104f)-.0130f,fabsf(p.y-.150f-z)-.0042f);}if(p.y>1.2f)f=min(f,fabsf(gol(p)-.011f)-.0090f);return max(fabsf(tun(p))-.0050f,f);},cr});
 for(int k=0;k<2;k++){static Br*B[2]={&bD,&bE};string l=k?"e":"d";float x=k?1:-1;V a(x>0?.04:-.54,.88,-.16),b(x>0?.54:-.04,1.42,.58);
  P.push_back({"ja"+l+"p","pele",a,b,.0037,[k](V p){return peleA(p,*B[k],.98f);},[](V p,V n){return R.pele;}});
  P.push_back({"js"+l+"m","pano",a,b,.0050,[k](V p){return mangaC(p,*B[k],.0850f,.0740f,.006f,k*2+1.f);},ct});
  P.push_back({"ja"+l+"m","pano",a,b,.0050,[k](V p){return mangaA(p,*B[k],.50f,.0730f,.0880f,.040f,.005f,k*2+2.f);},ct});
  P.push_back({"ja"+l+"b","pano",a,b,.0040,[k](V p){return max(fabsf(mangaA(p,*B[k],.50f,.0730f,.0880f,.040f,.005f,k*2+2.f))-.0050f,fabsf(cortA(p,*B[k],.50f)+.019f)-.0100f);},cr});}
 static auto fx=[](V p){V q(p.x,p.y-1.10f,p.z);return fabsf(dot(q,nor(V(1,-.62,0)))-.030f)-.112f;};
 static F mt=[](V p){float d1=dot(p,nor(V(1,-.66,0)));float s=T.d(p,.018f+.0065f*sinf(d1*60)+.003f*sinf(d1*126+p.y*9));float d=smax(fabsf(s)-.0100f,fx(p),.010f);d=smax(d,-(gol(p)-.014f),.010f);{V q=p-V(.120,1.04f,-.172f);float y=q.y;float z=q.z+.020f*cl(-y*2)-.012f*sinf(q.x*46+y*3);float w=.082f+.060f*cl(.3f-y);d=smin(d,smax(fabsf(z)-.0095f,max(fabsf(q.x+.02f*y)-w,max(y-.250f,-.500f-y+.10f*q.x)),.008f)*.8f,.020f);}return d*.8f;};
 P.push_back({"mantox","pano",V(-.38,.44,-.38),V(.40,1.44,.34),.0048,mt,[](V p,V n){return hex(0x84352f)*(1+.14f*fbm(p*24.f));}});
 P.push_back({"cinto","couro",V(-.28,.84,-.24),V(.28,1.00,.30),.0040,[](V p){float th=T.ang(p);float y=p.y-.918f-.008f*sinf(th);return smax(fabsf(T.d(p,.014f))-.0085f,fabsf(y)-.0230f,.006f)*.85f;},[](V p,V){return hex(0x9a6a40)*(1+.2f*fbm(p*26.f));}});
 P.push_back({"couro","couro",V(-.22,-.01,.10),V(.22,.10,.42),.0044,[](V p){V a(fabsf(p.x),p.y,p.z);float d=ell(a,V(.100,.036,.268),V(.048,.032,.080));return smax(d,.008f-p.y,.006f);},[](V p,V){return hex(0x6f4526);}});
 string x;x+=rigJ(bD,bE,",\"c\":[0.0,1.378,-0.012],\"cn\":[\"jcpele\",\"pisca\",\"piscac\",\"cilios\",\"sobr\",\"cabelox\",\"barbax\"]");meta=metaJ(R,H,"#4a3018",x.c_str());return P;}
