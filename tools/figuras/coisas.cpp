// peças das histórias das moedas: mão aberta (1 = 88 cm, palma para +z, dedos para +y), peixe (em metros, cabeça em +x) e bolsa de couro (em metros)
#include "corpo.h"
vector<Parte> palma(string&meta){vector<Parte>P;static Rosto R;R.pele=hex(0xc08a62);static Mao H{.14,.20,.16,.10,.075,1.0};
 static F f=[](V p){V m=p;if(m.y>.086f)m.y=.086f+(m.y-.086f)/1.26f;float d=mao(m,H,1);d=smin(d,ell(p,V(0,-.10,-.004),V(.0330f,.120f,.0285f)),.02f);d=smin(d,cap(p,V(0,-.12,-.004),V(-.004,-.27,-.008),.0300f,.0385f),.03f);d=smin(d,ell(p,V(.020f,.030f,.012f),V(.020f,.030f,.011f)),.012f);d=smin(d,ell(p,V(-.024f,.024f,.011f),V(.014f,.030f,.009f)),.012f);
  // linhas da palma e dobras dos dedos
  auto risco=[&](V a,V b,float r){return cap(p,a,b,r,r*.6f);};float l=1e9;l=min(l,risco(V(.034,.066,.0165),V(-.010,.070,.0155),.0016f));l=min(l,risco(V(.030,.060,.0175),V(.006,.012,.0215),.0018f));d=smax(d,-l-.0011f,.0045f);
return d;};
 camadaDe["palma"]=0;P.push_back({"palma","pele",V(-.085,-.20,-.06),V(.115,.215,.085),.00175,f,[](V p,V n){V k=R.pele,v(k.x*1.04f,k.y*.72f,k.z*.62f);float t=ss(-.2f,.8f,n.z);float m=.30f*t+.35f*ss(.13f,.20f,p.y)+.20f*cl(fbm(p*42.f)+.3f)*t;return mix(k*.96f,v,cl(m));}});
 // punho de linho
 camadaDe["manga"]=1;P.push_back({"manga","pano",V(-.085,-.27,-.085),V(.085,-.085,.085),.0024,[](V p){float a=atan2f(p.x,p.z);float y=p.y;float r=len(V(p.x,0,p.z+.004f));float R0=.056f+.020f*ss(-.10f,-.26f,y)+.0040f*sinf(a*7+y*30)+.0026f*sinf(a*13-y*22);float d=fabsf(r-R0)-.0040f;d=smax(d,y+.118f+.006f*sinf(a*2),.004f);d=min(d,sqrtf(powf(r-R0,2)+powf(y+.118f+.006f*sinf(a*2),2))-.0062f);return smax(d,-.262f-y,.002f)*.8f;},[](V p,V){return hex(0xeadfc6)*(1+.06f*fbm(p*70.f));}});
 meta="{}";return P;}
vector<Parte> peixe(string&meta){vector<Parte>P;
 static auto lado=[](float x){return pf(x,{{-.128f,.0165f},{-.090f,.026f},{-.040f,.046f},{.020f,.054f},{.070f,.044f},{.105f,.026f},{.124f,.015f}});};static auto larg=[](float x){return pf(x,{{-.128f,.006f},{-.090f,.0085f},{-.040f,.0165f},{.020f,.0215f},{.070f,.0215f},{.105f,.0155f},{.124f,.0105f}});};
 static F f=[](V p){float x=cl(p.x,-.128f,.124f);float a=lado(x),b=larg(x);float y0=.004f*sinf(x*18);float yy=p.y-y0;float k=sqrtf(yy*yy/(a*a)+p.z*p.z/(b*b));float d=(k-1)*b*.82f;if(p.x>.124f)d=max(d,p.x-.124f);d=smax(d,p.x-.1235f,.010f);d=smax(d,-.128f-p.x,.004f);
   // boca aberta para cima e para a frente
   d=smin(d,cap(V(p.x,p.y,fabsf(p.z)),V(.108f,-.004f,.0f),V(.132f,-.0145f,.006f),.0105f,.0058f),.008f);d=smin(d,cap(V(p.x,p.y,fabsf(p.z)),V(.106f,.012f,.0f),V(.130f,.0175f,.0050f),.0105f,.0062f),.008f);d=smax(d,-ell(p,V(.134f,.0015f,0),V(.030f,.0125f,.0098f)),.0035f);
   // guelra
   {float g=fabsf(sqrtf(powf((p.x-.090f)/.034f,2)+powf((p.y-.002f)/.040f,2))-1)*.034f;if(p.x<.082f)d=smax(d,-(g-.0016f),.0040f);}
   // escamas
   if(p.x<.056f&&p.x>-.120f){float u=p.x*112.f,v=(p.y+.004f*sinf(p.x*18))*112.f;int j=(int)floorf(v);float fu=u+(j&1?.5f:0);fu=fu-floorf(fu)-.5f;float fv=v-floorf(v)-.5f;d-=.00075f*ss(.52f,.20f,sqrtf(fu*fu+fv*fv))*ss(.056f,.044f,p.x);}
   {V s(p.x,p.y,fabsf(p.z));d=smin(d,sph(s,V(.0935f,.0165f,.0148f),.0068f),.003f);}return d*.9f;};
 camadaDe["corpo"]=0;P.push_back({"corpo","peixe",V(-.135,-.065,-.032),V(.145,.068,.032),.0011,f,[](V p,V n){float t=ss(-.030f,.050f,p.y);V c=mix(hex(0xe9e6da),hex(0x6d7f6a),t);float u=p.x*112.f,v=(p.y+.004f*sinf(p.x*18))*112.f;int j=(int)floorf(v);float fu=u+(j&1?.5f:0);fu=fu-floorf(fu)-.5f;float fv=v-floorf(v)-.5f;if(p.x<.054f)c=c*(1-.20f*ss(.28f,.55f,sqrtf(fu*fu+fv*fv)));float b=sinf(p.x*95.f+.6f);if(p.x<.05f&&p.y>-.03f)c=c*(1-.16f*ss(.2f,.9f,b));V s(p.x,p.y,fabsf(p.z));float e=len(s-V(.0935f,.0165f,.0205f));if(e<.0072f)c=e<.0040f?hex(0x14110f):hex(0xd9b45a);if(ell(p,V(.134f,.0015f,0),V(.031f,.0130f,.0105f))<0.0008f)c=hex(0xc07a70);else if(p.x>.112f)c=mix(c,hex(0xc79a86),.45f);if(p.x>.060f&&p.x<.082f&&p.y<.0f)c=mix(c,hex(0xd99a86),.35f*ss(.0f,-.03f,p.y));return c*(1+.08f*fbm(p*160.f));}});
 static F nd=[](V p){float d=1e9;auto lam=[&](float dd,float z,float e){return max(dd,fabsf(z)-e);};
   // nadadeira das costas
   {float x=p.x,b=.004f*sinf(x*18)+pf(cl(x,-.128f,.124f),{{-.128f,.0165f},{-.090f,.026f},{-.040f,.046f},{.020f,.054f},{.070f,.044f},{.105f,.026f},{.124f,.015f}});float u=(x+.098f)/.160f;if(u>-.1f&&u<1.1f){float h=.026f*powf(cl(sinf(M_PI*cl(u*.92f+.06f))),.55f)+.010f*ss(.30f,.05f,u);h-=.0035f*fabsf(sinf(x*300.f))*ss(.25f,.5f,u);float e=max(p.y-(b+h),(b-.010f)-p.y);e=max(e,max(-.098f-x,x-.062f));d=min(d,lam(e*.7f,p.z,.0011f+.0010f*powf(fabsf(cosf(x*300.f)),6.f)));}}
   // anal
   {float x=p.x,b=.004f*sinf(x*18)-pf(cl(x,-.128f,.124f),{{-.128f,.0165f},{-.090f,.026f},{-.040f,.046f},{.020f,.054f}});float u=(x+.100f)/.070f;if(u>-.1f&&u<1.1f){float h=.024f*powf(cl(sinf(M_PI*cl(u*.85f+.05f))),.6f);float e=max((b-h)-p.y,p.y-(b+.010f));e=max(e,max(-.100f-x,x+.030f));d=min(d,lam(e*.7f,p.z,.0010f+.0009f*powf(fabsf(cosf(x*300.f)),6.f)));}}
   // cauda
   {float x=-.122f-p.x;if(x>-.02f&&x<.07f){float h=.016f+.62f*max(x,0.f)-.0f;float e=max(max(-.004f-x,x-.050f+.10f*fabsf(p.y)*0),fabsf(p.y+.004f*0)-min(h,.045f));e=max(e,x-.050f+.18f*(.040f-fabsf(p.y))*.4f);float a=atan2f(p.y,x+.03f);d=min(d,lam(e*.8f,p.z,.0012f+.0010f*powf(fabsf(cosf(a*26.f)),4.f)));}}
   // peitorais e pélvicas
   for(int s=-1;s<=1;s+=2){V q=p-V(.050f,-.010f,s*.021f);V r(q.x*.86f+q.z*s*-.5f*0,q.y,q.z*s);float an=.55f;V w(-(r.x*cosf(an)-r.z*sinf(an)),r.y,r.x*sinf(an)+r.z*cosf(an));float L=.052f,e=ell(V(w.x-L*.5f,w.y+.22f*w.x,0),V(0,0,0),V(L*.52f,.0145f,1));float a=atan2f(w.y+.22f*w.x,w.x+.012f);d=min(d,lam(e*.8f,w.z,.0008f+.0008f*powf(fabsf(cosf(a*22.f)),4.f)));
    V k=p-V(.036f,-.046f,s*.008f);V m(k.x*.7f-k.y*.7f*-1.f*0+0,k.y,k.z);float t=cl((-k.y)/.030f);float ee=max(fabsf(k.x+.018f*t)-.010f*(1-.7f*t),max(k.y-.006f,-.030f-k.y));d=min(d,lam(ee*.8f,k.z-s*.010f*t,.0010f));(void)m;}
   return d;};
 camadaDe["nadad"]=1;P.push_back({"nadad","peixe",V(-.180,-.095,-.075),V(.075,.092,.075),.0011,nd,[](V p,V){float x=p.x;float r=.5f+.5f*cosf(x*600.f);V c=mix(hex(0x77806a),hex(0xb7ad8c),r*.6f);if(p.y>.03f&&fabsf(p.z)<.004f)c=mix(c,hex(0xc9705a),.55f*ss(.055f,.078f,p.y));return c;}});
 meta="{}";return P;}
vector<Parte> bolsa(string&meta){vector<Parte>P;
 static F f=[](V p){float a=atan2f(p.x,p.z);float y=p.y;float R=pf(cl(y,0,.145f),{{0,.030f},{.012f,.046f},{.040f,.056f},{.070f,.050f},{.092f,.030f},{.104f,.0175f},{.114f,.0190f},{.130f,.030f},{.145f,.040f}});float pr=ss(.055f,.10f,y);R+=(.0045f*sinf(a*11+1)+.0025f*sinf(a*19))*pr+.0022f*sinf(a*4+y*50)*(1-pr);float r=len(V(p.x,0,p.z));float d=fabsf(r-R)-.0022f;if(y<.095f)d=r-R;d=smax(d,-y,.012f);d=smax(d,y-.143f-.003f*sinf(a*5),.002f);d=smax(d,-max(r-R+.0045f,-(y-.108f)),.002f);
   return d*.75f;};
 camadaDe["bolsa"]=0;P.push_back({"bolsa","couro",V(-.066,-.004,-.066),V(.066,.150,.066),.0013,f,[](V p,V n){float r=len(V(p.x,0,p.z));V c=mix(hex(0x5e3a20),hex(0x8d5c34),cl(.5f+1.1f*fbm(p*52.f)));if(p.y>.108f&&dot(n,V(p.x,0,p.z))<0)c=hex(0x3f2715);return c*(1+.16f*nz(p*420.f));}});
 camadaDe["corda"]=1;P.push_back({"corda","couro",V(-.034,.088,-.034),V(.034,.114,.034),.0008,[](V p){float a=atan2f(p.x,p.z);float R=.0205f+.0030f*sinf(a*11+1)+.0016f*sinf(a*19);float r=len(V(p.x,0,p.z)),d=1e9;for(float y:{.1045f,.0985f})d=min(d,sqrtf(powf(r-R-.0022f,2)+powf(p.y-y,2))-.0034f-.0007f*sinf(a*30+p.y*900));return d*.8f;},[](V p,V){float a=atan2f(p.x,p.z);return hex(0xd2b88c)*(1+.14f*sinf(a*30+p.y*900));}});
 meta="{}";return P;}
