#include <math.h>
#define G 2.959122082855911e-4
/* s: 9 pos, 9 vel (AU, AU/d); z axis away from the observer. A=0,B=1,C=2 */
static double KAP=0;void setk(double k){KAP=k;}
static void acc(const double*m,const double*x,double*a){for(int i=0;i<9;i++)a[i]=0;
 for(int i=0;i<3;i++)for(int j=i+1;j<3;j++){double d[3],r2=0;for(int k=0;k<3;k++){d[k]=x[3*j+k]-x[3*i+k];r2+=d[k]*d[k];}
 double f=G/(r2*sqrt(r2));if(i==0&&j==1)f*=1+KAP/r2;for(int k=0;k<3;k++){a[3*i+k]+=f*m[j]*d[k];a[3*j+k]-=f*m[i]*d[k];}}}
static const double W[7]={0.784513610477560,0.235573213359357,-1.17767998417887,1.31518632068391,-1.17767998417887,0.235573213359357,0.784513610477560};
static void step(const double*m,double*x,double*v,double h){double a[9];for(int s=0;s<7;s++){double k=W[s]*h;
 for(int i=0;i<9;i++)x[i]+=.5*k*v[i];acc(m,x,a);for(int i=0;i<9;i++){v[i]+=k*a[i];x[i]+=.5*k*v[i];}}}
static void herm(double h,double u,double p0,double v0,double p1,double v1,double*p,double*v){double u2=u*u,u3=u2*u;
 *p=(2*u3-3*u2+1)*p0+(u3-2*u2+u)*h*v0+(3*u2-2*u3)*p1+(u3-u2)*h*v1;
 *v=((6*u2-6*u)*(p0-p1)/h+(3*u2-4*u+1)*v0+(3*u2-2*u)*v1);}
/* integrate from t0 to t1; ecl rows: t(light-time corrected), b, vsky, front(0=A in front,1=B in front); rv: vz of A,B at tr (sorted in direction of travel); snap: state at ts */
int run(const double*m,const double*s0,double t0,double t1,double h,double*ecl,int nmax,const double*tr,int nr,double*rv,double ts,double*snap){
 double x[9],v[9],x0[9],v0[9],a0[9],a1[9];for(int i=0;i<9;i++){x[i]=s0[i];v[i]=s0[9+i];}
 if(t1<t0)h=-h;int n=0,ir=0;double t=t0;long N=(long)ceil(fabs((t1-t0)/h));
 acc(m,x,a1);
 for(long q=0;q<N;q++){for(int i=0;i<9;i++){x0[i]=x[i];v0[i]=v[i];a0[i]=a1[i];}
  step(m,x,v,h);acc(m,x,a1);
  double g0=(x0[3]-x0[0])*(v0[3]-v0[0])+(x0[4]-x0[1])*(v0[4]-v0[1]),g1=(x[3]-x[0])*(v[3]-v[0])+(x[4]-x[1])*(v[4]-v[1]);
  if((h>0?(g0<0&&g1>=0):(g0>0&&g1<=0))&&n<nmax){double lo=0,hi=1,X[9],V[9],g;double u;
   for(int k=0;k<40;k++){u=.5*(lo+hi);for(int i=0;i<9;i++)herm(h,u,x0[i],v0[i],x[i],v[i],X+i,V+i);
    g=(X[3]-X[0])*(V[3]-V[0])+(X[4]-X[1])*(V[4]-V[1]);if((g<0)==(h>0))lo=u;else hi=u;}
   double dx=X[3]-X[0],dy=X[4]-X[1],vx=V[3]-V[0],vy=V[4]-V[1];int f=X[5]<X[2];
   double zb=f?X[2]:X[5]; /* light leaves the eclipsed star */
   ecl[5*n]=t+u*h+zb/173.1446;ecl[5*n+1]=sqrt(dx*dx+dy*dy);ecl[5*n+2]=sqrt(vx*vx+vy*vy);ecl[5*n+3]=f;ecl[5*n+4]=dx*vy-dy*vx>0?1:-1;n++;}
  while(ir<nr&&((h>0&&tr[ir]<=t+h&&tr[ir]>=t)||(h<0&&tr[ir]>=t+h&&tr[ir]<=t))){double u=(tr[ir]-t)/h,p,w;
   for(int b=0;b<2;b++){herm(h,u,v0[3*b+2],a0[3*b+2],v[3*b+2],a1[3*b+2],&p,&w);rv[2*ir+b]=p*1731.456837;}ir++;}
  if((ts-t)*(ts-t-h)<=0){for(int i=0;i<9;i++){double p,w;herm(h,(ts-t)/h,x0[i],v0[i],x[i],v[i],&p,&w);snap[i]=p;snap[9+i]=w;}}
  t+=h;}
 return n;}
