#include "rebound.h"
#include <math.h>
double a2[100];int offset=9;
void thermal(struct reb_simulation* s,void* f,struct reb_particle* p,int N){
 for(int j=offset;j<N;j++){struct reb_particle a=p[j],b=p[0];double x=a.x-b.x,y=a.y-b.y,z=a.z-b.z,u=a.vx-b.vx,v=a.vy-b.vy,w=a.vz-b.vz;
 double r2=x*x+y*y+z*z,k=(x*u+y*v+z*w)/r2;
 u-=x*k;v-=y*k;w-=z*k;
 double h=a2[j-offset]/r2/sqrt(u*u+v*v+w*w);
 p[j].ax+=h*u;p[j].ay+=h*v;p[j].az+=h*w;
}}
