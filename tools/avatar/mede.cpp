#include "cabelo.h"
#include "lista.h"
int main(){for(int s=0;s<2;s++){medidas(s);moldes();{string m;extern Peca corpo(string&);corpo(m);}printf("sx %d HC %.3f %.3f %.3f S %.3f %.3f %.3f W %.3f %.3f %.3f\n",s,B.HC.x,B.HC.y,B.HC.z,B.S.x,B.S.y,B.S.z,B.W.x,B.W.y,B.W.z);
 auto Z=[&](float x,float y){float lo=0,hi=.4;for(int i=0;i<20;i++){float m=(lo+hi)/2;(cabe(V(x,y,m),false,true)<0?lo:hi)=m;}return lo;};
 for(float y=.09;y>-.12;y-=.02){printf("y %.2f z:",y);for(float x=0;x<.21;x+=.03)printf(" %.3f",Z(x,y));printf("\n");}
 auto X=[&](float y,float z){float lo=0,hi=.4;for(int i=0;i<20;i++){float m=(lo+hi)/2;(cabe(V(m,y,z),true,true)<0?lo:hi)=m;}return lo;};
 for(float y=.08;y>-.10;y-=.02){printf("lado y %.2f x:",y);for(float z=.12;z>-.10;z-=.02)printf(" %.3f",X(y,z));printf("\n");}
 Blu b;golaL(b);for(float y=1.24;y>.70;y-=.04)printf("frente y %.2f z %.3f costas %.3f\n",y,naFrente(b,.022f,0,y).z,naFrente(b,.022f,0,y,0,true).z);}
}
