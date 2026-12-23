#include "boneco.h"
#include <array>
// Lázaro: "o que estava morto saiu, com as mãos e os pés atados, e seu rosto envolto em um lenço" (Jo 11:44). Jesus não é desenhado: a ordem fica no versículo
// As faixas são uma peça só ("faixaz"), enrolada em volta do corpo inteiro; a página as solta em quatro rolos ("faixa": [passo da volta, balanço, alturas dos rolos])
static const float PZ_=.078f,BZ_=.020f;
static float helz(V p){float a=atan2f(p.x,p.z)+(float)M_PI;return (p.y+BZ_*sinf(a+p.y*2.5f))/PZ_+a/(2*(float)M_PI);}
vector<Parte> lazaro(string&meta){vector<Parte>P;
 static Rosto R;R.velho=.10;R.pele=hex(0xba8259);R.labio=hex(0xa85a4a);R.iris=hex(0x3f2f1b);R.palp=.165;R.sorri=1.35;R.maxi=1.04;R.olharx=.0;R.olhary=.0;
 static M H=rotm(V(.0,1.640,.034),0,1,0);
 // braços cruzados na frente, presos pelas faixas
 static V oD(-.196,1.268,.0),cD(-.300,1.060,.055),pD(-.105,1.010,.205);static V oE(.196,1.268,.0),cE(.300,1.060,.055),pE(.105,1.075,.232);
 static Br bD{oD,cD,pD,maoCima(pD,V(.96,.10,.06),V(.05,.02,-1)),{.10,.14,.10,.12,.03,1.03},1},bE{oE,cE,pE,maoCima(pE,V(-.96,.10,.06),V(-.05,.02,-1)),{.10,.14,.10,.12,.03,1.03},-1};
 static M pe1=rotm(V(.066,.002,.030),5,0,0),pe2=rotm(V(-.066,.002,.030),-5,0,0);
 static F pele=[](V p){return cabeca(H.in(p),R);};static C cp=[](V p,V n){V q=H.in(p);if(len(q)<.42&&q.y>-.30)return corPele(q,n,R);return R.pele*(1+.07f*fbm(p*25.f));};
 P.push_back({"jcpele","pele",V(-.34,1.26,-.32),V(.34,1.96,.40),.0042,[](V p){return smax(pele(p),1.335f-p.y,.02f);},cp});
 P.push_back({"pele","pele",V(-.24,-.01,-.18),V(.24,1.50,.24),.0050,[](V p){float d=smin(ell(p,V(0,1.17,.0),V(.172,.17,.120)),cap(p,V(0,1.29,-.012),V(0,1.415,-.012),.068f,.064f),.06f);for(int k=0;k<2;k++){const M&m=k?pe1:pe2;V t=m.out(V(0,.085,-.002));d=min(d,smin(cap(p,t,t+V(0,.10,0),.040f,.044f),pe(m.in(p)),.03));}return d;},cp});
 olhosP(P,R,H,0x17100b,0x1f140d,.0150,.012,.014);
 P.push_back({"risoc","escuro",V(-.4,1.3,-.1),V(.4,1.95,.42),.0026,[](V p){V q=H.in(p);float d=1e9;for(int s=-1;s<=1;s+=2){V e=q-OE(s);e.x*=s;float r=RO+.0075f;auto L=[&](float t){float x=t*r*.90f,y=.006f-7.5f*x*x;return V(x,y,sqrtf(max(r*r-x*x-y*y,0.f)));};V a=L(-.92);for(int i=1;i<=8;i++){V b=L(-.92+1.84*i/8);d=min(d,cap(e,a,b,.0050f,.0050f));a=b;}}return d;},[](V,V){return hex(0x17100b);}});
 // cabelo preto, curto, e barba curta
 static Mechas cb,bb;if(cb.c.empty()){cb.k=.0070f;auto pt=[](float g,float y,float o){g*=(float)M_PI/180;float yy=cl((y-.035f)/.232f,-1,1);float ra=y<.035f?1:sqrtf(1-yy*yy);return V(sinf(g)*(.222f*ra+o),y,-.02f+cosf(g)*(.232f*ra+o));};
   for(int c=0;c<3;c++)for(int i=0;i<27;i++){float g=-180+360.f*(i+.5f*(c&1))/27;float ag=fabsf(g);float o=.001f+.003f*c+.003f*hsh(i*3.3f+c*17);float fim=(ag<62?mix(.158f,.120f,ag/62):mix(.040f,-.112f,ss(74,125,ag)))+.026f*hsh(i*5.1f+c*3)+.024f*(2-c);if(ag>=62&&ag<78)fim=.055f;cb.c.push_back(curva({pt(g*.7f,.262f,.001f),pt(g*.95f,.225f,o),pt(g+3*sinf(i*3.f),mix(fim,.225f,.45f),o+.006f),pt(g+7*sinf(i*2.f),fim,o+.004f)},.0150f,.0185f,.0050f,18,.007f,9.f+3*hsh(i*2.2f+c),i*1.9f+c*2));}
   bb.k=.0065f;for(int c=0;c<3;c++){int N=c==2?10:20;for(int i=0;i<=N;i++){float u=2.f*i/N-1+(c==1?1.f/N:0);if(fabsf(u)>1)continue;float a=u*(c==2?46:85)*M_PI/180;float au=fabsf(u);V r0(.194f*sinf(a),-.184f+.225f*powf(au,3.0f)+(c==1?.004f:0),.010f+.160f*cosf(a)-.02f*au);if(c==2)r0=V(.080f*sinf(a)*1.2f,-.166f+.012f*au,.198f-.05f*au*au);
     float lg=-.262f+.10f*powf(au,1.6f)+.020f*hsh(i*3.7f+c*5);V t(.112f*u,lg,.158f-.045f*au+.010f*(c==2));V m1=mix(r0,t,.36)+V(.018f*u,0,.022f*(1-.5f*au)),m2=mix(r0,t,.72)+V(.016f*u,0,.014f);bb.c.push_back(curva({r0,m1,m2,t},.0160f,.0170f,.0050f,14,.005f,9.f+3*hsh(i*1.3f+c),i*2.1f+c));}}
   for(int s=-1;s<=1;s+=2)for(int i=0;i<6;i++){float o=i/5.f;bb.c.push_back(curva({V(s*(.206f-.004f*o),.050f-.030f*o,.030f+.040f*o),V(s*(.207f-.006f*o),-.030f-.020f*o,.044f+.040f*o),V(s*(.188f-.014f*o),-.105f-.012f*o,.062f+.038f*o),V(s*(.146f-.022f*o),-.190f-.012f*o,.078f+.034f*o)},.0115f,.0150f,.0100f,14,.004f,8,i*1.7f));}
   for(int s=-1;s<=1;s+=2)for(int i=0;i<5;i++){float o=i/4.f;bb.c.push_back(curva({V(s*(.006f+.004f*i),-.080f-.004f*i,.227f-.003f*i),V(s*(.044f+.006f*o),-.082f-.010f*o,.218f+.003f*o),V(s*(.082f+.012f*o),-.088f-.010f*o,.194f),V(s*(.120f+.013f*o),-.156f-.028f*o,.168f)},.0082f,.0108f,.0070f,14,.003f,8,i));}}
 static F cabelo=[](V p){V q=H.in(p);if(len(q)>.44f)return len(q)-.38f;float d=ell(q,V(0,.045,-.030),V(.226,.235,.236));d=smax(d,-(q.y-mix(-.130f,.182f,ss(-.10,.18,q.z))),.03);return cb.d(q,d);};
 static F barba=[](V p){V q=H.in(p);float l=len(q-V(0,-.16f,.09f));if(l>.40f)return l-.32f;float d=ell(q,V(0,-.200,.108),V(.130,.070,.072));d=smax(d,q.y+.178f,.03);return bb.d(q,d);};
 static C cas=[](V p,V n){V q=H.in(p);bool b=q.z>.0f&&q.y<.06f;float t=b?bb.tom(q):cb.tom(q);return mix(hex(0x120c09),hex(0x4a3324),cl(.08f+.44f*t+.36f*n.y));};
 P.push_back({"cabeloz","cabelo",V(-.34,1.38,-.34),V(.34,2.00,.34),.0044,cabelo,cas});
 P.push_back({"barbaz","cabelo",V(-.34,1.28,-.06),V(.34,1.82,.38),.0040,barba,cas});
 // túnica verde-clara, comprida
 static Saia T;T.rx={{.05,.214},{.35,.206},{.65,.200},{.92,.178},{1.10,.206},{1.24,.202},{1.32,.150},{1.385,.100}};T.rz={{.05,.196},{.35,.184},{.65,.176},{.92,.146},{1.10,.162},{1.24,.146},{1.32,.118},{1.385,.095}};T.y0=.048;T.y1=1.372;
 T.dob=[](float th,float y){float w=th+.24f*sinf(2*th+2.4f)+.13f*sinf(3*th+1.2f);return ss(.93,.40,y)*(.017f*prega(w,10,.4f+y*1.1f)+.007f*prega(w,17,1.f-y*2.f))+.006f*ss(.95,1.08,y)*ss(1.31,1.18,y)*prega(w,10,y*4);};
 static auto gol=[](V p){V g(p.x,(p.y-1.380f)*.85f,p.z-.050f);return len(g)-.090f;};
 static F tun=[](V p){float d=T.d(p);d=smax(d,-max(T.d(p,-.024f),p.y-.20f),.01);d=smax(d,-max(gol(p),-(T.d(p)+.055f)),.010f);for(int s=-1;s<=1;s+=2)d=smin(d,sph(p,V(s*.186f,1.260f,0),.0755f),.04f);return d;};
 static C ct=[](V p,V n){return hex(0x6f9a72)*(1+.10f*fbm(p*22.f));};static C cr=[](V,V){return hex(0xf3e4bd);};
 P.push_back({"tunicaz","pano",V(-.32,.02,-.28),V(.32,1.44,.30),.0052,tun,ct});
 P.push_back({"debruz","pano",V(-.32,.02,-.28),V(.32,1.44,.30),.0040,[](V p){float f=1e9;if(p.y<.30f){f=min(fabsf(p.y-.098f)-.0125f,fabsf(p.y-.132f)-.0042f);}if(p.y>1.2f)f=min(f,fabsf(gol(p)-.011f)-.0085f);return max(fabsf(tun(p))-.0050f,f);},cr});
 for(int k=0;k<2;k++){static Br*B[2]={&bD,&bE};string l=k?"e":"d";float x=k?1:-1;V a(x>0?-.16:-.46,.88,-.14),b(x>0?.46:.16,1.42,.36);
  P.push_back({"js"+l+"p","pele",a,b,.0042,[k](V p){return peleS(p,*B[k],.96f);},cp});P.push_back({"ja"+l+"p","pele",a,b,.0036,[k](V p){return peleA(p,*B[k],.96f);},[](V p,V n){return R.pele;}});
  P.push_back({"js"+l+"m","pano",a,b,.0048,[k](V p){return mangaO(p,*B[k],.74f,.0800f,.0780f,.005f,k*2+1.f);},ct});
  P.push_back({"js"+l+"b","pano",a,b,.0040,[k](V p){return max(fabsf(mangaO(p,*B[k],.74f,.0800f,.0780f,.005f,k*2+1.f))-.0050f,fabsf(cortO(p,*B[k],.74f)+.019f)-.0090f);},cr});}
 // faixas de linho em volta de tudo
 static auto alma=[](V p){float d=T.d(p,.004f);d=smin(d,cap(p,V(0,.070,.010),V(0,.058,.185),.092f,.076f),.06f);for(int k=0;k<2;k++){const Br&b=k?bE:bD;float s=k?1:-1;d=smin(d,sph(p,V(s*.186f,1.260f,0),.082f),.05f);V pm=palmaB(b);d=smin(d,smin(cap(p,b.o,b.c,.086f,.082f),smin(cap(p,b.c,b.w,.076f,.056f),cap(p,b.w,b.m.out(V(.012f*s,.150f,.0)),.074f,.060f),.03f),.04f),.05f);}
   d=smin(d,cap(p,V(0,1.30,-.012),V(0,1.46,-.006),.096f,.100f),.07f);V q=H.in(p);float h=ell(q,V(0,.040,-.022),V(.264,.264,.272));h=smin(h,ell(q,V(0,-.140,.045),V(.226,.150,.200)),.08f);h=smin(h,sph(q,V(0,-.060,.240),.050f),.06f);h=smin(h,ell(q,V(0,-.110,-.095),V(.200,.120,.165)),.06f);return smin(d,h,.05f);};
 static auto vao=[](V p){V q=H.in(p);float g=smax(fabsf(q.x)-.172f-.012f*sinf(q.y*40),fabsf(q.y-.030f+.012f*sinf(q.x*9))-.062f,.03f);return max(g,.05f-q.z);};
 static F fai=[](V p){float d=alma(p);if(d>.06f)return d-.02f;float s=helz(p),f=s-floorf(s),k=floorf(s);float a=atan2f(p.x,p.z);float o=.0110f+.0068f*ss(0,.10f,f)*(1-.62f*f)+.0016f*sinf(a*7+k*2.3f)*ss(.0f,.2f,f)+.0009f*nz(V(a*9,p.y*150,k));d=(d-o)*.86f;return smax(d,-vao(p),.012f);};
 P.push_back({"faixaz","faixa",V(-.44,-.012,-.36),V(.44,1.98,.42),.0050,[](V p){return smax(fai(p),.004f-p.y,.006f);},[](V p,V n){float s=helz(p),f=s-floorf(s),k=floorf(s);float a=atan2f(p.x,p.z);V c=mix(hex(0xc4ab78),hex(0xecdcb2),cl(.45f+.45f*hsh(k*3.1f)+.35f*fbm(V(a*4,p.y*60,k),3)));c=c*(1-.30f*ss(.10f,.0f,f)-.16f*ss(.90f,1.f,f));return c*(1-.05f*(sinf(p.y*900)*.5f+.5f));}});
 // caverna, com a pedra tirada da entrada (Jo 11:38-41)
 static const float PX=-.250f,PZ=-.400f;
 static vector<array<float,8>>rc;if(rc.empty()){float a[][6]={{.36,.30,-.60,.38,.36,.20},{.30,.76,-.64,.42,.34,.20},{-.10,1.06,-.64,.50,.30,.20},{-.66,.36,-.54,.18,.44,.18},{-.60,.86,-.58,.26,.34,.18},{.12,1.30,-.64,.32,.20,.16},{.62,.18,-.50,.20,.24,.18},{-.36,1.18,-.60,.30,.24,.18},{.56,.56,-.60,.24,.26,.18}};int i=0;for(auto&k:a){rc.push_back({k[0],k[1],k[2],k[3],k[4],k[5],(float)(14*sinf(i*2.9f)),i*1.7f+4});i++;}}
 static auto arco=[](V p){float x=p.x-PX,y=p.y;float w=.205f+.012f*sinf(y*9+2)+.010f*sinf(y*17);return y>.700f?len(V(x,(y-.700f)*.82f,0))-w:max(fabsf(x)-w,.020f-y);};
 static F rocha=[](V p){float d=box(p-V(-.02f,.42f,-.63f),V(.72f,.44f,.21f),.10f);for(auto&k:rc){V c(k[0],k[1],k[2]+.05f);V h(k[3],k[4],k[5]);float l=len(p-c)-max(h.x,h.y);if(l>d+.05f)continue;d=smin(d,box(rotm(c,k[6],7*sinf(k[7]*3),7*sinf(k[7]*5)).in(p),h,min(h.x,h.z)*.60f)*.9f,.055f);}
   d+=.055f*fbm(p*V(5,6,5)+V(7,4,1),4)+.012f*fbm(p*V(15,30,15),3);if(arco(p)<.12f)d=smin(d,smax(max(arco(p)-.095f-.018f*fbm(p*11.f),p.z-PZ-.015f),-.75f-p.z,.012f),.03f);d=smax(d,len(V(p.x,0,p.z+.02f))-.850f+.02f*nz(p*6.f),.07f);d=smax(d,-max(arco(p),max(len(V(p.x,0,p.z+.02f))-.760f,-.72f-p.z)),.012f);return max(d,-p.y-.02f)*.8f;};
 P.push_back({"rochaz","chao",V(-.92,-.03,-.92),V(.92,1.70,-.10),.0080,rocha,[](V p,V n){float in=ss(.012f,-.012f,arco(p))*ss(PZ+.02f,PZ-.10f,p.z)*ss(.800f,.775f,len(V(p.x,0,p.z+.02f)));V c=mix(hex(0x857a6d),hex(0xd6cbb8),cl(.42f+.75f*fbm(p*V(7,14,7),4)+.25f*n.y));c=mix(c,hex(0x6f8a45),ss(.55f,.95f,n.y)*ss(-.15f,.3f,nz(p*7.f))*.8f);return mix(c,hex(0x231b17),in*.92f);}});
 static M PR=rotm(V(.530f,.236f,-.130f),-24,-10,8);
 P.push_back({"pedraz","chao",V(.16,-.03,-.50),V(.94,.62,.24),.0056,[](V p){V q=PR.in(p);float d=box(q,V(.232f,.240f,.095f),.092f);d+=.040f*fbm(p*V(6,6,6)+V(2,9,4),4)+.008f*fbm(p*22.f,3);d=smax(d,len(V(p.x,0,p.z))-.815f,.03f);return max(d,-p.y-.02f)*.82f;},[](V p,V n){return mix(hex(0x8f8374),hex(0xe0d5c0),cl(.42f+.8f*fbm(p*V(9,9,9),4)+.25f*n.y));}});
 P.push_back({"base","chao",V(-.92,-.22,-.92),V(.92,.07,.90),.0070,[](V p){float a=atan2f(p.z+.02f,p.x),r=len(V(p.x,0,p.z+.02f));float R0=.830f+.012f*sinf(5*a+1.6f)+.008f*sinf(9*a+4);float d=smax(max(r-R0,-p.y-.175f),p.y-.004f-.012f*nz(p*V(5,0,5)),.030f);if(p.y<-.040f)d+=.014f*fabsf(fbm(p*V(8,13,8),3));return d*.85f;},[](V p,V n){float cam=ss(.30f,.14f,fabsf(p.x+.16f*(-p.z)*1.6f-.02f+.04f*nz(p*8.f)));V g=mix(hex(0x6d8240),hex(0xb3bf68),cl(.5f+.8f*fbm(p*V(9,9,9))));V c=mix(hex(0xb09468),hex(0xe2cfa6),cl(.5f+.8f*fbm(p*V(12,12,12))));g=mix(g,c,cam);V t=mix(hex(0x75573b),hex(0xb08a60),cl(.45f+.8f*fbm(p*V(7,14,7))));return mix(t,g,ss(-.050,-.02,p.y+.012f*nz(p*20.f)));}});
 static vector<Chain>ca;if(ca.empty())for(int i=0;i<44;i++){float a=hsh(i*1.9f+3)*6.283f,r=.42f+.36f*hsh(i*3.3f+2);V b(r*cosf(a),.0f,r*sinf(a)-.02f);if(b.z<-.26f||fabsf(b.x)<.24f||(b.x>.26f&&b.z<.06f))continue;for(int j=0;j<5;j++){float g=j*1.4f+i;V t=b+V(.034f*cosf(g),.055f+.050f*hsh(i*5.f+j),.034f*sinf(g));ca.push_back(curva({b,mix(b,t,.5f)+V(0,.010f,0),t},.0070,.0055,.0018,4));}}
 P.push_back({"capim","chao",V(-.86,-.01,-.42),V(.86,.14,.82),.0036,[](V p){float d=1e9;for(auto&c:ca){float b=c.bb(p);if(b<d)d=min(d,max(b,0.f)>.03f?b:c.d(p));}return d;},[](V p,V){return mix(hex(0x5d7a30),hex(0xb7c867),cl(p.y*9.f+.25f*nz(p*40.f)));}});
 char b_[400];snprintf(b_,400,",\"faixa\":[%f,%f],\"entrada\":[%f,0.0,-0.170]",PZ_,BZ_,-.150f);string x=b_;
 x+=rigJ(bD,bE,",\"c\":[0.0,1.368,-0.012],\"cn\":[\"jcpele\",\"pisca\",\"piscac\",\"cilios\",\"sobr\",\"risoc\",\"cabeloz\",\"barbaz\"]");meta=metaJ(R,H,"#3f2f1b",x.c_str());return P;}
