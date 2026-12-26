// as vacas dos sonhos de Faraó (Gênesis 41:2-4, 18-21), em metros, com a cabeça para +x: gorda e magra, com as mesmas juntas
// partes: corpo, cabeca (com o pescoço; gira em (.62,1.06,0)), pFD/pFE (dianteiras), pTD/pTE (traseiras; giram no alto) e rabo (gira em (-.86,1.12,0))
#include "corpo.h"
static vector<Parte> vaca(string&meta,bool G){vector<Parte>P;auto poe=[&](int cam,Parte q){camadaDe[q.nome]=cam;P.push_back(q);};
 // manchas do pelo
 auto pelo=[G](V p){float m=fbm(p*V(2.6f,2.9f,2.6f)+V(G?3.1f:8.4f,1.7f,G?.4f:2.2f),3);float t=ss(.02f,.06f,m);V a=G?hex(0x9a4f28):hex(0x7d6653),b=G?hex(0xf5ead8):hex(0xb5a593);V c=mix(a,b,t);float f=fbm(p*V(16,30,30),3);return c*(1+(G?.10f:.22f)*f);};
 auto corpo=[G](V p){V q(p.x,p.y,fabsf(p.z));float d;
  if(G){d=ell(p,V(-.02f,.95f,0),V(.80f,.40f,.405f));d=smin(d,ell(p,V(.46f,.99f,0),V(.36f,.37f,.335f)),.12f);d=smin(d,ell(p,V(-.56f,1.02f,0),V(.35f,.355f,.355f)),.12f);d=smin(d,ell(p,V(.02f,.80f,0),V(.62f,.32f,.40f)),.12f);d=smin(d,ell(q,V(-.60f,.86f,.17f),V(.25f,.28f,.19f)),.10f);d=smin(d,ell(q,V(.50f,.84f,.15f),V(.20f,.27f,.17f)),.10f);
   d=smin(d,cap(p,V(.62f,1.06f,0),V(.86f,1.18f,0),.25f,.20f),.12f);d=smin(d,cap(p,V(-.30f,1.335f,0),V(.52f,1.335f,0),.035f,.045f),.10f);d=smin(d,ell(p,V(.72f,.78f,0),V(.17f,.24f,.11f)),.10f);}
  else{d=ell(p,V(.12f,.98f,0),V(.60f,.285f,.215f));d=smin(d,ell(p,V(-.42f,1.04f,0),V(.42f,.20f,.165f)),.14f);d=smin(d,ell(p,V(.48f,1.02f,0),V(.27f,.29f,.195f)),.10f);d=smin(d,ell(q,V(-.62f,1.02f,.10f),V(.21f,.22f,.10f)),.07f);
   d=smin(d,cap(p,V(-.72f,1.225f,0),V(.52f,1.265f,0),.026f,.034f),.045f);// espinha
   for(int i=0;i<13;i++){V a(-.68f+.093f*i,1.236f+.030f*(i/12.f),0);d=smin(d,sph(p,a,.027f),.022f);}
   d=smin(d,cap(q,V(-.50f,1.185f,.155f),V(-.62f,1.15f,.175f),.032f,.026f),.05f);// ossos da bacia
   d=smin(d,cap(q,V(-.82f,1.10f,.075f),V(-.84f,1.02f,.085f),.030f,.022f),.05f);d=smin(d,cap(q,V(.44f,1.22f,.07f),V(.56f,.94f,.165f),.026f,.036f),.05f);// espádua
   // costelas e o vão da barriga
   if(p.x>-.34f&&p.x<.46f){float u=(p.x+.14f*(p.y-1.0f)+.30f)/.082f;float r=.5f+.5f*cosf(2*M_PI*u);d-=.0135f*(powf(r,.8f)-.45f)*ss(.46f,.34f,p.x)*ss(-.34f,-.24f,p.x)*ss(1.24f,1.13f,p.y)*ss(.70f,.80f,p.y)*ss(.05f,.10f,q.z);}
   d=smax(d,-ell(q,V(-.40f,.98f,.235f),V(.13f,.15f,.075f)),.07f);d=smin(d,cap(p,V(.60f,1.08f,0),V(.84f,1.15f,0),.155f,.110f),.09f);}
  // úbere
  V u(-.40f,G?.565f:.80f,0);d=smin(d,ell(p,u,G?V(.20f,.135f,.165f):V(.12f,.055f,.085f)),.06f);for(int s=0;s<2;s++){V t(-.33f-.13f*s,G?.47f:.755f,G?.075f:.045f);d=smin(d,cap(q,t+V(0,.03f,0),t+V(0,G?-.055f:-.03f,.006f),.022f,.014f),.02f);}
  return d;};
 float yb=G?.62f:.795f;
 poe(0,{"corpo","pano",V(-1.02,.36,-.48),V(1.12,1.46,.48),.0125,corpo,[=](V p,V n){V c=pelo(p);float ub=ss(yb,yb-.10f,p.y)*ss(-.12f,-.24f,p.x)*ss(-.68f,-.58f,p.x);return mix(c,hex(0xd99a8a),ub);}});
 // cabeça: pescoço, crânio, focinho, orelhas, papada e chifres
 V N0(.62f,1.07f,0),N1=G?V(1.02f,1.36f,0):V(1.04f,1.18f,0);float in=G?-.50f:-.72f;M K=rotm(N1+(G?V(.10f,.05f,0):V(.09f,.02f,0)),0,0,in*180/M_PI);float e=G?1.f:.90f;
 auto cab=[=](V p){V q(p.x,p.y,fabsf(p.z));float d=G?cap(p,N0,N1,.215f,.150f):cap(p,N0,N1,.120f,.085f);if(G)d=smin(d,cap(p,V(.80f,.98f,0),V(1.04f,1.20f,0),.06f,.05f),.10f);
  V k=K.in(p)*(1/e);V kz(k.x,k.y,fabsf(k.z));float c=ell(k,V(.03f,.02f,0),V(.165f,.150f,.135f));c=smin(c,cap(k,V(.10f,-.005f,0),V(.30f,-.030f,0),G?.112f:.086f,G?.098f:.080f),.07f);c=smin(c,ell(k,V(.335f,-.035f,0),V(.075f,.092f,.112f)),.05f);
  c=smin(c,sph(kz,V(.095f,.055f,.095f),.045f),.05f);// arco do olho
  if(!G){c=smax(c,-ell(kz,V(.20f,.010f,.130f),V(.10f,.040f,.045f)),.04f);c=smin(c,cap(kz,V(.09f,-.01f,.100f),V(.22f,-.055f,.082f),.020f,.012f),.03f);}
  c=smax(c,-ell(kz,V(.392f,-.012f,.050f),V(.026f,.020f,.017f)),.014f);// narinas
  {float y=k.y+.080f+.06f*(k.x-.30f);c=smax(c,-max(fabsf(y)-.0035f,.235f-k.x),.010f);}
  // orelhas
  {V a=kz-V(-.045f,.060f,.125f);float an=.35f;V r(a.x,a.y*cosf(an)+a.z*sinf(an),-a.y*sinf(an)+a.z*cosf(an));float o=ell(r,V(-.01f,.0f,.105f),V(.056f,.030f,.115f));o=smax(o,-ell(r,V(.018f,.022f,.105f),V(.036f,.026f,.090f)),.014f);c=smin(c,o,.03f);}
  c=smin(c,ell(k,V(-.02f,.140f,0),V(.075f,.040f,.075f)),.04f);
  return smin(d,c*e,.09f);};
 poe(0,{"cabeca","pano",V(.40,.60,-.40),V(1.60,1.72,.40),.0085,cab,[=](V p,V n){V k=K.in(p)*(1/e);V c=pelo(p*V(1,1,1)+V(.3f,0,0));V a=G?hex(0x9a4f28):hex(0x7d6653),b=G?hex(0xf5ead8):hex(0xa99a88);if(k.x>-.10f){float f=ss(.050f,.036f,fabsf(k.z)-.012f*sinf(k.x*20))*ss(-.02f,.03f,k.y+.02f);c=mix(a,b,f);}float fo=ss(.262f,.300f,k.x);c=mix(c,G?hex(0xe3a693):hex(0x8f7468),fo);float dn=ell(V(k.x,k.y,fabsf(k.z)),V(.392f,-.012f,.050f),V(.028f,.022f,.019f));if(dn<.004f)c=hex(0x3a2420);if(fo>.3f&&fabsf(k.y+.080f+.06f*(k.x-.30f))<.005f)c=c*.45f;V q(k.x,k.y,fabsf(k.z));if(q.z>.16f&&k.x>-.045f)c=mix(c,hex(0xdb9f8e),.65f);return c*(1+.10f*fbm(p*30.f));}});
 // olhos grandes, com brilho e pálpebra
 poe(0,{"olhos","escuro",V(1.0,1.0,-.30),V(1.50,1.60,.30),.0060,[=](V p){V k=K.in(p)*(1/e);V q(k.x,k.y,fabsf(k.z));return (sph(q,V(.112f,.052f,.112f),G?.0370f:.0340f))*e;},[=](V p,V){V k=K.in(p)*(1/e);V q(k.x,k.y,fabsf(k.z));V o=q-V(.112f,.052f,.112f);float h=len(nor(o)-nor(V(.35f,.62f,.70f)));return h<.30f?hex(0xffffff):hex(0x17100c);}});
 poe(0,{"palpebra","pano",V(1.0,1.0,-.32),V(1.52,1.64,.32),.0060,[=](V p){V k=K.in(p)*(1/e);V q(k.x,k.y,fabsf(k.z));V o=q-V(.112f,.052f,.112f);float c=fabsf(len(o)-(G?.0405f:.0375f))-.0050f;float cai=G?.012f:-.004f;return smax(c,cai+.10f*o.x-o.y,.004f)*e;},[=](V p,V){return G?hex(0x7f3d1e):hex(0x5f4b3b);}});
 // chifres em lira
 poe(0,{"chifres","botao",V(.80,1.10,-.52),V(1.50,2.0,.52),.0070,[=](V p){V k=K.in(p)*(1/e);V q(k.x,k.y,fabsf(k.z));static Chain a=curva({V(-.02f,.135f,.070f),V(.00f,.190f,.190f),V(.07f,.300f,.265f),V(.10f,.440f,.235f),V(.08f,.530f,.185f)},.034f,.028f,.007f,14);return (a.d(q)-.0016f*sinf(len(q)*150)*ss(.32f,.16f,len(q)))*e*.9f;},[=](V p,V){V k=K.in(p)*(1/e);float t=ss(.22f,.52f,k.y);return mix(hex(0xe9dcbd),hex(0x3d2f25),t*t);}});
 // pernas
 for(int f=0;f<2;f++)for(int s=-1;s<=1;s+=2){float z0=s*(G?(f?.205f:.215f):.125f),x0=f?.50f:-.60f;string nm=string("p")+(f?"F":"T")+(s<0?"D":"E");
  auto per=[=](V p){V q=p-V(x0,0,z0);float w=G?1.f:.66f;float d;V jo(f?.0f:-.075f,.46f,0),bo(f?.0f:-.015f,.135f,0);if(f){d=cap(q,V(0,.86f,0),jo,.135f*w,.074f*(G?1.f:.80f));}else{d=cap(q,V(.03f,.90f,0),V(.045f,.66f,0),.165f*w,.120f*w);d=smin(d,cap(q,V(.045f,.66f,0),jo,.110f*w,.068f*(G?1.f:.80f)),.05f);}
   d=smin(d,cap(q,jo,bo,.060f*(G?1.f:.72f),.050f*(G?1.f:.74f)),.03f);d=smin(d,sph(q,jo,.070f*(G?1.f:.86f)),.03f);d=smin(d,sph(q,bo,.062f*(G?1.f:.84f)),.03f);d=smin(d,cap(q,bo,bo+V(.030f,-.070f,0),.052f*(G?1.f:.82f),.060f*(G?1.f:.84f)),.02f);
   // casco fendido
   V c=q-(bo+V(.045f,-.100f,0));float r=.074f*(G?1.f:.86f);float h=smax(ell(c,V(0,0,0),V(r*1.18f,.085f,r)),-(c.y+.034f),.008f);h=smax(h,c.y-.030f,.010f);h=smax(h,-max(fabsf(c.z)-.0045f,.005f-c.x),.006f);return smin(d,h,.006f);};
  poe(0,{nm,"pano",V(x0-.30f,-.01f,z0-.20f),V(x0+.24f,1.08f,z0+.20f),.0095,per,[=](V p,V){V c=pelo(p);if(p.y<.068f)return hex(0x2c211b);float m=ss(.36f,.26f,p.y+.03f*fbm(p*20.f));return mix(c,G?hex(0xf5ead8):hex(0x6b5747),m*.9f);}});}
 poe(0,{"rabo","pano",V(-1.20,.20,-.10),V(-.74,1.26,.10),.0080,[=](V p){static Chain g=curva({V(-.80f,1.20f,0),V(-.93f,1.16f,0),V(-1.0f,.90f,0),V(-.98f,.62f,0)},.036f,.024f,.018f,14),m=curva({V(-.80f,1.17f,0),V(-.90f,1.13f,0),V(-.945f,.88f,0),V(-.93f,.62f,0)},.024f,.016f,.012f,14);float d=(G?g:m).d(p);V t(G?-.985f:-.932f,.50f,0);float a=atan2f(p.z,p.x-t.x);d=smin(d,ell(p,t,G?V(.050f,.165f,.050f):V(.030f,.120f,.030f))-.004f*sinf(a*9+p.y*30),.03f);return d;},[=](V p,V){return p.y<.62f?(G?hex(0x4a2413):hex(0x44362b)):pelo(p);}});
 meta="{}";return P;}
vector<Parte> vacagorda(string&m){return vaca(m,true);}
vector<Parte> vacamagra(string&m){return vaca(m,false);}
