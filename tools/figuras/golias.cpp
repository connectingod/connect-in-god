// Golias (1 Samuel 17:4-7): capacete de bronze, couraça de escamas, caneleiras, dardo às costas e espada. As escamas são desenhadas pela página, com textura.
// Cada arma é uma parte separada, para a página vestir uma de cada vez
#include "corpo.h"
vector<Parte> golias(string&meta){vector<Parte>P;auto poe=[&](int cam,Parte q){camadaDe[q.nome]=cam;P.push_back(q);};
 static Corpo B;B.f=1.38f;B.KH=.625f;B.H=rotm(V(0,1.600f,.030f),0,0,0);Rosto&R=B.R;R.velho=.45;R.pele=hex(0xb57f58);R.labio=hex(0x985848);R.iris=hex(0x3d2a1a);R.palp=.40;R.sorri=-.45;R.maxi=1.20;R.olhary=-.12;
 B.mD=B.mE=Mao{1.0,1.20,.80,.85,.02,1.16};
 poePele(B,poe,.0048f,false);
 // o ombro some debaixo da manga
 for(auto&q:P)if(q.nome=="bracoD"||q.nome=="bracoE"){int l=q.nome=="bracoD"?-1:1;F g=q.f;q.f=[g,l](V p){V a=esp(p,l);float L=len(JE-JS),s=dot(a-JS,nor(JE-JS))/L;return smax(g(p),(.62f-s)*L,.004f);};}
 static V HC=hex(0x1d130d),HL=hex(0x4a3222);
 static F cabelo=[](V p){V q=B.hd(p);float an=atan2f(q.x,q.z+.026f),c=cosf(an);float d=ell(q,V(0,.045,-.030),V(.229,.236,.242));float t=an*24+sinf(q.y*22+an*3)*.9f;d-=.0065f*powf(.5f+.5f*sinf(t),.7f);float lm=c>0?mix(-.05f,.150f,ss(.1f,.7f,c)):mix(-.05f,-.215f,ss(0,.6f,-c));d=smax(d,lm-q.y,.015f);return d*B.KH*.85f;};
 poe(0,{"cabelo","cabelo",V(-.22,1.42,-.22),V(.22,1.86,.22),.0044,cabelo,[](V p,V n){V q=B.hd(p);float an=atan2f(q.x,q.z+.026f);return mix(HC,HL,cl(.10f+.45f*(.5f+.5f*sinf(an*24+sinf(q.y*22+an*3)*.9f))+.25f*n.y));}});
 // barba cheia e curta
 static Mechas bb;if(bb.c.empty()){bb.k=.0075;for(int c=0;c<3;c++){int N=c==2?11:21;for(int i=0;i<=N;i++){float u=2.f*i/N-1+(c==1?1.f/N:0);if(fabsf(u)>1)continue;float a=u*(c==2?54:86)*M_PI/180,au=fabsf(u);V r0(.212f*sinf(a),-.180f+.205f*powf(au,2.1f)+(c==1?.030f:0),.010f+.162f*cosf(a)-.02f*au);if(c==2)r0=V(.098f*sinf(a)*1.2f,-.164f+.012f*au,.202f-.05f*au*au);
    float lg=-.292f+.090f*powf(au,2.f)+.022f*hsh(i*3.7f+c*5);V t(.150f*u,lg,.168f-.080f*au+.016f*(c==2));V m=mix(r0,t,.5)+V(.024f*u,0,.032f);bb.c.push_back(curva({r0,m,t},.0195f,.0220f,.0070f,12,.008f,9.f,i*2.1f+c));}}
   for(int s=-1;s<=1;s+=2)for(int i=0;i<5;i++){float o=i/4.f;bb.c.push_back(curva({V(s*(.006f+.004f*i),-.082f-.006f*i,.228f-.003f*i),V(s*(.047f+.008f*o),-.104f-.012f*o,.214f),V(s*(.092f+.014f*o),-.156f-.012f*o,.186f)},.0104f,.0130f,.0045f,12,.004f,8,i));}
   for(int s=-1;s<=1;s+=2)for(int i=0;i<4;i++){float y=.055f-.035f*i;bb.c.push_back(curva({V(s*.214f,y,.050f-.004f*i),V(s*.218f,y-.05f,.062f),V(s*.210f,y-.11f,.072f)},.014f,.018f,.008f,8,.003f,6,i));}}
 static F barba=[](V p){V q=B.hd(p);float l=len(q-V(0,-.19f,.10f));if(l>.37f)return (l-.29f)*B.KH;float d=ell(q,V(0,-.215,.114),V(.142,.074,.080));d=smax(d,q.y+.178f,.03f);return bb.d(q,d)*B.KH;};
 poe(0,{"barba","cabelo",V(-.21,1.32,-.02),V(.21,1.72,.30),.0038,barba,[](V p,V n){V q=B.hd(p);return mix(HC,HL,cl(.08f+.55f*bb.tom(q)+.22f*n.y));}});
 // sobrancelhas franzidas
 poe(0,{"sobr","cabelo",V(-.24,1.4,-.1),V(.24,1.9,.34),.0024,[](V p){V q=B.hd(p);q.x=fabsf(q.x);float d=1e9;V a(.030,.060,.2200),b(.088,.094,.2060),c(.150,.082,.158),u=a;for(int i=1;i<=8;i++){float t=i/8.f,s=(i-1)/8.f;V w=a*((1-t)*(1-t))+b*(2*t*(1-t))+c*(t*t);d=min(d,cap(q,u,w,.0190f*(1-.55f*s),.0190f*(1-.55f*t)));u=w;}return d*B.KH*.9f;},[](V,V){return hex(0x180f0a);}});
 // capacete: cúpula de bronze com friso, crista, botão e abas do rosto
 static M W=rotm(V(0,.090f,-.026f),0,-7,0);
 static auto bordaC=[](V u){float a=atan2f(u.x,u.z);float c=cosf(a);return c>0?mix(-.060f,.020f,ss(.0f,.65f,c)):mix(-.060f,-.150f,ss(.0f,.7f,-c));};
 static F capa=[](V p){V q=B.hd(p),u=W.in(q);float l=len(u);if(l>.55f)return (l-.46f)*B.KH;float bd=bordaC(u);V r(.262f,.238f,.270f);float e=ell(u,V(0,0,0),r);if(u.y<0){float a=atan2f(u.x/r.x,u.z/r.z);(void)a;float ro=sqrtf(u.x*u.x/(r.x*r.x)+u.z*u.z/(r.z*r.z));e=(ro-1.f-.16f*(-u.y))*.262f;}
   float d=fabsf(e)-.0085f;d=smax(d,bd-u.y,.004f);d=min(d,sqrtf(e*e+(u.y-bd-.004f)*(u.y-bd-.004f))-.0125f);d=min(d,max(fabsf(e-.006f)-.0075f,fabsf(u.y-bd-.052f)-.0045f));
   if(u.y>.0f){float cr=max(fabsf(u.x)-.011f-.010f*ss(.02f,.0f,e),fabsf(e-.010f)-.016f);d=smin(d,cr,.008f);}
   {float a=atan2f(u.x,u.z);const int n=26;float k=a*n/(2*M_PI);k=(k-floorf(k)-.5f)*2*M_PI/n*.262f;float y=u.y-bd-.029f;d=smin(d,sqrtf(k*k+y*y+(e-.006f)*(e-.006f))-.0105f,.004f);}
   d=smin(d,cap(u,V(0,.232f,0),V(0,.262f,0),.030f,.014f),.012f);d=smin(d,sph(u,V(0,.284f,0),.024f),.008f);
   // abas do rosto
   V s(fabsf(q.x),q.y,q.z);float ca=ell(q,V(0,-.030f,-.004f),V(.240f,.250f,.238f));float y0=ss(.09f,-.14f,q.y);float z0=.020f-.010f*y0,z1=mix(.088f,.120f,sinf(y0*3.0f))-.030f*ss(.7f,1.f,y0);float g=max(max(z0-s.z,s.z-z1),max(-.165f-s.y,s.y-.10f));float ab=smax(fabsf(ca)-.0070f,g,.006f);ab=min(ab,max(fabsf(ca-.004f)-.0085f,fabsf(g+.012f)-.0040f));if(s.x>.08f)d=smin(d,ab,.004f);
   return d*B.KH*.78f;};
 static auto bronze=[](V p,float cavo){float m=.5f+.8f*fbm(p*14.f);V c=mix(hex(0xb0752f),hex(0xe0a653),cl(m));return mix(c,hex(0x6a421c),cavo);};
 poe(6,{"capacete","bronze",V(-.24,1.46,-.25),V(.24,1.92,.27),.0038,capa,[](V p,V n){V q=B.hd(p),u=W.in(q);float bd=bordaC(u);float f=ss(.012f,.0f,fabsf(fabsf(u.y-bd-.029f)-.017f))*(len(V(u.x,0,u.z))>.2f);return bronze(p,.45f*f);}});
 // túnica de baixo: só o que aparece fora da couraça
 static Saia T;T.rx={{.44,.330},{.70,.290},{.94,.236},{1.10,.266},{1.22,.270},{1.32,.206},{1.42,.098}};T.rz={{.44,.286},{.70,.244},{.94,.186},{1.10,.206},{1.22,.194},{1.32,.152},{1.42,.092}};T.y0=.44;T.y1=1.42;
 T.dob=[](float th,float y){float w=th+.24f*sinf(2*th+.9f)+.14f*sinf(3*th+2.4f);float b=ss(.90,.50,y);return b*(.024f*prega(w,10,.7f+y*1.2f)+.011f*prega(w,17,1.6f-y*2.f));};
 static auto mang=[](V p,float r,float f0,float f1){float d=1e9;for(int l=-1;l<=1;l+=2){V q=esp(p,l);if(q.x<.05f||q.y<.85f)continue;d=min(d,mangaV(q,JS+V(-.030,.012,0),mix(JS,JE,f0),mix(JS,JE,f1),.106f+r,.098f+r,.099f+r,.003f,l*1.f,.012f,.06f));}return d;};
 static F tun=[](V p){float d=T.d(p,-.012f);d=smax(d,-max(T.d(p,-.032f),p.y-.70f),.008);d=smax(d,-cap(p,V(0,1.372,.022),V(0,1.62,.06),.080,.104),.010);return smin(d,mang(p,-.012f,.6f,1.04f),.035f);};
 static V VM=hex(0x8a2b24),OC=hex(0xe4cf9e);
 poe(1,{"tunica","pano",V(-.50,.40,-.36),V(.50,1.44,.38),.0056,tun,[](V p,V){V c=VM*(1+.10f*fbm(p*22.f));float y=p.y<.9f?p.y-.44f:9;if(p.y>.9f){V q=esp(p,p.x>0?1:-1);float s=dot(q-JS,nor(JE-JS))/len(JE-JS);if(s>.6f&&cap(q,JS,JE*1.f+(JE-JS)*.3f,0,0)<.118f)y=(1.04f-s)*.27f;}return mix(OC,c,ss(-.002f,.002f,min(fabsf(y-.026f)-.011f,fabsf(y-.050f)-.004f)));}});
 // couraça de escamas, com mangas curtas e barra de couro
 static F cou=[](V p){float d=T.d(p,.012f);{float y=p.y-.60f;(void)y;}d=smax(d,.600f-p.y,.006f);d=smax(d,-max(T.d(p,-.008f),p.y-.72f),.006);d=smax(d,-cap(p,V(0,1.372,.022),V(0,1.62,.06),.086,.112),.010);{float m=mang(p,.0f,.45f,.74f);d=smin(d,m,.030f);}
   // debrum de baixo e da gola
   {float o=T.d(p,.012f);d=min(d,max(fabsf(o-.003f)-.009f,fabsf(p.y-.612f)-.016f));}return d*.95f;};
 static auto deb=[](V p){float f=fabsf(p.y-.612f)-.016f;V q=esp(p,p.x>0?1:-1);float s=dot(q-JS,nor(JE-JS))/len(JE-JS);if(p.y>.95f)f=min(f,(fabsf(s-.70f)-.045f)*.27f);f=min(f,cap(p,V(0,1.372,.022),V(0,1.62,.06),.086,.112)-.016f);return f;};
 poe(2,{"tunicac","bronze",V(-.48,.56,-.36),V(.48,1.50,.38),.0052,cou,[](V p,V){return bronze(p,0);}});
 // debruns de couro, como parte própria para não brilhar
 poe(2,{"tunicad","couro",V(-.48,.56,-.36),V(.48,1.50,.38),.0050,[](V p){return smax(fabsf(cou(p)-.001f)-.0062f,deb(p),.003f);},[](V p,V){return hex(0x5a3420)*(1+.2f*fbm(p*30.f));}});
 // cinto largo com placas e fivela
 poe(3,{"cinto","couro",V(-.31,.84,-.26),V(.31,1.04,.28),.0042,[](V p){float th=T.ang(p);float y=p.y-.940f-.006f*sinf(th);float o=T.d(p,.012f);float d=max(fabsf(o-.012f)-.010f,fabsf(y)-.052f);for(float k:{-.046f,.046f})d=min(d,sqrtf((o-.020f)*(o-.020f)+(y-k)*(y-k))-.0085f);const int n=14;float k=th*n/(2*M_PI);k=(k-floorf(k)-.5f)*2*M_PI/n*.25f;d=min(d,max(fabsf(o-.024f)-.008f,box(V(k,y,0),V(.034f,.027f,.1f),.010f)));return d*.8f;},[](V p,V){float th=T.ang(p);float y=p.y-.940f-.006f*sinf(th);const int n=14;float k=th*n/(2*M_PI);k=(k-floorf(k)-.5f)*2*M_PI/n*.25f;return box(V(k,y,0),V(.036f,.029f,.1f),.010f)<0?hex(0xd29a4a):hex(0x4a2a18);}});
 // talabarte e espada na bainha, do lado esquerdo
 static Chain ta=curva({V(-.120,1.405,-.02),V(-.105,1.345,.140),V(-.020,1.220,.228),V(.110,1.060,.226),V(.225,.955,.150),V(.285,.905,.040)},.012,.012,.012,28),tb=curva({V(-.120,1.405,-.02),V(-.105,1.330,-.150),V(.010,1.180,-.218),V(.140,1.030,-.200),V(.245,.945,-.110),V(.285,.905,.000)},.012,.012,.012,28);
 poe(3,{"alcaespada","couro",V(-.22,.84,-.30),V(.38,1.46,.32),.0046,[](V p){float o=T.d(p,.012f);float a=min(ta.d(p),tb.d(p))+.012f;return max(fabsf(o-.012f)-.0085f,a-.030f)*.85f;},[](V p,V){float a=min(ta.d(p),tb.d(p))+.012f;return a>.024f?hex(0x4a2917):hex(0x6d3f22);}});
 static M ES=frame(V(.322f,.905f,.030f),V(.09f,-1,-.34f),V(1,.10f,.0f));
 static F espada=[](V p){V q=ES.in(p);float d=box(q-V(0,.300f,0),V(.036f*(1),.300f,.013f),.012f);d=smin(d,box(q-V(0,.022f,0),V(.043f,.026f,.019f),.008f),.004f);d=min(d,box(q-V(0,.585f,0),V(.041f,.030f,.018f),.010f));d=min(d,box(q-V(0,-.018f,0),V(.066f,.013f,.017f),.008f));d=min(d,cap(q,V(0,-.03f,0),V(0,-.130f,0),.0165f,.0150f)-.0015f*sinf(q.y*420));d=min(d,ell(q,V(0,-.150f,0),V(.033f,.024f,.020f)));for(float y:{.16f,.32f,.46f})d=min(d,box(q-V(0,y,0),V(.039f,.008f,.016f),.005f));return d*.9f;};
 poe(3,{"cintoespada","couro",V(.22,.24,-.26),V(.46,1.10,.14),.0042,espada,[](V p,V){V q=ES.in(p);if(q.y<-.028f&&q.y>-.130f)return hex(0x4a2b18);if(q.y<.050f||q.y>.555f)return hex(0xcf9545);for(float y:{.16f,.32f,.46f})if(fabsf(q.y-y)<.010f)return hex(0xcf9545);return hex(0x6a3a22)*(1+.2f*fbm(p*30.f));}});
 // dardo de bronze às costas, preso por correias
 static M DA=frame(V(.235f,1.545f,-.262f),V(.50f,1,.02f),V(0,0,1));
 static F dardo=[](V p){V q=DA.in(p);float d=cap(q,V(0,-1.02f,0),V(0,.10f,0),.0130f,.0150f);float t=cl((q.y-.10f)/.26f);float w=.046f*sinf(M_PI*powf(t,.62f))+.001f;float fo=max(max(fabsf(q.x)-w,fabsf(q.z)-.011f*(1-.6f*fabsf(q.x)/max(w,.004f))),max(.10f-q.y,q.y-.36f));d=min(d,fo*.6f);d=smin(d,cap(q,V(0,.02f,0),V(0,.13f,0),.0205f,.0150f),.006f);d=min(d,cap(q,V(0,-1.04f,0),V(0,-.94f,0),.020f,.017f));return d;};
 poe(3,{"alcadardo","couro",V(-.42,.52,-.32),V(.46,1.94,-.20),.0040,dardo,[](V p,V){V q=DA.in(p);return q.y>.015f||q.y<-.93f?hex(0xd29a4a):hex(0x6b4526)*(1+.25f*nz(V(q.x*60,q.y*9,q.z*60)));}});
 // caneleiras
 for(int l=-1;l<=1;l+=2)poe(1,{l<0?"grevaD":"grevaE","bronze",l<0?V(-.25,.08,-.12):V(-.02,.08,-.12),l<0?V(.02,.58,.18):V(.25,.58,.18),.0040,[l](V p){V q=esp(p,l);float a=B.perna(p,l);V c=mix(JJ,JT,cl((JJ.y-q.y)/(JJ.y-JT.y)));float an=atan2f(q.x-c.x,q.z-c.z);float y=q.y;float top=.500f+.035f*ss(.9f,.0f,fabsf(an)),bas=.135f-.020f*ss(.8f,.0f,fabsf(an));float cx=.006f*ss(1.1f,.0f,fabsf(an));float d=fabsf(a-.010f-cx)-.0055f;float g=max(max(bas-y,y-top),(fabsf(an)-2.35f)*.05f);d=smax(d,g,.004f);d=min(d,sqrtf(powf(a-.012f-cx,2)+g*g)-.0080f);
   if(fabsf(an)<1.6f){float e=min(fabsf(y-(.440f-.10f*fabsf(an)))-.0045f,fabsf(y-(.200f+.07f*fabsf(an)))-.0045f);d=smin(d,max(fabsf(a-.017f-cx)-.0055f,max(e,g)),.003f);}return d*.85f;},[](V p,V){return bronze(p,0);}});
 // correias das caneleiras, braceletes e sandálias
 for(int l=-1;l<=1;l+=2)poe(0,{l<0?"bracolD":"bracolE","bronze",l<0?V(-.62,.74,-.12):V(.30,.74,-.12),l<0?V(-.30,1.10,.16):V(.62,1.10,.16),.0040,[l](V p){V q=esp(p,l);float a=B.braco(p,l);float s=dot(q-JE,nor(JW-JE))/len(JW-JE);float L=len(JW-JE);float d=smax(fabsf(a-.007f)-.0055f,(fabsf(s-.60f)-.25f)*L,.004f);for(float k:{.36f,.84f})d=min(d,sqrtf(powf(a-.010f,2)+powf((s-k)*L,2))-.0085f);d=min(d,max(fabsf(a-.012f)-.005f,fabsf((s-.60f)*L)-.006f));return d*.85f;},[](V p,V){return bronze(p,0);}});
 for(int l=-1;l<=1;l+=2)poe(0,{l<0?"sandD":"sandE","couro",l<0?V(-.24,-.02,-.12):V(.02,-.02,-.12),l<0?V(-.02,.16,.22):V(.24,.16,.22),.0044,[l](V p){V t=(l>0?B.pE:B.pD).in(p);float a=peA(t,l>0?-1.f:1.f)-.0045f;float t1=fabsf(t.z-.088+.25*t.y)-.011,t2=fabsf(t.y-.082)-.010,t3=fabsf(t.z-.046+.55*(t.y-.03))-.010;return min(sola(t),max(a,min(t1,min(t2,t3))));},[](V p,V){return hex(0x4e2d1a)*(1+.2f*fbm(p*30.f));}});
 meta="{"+B.olhos("#3d2a1a")+"}";return P;}
