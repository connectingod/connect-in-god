#include "av.h"
int SX=0;bool FE=false;Esq B;Perfil TR;
static float RP=0; // giro do pé
M PEM;Mao MA;
void medidas(int sx){SX=sx;FE=sx==1;float a1=38*PI/180,a2=29*PI/180;
 B.S=FE?V(.137,1.146,-.006):V(.156,1.150,-.006);float L1=FE?.196f:.205f,L2=FE?.180f:.188f;
 B.u=nor(V(sinf(a1),-cosf(a1),-.02f));B.f=nor(V(sinf(a2),-cosf(a2),.13f));B.E=B.S+B.u*L1;B.W=B.E+B.f*L2;
 B.Q=FE?V(.076,.768,.0):V(.078,.765,.0);B.J=FE?V(.080,.432,.012):V(.086,.432,.012);B.T=FE?V(.084,.098,-.014):V(.092,.098,-.014);
 B.mao=maoCima(B.W,B.f+V(-.05f,0,.02f),V(-.93f,-.30f,-.16f));B.HC=V(0,FE?1.494f:1.500f,.012f);
 MA=Mao{.30,.36,.26,.24,.07,FE?.93f:1.03f};
 PEM=rotm(V(B.T.x,.0f,-.022f),FE?8:11,0,0);
 if(!FE){TR.rx={{.62,.120},{.70,.146},{.77,.152},{.84,.143},{.91,.139},{.98,.149},{1.05,.163},{1.105,.161},{1.15,.134},{1.185,.096},{1.23,.072}};
  TR.rz={{.62,.098},{.70,.110},{.77,.112},{.84,.103},{.91,.100},{.98,.108},{1.05,.117},{1.105,.110},{1.15,.092},{1.185,.080},{1.23,.071}};
  TR.cz={{.62,-.006},{.70,-.010},{.77,-.008},{.84,.002},{.91,.006},{.98,.006},{1.05,.004},{1.105,-.003},{1.15,-.008},{1.185,-.010},{1.23,-.010}};}
 else{TR.rx={{.62,.124},{.70,.151},{.77,.154},{.84,.133},{.91,.118},{.98,.126},{1.05,.139},{1.105,.138},{1.15,.114},{1.185,.080},{1.23,.059}};
  TR.rz={{.62,.100},{.70,.113},{.77,.113},{.84,.098},{.91,.088},{.98,.096},{1.05,.106},{1.105,.097},{1.15,.080},{1.185,.069},{1.23,.059}};
  TR.cz={{.62,-.008},{.70,-.013},{.77,-.012},{.84,.0},{.91,.006},{.98,.006},{1.05,.006},{1.105,-.002},{1.15,-.008},{1.185,-.010},{1.23,-.011}};}}
float tronco(V p){V q=esp(p);float d=TR.d(p,0,1.30f,.64f);
 d=smin(d,sph(q,B.S+V(FE?-.004f:.002f,-.006f,0),FE?.0490f:.0590f),.055f);
 d=smin(d,cap(q,V(.018,1.225,-.020),V(B.S.x-.030f,1.170,-.012),FE?.040f:.050f,FE?.030f:.038f),.045f);          // trapézio
 if(FE)d=smin(d,ell(q,V(.056,1.030,.070),V(.058,.056,.052)),.050f);else d=smin(d,ell(q,V(.066,1.062,.072),V(.076,.050,.044)),.050f);
 d=smin(d,cap(p,V(0,1.16,-.012),V(0,1.38,-.016),FE?.0600f:.0740f,FE?.0560f:.0690f),.035f);return d;}
float bracoN(V p,float g){V q=esp(p);float a=cap(q,B.S,B.E,(FE?.0410f:.0480f)+g,(FE?.0340f:.0390f)+g);float h;float b=capt(q,B.E,B.W,h);float r=mix(FE?.0345f:.0400f,FE?.0235f:.0275f,h)+(FE?.0025f:.0045f)*sinf(cl(h*1.6f)*PI);return smin(a,b-r-g,.025f);}
float pernaN(V p,float g){V q=esp(p);float a=cap(q,B.Q,B.J,(FE?.0800f:.0790f)+g,(FE?.0500f:.0530f)+g);float b=cap(q,B.J,B.T,(FE?.0480f:.0510f)+g,(FE?.0265f:.0305f)+g);float d=smin(a,b,.03f);
 d=smin(d,ell(q,mix(B.J,B.T,.30f)+V(.004f,0,-.014f),V(.047f+g,.085f,.046f+g)),.035f);return d;}
// pé esquerdo: calcanhar na origem, dedos para +z, dedão para dentro (-x)
float peA(V p){float d=ell(p,V(0,.031,-.003),V(.0300,.0330,.0350));d=smin(d,cap(p,V(.001,.027,.004),V(.005,.023,.085),.0265f,.0285f),.025f);d=smin(d,ell(p,V(.001,.020,.104),V(.0400,.0215,.0330)),.020f);d=smin(d,cap(p,V(0,.074,.006),V(-.004,.034,.084),.0270f,.0190f),.030f);d=smin(d,cap(p,V(0,.078,-.004),V(0,.125,-.007),.0275f,.0265f),.024f);
 const float X[5]={-.0225f,-.0040f,.0105f,.0235f,.0345f},Z[5]={.1420f,.1470f,.1420f,.1335f,.1220f},R[5]={.0142f,.0108f,.0102f,.0096f,.0088f};for(int i=0;i<5;i++){V a(X[i]*.92f,R[i]+.0035f,Z[i]-.028f),b(X[i],R[i]+.0010f,Z[i]);d=smin(d,cap(p,a,b,R[i]*.98f,R[i]),i?.0065f:.0080f);}return smax(d,-p.y,.004f);}
static float peN(V p){V u=PEM.in(esp(p));float s=FE?.98f:1.10f;return peA(u*(1/s))*s;}
float corpoN(V p){float d=smin(tronco(p),bracoN(p),.030f);d=smin(d,smax(pernaN(p),p.y-.80f,.02f),.040f);return d;}
// ---------- cabeça: origem no centro do crânio
struct Cara{float f,pal;float sor;};Cara RS{0,.30,1.0};
static const float RO_=.066f;static V oe(float s){return V(s*.0890f,-.002f,.1440f);}
static float palY(float x){float f=RS.f;return RO_*(1-2*RS.pal)+(.06f+.12f*f)*x-(7.2f)*x*x;}      // borda da pálpebra de cima; x cresce para fora
static float baiY(float x){return -RO_*.70f+.05f*x+6.6f*x*x;}
float cabe(V p,bool orelha,bool olho){float ax=fabsf(p.x),f=RS.f;V q(ax,p.y,p.z);
 float d=ell(p,V(0,.050,-.020),V(.216,.224,.228));
 d=smin(d,ell(p,V(0,-.082,.030),V(mix(.156,.141,f),.138,mix(.156,.148,f))),.11f);
 d=smin(d,sph(q,V(.090,-.066,.112),mix(.066,.067,f)),.085f);
 if(f<.5)d=smin(d,ell(q,V(.104,-.138,.020),V(.050,.050,.070)),.07f);
 d=smin(d,ell(p,V(0,-.192,.122),V(mix(.054,.037,f),.034,.040)),.070f);
 d=smin(d,cap(q,V(.040,.066,.186),V(.126,.060,.154),.020f,.016f),.055f);                               // osso da sobrancelha
 d=smax(d,-ell(q,V(.0890,.000,.234),V(.064,.050,.044)),.050f);                                          // órbita
 // nariz
 d=smin(d,cap(p,V(0,.030,.186),V(0,-.040,.216),.0125f,mix(.0200,.0165,f)),.034f);
 {V b(0,-.0475f,.2275f);d=smin(d,ell(p,b,V(mix(.0245,.0205,f),mix(.0215,.0185,f),mix(.0225,.0195,f))),.018f);d=smin(d,ell(q,V(mix(.0225,.0190,f),-.0545,.2165),V(.0140,.0120,.0165)),.012f);d=smax(d,-ell(q,V(.0115,-.0695,.2265),V(.0062,.0042,.0085)),.006f);}
 // boca
 {float my=-.1235f,s=RS.sor;float z0=.2015f;d=smin(d,ell(p,V(0,my+.002f,.158),V(.078,.044,.046)),.05f);
  auto lin=[&](float x){return my+.0180f*s*powf(min(x/.066f,1.15f),2.f);};float zf=z0-1.25f*ax*ax;
  float hs=.0100f*(1-.55f*powf(cl(ax/.062f),2.f)),hi=.0118f*(1-.62f*powf(cl(ax/.058f),2.f));
  float tp=ss(.074f,.050f,ax);
  float up=ell(V(0,p.y-(lin(ax)+.0078f-.0012f*expf(-ax*ax/(2*.008f*.008f))),p.z-(zf-.0030f)),V(),V(1,hs,.0105f)),dn=ell(V(0,p.y-(lin(ax)-.0098f),p.z-(zf-.0032f)),V(),V(1,hi,.0125f));
  d=smin(d,up+.050f*(1-tp),.012f);d=smin(d,dn+.050f*(1-tp),.012f);
  float y=p.y-lin(ax);d+=.0050f*expf(-y*y/(2*.0026f*.0026f))*ss(.072f,.056f,ax)*(p.z>.10f);
  V ct(.0695f,lin(.0695f)+.0010f,.1795f);d+=.0060f*expf(-dot(q-ct,q-ct)/(2*.0090f*.0090f));d-=.0050f*expf(-dot(q-ct-V(.020,.008,-.010),q-ct-V(.020,.008,-.010))/(2*.017f*.017f));}
 if(orelha){V e=q-V(.2130,-.010,-.012);float an=.34f;V r(e.x*cosf(an)-e.z*sinf(an),e.y,e.x*sinf(an)+e.z*cosf(an));float o=ell(r,V(0,0,0),V(.0190,.0530,.0350));o=smax(o,-ell(r,V(.0190,.0060,.0060),V(.0155,.0340,.0195)),.010f);o=smin(o,ell(r,V(.0060,-.004,.0170),V(.0070,.0120,.0070)),.008f);o=smin(o,sph(r,V(.0010,-.0450,.0110),.0125f),.012f);d=smin(d,o,.014f);}
 if(olho)for(int s=-1;s<=1;s+=2){V o=oe(s);V e=p-o;float re=len(e);float casca=fabsf(re-(RO_+.0042f))-.0052f;float ex=e.x*s;
  float up=smax(casca,-(e.y-palY(ex)),.0040f),dn=smax(casca,e.y-baiY(ex),.0040f),fr=-(e.z+.004f);up=smax(up,fr,.01f);dn=smax(dn,fr,.01f);float y=e.y+.0075f,co=smax(smax(casca,max(max(.0672f-34*y*y,.0560f)-ex,fabsf(y)-.0165f),.0030f),fr,.01f);d=smin(d,min(min(up,dn),co),.019f);d=smax(d,-(re-(RO_+.0002f)),.0012f);}/* as três cascas são a mesma esfera: juntar antes, sem suavizar, senão sobra uma ruga na têmpora */
 d=smin(d,cap(p,V(0,-.14,-.028),V(0,-.34,-.028),mix(.0720,.0590,f),mix(.0740,.0600,f)),.045f);
 return d;}
float cabN(V p,bool o){return cabe(p-B.HC,o,true);}
Peca corpo(string&meta){RS.f=FE?1:0;Peca P;
 Pt c=parte("cabeca","pele",B.HC+V(-.27,-.36,-.28),B.HC+V(.27,.30,.28),.0038f,[](V p){return smax(cabe(p-B.HC,true,true),B.HC.y-.300f-p.y,.004f);});c.erro=.17f;P.push_back(c);
 Pt t=parte("corpo","pele",V(-.50,.0,-.22),V(.50,1.34,.26),.0056f,[](V p){V q=esp(p);float d=corpoN(p);d=smin(d,mao(B.mao.in(q),MA,-1),.022f);d=smin(d,peN(p),.030f);return smax(d,p.y-(B.HC.y-.215f),.004f);});t.erro=.8f;P.push_back(t);
 // cílios apoiados na pálpebra
 static vector<pair<V,float>> L;L.clear();{auto Pp=[&](float x,float y,float a){V o=oe(1);V d=nor(V(x,y,sqrtf(max(RO_*RO_-x*x-y*y,1e-5f))));return o+d*(RO_+a);};for(int i=0;i<=16;i++){float t=-.90f+1.84f*i/16,x=t*RO_*.94f;L.push_back({Pp(x,palY(x)+.0004f,.0080f),mix(.0020f,FE?.0052f:.0040f,ss(0,.75,i/16.f))*(i>14&&!FE?.6f:1.f)});}
  if(FE){V a=L.back().first;L.push_back({a+V(.012f,.010f,-.004f),.0036f});L.push_back({a+V(.021f,.021f,-.011f),.0010f});}}
 Pt k=parte("cilios","cilio",B.HC+V(-.20,-.09,.05),B.HC+V(.20,.10,.26),.0021f,[](V p){V q=esp(p-B.HC);float d=1e9;for(size_t i=0;i+1<L.size();i++)d=min(d,cap(q,L[i].first,L[i+1].first,L[i].second,L[i+1].second));
  if(FE)for(int i=0;i<2;i++){size_t j=i?11:13;V a=L[j].first;d=min(d,cap(q,a,a+V(.0065f+.002f*(1-i),.0110f,.0010f),.0032f,.0008f));}return d;});k.erro=.6f;k.ocl=false;P.push_back(k);
 // sobrancelhas
 static vector<pair<V,float>> SB;SB.clear();{const float g=FE?.0088f:.0122f;V a(.034f,FE?.0830f:.0800f,.0),b(.092f,FE?.1130f:.1040f,.0),c(.154f,FE?.0830f:.0760f,.0);for(int i=0;i<=14;i++){float t=i/14.f;V w=a*((1-t)*(1-t))+b*(2*t*(1-t))+c*(t*t);float lo=.05f,hi=.26f;for(int m=0;m<15;m++){float z=(lo+hi)/2;(cabe(V(w.x,w.y,z),false,false)<0?lo:hi)=z;}w.z=lo+.0010f;SB.push_back({w,g*(.80f+.62f*t-1.12f*t*t)});}}
 Pt s=parte("sobrancelha","cabelo",B.HC+V(-.20,.03,.10),B.HC+V(.20,.16,.26),.0030f,[](V p){V q=esp(p-B.HC);float d=1e9;for(size_t i=0;i+1<SB.size();i++)d=min(d,cap(q,SB[i].first,SB[i+1].first,SB[i].second,SB[i+1].second));return (d+.0006f*sinf((q.x*.80f+q.y)*640.f))*.85f;});s.erro=.5f;s.ocl=false;P.push_back(s);
 char m[900];V o1=B.HC+oe(-1),o2=B.HC+oe(1);snprintf(m,900,"\"sx\":%d,\"olhos\":[[%f,%f,%f],[%f,%f,%f]],\"ro\":%f,\"hc\":[%f,%f,%f],\"S\":[%f,%f,%f],\"E\":[%f,%f,%f],\"W\":[%f,%f,%f],\"Q\":[%f,%f,%f],\"J\":[%f,%f,%f],\"T\":[%f,%f,%f],\"palma\":[%f,%f,%f]",SX,o1.x,o1.y,o1.z,o2.x,o2.y,o2.z,RO_,B.HC.x,B.HC.y,B.HC.z,B.S.x,B.S.y,B.S.z,B.E.x,B.E.y,B.E.z,B.W.x,B.W.y,B.W.z,B.Q.x,B.Q.y,B.Q.z,B.J.x,B.J.y,B.J.z,B.T.x,B.T.y,B.T.z,B.mao.z.x,B.mao.z.y,B.mao.z.z);meta=m;return P;}
