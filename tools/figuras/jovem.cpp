// pessoa de hoje, de 1,70 m, de pijama: é a régua para comparar com a cama
#include "corpo.h"
vector<Parte> jovem(string&meta){vector<Parte>P;auto poe=[&](int cam,Parte q){camadaDe[q.nome]=cam;P.push_back(q);};
 static Corpo B;B.f=.96f;Rosto&R=B.R;R.jovem=.9;R.fem=.10;R.pele=hex(0xc08a62);R.labio=hex(0xa8604f);R.iris=hex(0x4a3020);R.palp=.2;R.sorri=1.1;R.maxi=.96;
 B.mD=B.mE=Mao{.28,.34,.22,.25,.07,.98};
 poePele(B,poe,.0050f,false,true);
 static auto lin=[](float a){float c=cosf(a);return c>0?mix(-.02f,.138f,ss(.1f,.75f,c))+.012f*sinf(a*9):mix(-.02f,-.150f,ss(0,.6f,-c));};
 static Mechas mc=cabeloCurto(240,.0245f,.70f,5,lin);
 static F cabelo=[](V p){V q=B.hd(p);float l=len(q);if(l>.44f)return (l-.36f)*B.KH;float d=ell(q,V(0,.045,-.028),V(.230,.240,.240));d=smax(d,lin(atan2f(q.x,q.z+.026f))+.006f-q.y,.02);return mc.d(q,d)*B.KH;};
 poe(0,{"cabelo","cabelo",V(-.25,1.44,-.25),V(.25,1.97,.31),.0044,cabelo,[](V p,V n){V q=B.hd(p);float t=nz(q*46.f)*.5f+.5f;return mix(hex(0x1c120c),hex(0x553824),cl(.10f+.5f*t+.3f*n.y));}});
 poe(0,{"sobr","cabelo",V(-.24,1.4,-.1),V(.24,1.9,.34),.0024,[](V p){return sobr(B.hd(p),B.R,.0120,.006,.012)*B.KH;},[](V,V){return hex(0x22160f);}});
 // blusa
 static Saia T;T.rx={{.78,.214},{.94,.200},{1.12,.206},{1.26,.200},{1.34,.156},{1.42,.092}};T.rz={{.78,.176},{.94,.160},{1.12,.160},{1.26,.146},{1.34,.120},{1.42,.088}};T.y0=.785;T.y1=1.408;
 T.dob=[](float th,float y){return .008f*prega(th+.3f*sinf(2*th),7,y*6+1)*ss(1.32,1.1,y)+.004f*sinf(y*38+2*th)*ss(1.15,.9,y);};
 static F blu=[](V p){float d=T.d(p);d=smax(d,-max(T.d(p,-.018f),p.y-.86f),.008);d=smax(d,-cap(p,V(0,1.360,.030),V(0,1.60,.07),.074,.098),.010);{V v(fabsf(p.x),p.y,p.z);d=smax(d,-(max(v.x-.34f*(p.y-1.235f),-(p.z-.05f))),.008f);}
  for(int l=-1;l<=1;l+=2){V q=esp(p,l);if(q.x<.05f||q.y<.72f)continue;d=smin(d,mangaV(q,JS+V(-.022,.008,0),JE,mix(JE,JW,.96f),.085f,.066f,.060f,.0055f,l*1.7f),.040f);}
  // gola virada e bolso
  {float o=T.d(p);V v(fabsf(p.x),p.y,p.z);if(p.z>0&&p.y>1.20f&&p.y<1.40f){float g=fabsf(v.x-.34f*(p.y-1.235f)-.020f)-.022f;d=smin(d,max(fabsf(o-.006f)-.006f,max(g,1.27f-p.y)),.004f);}if(p.z>0){float b=box(V(p.x-.095f,p.y-1.135f,0),V(.042f,.046f,.1f),.010f);d=smin(d,max(fabsf(o-.004f)-.005f,b),.004f);}}return d;};
 static V AZ=hex(0x7fb2d8),CL=hex(0xf4f1e6);
 poe(1,{"blusa","pano",V(-.56,.74,-.24),V(.56,1.46,.26),.0050,blu,[](V p,V n){V c=AZ;V q=esp(p,p.x>0?1:-1);float s=dot(q-JE,nor(JW-JE))/len(JW-JE);float b=1;if(q.x>.30f)b=min(b,(.96f-s)*.26f-.022f);b=min(b,(p.y-.785f)-.020f);if(p.z>0.02f&&p.y>1.22f){float g=fabsf(q.x-.34f*(p.y-1.235f)-.020f)-.022f;if(p.y>1.27f)b=min(b,g+.004f);}if(p.z>0)b=min(b,fabsf(p.y-1.172f)<.006f&&fabsf(p.x-.095f)<.042f?-1.f:1.f);return mix(CL,c,ss(-.0025f,.0025f,b));}});
 poe(2,{"botoes","botao",V(-.03,.80,.10),V(.03,1.24,.24),.0024,[](V p){float d=1e9;for(int i=0;i<4;i++){V c(0,1.205f-.115f*i,0);float o=T.d(p);d=min(d,max(fabsf(o-.004f)-.0045f,len(V(p.x,p.y-c.y,0))-.0125f));}return d*.8f;},[](V,V){return CL;}});
 // calça
 static F cal=[](V p){float d=1e9;for(int l=-1;l<=1;l+=2){V q=esp(p,l);float th=atan2f(q.x-.1f,q.z);float a=smin(cap(q,JQ+V(.004,.02,0),JJ+V(.006,0,0),.106f,.082f),cap(q,JJ+V(.006,0,0),JT+V(.006,.05f,.004),.082f,.076f),.03f)-.006f*sinf(th*5+q.y*16)*ss(.80f,.6f,q.y);a=smax(a,.128f-q.y,.008f);a=smax(a,-max(cap(q,JT+V(.006,.12,.004),JT+V(.006,-.1,.004),.066f,.066f),q.y-.18f),.006f);d=l<0?a:smin(d,a,.012f);}
  d=smin(d,ell(p,V(0,.880f,-.004f),V(.190f,.135f,.148f)),.05f);return smax(d,p.y-.955f,.01f);};
 poe(1,{"calca","pano",V(-.27,.10,-.18),V(.27,.97,.20),.0052,cal,[](V p,V){return mix(CL,AZ,ss(.148f,.153f,p.y));}});
 meta="{"+B.olhos("#4a3020")+"}";return P;}
