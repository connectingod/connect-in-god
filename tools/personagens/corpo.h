#pragma once
// homem inteiro a partir de medidas (desde o grupo 3, 2/1/2027). Quem usa: preenche um Homem (sempre com new, nunca apagado) e chama peleP, rostoP, tunicaP, cintoP e pesP; depois esculpe só o que é próprio dele.
// As peças saem com os mesmos nomes dos outros homens novos (jcpele, pele, cabelog, barbag, tunicag, debrug, cintog, js*, ja*, jp*)
#include "homem.h"
struct Homem{
 Rosto R;M H;Br D,E;M pD,pE;              // rosto, cabeça, braço direito e esquerdo, pés (só na túnica curta)
 float w=1,gb=1.08f,gp=1.06f,hx=.126f;    // largura do tronco, grossura dos braços e das pernas, abertura do quadril
 uint32_t cil=0x20130b,sob=0x3a2414;float sg=.0165f,sy=.014f,sa=.015f; // cílios, sobrancelhas: cor, grossura, altura e arco
 Mechas cb,bb;float nuca=-.14f,cheia=.6f;uint32_t c0=0x3a1f10,c1=0x9a623a,b0=0,b1=0; // cabelo e barba (b0 = 0: da cor do cabelo)
 bool longa=true,comp=false;              // túnica até o pé; manga comprida
 float hem=.095f,ho=.010f,mt=.60f,mr=.092f,mb=.095f,gola=.098f,vg=0; // barra e onda dela, fim da manga, grossura da manga no ombro e na boca, decote, fenda do decote
 uint32_t t0=0x147f86,t1=0x38b3b4,de=0xf4e7c8;int np=9;float fp=0; // cor da túnica, do debrum, pregas
 Saia T;F tun;
 string cn="\"jcpele\",\"pisca\",\"piscac\",\"cilios\",\"sobr\",\"risoc\""; // peças que giram com a cabeça
};
inline C corH(uint32_t a,uint32_t b,float e=20){return [=](V p,V n){return mix(hex(a),hex(b),cl(.45f+.55f*fbm(p*e)+.22f*n.y));};}
// caixa em volta de um braço
inline void caixaB(const Br&b,V&lo,V&hi,float m=.125f){lo=V(1e9,1e9,1e9);hi=V(-1e9,-1e9,-1e9);for(V q:{b.o,b.c,b.w,b.m.out(V(0,.10f,0)),b.m.out(V(0,.16f,.06f))}){lo=V(min(lo.x,q.x-m),min(lo.y,q.y-m),min(lo.z,q.z-m));hi=V(max(hi.x,q.x+m),max(hi.y,q.y+m),max(hi.z,q.z+m));}}
inline float golaP(const Homem&h,V p){V g(p.x,(p.y-1.425f)*.82f,p.z-.050f);float d=len(g)-h.gola;if(h.vg>0){float y=1.425f-h.vg,v=max(fabsf(p.x)-.052f*cl((p.y-y)/(h.vg*.7f)),max(y-p.y,-p.z));d=smin(d,v,.02f);}return d;}
inline float orlaP(const Homem&h,V p){return p.y-h.hem-h.ho*sinf(5*h.T.ang(p)+.7f+h.fp);}
inline void peleP(vector<Parte>&P,Homem*h,const Mao*abD=0,const Mao*abE=0,bool pernas=true){
 C cm=[h](V p,V n){V c=h->R.pele;return mix(c,V(c.x*1.02f,c.y*.74f,c.z*.64f),max(ss(.085f,.03f,len(p-h->E.c)),ss(.085f,.03f,len(p-h->D.c)))*.35f)*(1+.07f*fbm(p*25.f));};
 P.push_back({"jcpele","pele",h->H.o+V(-.36,-.38,-.36),h->H.o+V(.36,.36,.40),.0042,[h](V p){return smax(cabeca(h->H.in(p),h->R),1.352f-p.y,.02f);},[h](V p,V n){V q=h->H.in(p);if(len(q)<.42f&&q.y>-.30f)return corPele(q,n,h->R);return h->R.pele;}});
 P.push_back({"pele","pele",V(-.27*h->w,1.00,-.20),V(.27*h->w,1.52,.24),.0050,[h](V p){V q(p.x/h->w,p.y,p.z/(.5f+.5f*h->w));float d=smin(ell(q,V(0,1.19,.0),V(.188,.19,.128)),cap(p,V(0,1.31,-.012),V(0,1.435,-.010),.077f,.071f),.06f);for(int s=-1;s<=1;s+=2)d=smin(d,ell(q,V(s*.078f,1.245f,.082f),V(.080,.058,.048)),.03f);return d;},cm});
 for(int k=0;k<2;k++){const Br*b=k?&h->E:&h->D;string l=k?"e":"d";V lo,hi;caixaB(*b,lo,hi);
  if(!h->comp)P.push_back({"js"+l+"p","pele",lo,hi,.0042,[h,b](V p){return smin(peleS(p,*b,h->gb),ell(p,mix(b->o,b->c,.42f),V(.057,.076,.059)*h->gb),.03f);},cm});
  P.push_back({"ja"+l+"p","pele",lo,hi,.0036,[h,b](V p){return peleA(p,*b,h->gb);},cm});
  if(k?abE:abD){Br*q=new Br(*b);q->h=k?*abE:*abD;P.push_back({"ja"+l+"ab","pele",lo,hi,.0036,[h,q](V p){return peleA(p,*q,h->gb);},cm});}
  if(!h->longa&&pernas){const M*m=k?&h->pE:&h->pD;float s=k?1:-1;P.push_back({"jp"+l+"p","pele",V(s>0?.01:-.30,-.01,-.18),V(s>0?.30:-.01,.68,.30),.0042,[h,m,s](V p){return pernaH(p,*m,s,h->gp,h->hx);},cm});
   P.push_back({"jp"+l+"san","couro",V(s>0?.01:-.30,-.01,-.18),V(s>0?.30:-.01,.17,.32),.0042,[m](V p){V q=m->in(p);return min(sola(q),tiras(q));},[](V p,V){return hex(0x6a4022)*(1+.22f*fbm(p*30.f));}});}}}
inline void rostoP(vector<Parte>&P,Homem*h,bool cab=true){olhosP(P,h->R,h->H,h->cil,h->sob,h->sg,h->sy,h->sa);risoP(P,h->R,h->H,h->cil);
 C cas=[h](V p,V n){return mix(hex(h->c0),hex(h->c1),cl(.06f+.54f*h->cb.tom(h->H.in(p))+.36f*n.y));},bar=[h](V p,V n){return mix(hex(h->b0?h->b0:h->c0),hex(h->b0?h->b1:h->c1),cl(.06f+.54f*h->bb.tom(h->H.in(p))+.36f*n.y));};
 if(cab&&h->cb.c.size()){P.push_back({"cabelog","cabelo",h->H.o+V(-.44,-.46,-.46),h->H.o+V(.44,.42,.36),.0046,[h](V p){return cabH(h->H.in(p),h->cb,h->nuca);},cas});h->cn+=",\"cabelog\"";}
 if(h->bb.c.size()){P.push_back({"barbag","cabelo",h->H.o+V(-.36,-.52,-.08),h->H.o+V(.36,.24,.42),.0042,[h](V p){return barH(h->H.in(p),h->bb,h->cheia);},bar});h->cn+=",\"barbag\"";}}
inline void tunicaP(vector<Parte>&P,Homem*h){float w=h->w,z=.5f+.5f*w;auto K_=[](K k,float a,float b){for(auto&q:k)q.second*=mix(a,b,ss(1.28f,1.40f,q.first));return k;};
 if(h->longa){h->T.rx=K_({{.055,.330},{.45,.290},{.93,.212},{1.12,.231},{1.26,.221},{1.35,.160},{1.42,.105}},w,1);h->T.rz=K_({{.055,.296},{.45,.254},{.93,.178},{1.12,.184},{1.26,.160},{1.35,.130},{1.42,.099}},z,1);h->T.y0=.050;}
 else{h->T.rx=K_({{.44,.316},{.62,.280},{.93,.210},{1.12,.230},{1.26,.220},{1.35,.160},{1.42,.105}},w,1);h->T.rz=K_({{.44,.292},{.62,.252},{.93,.176},{1.12,.184},{1.26,.160},{1.35,.130},{1.42,.099}},z,1);h->T.y0=min(.44f,h->hem-.03f);}
 h->T.y1=1.405;int np=h->np;float fp=h->fp;bool lo=h->longa;
 h->T.dob=[np,fp,lo](float th,float y){float u=th+.25f*sinf(2*th+.4f+fp)+.14f*sinf(3*th+1.8f+fp);return (lo?ss(.95f,.35f,y):ss(.95f,.56f,y))*(.030f*prega(u,np,1.7f+fp+y*1.3f)+.011f*prega(u,np+6,.2f-y*2.f))+.008f*ss(.96f,1.1f,y)*ss(1.34f,1.2f,y)*prega(u,np,y*4);};
 h->tun=[h](V p){float d=h->T.d(p),o=h->longa?p.y-.020f:orlaP(*h,p);if(!h->longa)d=smax(d,-o,.012f);d=smax(d,-max(h->T.d(p,-.026f),p.y-(h->longa?.20f:h->hem+.18f)),.01f);d=smax(d,-max(golaP(*h,p),-(h->T.d(p)+.060f)),.010f);for(int s=-1;s<=1;s+=2)d=smin(d,sph(p,V(s*(h->E.o.x-.012f),h->E.o.y-.008f,.0f),h->mr*.90f),.04f);return d;};
 V A(-.40f*w,h->longa?.03f:h->hem-.05f,-.38f*z),B(.40f*w,1.47f,.38f*z);C ct=corH(h->t0,h->t1),cr=[h](V,V){return hex(h->de);};
 P.push_back({"tunicag","pano",A,B,.0054,h->tun,ct});
 P.push_back({"debrug","pano",A,B,.0042,[h](V p){float f=1e9,e=h->longa?p.y-.098f:orlaP(*h,p)-.034f;if(p.y<h->hem+.25f)f=min(fabsf(e)-.0135f,fabsf(e-.032f)-.0045f);if(p.y>1.10f&&fabsf(p.x)<.20f&&p.z>-.08f)f=min(f,fabsf(golaP(*h,p)-.012f)-.0095f);return max(fabsf(h->tun(p))-.0052f,f);},cr});
 for(int k=0;k<2;k++){const Br*b=k?&h->E:&h->D;string l=k?"e":"d";V lo,hi;caixaB(*b,lo,hi,.16f);float fa=k*2+1.f;
  if(!h->comp){P.push_back({"js"+l+"m","pano",lo,hi,.0050,[h,b,fa](V p){return mangaO(p,*b,h->mt,h->mr,h->mb,.007f,fa);},ct});P.push_back({"js"+l+"b","pano",lo,hi,.0040,[h,b,fa](V p){return max(fabsf(mangaO(p,*b,h->mt,h->mr,h->mb,.007f,fa))-.0050f,fabsf(cortO(p,*b,h->mt)+.020f)-.0105f);},cr});}
  else{P.push_back({"js"+l+"m","pano",lo,hi,.0050,[h,b,fa](V p){return mangaC(p,*b,h->mr,h->mr*.88f,.006f,fa);},ct});P.push_back({"ja"+l+"m","pano",lo,hi,.0050,[h,b,fa](V p){return mangaA(p,*b,h->mt,h->mr*.87f,h->mb,.014f,.005f,fa+1);},ct});
   P.push_back({"ja"+l+"b","pano",lo,hi,.0042,[h,b,fa](V p){return max(fabsf(mangaA(p,*b,h->mt,h->mr*.87f,h->mb,.014f,.005f,fa+1))-.0052f,fabsf(cortA(p,*b,h->mt)+.019f)-.0110f);},cr});}}}
// cinto: 0, couro com fivela de ouro; 1, faixa de pano com nó e duas pontas
inline void cintoP(vector<Parte>&P,Homem*h,int tipo,uint32_t a,uint32_t b){float w=h->w;V A(-.32f*w,tipo?.52f:.84f,-.28f*w),B(.32f*w,1.03f,.38f*w);
 if(!tipo)P.push_back({"cintog","couro",A,B,.0040,[h](V p){float th=h->T.ang(p),y=p.y-.935f-.008f*sinf(th);float d=smax(fabsf(h->T.d(p,.018f))-.0105f,fabsf(y)-.033f,.006f);V f=p-V(0,.935f,pf(.935f,h->T.rz)+.022f);float fv=max(box(f,V(.037,.039,.010),.008f),-box(f,V(.020,.021,.04),.005f));d=min(d,fv);d=min(d,box(f-V(.006,0,.004),V(.026,.0050,.006),.003f));return d*.82f;},[h,a,b](V p,V){V f=p-V(0,.935f,pf(.935f,h->T.rz)+.022f);if(fabsf(f.x)<.039f&&fabsf(f.y)<.041f&&f.z>-.002f)return hex(b);return hex(a)*(1+.22f*fbm(p*26.f));}});
 else{float z=pf(.93f,h->T.rz);P.push_back({"cintog","pano",A,B,.0042,[h,z](V p){float th=h->T.ang(p),y=p.y-.930f-.010f*sinf(th+.6f);float d=smax(h->T.d(p,.018f+.005f*sinf(y*170+th*2)),fabsf(y)-.038f,.008f);d=smax(d,-h->T.d(p,-.004f),.004f);V k(.074,.920,z+.014f);d=smin(d,ell(p,k,V(.030,.031,.022)),.012f);for(int i=0;i<2;i++){Chain c=curva({k,k+V(.012f-.024f*i,-.11f,.034f),k+V(.030f-.048f*i,-.25f-.035f*i,.062f)},.013,.019,.023,8);if(c.bb(p)>.05f){d=min(d,max(c.bb(p),.02f));continue;}d=smin(d,c.d(p)+.003f*sinf(p.x*300),.008f);}return d*.85f;},[a,b](V p,V){return mix(hex(a),hex(b),cl(.5f+.7f*sinf(p.y*190)));}});}}
// pontas dos pés que aparecem embaixo da túnica comprida
inline void pesP(vector<Parte>&P,Homem*h,uint32_t c=0x6f4526){float z=pf(.06f,h->T.rz);P.push_back({"couro","couro",V(-.20,-.01,z-.10),V(.20,.09,z+.13),.0042,[z](V p){V a(fabsf(p.x),p.y,p.z);float d=ell(a,V(.096,.034,z),V(.050,.031,.080));return smax(d,.010f-p.y,.006f);},[c](V p,V){return hex(c);}});}
inline string rigP(const Homem*h,const char*mais=""){char b[500];snprintf(b,500,"%s%s,\"c\":[0.0,1.390,-0.010],\"cn\":[%s]",h->longa||h->pE.o.x==0?"":",\"pd\":[-0.126,0.60,0.0],\"pe\":[0.126,0.60,0.0]",mais,h->cn.c_str());return rigJ(h->D,h->E,b);}
// cabelo em cachos, em volta da cabeça inteira: frente, altura em que começa na testa; nu, até onde desce atrás
inline void cachosP(Cachos&cb,int N,float g,float frente=.168f,float nu=-.185f){for(int i=0;i<N;i++){float y=1-2*(i+.5f)/N,r=sqrtf(1-y*y),a=i*2.399963f;V n(r*cosf(a),y,r*sinf(a));V c=V(0,.035,-.022)+V(n.x*.232f,n.y*.244f,n.z*.240f);float lim=n.z>.25f?mix(.108f,frente+.02f,ss(.25f,.85f,n.z)):(n.z>-.15f?mix(-.045f,.112f,ss(-.15f,.25f,n.z)):nu);if(c.y<lim)continue;if(fabsf(c.x)>.180f&&fabsf(c.z+.01f)<.060f&&c.y<.060f)continue;cb.poe(c+n*(.010f*hsh(i*7.7f)),n,g+.013f*hsh(i*3.1f));}}
// capim espalhado: fora(x, z) diz onde não nasce
inline Cap capimP(int N,float s,float R0,float R1,function<bool(float,float)>fora,V cx=V(),float alt=.055f){Cap ca;for(int i=0;i<N;i++){float a=hsh(i*1.9f+s)*6.283f,r=R0+(R1-R0)*sqrtf(hsh(i*3.7f+s+2));V b(cx.x+r*cosf(a),0,cx.z+r*sinf(a));if(fora(b.x,b.z))continue;for(int j=0;j<4;j++){float g=j*1.7f+i;V t=b+V(.030f*cosf(g),alt+alt*.8f*hsh(i*5.f+j),.030f*sinf(g));ca.c.push_back(curva({b-V(0,.01,0),mix(b,t,.5f)+V(0,.010f,0),t},.0072,.0056,.0018,4));}}return ca;}
// espada, com a ponta na origem e o punho para cima: lâmina até y = L; o cabo vai daí até L + .20
inline float laminaE(V q,float L=.70f,float W=.037f){float w=W*(.86f+.14f*cosf(q.y/L*3.1f))*powf(cl(q.y/.13f),.62f);float d=(fabsf(q.z)-.0115f*(1-fabsf(q.x)/max(w,.002f))+.0030f*expf(-q.x*q.x/.00006f)*ss(.10f,.18f,q.y))*.70f;return max(d,max(max(-q.y,q.y-L-.01f),fabsf(q.x)-w));}
inline float caboE(V q,float L=.70f){V a(fabsf(q.x),q.y-L,q.z);Chain g=curva({V(0,.010f,0),V(.055f,.008f,0),V(.098f,-.012f,0)},.0165f,.0135f,.0150f,8);float d=g.d(a);d=smin(d,sph(a,V(.100f,-.014f,0),.0185f),.006f);d=smin(d,box(a-V(0,.006f,0),V(.030f,.022f,.0185f),.008f),.008f);d=min(d,len(V(len(V(a.x,0,a.z))-.0060f,max(fabsf(a.y-.085f)-.066f,0.f),0))-.0125f+.0018f*sinf(a.y*330));d=smin(d,ell(a,V(0,.172f,0),V(.030f,.027f,.026f)),.006f);return d*.85f;}
inline C corCabo(float L=.70f){return [L](V p,V n){float y=p.y-L;return y>.026f&&y<.148f?hex(0x5a2d16)*(1+.25f*sinf(p.y*330)):hex(0xe6ac3a);};}
// correia atravessada no peito e nas costas: duas correntes de pontos, frente e costas
inline float correiaH(V p,const Chain&A,const Chain&B,float la=.0170f){float d=1e9;for(const Chain*c:{&A,&B}){if(c->bb(p)>.03f){d=min(d,max(c->bb(p),.02f));continue;}int j=0;float m=1e9;for(size_t i=0;i+1<c->p.size();i++){float l=cap(p,c->p[i],c->p[i+1],.0f,.0f);if(l<m){m=l;j=i;}}V t=nor(c->p[j+1]-c->p[j]);V b=c->p[j]+t*dot(p-c->p[j],t),w=p-b;V nn=nor(V(b.x*.35f,0,b.z));float u=dot(w,nn),v=sqrtf(max(dot(w,w)-u*u,0.f));d=min(d,smax(fabsf(u-.004f)-.0062f,v-la,.005f));}return d*.8f;}
// piso de lajes em disco: raio, deslocamento das juntas; laje(x, z) diz em que pedra se está (para a cor)
inline float lajeH(float x,float z,float&a,float&b){float s=.34f;float j=floorf(z/s);float X=x+(((int)j)&1?.17f:0)+.05f*sinf(j*3.7f);float i=floorf(X/s);a=i*3.1f+j*7.7f;b=min(min(X-i*s,(i+1)*s-X),min(z-j*s,(j+1)*s-z));return b;}
// manto aberto na frente, preso nos ombros: y0 é a barra; cores do pano e da orla; an, quanto abre embaixo (1,62) e em cima (1,04); o corpo por baixo é o do Homem
inline void mantoP(vector<Parte>&P,Homem*h,float y0,uint32_t a,uint32_t b,uint32_t orla,const char*mo="pano",float an=1.62f,float ac=1.04f){float w=h->w,z=.5f+.5f*w;Saia*W=new Saia;W->rx={{y0-.02f,.380*w},{.55,.330*w},{.93,.264*w},{1.15,.268*w},{1.28,.254*w},{1.36,.178},{1.42,.118}};W->rz={{y0-.02f,.346*z},{.55,.292*z},{.93,.218*z},{1.15,.208*z},{1.28,.182*z},{1.36,.148},{1.42,.112}};W->y0=y0-.02f;W->y1=1.405;
 W->dob=[](float th,float y){float u=th+.22f*sinf(2*th+.9f);return ss(1.25f,.45f,y)*(.026f*prega(u,11,.5f+y*1.3f)+.009f*prega(u,19,2.f-y*2.f));};
 auto bei=[W,an,ac](V p){float a=fabsf(W->ang(p));return (mix(an,ac,ss(.95f,1.30f,p.y))-a)*pf(p.y,W->rx);};
 F man=[W,bei,h,y0](V p){float s=W->d(p);float d=smax(fabsf(s)-.0115f,bei(p),.010f);d=smax(d,max(y0+.010f*sinf(4*W->ang(p))-p.y,-(golaP(*h,p)-.022f)),.010f);auto br=[&](const Br&q,float l){return cap(p,q.o+V(l*.02f,-.02f,.02f),q.c+V(l*.02f,0,.02f),h->mr+.010f,h->mr+.004f);};return smax(d,-min(br(h->D,-1),br(h->E,1)),.012f)*.84f;};
 V A(-.43f*w,y0-.05f,-.41f*z),B(.43f*w,1.46f,.26f);P.push_back({"mantog","pano",A,B,.0054,man,corH(a,b,18)});
 P.push_back({"mantogb",mo,A,B,.0042,[W,bei,man,y0](V p){float s=W->d(p);if(fabsf(s)>.05f)return fabsf(s)-.02f;float e=p.y-y0-.010f*sinf(4*W->ang(p));float f=min(fabsf(bei(p)+.022f)-.0100f,fabsf(e-.034f)-.0125f);f=max(f,max(bei(p)+.006f,.006f-e));return max(fabsf(man(p))-.0046f,f)*.85f;},[orla](V,V){return hex(orla);}});}
// pernas com joelho e tornozelo, para quem usa túnica curta e precisa se abaixar ou fazer força: "so_coxa", "so_canela", "so_pe" e "so_sand", com a junta na origem; a página as põe no lugar com pisa_(). Usar com h->longa = false, e peleP com pernas = false
inline void pernasP(vector<Parte>&P,Homem*h,uint32_t cou=0x6a4022){float g=h->gp;C cp=[h](V p,V n){return h->R.pele*(1+.07f*fbm(p*25.f));};
 P.push_back({"so_coxa","pele",V(-.13,-.35,-.13),V(.13,.09,.13),.0042,[g](V p){float d=cap(p,V(0,0,0),V(0,-.270f,0),.0800f*g,.0570f*g);return smin(d,ell(p,V(0,-.12f,.010f),V(.069f,.12f,.071f)*g),.03f);},cp});
 P.push_back({"so_canela","pele",V(-.11,-.36,-.13),V(.11,.08,.12),.0040,[g](V p){float d=cap(p,V(0,0,0),V(0,-.270f,0),.0570f*g,.0400f*g);d=smin(d,ell(p,V(0,-.090f,-.024f),V(.052f,.092f,.054f)*g),.03f);return smin(d,sph(p,V(0,-.004f,.018f),.047f*g),.03f);},[h](V p,V n){V c=h->R.pele;return mix(c,V(c.x*1.02f,c.y*.74f,c.z*.64f),ss(.07f,.02f,len(p-V(0,-.004f,.05f)))*.35f)*(1+.07f*fbm(p*25.f));}});
 P.push_back({"so_pe","pele",V(-.07,-.10,-.07),V(.07,.06,.20),.0038,[g](V p){return smin(pe(p+V(0,.090f,0)),cap(p,V(0,0,0),V(0,.020f,0),.0400f*g,.0400f*g),.02f);},cp});
 P.push_back({"so_sand","couro",V(-.08,-.11,-.08),V(.08,.06,.21),.0042,[](V p){V w=p+V(0,.090f,0);return min(sola(w),tiras(w));},[cou](V p,V){return hex(cou)*(1+.22f*fbm(p*30.f));}});}
inline string pernasJ(const Homem*h){char b[120];snprintf(b,120,",\"pernas\":[%f,0.630,-0.005,0.270,0.090]",h->hx);return b;}
// lenço amarrado na cabeça: n voltas na testa; no, lado do nó (1 esquerda do boneco, -1 direita); duas pontas caindo. Corta o cabelo por baixo (usar com rostoP(P, h, false))
inline V lencoF(V q){return V(q.x,q.y-.112f-.10f*q.z,q.z+.026f);}
inline float lencoD(V q,int n,float no){if(len(q-V(0,.03f,-.06f))>.60f)return len(q-V(0,.03f,-.06f))-.52f;V f=lencoF(q);float a=atan2f(q.x,q.z);float d=ell(q,V(0,.058f,-.030f),V(.240f,.230f,.250f))+.0040f*sinf(q.x*34+6*q.z)*ss(.14f,.22f,q.y)+.0030f*sinf(q.z*40+q.x*12);d=smax(d,-f.y-.010f,.012f);
 float r=len(V(f.x,0,f.z*.965f)),R0=.2360f;for(int i=0;i<n;i++){float y=f.y-.022f+.028f*i+.013f*sinf(a+i*2.1f),z=r-R0-.006f*(i==1);d=smin(d,(len(V(y*(n==1?.62f:.80f),z,0))-.0240f)+.0013f*sinf(a*17+i*2+y*110),.007f);}V k(no*.150f,.085f,-.205f);d=smin(d,ell(q,k,V(.042,.036,.034)),.014f);return d*.82f;}
inline void lencoP(vector<Parte>&P,Homem*h,int n,float no,uint32_t a,uint32_t b,float cx=.34f){C c=corH(a,b,16);
 if(h->cb.c.size()){P.push_back({"cabelog","cabelo",h->H.o+V(-.42,-.46,-.44),h->H.o+V(.42,.30,.32),.0044,[h](V p){V q=h->H.in(p);return smax(cabH(q,h->cb,h->nuca),lencoF(q).y+.004f,.012f);},[h](V p,V n){return mix(hex(h->c0),hex(h->c1),cl(.06f+.50f*h->cb.tom(h->H.in(p))+.36f*n.y));}});h->cn+=",\"cabelog\"";}
 P.push_back({"lencog","pano",h->H.o+V(-.36,-.12,-.40),h->H.o+V(.36,.36,.32),.0042,[h,n,no](V p){return lencoD(h->H.in(p),n,no);},c});h->cn+=",\"lencog\"";
 array<Chain,2>*po=new array<Chain,2>;V k(no*.150f,.085f,-.205f);for(int i=0;i<2;i++)(*po)[i]=curva({k,k+V(no*(.040f+.016f*i),-.055f,-.030f),k+V(no*(.058f-.020f*i),-.055f-cx*.40f,-.030f-.016f*i),k+V(no*(.040f-.030f*i),-.07f-cx*(.85f+.2f*i),-.010f-.024f*i)},.016f,.030f,.024f,12);
 P.push_back({"jcponta","pano",h->H.o+V(-.34,-.20-cx,-.46),h->H.o+V(.34,.18,.02),.0040,[h,po](V p){V q=h->H.in(p);float d=1e9;for(auto&c:*po){if(c.bb(q)>.05f){d=min(d,max(c.bb(q)*.5f,.02f));continue;}float m=1e9;for(size_t j=0;j+1<c.p.size();j++){V a=c.p[j],b=c.p[j+1];float u=cl(dot(q-a,b-a)/dot(b-a,b-a));V w=q-a-(b-a)*u;m=min(m,len(V(w.x,w.y,w.z*2.4f))-mix(c.r[j],c.r[j+1],u));}d=smin(d,m*.55f+.0020f*sinf(q.x*150+q.y*12),.006f);}return d*.8f;},c});h->cn+=",\"jcponta\"";}
