#include "boneco.h"
#include <array>
// Estêvão: olha para o céu, ajoelha-se e ora pelos que o apedrejam (At 6:15 e 7:54-60). Decisão do Roger (22/12/2026): as pedras caem em volta, nenhuma acerta, sem sangue e sem morte na cena
// Jesus e a glória de Deus não são desenhados: só luz do alto. As pedras que voam são feitas na página; ele se ajoelha pela dobra do joelho ("joelho": altura, eixo e meia faixa)
vector<Parte> estevao(string&meta){vector<Parte>P;
 static Rosto R;R.jovem=.30;R.pele=hex(0xc48f66);R.labio=hex(0xad5c4b);R.iris=hex(0x4f6a3a);R.palp=.165;R.sorri=1.20;R.maxi=1.04;R.olharx=.0;R.olhary=.05;
 static M H=rotm(V(.0,1.652,.030),0,-3,0);
 static V oD(-.206,1.278,.0),cD(-.350,1.068,.080),pD(-.252,1.130,.300);static V oE(.206,1.278,.0),cE(.350,1.068,.080),pE(.252,1.130,.300);
 static Br bD{oD,cD,pD,maoCima(pD,V(-.10,.36,.93),V(.30,.88,-.34)),{.16,.22,.18,.14,.06,1.05},1},bE{oE,cE,pE,maoCima(pE,V(.10,.36,.93),V(-.30,.88,-.34)),{.16,.22,.18,.14,.06,1.05},-1};
 static F pele=[](V p){return cabeca(H.in(p),R);};static C cp=[](V p,V n){V q=H.in(p);if(len(q)<.42&&q.y>-.30)return corPele(q,n,R);return R.pele*(1+.06f*fbm(p*25.f));};
 P.push_back({"jcpele","pele",V(-.34,1.27,-.32),V(.34,1.98,.40),.0042,[](V p){return smax(pele(p),1.346f-p.y,.02f);},cp});
 P.push_back({"pele","pele",V(-.24,1.02,-.18),V(.24,1.52,.20),.0050,[](V p){return smin(ell(p,V(0,1.18,.0),V(.178,.17,.122)),cap(p,V(0,1.30,-.012),V(0,1.425,-.012),.070f,.066f),.06f);},cp});
 olhosP(P,R,H,0x22160e,0x4a2f1a,.0145,.014,.016);
 // cabelo castanho-claro, liso, jogado para trás, e barba rala
 static Mechas cb,bb;if(cb.c.empty()){cb.k=.0072f;auto pt=[](float g,float y,float o){g*=(float)M_PI/180;float yy=cl((y-.035f)/.232f,-1,1);float ra=y<.035f?1:sqrtf(1-yy*yy);return V(sinf(g)*(.222f*ra+o),y,-.02f+cosf(g)*(.232f*ra+o));};
   for(int c=0;c<2;c++)for(int i=0;i<15;i++){float u=(i+.5f*c)/7.f-1;if(fabsf(u)>1.02f)continue;float au=fabsf(u);V r0(.126f*u+.012f,.196f-.055f*au*au*au+.014f*c,.150f-.066f*au*au);V r1=r0+V(.020f*u,.052f-.018f*au,.026f-.010f*au),r2(.146f*u,.272f-.045f*u*u+.012f*c,.010f),r3(.168f*u,.226f-.05f*u*u,-.135f);cb.c.push_back(curva({r0,r1,r2,r3},.0135f,.0255f,.0100f,20,.006f,7.f+2*hsh(i*2.2f+c),i*1.9f+c*2));}
   for(int c=0;c<3;c++)for(int i=0;i<21;i++){float g=-180+360.f*(i+.5f*(c&1))/21;float ag=fabsf(g);if(ag<72)continue;float o=.006f+.008f*c+.006f*hsh(i*3.3f+c*17);float fim=mix(.020f,-.150f,ss(76,128,ag))+.026f*hsh(i*5.1f+c*3);cb.c.push_back(curva({pt(g*.72f,.250f,.004f),pt(g*.95f,.196f,o),pt(g+3*sinf(i*3.f),mix(fim,.196f,.5f),o+.009f),pt(g+5*sinf(i*2.f),fim,o+.006f)},.0170f,.0235f,.0055f,20,.008f,8.f+3*hsh(i*2.2f+c),i*1.9f+c*2));}
   bb.k=.0060f;for(int c=0;c<2;c++){int N=22;for(int i=0;i<=N;i++){float u=2.f*i/N-1+(c==1?1.f/N:0);if(fabsf(u)>1)continue;float a=u*85*M_PI/180;float au=fabsf(u);V r0(.193f*sinf(a),-.186f+.225f*powf(au,3.0f)+(c==1?.004f:0),.010f+.160f*cosf(a)-.02f*au);
     float lg=-.238f+.09f*powf(au,1.6f)+.012f*hsh(i*3.7f+c*5);V t(.116f*u,lg,.150f-.045f*au);bb.c.push_back(curva({r0,mix(r0,t,.4f)+V(.014f*u,0,.016f*(1-.5f*au)),t},.0130f,.0140f,.0045f,12,.004f,9.f+3*hsh(i*1.3f+c),i*2.1f+c));}}
   for(int i=0;i<9;i++){float u=(i-4)/4.f;V r0(.066f*u,-.168f+.008f*fabsf(u),.196f-.022f*u*u),t(.060f*u,-.232f,.172f-.02f*u*u);bb.c.push_back(curva({r0,mix(r0,t,.5f)+V(0,0,.010f),t},.0125f,.0135f,.0050f,10,.004f,8,i*1.3f));}
   for(int s=-1;s<=1;s+=2)for(int i=0;i<6;i++){float o=i/5.f;bb.c.push_back(curva({V(s*(.206f-.004f*o),.046f-.030f*o,.030f+.040f*o),V(s*(.206f-.006f*o),-.030f-.020f*o,.044f+.040f*o),V(s*(.187f-.014f*o),-.105f-.012f*o,.062f+.038f*o),V(s*(.158f-.034f*o),-.196f-.020f*o,.070f+.052f*o)},.0095f,.0125f,.0070f,14,.004f,8,i*1.7f));}
   for(int s=-1;s<=1;s+=2)for(int i=0;i<4;i++){float o=i/3.f;bb.c.push_back(curva({V(s*(.007f+.004f*i),-.081f-.004f*i,.226f-.003f*i),V(s*(.044f+.006f*o),-.084f-.010f*o,.217f+.003f*o),V(s*(.082f+.010f*o),-.092f-.010f*o,.194f),V(s*(.092f+.010f*o),-.100f-.012f*o,.186f)},.0070f,.0088f,.0028f,14,.003f,8,i));}}
 static F cabelo=[](V p){V q=H.in(p);if(len(q)>.44f)return len(q)-.38f;float d=ell(q,V(0,.045,-.030),V(.227,.236,.238));d=smax(d,-(q.y-mix(-.17f,.190f,ss(-.10,.18,q.z))),.03);return cb.d(q,d);};
 static F barba=[](V p){V q=H.in(p);float l=len(q-V(0,-.16f,.09f));if(l>.40f)return l-.32f;float d=ell(q,V(0,-.196,.100),V(.136,.060,.074));d=smax(d,q.y+.178f,.03);d=bb.d(q,d);for(int s=-1;s<=1;s+=2)d=smin(d,cap(q,V(s*.186f,-.120f,.066f),V(s*.100f,-.188f,.150f),.016f,.018f),.020f);return d;};
 static C cas=[](V p,V n){V q=H.in(p);bool b=q.z>.0f&&q.y<.06f;float t=b?bb.tom(q):cb.tom(q);return mix(hex(0x4a2c17),hex(0xb0804a),cl(.10f+.50f*t+.34f*n.y));};
 P.push_back({"cabelox","cabelo",V(-.36,1.38,-.36),V(.36,2.02,.34),.0044,cabelo,cas});
 P.push_back({"barbax","cabelo",V(-.34,1.28,-.06),V(.34,1.82,.40),.0040,barba,cas});
 // túnica cor de trigo e manto claro
 static Saia T;T.rx={{.055,.326},{.45,.282},{.93,.202},{1.12,.220},{1.25,.212},{1.33,.156},{1.40,.102}};T.rz={{.055,.290},{.45,.244},{.93,.166},{1.12,.176},{1.25,.156},{1.33,.126},{1.40,.097}};T.y0=.060;T.y1=1.380;
 T.dob=[](float th,float y){float w=th+.24f*sinf(2*th+.9f)+.13f*sinf(3*th+2.2f);return ss(.95,.35,y)*(.028f*prega(w,9,1.4f+y*1.1f)+.011f*prega(w,15,2.f-y*2.f))+.007f*ss(.96,1.1,y)*ss(1.34,1.2,y)*prega(w,9,y*4);};
 static auto gol=[](V p){V g(p.x,(p.y-1.400f)*.9f,p.z-.045f);return len(g)-.090f;};
 static F tun=[](V p){float d=T.d(p);d=smax(d,-max(T.d(p,-.028f),p.y-.20f),.01);d=smax(d,-gol(p),.012);for(int s=-1;s<=1;s+=2)d=smin(d,sph(p,V(s*.196f,1.266f,0),.0790f),.04f);return d;};
 static C ct=[](V p,V n){return hex(0xc98a2c)*(1+.11f*fbm(p*22.f));};static C cr=[](V,V){return hex(0x7a3f26);};
 P.push_back({"tunicax","pano",V(-.36,.03,-.34),V(.36,1.44,.36),.0052,tun,ct});
 P.push_back({"debrux","pano",V(-.36,.03,-.34),V(.36,1.44,.36),.0040,[](V p){float f=1e9;if(p.y<.30f){float an=T.ang(p)*22.f/(2*M_PI);float z=.012f*(4*fabsf(an-floorf(an)-.5f)-1);f=min(fabsf(p.y-.104f)-.0130f,fabsf(p.y-.150f-z)-.0042f);}if(p.y>1.2f)f=min(f,fabsf(gol(p)-.011f)-.0090f);return max(fabsf(tun(p))-.0050f,f);},cr});
 for(int k=0;k<2;k++){static Br*B[2]={&bD,&bE};string l=k?"e":"d";float x=k?1:-1;V a(x>0?.04:-.54,.88,-.16),b(x>0?.54:-.04,1.42,.58);
  P.push_back({"ja"+l+"p","pele",a,b,.0037,[k](V p){return peleA(p,*B[k],.98f);},[](V p,V n){return R.pele;}});
  P.push_back({"js"+l+"m","pano",a,b,.0050,[k](V p){return mangaC(p,*B[k],.0850f,.0740f,.006f,k*2+1.f);},ct});
  P.push_back({"ja"+l+"m","pano",a,b,.0050,[k](V p){return mangaA(p,*B[k],.50f,.0730f,.0880f,.040f,.005f,k*2+2.f);},ct});
  P.push_back({"ja"+l+"b","pano",a,b,.0040,[k](V p){return max(fabsf(mangaA(p,*B[k],.50f,.0730f,.0880f,.040f,.005f,k*2+2.f))-.0050f,fabsf(cortA(p,*B[k],.50f)+.019f)-.0100f);},cr});}
 static auto fx=[](V p){V q(p.x,p.y-1.10f,p.z);return fabsf(dot(q,nor(V(1,-.66,0)))-.040f)-.106f;};
 static F mt=[](V p){float d1=dot(p,nor(V(1,-.66,0)));float s=T.d(p,.018f+.0065f*sinf(d1*60)+.003f*sinf(d1*126+p.y*9));float d=smax(fabsf(s)-.0100f,max(fx(p),.850f-p.y),.010f);d=smax(d,-(gol(p)-.014f),.010f);{V q=p-V(.150,1.04f,-.172f);float y=q.y;float z=q.z+.020f*cl(-y*2)-.012f*sinf(q.x*46+y*3);float w=.110f+.050f*cl(.3f-y);d=smin(d,smax(fabsf(z)-.0095f,max(fabsf(q.x+.02f*y)-w,max(y-.250f,-.440f-y+.06f*q.x)),.008f)*.8f,.020f);}return d*.8f;};
 P.push_back({"mantox","pano",V(-.34,.56,-.36),V(.40,1.44,.34),.0048,mt,[](V p,V n){return hex(0xf2e6cf)*(1+.09f*fbm(p*24.f));}});
 P.push_back({"cinto","couro",V(-.28,.84,-.24),V(.28,1.00,.30),.0040,[](V p){float th=T.ang(p);float y=p.y-.918f-.008f*sinf(th);return smax(fabsf(T.d(p,.014f))-.0085f,fabsf(y)-.0230f,.006f)*.85f;},[](V p,V){return hex(0x7a4826)*(1+.2f*fbm(p*26.f));}});
 P.push_back({"couro","couro",V(-.22,-.01,.10),V(.22,.10,.42),.0044,[](V p){V a(fabsf(p.x),p.y,p.z);float d=ell(a,V(.100,.036,.268),V(.048,.032,.080));return smax(d,.008f-p.y,.006f);},[](V p,V){return hex(0x6f4526);}});
 // muro e porta da cidade, vistos de fora (At 7:58)
 static const float PX=.300f,PZ=-.500f;
 static auto arco=[](V p){float x=p.x-PX,y=p.y;const float w=.165f;return y>.520f?len(V(x,y-.520f,0))-w:max(fabsf(x)-w,-1.f+0*y);};
 static auto fiada=[](V p,float&t){float y=p.y/.118f;int f=(int)floorf(y);float o=(f&1)*.5f+.17f*sinf(f*2.7f);float x=p.x/.190f+o;int c=(int)floorf(x);float fy=y-f,fx_=x-c;t=hsh(f*7.3f+c*3.1f);float a=min(min(fy,1-fy)*.118f,min(fx_,1-fx_)*.190f);return a;};
 static F muro=[](V p){float t;float torre=box(p-V(-.500f,.56f,-.52f),V(.215f,.70f,.150f),.02f);float cor=box(p-V(.150f,.46f,-.60f),V(.70f,.56f,.095f),.012f);
   float am=1e9;for(int i=0;i<5;i++)am=min(am,box(p-V(-.16f+.205f*i,1.060f,-.60f),V(.060f,.070f,.090f),.010f));for(int i=0;i<3;i++)am=min(am,box(p-V(-.655f+.155f*i,1.300f,-.52f),V(.046f,.070f,.146f),.010f));
   float d=min(min(torre,cor),am);if(d>.05f)return d;d=smax(d,-max(arco(p),p.z+.0f-.3f),.010f);float a=fiada(p.z<-.66f?V(p.x,p.y,0):p,t);d+=.0060f*ss(.012f,.0f,a)-.004f*t+.007f*fbm(p*13.f,3);float ar=max(fabsf(arco(p)-.030f)-.030f,fabsf(p.z+.500f)-.018f);if(p.y>.0f)d=smin(d,ar+.004f*sinf(atan2f(p.y-.52f,p.x-PX)*22)*(p.y>.52f),.006f);d=smax(d,len(V(p.x,0,p.z))-.845f,.02f);return max(d,-p.y-.02f)*.82f;};
 P.push_back({"murox","chao",V(-.86,-.03,-.88),V(.90,1.42,-.30),.0070,muro,[](V p,V n){float t;float a=fiada(p,t);V c=mix(hex(0xb89a6a),hex(0xecd9ae),cl(.25f+.45f*t+.6f*fbm(p*V(9,9,9),4)+.15f*n.y));return c*(1-.38f*ss(.010f,.0f,a));}});
 P.push_back({"portax","madeira",V(PX-.19f,-.02,-.66),V(PX+.19f,.72,-.52),.0052,[](V p){V q=p-V(PX,.0f,-.590f);float d=max(fabsf(q.z)-.018f,arco(p)-.004f);float x=q.x/.055f;float f=x-floorf(x);d+=.006f*ss(.10f,.0f,min(f,1-f));for(int i=0;i<2;i++)d=min(d,box(q-V(0,.17f+.32f*i,.020f),V(.160f,.022f,.010f),.004f));return max(max(d,arco(p)-.004f),-p.y)*.85f;},[](V p,V){for(int i=0;i<2;i++)if(fabsf(p.y-.17f-.32f*i)<.024f&&p.z>-.574f)return hex(0x4a433e);return mix(hex(0x4e2f1b),hex(0x93623a),cl(.5f+.8f*fbm(p*V(34,6,34))));}});
 // roupas das testemunhas, dobradas em cima de uma pedra
 static const V RP(-.560f,.0f,.260f);
 P.push_back({"pedrax","chao",RP+V(-.22,-.03,-.20),RP+V(.22,.22,.20),.0050,[](V p){V q=p-RP;return max(box(rotm(V(0,.080f,0),20,3,-3).in(q),V(.150f,.082f,.120f),.055f)+.028f*fbm(p*V(9,9,9),4),-p.y-.01f)*.85f;},[](V p,V n){return mix(hex(0x9a8464),hex(0xe3d1aa),cl(.45f+.8f*fbm(p*10.f,4)+.2f*n.y));}});
 static auto capa=[](V p,int i){static const float k[3][6]={{-.010f,.176f,.0f,.170f,.052f,.135f},{.030f,.232f,.018f,.122f,.046f,.104f},{-.045f,.268f,-.012f,.098f,.040f,.082f}};M m=rotm(RP+V(k[i][0],k[i][1],k[i][2]),24+40*i,4-6*i,5*i-4);V q=m.in(p);float a=atan2f(q.z,q.x),r=len(V(q.x/k[i][3],0,q.z/k[i][5]));
   float d=ell(q,V(),V(k[i][3],k[i][4],k[i][5]));d+=(1-.38f*i)*(.0095f*sinf(a*5+q.y*14+i*2)+.0045f*sinf(a*9+i*3+r*5)+.0060f*sinf(r*13+a*2+i))*ss(.15f,.55f,r);d=smax(d,-q.y-.030f,.02f);if(i==0)for(int j=0;j<2;j++){V b=q-V(j?.105f:-.120f,-.055f,j?.112f:.060f);d=smin(d,box(b,V(.052f,.085f,.012f),.011f)+.007f*sinf(b.x*95+j*2),.035f);}return d*.75f;};
 P.push_back({"roupasx","pano",RP+V(-.25,.02,-.22),RP+V(.25,.42,.24),.0042,[](V p){return min(capa(p,0),min(capa(p,1),capa(p,2)));},[](V p,V n){int j=0;float m=1e9;for(int i=0;i<3;i++){float d=capa(p,i);if(d<m){m=d;j=i;}}static const uint32_t c[3]={0x4d6a72,0xa85a38,0xe0d2ae};return hex(c[j])*(1+.12f*fbm(p*24.f));}});
 // chão de terra e pedra, com pedrinhas
 static vector<array<float,5>>pk;if(pk.empty())for(int i=0;i<46;i++){float a=hsh(i*1.7f+2)*6.283f,r=.30f+.50f*sqrtf(hsh(i*3.3f+1));V b(r*cosf(a),.0f,r*sinf(a));if(b.z<-.34f||len(b-RP)<.20f)continue;pk.push_back({b.x,b.z,.012f+.018f*hsh(i*5.f)*hsh(i*2.f+4)+.004f,i*1.3f,hsh(i*7.f)});}
 P.push_back({"base","chao",V(-.92,-.22,-.90),V(.92,.07,.90),.0070,[](V p){float a=atan2f(p.z,p.x),r=len(V(p.x,0,p.z));float R0=.830f+.012f*sinf(5*a+2.6f)+.008f*sinf(9*a+1);float d=smax(max(r-R0,-p.y-.175f),p.y-.004f-.013f*nz(p*V(5,0,5))-.004f*nz(p*V(17,0,17)),.028f);if(p.y<-.040f)d+=.016f*fabsf(fbm(p*V(7,15,7),3));return d*.85f;},[](V p,V n){V g=mix(hex(0xa98458),hex(0xe6cfa0),cl(.5f+.8f*fbm(p*V(8,8,8),4)));g=mix(g,hex(0x9aa35a),ss(.18f,.42f,fbm(p*V(5,5,5)+V(4,0,2),3))*.55f);V t=mix(hex(0x7a5b3d),hex(0xb99468),cl(.45f+.8f*fbm(p*V(7,18,7))));return mix(t,g,ss(-.050,-.02,p.y+.012f*nz(p*20.f)));}});
 P.push_back({"chaox","chao",V(-.88,-.02,-.40),V(.88,.06,.88),.0042,[](V p){float d=1e9;for(auto&k:pk){V c(k[0],k[2]*.45f,k[1]);float l=len(p-c)-k[2]*1.3f;if(l>d)continue;d=min(d,ell(rotm(c,k[3]*50,8,5).in(p),V(),V(k[2]*1.15f,k[2]*.75f,k[2]*.9f)));}return d*.8f;},[](V p,V n){float m=1e9,t=0;for(auto&k:pk){float l=len(V(p.x-k[0],0,p.z-k[1]));if(l<m){m=l;t=k[4];}}return mix(hex(0x94805f),hex(0xe8d9b6),cl(.2f+.6f*t+.2f*n.y));}});
 string x=",\"joelho\":[0.415,-0.020,0.100],\"pedras\":1";
 x+=rigJ(bD,bE,",\"c\":[0.0,1.378,-0.012],\"cn\":[\"jcpele\",\"pisca\",\"piscac\",\"cilios\",\"sobr\",\"cabelox\",\"barbax\"]");meta=metaJ(R,H,"#4f6a3a",x.c_str());return P;}
