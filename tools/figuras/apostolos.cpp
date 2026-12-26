// Pedro e João, na manhã da ressurreição e na porta Formosa (26/12/2026): a roupa é a mesma forma da figura de Jesus, com outras cores. Maria Madalena é a mulher do povo com mais detalhe
#include "corpo.h"
vector<Parte> povom(string&);
vector<Parte> pedro(string&meta){vector<Parte>P;auto poe=[&](int cam,Parte q){camadaDe[q.nome]=cam;P.push_back(q);};
 static Corpo B;B.f=1.04f;B.KH=.700f;B.H=rotm(V(0,1.624f,.034f),0,0,0);Rosto&R=B.R;R.velho=.42f;R.pele=hex(0xb47a52);R.labio=hex(0x9b5c4b);R.iris=hex(0x46301e);R.palp=.24;R.sorri=.9;R.maxi=1.06;
 B.mD=B.mE=Mao{.24,.32,.22,.20,.05,1.02};
 poePele(B,poe,.0048f,false);
 for(auto&q:P)if(q.nome=="bracoD"||q.nome=="bracoE"){int l=q.nome=="bracoD"?-1:1;F g=q.f;q.f=[g,l](V p){V a=esp(p,l);float L=len(JW-JE),s=dot(a-JE,nor(JW-JE))/L;return smax(g(p),(.35f-s)*L,.004f);};}
 for(auto&q:P)if(q.nome=="pernaD"||q.nome=="pernaE"){F g=q.f;q.f=[g](V p){return smax(g(p),p.y-.215f,.004f);};}
 // cabelo e barba curta, já grisalhos, como no personagem favorito
 static auto lin=[](float a){float c=cosf(a);return c>0?mix(-.04f,.150f,ss(.15f,.8f,c)):mix(-.04f,-.190f,ss(0,.6f,-c));};
 static Mechas mc=cabeloCurto(230,.0215f,.62f,1,lin);
 static F cabelo=[](V p){V q=B.hd(p);float l=len(q);if(l>.42f)return (l-.34f)*B.KH;float d=ell(q,V(0,.045,-.028),V(.228,.236,.238));d=smax(d,lin(atan2f(q.x,q.z+.026f))+.004f-q.y,.02);return mc.d(q,d)*B.KH;};
 static Mechas bb;if(bb.c.empty()){bb.k=.0075;for(int c=0;c<3;c++){int N=c==2?11:19;for(int i=0;i<=N;i++){float u=2.f*i/N-1+(c==1?1.f/N:0);if(fabsf(u)>1)continue;float a=u*(c==2?52:84)*M_PI/180,au=fabsf(u);V r0(.198f*sinf(a),-.176f+.195f*powf(au,2.1f)+(c==1?.026f:0),.010f+.158f*cosf(a)-.02f*au);if(c==2)r0=V(.090f*sinf(a)*1.2f,-.162f+.012f*au,.198f-.05f*au*au);
    float lg=-.262f+.080f*powf(au,2.f)+.020f*hsh(i*3.7f+c*5);V t(.140f*u,lg,.150f-.075f*au+.016f*(c==2));V m=mix(r0,t,.5)+V(.020f*u,0,.026f);bb.c.push_back(curva({r0,m,t},.0185f,.0205f,.0060f,12,.006f,8.f,i*2.1f+c));}}
   for(int s=-1;s<=1;s+=2)for(int i=0;i<4;i++){float o=i/3.f;bb.c.push_back(curva({V(s*(.006f+.004f*i),-.081f-.006f*i,.226f-.003f*i),V(s*(.045f+.008f*o),-.097f-.010f*o,.212f),V(s*(.082f+.012f*o),-.140f-.010f*o,.188f)},.0092f,.0112f,.004f,12,.003f,8,i));}
   for(int s=-1;s<=1;s+=2)for(int i=0;i<4;i++){float y=.06f-.035f*i;bb.c.push_back(curva({V(s*.211f,y,.052f-.004f*i),V(s*.213f,y-.05f,.062f),V(s*.203f,y-.10f,.070f)},.013f,.016f,.008f,8,.003f,6,i));}}
 static F barba=[](V p){V q=B.hd(p);float l=len(q-V(0,-.18f,.10f));if(l>.34f)return (l-.26f)*B.KH;float d=ell(q,V(0,-.205,.112),V(.130,.060,.078));d=smax(d,q.y+.175f,.03);return bb.d(q,d)*B.KH;};
 static auto gris=[](V p,V n){V q=B.hd(p);float t=nz(q*46.f)*.5f+.5f;return mix(hex(0x4a443f),hex(0xc2b8aa),cl(.10f+.55f*t+.25f*n.y));};
 poe(0,{"cabelo","cabelo",V(-.24,1.42,-.24),V(.24,1.95,.30),.0044,cabelo,gris});poe(0,{"barba","cabelo",V(-.22,1.36,-.02),V(.22,1.74,.32),.0038,barba,gris});
 poe(0,{"sobr","cabelo",V(-.24,1.4,-.1),V(.24,1.9,.34),.0024,[](V p){return sobr(B.hd(p),B.R,.0145,.004,.010)*B.KH;},[](V,V){return hex(0x4a4038);}});
 // túnica comprida, de mangas longas
 static Saia T;T.rx={{.13,.262},{.40,.246},{.70,.222},{.94,.188},{1.12,.206},{1.26,.200},{1.34,.156},{1.42,.092}};T.rz={{.13,.232},{.40,.214},{.70,.188},{.94,.152},{1.12,.162},{1.26,.148},{1.34,.121},{1.42,.088}};T.y0=.13;T.y1=1.412;
 T.dob=[](float th,float y){float w=th+.24f*sinf(2*th+.7f)+.12f*sinf(3*th+2.f);float b=ss(.98,.4,y);return b*(.022f*prega(w,9,1.1f+y*1.0f)+.009f*prega(w,15,2.f-y*2.f))+.007f*ss(.98,1.12,y)*ss(1.34,1.2,y)*prega(w,8,.5f+y*4);};
 static F tun=[](V p){float d=T.d(p);d=smax(d,-cap(p,V(0,1.375,.020),V(0,1.60,.05),.078,.098),.010);for(int l=-1;l<=1;l+=2){V q=esp(p,l);if(q.x<.05f||q.y<.75f)continue;d=smin(d,mangaV(q,JS+V(-.022,.010,0),JE+V(0,-.004f,0),mix(JE,JW,.86f),.088f,.076f,.084f,.005f,l*1.f,.012f,.05f),.042f);}return d;};
 poe(1,{"tunica","pano",V(-.54,.10,-.30),V(.54,1.47,.32),.0056,tun,[](V p,V){return hex(0xe6d9bf)*(1+.08f*fbm(p*22.f));}});
 // manto: passa pelo ombro esquerdo e envolve o corpo, deixando livre o braço direito
 static const V NM=nor(V(-.86f,.52f,.0f));
 static auto plano=[](V p){float curva_=.040f*sinf((p.y-1.0f)*7.f);return dot(p-V(-.070f,1.215f,0),NM)-.050f*ss(.05f,-.10f,p.z)+curva_*.3f;};
 static F man=[](V p){float w=plano(p);float pr=.010f*sinf(w*62.f+.9f*sinf(p.y*9.f))*ss(-.002f,-.05f,w)*ss(-.62f,-.20f,w);float d=fabsf(T.d(p,.029f)-pr)-.0105f;d=smax(d,w,.006f);d=smax(d,.335f+.10f*p.x-p.y,.006f);d=smax(d,p.y-1.44f,.01f);
   {V q=p;if(q.x>.05f&&q.y>.72f){float m=mangaV(q,JS+V(-.045,.022,0),mix(JS,JE,.55f),mix(JS,JE,1.12f),.112f,.106f,.120f,.004f,1.3f,.013f,.05f);d=smin(d,m,.040f);}}
   d=smax(d,-cap(p,V(0,1.375,.020),V(0,1.60,.05),.092,.110),.010);d=min(d,max(sqrtf(powf(w+.004f,2)+powf(T.d(p,.029f),2))-.0125f,max(.36f-p.y,p.x-.10f)));return d*.85f;};
 poe(2,{"tunicam","pano",V(-.42,.26,-.36),V(.50,1.52,.38),.0060,man,[](V p,V){float w=plano(p);float f=fabsf(w+.034f)-.007f;V c=hex(0xb8642f)*(1+.10f*fbm(p*18.f));if(p.x>.18f&&p.y>.8f)return c;return mix(hex(0xd9c79c),c,ss(-.002f,.002f,f));}});
 for(int l=-1;l<=1;l+=2)poe(0,{l<0?"sandD":"sandE","couro",l<0?V(-.24,-.02,-.12):V(.02,-.02,-.12),l<0?V(-.02,.16,.22):V(.24,.16,.22),.0044,[l](V p){V t=(l>0?B.pE:B.pD).in(p);float a=peA(t,l>0?-1.f:1.f)-.0045f;float t1=fabsf(t.z-.088+.25*t.y)-.009,t2=fabsf(t.y-.082)-.008,t3=fabsf(t.z-.046+.55*(t.y-.03))-.008;return min(sola(t),max(a,min(t1,min(t2,t3))));},[](V p,V){return hex(0x5f3a22)*(1+.2f*fbm(p*30.f));}});
 meta="{"+B.olhos("#46301e")+"}";return P;}
vector<Parte> joao(string&meta){vector<Parte>P;auto poe=[&](int cam,Parte q){camadaDe[q.nome]=cam;P.push_back(q);};
 static Corpo B;B.f=.98f;B.KH=.700f;B.H=rotm(V(0,1.624f,.034f),0,0,0);Rosto&R=B.R;R.jovem=.65;R.fem=.06;R.pele=hex(0xc08a62);R.labio=hex(0xa8604f);R.iris=hex(0x4a3020);R.palp=.22;R.sorri=1.0;R.maxi=.98;
 B.mD=B.mE=Mao{.24,.32,.22,.20,.05,1.0};
 poePele(B,poe,.0048f,false);
 for(auto&q:P)if(q.nome=="bracoD"||q.nome=="bracoE"){int l=q.nome=="bracoD"?-1:1;F g=q.f;q.f=[g,l](V p){V a=esp(p,l);float L=len(JW-JE),s=dot(a-JE,nor(JW-JE))/L;return smax(g(p),(.35f-s)*L,.004f);};}
 for(auto&q:P)if(q.nome=="pernaD"||q.nome=="pernaE"){F g=q.f;q.f=[g](V p){return smax(g(p),p.y-.215f,.004f);};}
 static auto lin=[](float a){float c=cosf(a);return c>0?mix(-.02f,.138f,ss(.1f,.75f,c))+.012f*sinf(a*9):mix(-.02f,-.150f,ss(0,.6f,-c));};
 static Mechas mc=cabeloCurto(250,.0255f,.74f,8,lin);
 static F cabelo=[](V p){V q=B.hd(p);float l=len(q);if(l>.44f)return (l-.36f)*B.KH;float d=ell(q,V(0,.045,-.028),V(.230,.240,.240));d=smax(d,lin(atan2f(q.x,q.z+.026f))+.006f-q.y,.02);return mc.d(q,d)*B.KH;};
 poe(0,{"cabelo","cabelo",V(-.25,1.44,-.25),V(.25,1.97,.31),.0044,cabelo,[](V p,V n){V q=B.hd(p);float t=nz(q*46.f)*.5f+.5f;return mix(hex(0x1c120c),hex(0x553824),cl(.10f+.5f*t+.3f*n.y));}});
 poe(0,{"sobr","cabelo",V(-.24,1.4,-.1),V(.24,1.9,.34),.0024,[](V p){return sobr(B.hd(p),B.R,.0120,.006,.012)*B.KH;},[](V,V){return hex(0x22160f);}});
 // túnica comprida, de mangas longas
 static Saia T;T.rx={{.13,.262},{.40,.246},{.70,.222},{.94,.188},{1.12,.206},{1.26,.200},{1.34,.156},{1.42,.092}};T.rz={{.13,.232},{.40,.214},{.70,.188},{.94,.152},{1.12,.162},{1.26,.148},{1.34,.121},{1.42,.088}};T.y0=.13;T.y1=1.412;
 T.dob=[](float th,float y){float w=th+.24f*sinf(2*th+.7f)+.12f*sinf(3*th+2.f);float b=ss(.98,.4,y);return b*(.022f*prega(w,9,1.1f+y*1.0f)+.009f*prega(w,15,2.f-y*2.f))+.007f*ss(.98,1.12,y)*ss(1.34,1.2,y)*prega(w,8,.5f+y*4);};
 static F tun=[](V p){float d=T.d(p);d=smax(d,-cap(p,V(0,1.375,.020),V(0,1.60,.05),.078,.098),.010);for(int l=-1;l<=1;l+=2){V q=esp(p,l);if(q.x<.05f||q.y<.75f)continue;d=smin(d,mangaV(q,JS+V(-.022,.010,0),JE+V(0,-.004f,0),mix(JE,JW,.86f),.088f,.076f,.084f,.005f,l*1.f,.012f,.05f),.042f);}return d;};
 poe(1,{"tunica","pano",V(-.54,.10,-.30),V(.54,1.47,.32),.0056,tun,[](V p,V){return hex(0xf0e6cf)*(1+.08f*fbm(p*22.f));}});
 // manto: passa pelo ombro esquerdo e envolve o corpo, deixando livre o braço direito
 static const V NM=nor(V(-.86f,.52f,.0f));
 static auto plano=[](V p){float curva_=.040f*sinf((p.y-1.0f)*7.f);return dot(p-V(-.070f,1.215f,0),NM)-.050f*ss(.05f,-.10f,p.z)+curva_*.3f;};
 static F man=[](V p){float w=plano(p);float pr=.010f*sinf(w*62.f+.9f*sinf(p.y*9.f))*ss(-.002f,-.05f,w)*ss(-.62f,-.20f,w);float d=fabsf(T.d(p,.029f)-pr)-.0105f;d=smax(d,w,.006f);d=smax(d,.335f+.10f*p.x-p.y,.006f);d=smax(d,p.y-1.44f,.01f);
   {V q=p;if(q.x>.05f&&q.y>.72f){float m=mangaV(q,JS+V(-.045,.022,0),mix(JS,JE,.55f),mix(JS,JE,1.12f),.112f,.106f,.120f,.004f,1.3f,.013f,.05f);d=smin(d,m,.040f);}}
   d=smax(d,-cap(p,V(0,1.375,.020),V(0,1.60,.05),.092,.110),.010);d=min(d,max(sqrtf(powf(w+.004f,2)+powf(T.d(p,.029f),2))-.0125f,max(.36f-p.y,p.x-.10f)));return d*.85f;};
 poe(2,{"tunicam","pano",V(-.42,.26,-.36),V(.50,1.52,.38),.0060,man,[](V p,V){float w=plano(p);float f=fabsf(w+.034f)-.007f;V c=hex(0x5f7f4e)*(1+.10f*fbm(p*18.f));if(p.x>.18f&&p.y>.8f)return c;return mix(hex(0xe6d8ae),c,ss(-.002f,.002f,f));}});
 for(int l=-1;l<=1;l+=2)poe(0,{l<0?"sandD":"sandE","couro",l<0?V(-.24,-.02,-.12):V(.02,-.02,-.12),l<0?V(-.02,.16,.22):V(.24,.16,.22),.0044,[l](V p){V t=(l>0?B.pE:B.pD).in(p);float a=peA(t,l>0?-1.f:1.f)-.0045f;float t1=fabsf(t.z-.088+.25*t.y)-.009,t2=fabsf(t.y-.082)-.008,t3=fabsf(t.z-.046+.55*(t.y-.03))-.008;return min(sola(t),max(a,min(t1,min(t2,t3))));},[](V p,V){return hex(0x5f3a22)*(1+.2f*fbm(p*30.f));}});
 meta="{"+B.olhos("#46301e")+"}";return P;}
vector<Parte> madalena(string&m){auto P=povom(m);for(auto&q:P)q.h*=q.nome=="cabeca"||q.nome=="sobr"?.80f:.70f;return P;}
