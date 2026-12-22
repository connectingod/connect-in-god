// Paulo na casa alugada em Roma (Atos 28:16, 30): homem mais velho, calvo na frente, barba comprida, túnica longa e manto. O rosto é do desenho: segue a tradição, não uma descrição da Bíblia
#include "corpo.h"
vector<Parte> paulo(string&meta){vector<Parte>P;auto poe=[&](int cam,Parte q){camadaDe[q.nome]=cam;P.push_back(q);};
 static Corpo B;B.f=.94f;B.KH=.695f;B.H=rotm(V(0,1.622f,.034f),0,0,0);Rosto&R=B.R;R.velho=.85;R.pele=hex(0xb98560);R.labio=hex(0x9c5f4e);R.iris=hex(0x43301f);R.palp=.30;R.sorri=.75;R.maxi=1.0;R.olhary=-.10;
 B.mD=Mao{.75,.85,.50,.95,.02,1.0};B.mE=Mao{.22,.28,.18,.15,.06,1.0};
 poePele(B,poe,.0048f,false);
 for(auto&q:P)if(q.nome=="bracoD"||q.nome=="bracoE"){int l=q.nome=="bracoD"?-1:1;F g=q.f;q.f=[g,l](V p){V a=esp(p,l);float L=len(JW-JE),s=dot(a-JE,nor(JW-JE))/L;return smax(g(p),(.35f-s)*L,.004f);};}
 // a túnica comprida esconde a perna: fica só do tornozelo para baixo
 for(auto&q:P)if(q.nome=="pernaD"||q.nome=="pernaE"){F g=q.f;q.f=[g](V p){return smax(g(p),p.y-.215f,.004f);};}
 static auto lin=[](float a){float c=cosf(a);return c>0?mix(-.03f,.10f,ss(.10f,.5f,c)):mix(-.03f,-.200f,ss(0,.6f,-c));};
 static Mechas mc=cabeloCurto(260,.0205f,.50f,5,lin);
 // coroa de cabelo: calvo no alto e na frente
 static F cabelo=[](V p){V q=B.hd(p);float l=len(q);if(l>.42f)return (l-.34f)*B.KH;float a=atan2f(q.x,q.z+.026f);float d=ell(q,V(0,.045,-.028),V(.226,.234,.236));d=smax(d,lin(a)+.004f-q.y,.02);d=mc.d(q,d);d=smax(d,q.y-mix(.045f,.165f,ss(.35f,-.75f,cosf(a))),.018f);d=smax(d,(cosf(a)-.42f)*.2f,.02f);return d*B.KH;};
 static auto gris=[](V p,V n){V q=B.hd(p);float t=nz(q*46.f)*.5f+.5f;return mix(hex(0x7b7268),hex(0xd9d2c6),cl(.15f+.65f*t+.25f*n.y));};
 poe(0,{"cabelo","cabelo",V(-.24,1.40,-.24),V(.24,1.92,.28),.0044,cabelo,gris});
 static Mechas bb;if(bb.c.empty()){bb.k=.0078;for(int c=0;c<3;c++){int N=c==2?11:19;for(int i=0;i<=N;i++){float u=2.f*i/N-1+(c==1?1.f/N:0);if(fabsf(u)>1)continue;float a=u*(c==2?52:84)*M_PI/180,au=fabsf(u);V r0(.200f*sinf(a),-.176f+.198f*powf(au,2.1f)+(c==1?.026f:0),.010f+.158f*cosf(a)-.02f*au);if(c==2)r0=V(.090f*sinf(a)*1.2f,-.162f+.012f*au,.198f-.05f*au*au);
    float lg=-.395f+.225f*powf(au,1.35f)+.022f*hsh(i*3.7f+c*5);V t(.088f*u,lg,.150f-.060f*au+.018f*(c==2));V m=mix(r0,t,.5)+V(.034f*u,0,.030f);bb.c.push_back(curva({r0,m,t},.0185f,.0210f,.0050f,13,.008f,9.f,i*2.1f+c));}}
   for(int s=-1;s<=1;s+=2)for(int i=0;i<4;i++){float o=i/3.f;bb.c.push_back(curva({V(s*(.006f+.004f*i),-.081f-.006f*i,.226f-.003f*i),V(s*(.045f+.008f*o),-.099f-.010f*o,.212f),V(s*(.084f+.012f*o),-.152f-.010f*o,.188f)},.0092f,.0116f,.004f,12,.003f,8,i));}
   for(int s=-1;s<=1;s+=2)for(int i=0;i<4;i++){float y=.05f-.035f*i;bb.c.push_back(curva({V(s*.211f,y,.052f-.004f*i),V(s*.213f,y-.05f,.062f),V(s*.203f,y-.10f,.070f)},.013f,.016f,.008f,8,.003f,6,i));}}
 static F barba=[](V p){V q=B.hd(p);float l=len(q-V(0,-.21f,.10f));if(l>.36f)return (l-.28f)*B.KH;float d=ell(q,V(0,-.235,.114),V(.108,.100,.072));d=smax(d,q.y+.175f,.03);return bb.d(q,d)*B.KH;};
 poe(0,{"barba","cabelo",V(-.22,1.28,-.02),V(.22,1.72,.32),.0040,barba,gris});
 poe(0,{"sobr","cabelo",V(-.24,1.4,-.1),V(.24,1.9,.34),.0024,[](V p){return sobr(B.hd(p),B.R,.0165,.002,.010)*B.KH;},[](V,V){return hex(0x8d857a);}});
 // túnica comprida, de mangas longas
 static Saia T;T.rx={{.13,.262},{.40,.246},{.70,.222},{.94,.188},{1.12,.206},{1.26,.200},{1.34,.156},{1.42,.092}};T.rz={{.13,.232},{.40,.214},{.70,.188},{.94,.152},{1.12,.162},{1.26,.148},{1.34,.121},{1.42,.088}};T.y0=.13;T.y1=1.412;
 T.dob=[](float th,float y){float w=th+.24f*sinf(2*th+.7f)+.12f*sinf(3*th+2.f);float b=ss(.98,.4,y);return b*(.022f*prega(w,9,1.1f+y*1.0f)+.009f*prega(w,15,2.f-y*2.f))+.007f*ss(.98,1.12,y)*ss(1.34,1.2,y)*prega(w,8,.5f+y*4);};
 static F tun=[](V p){float d=T.d(p);d=smax(d,-max(T.d(p,-.020f),p.y-.30f),.008);d=smax(d,-cap(p,V(0,1.375,.020),V(0,1.60,.05),.078,.098),.010);for(int l=-1;l<=1;l+=2){V q=esp(p,l);if(q.x<.05f||q.y<.75f)continue;d=smin(d,mangaV(q,JS+V(-.022,.010,0),JE+V(0,-.004f,0),mix(JE,JW,.86f),.088f,.076f,.084f,.005f,l*1.f,.012f,.05f),.042f);}return d;};
 poe(1,{"tunica","pano",V(-.54,.10,-.30),V(.54,1.47,.32),.0056,tun,[](V p,V){return hex(0xeadfc8)*(1+.08f*fbm(p*22.f));}});
 // manto: passa pelo ombro esquerdo e envolve o corpo, deixando livre o braço direito
 static const V NM=nor(V(-.86f,.52f,.0f));
 static auto plano=[](V p){float curva_=.040f*sinf((p.y-1.0f)*7.f);return dot(p-V(-.070f,1.215f,0),NM)-.050f*ss(.05f,-.10f,p.z)+curva_*.3f;};
 static F man=[](V p){float w=plano(p);float pr=.010f*sinf(w*62.f+.9f*sinf(p.y*9.f))*ss(-.002f,-.05f,w)*ss(-.62f,-.20f,w);float d=fabsf(T.d(p,.026f)-pr)-.0062f;d=smax(d,w,.006f);d=smax(d,.335f+.10f*p.x-p.y,.006f);d=smax(d,p.y-1.44f,.01f);
   {V q=p;if(q.x>.05f&&q.y>.72f){float m=mangaV(q,JS+V(-.045,.022,0),mix(JS,JE,.55f),mix(JS,JE,1.12f),.112f,.106f,.120f,.004f,1.3f,.013f,.05f);d=smin(d,m,.040f);}}
   d=smax(d,-cap(p,V(0,1.375,.020),V(0,1.60,.05),.092,.110),.010);d=min(d,max(sqrtf(powf(w+.004f,2)+powf(T.d(p,.026f),2))-.0125f,max(.36f-p.y,p.x-.10f)));return d*.85f;};
 poe(2,{"tunicam","pano",V(-.42,.26,-.36),V(.50,1.52,.38),.0060,man,[](V p,V){float w=plano(p);float f=fabsf(w+.034f)-.007f;V c=hex(0x55694a)*(1+.10f*fbm(p*18.f));if(p.x>.18f&&p.y>.8f)return c;return mix(hex(0xc9a45c),c,ss(-.002f,.002f,f));}});
 for(int l=-1;l<=1;l+=2)poe(0,{l<0?"sandD":"sandE","couro",l<0?V(-.24,-.02,-.12):V(.02,-.02,-.12),l<0?V(-.02,.16,.22):V(.24,.16,.22),.0044,[l](V p){V t=(l>0?B.pE:B.pD).in(p);float a=peA(t,l>0?-1.f:1.f)-.0045f;float t1=fabsf(t.z-.088+.25*t.y)-.009,t2=fabsf(t.y-.082)-.008,t3=fabsf(t.z-.046+.55*(t.y-.03))-.008;return min(sola(t),max(a,min(t1,min(t2,t3))));},[](V p,V){return hex(0x5f3a22)*(1+.2f*fbm(p*30.f));}});
 meta="{"+B.olhos("#43301f")+"}";return P;}
