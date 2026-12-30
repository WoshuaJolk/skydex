#include <math.h>
// planar 3-body, G in AU^3/Msun/d^2; stars 0,1 inner, 2 outer. x = sky, z = line of sight (toward observer +)
static const double G=2.9591220828559e-4;
static void acc(const double*m,double r[3][2],double a[3][2]){for(int i=0;i<3;i++)a[i][0]=a[i][1]=0;for(int i=0;i<3;i++)for(int j=i+1;j<3;j++){double dx=r[j][0]-r[i][0],dz=r[j][1]-r[i][1];double d2=dx*dx+dz*dz,k=G/(d2*sqrt(d2));a[i][0]+=m[j]*k*dx;a[i][1]+=m[j]*k*dz;a[j][0]-=m[i]*k*dx;a[j][1]-=m[i]*k*dz;}}
static void kep(double mu,double P,double ex,double ey,double L,double*r,double*v){ // L true-longitude-like mean longitude at t0
 double n=2*M_PI/P,a=cbrt(mu/n/n),e=hypot(ex,ey),w=atan2(ey,ex),M=L-w,E=M+e*sin(M);for(int i=0;i<60;i++)E-=(E-e*sin(E)-M)/(1-e*cos(E));
 double x=a*(cos(E)-e),y=a*sqrt(1-e*e)*sin(E),q=n*a/(1-e*cos(E)),vx=-q*sin(E),vy=q*sqrt(1-e*e)*cos(E);
 r[0]=x*cos(w)-y*sin(w);r[1]=x*sin(w)+y*cos(w);v[0]=vx*cos(w)-vy*sin(w);v[1]=vx*sin(w)+vy*cos(w);}
// out: arrays of eclipse times for type 0 (star1 in front... z<0) and 1
int run(double t0,double t1,double t2,double m12,double q3,double P1,double h1,double k1,double L1,double P2,double h2,double k2,double L2,double dt0,double*o0,double*o1,int*n0,int*n1){
 double m[3]={m12/2,m12/2,q3*m12};*n0=*n1=0;
 double ra[2],va[2],rb[2],vb[2];kep(G*m12,P1,h1,k1,L1,ra,va);kep(G*(m12+m[2]),P2,h2,k2,L2,rb,vb);
 const double c=173.144633;const double w1=1/(2-cbrt(2.)),w0=1-2*w1;double C[4]={w1/2,(w0+w1)/2,(w0+w1)/2,w1/2},D[3]={w1,w0,w1};
 for(int s=-1;s<=1;s+=2){double r[3][2],v[3][2],a[3][2];double f=m[2]/(m12+m[2]);for(int k=0;k<2;k++){r[2][k]=(1-f)*rb[k];v[2][k]=(1-f)*vb[k];r[0][k]=-f*rb[k]-ra[k]/2;r[1][k]=-f*rb[k]+ra[k]/2;v[0][k]=-f*vb[k]-va[k]/2;v[1][k]=-f*vb[k]+va[k]/2;}
  double t=t0,h=s*dt0,px=r[1][0]-r[0][0];
  while(s>0?t<t2:t>t1){for(int q=0;q<4;q++){for(int i=0;i<3;i++)for(int k=0;k<2;k++)r[i][k]+=C[q]*h*v[i][k];if(q<3){acc(m,r,a);for(int i=0;i<3;i++)for(int k=0;k<2;k++)v[i][k]+=D[q]*h*a[i][k];}}t+=h;
   double x=r[1][0]-r[0][0];if(x*px<=0){acc(m,r,a);double vx=v[1][0]-v[0][0],ax=a[1][0]-a[0][0],d=-x/vx;for(int i=0;i<4;i++)d=-x/(vx+ax*d/2);double z=r[1][1]-r[0][1],zb=(r[0][1]+r[1][1])/2;double T=t+d-zb/c;if(z>0){if(*n0<2000)o0[(*n0)++]=T;}else{if(*n1<2000)o1[(*n1)++]=T;}}px=x;}
 }return 0;}
