// Arão com as vestes de Êxodo 28, cada peça em sua malha. Camadas: 0 corpo, 1 túnica, 2 cinto, 3 manto, 4 éfode, 5 cinto do éfode, 6 mitra; 9 calções (soltos)
#include "../personagens/roupa.h"
#include <map>
Mechas cabeloLongo(int J,float r,float fim,float onda,float abre,int cam,float k,float corte,float meio);
map<string,int> camadaDe;
static const float KH=.735f;
// pé descalço, com os dedos separados; lado 1: dedão para +x
static float peA(V p,float lado){p.x*=lado;float d=cap(p,V(-.002,.036,-.002),V(.002,.027,.104),.036,.033);d=smin(d,cap(p,V(0,.10,-.004),V(0,.03,0),.036,.036),.04);d=smin(d,ell(p,V(-.002,.020,.108),V(.045,.019,.030)),.018f);
 static const float X[5]={.0275f,.0065f,-.0085f,-.0220f,-.0345f},Z[5]={.156f,.159f,.153f,.144f,.133f},Rr[5]={.0142f,.0102f,.0096f,.0090f,.0084f};
 float t=1e9;for(int i=0;i<5;i++){V a(X[i]*.94f,.0215f,Z[i]-.040f),b(X[i],.0150f+(i?.002f:0),Z[i]);t=smin(t,smin(cap(p,a,b,Rr[i]*.86f,Rr[i]*.92f),sph(p,V(X[i],Rr[i]+.002f,Z[i]),Rr[i]),.006f),.0022f);}
 d=smin(d,t,.0055f);return smax(d,-p.y+.004f,.005f);}
vector<Parte> arao(string&meta){vector<Parte>P;
 auto poe=[&](int cam,Parte q){camadaDe[q.nome]=cam;P.push_back(q);};
 static Rosto R;R.velho=.85;R.pele=hex(0xb07a55);R.labio=hex(0x9c5f52);R.iris=hex(0x4a3222);R.palp=.29;R.sorri=.85;R.maxi=1.07;R.olharx=0;R.olhary=.03;
 static M H=rotm(V(0,1.632,.036),0,3,0);
 static auto hd=[](V p){return H.in(p)*(1/KH);};
 static V oD(-.200,1.292,-.005),cD(-.352,1.050,-.005),pD(-.452,.868,.168),oE(.200,1.292,-.005),cE(.352,1.050,-.005),pE(.452,.868,.168);
 static M mD,mE;{mD.o=pD;mD.y=nor(V(-.36,-.30,.86));V z=V(.34,.86,.44);mD.z=nor(z-mD.y*dot(mD.y,z));mD.x=cross(mD.y,mD.z);mE.o=pE;mE.y=nor(V(.36,-.30,.86));z=V(-.34,.86,.44);mE.z=nor(z-mE.y*dot(mE.y,z));mE.x=cross(mE.y,mE.z);}
 static Mao fD{.20,.34,.26,.35,.05,1.0},fE{.24,.30,.24,.35,.05,1.0};
 static M pe1=rotm(V(.100,.0,.162),13,0,0),pe2=rotm(V(-.100,.0,.162),-13,0,0);
 static F pele=[](V p){float d=cabeca(hd(p),R)*KH;float a=smin(cap(p,cD,pD,.046,.033),mao(mD.in(p),fD,1),.03),b=smin(cap(p,cE,pE,.046,.033),mao(mE.in(p),fE,-1),.03);d=min(d,min(a,b));return min(d,min(peA(pe1.in(p),-1),peA(pe2.in(p),1)));};
 poe(0,{"pele","pele",V(-.66,-.01,-.30),V(.66,1.95,.42),.0042,pele,[](V p,V n){V q=hd(p);if(len(q)<.42&&q.y>-.30)return corPele(q,n,R);return R.pele*(1+.10f*fbm(p*25.f));}});
 V a0(-.34,1.40,-.1),a1(.34,1.98,.38);
 poe(0,{"pisca","pele",a0,a1,.0028,[](V p){return pisca(hd(p),R)*KH;},[](V p,V n){V c=R.pele;return V(c.x*.93f,c.y*.82f,c.z*.76f);}});
 poe(0,{"piscac","escuro",a0,a1,.0021,[](V p){return piscaC(hd(p),R)*KH;},[](V,V){return hex(0x3a2c24);}});
 poe(0,{"cilios","escuro",a0,a1,.0020,[](V p){return cilios(hd(p),R)*KH;},[](V,V){return hex(0x3a2c24);}});
 // cabelo curto e barba cheia, até a gola
 static Mechas cb=cabeloLongo(22,.0205f,-.155f,.008f,-.012f,2,.0065f,0,0);
 static Mechas bb;if(bb.c.empty()){bb.k=.0075;for(int c=0;c<4;c++){int N=c==3?9:c==2?13:21;for(int i=0;i<=N;i++){float u=2.f*i/N-1+(c==1?1.f/N:0);if(fabsf(u)>1)continue;float a=u*(c==3?34:c==2?56:84)*M_PI/180;float au=fabsf(u);V r0(.198f*sinf(a),-.182f+.205f*powf(au,2.1f)+(c==1?.030f:0),.010f+.160f*cosf(a)-.02f*au);if(c>=2)r0=V(.090f*sinf(a)*1.2f,-.166f+.012f*au-(c==3?.012f:0),.200f-.05f*au*au+(c==3?.012f:0));
    float lg=-.385f+.085f*powf(au,2.f)+.034f*hsh(i*3.7f+c*5)-(c==3?.012f:0);V t(.128f*u+.010f*sinf(i*2.f+c),lg,.178f-.075f*au+.016f*(c>=2));V m1=mix(r0,t,.33)+V(.034f*u,-.006f,.046f*(1-.5f*au)),m2=mix(r0,t,.70)+V(.034f*u,0,.034f);
    bb.c.push_back(curva({r0,m1,m2,t},.0195f,.0230f,.0060f,18,.013f,11.f+3*hsh(i*1.3f+c),i*2.1f+c));}}
   for(int s=-1;s<=1;s+=2)for(int i=0;i<5;i++){float o=i/4.f;bb.c.push_back(curva({V(s*(.006f+.004f*i),-.080f-.006f*i,.226f-.003f*i),V(s*(.045f+.008f*o),-.098f-.012f*o,.214f+.004f*o),V(s*(.090f+.014f*o),-.142f-.012f*o,.188f),V(s*(.112f+.012f*o),-.205f-.030f*o,.176f)},.0108f,.0138f,.004f,16,.004f,8,i));}
   for(int s=-1;s<=1;s+=2)for(int i=0;i<5;i++){float y=.075f-.035f*i;bb.c.push_back(curva({V(s*.212f,y,.055f-.004f*i),V(s*.216f,y-.06f,.066f),V(s*.206f,y-.13f,.075f)},.014f,.018f,.008f,8,.003f,6,i));}}
 static F cabelo=[](V p){V q=hd(p);float l=len(q-V(0,-.06f,0));if(l>.56f)return (l-.46f)*KH;float d=ell(q,V(0,.045,-.030),V(.226,.236,.240));d=smax(d,-(q.y-mix(-.15f,.205f,ss(-.10,.17,q.z))),.03);return cb.d(q,d)*KH;};
 static F barba=[](V p){V q=hd(p);float l=len(q-V(0,-.22f,.10f));if(l>.44f)return (l-.34f)*KH;float d=ell(q,V(0,-.245,.118),V(.138,.115,.080));d=smax(d,q.y+.185f,.03);return bb.d(q,d)*KH;};
 static C gris=[](V p,V n){V q=hd(p);bool B=len(q-V(0,-.22f,.10f))<.34f&&q.z>.02f;float t=(B?bb:cb).tom(q);return mix(hex(0x6f675f),hex(0xd6cec2),cl(.10f+.78f*t+.20f*n.y+(B?.10f*ss(-.05f,.10f,fabsf(q.x)):0)));};
 poe(0,{"cabelo","cabelo",V(-.34,1.40,-.30),V(.34,1.96,.32),.0042,cabelo,gris});
 poe(0,{"barba","cabelo",V(-.27,1.26,-.02),V(.27,1.80,.36),.0036,barba,gris});
 poe(0,{"sobr","cabelo",a0,a1,.0023,[](V p){return sobr(hd(p),R,.0160,.006,.010)*KH;},[](V,V){return hex(0xb9b0a5);}});
 // ---- 1 túnica de linho
 static Saia T;T.rx={{.0,.318},{.45,.262},{.93,.200},{1.15,.218},{1.28,.200},{1.36,.136},{1.42,.086}};T.rz={{.0,.284},{.45,.226},{.93,.160},{1.15,.168},{1.28,.146},{1.36,.110},{1.42,.084}};T.y0=.052;T.y1=1.415;
 T.dob=[](float th,float y){float w=th+.25f*sinf(2*th+.4f)+.15f*sinf(3*th+1.f);float b=ss(.96,.25,y);return b*(.033f*prega(w,11,.6f+y*.9f)+.013f*prega(w,19,2.f-y*1.6f))+.010f*ss(.95,1.10,y)*ss(1.34,1.2,y)*prega(w,10,y*4);};
 struct Mg{Chain c;vector<float>u;};static Mg gD,gE;auto fz=[](V o,V c,V e){Mg m;V d0=nor(c-o),d1=nor(e-c);m.c=curva({o-d0*.03f,o+(c-o)*.55f,c+(o-c)*.10f+(e-c)*.10f+V(0,0,-.004),c+(e-c)*.55f,e},.084,.070,.086,26);m.u.push_back(0);for(size_t i=1;i<m.c.p.size();i++)m.u.push_back(m.u.back()+len(m.c.p[i]-m.c.p[i-1]));return m;};
 static V eD=mix(cD,pD,.90),eE=mix(cE,pE,.90);gD=fz(oD,cD,eD);gE=fz(oE,cE,eE);
 static auto mg1=[](const Mg&m,V p,float fora,float fase,float*uo=0){float bd=1e9,U=0,r=0;V T0,O;int n=m.c.p.size();for(int i=0;i+1<n;i++){float h;float d=capt(p,m.c.p[i],m.c.p[i+1],h);if(d<bd){bd=d;U=mix(m.u[i],m.u[i+1],h);r=mix(m.c.r[i],m.c.r[i+1],h);V a=m.c.p[max(i-1,0)],b=m.c.p[i+1]-m.c.p[i],e=m.c.p[min(i+2,n-1)]-m.c.p[i+1],f=m.c.p[i]-a;T0=nor(h<.5f?mix(nor(len(f)>0?f:b),nor(b),.5f+h):mix(nor(b),nor(len(e)>0?e:b),h-.5f));O=mix(m.c.p[i],m.c.p[i+1],h);}}
   V w=p-O;V sd=nor(cross(T0,V(0,0,1))),up=cross(sd,T0);float an=atan2f(dot(w,sd),dot(w,up)+1e-6f);if(uo)*uo=U;float L=m.u.back();float g=.0052f*(sinf(U*46+sinf(an+fase)*2.2f)+.6f*sinf(U*29-sinf(an*2+fase)*1.6f))*ss(.05f,.16f,U)*(1-.8f*ss(.60f,.98f,U/L))+.0048f*prega(an,7,fase,.8f)*ss(.62f,1.f,U/L);return (bd-r-fora-g)*.85f;};
 static F mgs=[](V p){float R=1e9;for(int k=0;k<2;k++){const Mg&m=k?gE:gD;if(m.c.bb(p)>.12f){R=min(R,m.c.bb(p));continue;}V e=k?eE:eD,n=nor(e-(k?cE:cD));float ca=dot(p-e,n);float a=smax(mg1(m,p,0,k*1.7f+1),ca,.010f);a=smax(a,-max(mg1(m,p,-.013f,k*1.7f+1),-ca-.07f),.006f);R=min(R,a);}return R;};
 static F tun=[](V p){float d=T.d(p);d=smax(d,-max(T.d(p,-.022f),p.y-.16f),.01);d=smin(d,mgs(p),.035);d=smax(d,-cap(p,V(0,1.36,.004),V(0,1.60,.02),.074,.094),.010);return d;};
 static V LI=hex(0xece2cb);
 poe(1,{"tunica","linho",V(-.58,.03,-.36),V(.58,1.45,.40),.0052,tun,[](V p,V n){return LI*(1+.06f*fbm(p*22.f));}});
 // ---- 2 cinto de linho bordado, com as pontas soltas
 static F cin=[](V p){float th=T.ang(p);float y=p.y-.925f-.012f*sinf(th+.6f);float d=max(T.d(p,.020f+.0035f*sinf(y*170+sinf(th*2)*1.2f)),fabsf(y)-.046f);d=smax(d,-T.d(p,-.004),.004);V k(.070,.918,.170);d=smin(d,ell(p,k,V(.032,.034,.016)),.012);
   if(p.z>0&&p.y<.93f&&p.y>.24f){float o=T.d(p);for(int i=0;i<2;i++){float u=(.918f-p.y)/.62f,xc=.070f+(i?.085f*u+.012f*sinf(u*5):-.030f*u+.010f*sinf(u*6+1)),fim=i?.262f:.318f;float f=max(max(fabsf(o-(.0085f+.008f*(i==0)*ss(.25f,0,u)))-.0058f,fabsf(p.x-xc)-(.019f+.012f*u)),max(fim-p.y,p.y-.93f));d=smin(d,f,.005f);}}return d*.8f;};
 poe(2,{"cinto","linho",V(-.27,.22,-.24),V(.27,1.02,.36),.0044,cin,[](V p,V){return LI;}});
 // ---- 3 manto azul, sem mangas
 static Saia N;N.rx={{.25,.374},{.45,.340},{.93,.246},{1.15,.254},{1.28,.232},{1.36,.160},{1.43,.108}};N.rz={{.25,.334},{.45,.302},{.93,.206},{1.15,.206},{1.28,.178},{1.36,.134},{1.43,.104}};N.y0=.262;N.y1=1.428;
 N.dob=[](float th,float y){float w=th+.20f*sinf(2*th+1.4f)+.10f*sinf(3*th+.3f);float b=ss(1.02,.25,y);return b*(.046f*prega(w,12,.9f+y*.8f,.62f)+.012f*prega(w,18,y*1.7f))+.007f*ss(.98,1.08,y)*ss(1.33,1.2,y)*prega(w,9,1+y*3);};
 static F Mo=[](V p){float d=smin(N.d(p),min(T.d(p),cap(p,V(-.17,1.30,0),V(.17,1.30,0),.080,.080))-.016f,.03);{V q(fabsf(p.x),p.y,p.z);if(gE.c.bb(q)<.10f)d=smin(d,max(cap(q,oE-nor(cE-oE)*.03f,mix(oE,cE,.42f),.0885f,.0835f),.0f+dot(q-mix(oE,cE,.42f),nor(cE-oE)))-.0205f,.030f);}if(p.y>.80f&&p.y<1.05f)d=smin(d,min(max(T.d(p,.020f),fabsf(p.y-.925f)-.05f),ell(p,V(.070,.918,.170),V(.032,.034,.016)))-.0145f,.05f);return smax(d,N.y0-p.y,.010f);};
 // vãos dos braços e a gola tecida
 static F vb=[](V p){V q(fabsf(p.x),p.y,p.z);V n=nor(cE-oE);float c=cap(q,oE+n*.02f,cE+n*.20f,.118f,.150f);return smax(c,.056f+.10f*fabsf(q.z)-dot(q-oE,n),.010f);};
 static F gol=[](V p){return cap(p,V(0,1.355,.010),V(0,1.60,.030),.090,.112);};
 static F man=[](V p){float o=Mo(p);float d=smax(o,-(o+.0125f),.003f);d=smax(d,-vb(p),.008);d=smax(d,-gol(p),.008);return d;};
 static F manB=[](V p){float o=Mo(p);float a=fabsf(gol(p)-.012f)-.0125f;float b=fabsf(vb(p)-.0085f)-.0085f;float c=p.y<.4f?fabsf(p.y-N.y0-.012f)-.012f:1.f;float f=min(a,min(b,c));return smax(smax(o-.0045f,-(o+.017f),.003f),f,.004f);};
 static V AZ=hex(0x2348a6);
 poe(3,{"manto","azul",V(-.42,.23,-.38),V(.42,1.47,.38),.0052,man,[](V p,V n){return AZ*(1+.10f*fbm(p*20.f));}});
 poe(3,{"mantob","azul",V(-.42,.23,-.38),V(.42,1.47,.38),.0042,manB,[](V p,V n){return hex(0x18347c)*(1+.14f*sinf((p.x+p.y+p.z)*420));}});
 // ---- 4 éfode: frente e costas, com ombreiras
 static F Eo=[](V p){float d=N.d(p,.016f);return smin(d,min(Mo(p),1e9f)-.0145f,.018f);};
 static F Ereg=[](V p){float th=N.ang(p);float a=fabsf(th),r=.235f;float f=(a-1.13f)*r,b=((M_PI-a)-1.05f)*r;float lat=min(f,b);float ax=fabsf(p.x);float top=p.z>0?1.225f+.10f*ax:1.250f+.05f*ax;float cor=max(max(lat,p.y-top),.585f-p.y);cor=smax(cor,-(vb(p)-.020f),.012f);float al=max(max(fabsf(ax-(.140f+.06f*max(0.f,1.30f-p.y)))-.047f,1.14f-p.y),-(1.0f));return smin(cor,al,.030f);};
 static F ef=[](V p){float o=Eo(p);float d=smax(o,-(o+.0125f),.003f);return smax(d,Ereg(p),.007f);};
 static F efB=[](V p){float o=Eo(p);float g=fabsf(Ereg(p)+.0085f)-.0085f;return smax(smax(o-.0042f,-(o+.0165f),.003f),g,.0035f);};
 poe(4,{"efode","obra",V(-.36,.56,-.34),V(.36,1.46,.36),.0046,ef,[](V p,V n){return V(1,1,1);}});
 poe(4,{"efodeb","ouro",V(-.36,.56,-.34),V(.36,1.46,.36),.0036,efB,[](V p,V){return hex(0xe2ab3e)*(1+.18f*sinf((p.x*1.3f+p.y+p.z*.7f)*560));}});
 // ---- 5 cinto do éfode, da mesma obra
 static F Eo2=[](V p){return min(Eo(p),Mo(p)-.012f);};
 static F ecin=[](V p){float th=N.ang(p);float y=p.y-.930f-.006f*sinf(th+.4f);float o=Eo2(p);float d=max(smax(o-.013f-.0030f*sinf(y*150),-(o-.001f),.004f),fabsf(y)-.041f);V k(-.052,.925,.262);d=smin(d,ell(p,k,V(.030,.034,.020)),.010);
   if(p.z>0&&p.y<.94f&&p.y>.60f){for(int i=0;i<2;i++){float u=(.925f-p.y)/.24f,xc=-.052f+(i?.055f*u:-.040f*u),fim=i?.690f:.662f;float f=max(max(fabsf(o-(-.0f+.0235f+.006f*(i==0)))-.0062f,fabsf(p.x-xc)-(.018f+.012f*u)),max(fim-p.y,p.y-.935f));d=smin(d,f,.005f);}}return d*.8f;};
 poe(5,{"ecinto","obra2",V(-.36,.60,-.34),V(.36,1.02,.40),.0042,ecin,[](V p,V){return V(1,1,1);}});
 // ---- 6 mitra: faixa de linho enrolada
 static F mit=[](V p){V q=hd(p);if(len(q-V(0,.2f,-.02f))>.46f)return (len(q-V(0,.2f,-.02f))-.38f)*KH;float d=ell(q,V(0,.165,-.022),V(.232,.205,.238));d=smax(d,.098f-q.y,.02);static const float Y[8]={.146,.176,.213,.252,.287,.317,.339,.352},RR[8]={.236,.247,.246,.230,.200,.158,.108,.055},tx[8]={0,7,-8,9,-10,9,-7,4},tz[8]={0,-6,7,-7,8,-8,6,0};
   for(int i=0;i<8;i++){static M w[8];static bool ok=false;if(!ok){for(int j=0;j<8;j++)w[j]=rotm(V(0,Y[j],-.022),0,tx[j],tz[j]);ok=true;}V u=w[i].in(q);float an=atan2f(u.x,u.z);float e=tor(V(u.x,u.y*1.12f,u.z*.985f),RR[i],.043f-.0022f*i+.003f*sinf(an*3+i));e+=.0022f*sinf(u.y*230+an*5+i);d=smin(d,e,.007);}return d*KH*.9f;};
 poe(6,{"mitra","linho",V(-.30,1.68,-.30),V(.30,2.02,.32),.0040,mit,[](V p,V n){return hex(0xf3ecdc)*(1+.05f*fbm(p*24.f));}});
 // ---- calções, só para mostrar em separado
 static F cal=[](V p){V q(fabsf(p.x),p.y,p.z);float th=atan2f(p.x,p.z);auto per=[&](V a,V b,float r0,float r1){V s(a.x,a.y*1.f,a.z*1.12f),e(b.x,b.y,b.z*1.12f);return cap(s,e,V(b.x+.018f,.52f,0),r0,r1);};(void)per;float qd=ell(p,V(0,.90,0),V(.205,.20,.170));float pn=cap(V(q.x,q.y,q.z*1.06f),V(.088,.84,0),V(.112,.42,.0),.118,.122)+.006f*sinf(th*9+p.y*9)*ss(.80,.55,p.y);float d=smin(qd,pn,.05);d=smax(d,p.y-1.0f,.006);d=smax(d,.520f-p.y,.008);float in=d+.015f;d=smax(d,-max(in,-(p.y>.8f?1.0f-p.y-.0f:1.f)*0+in),.003);
   float fx=max(fabsf(p.y-.975f)-.024f,fabsf(smin(qd,pn,.05)-.004f)-.008f);return min(d,fx)*.9f;};
 poe(9,{"calcoes","linho",V(-.27,.48,-.24),V(.27,1.03,.24),.0048,cal,[](V p,V){return LI*(1+.05f*fbm(p*22.f));}});
 // ---- medidas para as peças feitas no app: barra do manto, plano do peito, ombros e testa
 string s="{";char b[400];auto add=[&](const char*f,auto...a){snprintf(b,400,f,a...);s+=b;};
 V o1=H.o+(H.x*OE(-1).x+H.y*OE(-1).y+H.z*OE(-1).z)*KH,o2=H.o+(H.x*OE(1).x+H.y*OE(1).y+H.z*OE(1).z)*KH;add("\"olhos\":[[%f,%f,%f],[%f,%f,%f]],\"r\":%f,\"frente\":[%f,%f,%f],\"cima\":[%f,%f,%f],\"iris\":\"#50382a\",\"olhar\":[%f,%f]",o1.x,o1.y,o1.z,o2.x,o2.y,o2.z,RO*KH,H.z.x,H.z.y,H.z.z,H.y.x,H.y.y,H.y.z,R.olharx,R.olhary);
 auto raio=[&](F f,V o,V d,float t1){float t=t1;for(int i=0;i<4000&&t>0;i++){float q=f(o+d*t);if(q<.0004f)return t;t-=max(q*.5f,.0006f);}return 0.f;};
 {const int n=720;vector<V>q(n+1);vector<float>L(n+1,0);F fo=Mo;for(int i=0;i<=n;i++){float a=i*2*M_PI/n;V d(sinf(a),0,cosf(a));q[i]=V(0,N.y0+.012f,0)+d*raio(fo,V(0,N.y0+.012f,0),d,.6f);if(i)L[i]=L[i-1]+len(q[i]-q[i-1]);}s+=",\"barra\":[";for(int k=0;k<72;k++){float l=L[n]*k/72;int i=0;while(L[i+1]<l)i++;float t=(l-L[i])/(L[i+1]-L[i]);V u=mix(q[i],q[i+1],t),tg=nor(q[i+1]-q[i]);add("%s[%.4f,%.4f,%.4f]",k?",":"",u.x,u.z,atan2f(-tg.z,tg.x));}add("],\"by\":%f,\"per\":%f",N.y0,L[n]);}
 auto fr=[&](F f,float x,float y){V o(x,y,0);return raio(f,o,V(0,0,1),.6f);};auto ci=[&](F f,float x,float z){V o(x,1.2,z);return 1.2f+raio(f,o,V(0,1,0),.4f);};
 F esup=[](V p){return min(ef(p),efB(p));};
 s+=",\"peito\":[";bool pr=true;for(float y=.96;y<1.27;y+=.03)for(float x:{0.f,.06f,.12f}){add("%s[%.3f,%.3f,%.4f]",pr?"":",",x,y,fr(Eo2,x,y));pr=false;}s+="]";
 add(",\"ombro\":[%.4f,%.4f,%.4f]",ci(esup,.140,-.03),ci(esup,.140,.0),ci(esup,.140,.03));add(",\"ombrox\":[%.4f,%.4f]",ci(esup,.115,.0),ci(esup,.165,.0));
 s+=",\"testa\":[";pr=true;for(int i=-6;i<=6;i++)for(float y:{1.752f,1.772f,1.792f}){float a=i*.13f;V o(0,y,.02);V d(sinf(a),0,cosf(a));float t=raio(mit,o,d,.45f);add("%s[%.4f,%.4f,%.4f]",pr?"":",",a,y,t);pr=false;}s+="]}";meta=s;return P;}
