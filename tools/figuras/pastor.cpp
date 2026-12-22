// Davi moço (1 Samuel 17:40-42): ruivo, túnica curta de pastor, cinto e sacola. A funda e o cajado são feitos pela página
#include "corpo.h"
vector<Parte> pastor(string&meta){vector<Parte>P;auto poe=[&](int cam,Parte q){camadaDe[q.nome]=cam;P.push_back(q);};
 static Corpo B;B.f=.98f;B.KH=.715f;B.H=rotm(V(0,1.627f,.035f),0,0,0);Rosto&R=B.R;R.jovem=.50;R.fem=.06;R.pele=hex(0xd39c75);R.labio=hex(0xb46656);R.sarda=.8;R.iris=hex(0x6b4a22);R.palp=.22;R.sorri=.75;R.maxi=1.0;
 B.mD=Mao{1.05,1.25,.85,.90,.02,1.0};B.mE=Mao{.45,.60,.40,.35,.06,1.0};
 poePele(B,poe,.0048f,false);
 // cabelo ruivo em cachos
 static vector<pair<V,V>>cx;static vector<float>cr;if(cx.empty()){const int N=250;for(int i=0;i<N;i++){float y=1-2*(i+.5f)/N,r=sqrtf(1-y*y),a=i*2.399963f;V n(r*cosf(a),y,r*sinf(a));V c=V(0,.035,-.022)+V(n.x*.236,n.y*.248,n.z*.246);
    float lim=n.z>.25f?mix(.112f,.170f,ss(.25,.85,n.z))+.018f*sinf(n.x*8+1):(n.z>-.15f?mix(-.055f,.118f,ss(-.15,.25,n.z)):-.215f);if(c.y<lim)continue;if(fabsf(c.x)>.185&&fabsf(c.z+.01)<.055&&c.y<.055)continue;c=c+n*(.012f*hsh(i*7.7f));cx.push_back({c,n});cr.push_back(.043+.016*hsh(i*3.1f));}
    for(auto k:{V(-.105,.178,.176),V(-.045,.196,.196),V(.020,.166,.214),V(.066,.196,.192),V(.125,.168,.160),V(-.155,.140,.140),V(.172,.128,.120)}){cx.push_back({k,nor(k)});cr.push_back(.045);}}
 static F cabelo=[](V p){V q=B.hd(p);float l0=len(q);if(l0>.42f)return (l0-.36f)*B.KH;float d=ell(q,V(0,.045,-.030),V(.228,.236,.236));d=smax(d,-(q.y-mix(-.20f,.178f,ss(-.12,.20,q.z))),.03);
  for(size_t i=0;i<cx.size();i++){V w=q-cx[i].first;float l=len(w)-cr[i];if(l>d+.03)continue;V n=cx[i].second;V u=nor(cross(n,V(.21,1,.33)));V v=cross(n,u);float a=atan2f(dot(w,v),dot(w,u)),ro=sqrtf(max(dot(w,w)-dot(w,n)*dot(w,n),0.f));l+=.0062f*sinf(a+ro*150.f*(i&1?1:-1)+i)*ss(0,.012,ro);d=smin(d,l*.8f,.010);}return d*B.KH;};
 static V RU=hex(0x94401c);
 poe(0,{"cabelo","cabelo",V(-.27,1.40,-.28),V(.27,1.92,.26),.0044,cabelo,[](V p,V n){V q=B.hd(p);float t=.5f+.5f*nz(q*38.f);return mix(RU*.62f,V(RU.x*1.35,RU.y*1.5,RU.z*1.5),cl(.25f+.5f*t+.3f*n.y));}});
 poe(0,{"sobr","cabelo",V(-.24,1.4,-.1),V(.24,1.9,.34),.0024,[](V p){return sobr(B.hd(p),B.R,.0125,.004,.010)*B.KH;},[](V,V){return RU*.62f;}});
 // túnica curta com mangas até perto do cotovelo
 static Saia T;T.rx={{.48,.296},{.70,.250},{.94,.186},{1.12,.206},{1.26,.200},{1.34,.156},{1.42,.092}};T.rz={{.48,.258},{.70,.210},{.94,.148},{1.12,.160},{1.26,.146},{1.34,.120},{1.42,.088}};T.y0=.48;T.y1=1.410;
 T.dob=[](float th,float y){float w=th+.28f*sinf(2*th+.8f)+.16f*sinf(3*th+2.f);float b=ss(.96,.52,y);return b*(.029f*prega(w,8,1.1f+y*1.2f)+.013f*prega(w,13,2.f-y*2.f))+.009f*ss(.98,1.14,y)*ss(1.34,1.2,y)*prega(w,9,.5f+y*5);};
 static F tun=[](V p){float d=T.d(p);d=smax(d,-max(T.d(p,-.020f),p.y-.62f),.01);d=smax(d,-cap(p,V(0,1.372,.022),V(0,1.60,.05),.078,.098),.010);for(int l=-1;l<=1;l+=2){V q=esp(p,l);if(q.x<.05f||q.y<.9f)continue;d=smin(d,mangaV(q,JS+V(-.022,.010,0),mix(JS,JE,.5f),mix(JS,JE,.90f),.088f,.080f,.092f,.006f,l*1.f),.045f);}return d;};
 static V AZ=hex(0x2f5c9c),CR=hex(0xead9b4);
 static auto orla=[](V p){float hem=.010f*sinf(3*T.ang(p)+1);float f=1e9;if(p.y<.8f)f=min(fabsf(p.y-.528f-hem)-.0165f,fabsf(p.y-.566f-hem)-.0048f);if(p.y>.9f){V q=esp(p,p.x>0?1:-1);float s=dot(q-JS,nor(JE-JS))/len(JE-JS);if(q.x>.22f)f=min(f,(fabsf(s-.81f)-.040f)*.27f);float g=len(V(p.x,(p.y-1.42f)*.9f,p.z-.03f));if(q.x<.16f)f=min(f,fabsf(g-.098f)-.010f);}return f;};
 poe(1,{"tunica","pano",V(-.44,.44,-.34),V(.44,1.47,.36),.0052,tun,[](V p,V){return mix(CR,AZ*(1+.10f*fbm(p*22.f)),ss(-.0025f,.0025f,orla(p)));}});
 poe(2,{"cinto","couro",V(-.26,.62,-.22),V(.26,1.02,.30),.0044,[](V p){float th=T.ang(p);float y=p.y-.940f-.008f*sinf(th+.6f);float o=T.d(p);float d=max(fabsf(o-.010f)-.009f,fabsf(y)-.026f);V k(-.040,.938,.158);d=smin(d,ell(p,k,V(.026,.026,.016)),.010);if(p.z>0&&p.y<.94f)for(int i=0;i<2;i++){float u=(.93f-p.y)/.3f,xc=-.040f+(i?.05f*u:-.05f*u),fim=i?.690f:.730f;d=smin(d,max(max(fabsf(o-.0085f)-.0058f,fabsf(p.x-xc)-.0125f),max(fim-p.y,p.y-.94f)),.005f);}return d*.8f;},[](V p,V){return hex(0x7a4a27)*(1+.22f*fbm(p*30.f));}});
 // alça e sacola de pastor, do lado esquerdo
 static Chain ta=curva({V(-.100,1.395,-.02),V(-.090,1.335,.115),V(-.010,1.200,.180),V(.090,1.060,.172),V(.180,.940,.110),V(.225,.880,.020)},.012,.012,.012,28),tb=curva({V(-.100,1.395,-.02),V(-.090,1.325,-.130),V(.010,1.170,-.172),V(.120,1.010,-.150),V(.200,.920,-.080),V(.225,.880,-.010)},.012,.012,.012,28);
 poe(2,{"alca","couro",V(-.20,.82,-.24),V(.30,1.46,.26),.0044,[](V p){float o=T.d(p);float a=min(ta.d(p),tb.d(p))+.012f;return max(fabsf(o-.009f)-.0075f,a-.019f)*.85f;},[](V p,V){return hex(0x74431f);}});
 static M bo=rotm(V(.262,.790,.010),82,0,-6);
 poe(2,{"alcabolsa","couro",V(.14,.62,-.16),V(.42,.94,.18),.0044,[](V p){V q=bo.in(p);float b=box(q,V(.092,.080,.040),.034);b=smin(b,ell(q,V(0,-.03,.0),V(.090,.064,.054)),.03);b=min(b,box(q-V(0,.030,.012),V(.097,.056,.042),.030));b=smin(b,sph(q,V(0,-.022,.056),.011),.004);return b*.95f;},[](V p,V){V q=bo.in(p);V c=hex(0x8d5a30);if(q.y>-.028&&q.y<.09)c=hex(0x74431f);if(sph(q,V(0,-.022,.056),.014)<0)c=hex(0xd9b46a);return c*(1+.22f*fbm(p*30.f));}});
 for(int l=-1;l<=1;l+=2)poe(0,{l<0?"sandD":"sandE","couro",l<0?V(-.24,-.02,-.12):V(.02,-.02,-.12),l<0?V(-.02,.16,.22):V(.24,.16,.22),.0040,[l](V p){V t=(l>0?B.pE:B.pD).in(p);float a=peA(t,l>0?-1.f:1.f)-.0045f;float t1=fabsf(t.z-.088+.25*t.y)-.009,t2=fabsf(t.y-.082)-.008,t3=fabsf(t.z-.046+.55*(t.y-.03))-.008;return min(sola(t),max(a,min(t1,min(t2,t3))));},[](V p,V){return hex(0x6d4226)*(1+.2f*fbm(p*30.f));}});
 meta="{"+B.olhos("#6b4a22")+"}";return P;}
