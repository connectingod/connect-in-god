#include "comum.h"
// Salomão: no trono de marfim e ouro, com seis degraus e os leões (1Rs 10:18-20), rolo dos provérbios na mão (4:32) e um pavão da frota de Társis (10:22)
vector<Parte> salomao(string&meta){vector<Parte>P;
 static const float B=.300f; // quanto o corpo desce por estar sentado
 static Rosto R;R.velho=.24;R.jovem=.1;R.pele=hex(0xb9805a);R.labio=hex(0xa35f50);R.iris=hex(0x4a2f18);R.palp=.19;R.sorri=1.55;R.maxi=1.06;R.olharx=-.10;R.olhary=.02;
 static M H=rotm(V(-.004,1.672-B,.040),-8,-1,4);
 static V oD(-.222,1.292-B,.0),cD(-.420,1.062-B,.085),pD(-.462,1.215-B,.285);static M mD=maoCima(pD,V(-.24,.82,.46),V(.35,.42,.84));
 static V oE(.222,1.292-B,.0),cE(.415,1.050-B,.040),pE(.372,1.092-B,.285);static M mE;static V eixo=nor(V(.20,1,-.16));mE.o=pE;{V y=nor(V(-.12,.10,1));mE.y=nor(y-eixo*dot(y,eixo));mE.x=eixo*-1;mE.z=cross(mE.x,mE.y);}
 static Mao fD{.10,.20,.16,.10,.10,1.12},fE{1.05,1.20,.90,.85,.02,1.12};
 static C corM=[](V p,V n){V c=R.pele;return mix(c,V(c.x*1.02,c.y*.72,c.z*.62),max(ss(.085,.03,len(p-cE)),ss(.085,.03,len(p-cD)))*.35f)*(1+.06f*fbm(p*25.f));};
 static F pele=[](V p){float d=cabeca(H.in(p),R);d=min(d,cap(p,mix(oD,cD,.35f),cD,.060f,.0505f));return min(d,bracoP(p,mix(oE,cE,.35f),cE,pE,mE,fE,-1,1.04));};
 P.push_back({"pele","pele",V(-.52,.62,-.32),V(.56,1.70,.46),.0042,pele,[](V p,V n){V q=H.in(p);if(len(q)<.42&&q.y>-.30)return corPele(q,n,R);return corM(p,n);}});
 P.push_back({"ergue","pele",V(-.62,.70,-.02),V(-.28,1.24,.50),.0038,[](V p){return smin(cap(p,cD,pD,.0500f,.0355f),mao(mD.in(p),fD,1),.03f);},corM});
 olhosP(P,R,H,0x1a120e,0x23160f,.0150,.012,.020);
 // cabelo castanho-escuro ondulado até os ombros e barba curta
 static Mechas cb,bb;if(cb.c.empty()){cb.k=.0075f;auto pt=[](float g,float y,float o){g*=(float)M_PI/180;float yy=cl((y-.035f)/.232f,-1,1);float ra=y<.035f?1:sqrtf(1-yy*yy);return V(sinf(g)*(.222f*ra+o),y,-.02f+cosf(g)*(.232f*ra+o));};
   for(int c=0;c<3;c++)for(int i=0;i<25;i++){float g=-180+360.f*(i+.5f*(c&1))/25;float ag=fabsf(g);if(ag<60)continue;float o=.014f+.012f*c+.008f*hsh(i*3.3f+c*17);float fim=mix(-.060f,-.345f,ss(64,112,ag))+.030f*hsh(i*5.1f+c*3);V c0=pt(g*.6f,.255f,.004f);V e=pt(g+5*sinf(i*2.f),fim,o+.030f);e.z=min(e.z,.02f);cb.c.push_back(curva({c0,pt(g*.92f,.190f,o),pt(g,.02f,o+.010f),pt(g,mix(fim,.02f,.5f),o+.016f),e},.0190f,.0290f,.0090f,26,.013f,9.f+3*hsh(i*2.2f+c),i*1.9f+c*2));}
   for(int c=0;c<2;c++)for(int s=-1;s<=1;s+=2)for(int i=0;i<8;i++){float u=(i+.5f*c)/8;V r0(s*(.012f+.150f*u),.205f-.050f*u*u,.176f-.060f*u);V p1=r0+V(s*.012f,.052f-.012f*u,-.050f),p2=pt(s*(60+70*u),.205f-.05f*u,.020f+.010f*c),p3=pt(s*(100+55*u),.060f,.028f+.012f*c);cb.c.push_back(curva({r0,p1,p2,p3},.0130f,.0265f,.0100f,18,.007f,7,i*2.f));}
   bb.k=.0065f;for(int c=0;c<3;c++){int N=c==2?10:20;for(int i=0;i<=N;i++){float u=2.f*i/N-1+(c==1?1.f/N:0);if(fabsf(u)>1)continue;float a=u*(c==2?46:85)*M_PI/180;float au=fabsf(u);V r0(.194f*sinf(a),-.184f+.225f*powf(au,3.3f)+(c==1?.004f:0),.010f+.160f*cosf(a)-.02f*au);if(c==2)r0=V(.080f*sinf(a)*1.2f,-.166f+.012f*au,.198f-.05f*au*au);
     float lg=-.268f+.11f*powf(au,1.6f)+.016f*hsh(i*3.7f+c*5);V t(.120f*u,lg,.166f-.045f*au+.012f*(c==2));V m1=mix(r0,t,.36)+V(.022f*u,0,.032f*(1-.5f*au)),m2=mix(r0,t,.72)+V(.020f*u,0,.022f);bb.c.push_back(curva({r0,m1,m2,t},.0170f,.0195f,.0075f,16,.008f,9.f+3*hsh(i*1.3f+c),i*2.1f+c));}}
   for(int s=-1;s<=1;s+=2)for(int i=0;i<5;i++){float o=i/4.f;bb.c.push_back(curva({V(s*(.006f+.004f*i),-.080f-.004f*i,.227f-.003f*i),V(s*(.044f+.006f*o),-.082f-.010f*o,.218f+.003f*o),V(s*(.082f+.012f*o),-.086f-.010f*o,.194f),V(s*(.122f+.014f*o),-.158f-.030f*o,.166f)},.0082f,.0110f,.0080f,16,.003f,8,i));}
   for(int s=-1;s<=1;s+=2)for(int i=0;i<6;i++){float o=i/5.f;bb.c.push_back(curva({V(s*(.206f-.004f*o),.050f-.030f*o,.030f+.040f*o),V(s*(.207f-.006f*o),-.030f-.020f*o,.044f+.040f*o),V(s*(.188f-.014f*o),-.105f-.012f*o,.062f+.038f*o),V(s*(.146f-.022f*o),-.190f-.012f*o,.078f+.034f*o)},.0130f,.0165f,.0110f,16,.005f,8,i*1.7f));}}
 // coroa: aro com pontas (Ct 3:11 fala da coroa, sem dizer a forma)
 static M K0=rotm(V(0,.150f,-.022f),0,-7,0);
 static auto anel=[](V q,float&a,float&r){a=atan2f(q.x/.252f,q.z/.262f);r=(sqrtf(q.x*q.x/(.252f*.252f)+q.z*q.z/(.262f*.262f))-1)*.257f;};
 static F coroa=[](V p){V q=K0.in(H.in(p));float a,r;anel(q,a,r);if(q.y<-.06f||q.y>.24f||fabsf(r)>.06f)return max(max(fabsf(r)-.05f,.02f),max(-.05f-q.y,q.y-.22f));float ab=r-.16f*max(q.y,0.f);float u=a*8/(2*M_PI);float t=fabsf(u-floorf(u)-.5f)*2;float w=(1-t)*M_PI/8*.257f;float x=t*M_PI/8*.257f;(void)w;
   float topo=.042f+.092f*powf(max(1-x/.074f,0.f),1.35f)+.018f*ss(.030f,.0f,fabsf(x-.092f));float d=smax(fabsf(ab)-.0066f,max(-.030f-q.y,(q.y-topo)*.62f),.005f);for(float k:{-.028f,.034f})d=smin(d,len(V(ab-.004f,q.y-k,0))-.0082f,.004f);d=smin(d,len(V(ab-.001f,q.y-.140f,x))-.0135f,.004f);d=smin(d,len(V(ab-.001f,q.y-.066f,x-.096f))-.0090f,.004f);return d*.8f;};
 static F cabelo=[](V p){V q=H.in(p);if(len(q-V(0,-.05f,0))>.54f)return len(q-V(0,-.05f,0))-.46f;float d=ell(q,V(0,.045,-.030),V(.227,.236,.238));d=smax(d,-(q.y-mix(-.22f,.198f,ss(-.10,.18,q.z))),.03);d=cb.d(q,d);V k=K0.in(q);float a,r;anel(k,a,r);float dentro=k.y>0?r+.012f:mix(r+.012f,-.5f,ss(.034f,.060f,-k.y));return smax(d,dentro,.006f);};
 static F barba=[](V p){V q=H.in(p);float l=len(q-V(0,-.18f,.10f));if(l>.40f)return l-.32f;float d=ell(q,V(0,-.205,.110),V(.130,.078,.076));d=smax(d,q.y+.178f,.03);return bb.d(q,d);};
 static C cas=[](V p,V n){V q=H.in(p);bool b=len(q-V(0,-.20f,.12f))<.18f&&q.z>.02f;float t=(b?bb:cb).tom(q);return mix(hex(0x1f120b),hex(0x74492c),cl(.08f+.56f*t+.34f*n.y));};
 P.push_back({"cabelo","cabelo",V(-.40,.92,-.42),V(.40,1.72,.36),.0044,cabelo,cas});
 P.push_back({"barba","cabelo",V(-.34,1.00,-.06),V(.34,1.54,.40),.0040,barba,cas});
 P.push_back({"coroas","ouro",V(-.36,1.40,-.36),V(.36,1.78,.36),.0032,coroa,[](V p,V){return hex(0xf2b83e);}});
 P.push_back({"gemas","gema",V(-.36,1.40,-.36),V(.36,1.78,.36),.0030,[](V p){V q=K0.in(H.in(p));float a,r;anel(q,a,r);if(fabsf(r)>.05f||fabsf(q.y)>.08f)return .02f;float u=a*8/(2*M_PI);float x=(u-floorf(u)-.5f)*2*M_PI/8*.257f;float v=a*8/(2*M_PI)+.5f;float y=(v-floorf(v)-.5f)*2*M_PI/8*.257f;return min(ell(V(x,q.y-.003f,r-.008f),V(),V(.0175,.0200,.0085)),ell(V(y,q.y-.003f,r-.008f),V(),V(.0120,.0120,.0075)))*.9f;},[](V p,V){V q=K0.in(H.in(p));float a,r;anel(q,a,r);float u=a*16/(2*M_PI);int k=(int)floorf(u+64.5f);return k&1?hex(0x1c4fc0):hex(0xb3202c);}});
 // túnica roxa, sentado
 static Saia T;T.rx={{.72,.240},{.80,.226},{.955,.196},{1.10,.222},{1.19,.232},{1.27,.224},{1.35,.162},{1.42,.102}};T.rz={{.72,.205},{.80,.190},{.955,.162},{1.10,.182},{1.19,.178},{1.27,.158},{1.35,.128},{1.42,.098}};T.y0=.70;T.y1=1.412;
 T.dob=[](float th,float y){return .007f*ss(.95,1.08,y)*ss(1.34,1.2,y)*prega(th,9,y*4)+.010f*ss(1.0,.85,y)*prega(th,10,y*6);};
 static Saia U;U.rx={{.0,.325},{.20,.290},{.40,.262},{.54,.240}};U.rz={{.0,.200},{.20,.176},{.40,.156},{.54,.134}};U.oz={{.0,.245},{.40,.238},{.54,.215}};U.y0=.020;U.y1=.545;
 U.dob=[](float th,float y){float w=th+.24f*sinf(2*th+.6f)+.12f*sinf(3*th+2.f);return ss(.56,.20,y)*(.026f*prega(w,9,.8f+y*1.6f)+.011f*prega(w,16,y*3));};
 static F mgA=[](V p){return mangaS(p,oD+V(.02,-.012,0),mix(oD,cD,.5f),mix(oD,cD,.98f),.086,.082,.092,.050,.006,1);},mgB=[](V p){return mangaS(p,oE+V(-.02,-.012,0),cE,mix(cE,pE,.50f),.086,.076,.086,.030,.006,2.2);};
 static V n1=nor(cD-oD);static F ctA=[](V p){return dot(p-mix(oD,cD,.90f),n1);},ctB=[](V p){return corteM(p,oE,cE,pE,.46f);};
 static auto gola=[](V p){V g(p.x,(p.y+B-1.430f)*.9f,p.z-.045f);return len(g)-.092f;};
 static F colo=[](V p){float d=U.d(p);for(int s=-1;s<=1;s+=2)d=smin(d,cap(p,V(s*.100f,.500f,.0f),V(s*.128f,.512f,.292f),.134f,.122f),.05f);d+=.006f*sinf(p.x*48+p.z*14)*ss(.10,.24,p.z)*ss(.45,.6,p.y);return d;};
 static F ves=[](V p){V o(p.x,p.y+B,p.z);float d=T.d(o);d=smax(d,-gola(p),.012);d=smin(d,colo(p),.06f);float ca=ctA(p),c2=ctB(p);float a=smax(mgA(p),ca,.010),e=smax(mgB(p),c2,.010);a=smax(a,-max(mgA(p)+.013f,-ca-.06f),.005);e=smax(e,-max(mgB(p)+.013f,-c2-.07f),.005);return smin(d,min(a,e),.035f);};
 P.push_back({"vestido","seda",V(-.54,.0,-.32),V(.54,1.16,.52),.0054,ves,[](V p,V n){return hex(0x5b2a86)*(1+.12f*fbm(p*20.f));}});
 P.push_back({"bordam","ouro",V(-.54,.0,-.32),V(.54,1.16,.54),.0040,[](V p){float f=1e9;if(p.y<.30f){float an=U.ang(p)*18.f/(2*M_PI);float u=(an-floorf(an)-.5f)*2*M_PI/18*pf(p.y,U.rx);float lo=(fabsf(u)*.75f+fabsf(p.y-.150f))-.022f;f=max(fabsf(U.d(p))-.0050f,min(fabsf(p.y-.068f)-.018f,min(fabsf(p.y-.106f)-.0050f,min(fabsf(p.y-.196f)-.0050f,lo*.8f))));}
   if(p.y>.95f&&fabsf(p.x)<.16f)f=min(f,max(fabsf(ves(p))-.0050f,fabsf(gola(p)-.012f)-.0110f));if(p.y>.52f&&p.y<1.0f){if(len(p-mix(oD,cD,.85f))<.15f)f=min(f,max(fabsf(mgA(p))-.0048f,min(fabsf(ctA(p)+.020f)-.012f,fabsf(ctA(p)+.046f)-.0045f)));if(len(p-mix(cE,pE,.35))<.15f)f=min(f,max(fabsf(mgB(p))-.0048f,min(fabsf(bandaM(p,oE,cE,pE,.46f)+.020f)-.012f,fabsf(bandaM(p,oE,cE,pE,.46f)+.046f)-.0045f)));}return f;},[](V,V){return hex(0xeab54a);}});
 P.push_back({"cinto","ouro",V(-.28,.58,-.24),V(.28,.74,.30),.0040,[](V p){V o(p.x,p.y+B,p.z);float th=T.ang(o);float y=o.y-.958f+.010f*cosf(th);float d=max(T.d(o,.013f),fabsf(y)-.034f);for(float k:{-.032f,.032f})d=smin(d,len(V(T.d(o,.014f),y-k,0))-.0085f,.003f);float u=th*22/(2*M_PI);float w=(u-floorf(u)-.5f)*2*M_PI/22*.2f;d=smin(d,len(V(w,y,T.d(o,.014f)))-.0125f,.004f);return smax(d,-T.d(o,-.004),.004)*.85f;},[](V p,V){return hex(0xeab54a);}});
 // manto azul-escuro nos ombros
 static Saia S;S.rx={{.90,.318},{1.04,.306},{1.16,.292},{1.25,.270},{1.32,.222},{1.38,.150}};S.rz={{.90,.226},{1.04,.214},{1.16,.204},{1.25,.182},{1.32,.150},{1.38,.124}};S.y0=.895;S.y1=1.372;
 S.dob=[](float th,float y){float w=th+.2f*sinf(2*th+1.f);return ss(1.32,1.05,y)*(.022f*prega(w,10,1.6f+y*5)+.008f*prega(w,17,y*7));};
 static auto xa=[](V o){float a=fabsf(atan2f(o.x,o.z+.02f));return (mix(1.62f,.62f,ss(.95,1.32,o.y))-a)*.22f;};
 static V m1=mix(oD,cD,.52f),m2=mix(oE,cE,.52f),n2=nor(cE-oE);
 static F xo=[](V p){V o(p.x,p.y+B,p.z);float a=min(cap(p,oD+V(.02f,.0f,0),cD,.101f,.108f),cap(p,oE+V(-.02f,.0f,0),cE,.101f,.108f));return smin(S.d(o),a,.045f);};
 static auto xb=[](V p){return max(ss(.15f,.13f,len(p-m1))>0?dot(p-m1,n1):-1.f,ss(.15f,.13f,len(p-m2))>0?dot(p-m2,n2):-1.f);};
 static F xale=[](V p){V o(p.x,p.y+B,p.z);float s=xo(p);float d=max(s,-(s+.016f));d=smax(d,xa(o),.010f);if(p.x<0){float k=dot(p-m1,n1);if(k>-.05f)d=smax(d,k,.006f);}else{float k=dot(p-m2,n2);if(k>-.05f)d=smax(d,k,.006f);}
  float br=min(min(cap(p,mix(oD,cD,.70f),cD,.112f,.112f),cap(p,mix(oE,cE,.68f),cE,.112f,.112f)),min(cap(p,cD,pD,.11f,.11f),cap(p,cE,pE,.11f,.11f)));d=smax(d,-br,.02f);return d*.85f;};
 P.push_back({"xale","pano",V(-.46,.56,-.30),V(.46,1.12,.28),.0044,xale,[](V p,V){return hex(0x22356f)*(1+.12f*fbm(p*22.f));}});
 P.push_back({"xaleb","ouro",V(-.46,.56,-.30),V(.46,1.12,.28),.0036,[](V p){V o(p.x,p.y+B,p.z);float f=fabsf(xa(o)+.018f)-.0100f;if(o.y>1.0f)f=min(f,max(fabsf(xb(p)+.018f)-.0095f,xa(o)));return max(fabsf(xale(p))-.0048f,f);},[](V,V){return hex(0xeab54a);}});
 // corrente do manto
 P.push_back({"joias","ouro",V(-.22,.86,.0),V(.22,1.10,.32),.0030,[](V p){float d=1e9;for(int s=-1;s<=1;s+=2){V c(s*.118f,1.312f-B,.112f);V w=p-c;d=min(d,len(w)-.0f>.05f?len(w)-.03f:ell(w,V(),V(.026,.026,.013)));}for(int i=0;i<13;i++){float u=i/12.f*2-1;V c(u*.100f,1.312f-B-.062f*(1-u*u),.118f+.062f*(1-u*u));float s=ves(p);(void)s;d=min(d,sph(p,c,.0098f));}return d;},[](V,V){return hex(0xf2b83e);}});
 P.push_back({"couro","ouro",V(-.24,-.01,.30),V(.24,.09,.58),.0044,[](V p){V a(fabsf(p.x),p.y,p.z);float d=ell(a,V(.105,.036,.440),V(.048,.030,.078));return smax(d,.010f-p.y,.006f);},[](V p,V){return hex(0xd9a441);}});
 // rolo fechado na mão esquerda
 static V gE=mE.out(V(0,.100,.044)*1.10f);static M ro=frame(gE+eixo*.055f,eixo,V(0,0,1));
 P.push_back({"rolo","pano",gE-V(.16,.22,.16),gE+V(.20,.36,.16),.0036,[](V p){V q=ro.in(p);float a=atan2f(q.z,q.x),r=sqrtf(q.x*q.x+q.z*q.z);float d=cyl(q,.0355f+.0030f*a/M_PI,.165f,.004f);if(fabsf(q.y)>.150f)d+=.0030f*sinf(r*560-a);return d*.85f;},[](V p,V n){return hex(0xf0dcae)*(1+.10f*fbm(p*26.f));}});
 P.push_back({"roloc","ouro",gE-V(.18,.28,.18),gE+V(.22,.42,.18),.0032,[](V p){V q=ro.in(p);float d=1e9;for(int t=-1;t<=1;t+=2){d=min(d,cap(q,V(0,t*.16f,0),V(0,t*.200f,0),.0115f,.0115f));d=smin(d,sph(q,V(0,t*.212f,0),.0190f),.005f);}d=min(d,len(V(sqrtf(q.x*q.x+q.z*q.z)-.0385f,q.y-.085f,0))-.0065f);return d;},[](V p,V){return hex(0xeab54a);}});
 // trono de marfim: assento, braços e encosto redondo em cima
 static auto enc=[](V p){float c=len(V(p.x,p.y-1.385f,0))-.420f;float b=max(fabsf(p.x)-.372f,max(p.y-1.385f,-p.y));return smin(c,b,.05f);};
 P.push_back({"trono","piso",V(-.52,-.02,-.46),V(.52,1.86,.30),.0062,[](V p){V a(fabsf(p.x),p.y,p.z);float d=box(p-V(0,.170f,-.105f),V(.372,.180,.245),.014f);d=min(d,smax(enc(p),fabsf(p.z+.385f)-.034f,.014f));float in=enc(p)+.078f;d=smax(d,-max(in,-(p.z+.362f)),.008f);d=smax(d,-max(max(in,.30f-p.y),p.z+.408f),.008f);d=min(d,box(a-V(.418f,.485f,-.105f),V(.030,.170,.215),.010f));d=smin(d,box(a-V(.418f,.640f,-.070f),V(.054,.026,.265),.020f),.01f);return d*.88f;},[](V p,V n){return mix(hex(0xe6c892),hex(0xf8e6c0),cl(.55f+.6f*fbm(p*V(7,16,7))));}});
 P.push_back({"tronoo","ouro",V(-.52,-.02,-.46),V(.52,1.90,.34),.0046,[](V p){V a(fabsf(p.x),p.y,p.z);float e=enc(p);float d=p.y>.02f?len(V(e+.004f,p.z+.350f,0))-.0170f:1.f;d=min(d,p.y>.70f?len(V(e+.078f,p.z+.352f,0))-.0095f:1.f);if(p.z<-.38f){d=min(d,p.y>.02f?len(V(e+.004f,p.z+.420f,0))-.0150f:1.f);float g=smax(e+.078f,.30f-p.y,.02f);d=min(d,len(V(g,p.z+.418f,0))-.0095f);float an=atan2f(p.x,p.y-1.385f),r=len(V(p.x,p.y-1.385f,0));d=min(d,len(V((r-.150f-.050f*cosf(an*12))*.7f,p.z+.410f,0))-.0095f);d=min(d,ell(p,V(0,1.385f,-.408f),V(.055,.055,.016)));for(int k=0;k<4;k++)d=min(d,max(len(V((fabsf(p.x)*.8f+fabsf(p.y-.46f-.17f*k))-.075f,p.z+.410f,0))-.0080f,-1.f));}
    // contas entre os dois frisos do encosto
    if(p.y>1.385f){float an=atan2f(p.x,p.y-1.385f);float u=an*22/(2*M_PI);float w=(u-floorf(u)-.5f)*2*M_PI/22*.378f;d=min(d,len(V(w,e+.041f,(p.z+.350f)*1.3f))-.0175f);}
    {V q=a-V(.418f,.640f,.196f);float r=len(V(0,q.y,q.z));d=min(d,smax(r-.0480f,fabsf(q.x)-.060f,.010f));d=smax(d,-max(fabsf(r-.031f)-.0045f,.054f-fabsf(q.x)),.003f);}
    d=min(d,box(a-V(.418f,.350f,-.105f),V(.036,.014,.222),.006f));d=min(d,box(p-V(0,.030f,-.105f),V(.384,.028,.257),.008f));d=min(d,smax(fabsf(p.y-.318f)-.014f,box(p-V(0,.170f,-.105f),V(.378,.180,.251),.010f),.004f));return d*.85f;},[](V,V){return hex(0xeab54a);}});
 // almofadas
 P.push_back({"almofadat","seda",V(-.40,.30,-.38),V(.40,.44,.20),.0052,[](V p){float d=box(p-V(0,.372f,-.090f),V(.340,.034,.245),.032f)+.004f*sinf(p.x*24)*sinf(p.z*24);return d*.9f;},[](V p,V){return hex(0x8a2242)*(1+.10f*fbm(p*20.f));}});
 // leão sentado (escultura de ouro): dois grandes junto aos braços e doze pequenos nos degraus
 static F leao=[](V p){V a(fabsf(p.x),p.y,p.z);float d=cap(p,V(0,.095,-.085),V(0,.235,.012),.078,.066);d=smin(d,ell(a,V(.058,.085,-.070),V(.046,.082,.078)),.03f);d=smin(d,ell(p,V(0,.190,.045),V(.064,.095,.052)),.04f);
   d=smin(d,cap(a,V(.040,.185,.055),V(.042,.030,.082),.0290,.0215),.02f);d=smin(d,ell(a,V(.042,.018,.100),V(.027,.020,.036)),.014f);d=smin(d,ell(a,V(.080,.018,.020),V(.026,.020,.048)),.02f);
   for(int i=0;i<2;i++){float x=.034f+.016f*i;d=smax(d,-cap(a,V(x,.018,.128),V(x,.030,.118),.0035,.0025),.004f);}
   static Chain cauda=curva({V(.0,.040,-.150),V(.060,.022,-.175),V(.120,.022,-.115),V(.128,.028,-.020)},.0130f,.0110f,.0100f,14);d=smin(d,cauda.d(p),.012f);d=smin(d,ell(p,V(.128,.030,.005),V(.018,.018,.032)),.01f);
   // juba em chamas
   V q=p-V(0,.322,.022);float an=atan2f(q.x,q.y+.01f),r=sqrtf(q.x*q.x+q.y*q.y);float j=ell(q,V(0,-.012,-.006),V(.100,.116,.082));j-=.0075f*cosf(an*13+r*46)*ss(.03,.08,r);j=smin(j,ell(p,V(0,.225,.052),V(.062,.082,.050))-.005f*cosf(p.x*150+p.y*40),.03f);d=smin(d,j,.012f);
   float f=ell(p,V(0,.328,.088),V(.054,.058,.042));f=smin(f,ell(p,V(0,.300,.128),V(.034,.027,.032)),.022f);f=smin(f,cap(p,V(0,.345,.118),V(0,.318,.152),.0130,.0125),.014f);f=smin(f,cap(a,V(.014,.360,.120),V(.042,.352,.104),.0095,.0075),.010f);f=smin(f,ell(p,V(0,.284,.128),V(.020,.014,.022)),.008f);
   f=smax(f,-cap(a,V(0,.293,.163),V(.022,.288,.146),.0030,.0024),.004f);f=smax(f,-sph(a,V(.027,.336,.130),.0095),.004f);f=min(f,sph(a,V(.0265,.336,.1235),.0088));d=smin(d,f,.010f);
   d=smin(d,ell(a,V(.062,.402,.050),V(.021,.024,.013)),.010f);return d*.8f;};
 static C cl_=[](V p,V n){return mix(hex(0xc98a22),hex(0xf6c65a),cl(.45f+.5f*n.y+.3f*n.z));};
 P.push_back({"leao","ouro",V(-.17,-.005,-.22),V(.19,.47,.20),.0042,leao,cl_});
 P.push_back({"leaoz","ouro",V(-.17,-.005,-.22),V(.19,.47,.20),.0060,leao,cl_});
 // pavão: corpo na origem, de frente para +z; a página põe no lugar e abre a cauda
 static Chain pc=curva({V(0,.150,.030),V(0,.225,.082),V(0,.300,.066),V(0,.352,.082)},.0500f,.0260f,.0200f,16);
 static F pav=[](V p){V a(fabsf(p.x),p.y,p.z);M m=rotm(V(0,.150,-.025),0,-16,0);float d=ell(m.in(p),V(),V(.064,.066,.112));d=smin(d,pc.d(p),.03f);d=smin(d,ell(p,V(0,.360,.094),V(.0225,.0220,.0300)),.012f);d=smin(d,ell(m.in(p),V(0,.012,-.100),V(.044,.036,.060)),.03f);V w=m.in(a)-V(.052,.004,-.020);d=smin(d,ell(w,V(),V(.020,.046,.096)),.006f);return d;};
 P.push_back({"pavao","seda",V(-.10,.05,-.22),V(.10,.40,.16),.0034,[](V p){V q=rotm(V(0,.150,-.025),0,-16,0).in(p);return (pav(p)+.0014f*sinf(q.z*150+fabsf(q.y)*60)*ss(.045,.06,fabsf(p.x)))*.9f;},[](V p,V n){V q=rotm(V(0,.150,-.025),0,-16,0).in(p);V az=mix(hex(0x0f3f9c),hex(0x2f7fe0),cl(.4f+.6f*n.y+.3f*nz(p*60.f))),ve=mix(hex(0x0f6b5a),hex(0x3fae72),cl(.5f+.5f*n.y));V c=mix(ve,az,ss(-.02,.05,p.z+.5f*(p.y-.15f)));
    V w=V(fabsf(q.x),q.y,q.z)-V(.052,.004,-.020);if(ell(w,V(),V(.020,.046,.096))<.004f&&w.x>0)c=mix(hex(0xd9b888),hex(0x4a3524),ss(-.2,.3,sinf(q.z*150+fabsf(q.y)*60)));if(p.y>.352f&&p.z>.095f&&fabsf(p.x)>.010f&&fabsf(p.y-.360f)>.006f)c=hex(0xf4f0e6);return c;}});
 P.push_back({"pavaop","madeira",V(-.06,-.004,-.04),V(.06,.39,.18),.0026,[](V p){V a(fabsf(p.x),p.y,p.z);float d=cap(p,V(0,.358,.118),V(0,.349,.150),.0092,.0022);d=min(d,cap(a,V(.026,.110,-.005),V(.027,.010,.004),.0075,.0060));for(int i=-1;i<=1;i++)d=min(d,cap(a,V(.027,.006,.004),V(.027f+.016f*i,.004,.036),.0050,.0030));d=min(d,cap(a,V(.027,.006,.004),V(.027,.004,-.018),.0045,.0030));return d;},[](V p,V){return p.y>.2f?hex(0x8d8a80):hex(0x7a6a55);}});
 P.push_back({"pavaoo","olho",V(-.03,.34,.08),V(.03,.38,.13),.0018,[](V p){return sph(V(fabsf(p.x),p.y,p.z),V(.0190,.3625,.103),.0062);},[](V,V){return hex(0x140c0a);}});
 P.push_back({"pavaoc","seda",V(-.05,.36,.04),V(.05,.45,.12),.0022,[](V p){float d=1e9;for(int i=0;i<5;i++){float a=(i-2)*.30f;V b(0,.378,.088),t(sinf(a)*.040f,.378f+.052f*cosf(a),.074f);d=min(d,cap(p,b,t,.0022,.0018));d=min(d,ell(p,t,V(.0072,.0092,.0050)));}return d;},[](V p,V){return hex(0x1d5fc4);}});
 // uma pena da cauda, com o olho em três peças; a página repete em leque
 P.push_back({"pena","seda",V(-.05,-.01,-.012),V(.05,.40,.014),.0030,[](V p){float u=cl(p.y/.375f);float w=.0050f+.0330f*powf(u,1.7f)*sqrtf(max(1-powf(cl((u-.80f)/.20f),2),0.f))+.006f*ss(.0,.2,u);float d=max((fabsf(p.x)-w)*.8f,max(fabsf(p.z+.10f*p.x*p.x*8)-.0022f,max(-p.y,p.y-.376f)));d=smax(d,-(fabsf(fmodf(p.y+fabsf(p.x)*-1.1f+1.f,.026f)-.013f)*-1.f+.0012f+(w-fabsf(p.x)-.010f)*.6f*-1.f*-1.f)*0-1.f,.001f);d=min(d,cap(p,V(0,0,0),V(0,.34,0),.0042,.0024));return d*.8f;},[](V p,V n){float u=cl(p.y/.375f);return mix(mix(hex(0x2f7f4a),hex(0x74b04a),ss(.1,.7,u)),hex(0xb99a3a),ss(.030,.012,fabsf(len(V(p.x,(p.y-.312f)*.85f,0))-.030f))*.75f);}});
 static auto ov=[](V p,float y,float a,float b,float z){return ell(p,V(0,y,z),V(a,b,.0036));};
 P.push_back({"penaa","seda",V(-.04,.26,-.004),V(.04,.36,.014),.0024,[](V p){return ov(p,.312f,.0265f,.0330f,.0024f);},[](V,V){return hex(0xc98a2e);}});
 P.push_back({"penab","seda",V(-.04,.26,-.002),V(.04,.36,.016),.0022,[](V p){return ov(p,.309f,.0190f,.0235f,.0046f);},[](V,V){return hex(0x1fa7a0);}});
 P.push_back({"penac","seda",V(-.04,.26,.0),V(.04,.36,.018),.0020,[](V p){return ov(p,.305f,.0115f,.0140f,.0068f);},[](V,V){return hex(0x14246e);}});
 // seis degraus redondos
 static const float R6=.622f,DR=.0270f,DZ=.0270f,DY=.0360f;
 static auto deg=[](V p,int&k){float d=1e9;k=0;for(int i=0;i<6;i++){float r=sqrtf(p.x*p.x+(p.z-DZ*i)*(p.z-DZ*i));float e=smax(r-R6-DR*i,fabsf(p.y+DY*i+.11f)-.11f+(i>0?.0f:.0f),.007f);if(e<d){d=e;k=i;}}return smax(d,-DY*6-p.y,.005f);};
 P.push_back({"base","piso",V(-.80,-.24,-.68),V(.80,.02,.94),.0062,[](V p){int k;return deg(p,k)*.95f;},[](V p,V n){float v=fbm(p*V(6,6,6)+V(1,2,3));return mix(hex(0xd3b583),hex(0xf3dfb8),cl(.50f+1.1f*v+.2f*n.y));}});
 P.push_back({"base2","ouro",V(-.80,-.24,-.68),V(.80,.02,.94),.0050,[](V p){float d=1e9;for(int i=0;i<6;i++){float r=sqrtf(p.x*p.x+(p.z-DZ*i)*(p.z-DZ*i));d=min(d,len(V(r-R6-DR*i+.002f,p.y+DY*i+.005f,0))-.0068f);}return d;},[](V,V){return hex(0xe0a83c);}});
 V d0=nor(pD-cD),ax=nor(cross(d0,V(-.95f,.12f,.30f)));
 char b_[240];string x;snprintf(b_,240,",\"cotovelo\":[%f,%f,%f],\"giro\":[%f,%f,%f],\"pavao\":[-0.470,-0.072,0.520,1.15,0.12],\"penas\":[0,0.172,-0.118],\"repete\":{\"leao\":[[-0.548,0,0.01,0,0.98,0.98,0.98],[0.548,0,0.01,0,0.98,0.98,0.98]],\"leaoz\":[",cD.x,cD.y,cD.z,ax.x,ax.y,ax.z);x=b_;
 for(int i=0;i<6;i++)for(int s=-1;s<=1;s+=2){float a=s*.50f,r=R6+DR*i-.0275f;snprintf(b_,240,"%s[%.4f,%.4f,%.4f,%.3f,0.26,0.26,0.26]",i||s>0?",":"",r*sinf(a),-DY*i,r*cosf(a)+DZ*i,a*.6f);x+=b_;}x+="]";
 for(const char*n:{"pena","penaa","penab","penac"})x+=string(",\"")+n+"\":34";x+="}";
 meta=metaJ(R,H,"#4a2f18",x.c_str());return P;}
