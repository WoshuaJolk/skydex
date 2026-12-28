/* Three point masses. Osculating elements at t=0. Times in days; +z points away from us.
   par: m1 m2 m3 | P e i Om w T of the pair (w of star 1) | the same for the outer orbit (w of the pair) */
#include <math.h>
#include <string.h>
#include <stdlib.h>
#define GM 2.959122082855911e-4
#define D2R 0.017453292519943295
#define CAU 173.14463267424034
static void el(double mu,double P,double e,double i,double O,double w,double T,double*r,double*v){
  double n=2*M_PI/P,a=cbrt(mu/n/n),M=fmod(-n*T,2*M_PI),E=M;for(int k=0;k<60;k++)E-=(E-e*sin(E)-M)/(1-e*cos(E));
  double q=sqrt(1-e*e),x=a*(cos(E)-e),y=a*q*sin(E),f=n*a/(1-e*cos(E)),vx=-f*sin(E),vy=f*q*cos(E);i*=D2R;O*=D2R;w*=D2R;
  double cO=cos(O),sO=sin(O),cw=cos(w),sw=sin(w),ci=cos(i),si=sin(i);
  double A[3]={cO*cw-sO*sw*ci,sO*cw+cO*sw*ci,sw*si},B[3]={-cO*sw-sO*cw*ci,-sO*sw+cO*cw*ci,cw*si};
  for(int k=0;k<3;k++){r[k]=A[k]*x+B[k]*y;v[k]=A[k]*vx+B[k]*vy;}}
static void acc(const double*m,double r[3][3],double a[3][3]){memset(a,0,72);
  for(int i=0;i<3;i++)for(int j=i+1;j<3;j++){double d[3],s=0;for(int k=0;k<3;k++){d[k]=r[j][k]-r[i][k];s+=d[k]*d[k];}s=GM/(s*sqrt(s));
    for(int k=0;k<3;k++){a[i][k]+=m[j]*s*d[k];a[j][k]-=m[i]*s*d[k];}}}
static void step(const double*m,double r[3][3],double v[3][3],double h){
  static const double c[4]={.675603595979828885,-.175603595979828885,-.175603595979828885,.675603595979828885},d[3]={1.35120719195965777,-1.70241438391931554,1.35120719195965777};double a[3][3];
  for(int s=0;s<4;s++){for(int i=0;i<3;i++)for(int k=0;k<3;k++)r[i][k]+=c[s]*h*v[i][k];if(s<3){acc(m,r,a);for(int i=0;i<3;i++)for(int k=0;k<3;k++)v[i][k]+=d[s]*h*a[i][k];}}}
/* out per time: star2-star1 position (3), velocity (3), in au and au/d; pair's z; all with light time */
int traj(const double*p,double h,int n,const double*t,double*out){
  double m[3]={p[0],p[1],p[2]},ri[3],vi[3],ro[3],vo[3],r0[3][3],v0[3][3];double M=m[0]+m[1],S=M+m[2];
  el(GM*M,p[3],p[4],p[5],p[6],p[7]+180,p[8],ri,vi);el(GM*S,p[9],p[10],p[11],p[12],p[13]+180,p[14],ro,vo);
  for(int k=0;k<3;k++){double a=-m[2]/S*ro[k],b=-m[2]/S*vo[k];r0[0][k]=a-m[1]/M*ri[k];v0[0][k]=b-m[1]/M*vi[k];r0[1][k]=a+m[0]/M*ri[k];v0[1][k]=b+m[0]/M*vi[k];r0[2][k]=M/S*ro[k];v0[2][k]=M/S*vo[k];}
  double lo=0,hi=0;for(int i=0;i<n;i++){if(t[i]<lo)lo=t[i];if(t[i]>hi)hi=t[i];}
  int nb=(int)(-lo/h)+3,nf=(int)(hi/h)+3,N=nb+nf+1;double*B=malloc(sizeof(double)*8*N);double r[3][3],v[3][3];
  for(int dir=-1;dir<=1;dir+=2){memcpy(r,r0,72);memcpy(v,v0,72);int L=dir<0?nb:nf;for(int s=0;s<=L;s++){double*q=B+8*(nb+dir*s);
      for(int k=0;k<3;k++){q[k]=r[1][k]-r[0][k];q[3+k]=v[1][k]-v[0][k];}q[6]=(m[0]*r[0][2]+m[1]*r[1][2])/M;q[7]=(m[0]*v[0][2]+m[1]*v[1][2])/M;step(m,r,v,dir*h);}}
  for(int i=0;i<n;i++){double tt=t[i];for(int g=0;g<2;g++){double u=tt/h+nb;int j=(int)floor(u);double s=u-j;double*a=B+8*j,*b=a+8;
      double h0=(1+2*s)*(1-s)*(1-s),h1=s*(1-s)*(1-s)*h,h2=s*s*(3-2*s),h3=s*s*(s-1)*h;double z=h0*a[6]+h1*a[7]+h2*b[6]+h3*b[7];
      if(g==0){tt=t[i]-z/CAU;continue;}
      double*o=out+7*i;for(int k=0;k<3;k++){o[k]=h0*a[k]+h1*a[3+k]+h2*b[k]+h3*b[3+k];o[3+k]=(1-s)*a[3+k]+s*b[3+k];}o[6]=z;}}
  free(B);return 0;}
/* blocked share of a limb-darkened disc of radius 1 by a disc of radius p at distance z */
double occ(double z,double p,double u1,double u2){if(z>=1+p)return 0;double F=0,nm=0;int K=200;
  for(int i=0;i<K;i++){double q=(i+.5)/K,mu=q,r=sqrt(1-mu*mu),I=1-u1*(1-mu)-u2*(1-mu)*(1-mu),w=2*mu*I/K,f;   /* 2 r dr = 2 mu dmu */
    if(r+z<=p)f=1;else if(z>=r+p||r>=z+p)f=0;else f=acos(fmax(-1,fmin(1,(r*r+z*z-p*p)/(2*r*z))))/M_PI;F+=w*f;nm+=w;}return F/nm;}
void flux(int n,const double*x,double R1,double R2,const double*l,double l3,double u1,double u2,double*f){ /* l: light ratio 2/1 per point */
  for(int i=0;i<n;i++){double d=hypot(x[7*i],x[7*i+1])*215.032,L=1+l[i];f[i]=1;if(d<R1+R2)f[i]-=(1-l3)*(x[7*i+2]<0?occ(d/R1,R2/R1,u1,u2)/L:l[i]/L*occ(d/R2,R1/R2,u1,u2));}}
