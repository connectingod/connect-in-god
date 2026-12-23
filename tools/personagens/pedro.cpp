#include "boneco.h"
#include <array>
// Pedro: desce do barco e anda sobre as águas; com medo do vento, começa a afundar e é socorrido (Mt 14:28-32). Jesus não é desenhado
// Braços, pernas e cabeça giram nas juntas (boneco.h); a página o põe dentro do barco e balança o barco e o mar
vector<Parte> pedro(string&meta){vector<Parte>P;
 static Rosto R;R.velho=.42;R.pele=hex(0xb47a50);R.labio=hex(0xa15c4a);R.iris=hex(0x4a3a22);R.palp=.17;R.sorri=1.50;R.maxi=1.10;R.olharx=.10;R.olhary=.0;
 static M H=rotm(V(-.004,1.682,.030),6,-1,-2);
 // direita: estendida, pedindo para ir; esquerda: no peito
 static V oD(-.226,1.300,.0),cD(-.398,1.150,.120),pD(-.380,1.255,.350);static V oE(.226,1.300,.0),cE(.382,1.085,.050),pE(.170,1.140,.200);
 static Br bD{oD,cD,pD,maoCima(pD,V(.06,.50,.86),V(.25,.82,-.50)),{.08,.14,.10,.06,.09,1.14},1},bE{oE,cE,pE,maoCima(pE,V(-.93,.32,.02),V(-.06,-.10,-1)),{.14,.18,.14,.12,.06,1.14},-1};
 static M pe1=rotm(V(.140,.030,.030),14,0,0),pe2=rotm(V(-.140,.030,.030),-14,0,0);
 static C corM=[](V p,V n){V c=R.pele;return mix(c,V(c.x*1.02,c.y*.72,c.z*.62),max(ss(.085,.03,len(p-cE)),ss(.085,.03,len(p-cD)))*.35f)*(1+.08f*fbm(p*25.f));};
 static F tronc=[](V p){return smin(ell(p,V(0,1.20,.0),V(.200,.20,.138)),cap(p,V(0,1.34,-.012),V(0,1.46,-.012),.078f,.074f),.06f);};
 static F pele=[](V p){return cabeca(H.in(p),R);};
 P.push_back({"jcpele","pele",V(-.36,1.30,-.32),V(.36,2.0,.40),.0042,[](V p){return smax(pele(p),1.375f-p.y,.02f);},[](V p,V n){V q=H.in(p);return corPele(q,n,R);}});
 P.push_back({"pele","pele",V(-.26,1.02,-.20),V(.26,1.56,.22),.0050,tronc,corM});
 for(int k=0;k<2;k++){static Br*B[2]={&bD,&bE};string l=k?"e":"d";float x=k?1:-1;V a(x>0?.06:-.56,.96,-.14),b(x>0?.56:-.10,1.44,.56);P.push_back({"js"+l+"p","pele",a,b,.0042,[k](V p){return peleS(p,*B[k],1.12f);},corM});P.push_back({"ja"+l+"p","pele",a,b,.0038,[k](V p){return peleA(p,*B[k],1.12f);},corM});
  P.push_back({"jp"+l+"p","pele",V(x>0?.02:-.26,-.01,-.14),V(x>0?.26:-.02,.66,.24),.0042,[k](V p){const M&m=k?pe1:pe2;float s=k?1:-1;V t=m.out(V(0,.085,-.002)),j(s*.126f,.60f,.0f);float a=cap(p,j,t,.078f,.045f);a=smin(a,ell(p,mix(j,t,.42f)+V(0,0,-.030),V(.058,.115,.058)),.03);return smin(a,pe(m.in(p)),.03);},corM});}
 olhosP(P,R,H,0x20150f,0x5a5048,.0155,.018,.018);
 // cabelo crespo e barba curta, grisalhos
 static Cachos cb,bb;if(cb.c.empty()){const int N=300;for(int i=0;i<N;i++){float y=1-2*(i+.5f)/N,r=sqrtf(1-y*y),a=i*2.399963f;V n(r*cosf(a),y,r*sinf(a));V c=V(0,.035,-.022)+V(n.x*.226,n.y*.236,n.z*.236);float lim=n.z>-.05f?mix(-.035f,.158f,ss(-.05,.30,n.z)):-.200f;if(c.y<lim)continue;if(fabsf(c.x)>.180&&fabsf(c.z+.01)<.060&&c.y<.060)continue;cb.poe(c+n*(.010f*hsh(i*7.7f)),n,.0300f+.010f*hsh(i*3.1f));}
   for(int f=0;f<5;f++)for(int i=0;i<=12;i++){float u=(i+.5f*(f&1))/6.f-1;if(fabsf(u)>1)continue;float au=fabsf(u);float a=u*(86-6*f)*M_PI/180;float y=-.180f+.225f*powf(au,2.6f)-.030f*f*(1-.45f*au);float x=(.198f-.009f*f)*sinf(a),z=.012f+(.164f-.002f*f)*cosf(a)-.02f*au;bb.poe(V(x,y,z),V(sinf(a),-.1f,cosf(a)),.0270f-.0006f*f+.004f*hsh(i*3.f+f));}
   for(int i=0;i<5;i++){float u=(i-2)/2.f;bb.poe(V(.052f*u,-.178f-.004f*fabsf(u),.198f-.012f*u*u),V(u*.3f,-.2f,1),.0205f);}for(int s=-1;s<=1;s+=2)for(int i=0;i<10;i++)bb.poe(V(s*(.207f-.002f*i),.075f-.026f*i,.040f+.006f*i+.008f*(i&1)),V(s,0,.35),.0205f+.0010f*i);bb.vol=.0046f;bb.gira=190;cb.vol=.0052f;}
 static Mechas bg;if(bg.c.empty()){bg.k=.006;for(int s=-1;s<=1;s+=2)for(int i=0;i<5;i++){float o=i/4.f;bg.c.push_back(curva({V(s*(.005f+.004f*i),-.080f-.004f*i,.227f-.003f*i),V(s*(.045f+.006f*o),-.082f-.010f*o,.218f+.003f*o),V(s*(.084f+.012f*o),-.092f-.012f*o,.196f),V(s*(.118f+.012f*o),-.160f-.026f*o,.170f)},.0092f,.0120f,.0065f,16,.003f,8,i));}}
 static F cabelo=[](V p){V q=H.in(p);if(len(q)>.42f)return len(q)-.36f;float d=ell(q,V(0,.045,-.030),V(.224,.234,.236));d=smax(d,-(q.y-mix(-.18f,.190f,ss(-.10,.18,q.z))),.03);return cb.d(q,d);};
 static F barba=[](V p){V q=H.in(p);float l=len(q-V(0,-.18f,.09f));if(l>.40f)return l-.32f;float d=ell(q,V(0,-.205,.078),V(.150,.088,.104));d=smax(d,q.y+.188f-.165f*powf(min(fabsf(q.x)/.180f,1.2f),2.4f),.02f);d=bb.d(q,d);return bg.d(q,d);};
 static C cas=[](V p,V n){V q=H.in(p);bool b=len(q-V(0,-.21f,.09f))<.22f&&q.z>.0f&&q.y<.06f;float t=b?bb.tom(q):cb.tom(q);V c=mix(hex(0x33261d),hex(0x7d6857),cl(.10f+.38f*t+.42f*n.y));float g=.10f+.16f*t+(b?ss(.12,.0,fabsf(q.x))*ss(-.16,-.27,q.y)*.40f:ss(.13f,.20f,fabsf(q.x))*ss(.16f,.0f,q.y)*.42f);return mix(c,hex(0xcfc6bb),cl(g)*(.45f+.55f*cl(n.y*.5f+.6f)));};
 P.push_back({"cabelop","cabelo",V(-.36,1.38,-.36),V(.36,2.04,.34),.0044,cabelo,cas});
 P.push_back({"barba","cabelo",V(-.34,1.24,-.08),V(.34,1.84,.40),.0042,barba,cas});
 // túnica curta de trabalho, com as mangas arregaçadas, molhada na barra
 static Saia T;T.rx={{.44,.330},{.70,.280},{.93,.218},{1.12,.242},{1.27,.236},{1.35,.172},{1.42,.110}};T.rz={{.44,.290},{.70,.240},{.93,.178},{1.12,.192},{1.27,.170},{1.35,.136},{1.42,.104}};T.y0=.44;T.y1=1.412;
 T.dob=[](float th,float y){float w=th+.26f*sinf(2*th+1.4f)+.15f*sinf(3*th+2.5f);return ss(.95,.52,y)*(.030f*prega(w,9,.9f+y*1.2f)+.012f*prega(w,15,2.f-y*2.f))+.008f*ss(.96,1.1,y)*ss(1.34,1.2,y)*prega(w,9,y*4);};
 static auto gol=[](V p){V g(p.x,(p.y-1.420f)*.80f,p.z-.055f);float v=max(fabsf(p.x)-.040f*cl((p.y-1.215f)/.15f),max(1.215f-p.y,-p.z));return smin(len(g)-.096f,v,.02f);};
 static F tun=[](V p){float d=T.d(p);float hem=.012f*sinf(3*T.ang(p)+1)+.008f*sinf(7*T.ang(p));d=smax(d,-(p.y-.460f-hem),.012);d=smax(d,-max(T.d(p,-.026f),p.y-.64f),.01);d=smax(d,-max(gol(p),-(T.d(p)+.055f)),.010f);for(int s=-1;s<=1;s+=2)d=smin(d,sph(p,V(s*.214f,1.292f,.0f),.0900f),.04f);return d;};
 P.push_back({"tunica","pano",V(-.54,.40,-.36),V(.54,1.50,.38),.0052,tun,[](V p,V n){V c=mix(hex(0xc4642f),hex(0x7f3b1e),ss(.66,.50,p.y+.06f*nz(p*10.f))*.75f);return c*(1+.12f*fbm(p*22.f));}});
 P.push_back({"debrum","pano",V(-.54,.40,-.36),V(.54,1.50,.38),.0042,[](V p){float hem=.012f*sinf(3*T.ang(p)+1)+.008f*sinf(7*T.ang(p));float y=p.y-.460f-hem;float f=1e9;if(p.y<.7f)f=min(fabsf(y-.034f)-.0100f,fabsf(y-.058f)-.0038f);if(p.y>1.18f&&fabsf(p.x)<.16f&&p.z>0)f=min(f,fabsf(gol(p)-.011f)-.0080f);return max(fabsf(tun(p))-.0050f,f);},[](V p,V){return p.y<.7f?hex(0xc9a877):hex(0xf0dcae);}});
 for(int k=0;k<2;k++){static Br*B[2]={&bD,&bE};string l=k?"e":"d";float x=k?1:-1;V a(x>0?.08:-.56,1.02,-.16),b(x>0?.56:-.08,1.44,.24);
  P.push_back({"js"+l+"m","pano",a,b,.0050,[k](V p){return mangaO(p,*B[k],.70f,.0985f,.0945f,.007f,k*2+1.f);},[](V p,V n){return hex(0xc4642f)*(1+.12f*fbm(p*22.f));}});
  P.push_back({"js"+l+"b","pano",a,b,.0040,[k](V p){return max(fabsf(mangaO(p,*B[k],.70f,.0985f,.0945f,.007f,k*2+1.f))-.0050f,fabsf(cortO(p,*B[k],.70f)+.020f)-.0100f);},[](V,V){return hex(0xf0dcae);}});}
 P.push_back({"cinto","couro",V(-.32,.84,-.28),V(.32,1.02,.34),.0040,[](V p){float th=T.ang(p);float y=p.y-.930f-.010f*sinf(th);float d=smax(fabsf(T.d(p,.020f))-.0100f,fabsf(y)-.034f,.007f);V k(.080,.925,.196);d=smin(d,ell(p,k,V(.026,.030,.018)),.010f);for(int i=0;i<2;i++){Chain c=curva({k,k+V(.010-.022*i,-.050,.018),k+V(.022-.044*i,-.150+.03*i,.030)},.0105,.0110,.0085,8);d=smin(d,c.d(p),.006f);}return d*.82f;},[](V p,V){return hex(0x6d3a1c)*(1+.22f*fbm(p*26.f));}});
 // mar da Galileia: disco de água com ondas
 static const float CZ=.02f,R1=.845f;
 static auto borda=[](V p,float dr){float a=atan2f(p.z-CZ,p.x);float r=sqrtf(p.x*p.x+(p.z-CZ)*(p.z-CZ));return r-(R1+.010f*sinf(5*a+.1f)+.007f*sinf(9*a+1.6f))-dr;};
 P.push_back({"base","chao",V(-.90,-.27,-.90),V(.90,-.09,.92),.0068,[](V p){float r=borda(p,.022f);float d=smax(max(r,-p.y-.235f),p.y+.135f,.022f);if(p.y<-.160f&&r>-.05f)d+=.012f*fabsf(fbm(p*V(8,13,8),3));return d*.84f;},[](V p,V n){return mix(hex(0xb89664),hex(0xead29c),cl(.5f+.9f*fbm(p*V(9,9,9))));}});
 static auto onda=[](V p){return .013f*sinf(p.x*13+2.2f*sinf(p.z*5))+.010f*sinf(p.z*19+p.x*8)+.005f*sinf(p.x*37-p.z*15);};
 P.push_back({"marp","rio",V(-.90,-.18,-.90),V(.90,.06,.92),.0060,[](V p){float d=smax(borda(p,0),fabsf(p.y+.070f)-.070f-onda(p)*ss(-.06f,-.01f,p.y),.010f);return d*.82f;},[](V p,V n){float h=onda(p);V c=mix(hex(0x155a7c),hex(0x3fa3bb),cl(.34f+.45f*n.y+.5f*fbm(p*V(9,9,9))+7.f*h));return mix(c,hex(0xeaf6f6),ss(.010f,.024f,h+.006f*nz(p*30.f))*.75f*ss(.3f,.85f,n.y));}});
 // barco de pesca, com mastro, vela enrolada, remo e rede pendurada na borda
 static M BC=rotm(V(-.150,-.030,-.330),12,0,0);static const float BL=.640f;
 static auto casco=[](V q,float dr){float u=cl(q.x/BL,-1.1f,1.1f);float au=fabsf(u);float ys=.215f+.170f*powf(au,2.6f);float w=.235f*powf(max(1-powf(au,2.6f),0.f),.72f)+dr;float v=cl((q.y+.125f)/(ys+.125f),0,1.2f);float hw=w*powf(max(v,.0f),.42f);float d=max((fabsf(q.z)-hw)*.62f,(fabsf(q.x)-BL-dr)*.7f);return max(d,-.125f-dr-q.y);};
 static auto ysd=[](float x){return .215f+.170f*powf(fabsf(cl(x/BL,-1.1f,1.1f)),2.6f);};
 static F barc=[](V p){V q=BC.in(p);if(q.y<.40f&&len(V(q.x*.5f,q.y*.8f,q.z))>.60f)return len(V(q.x*.5f,q.y*.8f,q.z))-.52f;float ys=ysd(q.x);float o=max(casco(q,0),q.y-ys);float in=max(casco(q,-.034f),.030f-q.y);float d=smax(o,-in,.006f);float au=fabsf(cl(q.x/BL,-1.1f,1.1f));float t=(q.y-.15f*powf(au,2.6f)+.14f)/.066f;t-=floorf(t);d+=.0040f*ss(.12f,.0f,min(t,1-t))*(casco(q,0)>-.012f?1:0);
   for(float X:{-.40f,-.17f,.38f})d=min(d,box(q-V(X,.150f,0),V(.034f,.011f,.186f*powf(max(1-powf(fabsf(X)/BL,2.6f),0.f),.72f)),.004f));
   d=min(d,cap(q,V(-.25,-.02f,0),V(-.265,1.600f,0),.0250f,.0160f));d=min(d,cap(q,V(-.590,1.330f,.030),V(.130,1.450f,.030),.0155f,.0135f));for(int s=0;s<2;s++)d=min(d,cap(q,s?V(-.615,.350,0):V(.615,.350,0),V(-.265,1.585f,0),.0062f,.0056f));
   d=min(d,cap(q,V(-.600,.300,.150),V(.300,.232,.262),.0135f,.0125f));d=min(d,ell(rotm(V(-.675,.306,.140),-8,0,4).in(q),V(),V(.095,.034,.011)));return d*.8f;};
 P.push_back({"barcop","madeira",V(-.96,-.18,-.76),V(.62,1.62,.08),.0060,barc,[](V p,V n){V q=BC.in(p);return mix(hex(0x6a4227),hex(0xb27f50),cl(.5f+.85f*fbm(q*V(6,40,40))));}});
 P.push_back({"barcob","madeira",V(-.96,-.02,-.76),V(.62,.44,.08),.0050,[](V p){V q=BC.in(p);return smax(max(casco(q,.009f),-casco(q,-.040f)),fabsf(q.y-ysd(q.x))-.0150f,.004f)*.8f;},[](V p,V n){return hex(0x2f6f86)*(1+.14f*fbm(p*22.f));}});
 static F vela=[](V p){V q=BC.in(p)-V(0,0,.030f);float s=cl((q.x+.560f)/.660f);float cy=1.335f+.110f*s-.050f;float t=len(V(0,q.y-cy,(q.z-.006f)*1.05f));float rr=.048f+.014f*sinf(M_PI*s)-.020f*max(max(expf(-powf((s-.18f)/.024f,2)),expf(-powf((s-.50f)/.024f,2))),expf(-powf((s-.82f)/.024f,2)));float a=atan2f(q.z,q.y-cy);return smax(t-rr-.0040f*sinf(a*7+s*26),max(-.560f-q.x,q.x-.100f),.014f)*.8f;};
 P.push_back({"barcov","pano",V(-.80,1.18,-.44),V(.02,1.52,-.12),.0050,vela,[](V p,V n){V q=BC.in(p);float s=(q.x+.560f)/.660f;float u=min(min(fabsf(s-.18f),fabsf(s-.50f)),fabsf(s-.82f));return u<.020f?hex(0x8c6636):hex(0xf1e4c8)*(1+.08f*fbm(p*20.f));}});
 P.push_back({"barcor","pano",V(-.70,-.02,-.30),V(-.10,.36,.12),.0040,[](V p){V q=BC.in(p);float s=min(fabsf(casco(q,.010f)),.05f);float sup=max(max(fabsf(q.x+.300f)-.150f-.02f*sinf(q.y*30),-q.z),max(q.y-ysd(q.x)-.012f,.030f+.030f*sinf(q.x*22)-q.y));float d=1e9;for(int f=-1;f<=1;f+=2){float u=(q.x+f*q.y*1.05f)/.044f;u=(u-floorf(u)-.5f)*.044f*.70f;d=min(d,sqrtf(u*u+s*s)-.0052f);}float r=len(V(q.x+.300f,0,0));(void)r;d=max(d,sup);for(int i=0;i<5;i++){float X=-.435f+.068f*i;V c(X,.040f+.030f*sinf(X*22)+.004f,0);float z=.235f*powf(max(1-powf(fabsf(X)/BL,2.6f),0.f),.72f)*powf(cl((c.y+.125f)/(ysd(X)+.125f)),.42f)+.014f;d=min(d,ell(q,V(c.x,c.y,z),V(.017,.014,.013)));}return d*.72f;},[](V p,V n){V q=BC.in(p);return q.y<.045f+.030f*sinf(q.x*22)&&n.y<.9f&&fabsf(fmodf(q.x+.435f+.034f,.068f)-.034f)<.018f?hex(0x9a4f2e):mix(hex(0x9b7b48),hex(0xecd8a8),cl(.5f+.5f*nz(p*60.f)));}});
 char b[600];string x="";snprintf(b,600,",\"corta\":0.16,\"barco\":[%f,%f,%f],\"lugar\":[0.020,0.012,-0.455]",BC.o.x,BC.o.y,BC.o.z);x=b;
 x+=rigJ(bD,bE,",\"pd\":[-0.126,0.60,0.0],\"pe\":[0.126,0.60,0.0],\"c\":[0.0,1.42,-0.012],\"cn\":[\"jcpele\",\"pisca\",\"piscac\",\"cilios\",\"sobr\",\"cabelop\",\"barba\"]");
 meta=metaJ(R,H,"#4a3a20",x.c_str());return P;}
