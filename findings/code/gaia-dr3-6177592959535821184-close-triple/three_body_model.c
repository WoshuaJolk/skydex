#include <math.h>
#include <string.h>
#define G 2.959122082855911e-4
static void acc(const double*m,const double*x,double*a){memset(a,0,72);for(int i=0;i<3;i++)for(int j=i+1;j<3;j++){double d[3],r2=0;for(int k=0;k<3;k++){d[k]=x[3*j+k]-x[3*i+k];r2+=d[k]*d[k];}double r3=1/(r2*sqrt(r2));for(int k=0;k<3;k++){a[3*i+k]+=G*m[j]*d[k]*r3;a[3*j+k]-=G*m[i]*d[k]*r3;}}}
int dense(const double*m,double*x,double*v,double h,int n,double*o){const double xi=0.1786178958448091,la=-0.2123418310626054,ch=-0.6626458266981849e-1;double a[9];memcpy(o,x,72);memcpy(o+9,v,72);
#define DX(c) for(int i=0;i<9;i++)x[i]+=(c)*h*v[i];
#define DV(c) acc(m,x,a);for(int i=0;i<9;i++)v[i]+=(c)*h*a[i];
for(int s=1;s<=n;s++){DX(xi)DV((1-2*la)/2)DX(ch)DV(la)DX(1-2*(ch+xi))DV(la)DX(ch)DV((1-2*la)/2)DX(xi)memcpy(o+18*s,x,72);memcpy(o+18*s+9,v,72);}return n;}
