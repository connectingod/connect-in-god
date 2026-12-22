// pessoa de hoje, de camiseta, jeans e tênis: é a régua das comparações em pé (1,70 m)
#include "corpo.h"
vector<Parte> visita(string&meta){vector<Parte>P;auto poe=[&](int cam,Parte q){camadaDe[q.nome]=cam;P.push_back(q);};
 static Corpo B;B.f=.98f;Rosto&R=B.R;R.jovem=.7;R.fem=.08;R.pele=hex(0x9c6a46);R.labio=hex(0x8f5146);R.iris=hex(0x3d2718);R.palp=.2;R.sorri=1.2;R.maxi=.98;
 B.mD=B.mE=Mao{.28,.34,.22,.25,.07,.98};
 poePele(B,poe,.0050f,false,false);
 static auto lin=[](float a){float c=cosf(a);return c>0?mix(-.02f,.142f,ss(.1f,.75f,c)):mix(-.02f,-.140f,ss(0,.6f,-c));};
 static Mechas mc=cabeloCurto(260,.0235f,.42f,3,lin);
 static F cabelo=[](V p){V q=B.hd(p);float l=len(q);if(l>.44f)return (l-.36f)*B.KH;float d=ell(q,V(0,.045,-.028),V(.230,.240,.240));d=smax(d,lin(atan2f(q.x,q.z+.026f))+.006f-q.y,.02);return mc.d(q,d)*B.KH;};
 poe(0,{"cabelo","cabelo",V(-.25,1.44,-.25),V(.25,1.97,.31),.0046,cabelo,[](V p,V n){V q=B.hd(p);float t=nz(q*46.f)*.5f+.5f;return mix(hex(0x120b08),hex(0x3a2619),cl(.10f+.5f*t+.3f*n.y));}});
 poe(0,{"sobr","cabelo",V(-.24,1.4,-.1),V(.24,1.9,.34),.0026,[](V p){return sobr(B.hd(p),B.R,.0120,.006,.012)*B.KH;},[](V,V){return hex(0x140c08);}});
 static Saia T;T.rx={{.80,.206},{.94,.198},{1.12,.208},{1.26,.202},{1.34,.156},{1.42,.090}};T.rz={{.80,.168},{.94,.156},{1.12,.160},{1.26,.146},{1.34,.120},{1.42,.086}};T.y0=.805;T.y1=1.402;
 T.dob=[](float th,float y){return .007f*prega(th+.3f*sinf(2*th),6,y*6+1)*ss(1.32,1.1,y)+.004f*sinf(y*34+2*th)*ss(1.10,.86,y);};
 static F blu=[](V p){float d=T.d(p);d=smax(d,-max(T.d(p,-.018f),p.y-.86f),.008);d=smax(d,-cap(p,V(0,1.382,.022),V(0,1.60,.06),.074,.096),.008);for(int l=-1;l<=1;l+=2){V q=esp(p,l);if(q.x<.05f||q.y<.72f)continue;d=smin(d,mangaV(q,JS+V(-.022,.008,0),mix(JS,JE,.4f),mix(JS,JE,.78f),.086f,.080f,.086f,.004f,l*1.7f),.040f);}return d;};
 static V LA=hex(0xe9552f),BR=hex(0xf6efe2);
 poe(1,{"blusa","pano",V(-.44,.76,-.24),V(.44,1.46,.26),.0052,blu,[](V p,V){float g=cap(p,V(0,1.382,.022),V(0,1.60,.06),.074,.096)-.013f;V q=esp(p,p.x>0?1:-1);float s=dot(q-JS,nor(JE-JS))/len(JE-JS);if(p.y>1.f&&cap(q,JS,JE,0,0)<.112f)g=min(g,(fabsf(s-.745f)-.020f)*.27f);return mix(BR,LA,ss(-.0025f,.0025f,g));}});
 static F cal=[](V p){float d=1e9;for(int l=-1;l<=1;l+=2){V q=esp(p,l);float th=atan2f(q.x-.1f,q.z);float a=smin(cap(q,JQ+V(.002,.02,0),JJ+V(.004,0,0),.102f,.074f),cap(q,JJ+V(.004,0,0),JT+V(.004,.02f,.002),.074f,.062f),.03f)-.0045f*sinf(th*3+q.y*26)*(ss(.70f,.5f,q.y)*.6f+ss(.30f,.12f,q.y));a=smax(a,.086f-q.y,.006f);a=smax(a,-max(cap(q,JT+V(.004,.12,.002),JT+V(.004,-.1,.002),.050f,.050f),q.y-.14f),.006f);d=l<0?a:smin(d,a,.012f);}
  d=smin(d,ell(p,V(0,.880f,-.004f),V(.184f,.130f,.144f)),.05f);return smax(d,p.y-.955f,.01f);};
 poe(1,{"calca","pano",V(-.27,.06,-.18),V(.27,.97,.20),.0054,cal,[](V p,V){V c=hex(0x34527e);float z=.5f+.8f*fbm(p*V(30,10,30));c=c*(.86f+.25f*z);c=mix(c,hex(0x7f9cc4),.55f*expf(-powf((p.y-.47f)/.09f,2))*(p.z>0)+.35f*expf(-powf((p.y-.68f)/.12f,2))*(p.z>.03f));return p.y<.100f?hex(0x8fa8cc):c;}});
 for(int l=-1;l<=1;l+=2)poe(0,{l<0?"sandD":"sandE","couro",l<0?V(-.24,-.03,-.13):V(.02,-.03,-.13),l<0?V(-.02,.17,.24):V(.24,.17,.24),.0046,[l](V p){V t=(l>0?B.pE:B.pD).in(p);t.x*=l>0?-1.f:1.f;float so=box(t-V(.0,.008,.058),V(.056,.018,.128),.016f);so=smax(so,ell(t,V(0,.0,.058),V(.066,.08,.136)),.012f);float c=cap(t,V(0,.050,.002),V(.004,.042,.120),.050f,.044f);c=smin(c,cap(t,V(0,.11,-.004),V(0,.05,0),.050,.052),.03f);c=smax(c,t.y-.128f,.008f);c=smax(c,-t.y+.02f,.01f);return smin(so,c,.004f)*.95f;},[l](V p,V){V t=(l>0?B.pE:B.pD).in(p);t.x*=l>0?-1.f:1.f;if(t.y<.026f)return hex(0xffffff);if(t.z>.128f)return hex(0xf2f2f2);if(fabsf(t.x)<.020f&&t.z>.03f&&t.z<.12f)return sinf(t.z*300)>0?hex(0xffffff):hex(0x2b2f3a);return hex(0x353b4a);}});
 meta="{"+B.olhos("#3d2718")+"}";return P;}
