#include "corpo.h"
// Simeão, segundo filho de Jacó e Lia: ficou preso no Egito, amarrado à vista dos irmãos (Gn 42:24), até eles voltarem (43:23). A espada encostada na parede lembra Siquém (34:25)
// Na ação ele tenta se soltar, os dias passam pela janela, vem uma luz do lado da porta e a corda cai. José, os irmãos e os guardas não aparecem; nada da matança de Siquém é mostrado
// "so_corda" são as voltas e o nó, feitos na origem, com o eixo das voltas em z
vector<Parte> simeao(string&meta){vector<Parte>P;static Homem*h=new Homem;
 if(h->cb.c.empty()){h->w=1.15f;h->gb=1.24f;h->gp=1.20f;h->hx=.136f;h->longa=false;h->hem=.455f;h->ho=.014f;h->R.velho=.10;h->R.pele=hex(0xa9683f);h->R.labio=hex(0x94503e);h->R.iris=hex(0x3a2413);h->R.palp=.215;h->R.sorri=.50;h->R.maxi=1.17;h->R.olharx=.05;h->R.olhary=.03;
  h->H=rotm(V(.0,1.668,.040),5,4,2);V cD(-.420,1.052,.075),pD(-.048,1.092,.318),cE(.420,1.048,.075),pE(.050,1.030,.300);
  h->D={V(-.244,1.290,.0),cD,pD,maoCima(pD,V(.55,-.06,.83),V(.35,-.90,.10)),{.95,1.15,.85,.70,.05,1.20},1};h->E={V(.244,1.290,.0),cE,pE,maoCima(pE,V(-.55,-.02,.83),V(-.30,-.92,.10)),{.95,1.15,.85,.70,.05,1.20},-1};
  h->pD=rotm(V(-.160,.010,.020),-20,0,0);h->pE=rotm(V(.160,.010,.035),22,0,0);
  h->sob=0x0e0906;h->cil=0x0c0705;h->sg=.0225f;h->sy=.000f;h->sa=.006f;h->c0=0x0c0908;h->c1=0x3c302a;h->nuca=-.15f;h->cheia=1.f;
  h->cb.k=.0070f;topoH(h->cb,.010f,.0250f,-.006f,.010f);nucaH(h->cb,.045f,-.165f,.008f,.0235f,-.004f,3,64);h->bb=barbaH(-.362f,.0158f,.006f,.046f,4);
  h->t0=0x34383f;h->t1=0x636a74;h->de=0xe09a32;h->vg=.16f;h->mt=.44f;h->mr=.104f;h->mb=.108f;h->fp=1.3f;h->np=8;}
 static const Mao ab{.18,.24,.18,.10,.12,1.20};peleP(P,h,&ab,&ab);rostoP(P,h);tunicaP(P,h);cintoP(P,h,0,0x5b2f17,0xd8a64c);
 // correia e bainha vazia
 static Chain al=curva({V(.168,1.412,-.020),V(.112,1.388,.108),V(-.030,1.235,.196),V(-.172,1.075,.184),V(-.262,.960,.095)},.0135,.0135,.0135,26),al2=curva({V(.168,1.412,-.020),V(.122,1.370,-.120),V(-.020,1.220,-.192),V(-.172,1.070,-.176),V(-.262,.960,-.030)},.0135,.0135,.0135,26);
 P.push_back({"alcag","couro",V(-.30,.93,-.24),V(.21,1.46,.25),.0036,[](V p){return correiaH(p,al,al2,.0200f);},[](V p,V){return hex(0x6a3819)*(1+.20f*fbm(p*28.f));}});
 static M BA=frame(V(.308f,.955f,-.010f),V(-.10,1,.42),V(0,-.4,1));
 P.push_back({"bolsag","couro",V(.16,.20,-.44),V(.44,1.03,.12),.0042,[](V p){V q=BA.in(p);float w=.046f-.016f*ss(-.42f,-.66f,q.y);float d=smax(box(V(q.x,q.y+.335f,q.z),V(w,.335f,.0185f),.014f),-q.y-.655f,.02f);d=smax(d,-box(V(q.x,q.y,q.z),V(w-.012f,.05f,.0095f),.004f),.003f);return d*.9f;},[](V p,V){V q=BA.in(p);return q.y>-.045f||q.y<-.600f?hex(0xd9a445):fabsf(fabsf(q.y+.30f)-.11f)<.009f?hex(0xd9a445):hex(0x4f2813)*(1+.2f*fbm(p*30.f));}});
 // corda: cinco voltas em torno dos dois punhos, uma volta atravessada, o nó e duas pontas
 static vector<Chain>co;if(co.empty()){auto vo=[&](function<V(float)>f,float r,int n){Chain c;for(int i=0;i<=n;i++){c.p.push_back(f(2*M_PI*i/n));c.r.push_back(r);}c.fim();co.push_back(c);};
  for(int k=0;k<5;k++)vo([k](float a){float z=-.054f+.027f*k;return V((.0790f+.0040f*(k%2))*cosf(a),(.0800f+.0030f*((k+1)%2))*sinf(a),z+.010f*sinf(a+k*1.3f));},.0138f,40);
  for(int k=0;k<2;k++)vo([k](float a){return V(-.010f+.026f*k+.006f*sinf(a*2),.0990f*sinf(a),.0790f*cosf(a));},.0135f,36);
  co.push_back(curva({V(.000,-.098,.030),V(-.014,-.170,.060),V(-.030,-.270,.050),V(-.022,-.385,.066)},.0135,.0135,.0120,14));co.push_back(curva({V(.018,-.098,.030),V(.046,-.150,.062),V(.050,-.215,.052),V(.064,-.270,.064)},.0135,.0135,.0120,12));}
 P.push_back({"so_corda","pano",V(-.13,-.44,-.12),V(.14,.13,.13),.0034,[](V p){float d=1e9;for(auto&c:co){float b=c.bb(p);if(b>d||b>.05f){d=min(d,max(b,.03f));continue;}int j=0;float m=1e9;for(size_t i=0;i+1<c.p.size();i++){float l=cap(p,c.p[i],c.p[i+1],c.r[i],c.r[i+1]);if(l<m){m=l;j=i;}}V t=c.p[j+1]-c.p[j];float u=j+cl(dot(p-c.p[j],t)/dot(t,t));V tn=nor(t),w=p-c.p[j]-t*(u-j),e1=nor(cross(tn,V(.31,.9,.17))),e2=cross(tn,e1);float L=len(t);d=min(d,m-.0026f*sinf(u*L*150+3*atan2f(dot(w,e2),dot(w,e1))));}
   d=smin(d,ell(p,V(.008,-.098,.030),V(.032,.026,.030)),.008f);for(int i=0;i<2;i++){V e=i?V(.066,-.280,.064):V(-.022,-.396,.066);d=smin(d,ell(p,e,V(.0175,.022,.0175))+.0030f*sinf(atan2f(p.z-e.z,p.x-e.x)*7),.006f);}return d*.78f;},[](V p,V n){return mix(hex(0x9c7238),hex(0xf0d79c),cl(.50f+.45f*nz(p*80.f)+.28f*n.y));}});
 // parede da prisão, com janela de grades e friso pintado à moda do Egito
 static const float PZ=-.620f;static const V JA(.300f,1.300f,PZ);
 static auto bloco=[](V p,float&id){float s=.240f,j=floorf(p.y/s);float X=p.x+(((int)j)&1?.17f:0)+.04f*sinf(j*2.9f);float i=floorf(X/.34f);id=i*3.1f+j*7.7f;return min(min(X-i*.34f,(i+1)*.34f-X),min(p.y-j*s,(j+1)*s-p.y));};
 P.push_back({"ch_parede","chao",V(-.72,-.06,-.76),V(.72,1.86,-.46),.0066,[](V p){float id;float b=bloco(p,id);float h_=hsh(id);float d=box(p-V(0,.85f,PZ),V(.640f,.90f,.072f),.012f);d+=.0120f*ss(.016f,.0f,b)+.007f*(h_-.5f)+.0045f*fbm(p*16.f,3);if(hsh(p.y>0?floorf(p.y/.24f)*5.3f+(p.x>0):0)>.8f&&fabsf(p.x)>.60f)d+=.0f;V q=p-JA;d=smax(d,-box(q,V(.125f,.150f,.20f),.010f),.010f);float c=p.y-1.640f;float k=.072f+.060f*powf(cl(c/.110f),2.f);d=smin(d,max(box(p-V(0,1.700f,PZ),V(.650f+(k-.072f),.055f,k),.006f),-1.f),.010f);d=smin(d,len(V(0,p.y-1.628f,max(fabsf(p.z-PZ)-.074f,0.f)))-.0175f+max(fabsf(p.x)-.640f,0.f),.006f);return d*.72f;},[](V p,V n){float id;float b=bloco(p,id);V c=mix(hex(0xb98a58),hex(0xefcf9c),cl(.30f+.40f*hsh(id)+.5f*fbm(p*9.f,3)+.18f*n.y));return p.y>1.612f?mix(hex(0xd9b27c),hex(0xf6dfb4),cl(.5f+.5f*n.y)):mix(c,hex(0x8a6238),ss(.014f,.002f,b)*.55f);}});
 P.push_back({"ch_friso","pano",V(-.72,1.62,-.62),V(.72,1.78,-.44),.0046,[](V p){float c=cl((p.y-1.648f)/.100f);float k=.072f+.060f*powf(cl((p.y-1.640f)/.110f),2.f);float s=.0640f,i=floorf(p.x/s),u=p.x-(i+.5f)*s;float d=max(fabsf(p.z-PZ-k-.002f)-.0060f,max(fabsf(u)-.0240f,fabsf(p.y-1.698f)-.045f));(void)c;return max(d,fabsf(p.x)-.640f)*.8f;},[](V p,V){int i=(int)floorf(p.x/.0640f);i=((i%3)+3)%3;return i==0?hex(0x1f6fa8):i==1?hex(0xc2452c):hex(0xe8b03c);}});
 P.push_back({"ch_grades","ferro",V(JA.x-.16,1.12,PZ-.05),V(JA.x+.16,1.48,PZ+.05),.0040,[](V p){V q=p-JA;float d=1e9;for(int i=-1;i<=1;i++)d=min(d,max(len(V(q.x-.062f*i,0,q.z))-.0125f,fabsf(q.y)-.165f));return min(d,max(box(q,V(.135f,.0130f,.0090f),.003f),-1.f));},[](V p,V n){return mix(hex(0x3a3330),hex(0x7d7068),cl(.4f+.6f*fbm(p*30.f)+.2f*n.y));}});
 // espada encostada na parede
 static M ES=frame(V(-.420f,.016f,-.400f),V(-.06,1,-.145),V(.15,.14,1));
 P.push_back({"ch_lamina","ferro",V(-.56,-.01,-.56),V(-.34,.82,-.34),.0034,[](V p){return laminaE(ES.in(p),.78f,.044f);},[](V,V){return hex(0xd5dbe2);}});
 P.push_back({"ch_cabo","ouro",V(-.64,.72,-.62),V(-.30,1.08,-.44),.0034,[](V p){return caboE(ES.in(p),.78f);},[](V p,V n){return corCabo(.78f)(ES.in(p),n);}});
 // piso de lajes e palha
 P.push_back({"base","chao",V(-.98,-.22,-.98),V(.98,.05,.98),.0072,[](V p){float a,b;lajeH(p.x+.07f,p.z+.05f,a,b);return chaoH(p,.900f,4.1f,.180f,.002f-.011f*ss(.017f,.0f,b)+.005f*(hsh(a)-.5f))*.84f;},[](V p,V n){float a,b;lajeH(p.x+.07f,p.z+.05f,a,b);V c=mix(hex(0xa98a66),hex(0xe6cca0),cl(.30f+.45f*hsh(a*1.7f)+.5f*fbm(p*9.f,3)));c=mix(c,hex(0x7d6144),ss(.015f,.003f,b)*.6f);V l=mix(hex(0x8a6a48),hex(0xbd9468),cl(.45f+.8f*fbm(p*V(7,14,7))));return mix(l,c,ss(-.050f,-.020f,p.y+.010f*nz(p*20.f)));}});
 static vector<Chain>pa;if(pa.empty())for(int i=0;i<110;i++){float a=hsh(i*3.1f)*6.283f,r=.26f*sqrtf(hsh(i*5.3f));V c(.560f+r*cosf(a),.010f+.022f*hsh(i*2.f)*(1-r/.26f)*2,.120f+r*1.1f*sinf(a));float g=hsh(i*7.7f)*6.283f;V d(cosf(g)*.075f,.010f*(hsh(i*9.f)-.3f),sinf(g)*.075f);pa.push_back(curva({c-d,c+V(0,.012f*hsh(i*4.f),0),c+d},.0058,.0060,.0046,3));}
 P.push_back({"capim","chao",V(.20,-.01,-.26),V(.92,.10,.50),.0044,[](V p){float d=1e9;for(auto&c:pa){float b=c.bb(p);if(b<d)d=min(d,max(b,0.f)>.02f?b:c.d(p));}return d;},[](V p,V n){return mix(hex(0xc79438),hex(0xf8dd90),cl(.35f+.5f*n.y+.4f*nz(p*30.f)));}});
 string x=",\"cena\":[\"liberta\",\"cativo\",13.8]";char b[500];V c=mix(h->D.w,h->E.w,.5f)+V(0,0,.006f);
 snprintf(b,500,",\"corda\":[%f,%f,%f],\"janela\":[%f,%f,%f,0.120,0.145],\"poe\":{\"so_corda\":[%f,%f,%f,0,1,0]}",c.x,c.y,c.z,JA.x,JA.y,PZ+.07f,c.x,c.y,c.z);x+=b;
 x+=rigP(h);meta=metaJ(h->R,h->H,"#3a2413",x.c_str());return P;}
