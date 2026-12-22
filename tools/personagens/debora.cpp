#include "comum.h"
Mechas cabeloLongo(int J,float r,float fim,float onda,float abre,int cam,float k,float corte,float meio);
// Débora: profetisa que julgava Israel, sentada debaixo da palmeira (Jz 4:4-5); o dedo erguido de "Levanta-te" (4:14)
vector<Parte> debora(string&meta){vector<Parte>P;
 static const float B=.300f; // quanto o corpo desce por estar sentada
 static Rosto R;R.fem=1;R.jovem=.30;R.pele=hex(0x9c6440);R.labio=hex(0x99453b);R.iris=hex(0x3f2814);R.palp=.205;R.sorri=1.15;R.olharx=-.02;R.olhary=.05;
 static M H=rotm(V(-.004,1.600-B,.036),-7,-2,3);
 static V oD(-.172,1.250-B,-.005),cD(-.345,1.030-B,.075),pD(-.340,1.165-B,.300);static M mD=maoCima(pD,V(.02,.90,.42),V(.85,-.10,.45));
 static V oE(.172,1.250-B,-.005),cE(.335,1.020-B,.080),pE(.230,.985-B,.290);static M mE=maoCima(pE,V(-.80,-.12,.42),V(-.05,-1,.10));
 static Mao fD{1.10,1.35,.90,.90,.03,.97,.06},fE{.16,.30,.22,.20,.07,.95};
 static F bracoD=[](V p){return smin(cap(p,cD,pD,.041f,.028f),mao(mD.in(p),fD,1),.024f);};
 static F pele=[](V p){float d=cabeca(H.in(p),R);V o(p.x,p.y+B,p.z);float t=smin(ell(o,V(0,1.18,.0),V(.150,.14,.105)),cap(o,V(-.13,1.255,-.01),V(.13,1.255,-.01),.050,.050),.05);d=smin(d,t,.05);
  d=min(d,smin(cap(p,cE,pE,.041,.028),mao(mE.in(p),fE,-1),.024));return min(d,sph(p,cD,.0415f));};
 P.push_back({"pele","pele",V(-.42,.54,-.32),V(.44,1.62,.50),.0040,pele,[](V p,V n){V q=H.in(p);if(len(q)<.42&&q.y>-.30)return corPele(q,n,R);return R.pele;}});
 P.push_back({"ergue","pele",V(-.46,.66,-.02),V(-.22,1.16,.46),.0038,bracoD,[](V p,V n){return R.pele;}});
 olhosP(P,R,H,0x140c0a,0x1f120c,.0100,.014,.020);
 // cabelo escuro cacheado, saindo do turbante
 static Mechas cb=cabeloLongo(20,.0270f,-.44f,.030f,.034f,2,.0075f,0,0);
 static F turE=[](V p){V q=H.in(p);float y=q.y+.30f*q.z;float a=atan2f(q.x,q.z);return ell(q,V(0,.062,-.040),V(.268,.292,.276))+.0085f*mix(sinf(y*60+.8f*sinf(a+.6f)),sinf(atan2f(q.x,q.y-.165f)*11.f+.6f)*ss(.015f,.085f,sqrtf(q.x*q.x+(q.y-.165f)*(q.y-.165f))),ss(-.03f,.10f,q.z))+.0f;};
 static auto turA=[](V p){V q=H.in(p);return dot(q-V(0,.140f,.120f),nor(V(0,-1,.42)))+.012f*cosf(q.x*10);};
 static F cabelo=[](V p){V q=H.in(p);if(len(q-V(0,-.12f,0))>.60f)return len(q-V(0,-.12f,0))-.52f;float d=ell(q,V(0,.045,-.030),V(.226,.236,.240));d=smax(d,-(q.y-mix(-.24f,.205f,ss(-.10,.17,q.z))),.03);d=smin(d,cap(q,V(0,-.12,-.14),V(0,-.34,-.150),.140,.100)*.85f,.05);d=cb.d(q,d);return smax(d,mix(turE(p)+.018f,-.5f,ss(-.004f,.035f,turA(p))),.006f);};
 P.push_back({"cabelo","cabelo",V(-.40,.74,-.44),V(.40,1.66,.36),.0046,cabelo,[](V p,V n){float t=cb.tom(H.in(p));V c=mix(hex(0x130c0a),hex(0x4a332a),cl(.08f+.58f*t+.34f*n.y));return mix(c,hex(0x857a72),ss(.70,1.,t)*.45f);}});
 P.push_back({"turbante","pano",V(-.38,1.20,-.40),V(.38,1.74,.34),.0046,[](V p){V q=H.in(p);float d=smax(turE(p),turA(p),.022f);d=smax(d,-ell(q,V(0,.050,-.034),V(.236,.248,.248)),.01f);V k(.0,.205,.205);V w=q-k;d=smin(d,ell(rotm(V(),0,-38,0).in(w),V(),V(.050,.036,.030))+.004f*sinf(w.x*110),.02f);return d*.78f;},[](V p,V n){return hex(0xf2dfb6)*(1+.10f*fbm(p*20.f));}});
 P.push_back({"turbanteo","gema",V(-.08,1.44,.12),V(.08,1.60,.34),.0028,[](V p){V q=H.in(p)-V(.0,.212,.236);return ell(rotm(V(),0,-38,0).in(q),V(),V(.021,.017,.010));},[](V,V){return hex(0xb3202c);}});
 // túnica vermelha, sentada
 static Saia T;T.rx={{.72,.215},{.80,.196},{.955,.146},{1.10,.168},{1.19,.178},{1.27,.170},{1.32,.150}};T.rz={{.72,.190},{.80,.172},{.955,.126},{1.10,.150},{1.19,.143},{1.27,.112},{1.32,.100}};T.y0=.70;T.y1=1.300;
 T.dob=[](float th,float y){return .007f*ss(.95,1.08,y)*prega(th,9,y*4)+.010f*ss(1.0,.85,y)*prega(th,10,y*6);};
 static Saia U;U.rx={{.0,.300},{.20,.262},{.40,.232},{.54,.215}};U.rz={{.0,.200},{.20,.172},{.40,.150},{.54,.130}};U.oz={{.0,.250},{.40,.240},{.54,.215}};U.y0=.030;U.y1=.545;
 U.dob=[](float th,float y){float w=th+.24f*sinf(2*th+.6f)+.12f*sinf(3*th+2.f);return ss(.56,.20,y)*(.026f*prega(w,9,.8f+y*1.6f)+.011f*prega(w,16,y*3));};
 static F mgA=[](V p){return mangaS(p,oD+V(.02,-.012,0),mix(oD,cD,.5f),mix(oD,cD,.98f),.064,.064,.080,.050,.006,1);},mgB=[](V p){return mangaS(p,oE+V(-.02,-.012,0),cE,mix(cE,pE,.50),.064,.062,.084,.050,.006,2.2);};
 static V n1=nor(cD-oD);static F ctA=[](V p){return dot(p-mix(oD,cD,.90f),n1);},ctB=[](V p){return corteM(p,oE,cE,pE,.44f);};
 static auto gola=[](V p){return len(V(p.x,(p.y+B-1.300f)*.85f,p.z-.082f))-.080f;};
 static F colo=[](V p){float d=U.d(p);for(int s=-1;s<=1;s+=2)d=smin(d,cap(p,V(s*.085f,.500f,.0f),V(s*.110f,.512f,.300f),.128f,.118f),.05f);d+=.006f*sinf(p.x*52+p.z*14)*ss(.10,.24,p.z)*ss(.45,.6,p.y);return d;};
 static F ves=[](V p){V o(p.x,p.y+B,p.z);float d=T.d(o);V b(fabsf(o.x)-.064f,o.y-1.122f,o.z-.092f);d=smin(d,len(b)-.057f,.05f);d=smax(d,-gola(p),.012);d=smin(d,colo(p),.06f);float ca=ctA(p),c2=ctB(p);float a=smax(mgA(p),ca,.010),e=smax(mgB(p),c2,.010);a=smax(a,-max(mgA(p)+.013f,-ca-.06f),.005);e=smax(e,-max(mgB(p)+.013f,-c2-.07f),.005);float lm=o.y-1.302f;a=smax(a,lm,.01f);e=smax(e,lm,.01f);return smin(d,min(a,e),.03);};
 P.push_back({"vestido","pano",V(-.46,.01,-.32),V(.46,1.04,.52),.0054,ves,[](V p,V n){return hex(0xa82f35)*(1+.12f*fbm(p*20.f));}});
 P.push_back({"bordam","pano",V(-.46,.01,-.32),V(.46,1.04,.54),.0040,[](V p){float f=1e9;if(p.y<.30f){float an=U.ang(p)*16.f/(2*M_PI);float u=(an-floorf(an)-.5f)*2*M_PI/16*pf(p.y,U.rx);float lo=(fabsf(u)*.75f+fabsf(p.y-.150f))-.020f;f=max(fabsf(U.d(p))-.0050f,min(fabsf(p.y-.076f)-.016f,min(fabsf(p.y-.108f)-.0046f,min(fabsf(p.y-.192f)-.0046f,lo*.8f))));}
   if(p.y>.8f&&fabsf(p.x)<.13f&&p.z>0)f=min(f,max(fabsf(ves(p))-.0050f,fabsf(gola(p)-.012f)-.0100f));if(p.y>.52f&&p.y<1.0f){if(len(p-mix(oD,cD,.85f))<.13f)f=min(f,max(fabsf(mgA(p))-.0048f,min(fabsf(ctA(p)+.022f)-.011f,fabsf(ctA(p)+.046f)-.0042f)));if(len(p-mix(cE,pE,.35))<.15f)f=min(f,max(fabsf(mgB(p))-.0048f,min(fabsf(bandaM(p,oE,cE,pE,.44f)+.022f)-.011f,fabsf(bandaM(p,oE,cE,pE,.44f)+.046f)-.0042f)));}return f;},[](V,V){return hex(0xf0c468);}});
 P.push_back({"cinto","pano",V(-.24,.60,-.20),V(.24,.72,.24),.0040,[](V p){V o(p.x,p.y+B,p.z);float th=T.ang(o);float y=o.y-.958f+.010f*cosf(th);float d=max(T.d(o,.013f+.004f*sinf(y*180+th*2)),fabsf(y)-.036f);return smax(d,-T.d(o,-.004),.004)*.85f;},[](V p,V){return mix(hex(0xc99a3c),hex(0xf0cf86),cl(.5f+.7f*sinf(p.y*190)));}});
 // xale claro caído nos ombros
 static Saia S;S.rx={{.92,.262},{1.04,.250},{1.16,.236},{1.25,.214},{1.31,.176},{1.35,.140}};S.rz={{.92,.196},{1.04,.186},{1.16,.176},{1.25,.150},{1.31,.126},{1.35,.115}};S.y0=.915;S.y1=1.338;
 S.dob=[](float th,float y){float w=th+.2f*sinf(2*th+1.f);return ss(1.32,1.05,y)*(.022f*prega(w,10,1.6f+y*5)+.008f*prega(w,17,y*7));};
 static auto xa=[](V o){float a=fabsf(atan2f(o.x,o.z+.02f));return (mix(1.55f,.78f,ss(.95,1.28,o.y))-a)*.20f;};
 // o xale cobre os ombros e o alto das mangas
 static V m1=mix(oD,cD,.50f),m2=mix(oE,cE,.46f),n2=nor(cE-oE);
 static F xo=[](V p){V o(p.x,p.y+B,p.z);float a=min(cap(p,oD+V(.02f,-.004f,0),cD,.079f,.090f),cap(p,oE+V(-.02f,-.004f,0),cE,.079f,.092f));return smin(S.d(o),a,.045f);};
 static auto xb=[](V p){return max(ss(.12f,.10f,len(p-m1))>0?dot(p-m1,n1):-1.f,ss(.12f,.10f,len(p-m2))>0?dot(p-m2,n2):-1.f);};
 static F xale=[](V p){V o(p.x,p.y+B,p.z);float s=xo(p);float d=max(s,-(s+.015f));d=smax(d,xa(o),.010f);if(p.x<0){float k=dot(p-m1,n1);if(k>-.05f)d=smax(d,k,.006f);}else{float k=dot(p-m2,n2);if(k>-.05f)d=smax(d,k,.006f);}
  float br=min(min(cap(p,mix(oD,cD,.66f),cD,.094f,.094f),cap(p,mix(oE,cE,.62f),cE,.094f,.094f)),min(cap(p,cD,pD,.10f,.10f),cap(p,cE,pE,.10f,.10f)));d=smax(d,-br,.02f);return d*.85f;};
 P.push_back({"xale","pano",V(-.38,.58,-.26),V(.38,1.08,.24),.0044,xale,[](V p,V){return hex(0xf2dfb6)*(1+.08f*fbm(p*22.f));}});
 P.push_back({"xaleb","pano",V(-.38,.58,-.26),V(.38,1.08,.24),.0036,[](V p){V o(p.x,p.y+B,p.z);float f=fabsf(xa(o)+.016f)-.0070f;f=min(f,max(fabsf(o.y-.945f)-.0085f,xa(o)));if(o.y>1.0f)f=min(f,max(fabsf(xb(p)+.016f)-.0070f,xa(o)));return max(fabsf(xale(p))-.0046f,f);},[](V,V){return hex(0x9c2a30);}});
 P.push_back({"joias","ouro",V(-.46,.62,-.10),V(.46,1.34,.44),.0028,[](V p){V q=H.in(p);V e(fabsf(q.x)-.214f,q.y+.070f,q.z-.022f);float d=sph(e,V(0,0,0),.0085);d=min(d,len(V(len(V(0,e.y+.034f,e.z))-.0260f,e.x,0))-.0052f);for(int k=0;k<2;k++){V n=nor(pE-cE);V a=p-mix(cE,pE,k?.90f:.79f);float h=dot(a,n);d=min(d,len(V(len(a-n*h)-.0330f,h,0))-.0064f);}
   V t(p.x,p.y+B,p.z);if(t.y<1.36f&&t.y>1.08f&&t.z>-.02f){float an=atan2f(t.x,t.z+.02f);float s=min(pele(p),ves(p));for(int k=0;k<2;k++){float y0=1.306f-.018f*k-(.044f+.030f*k)*powf(max(cosf(an),0.f),2);float r=sqrtf(t.x*t.x+(t.z+.02f)*(t.z+.02f));float N=k?16:20;float w=an*N/M_PI;w=(w-floorf(w)-.5f)*M_PI/N*r;if(fabsf(an)<1.0f)d=min(d,len(V(w*.9f,t.y-y0,s-.003f))-(k?.0092f:.0075f));}}return d*.8f;},[](V,V){return hex(0xf2b83e);}});
 P.push_back({"erguej","ouro",V(-.44,.70,.10),V(-.24,.90,.36),.0028,[](V p){float d=1e9;V n=nor(pD-cD);for(int k=0;k<3;k++){V a=p-mix(cD,pD,.60f+.13f*k);float h=dot(a,n);d=min(d,len(V(len(a-n*h)-(.0375f-.0022f*k),h,0))-.0064f);}return d*.8f;},[](V,V){return hex(0xf2b83e);}});
 P.push_back({"couro","couro",V(-.24,-.01,.30),V(.24,.09,.58),.0044,[](V p){V a(fabsf(p.x),p.y,p.z);float d=ell(a,V(.100,.036,.455),V(.046,.030,.076));return smax(d,.012f-p.y,.006f);},[](V p,V){return hex(0x7a4a2a);}});
 // rolo aberto no colo
 static M ro=rotm(V(.030,.648,.232),4,20,2);
 P.push_back({"rolo","pano",V(-.18,.54,.06),V(.24,.76,.42),.0036,[](V p){V q=ro.in(p);float o=.010f*cosf(q.x*22);float d=box(q-V(0,-.004f+o*.6f,0),V(.115,.0042,.088),.003f);for(int s=-1;s<=1;s+=2)d=min(d,cyl(V(q.y-.006f,q.z,q.x-s*.122f),.0205f,.092f,.003f));return d*.85f;},[](V p,V n){V q=ro.in(p);float li=ss(.0022,.0008,fabsf(q.z-roundf(q.z/.0165f)*.0165f))*(fabsf(q.z)<.070f&&fabsf(q.x)<.095f&&n.y>.5f?1:0)*ss(-.35,.1,nz(q*V(120,0,60)));return mix(hex(0xf0dcae)*(1+.10f*fbm(p*26.f)),hex(0x5a3a24),li*.75f);}});
 P.push_back({"roloc","madeira",V(-.18,.54,.06),V(.24,.76,.42),.0032,[](V p){V q=ro.in(p);float d=1e9;for(int s=-1;s<=1;s+=2)for(int t=-1;t<=1;t+=2){V c(s*.122f,.006f,t*.100f);d=min(d,cap(q,c-V(0,0,t*.02f),c,.0085,.0085));d=min(d,sph(q,c+V(0,0,t*.006f),.0125f));}return d;},[](V p,V){return hex(0x7a4c28);}});
 // assento de pedra com pano
 P.push_back({"assento","chao",V(-.36,-.03,-.34),V(.36,.44,.20),.0056,[](V p){float d=box(p-V(0,.185f,-.080f),V(.285,.200,.205),.030f)+.012f*fbm(p*9.f,3);return d*.85f;},[](V p,V n){return mix(hex(0x9a8d7a),hex(0xd4c7b0),cl(.4f+.7f*fbm(p*14.f)+.3f*n.y));}});
 // palmeira: tronco, folhas e tâmaras
 static V KR(.115,1.905,-.330);static Chain tr=curva({V(.330,-.03,-.400),V(.355,.55,-.430),V(.285,1.20,-.415),V(.170,1.70,-.355),KR},.078f,.062f,.056f,40);
 P.push_back({"tronco","madeira",V(.02,-.04,-.56),V(.50,2.00,-.22),.0052,[](V p){float m=1e9,sA=0,s=0;for(size_t i=0;i+1<tr.p.size();i++){V a=tr.p[i],ba=tr.p[i+1]-a;float L=len(ba);float h=cl(dot(p-a,ba)/(L*L));float d=len(p-a-ba*h)-mix(tr.r[i],tr.r[i+1],h);if(d<m){m=d;sA=s+h*L;}s+=L;}if(m>.05f)return m-.02f;V c=tr.p[0];float a=atan2f(p.z-mix(c.z,KR.z,cl(p.y/1.9f)),p.x-mix(c.x,KR.x,cl(p.y/1.9f)));float v=sA/.070f+.16f*sinf(a*4+floorf(sA/.070f)*2);float f=v-floorf(v);return (m-.0135f*(1-f)*ss(0,.12f,f)+.003f*sinf(a*14))*.75f;},[](V p,V n){return mix(hex(0x6b482c),hex(0xb58a5c),cl(.45f+.6f*n.y+.5f*fbm(p*V(16,30,16))));}});
 // folhas: duas peças que a página repete em volta da copa (origem no alto do tronco, para a frente em +z)
 static auto folha=[](V p,const Chain&c,float Wd){float m=1e9,s=0,tot=0;if(c.bb(p)>.12f)return c.bb(p)-.02f;for(size_t i=0;i+1<c.p.size();i++)tot+=len(c.p[i+1]-c.p[i]);for(size_t i=0;i+1<c.p.size();i++){V a=c.p[i],ba=c.p[i+1]-a;float L=len(ba);float h=cl(dot(p-a,ba)/(L*L));V w=p-a-ba*h;V t=ba*(1/L);V nn=nor(V(0,1,0)-t*t.y);V la=cross(t,nn);float n=dot(w,nn),l=fabsf(dot(w,la)),u=(s+h*L)/tot;float W=Wd*powf(max(sinf(M_PI*cl(.10f+.90f*u,.0f,.985f)),0.f),.62f);float ph=(s+h*L)*132.f-l*56.f;float gap=(-cosf(ph)-.34f)*.0082f*ss(.008f,.030f,l);float e=max(fabsf(n+l*.42f+l*l*1.6f)-.0056f,max(l-W,-gap-.0010f));float ex=fabsf(dot(w,t));e=max(e,ex-.012f)*.62f;float ra=len(w)-mix(c.r[i],c.r[i+1],h);m=min(m,min(e,ra));s+=L;}return m;};
 static Chain fa=curva({V(0,.01,0),V(0,.215,.186),V(0,.155,.422),V(0,-.15,.62)},.0125f,.0085f,.0040f,18),fc=curva({V(0,.0,0),V(0,.10,.15),V(0,-.01,.34),V(0,-.30,.50)},.0125f,.0085f,.0040f,16);
 static C cfo=[](V p,V n){float r=len(V(p.x,0,p.z));return mix(hex(0x2f5522),hex(0x9dbb4c),cl(.05f+1.25f*r+.25f*n.y+.25f*nz(p*24.f)));};
 P.push_back({"palmaa","chao",V(-.13,-.24,-.03),V(.13,.27,.66),.0050,[](V p){return folha(p,fa,.098f);},cfo});
 P.push_back({"palmab","chao",V(-.12,-.38,-.03),V(.12,.16,.54),.0050,[](V p){return folha(p,fc,.088f);},cfo});
 static vector<V>ta;if(ta.empty())for(int c=0;c<4;c++){float a=c*1.57f+.9f;V o=KR+V(sinf(a)*.085f,-.050f,cosf(a)*.085f);for(int i=0;i<15;i++){float t=i/14.f;ta.push_back(o+V((hsh(i*3.f+c)-.5f)*.075f*(.5f+t),-.150f*t,(hsh(i*7.f+c)-.5f)*.075f*(.5f+t)));}}
 P.push_back({"tamaras","gema",KR-V(.20,.26,.20),KR+V(.20,.02,.20),.0036,[](V p){float d=1e9;for(auto&t:ta)d=min(d,ell(p,t,V(.0125,.0185,.0125)));return d;},[](V p,V){return mix(hex(0x7a3412),hex(0xc9742a),cl(.5f+nz(p*50.f)));}});
 static const V tc[4]={V(.300,.016,.300),V(-.420,.016,.250),V(.460,.016,-.020),V(-.330,.016,.430)};
 P.push_back({"tamarac","gema",V(-.48,-.01,-.08),V(.52,.05,.48),.0034,[](V p){float d=1e9;for(int i=0;i<4;i++)d=min(d,ell(rotm(tc[i],i*70,0,80).in(p),V(),V(.0125,.0185,.0125)));return d;},[](V p,V){return hex(0xa3541c);}});
 // monte gramado
 P.push_back({"base","chao",V(-.78,-.20,-.78),V(.78,.05,.78),.0068,[](V p){float a=atan2f(p.z,p.x),r=sqrtf(p.x*p.x+p.z*p.z);float R0=.700f+.012f*sinf(5*a+2.1f)+.008f*sinf(9*a+.3f);float d=smax(max(r-R0,-p.y-.168f),p.y+.004f-.012f*nz(p*V(4,0,4)),.040f);if(p.y<-.045f)d+=.016f*fabsf(fbm(p*V(8,13,8),3));return d*.85f;},[](V p,V n){V t=mix(hex(0x8a5f38),hex(0xc59660),cl(.45f+.8f*fbm(p*V(7,14,7))));V v=mix(hex(0x6f8f3e),hex(0xa9bf5e),cl(.5f+1.1f*fbm(p*11.f)));return mix(t,v,ss(-.050,-.024,p.y+.014f*nz(p*20.f)));}});
 static vector<Chain>cp;if(cp.empty())for(int i=0;i<46;i++){float a=hsh(i*1.7f)*6.283f,r=.66f*sqrtf(.12f+.88f*hsh(i*3.3f+1));V b(r*cosf(a),-.004,r*sinf(a));if((fabsf(b.x)<.33f&&b.z<.16f&&b.z>-.32f)||(fabsf(b.x)<.30f&&b.z>0&&b.z<.55f)||len(b-V(.33f,0,-.40f))<.10f)continue;for(int j=0;j<4;j++){float q=j*1.571f+i;float h=.038+.040*hsh(i*5+j);V t=b+V(cosf(q)*.024,h,sinf(q)*.024);cp.push_back(curva({b+V(cosf(q)*.006,0,sinf(q)*.006),mix(b,t,.5)+V(0,.008,0),t},.0068,.0055,.0018,4));}}
 P.push_back({"capim","chao",V(-.72,-.03,-.72),V(.72,.12,.72),.0040,[](V p){float d=1e9;for(auto&c:cp){float b=c.bb(p);if(b<d)d=min(d,max(b,0.f)>.03f?b:c.d(p));}return d;},[](V p,V){return mix(hex(0x55782f),hex(0xb5c95a),cl(p.y*13+.3f*nz(p*20.f)));}});
 V d0=nor(pD-cD),ax=nor(cross(d0,V(-.10f,1,.10f)));
 char b_[200];string x;snprintf(b_,200,",\"cotovelo\":[%f,%f,%f],\"giro\":[%f,%f,%f],\"copa\":[%f,%f,%f],\"repete\":{\"palmaa\":[",cD.x,cD.y,cD.z,ax.x,ax.y,ax.z,KR.x,KR.y,KR.z);x=b_;
 for(int i=0;i<9;i++){float a=i*2*M_PI/9+.25f+.16f*(hsh(i*9.f)-.5f),L=.92f+.16f*hsh(i*3.f);snprintf(b_,200,"%s[0,0,0,%.3f,%.3f,%.3f,%.3f]",i?",":"",a,L,.80f+.45f*hsh(i*5.f),L);x+=b_;}x+="],\"palmab\":[";
 for(int i=0;i<5;i++){float a=.35f+i*1.225f+.1f*(hsh(i*9.f)-.5f),L=.92f+.16f*hsh(i*3.f+1);snprintf(b_,200,"%s[0,0,0,%.3f,%.3f,%.3f,%.3f]",i?",":"",a,L,.80f+.40f*hsh(i*5.f+2),L);x+=b_;}x+="]}";
 meta=metaJ(R,H,"#4a2f18",x.c_str());return P;}
