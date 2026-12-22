#include "comum.h"
Mechas cabeloLongo(int J,float r,float fim,float onda,float abre,int cam,float k,float corte,float meio);
// Samuel menino: a túnica que a mãe fazia (1Sm 2:19), o éfode de linho (2:18), o cabelo que nunca foi cortado (1:11), a cama e a lâmpada (3:3)
vector<Parte> samuel(string&meta){vector<Parte>P;
 static Rosto R;R.fem=.12;R.jovem=.95;R.pele=hex(0xd6a077);R.labio=hex(0xb86a58);R.iris=hex(0x4a2f18);R.palp=.15;R.sorri=1.25;R.maxi=.95;R.olharx=-.10;R.olhary=.13;R.sarda=.25;
 static const float OZ=.165f; // fica de pé na frente da cama
 static M H=rotm(V(.004,1.150,.030+OZ),-9,-7,7);
 static V oD(-.142,.842,OZ),cD(-.322,.800,.030+OZ),pD(-.312,.985,.100+OZ);static M mD=maoCima(pD,V(.16,.95,-.06),V(.62,-.05,.78));
 static V oE(.142,.842,OZ),cE(.282,.668,.045+OZ),pE(.108,.735,.182+OZ);static M mE=maoCima(pE,V(-.95,.24,-.02),V(-.05,.05,-1));
 static Mao fD{.22,.30,.26,.30,.05,.88},fE{.12,.20,.16,.25,.06,.88};
 static M p1=rotm(V(.078,.010,.050+OZ),16,0,0),p2=rotm(V(-.078,.010,.030+OZ),-16,0,0);
 static F pele=[](V p){float d=cabeca(H.in(p),R);V o(p.x,p.y,p.z-OZ);float t=smin(ell(o,V(0,.785,.0),V(.122,.12,.090)),cap(o,V(-.105,.848,-.006),V(.105,.848,-.006),.044,.044),.05);d=smin(d,t,.045);
  float a=smin(smin(cap(p,oD,cD,.044,.038),cap(p,cD,pD,.038,.027),.02f),mao(mD.in(p),fD,1),.022),b=smin(smin(cap(p,oE,cE,.044,.038),cap(p,cE,pE,.038,.027),.02f),mao(mE.in(p),fE,-1),.022);d=min(d,min(a,b));
  for(int s=-1;s<=1;s+=2){const M&m=s>0?p1:p2;V q=m.in(p)*(1/.86f);V t2=m.out(V(0,.075,-.002)),j(s*.075f,.335f,OZ+.01f);float l=smin(cap(p,j,t2,.047,.034),ell(p,mix(j,t2,.35f)+V(0,0,-.016),V(.040,.080,.040)),.03f);d=min(d,smin(l,pe(q)*.86f,.025f));}return d;};
 P.push_back({"pele","pele",V(-.42,.0,-.14),V(.38,1.46,.56),.0040,pele,[](V p,V n){V q=H.in(p);if(len(q)<.42&&q.y>-.27)return corPele(q,n,R);return R.pele;}});
 olhosP(P,R,H,0x24150d,0x4a2c17,.0110,.012,.016);
 // cabelo castanho comprido, penteado para trás e preso na nuca; mechas soltas na testa
 static Mechas cb;if(cb.c.empty()){cb.k=.0070f;auto cr=[](float g,float y,float e){float yy=cl((y-.035f)/.232f,-1,1);float ra=y<.035f?1:sqrtf(1-yy*yy);return V(sinf(g)*(.222f*ra+e),y,-.02f+cosf(g)*(.232f*ra+e));};
   for(int c=0;c<2;c++)for(int s=-1;s<=1;s+=2)for(int i=0;i<=12;i++){float u=(i+.5f*c)/12.f;if(u>1.02f)continue;float a=u*1.42f;V r0(s*(.010f+.198f*sinf(a)),.214f-.165f*powf(u,1.7f),.158f-.090f*u*u);float g=s*mix(172,118,powf(u,.7f))*M_PI/180,o=.016f+.012f*c+.008f*hsh(i*3.7f+c*5+s);
     V m1=r0+V(s*.012f*u,.036f-.022f*u,-.050f),m2(s*(.028f+.185f*sinf(a*.98f)),.264f-.150f*powf(u,1.5f)+.6f*o*(1-u),-.030f-.015f*u);m2=m2+nor(m2)*(o*.7f);
     cb.c.push_back(curva({r0,m1,m2,cr(g,.070f-.05f*u,o),cr(g*1.02f,-.07f,o+.004f),V(s*(.016f+.020f*u),-.155f,-.245f)},.0130f,.0240f,.0150f,26,.008f,8.f+3*hsh(i*2.f+c),i*1.7f+s));}
   for(int i=0;i<9;i++){float u=(i-4)/4.f;V t(-.030f+.020f*u,-.160f,-.248f);cb.c.push_back(curva({t,t+V(.018f*u,-.055f,-.050f),t+V(.034f*u,-.140f,-.052f),t+V(.030f*u+.012f,-.225f-.03f*hsh(i*3.f),-.030f)},.0170f,.0190f,.0050f,16,.008f,9,i));}
   for(int i=0;i<10;i++){float u=i/9.f;float x0=.070f-.150f*u;V a(x0,.236f-.02f*fabsf(u-.4f),.098f),b(x0-.028f,.226f,.162f),c(x0-.060f-.03f*u,.182f-.030f*u,.192f-.030f*u),e(x0-.088f-.04f*u,.128f-.045f*u,.196f-.055f*u);cb.c.push_back(curva({a,b,c,e},.0140f,.0165f,.0045f,16,.004f,6,i));}}
 static F cabelo=[](V p){V q=H.in(p);float l=len(q-V(0,-.05f,-.06f));if(l>.52f)return l-.44f;float d=ell(q,V(0,.045,-.030),V(.225,.235,.238));d=smax(d,-(q.y-mix(-.165f,.195f,ss(-.11,.16,q.z))),.03);return cb.d(q,d);};
 P.push_back({"cabelo","cabelo",V(-.36,.72,-.32),V(.36,1.48,.42),.0044,cabelo,[](V p,V n){float t=cb.tom(H.in(p));return mix(hex(0x3a2111),hex(0x9a6538),cl(.10f+.60f*t+.30f*n.y));}});
 P.push_back({"fitac","pano",V(-.12,.86,-.20),V(.14,1.10,.02),.0032,[](V p){V q=H.in(p)-V(-.022,-.158,-.246);float r=len(V(q.x,q.z,0));return max(fabsf(r-.036f)-.0075f,fabsf(q.y)-.015f)*.9f;},[](V,V){return hex(0x8573ad);}});
 // túnica pequena, cor de mostarda, com o barrado lilás (as cores da mãe)
 static Saia T;T.rx={{.275,.232},{.44,.196},{.62,.146},{.74,.158},{.83,.156},{.89,.112}};T.rz={{.275,.208},{.44,.172},{.62,.122},{.74,.132},{.83,.118},{.89,.092}};T.y0=.280;T.y1=.888;
 T.dob=[](float th,float y){float w=th+.24f*sinf(2*th+1.2f)+.14f*sinf(3*th+.4f);return ss(.60,.34,y)*(.024f*prega(w,8,1.1f+y*1.6f)+.009f*prega(w,14,y*3));};
 static auto O=[](V p){return V(p.x,p.y,p.z-OZ);};
 static F mgA=[](V p){return mangaS(p,oD+V(.03,-.004,0),mix(oD,cD,.4f),mix(oD,cD,.80f),.066,.064,.074,.022,.005,1);},mgB=[](V p){return mangaS(p,oE+V(-.03,-.004,0),mix(oE,cE,.4f),mix(oE,cE,.80f),.066,.064,.074,.022,.005,2);};
 static V n1=nor(cD-oD),n2=nor(cE-oE);static F cA=[](V p){return dot(p-mix(oD,cD,.66f),n1);},cB=[](V p){return dot(p-mix(oE,cE,.66f),n2);};
 static auto gola=[](V o){return len(V(o.x,(o.y-.892f)*.9f,o.z-.050f))-.066f;};
 static F tun=[](V p){V o=O(p);float d=T.d(o);d=smax(d,-max(T.d(o,-.024f),o.y-.42f),.01f);d=smax(d,-gola(o),.010f);float a=smax(mgA(p),cA(p),.010f),b=smax(mgB(p),cB(p),.010f);a=smax(a,-max(mgA(p)+.012f,-cA(p)-.06f),.006f);b=smax(b,-max(mgB(p)+.012f,-cB(p)-.06f),.006f);return smin(d,min(a,b),.035f);};
 P.push_back({"tunica","pano",V(-.36,.25,-.12),V(.34,.93,.46),.0050,tun,[](V p,V n){return hex(0xd9a743)*(1+.11f*fbm(p*22.f));}});
 P.push_back({"debrum","pano",V(-.36,.25,-.12),V(.34,.93,.46),.0038,[](V p){V o=O(p);float f=1e9;if(o.y<.42f)f=min(fabsf(o.y-.318f)-.0125f,fabsf(o.y-.345f)-.0040f);if(len(p-mix(oD,cD,.6f))<.13f)f=min(f,fabsf(cA(p)+.018f)-.0095f);if(len(p-mix(oE,cE,.6f))<.13f)f=min(f,fabsf(cB(p)+.018f)-.0095f);return max(fabsf(tun(p))-.0048f,f);},[](V,V){return hex(0x8573ad);}});
 // éfode de linho: frente e costas, com alças
 static auto ef=[](V o){float a=fabsf(T.ang(o));float w=mix(.78f,.66f,ss(.60,.84,o.y));float lat=min(a-w,(float)M_PI-w-a)*.17f;return smax(lat,max(o.y-.872f,.405f+.006f*sinf(a*14)-o.y),.018f);};
 static F efo=[](V p){V o=O(p);float s=T.d(o,.017f);float d=smax(fabsf(s)-.0075f,ef(o),.008f);d=smax(d,-(gola(o)-.010f),.010f);for(int k=-1;k<=1;k+=2){Chain c=curva({V(k*.070f,.842,.112),V(k*.092f,.892,.055),V(k*.098f,.900,-.010),V(k*.088f,.868,-.082)},.016,.017,.016,10);d=smin(d,c.d(o),.012f);}return d*.85f;};
 P.push_back({"efode","pano",V(-.24,.37,-.10),V(.24,.94,.42),.0042,efo,[](V p,V n){return hex(0xf5f0e4)*(1+.06f*fbm(p*24.f)+.03f*sinf(p.y*420));}});
 P.push_back({"efodeb","pano",V(-.24,.37,-.10),V(.24,.94,.42),.0034,[](V p){V o=O(p);return max(fabsf(efo(p))-.0042f,max(o.y-.852f,fabsf(ef(o)+.017f)-.0055f));},[](V,V){return hex(0x4f7fae);}});
 P.push_back({"cinto","pano",V(-.22,.42,-.08),V(.22,.68,.40),.0036,[](V p){V o=O(p);float th=T.ang(o);float y=o.y-.620f+.006f*cosf(th);float d=max(T.d(o,.030f+.003f*sinf(y*200+th*2)),fabsf(y)-.022f);d=smax(d,-T.d(o,.012f),.004);V k(-.052,.616,.150);d=smin(d,ell(o,k,V(.020,.020,.015)),.008);for(int i=0;i<2;i++){Chain c=curva({k,k+V(-.010+.022*i,-.075,.016),k+V(-.024+.040*i,-.165-.02*i,.030)},.009,.012,.014,8);d=smin(d,c.d(o),.006f);}return d*.85f;},[](V p,V){return mix(hex(0x6d5c94),hex(0xa997d2),cl(.5f+.7f*sinf(p.y*210)));}});
 // cama baixa com almofada e cobertor dobrado
 static const V LC(.015,0,-.300);
 P.push_back({"leito","madeira",V(-.72,-.03,-.52),V(.74,.13,-.08),.0050,[](V p){V q=p-LC;float d=box(q-V(0,.055f,0),V(.665,.020,.172),.010f);for(int x=-1;x<=1;x+=2)for(int z=-1;z<=1;z+=2)d=min(d,cap(q,V(x*.600f,.050f,z*.128f),V(x*.606f,.0f,z*.132f),.024,.020));return d+.0014f*fbm(p*V(8,40,40),3);},[](V p,V){return mix(hex(0x744724),hex(0xb07a46),cl(.5f+.8f*fbm(p*V(6,40,46))));}});
 P.push_back({"colchao","pano",V(-.70,.04,-.52),V(.72,.20,-.08),.0050,[](V p){V q=p-LC-V(0,.103f,0);float d=box(q,V(.640,.030,.158),.026f)-.004f*fbm(p*9.f,3);return d*.9f;},[](V p,V n){return mix(hex(0xd8c49c),hex(0xf5e8cb),cl(.5f+.6f*fbm(p*14.f)+.2f*n.y));}});
 P.push_back({"colchaob","pano",V(-.70,.04,-.52),V(.72,.20,-.08),.0036,[](V p){V q=p-LC-V(0,.103f,0);float d=box(q,V(.640,.030,.158),.026f)-.004f*fbm(p*9.f,3);float f=1e9;for(float x:{-.46f,-.40f,-.10f,-.04f})f=min(f,fabsf(q.x-x)-.0075f);return max(fabsf(d)-.0042f,f);},[](V p,V){return hex(0x4f7fae);}});
 P.push_back({"almofada","pano",V(.36,.10,-.50),V(.72,.28,-.10),.0046,[](V p){V q=rotm(V(.535,.172,-.300),6,0,-4).in(p);float e=powf(powf(fabsf(q.x)/.125f,3.2f)+powf(fabsf(q.z)/.150f,3.2f),1/3.2f);float t=.052f*sqrtf(max(0.f,1-e*e*.94f));float d=max(fabsf(q.y)-t,(e-1)*.12f);return d*.62f-.006f;},[](V p,V n){return hex(0xf0e6cf)*(1+.07f*fbm(p*16.f));}});
 P.push_back({"cobertor","pano",V(-.70,.10,-.52),V(-.36,.26,-.08),.0044,[](V p){V q=rotm(V(-.525,.168,-.300),0,0,0).in(p);float d=box(q,V(.108,.034,.150),.022f)+.006f*sinf(q.y*150)*ss(.08,.104,fabsf(q.x));return d*.8f;},[](V p,V n){V q=p-V(-.525f,.168f,-.300f);return mix(hex(0x9c3f36),hex(0xc85c4c),cl(.5f+.6f*fbm(p*15.f)))*(fabsf(fabsf(q.z)-.10f)<.010f?1.35f:1.f);}});
 // lâmpada do templo num pedestal
 static V lp(-.620,0,-.020);
 P.push_back({"lampada","ouro",V(-.78,-.02,-.20),V(-.46,1.02,.20),.0036,[](V p){V q=p-lp;float r=len(V(q.x,0,q.z));float d=smax(len(V(q.x,(q.y+.030f)*1.6f,q.z))-.098f,-q.y,.006f);d=smin(d,cap(q,V(0,.02,0),V(0,.84,0),.0135,.0120),.02f);for(float y:{.12f,.40f,.68f})d=smin(d,ell(q,V(0,y,0),V(.028,.020,.028)),.010f);d=smin(d,ell(q,V(0,.405,0),V(.020,.055,.020)),.012f);
   V b=(q-V(0,.880f,0))*(1/1.45f);float t=ell(b,V(0,0,0),V(.072,.036,.066));t=smin(t,cap(b,V(0,.006,.045),V(0,.016,.092),.022,.014),.020f);t=smax(t,b.y-.018f,.004f);t=smax(t,-ell(b,V(0,.018,.004),V(.056,.026,.052)),.004f);t=smax(t,-cap(b,V(0,.024,.050),V(0,.030,.096),.012,.009),.003f);(void)r;return min(d,t*1.45f);},[](V p,V){return hex(0xdc9f3c);}});
 static V fb(lp.x,.910,lp.z+.126f);static vector<Chain>fg;if(fg.empty())for(int i=0;i<4;i++){float a=i*2.4f;V b=fb+V(.005f*cosf(a),0,.005f*sinf(a));float h=i?.095f+.03f*hsh(i*3.f):.150f;fg.push_back(curva({b,b+V(.009f*sinf(i*2.f),h*.45f,.004f),b+V(-.005f,h,0)},.0210,.0165,.0016,10));}
 P.push_back({"fogo","fogo",fb-V(.06,.04,.06),fb+V(.06,.20,.06),.0032,[](V p){float d=1e9;for(auto&c:fg)d=smin(d,c.d(p),.010f);return d;},[](V p,V){float t=cl((p.y-fb.y)/.145f);return mix(mix(hex(0xfff3b8),hex(0xffb52f),ss(.05,.5,t)),hex(0xf4691a),ss(.5,1.,t));}});
 // piso do templo, em forma oval
 static auto lj=[](V p,float&id){float c=cosf(-.22f),s=sinf(-.22f);float x=p.x*c-p.z*s,z=p.x*s+p.z*c;float l=.215f;float r=floorf(z/l);x+=.5f*l*1.35f*(((int)r)&1);float w=l*1.35f;float k=floorf(x/w);id=hsh(k*5.3f+r*17.1f);float a=x-k*w,b=z-r*l;return min(min(a,w-a),min(b,l-b))+.004f*nz(p*24.f);};
 P.push_back({"base","chao",V(-.90,-.20,-.70),V(.90,.05,.70),.0068,[](V p){float a=atan2f(p.z/.645f,p.x/.845f),r=len(V(p.x/.845f,0,p.z/.645f)),id;(void)a;float s=lj(p,id);float d=smax(max((r-1)*.66f,-p.y-.165f),p.y+.003f-.005f*id,.014f);d+=.010f*ss(.013,.004,s)*ss(-.03,-.01,p.y);if(p.y<-.040f)d+=.007f*ss(.006,.0,fabsf(p.y+.085f))+.006f*fbm(p*12.f,3);return d*.85f;},[](V p,V n){float id;float s=lj(p,id);V c=mix(hex(0xa9957a),hex(0xddcdb0),cl(.25f+.55f*id+.45f*fbm(p*11.f)));return p.y>-.035f?mix(c,hex(0x755a40),ss(.015,.005,s)*.75f):mix(hex(0x94805f),hex(0xcbb893),cl(.5f+.7f*fbm(p*9.f)));}});
 char x[220];snprintf(x,220,",\"fogo\":[%f,%f,%f],\"cama\":[%f,%f,%f],\"pes\":[0,0,%f]",fb.x,fb.y,fb.z,-.665f,.355f,-.290f,OZ);meta=metaJ(R,H,"#5a3a1e",x);return P;}
