// peças esculpidas da cama de Ogue, em metros. Cama: comprimento em x (cabeceira em -x), 9 x 4 côvados por fora
#include "../personagens/nuc.h"
#include <map>
extern map<string,int> camadaDe;
static const float CL_=4.005f,LA=1.78f;
static float poli(float x,float y,const vector<pair<float,float>>&v){int n=v.size();float d=1e9;bool in=false;for(int i=0,j=n-1;i<n;j=i++){float ex=v[j].first-v[i].first,ey=v[j].second-v[i].second,wx=x-v[i].first,wy=y-v[i].second;float t=cl((wx*ex+wy*ey)/(ex*ex+ey*ey));float bx=wx-ex*t,by=wy-ey*t;d=min(d,bx*bx+by*by);if((v[i].second>y)!=(v[j].second>y)&&x<(v[j].first-v[i].first)*(y-v[i].second)/(v[j].second-v[i].second)+v[i].first)in=!in;}return (in?-1:1)*sqrtf(d);}
vector<Parte> cama(string&meta){vector<Parte>P;auto poe=[&](Parte q){camadaDe[q.nome]=1;P.push_back(q);};
 // pé de leão, com 80 cm de altura: pata, tornozelo, coxa em voluta e colar
 static F pata=[](V p){float d=smin(ell(p,V(0,.055,.035),V(.088,.062,.105)),cap(p,V(0,.08,-.02),V(0,.20,-.045),.060,.044),.05f);
  for(int i=0;i<4;i++){float x=-.060f+.040f*i,z=.112f-.012f*(i==0||i==3);float t=smin(cap(p,V(x*.9f,.085f,.055f),V(x,.046f,z),.026f,.026f),sph(p,V(x,.036f,z+.018f),.027f),.012f);d=smin(d,t,.008f);d=smin(d,cap(p,V(x,.040f,z+.040f),V(x,.012f,z+.062f),.0085f,.003f),.004f);}
  d=smin(d,cap(p,V(0,.20,-.045),V(0,.42,-.020),.044,.056),.04f);d=smin(d,ell(p,V(0,.50,.0),V(.074,.140,.082)),.05f);
  for(int k=0;k<5;k++){float y=.40f+.055f*k;for(int s=-1;s<=1;s+=2)d=smin(d,cap(p,V(s*.050f,y+.03f,.050f),V(s*.066f,y-.035f,-.010f),.016f,.006f),.012f);}
  d=smin(d,cap(p,V(0,.60,0),V(0,.70,0),.058,.062),.03f);d=min(d,cyl(p-V(0,.225,-.040),.060,.012,.008));d=min(d,cyl(p-V(0,.665,0),.080,.014,.010));d=min(d,cyl(p-V(0,.70,0),.092,.018,.012));d=smax(d,.004f-p.y,.004f);return smax(d,p.y-.735f,.004f);};
 poe({"pata","ferro",V(-.12,-.01,-.12),V(.12,.75,.22),.0052,pata,[](V p,V){return V(1,1,1);}});
 // colchão com costuras, travesseiro e manta caída
 static F col=[](V p){V q=p-V(0,1.055f,0);float g=.010f*sinf(q.x*14.f)*sinf(q.z*14.f);float d=box(q,V(CL_/2-.085f,.105f,LA/2-.085f),.075f)-g;float b=fabsf(fabsf(q.y)-.066f);float lat=box(q,V(CL_/2-.085f,.105f,LA/2-.085f),.06f);return smin(d,max(fabsf(lat+.002f)-.007f,b-.007f),.006f)*.85f;};
 poe({"colchao","pano",V(-2.0,.90,-.92),V(2.0,1.22,.92),.0155,col,[](V p,V){return V(1,1,1);}});
 static F trav=[](V p){V q=p-V(-1.50f,1.255f,0);float u=q.x/.30f,w=q.z/.70f;float bo=powf(max(0.f,1-u*u),.5f)*powf(max(0.f,1-powf(fabsf(w),3.f)),.5f);float h=.115f*bo+.004f;float e=box(V(q.x,0,q.z),V(.30f+.035f*fabsf(w),.02f,.70f+.03f*fabsf(u)),.03f);float d=smax(fabsf(q.y+.03f*bo)-h,e,.03f);float rg=0;for(int s=-1;s<=1;s+=2)for(int t=-1;t<=1;t+=2){V c(q.x-s*.30f,0,q.z-t*.70f);float a=atan2f(c.x*-s,c.z*-t),r=len(c);rg+=.010f*sinf(a*13)*expf(-r*5.f);}return (d-rg)*.7f;};
 poe({"travesseiro","linho",V(-1.92,1.08,-.82),V(-1.08,1.46,.82),.0090,trav,[](V p,V){return V(1,1,1);}});
 static F manta=[](V p){float x=p.x-.95f;float topo=1.172f+.012f*sinf(p.x*9+sinf(p.z*4)*1.2f)*.6f;float lado=LA/2+.012f;float az=fabsf(p.z);float dob=.020f*sinf(p.x*23+1.5f*sinf(p.x*7)+(p.z>0?0:2))*ss(1.10f,.70f,p.y);float sup;{V q(0,p.y-(topo-.10f),max(0.f,az-(lado-.10f)));if(p.y<topo-.10f)sup=az-lado-dob;else sup=len(V(0,max(0.f,q.y),q.z))-.10f;}
   float d=fabsf(sup)-.012f;float bar=.62f+.03f*sinf(p.x*5+1);d=smax(d,bar-p.y,.01f);d=smax(d,fabsf(x+.02f*sinf(p.z*3))-.52f,.012f);return d*.75f;};
 poe({"manta","la",V(.36,.55,-.99),V(1.54,1.24,.99),.0100,manta,[](V p,V){return V(1,1,1);}});
 // sarcófago de basalto e a tampa
 static auto ped=[](V p,float a,float f){return a*(.55f*fbm(p*f,3)+.45f*fabsf(fbm(p*(f*2.7f)+V(4,1,7),3)));};
 static F sarc=[](V p){V q=p-V(0,.50f,0);float o=box(q,V(CL_/2,.50f,LA/2),.035f);for(int s=-1;s<=1;s+=2){float f=smax(fabsf(q.z-s*LA/2)-.022f,box(V(q.x,q.y,0),V(1.86f,.34f,1),.02f),.01f);o=smax(o,-f,.012f);}{float f=smax(fabsf(fabsf(q.x)-CL_/2)-.022f,box(V(0,q.y,q.z),V(1,.34f,.74f),.02f),.01f);o=smax(o,-f,.012f);}
   for(int s=-1;s<=1;s+=2)for(int i=0;i<5;i++){V c(q.x-(-1.48f+.74f*i),q.y,q.z-s*(LA/2-.022f));float r=sqrtf(c.x*c.x+c.y*c.y),a=atan2f(c.y,c.x);float pt=r-.150f-.052f*cosf(8*a);float ro=max(fabsf(c.z)-.022f*ss(.24f,.05f,r)-.004f,pt*.8f);ro=smax(ro,-(fabsf(r-.075f)-.006f),.008f);o=smin(o,ro,.012f);}
   float in=box(q-V(0,.20f,0),V(CL_/2-.20f,.52f,LA/2-.20f),.10f);o=smax(o,-in,.03f);return (o+ped(p,.018f,5.f)*ss(-.04f,.02f,0))*.85f;};
 static auto cbas=[](V p,V n){float t=.5f+.9f*fbm(p*7.f);V c=mix(hex(0x4a4b50),hex(0x66666a),cl(t));return mix(c,hex(0x7d776b),.22f*cl(n.y));};
 poe({"sarc","pedra",V(-2.1,-.02,-.98),V(2.1,1.06,.98),.0150,sarc,cbas});
 static F tampa=[](V p){V q=p-V(0,1.03f,0);float az=fabsf(q.z);float d=box(q-V(0,.07f,0),V(CL_/2+.03f,.075f,LA/2+.03f),.03f);float tel=max(max((q.y-.14f)*.93f+(az-.0f)*.36f-.285f,-(q.y-.08f)),max(fabsf(q.x)-CL_/2+.04f,az-LA/2+.03f));d=smin(d,tel,.03f);
   for(int s=-1;s<=1;s+=2)for(int t=-1;t<=1;t+=2)d=smin(d,box(q-V(s*(CL_/2-.12f),.20f,t*(LA/2-.10f)),V(.13f,.12f,.11f),.05f),.04f);d=smin(d,cap(q,V(-CL_/2+.12f,.445f,0),V(CL_/2-.12f,.445f,0),.035f,.035f),.03f);return (d+ped(p,.018f,5.f))*.85f;};
 poe({"tampa","pedra",V(-2.12,1.0,-1.0),V(2.12,1.56,1.0),.0150,tampa,cbas});
 // dólmen: lajes brutas de pé e uma laje por cima
 static M La[5]={rotm(V(0,.62,.72),2,4,1),rotm(V(0,.60,-.72),-2,-5,-1),rotm(V(-1.42,.58,0),90,3,0),rotm(V(0,1.36,0),3,1.5f,2),rotm(V(1.95,.18,1.35),35,8,70)};static V Lh[5]={V(1.55,.64,.17),V(1.50,.62,.18),V(.62,.60,.15),V(2.0025f,.17,.89),V(.40,.50,.14)};
 static F dol=[](V p){float d=1e9;for(int i=0;i<5;i++){V q=La[i].in(p);float am=i==3?.055f:.05f;float b=box(q,Lh[i]-V(.02,.02,.02),.10f)+am*(fbm(p*2.6f+V(i*3.f,0,0),4)+.25f)+.012f*fabsf(fbm(p*14.f,2));d=min(d,b);}return d*.8f;};
 poe({"dolmen","pedra",V(-2.25,-.08,-1.25),V(2.65,1.75,1.95),.0230,dol,[](V p,V n){float t=.5f+.9f*fbm(p*3.6f);V c=mix(hex(0x8a7d69),hex(0xb7a88d),cl(t));float li=nz(p*V(5,5,5)+V(9,0,0))+.4f*nz(p*21.f);c=mix(c,hex(0x8f8f5a),.55f*ss(.35f,.6f,li)*cl(n.y+.4f));c=mix(c,hex(0xd9cfb6),.5f*ss(.5f,.7f,nz(p*V(4,4,4)+V(0,7,2))));return c*(1+.18f*fbm(p*25.f));}});
 // carro compacto de hoje, sem marca: 3,98 x 1,73 x 1,48 m
 static vector<pair<float,float>> lat_={{-1.97,.30},{-1.99,.58},{-1.93,.84},{-1.20,.99},{-1.02,1.03},{-.42,1.42},{.10,1.475},{1.10,1.44},{1.62,1.22},{1.90,.98},{1.985,.80},{1.99,.42},{1.93,.26},{-1.88,.24}};
 static auto corpo=[](V p,float f){float y=p.y,x=p.x;float w=.862f-.030f*ss(.55f,.15f,y)-.245f*powf(cl((y-.86f)/.62f),1.15f);w-=.13f*powf(fabsf(x)/2.f,5.f);float d=smax(poli(x*1.045f,(y-.70f)*1.10f+.70f,lat_)*.93f-.066f,fabsf(p.z)-w,.13f);return d-f;};
 static auto roda=[](V p,float fr){float d=1e9;for(float x:{-1.27f,1.27f})d=min(d,sqrtf((p.x-x)*(p.x-x)+(p.y-.30f)*(p.y-.30f))-fr);return d;};
 static F car=[](V p){float d=corpo(p,0);d=smax(d,-max(roda(p,.345f),.50f-fabsf(p.z)),.012f);for(float x:{-.38f,.52f,1.15f})d=smax(d,-max(fabsf(p.x-x-.04f*(p.y-.6f))-.004f,max(.36f-p.y,p.y-1.36f)),.006f);d=smax(d,-max(fabsf(p.y-.68f)-.006f,max(fabsf(p.x+.05f)-1.0f,.5f-fabsf(p.z))),.012f);return d*.8f;};
 static auto reg=[](V p){/* regiões: 0 lata, 1 vidro, 2 farol, 3 lanterna, 4 grade */V q(p.x,p.y,fabsf(p.z));bool cab=p.y>1.035f&&p.y<1.405f-.02f*fabsf(p.x);if(cab){bool pil=fabsf(p.x-.52f-.04f*(p.y-.6f))<.035f||(p.x>1.16f+.0f&&p.x<1.30f&&q.z>.40f)||(q.z>.50f&&p.x<-.40f+(1.40f-p.y)*-1.35f+.0f&&p.x>-.52f+(1.40f-p.y)*-1.45f);if(!pil)return 1;}if(p.x<-1.66f&&p.y>.64f&&p.y<.80f&&q.z>.42f&&q.z<.80f)return 2;if(p.x>1.70f&&p.y>.74f&&p.y<.94f&&q.z>.55f)return 3;if(p.x<-1.80f&&p.y>.34f&&p.y<.52f&&q.z<.52f)return 4;return 0;};
 poe({"lata","lata",V(-2.03,.18,-.92),V(2.03,1.52,.92),.0110,car,[](V p,V){int r=reg(p);return r==1?hex(0x1a2229):r==2?hex(0xf3f6fa):r==3?hex(0x9b1016):r==4?hex(0x16181b):p.y<.33f?hex(0x1b1c1f):hex(0xe2502f);}});
 static F rod=[](V p){float d=1e9;for(float x:{-1.27f,1.27f})for(int s=-1;s<=1;s+=2){V q(p.x-x,p.z*s-.735f,p.y-.30f);float r=sqrtf(q.x*q.x+q.z*q.z),a=atan2f(q.z,q.x);float pn=cyl(q,.300f,.095f,.035f);pn=smax(pn,-max(r-.205f,.045f-q.y),.010f);float ar=max(cyl(q-V(0,.030f,0),.200f,.018f,.008f),-max(fabsf(r-.125f)-.050f,.030f*0+fabsf(sinf(a*2.5f))*-.05f+.022f));d=min(d,min(pn,ar));}return d*.85f;};
 poe({"rodas","roda",V(-1.62,-.01,-.86),V(1.62,.64,.86),.0100,rod,[](V p,V){float m=1e9;for(float x:{-1.27f,1.27f})m=min(m,sqrtf((p.x-x)*(p.x-x)+(p.y-.30f)*(p.y-.30f)));return m<.203f?hex(0xb9bec6):hex(0x17181a);}});
 meta="{}";return P;}
