// homem que mede a cama com o antebraço: túnica até o joelho, cinto, faixa na cabeça e sandálias
#include "corpo.h"
vector<Parte> medidor(string&meta){vector<Parte>P;auto poe=[&](int cam,Parte q){camadaDe[q.nome]=cam;P.push_back(q);};
 static Corpo B;B.f=1.02f;Rosto&R=B.R;R.velho=.30;R.pele=hex(0xb67f58);R.labio=hex(0xa0614f);R.iris=hex(0x4a3020);R.palp=.24;R.sorri=.95;R.maxi=1.05;R.olhary=-.10;
 B.mD=Mao{.10,.12,.08,.05,.06,1.0};B.mE=Mao{.32,.42,.30,.25,.05,1.0};
 poePele(B,poe,.0048f,false);
 // cabelo e barba curta, escuros com alguns fios claros
 static auto lin=[](float a){float c=cosf(a);return c>0?mix(-.04f,.150f,ss(.15f,.8f,c)):mix(-.04f,-.190f,ss(0,.6f,-c));};
 static Mechas mc=cabeloCurto(230,.0215f,.62f,1,lin);
 static F cabelo=[](V p){V q=B.hd(p);float l=len(q);if(l>.42f)return (l-.34f)*B.KH;float d=ell(q,V(0,.045,-.028),V(.228,.236,.238));d=smax(d,lin(atan2f(q.x,q.z+.026f))+.004f-q.y,.02);return mc.d(q,d)*B.KH;};
 static Mechas bb;if(bb.c.empty()){bb.k=.0075;for(int c=0;c<3;c++){int N=c==2?11:19;for(int i=0;i<=N;i++){float u=2.f*i/N-1+(c==1?1.f/N:0);if(fabsf(u)>1)continue;float a=u*(c==2?52:84)*M_PI/180,au=fabsf(u);V r0(.198f*sinf(a),-.176f+.195f*powf(au,2.1f)+(c==1?.026f:0),.010f+.158f*cosf(a)-.02f*au);if(c==2)r0=V(.090f*sinf(a)*1.2f,-.162f+.012f*au,.198f-.05f*au*au);
    float lg=-.262f+.080f*powf(au,2.f)+.020f*hsh(i*3.7f+c*5);V t(.140f*u,lg,.150f-.075f*au+.016f*(c==2));V m=mix(r0,t,.5)+V(.020f*u,0,.026f);bb.c.push_back(curva({r0,m,t},.0185f,.0205f,.0060f,12,.006f,8.f,i*2.1f+c));}}
   for(int s=-1;s<=1;s+=2)for(int i=0;i<4;i++){float o=i/3.f;bb.c.push_back(curva({V(s*(.006f+.004f*i),-.081f-.006f*i,.226f-.003f*i),V(s*(.045f+.008f*o),-.097f-.010f*o,.212f),V(s*(.082f+.012f*o),-.140f-.010f*o,.188f)},.0092f,.0112f,.004f,12,.003f,8,i));}
   for(int s=-1;s<=1;s+=2)for(int i=0;i<4;i++){float y=.06f-.035f*i;bb.c.push_back(curva({V(s*.211f,y,.052f-.004f*i),V(s*.213f,y-.05f,.062f),V(s*.203f,y-.10f,.070f)},.013f,.016f,.008f,8,.003f,6,i));}}
 static F barba=[](V p){V q=B.hd(p);float l=len(q-V(0,-.18f,.10f));if(l>.34f)return (l-.26f)*B.KH;float d=ell(q,V(0,-.205,.112),V(.130,.060,.078));d=smax(d,q.y+.175f,.03);return bb.d(q,d)*B.KH;};
 static auto gris=[](V p,V n){V q=B.hd(p);float t=nz(q*46.f)*.5f+.5f;return mix(hex(0x20150f),hex(0x5b4636),cl(.10f+.55f*t+.25f*n.y));};
 poe(0,{"cabelo","cabelo",V(-.24,1.42,-.24),V(.24,1.95,.30),.0044,cabelo,gris});poe(0,{"barba","cabelo",V(-.22,1.36,-.02),V(.22,1.74,.32),.0038,barba,gris});
 poe(0,{"sobr","cabelo",V(-.24,1.4,-.1),V(.24,1.9,.34),.0024,[](V p){return sobr(B.hd(p),B.R,.0145,.004,.010)*B.KH;},[](V,V){return hex(0x241811);}});
 // faixa torcida na cabeça
 poe(0,{"faixa","linho",V(-.26,1.62,-.26),V(.26,1.86,.30),.0040,[](V p){static M w=rotm(V(0,.118f,-.022f),0,-8,0);V u=w.in(B.hd(p));float an=atan2f(u.x,u.z);float r=sqrtf(u.x*u.x+u.z*u.z*.95f)-.246f;float d=sqrtf(r*r+u.y*u.y*.55f)-.026f-.0035f*sinf(an*26+u.y*150);V k(-.205f,.010f,-.120f);d=smin(d,ell(u,k,V(.030,.034,.040)),.012f);return d*B.KH*.85f;},[](V p,V){V u=B.hd(p);float a=atan2f(u.x,u.z);return mix(hex(0xe9dcc0),hex(0xa33a2a),ss(.55f,.7f,.5f+.5f*sinf(a*26+u.y*150)));}});
 // túnica
 static Saia T;T.rx={{.46,.300},{.70,.252},{.94,.196},{1.12,.214},{1.26,.205},{1.34,.158},{1.42,.092}};T.rz={{.46,.262},{.70,.212},{.94,.156},{1.12,.166},{1.26,.150},{1.34,.122},{1.42,.088}};T.y0=.46;T.y1=1.412;
 T.dob=[](float th,float y){float w=th+.26f*sinf(2*th+.7f)+.14f*sinf(3*th+2.f);float b=ss(.96,.5,y);return b*(.028f*prega(w,9,1.1f+y*1.1f)+.012f*prega(w,15,2.f-y*2.f))+.009f*ss(.98,1.12,y)*ss(1.34,1.2,y)*prega(w,9,.5f+y*5);};
 static F tun=[](V p){float d=T.d(p);d=smax(d,-max(T.d(p,-.020f),p.y-.60f),.01);d=smax(d,-cap(p,V(0,1.375,.020),V(0,1.60,.05),.078,.098),.010);
  for(int l=-1;l<=1;l+=2){V q=esp(p,l);if(q.x<.05f||q.y<.9f)continue;d=smin(d,mangaV(q,JS+V(-.022,.010,0),mix(JS,JE,.5f),mix(JS,JE,1.02f),.090f,.080f,.090f,.006f,l*1.f),.045f);}return d;};
 static V OC=hex(0xb9803f),BO=hex(0x5d2a22);
 static auto orla=[](V p){float f=min(fabsf(p.y-.500f)-.013f,fabsf(p.y-.545f)-.005f);if(p.y>.9f){V q=esp(p,p.x>0?1:-1);float s=dot(q-JS,nor(JE-JS))/len(JE-JS);if(q.x>.22f)f=min(f,(fabsf(s-.95f)-.035f)*.27f);float g=len(V(p.x,(p.y-1.42f)*.9f,p.z-.03f));if(q.x<.16f)f=min(f,fabsf(g-.098f)-.010f);}return f;};
 poe(1,{"tunica","pano",V(-.44,.42,-.34),V(.44,1.47,.36),.0052,tun,[](V p,V n){V c=OC*(1+.10f*fbm(p*22.f));return mix(BO,c,ss(-.0025f,.0025f,orla(p)));}});
 static F cin=[](V p){float th=T.ang(p);float y=p.y-.935f-.010f*sinf(th+.6f);float d=max(T.d(p,.018f+.003f*sinf(y*170+sinf(th*2)*1.2f)),fabsf(y)-.034f);d=smax(d,-T.d(p,-.004),.004);V k(-.060,.930,.165);d=smin(d,ell(p,k,V(.028,.030,.016)),.012);
  if(p.z>0&&p.y<.94f&&p.y>.60f){float o=T.d(p);for(int i=0;i<2;i++){float u=(.93f-p.y)/.3f,xc=-.060f+(i?.06f*u:-.04f*u),fim=i?.650f:.690f;d=smin(d,max(max(fabsf(o-.0085f)-.0058f,fabsf(p.x-xc)-(.015f+.010f*u)),max(fim-p.y,p.y-.94f)),.005f);}}return d*.8f;};
 poe(2,{"cinto","pano",V(-.27,.58,-.24),V(.27,1.02,.32),.0044,cin,[](V p,V){return mix(hex(0x7b2f25),hex(0xd9b071),ss(.3f,.6f,sinf(p.y*170)));}});
 // sandálias
 for(int l=-1;l<=1;l+=2)poe(0,{l<0?"sandD":"sandE","couro",l<0?V(-.24,-.02,-.12):V(.02,-.02,-.12),l<0?V(-.02,.16,.22):V(.24,.16,.22),.0040,[l](V p){V t=(l>0?B.pE:B.pD).in(p);float a=peA(t,l>0?-1.f:1.f)-.0045f;float t1=fabsf(t.z-.088+.25*t.y)-.009,t2=fabsf(t.y-.082)-.008,t3=fabsf(t.z-.046+.55*(t.y-.03))-.008;return min(sola(t),max(a,min(t1,min(t2,t3))));},[](V p,V){return hex(0x6d4226)*(1+.2f*fbm(p*30.f));}});
 meta="{"+B.olhos("#4a3020")+"}";return P;}
