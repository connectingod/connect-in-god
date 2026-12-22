#include "comum.h"
// José aos 17 anos (Gn 37:2): exibe a roupa de diversas cores (37:3) e conta o sonho dos feixes (37:7)
static const float NC=6;
vector<Parte> jose(string&meta){vector<Parte>P;
 static Rosto R;R.jovem=.75;R.fem=.10;R.pele=hex(0xc98f63);R.labio=hex(0xb0645a);R.iris=hex(0x5a3820);R.palp=.18;R.sorri=1.35;R.maxi=.97;R.olharx=.05;R.olhary=.04;
 static M H=rotm(V(.006,1.668,.032),10,-2,-4);
 static V oD(-.195,1.295,-.005),cD(-.375,1.055,-.010),pD(-.485,.850,.135);static M mD;mD.o=pD;mD.y=nor(V(-.30,-.86,.42));mD.z=nor(V(.75,-.30,-.10)-mD.y*dot(mD.y,V(.75,-.30,-.10)));mD.x=cross(mD.y,mD.z);
 static V oE(.195,1.295,.000),cE(.400,1.095,.045),pE(.465,1.250,.255);static M mE=maoCima(pE,V(.22,.52,.82),V(-.45,.85,-.45));
 static Mao fD{1.05,1.30,.8,.75,.03,1.06},fE{.10,.18,.14,.05,.14,1.06};
 static M pe1=rotm(V(.110,.022,.165),16,0,0),pe2=rotm(V(-.105,.022,.200),-10,0,0);
 static F pele=[](V p){float d=cabeca(H.in(p),R);d=min(d,min(bracoP(p,mix(oD,cD,.4f),cD,pD,mD,fD,1,.92),bracoP(p,mix(oE,cE,.4f),cE,pE,mE,fE,1,.92)));for(int s=-1;s<=1;s+=2){const M&m=s>0?pe1:pe2;d=min(d,smin(cap(p,V(s*.095,.32,.04),m.out(V(0,.085,-.002)),.050,.036),pe(m.in(p)),.03));}return d;};
 P.push_back({"pele","pele",V(-.66,0,-.32),V(.66,2.0,.56),.0042,pele,[](V p,V n){V q=H.in(p);if(len(q)<.42&&q.y>-.30)return corPele(q,n,R);V c=R.pele;V v(c.x*1.02,c.y*.72,c.z*.62);return mix(c,v,ss(.08,.03,len(p-cE))*.35f);}});
 olhosP(P,R,H,0x1f1410,0x2a1810,.0128,.014,.018);
 // cabelo escuro, ondulado, com franja de lado
 static Mechas cb;if(cb.c.empty()){cb.k=.007f;auto pt=[](float g,float y,float o){g*=(float)M_PI/180;float yy=cl((y-.035f)/.232f,-1,1);float ra=y<.035f?1:sqrtf(1-yy*yy);return V(sinf(g)*(.222f*ra+o),y,-.02f+cosf(g)*(.232f*ra+o));};
   for(int c=0;c<3;c++)for(int i=0;i<26;i++){float g=-180+360.f*(i+.5f*(c&1))/26;float ag=fabsf(g);float o=.016f+.011f*c+.010f*hsh(i*3.3f+c*17);float fr=ss(62,30,ag);float fim=mix(ss(150,75,ag)*.150f-.180f,.150f-.0008f*(g+20)*1.f,fr)+.030f*hsh(i*5.1f+c*3)-.018f*c*(1-fr);if(ag>70&&ag<112)fim=max(fim,.010f);
     float vira=mix(6.f*sinf(i*2.1f),26.f,fr);V c0(.050f+.012f*c,.262f+.012f*c,-.035f);V p1=pt(g*.92f,.222f,o+.010f*fr+.012f),p2=pt(g+vira*.45f,mix(fim,.222f,.45f),o+.014f+.018f*fr),p3=pt(g+vira,fim,o+.004f+.014f*fr);
     cb.c.push_back(curva({mix(c0,p1,.25f)+V(0,.010f,0),p1,p2,p3},.0200f,.0285f+.006f*hsh(i+c*9.f),.0095f,18,.010f,7.f+3*hsh(i*2.2f+c),i*1.9f+c*2));}
   for(int i=0;i<5;i++){float g=-20.f+22*i;cb.c.push_back(curva({V(.045f,.262f,.02f),pt(g,.215f,.040f),pt(g+16,.180f,.052f),pt(g+34,.158f+.010f*hsh(i*3.f),.036f)},.018f,.0290f,.0060f,16,.006f,7,i));}}
 static F cabelo=[](V p){V q=H.in(p);if(len(q)>.44f)return len(q)-.38f;float d=ell(q,V(0,.045,-.030),V(.227,.236,.238));d=smax(d,-(q.y-mix(-.20f,.196f,ss(-.10,.18,q.z))),.03);if(fabsf(q.x)>.17f)d=smax(d,-(ell(V(fabsf(q.x),q.y,q.z),V(.235,-.010,-.005),V(.055,.062,.044))),.01f);return cb.d(q,d);};
 P.push_back({"cabelo","cabelo",V(-.38,1.40,-.38),V(.40,2.06,.40),.0044,cabelo,[](V p,V n){float t=cb.tom(H.in(p));return mix(hex(0x1e110c),hex(0x6b4026),cl(.08f+.60f*t+.32f*n.y));}});
 // roupa de diversas cores: cada cor é um pedaço inteiro do tecido, para a divisa sair nítida
 static Saia T;T.rx={{.13,.350},{.45,.300},{.93,.206},{1.12,.216},{1.27,.212},{1.35,.156},{1.42,.100}};T.rz={{.13,.318},{.45,.268},{.93,.164},{1.12,.172},{1.27,.156},{1.35,.126},{1.42,.096}};T.y0=.135;T.y1=1.412;
 T.dob=[](float th,float y){float w=th+.26f*sinf(2*th+1.1f)+.15f*sinf(3*th+2.6f);float b=ss(.97,.35,y);return b*(.034f*prega(w,9,.4f+y*1.1f)+.012f*prega(w,15,2.f-y*1.8f))+.009f*ss(.96,1.10,y)*ss(1.34,1.2,y)*prega(w,9,y*4);};
 static F mgA=[](V p){return mangaS(p,oD,cD,mix(cD,pD,.86f),.088,.082,.108,.050,.007,1);},mgB=[](V p){return mangaS(p,oE,cE,mix(cE,pE,.80f),.088,.082,.108,.085,.007,2.4);};
 static F ctA=[](V p){return corteM(p,oD,cD,pD,.80f);},ctB=[](V p){return corteM(p,oE,cE,pE,.72f);};
 static V gr=mD.out(V(.0,.085,.030));
 static F corpo=[](V p){float d=T.d(p);d=smin(d,tri(p,gr+V(-.004,.012,-.01),V(-.170,.880,.060),V(-.290,.215,.110),.012f),.055f);d=smax(d,.150f-p.y,.014f);d=smax(d,-max(T.d(p,-.030f),p.y-.36f),.01);V g(p.x-.004f,(p.y-1.428f)*.9f,p.z-.050f);return smax(d,-(len(g)-.090f),.012);};
 static auto manga2=[](V p,int s){float c=s?ctB(p):ctA(p),m=s?mgB(p):mgA(p);float a=smax(m,c,.010f);return smax(a,-max(m+.015f,-c-.10f),.006f);};
 static F tun=[](V p){return smin(corpo(p),min(manga2(p,0),manga2(p,1)),.035f);};
 // coordenada das faixas: em V no corpo, ao longo do braço nas mangas
 static auto naManga=[](V p,int s){return max(s?mgB(p):mgA(p),(s?ctB(p):ctA(p))-.02f)-corpo(p);};
 static auto fx=[](V p)->float{float h1,h2;for(int s=0;s<2;s++){if(p.x*(s?1:-1)<.10f||naManga(p,s)>0)continue;V o=s?oE:oD,c=s?cE:cD,w=s?pE:pD;float d1=capt(p,o,c,h1),d2=capt(p,c,w,h2);float L1=len(c-o);float al=mix(min(dot(p-o,nor(c-o)),L1+.06f),max(L1+dot(p-c,nor(w-c)),L1-.06f),ss(-.055f,.055f,d1-d2));return 2+(al-.075f)/.062f;}
   float y=p.y+.16f*fabsf(p.x)*ss(1.4,.9,p.y);return 40-(y-.150f)/.074f;};
 static const uint32_t CO[6]={0xd23b2c,0xf3b62f,0x2f8f57,0x2f63bd,0x7a3fae,0xef7d2d};
 for(int k=0;k<6;k++)P.push_back({"tunica"+to_string(k),"pano",V(-.66,.10,-.40),V(.66,1.48,.46),.0056,[k](V p){float t=tun(p);if(t>.05f)return t;float u=(fx(p)-k-.5f)/6;float f=(fabsf(u-roundf(u))*6-.5f)*.062f;return max(t,f);},[k](V p,V n){return hex(CO[k])*(1+.12f*fbm(p*22.f));}});
 // vivos claros nas divisas, e losangos numa faixa sim, outra não
 P.push_back({"vivos","pano",V(-.66,.10,-.40),V(.66,1.48,.46),.0040,[](V p){float t=tun(p);if(fabsf(t)>.04f)return fabsf(t);float u=fx(p);float f=fabsf(u-roundf(u))*.066f-.0052f;if(p.y<.20f&&fabsf(p.x)<.4f)f=min(f,fabsf(p.y-.163f)-.0125f);float dg=len(V(p.x-.004f,(p.y-1.428f)*.9f,p.z-.050f))-.090f;if(p.y>1.25f)f=min(f,fabsf(dg-.013f)-.0110f);for(int s=0;s<2;s++){V c=s?cE:cD,w=s?pE:pD;float h=dot(p-mix(c,w,s?.72f:.80f),nor(w-c));if(h>-.05f&&len(p-w)<.20f)f=min(f,fabsf(h+.016f)-.0130f);if(p.x*(s?1:-1)>.10f&&p.y>.98f&&len(p-(s?oE:oD))<.20f)f=min(f,fabsf(naManga(p,s))*.55f-.0060f);}
   return max(fabsf(t)-.0046f,f)*.8f;},[](V,V){return hex(0xf8e6b8);}});
 P.push_back({"losangos","pano",V(-.66,.14,-.40),V(.66,1.20,.46),.0036,[](V p){float t=tun(p);if(fabsf(t)>.04f||p.y>1.18f)return max(fabsf(t),.02f);float u=fx(p);if(u<14)return .03f;int k=(int)floorf(u);if(k&1)return .02f+.0f;float v=(u-k-.5f)*.070f;float a=T.ang(p)*22/(2*M_PI);float r=pf(p.y,T.rx);float w=(a-floorf(a)-.5f)*2*M_PI/22*r;float f=(fabsf(w)*.8f+fabsf(v))-.0175f;return max(fabsf(t)-.0050f,f)*.7f;},[](V,V){return hex(0xf8e6b8);}});
 // faixa da cintura
 P.push_back({"cinto","pano",V(-.30,.52,-.26),V(.30,1.04,.34),.0042,[](V p){float th=T.ang(p);float y=p.y-.942f-.010f*sinf(th+.6f);float d=max(T.d(p,.018f+.005f*sinf(y*160+th*2)),fabsf(y)-.042f);d=smax(d,-T.d(p,-.004),.004);V k(.070,.930,.176);d=smin(d,ell(p,k,V(.032,.034,.022)),.012);for(int i=0;i<2;i++){Chain c=curva({k,k+V(.012-.026*i,-.12,.040),k+V(.032-.052*i,-.28-.035*i,.072)},.015,.021,.025,8);d=smin(d,c.d(p)+.003f*sinf(p.x*300),.008f);}return d*.85f;},[](V p,V){return mix(hex(0xe9d3a0),hex(0xfaf0d6),cl(.5f+.7f*sinf(p.y*190)));}});
 P.push_back({"couro","couro",V(-.24,-.01,.04),V(.24,.15,.42),.0044,[](V p){float d=1e9;for(auto&f:{pe1,pe2}){V w=f.in(p);d=min(d,min(sola(w),tiras(w)));}return d;},[](V p,V){return hex(0x6f4526)*(1+.2f*fbm(p*30.f));}});
 // um feixe de trigo na origem; a página e o Blender repetem os doze
 static vector<Chain>ha;static vector<pair<V,V>>gr_;if(ha.empty())for(int i=0;i<34;i++){float a=i*2.399963f,r=.052f*sqrtf((i+.5f)/34);V b(cosf(a)*r*1.35f,0,sinf(a)*r*1.35f),m(cosf(a)*r*.62f,.150f,sinf(a)*r*.62f),t(cosf(a)*r*2.0f,.300f+.035f*hsh(i*3.f)-1.6f*r*r*18,sinf(a)*r*2.0f);ha.push_back(curva({b,m,t},.0085f,.0075f,.0055f,8));V d=nor(t-m+V(cosf(a)*.03f,0,sinf(a)*.03f));gr_.push_back({t,d});}
 P.push_back({"feixe","chao",V(-.17,-.01,-.17),V(.17,.44,.17),.0040,[](V p){float d=1e9;for(auto&c:ha)d=smin(d,c.d(p),.004f);for(auto&g:gr_){V q=p-g.first;float l=len(q-g.second*.03f);if(l>.075f){d=min(d,l-.045f);continue;}float h=dot(q,g.second);V r=q-g.second*h;float e=cap(q,V(),g.second*.062f,.0125f,.0060f);e+=.0030f*sinf(h*230)*(1);(void)r;d=min(d,e*.8f);}return d;},[](V p,V n){return mix(hex(0xb8822c),hex(0xf5d271),cl(p.y*2.4f+.25f*nz(p*70.f)+.15f*n.y));}});
 P.push_back({"feixel","pano",V(-.09,.10,-.09),V(.09,.20,.09),.0036,[](V p){float r=sqrtf(p.x*p.x+p.z*p.z);float d=len(V(r-.040f,(p.y-.150f)*.62f,0))-.0125f;d=smin(d,sph(p,V(.0,.150,.052),.0145f),.006f);d=min(d,cap(p,V(.004,.150,.056),V(.030,.118,.066),.0065,.0050));d=min(d,cap(p,V(-.004,.150,.056),V(-.028,.112,.062),.0065,.0050));return d*.8f;},[](V,V){return hex(0xa8642c);}});
 // chão de roça ceifada
 P.push_back({"base","chao",V(-.78,-.20,-.78),V(.78,.05,.78),.0068,[](V p){float a=atan2f(p.z,p.x),r=sqrtf(p.x*p.x+p.z*p.z);float R0=.715f+.012f*sinf(5*a+.6f)+.008f*sinf(9*a+1.6f);float su=.011f*sinf((p.z*.92f+p.x*.38f)*46)*ss(.70,.60,r);float d=smax(max(r-R0,-p.y-.168f),p.y+.006f-su-.010f*nz(p*V(5,0,5)),.030f);if(p.y<-.045f)d+=.016f*fabsf(fbm(p*V(8,13,8),3));return d*.8f;},[](V p,V n){float su=sinf((p.z*.92f+p.x*.38f)*46);V t=mix(hex(0x7f5430),hex(0xc08a4e),cl(.5f+.8f*fbm(p*V(9,14,9))));return p.y>-.035f?mix(t,hex(0xe0b662),cl(.25f+.4f*su)):t;}});
 static vector<Chain>re;if(re.empty())for(int i=0;i<130;i++){float a=hsh(i*1.7f)*6.283f,r=.67f*sqrtf(hsh(i*3.3f+1));V b(r*cosf(a),-.012f,r*sinf(a));if(len(b-V(.11,0,.22))<.10f||len(b-V(-.11,0,.26))<.10f)continue;re.push_back(curva({b,b+V(.010f*sinf(i),.022f,.008f*cosf(i)),b+V(.016f*sinf(i*2.f),.034f+.022f*hsh(i*2.f),.014f*cosf(i))},.0062,.0058,.0050,3));}
 P.push_back({"capim","chao",V(-.72,-.03,-.72),V(.72,.08,.72),.0038,[](V p){float d=1e9;for(auto&c:re){float b=c.bb(p);if(b<d)d=min(d,max(b,0.f)>.03f?b:c.d(p));}return d;},[](V p,V){return mix(hex(0xb98a35),hex(0xf0d079),cl(p.y*16+.3f*nz(p*30.f)));}});
 // doze feixes: o de José é o primeiro, maior, à frente e à esquerda dele
 string x=",\"feixes\":[";char b[90];snprintf(b,90,"[%.3f,%.3f,%.2f,%.2f]",.415f,.420f,1.32f,.4f);x+=b;int n=0;for(int i=0;i<13&&n<11;i++){float a=(50+360.f*(i+1.35f)/13.4f)*M_PI/180;float r=.590f;snprintf(b,90,",[%.3f,%.3f,%.2f,%.2f]",r*sinf(a),r*cosf(a),.86f+.10f*hsh(i*3.f),i*1.7f);x+=b;n++;}x+="]";
 meta=metaJ(R,H,"#5f3c22",x.c_str());return P;}
