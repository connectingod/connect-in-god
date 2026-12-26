// povo: homem e mulher de Israel, versão simples para multidões (as páginas tingem a roupa, que é clara)
#include "corpo.h"
static vector<Parte> povo(string&meta,bool M_){vector<Parte>P;auto poe=[&](int cam,Parte q){camadaDe[q.nome]=cam;P.push_back(q);};
 static Corpo C[2];Corpo&B=C[M_];const Corpo*b=&B;B.f=M_?.80f:1.f;B.KH=.700f;B.H=rotm(V(0,1.622f,.034f),0,0,0);Rosto&R=B.R;R.fem=M_;R.velho=M_?0:.2f;R.pele=hex(M_?0xc08d66:0xb98058);R.labio=hex(0xa3604f);R.iris=hex(0x46301e);R.palp=.24;R.sorri=.7;
 B.mD=B.mE=Mao{.30,.38,.26,.25,.05,1.0};
 poePele(B,poe,.0060f,false,false);P.erase(remove_if(P.begin(),P.end(),[](const Parte&q){return q.nome=="pisca"||q.nome=="piscac"||q.nome=="cilios";}),P.end());
 poe(0,{"sobr","cabelo",V(-.24,1.4,-.1),V(.24,1.9,.34),.0030,[b](V p){return sobr(b->hd(p),b->R,b->R.fem>.5?.0100f:.0140f,.003,.010)*b->KH;},[](V,V){return hex(0x1b110b);}});
 if(!M_)poe(0,{"barba","cabelo",V(-.21,1.36,-.02),V(.21,1.72,.30),.0055,[b](V p){V q=b->hd(p);float d=ell(q,V(0,-.180f,.070f),V(.196f,.150f,.160f));d=smin(d,ell(q,V(0,-.255f,.130f),V(.090f,.085f,.066f)),.04f);d=smax(d,-ell(q,V(0,-.030f,.190f),V(.150f,.130f,.110f)),.02f);d=smax(d,-(ell(q,V(0,-.128f,.222f),V(.052f,.020f,.040f))),.010f);float a=atan2f(q.x,q.z);d-=.0060f*sinf(a*26+q.y*40);return d*b->KH*.85f;},[b](V p,V n){V q=b->hd(p);return mix(hex(0x1a110b),hex(0x4d3522),cl(.35f+.5f*nz(q*30.f)));}});
 // pano na cabeça
 auto veu=[b,M_](V p){V q=b->hd(p);float l=len(q-V(0,-.1f,-.02f));if(l>.62f)return (l-.54f)*b->KH;float d=ell(q,V(0,.045f,-.028f),V(.246f,.248f,.254f));float a=fabsf(q.x);
   float cai=ell(q,V(0,-.16f,-.10f),M_?V(.262f,.30f,.190f):V(.240f,.26f,.165f));d=smin(d,cai,.08f);d=smax(d,-(q.y+(M_?.44f:.36f)),.02f);
   float ro=ell(q,V(0,M_?-.070f:-.050f,.190f),M_?V(.186f,.205f,.260f):V(.205f,.200f,.250f));d=smax(d,-ro,.012f);d=smax(d,-(ell(q,V(0,-.20f,.05f),V(.17f,.30f,.17f))),.010f);d-=.0050f*sinf(atan2f(q.x,q.z+.03f)*17+q.y*9)*ss(.12f,-.1f,q.y);(void)a;return d*b->KH*.85f;};
 poe(4,{"veu","linho",V(-.22,1.28,-.24),V(.22,1.86,.24),.0058,veu,[](V p,V){return hex(0xf4ecdb)*(1+.08f*fbm(p*20.f));}});
 if(!M_)poe(5,{"testa","pano",V(-.22,1.62,-.22),V(.22,1.80,.24),.0050,[b](V p){V q=b->hd(p);float e=ell(q,V(0,.045f,-.028f),V(.252f,.254f,.260f));float y=q.y-.125f+.03f*cosf(atan2f(q.x,q.z));return max(fabsf(e)-.010f,fabsf(y)-.017f)*b->KH*.85f;},[](V,V){return hex(0x5a3a26);}});
 static Saia T[2];Saia&S=T[M_];float y0=M_?.07f:.13f;S.rx={{y0,M_?.275f:.258f},{.40,.246},{.70,.224},{.94,M_?.172f:.188f},{1.12,M_?.186f:.206f},{1.26,M_?.186f:.200f},{1.34,.150},{1.42,.090}};S.rz={{y0,.236},{.40,.214},{.70,.190},{.94,.148},{1.12,M_?.170f:.162f},{1.26,.146},{1.34,.119},{1.42,.086}};S.y0=y0;S.y1=1.412;
 S.dob=[](float th,float y){float w=th+.24f*sinf(2*th+.7f);return ss(.98,.4,y)*.022f*prega(w,8,1.1f+y*1.0f);};const Saia*s=&S;
 auto tun=[s,M_](V p){float d=s->d(p);/* cheia por dentro: oca, a barra rasga nas versões simples */d=smax(d,-cap(p,V(0,1.375,.020),V(0,1.60,.05),.074,.094),.010);for(int l=-1;l<=1;l+=2){V q=esp(p,l);if(q.x<.05f||q.y<.75f)continue;d=smin(d,mangaV(q,JS+V(-.022,.010,0),JE+V(0,-.004f,0),mix(JE,JW,.80f),.086f,.076f,.086f,.004f,l*1.f,.014f,.05f),.042f);}return d;};
 poe(1,{"tunica","pano",V(-.54,.05,-.30),V(.54,1.47,.32),.0072,tun,[y0](V p,V){V c=hex(0xf2ead8)*(1+.08f*fbm(p*20.f));return p.y<y0+.045f&&p.y>y0+.020f?c*.62f:c;}});
 // manto aberto na frente, preso nos ombros
 poe(2,{"tunicap","pano",V(-.42,.05,-.36),V(.42,1.47,.32),.0075,[s,y0](V p){float a=fabsf(s->ang(p));float d=max(s->d(p,.028f),-s->d(p,-.014f));/* 4 cm de grossura: mais fino, as dobras abrem furos */d=smax(d,y0+.035f-p.y,.008f);d=smax(d,mix(1.05f,.62f,ss(.4f,1.36f,p.y))*.20f-a*.20f,.010f);d=smax(d,-cap(p,V(0,1.372,.022),V(0,1.60,.05),.092,.112),.010);for(int l=-1;l<=1;l+=2)d=smax(d,-cap(esp(p,l),V(.255f,1.16f,.03f),V(.40f,.90f,.06f),.085f,.12f),.012f);return d*.85f;},[y0](V p,V){V c=hex(0xf2ead8)*(1+.09f*fbm(p*18.f));return p.y<y0+.105f&&p.y>y0+.075f?c*.58f:c;}});
 poe(3,{"cinto","pano",V(-.24,.87,-.20),V(.24,1.01,.22),.0062,[s](V p){float o=s->d(p);return max(fabsf(o-.012f)-.012f,fabsf(p.y-.940f)-.032f)*.8f;},[](V p,V){return hex(0x7a4a28);}});
 for(int l=-1;l<=1;l+=2)poe(0,{l<0?"sandD":"sandE","couro",l<0?V(-.24,-.02,-.13):V(.02,-.02,-.13),l<0?V(-.02,.24,.22):V(.24,.24,.22),.0062,[l,b](V p){V t=(l>0?b->pE:b->pD).in(p);t.x*=l>0?-1.f:1.f;float so=box(t-V(0,.008,.055),V(.050,.014,.118),.012f);float c=cap(t,V(0,.044,.002),V(.002,.034,.112),.042f,.034f);c=smin(c,cap(t,V(0,.21,-.004),V(0,.05,0),.036,.040),.03f);return min(so,c);},[l,b](V p,V){V t=(l>0?b->pE:b->pD).in(p);return t.y<.024f||fabsf(t.z-.075f)<.012f?hex(0x5a3a22):b->R.pele;}});
 meta="{"+B.olhos("#46301e")+"}";return P;}
vector<Parte> povoh(string&m){return povo(m,false);}
vector<Parte> povom(string&m){return povo(m,true);}
