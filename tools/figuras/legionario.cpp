// soldado romano do século I, para a armadura de Deus (Efésios 6:14-17). Cada peça é uma parte separada, para a página vestir uma de cada vez:
// cinto e cintoavental, alcalenco, sandD/E, capacete e penacho, cintobainha. Couraça de lâminas, talabarte, escudo e espada são feitos pela página (formas exatas, sem relevo esculpido)
#include "corpo.h"
vector<Parte> legionario(string&meta){vector<Parte>P;auto poe=[&](int cam,Parte q){camadaDe[q.nome]=cam;P.push_back(q);};
 static Corpo B;B.f=1.12f;B.KH=.695f;B.H=rotm(V(0,1.622f,.034f),0,0,0);Rosto&R=B.R;R.jovem=.10;R.velho=.12;R.pele=hex(0xc08a62);R.labio=hex(0xa8614f);R.iris=hex(0x4a3a24);R.palp=.24;R.sorri=.55;R.maxi=1.07;
 B.mD=Mao{1.05,1.25,.85,.80,.03,1.02};B.mE=Mao{1.05,1.25,.85,.80,.03,1.02};
 poePele(B,poe,.0048f,false);
 // o ombro some debaixo da manga
 for(auto&q:P)if(q.nome=="bracoD"||q.nome=="bracoE"){int l=q.nome=="bracoD"?-1:1;F g=q.f;q.f=[g,l](V p){V a=esp(p,l);float L=len(JE-JS),s=dot(a-JS,nor(JE-JS))/L;return smax(g(p),(.55f-s)*L,.004f);};}
 // cabelo curto, com a franja romana
 static auto lin=[](float a){float c=cosf(a);return c>0?mix(-.01f,.142f,ss(.12f,.75f,c)):mix(-.01f,-.185f,ss(0,.6f,-c));};
 static Mechas mc=cabeloCurto(240,.0205f,.50f,3,lin);
 static F cabelo=[](V p){V q=B.hd(p);float l=len(q);if(l>.42f)return (l-.34f)*B.KH;float d=ell(q,V(0,.045,-.028),V(.226,.234,.236));d=smax(d,lin(atan2f(q.x,q.z+.026f))+.004f-q.y,.02);return mc.d(q,d)*B.KH;};
 poe(0,{"cabelo","cabelo",V(-.24,1.42,-.24),V(.24,1.92,.28),.0044,cabelo,[](V p,V n){V q=B.hd(p);float t=nz(q*46.f)*.5f+.5f;return mix(hex(0x24170f),hex(0x5e4129),cl(.10f+.55f*t+.25f*n.y));}});
 poe(0,{"sobr","cabelo",V(-.24,1.4,-.1),V(.24,1.9,.34),.0024,[](V p){return sobr(B.hd(p),B.R,.0145,.002,.008)*B.KH;},[](V,V){return hex(0x25180f);}});
 // túnica curta
 static Saia T,L;T.rx={{.50,.292},{.72,.252},{.94,.198},{1.10,.220},{1.24,.216},{1.33,.164},{1.42,.092}};T.rz={{.50,.256},{.72,.214},{.94,.158},{1.10,.172},{1.24,.158},{1.33,.127},{1.42,.088}};T.y0=.50;T.y1=1.412;L=T;L.dob=[](float,float){return 0.f;};
 T.dob=[](float th,float y){float w=th+.25f*sinf(2*th+.8f)+.13f*sinf(3*th+2.2f);float b=ss(.90,.52,y);return b*(.026f*prega(w,10,.9f+y*1.2f)+.011f*prega(w,17,1.7f-y*2.f));};
 static F tun=[](V p){float d=T.d(p,-.004f);d=smax(d,-max(T.d(p,-.024f),p.y-.66f),.009);d=smax(d,-cap(p,V(0,1.375,.020),V(0,1.60,.05),.078,.098),.010);for(int l=-1;l<=1;l+=2){V q=esp(p,l);if(q.x<.05f||q.y<.85f)continue;d=smin(d,mangaV(q,JS+V(-.022,.010,0),mix(JS,JE,.5f),mix(JS,JE,.96f),.088f,.080f,.088f,.005f,l*1.f),.042f);}return d;};
 static V VM=hex(0xa8352b),BO=hex(0x7a221c);
 poe(1,{"tunica","pano",V(-.44,.46,-.34),V(.44,1.47,.36),.0052,tun,[](V p,V){float f=fabsf(p.y-.534f)-.011f;if(p.y>.9f){V q=esp(p,p.x>0?1:-1);float s=dot(q-JS,nor(JE-JS))/len(JE-JS);if(q.x>.2f)f=min(f,(fabsf(s-.89f)-.030f)*.27f);else f=1;}V c=VM*(1+.10f*fbm(p*22.f));return mix(BO,c,ss(-.0025f,.0025f,f));}});
 // cinturão: couro, placas e fivela; tiras com botões na frente
 static auto placa=[](V p){float th=L.ang(p);float y=p.y-.915f;const int n=13;float k=th*n/(2*M_PI);k=(k-floorf(k)-.5f)*2*M_PI/n*.215f;return box(V(k,y,0),V(.030f,.0225f,.1f),.004f);};
 poe(2,{"cinto","metal",V(-.27,.85,-.24),V(.27,.98,.27),.0034,[](V p){float o=L.d(p,.016f);float y=p.y-.915f;float d=max(fabsf(o-.006f)-.0095f,fabsf(y)-.030f);d=smax(d,max(fabsf(o-.006f),fabsf(y))-.030f,.003f);float a=placa(p);d=min(d,max(fabsf(o-.0165f)-.0052f,a));
   {float th=L.ang(p);const int n=13;float k=th*n/(2*M_PI);k=(k-floorf(k)-.5f)*2*M_PI/n*.215f;float r=sqrtf(k*k+y*y);d=smin(d,sqrtf(powf(r-.0125f,2)+powf(o-.0215f,2))-.0030f,.002f);d=smin(d,sqrtf(r*r+powf(o-.020f,2))-.0062f,.002f);}
   if(p.z>0){V c(p.x,y,o);float b=max(fabsf(sqrtf(c.x*c.x+c.y*c.y*.72f)-.034f)-.0066f,fabsf(o-.026f)-.0062f);d=min(d,b);d=min(d,box(V(p.x-.012f,y,o-.028f),V(.026f,.0045f,.0042f),.003f));}return d*.82f;},[](V p,V){float o=L.d(p,.016f),y=p.y-.915f;bool br=placa(p)<.0012f&&o>.0125f;if(p.z>0&&fabsf(sqrtf(p.x*p.x+y*y*.72f)-.034f)<.0085f&&o>.019f)br=1;if(p.z>0&&fabsf(p.x-.012f)<.028f&&fabsf(y)<.0055f&&o>.0235f)br=1;return br?hex(0xd9ab55):hex(0x4a2a19)*(1+.2f*fbm(p*30.f));}});
 static auto tira=[](V p,int&qual){float m=1e9;for(int i=0;i<5;i++){float x=(i-2)*.030f*(1+.35f*(.90f-p.y));float d=fabsf(p.x-x)-.0095f;if(d<m){m=d;qual=i;}}return m;};
 poe(2,{"cintoavental","metal",V(-.13,.60,.06),V(.13,.92,.32),.0030,[](V p){int q;float x=tira(p,q);float fim=.655f-.012f*(2-abs(q-2));float o=L.d(p,.024f);float d=max(max(fabsf(o)-.0042f,x),max(fim-p.y,p.y-.905f));if(p.z<0)return 1.f;float xc=(q-2)*.030f*(1+.35f*(.90f-p.y));float k=(p.y-fim)/.026f;float yy=(k-floorf(k)-.5f)*.026f;if(p.y<.885f&&p.y>fim+.006f)d=smin(d,sqrtf((p.x-xc)*(p.x-xc)+yy*yy+powf(o-.0045f,2)*1.6f)-.0066f,.002f);float e=ell(V(p.x-xc,p.y-fim+.012f,o),V(0,0,0),V(.0105f,.0165f,.0060f));return min(d,e)*.85f;},[](V p,V){int q;tira(p,q);float fim=.655f-.012f*(2-abs(q-2));float o=L.d(p,.024f);return o>.0052f||p.y<fim+.001f?hex(0xd9ab55):hex(0x4a2a19);}});
 // lenço no pescoço
 poe(3,{"alcalenco","pano",V(-.18,1.28,-.16),V(.18,1.50,.24),.0040,[](V p){V c=p-V(0,1.415f,.012f);float an=atan2f(c.x,c.z);float r=sqrtf(c.x*c.x+c.z*c.z*1.02f)-.104f;float y=c.y+.024f*cosf(an)-.016f;float d=sqrtf(r*r+y*y*.55f)-.027f-.0045f*sinf(an*7+y*90);return d*.8f;},[](V p,V){return hex(0xefe3c8)*(1+.07f*fbm(p*40.f));}});
 // cáligas: sola (os cravos são postos pela página), tiras de couro e amarração
 for(int l=-1;l<=1;l+=2)poe(1,{l<0?"sandD":"sandE","couro",l<0?V(-.24,-.025,-.12):V(.02,-.025,-.12),l<0?V(-.02,.21,.23):V(.24,.21,.23),.0034,[l](V p){V t=(l>0?B.pE:B.pD).in(p);float a=B.perna(p,l)-.0050f;V u=t;float so=sola(t);float s=1e9;
   if(u.y<.085f&&u.z>-.02f){for(float z0:{.128f,.104f,.080f,.057f})s=min(s,fabsf(u.z-z0+.42f*u.y)-.0068f);s=min(s,max(fabsf(u.x)-.0085f,.030f-u.z));}
   if(u.z<.035f)s=min(s,max(fabsf(u.y-.036f)-.013f,-.2f));for(float y0:{.086f,.112f,.138f})s=min(s,fabsf(u.y-y0-.16f*u.z)-.0072f);s=min(s,max(max(fabsf(u.x)-.0075f,.075f-u.y),max(u.y-.165f,-u.z)));s=min(s,max(max(fabsf(u.z+.045f)-.013f,u.y-.150f),.0f-u.y));
   float d=smax(a,s,.003f);d=smax(d,u.y-.168f,.003f);d=min(d,sqrtf(powf(a+.0005f,2)+powf(u.y-.166f-.10f*u.z,2))-.0072f);
   // nó da amarração
   d=smin(d,sph(u,V(0,.160f,.060f),.0135f),.004f);return min(so,d)*.9f;},[l](V p,V){V t=(l>0?B.pE:B.pD).in(p);return (t.y<.012f?hex(0x3d2415):hex(0x7a4728))*(1+.2f*fbm(p*30.f));}});
 // capacete: cúpula de aço, viseira, protetor de nuca e abas do rosto com friso de latão
 static M W=rotm(V(0,.088f,-.024f),0,-4,0);static const V RC(.253f,.232f,.263f);
 static auto borda=[](V u){float a=atan2f(u.x,u.z),c=cosf(a);return c>0?mix(-.055f,.018f,ss(.10f,.62f,c)):mix(-.055f,-.168f,ss(.05f,.70f,-c));};
 static auto raio=[](V u){float e=ell(u,V(0,0,0),RC);if(u.y<0){float ro=sqrtf(u.x*u.x/(RC.x*RC.x)+u.z*u.z/(RC.z*RC.z));e=(ro-1.f-.06f*(-u.y))*.255f;}return e;};
 static F capa=[](V p){V q=B.hd(p),u=W.in(q);float l=len(u);if(l>.60f)return (l-.50f)*B.KH;float bd=borda(u),e=raio(u),a=atan2f(u.x,u.z),ro=sqrtf(u.x*u.x+u.z*u.z);float d=fabsf(e)-.0075f;d=smax(d,bd-u.y,.004f);d=min(d,sqrtf(e*e+powf(u.y-bd-.003f,2))-.0098f);
   // friso
   d=smin(d,max(fabsf(e-.007f)-.0050f,fabsf(u.y-.026f+.012f*ss(.6f,1.6f,fabsf(a)))-.0060f)+(fabsf(a)>1.9f?.05f:0),.003f);
   // viseira
   {float y=u.y-.050f+.10f*(ro-.26f);float z=(fabsf(a)-1.20f)*.26f;float R1=.300f-.014f*a*a;d=min(d,max(max(fabsf(y)-.0062f,ro-R1),max(.246f-ro,z)));d=min(d,max(sqrtf(powf(ro-R1,2)+y*y)-.0088f,z));}
   // protetor de nuca
   {float b=fabsf(fabsf(a)-(float)M_PI);float w=cl(1-b/1.12f);float R1=.262f+.098f*powf(w,.55f);float y=u.y+.160f+.26f*(ro-.26f)-.0032f*sinf(ro*180.f);float g=max(ro-R1,.240f-ro);d=min(d,max(fabsf(y)-.0062f,max(g,(b-1.12f)*.26f)));d=min(d,max(sqrtf(powf(ro-R1,2)+y*y)-.0085f,(b-1.12f)*.26f));for(float yy:{-.095f,-.120f})d=smin(d,max(sqrtf(powf(e-.004f,2)+powf(u.y-yy,2))-.0066f,(b-1.0f)*.25f),.004f);}
   // abas do rosto
   {V s(fabsf(q.x),q.y,q.z);float ca=ell(q,V(0,-.030f,-.006f),V(.236f,.250f,.236f));float y0=cl((.052f-q.y)/.245f);float z0=-.006f+.030f*y0,z1=.092f+.034f*sinf(y0*9.0f)*(1-.3f*y0)+.022f*y0-.10f*ss(.80f,1.05f,y0);float g=max(max(z0-s.z,s.z-z1),max(-.196f-s.y,s.y-.062f));float ab=smax(fabsf(ca)-.0062f,g,.006f);ab=min(ab,max(fabsf(ca-.004f)-.0074f,fabsf(g+.010f)-.0042f));ab=smin(ab,sqrtf(powf(s.y+.045f,2)+powf(s.z-.048f,2)+powf((ca-.004f)*1.4f,2))-.017f,.003f);if(s.x>.07f)d=min(d,ab);}
   // botões e base do penacho
   for(float an:{.95f,-.95f}){V c(RC.x*sinf(an)*.97f,.045f,RC.z*cosf(an)*.97f);d=smin(d,sph(u,c,.0155f),.003f);}
   d=smin(d,max(box(V(u.x,0,0),V(.012f,1,1),.004f),max(fabsf(e-.012f)-.013f,.075f-u.y)),.003f);return d*B.KH*.78f;};
 poe(5,{"capacete","metal",V(-.28,1.42,-.30),V(.28,1.90,.30),.0034,capa,[](V p,V n){V q=B.hd(p),u=W.in(q);float bd=borda(u),e=raio(u),a=atan2f(u.x,u.z),ro=sqrtf(u.x*u.x+u.z*u.z);V la=hex(0xd9aa54),ac=mix(hex(0x8a9199),hex(0xcdd2d6),cl(.55f+.9f*fbm(p*9.f)+.2f*n.y));
   if(e>.0060f&&fabsf(u.y-.026f+.012f*ss(.6f,1.6f,fabsf(a)))<.0078f&&fabsf(a)<1.92f)return la;if(ro>.285f&&fabsf(u.y-.048f)<.016f&&fabsf(a)<1.22f)return la;if(fabsf(u.x)<.0135f&&e>.0095f&&u.y>.07f)return la;for(float an:{.95f,-.95f})if(len(u-V(RC.x*sinf(an)*.97f,.045f,RC.z*cosf(an)*.97f))<.0175f)return la;
   {float b=fabsf(fabsf(a)-(float)M_PI),w=cl(1-b/1.12f),R1=.262f+.098f*powf(w,.55f);if(b<1.14f&&u.y<-.12f&&ro>R1-.010f&&ro>.262f)return la;}
   {V s(fabsf(q.x),q.y,q.z);float ca=ell(q,V(0,-.030f,-.006f),V(.236f,.250f,.236f));float y0=cl((.052f-q.y)/.245f);float z0=-.006f+.030f*y0,z1=.092f+.034f*sinf(y0*9.0f)*(1-.3f*y0)+.022f*y0-.10f*ss(.80f,1.05f,y0);float g=max(max(z0-s.z,s.z-z1),max(-.196f-s.y,s.y-.062f));if(s.x>.07f&&u.y<bd+.02f&&fabsf(ca)<.022f&&(g>-.0165f||sqrtf(powf(s.y+.045f,2)+powf(s.z-.048f,2))<.0185f))return la;}return ac;}});
 // penacho vermelho, da frente para trás
 poe(5,{"penacho","pano",V(-.05,1.58,-.36),V(.05,2.02,.26),.0036,[](V p){V u=W.in(B.hd(p));float an=atan2f(u.z,u.y),r=sqrtf(u.y*u.y+u.z*u.z);float R0=mix(.236f,.268f,powf(sinf(an),2.f))+.022f,R1=R0+.092f+.010f*sinf(an*3+.5f);float w=.0185f+.010f*cl((r-R0)/.09f);float fio=.0035f*sinf(an*96.f+r*20.f)+.0022f*sinf(an*173.f);float d=max(max(fabsf(u.x)-w-fio,r-R1-fio*1.4f),max(R0-r,(fabsf(an+.36f)-1.42f)*.28f+fio));return d*B.KH*.7f;},[](V p,V){V u=W.in(B.hd(p));float an=atan2f(u.z,u.y);return mix(hex(0x8f1d1a),hex(0xd23a30),cl(.5f+.45f*sinf(an*96.f+len(u)*20.f)+.4f*fbm(p*30.f)));}});
 // bainha, do lado direito
 static M ES=frame(V(-.300f,.905f,.020f),V(-.05f,-1,-.16f),V(1,.0f,.0f));
 poe(5,{"cintobainha","metal",V(-.42,.32,-.16),V(-.20,.96,.14),.0036,[](V p){V q=ES.in(p);float t=q.y;float w=mix(.0330f,.0300f,cl(t/.45f))*(1-ss(.44f,.560f,t)*.86f);float d=box(V(q.x/max(w,.004f)*.033f,q.y-.280f,q.z),V(.033f,.285f,.0135f),.010f)*.8f;for(float y:{.010f,.130f,.250f})d=min(d,box(V(q.x,q.y-y,q.z),V(.038f,.010f,.0175f),.005f));for(float y:{.130f,.250f})for(int s=-1;s<=1;s+=2)d=min(d,tor(V(q.z,q.x-s*.044f,q.y-y),.0095f,.0030f));d=smin(d,sph(q,V(0,.572f,0),.0135f),.006f);for(int s=-1;s<=1;s+=2)d=min(d,max(fabsf(q.x-s*w)-.0040f,max(fabsf(q.z)-.0150f,max(-q.y,q.y-.545f))));return d*.85f;},[](V p,V){V q=ES.in(p);float t=q.y,w=mix(.0330f,.0300f,cl(t/.45f))*(1-ss(.44f,.560f,t)*.86f);for(float y:{.010f,.130f,.250f})if(fabsf(t-y)<.0115f)return hex(0xd9aa54);if(t>.545f||fabsf(q.x)>w-.0045f)return hex(0xd9aa54);return hex(0x7a2a20)*(1+.2f*fbm(p*30.f));}});
 meta="{"+B.olhos("#4a3a24")+"}";return P;}
