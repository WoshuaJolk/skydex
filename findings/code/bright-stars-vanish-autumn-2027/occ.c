// Flies asteroids with the pull of the Sun, planets and Moon (DE440) and finds when each passes in front of a star.
// Order-16 Gauss-Legendre collocation with adaptive steps and solar relativity. Units: km and days, barycentric ICRF.
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#include <pthread.h>
#include <stdatomic.h>
#define NB 11
#define S 8
#define NLEV 5            /* tabulated steps: 32,16,8,4,2 days */
#define HMAX 32.0
#define AU 149597870.7
#define D2 (86400.0*86400.0)
static const double GMk[NB]={132712440041.279419,22031.868551,324858.592,0,4902.800118,398600.435507,42828.375816,126712764.1,37940584.8418,5794556.4,6836527.10058};
static double GM[NB];
static struct{double t0,step;int n,nc;double*c;}E[NB];
static double c_[S],Ax[S][S],Av[S][S],bx[S],bv[S],Vi[S][S],L7[S];
#define REF 2446100.5
static double T0=0; static double*TAB[NLEV]; static long NS[NLEV];
static double PRED[3][S][S],AxT[S][S],AvT[S][S];
static const double RE=6378.1363,RM=1737.4,J2=1.08262545e-3,CL=299792.458*86400.0;

static inline void cheb(int b,double t,double*x,double*v){
  double u=(t-E[b].t0)/E[b].step;long i=(long)floor(u);if(i<0)i=0;if(i>=E[b].n)i=E[b].n-1;
  double z=2*(u-i)-1;int n=E[b].nc;double*c=E[b].c+(long)i*3*n;double T[20],U[20];T[0]=1;T[1]=z;U[0]=0;U[1]=1;
  for(int k=2;k<n;k++){T[k]=2*z*T[k-1]-T[k-2];U[k]=2*z*U[k-1]+2*T[k-1]-U[k-2];}
  for(int d=0;d<3;d++){double s=0,w=0;for(int k=n-1;k>=0;k--){s+=c[d*n+k]*T[k];if(v)w+=c[d*n+k]*U[k];}x[d]=s;if(v)v[d]=w*2/E[b].step;}
}
// body order in P: Sun,Mer,Ven,(EMB unused),Moon,Earth,Mars,Jup,Sat,Ura,Nep ; then Sun velocity
static void ephem(double t,double*P){
  for(int b=0;b<NB;b++)cheb(b,t,P+3*b,b==0?P+3*NB:0);
  for(int d=0;d<3;d++){P[3*4+d]+=P[3*3+d];P[3*5+d]+=P[3*3+d];}
}
static void bodypv(int b,double t,double*x,double*v){double y[3],w[3];if(b==6){cheb(6,t,x,v);return;}cheb(3,t,x,v);cheb(b,t,y,w);for(int d=0;d<3;d++){x[d]+=y[d];v[d]+=w[d];}}
int init(const char*dir){
  char p[1024];snprintf(p,1024,"%s/eph.bin",dir);FILE*f=fopen(p,"rb");if(!f)return 1;
  for(int b=0;b<NB;b++){double h[2];int m[2];fread(h,8,2,f);fread(m,4,2,f);E[b].t0=h[0]-REF;E[b].step=h[1];E[b].n=m[0];E[b].nc=m[1];E[b].c=malloc(8L*3*m[0]*m[1]);fread(E[b].c,8,3L*m[0]*m[1],f);GM[b]=GMk[b]*D2;}
  fclose(f);snprintf(p,1024,"%s/col.bin",dir);f=fopen(p,"rb");if(!f)return 2;
  fread(c_,8,S,f);fread(Ax,8,S*S,f);fread(Av,8,S*S,f);fread(bx,8,S,f);fread(bv,8,S,f);fread(Vi,8,S*S,f);fread(L7,8,S,f);fclose(f);
  for(int l=0;l<NLEV;l++){double h=HMAX/(1<<l);NS[l]=(long)(43500/h);TAB[l]=malloc(8L*NS[l]*S*(3*NB+3));
    for(long i=0;i<NS[l];i++)for(int s=0;s<S;s++){double q[3*NB+3];ephem(T0+(i+c_[s])*h,q);for(int k=0;k<3*NB+3;k++)TAB[l][(i*(3*NB+3)+k)*S+s]=q[k];}}
  for(int i=0;i<S;i++)for(int j=0;j<S;j++){AxT[j][i]=Ax[i][j];AvT[j][i]=Av[i][j];}
  double r[3]={0.5,1,2};for(int q=0;q<3;q++)for(int i=0;i<S;i++){double t=1+c_[i]*r[q];for(int j=0;j<S;j++){double s=0,pw=1;for(int m=0;m<S;m++){s+=pw*Vi[m][j];pw*=t;}PRED[q][i][j]=s;}}
  return 0;
}
static inline void acc(const double*P,const double*x,const double*v,const double*A,double*a){
  double ax=0,ay=0,az=0;
  for(int b=0;b<NB;b++){if(b==3)continue;double dx=P[3*b]-x[0],dy=P[3*b+1]-x[1],dz=P[3*b+2]-x[2];double r2=dx*dx+dy*dy+dz*dz;
    if(b==5&&r2<3.6e6)r2=3.6e6; if(b==4&&r2<2.5e5)r2=2.5e5;
    double f=GM[b]/(r2*sqrt(r2));ax+=f*dx;ay+=f*dy;az+=f*dz;
    if(b==5&&r2<5e13){double q=1.5*J2*RE*RE/r2*f;double z2=5*dz*dz/r2;ax+=q*dx*(1-z2);ay+=q*dy*(1-z2);az+=q*dz*(3-z2);}}
  double r[3],w[3];for(int d=0;d<3;d++){r[d]=x[d]-P[d];w[d]=v[d]-P[3*NB+d];}
  double R2=r[0]*r[0]+r[1]*r[1]+r[2]*r[2],R=sqrt(R2),v2=w[0]*w[0]+w[1]*w[1]+w[2]*w[2],rv=r[0]*w[0]+r[1]*w[1]+r[2]*w[2];
  double g=GM[0]/(CL*CL*R2*R),k1=g*(4*GM[0]/R-v2),k2=4*g*rv;
  a[0]=ax+k1*r[0]+k2*w[0];a[1]=ay+k1*r[1]+k2*w[1];a[2]=az+k1*r[2]+k2*w[2];
  if(A[0]!=0||A[1]!=0||A[2]!=0){double s=AU*AU/R2*AU;double h[3]={r[1]*w[2]-r[2]*w[1],r[2]*w[0]-r[0]*w[2],r[0]*w[1]-r[1]*w[0]};
    double tt[3]={h[1]*r[2]-h[2]*r[1],h[2]*r[0]-h[0]*r[2],h[0]*r[1]-h[1]*r[0]};double n=sqrt(tt[0]*tt[0]+tt[1]*tt[1]+tt[2]*tt[2]);
    double hn=sqrt(h[0]*h[0]+h[1]*h[1]+h[2]*h[2]);for(int d=0;d<3;d++)a[d]+=s*(A[0]*r[d]/R+A[1]*tt[d]/n+A[2]*h[d]/hn);}
}
typedef struct{int clone,body;double t,r[3],v[3],dmin;}Rec;   // body 5 Earth, 4 Moon
static Rec*OUT;static long CAP;static atomic_long NOUT;static double THR,EPS=1e-7,TSTART;static double*FIN;

static inline void acc8(const double*restrict P,double x[3][S],double v[3][S],const double*A,double n[3][S]){
  double ax[S]={0},ay[S]={0},az[S]={0};
  for(int b=0;b<NB;b++){if(b==3)continue;const double*px=P+3*b*S,*py=px+S,*pz=py+S;double lim=b==5?3.6e6:b==4?2.5e5:b==6?1.0e6:0,g=GM[b];
    for(int s=0;s<S;s++){double dx=px[s]-x[0][s],dy=py[s]-x[1][s],dz=pz[s]-x[2][s];double r2=dx*dx+dy*dy+dz*dz;r2=r2<lim?lim:r2;double f=g/(r2*sqrt(r2));ax[s]+=f*dx;ay[s]+=f*dy;az[s]+=f*dz;}}
  const double*ex=P+15*S,*ey=ex+S,*ez=ey+S;double m=1e300;for(int s=0;s<S;s++){double dx=ex[s]-x[0][s],dy=ey[s]-x[1][s],dz=ez[s]-x[2][s],r2=dx*dx+dy*dy+dz*dz;m=r2<m?r2:m;}
  if(m<5e13)for(int s=0;s<S;s++){double dx=ex[s]-x[0][s],dy=ey[s]-x[1][s],dz=ez[s]-x[2][s],r2=dx*dx+dy*dy+dz*dz;if(r2<3.6e6)r2=3.6e6;if(r2<5e13){double f=GM[5]/(r2*sqrt(r2)),q=1.5*J2*RE*RE/r2*f,z2=5*dz*dz/r2;ax[s]+=q*dx*(1-z2);ay[s]+=q*dy*(1-z2);az[s]+=q*dz*(3-z2);}}
  const double*W=P+3*NB*S;double c2=1/(CL*CL);
  for(int s=0;s<S;s++){double r0=x[0][s]-P[s],r1=x[1][s]-P[S+s],r2=x[2][s]-P[2*S+s],w0=v[0][s]-W[s],w1=v[1][s]-W[S+s],w2=v[2][s]-W[2*S+s];double R2=r0*r0+r1*r1+r2*r2,R=sqrt(R2),v2=w0*w0+w1*w1+w2*w2,rv=r0*w0+r1*w1+r2*w2,g=GM[0]*c2/(R2*R),k1=g*(4*GM[0]/R-v2),k2=4*g*rv;
    n[0][s]=ax[s]+k1*r0+k2*w0;n[1][s]=ay[s]+k1*r1+k2*w1;n[2][s]=az[s]+k1*r2+k2*w2;}
  if(A[0]!=0||A[1]!=0||A[2]!=0)for(int s=0;s<S;s++){double r[3],w[3];for(int d=0;d<3;d++){r[d]=x[d][s]-P[d*S+s];w[d]=v[d][s]-W[d*S+s];}double R2=r[0]*r[0]+r[1]*r[1]+r[2]*r[2],R=sqrt(R2),q=AU*AU/R2*AU;double h[3]={r[1]*w[2]-r[2]*w[1],r[2]*w[0]-r[0]*w[2],r[0]*w[1]-r[1]*w[0]};double t[3]={h[1]*r[2]-h[2]*r[1],h[2]*r[0]-h[0]*r[2],h[0]*r[1]-h[1]*r[0]};double tn=sqrt(t[0]*t[0]+t[1]*t[1]+t[2]*t[2]),hn=sqrt(h[0]*h[0]+h[1]*h[1]+h[2]*h[2]);for(int d=0;d<3;d++)n[d][s]+=q*(A[0]*r[d]/R+A[1]*t[d]/tn+A[2]*h[d]/hn);}
}
// one collocation step; returns error estimate
static double step(double t,double h,const double*tab,const double*x0,const double*v0,const double*A,double a[S][3],double X[S][3],double V[S][3],double P[][3*NB+3]){
  double loc[(3*NB+3)*S];const double*PT=tab;double aa[3][S],x[3][S],v[3][S],n[3][S];
  if(!tab){for(int s=0;s<S;s++){double q[3*NB+3];ephem(t+c_[s]*h,q);for(int k=0;k<3*NB+3;k++)loc[k*S+s]=q[k];}PT=loc;}
  for(int d=0;d<3;d++)for(int s=0;s<S;s++)aa[d][s]=a[s][d];
  double prev=1e300,ret=-1;
  for(int it=0;it<12;it++){double ch=0,mx=0;
    for(int d=0;d<3;d++){double q[S]={0},w[S]={0};for(int j=0;j<S;j++){double z=aa[d][j];for(int s=0;s<S;s++){q[s]+=AxT[j][s]*z;w[s]+=AvT[j][s]*z;}}for(int s=0;s<S;s++){x[d][s]=x0[d]+h*(c_[s]*v0[d]+h*q[s]);v[d][s]=v0[d]+h*w[s];}}
    acc8(PT,x,v,A,n);
    for(int d=0;d<3;d++)for(int s=0;s<S;s++){double e=fabs(n[d][s]-aa[d][s]),m=fabs(n[d][s]);ch=e>ch?e:ch;mx=m>mx?m:mx;aa[d][s]=n[d][s];}
    if(ch<EPS*1e-5*mx)break; if(it>2&&ch>=prev*0.8){if(ch<1e-11*mx)break; if(it>6){ret=1;break;}} prev=ch;}
  for(int d=0;d<3;d++)for(int s=0;s<S;s++){a[s][d]=aa[d][s];X[s][d]=x[d][s];V[s][d]=v[d][s];}
  if(ret>0)return 1;
  double e=0,mx=0;for(int d=0;d<3;d++){double q=0;for(int j=0;j<S;j++){q+=L7[j]*aa[d][j];if(fabs(aa[d][j])>mx)mx=fabs(aa[d][j]);}if(fabs(q)>e)e=fabs(q);}
  if(P)for(int s=0;s<S;s++)for(int k=0;k<3*NB+3;k++)P[s][k]=PT[k*S+s];
  return e/mx;
}
static void dense(double u,double h,const double*x0,const double*v0,double al[S][3],double*x,double*v){
  for(int d=0;d<3;d++){double q=0,w=0,p=u;for(int m=0;m<S;m++){w+=al[m][d]*p/(m+1);q+=al[m][d]*p*u/((m+1)*(m+2));p*=u;}x[d]=x0[d]+h*(u*v0[d]+h*q);v[d]=v0[d]+h*w;}
}

// ---- star crossings: how close the line star -> asteroid passes to the Earth's centre
static int NST=0;static double*ST;            // per star: unit vector, its change per day, parallax (rad); epoch J1991.25
typedef struct{int id,star;double t,b,w[3],vw[3],dist;}Occ;
static Occ*OO;static long OCAP;static atomic_long NO;static double BMAX;
static void geo(double u,double t,double h,const double*x0,const double*v0,double al[S][3],double*D,double*W,double*e){
  double x[3],v[3],ev[3];dense(u,h,x0,v0,al,x,v);bodypv(5,t+u*h,e,ev);double r=0;for(int d=0;d<3;d++){D[d]=x[d]-e[d];r+=D[d]*D[d];}
  double tau=sqrt(r)/CL;for(int d=0;d<3;d++){D[d]-=v[d]*tau;W[d]=v[d]-ev[d];}}      // light time
static void sdir(int k,double t,const double*e,double*s){const double*q=ST+7*k;double dt=t+REF-2448349.0625,n=0;
  for(int d=0;d<3;d++){s[d]=q[d]+q[3+d]*dt-q[6]*e[d]/AU;n+=s[d]*s[d];}n=1/sqrt(n);for(int d=0;d<3;d++)s[d]*=n;}
static double ff(const double*D,const double*W,const double*s,double*w,double*vw){double a=0,b=0,f=0;for(int d=0;d<3;d++){a+=D[d]*s[d];b+=W[d]*s[d];}for(int d=0;d<3;d++){w[d]=D[d]-a*s[d];vw[d]=W[d]-b*s[d];f+=w[d]*vw[d];}return a>0?f:NAN;}
static void scan(int id,double t,double h,const double*x0,const double*v0,double al[S][3]){
  int N=(int)ceil(h);if(N<1)N=1;double D[40][3],W[40][3],e[40][3],m[3]={0,0,0};
  for(int i=0;i<=N;i++){geo((double)i/N,t,h,x0,v0,al,D[i],W[i],e[i]);double r=0;for(int d=0;d<3;d++)r+=D[i][d]*D[i][d];r=1/sqrt(r);for(int d=0;d<3;d++)m[d]+=D[i][d]*r;}
  double n=0;for(int d=0;d<3;d++)n+=m[d]*m[d];n=1/sqrt(n);for(int d=0;d<3;d++)m[d]*=n;double cm=1;
  for(int i=0;i<=N;i++){double r=0,c=0;for(int d=0;d<3;d++){r+=D[i][d]*D[i][d];c+=D[i][d]*m[d];}c/=sqrt(r);if(c<cm)cm=c;}
  double lim=cos(fmin(3.1,acos(fmax(-1,fmin(1,cm)))+0.01));
  for(int k=0;k<NST;k++){const double*q=ST+7*k;if(q[0]*m[0]+q[1]*m[1]+q[2]*m[2]<lim)continue;
    double fp=0,w[3],vw[3],s[3];for(int i=0;i<=N;i++){sdir(k,t+h*i/N,e[i],s);double f=ff(D[i],W[i],s,w,vw);
      if(i&&fp<0&&f>=0){double lo=(double)(i-1)/N,hi=(double)i/N,DD[3],WW[3],ee[3];for(int z=0;z<40;z++){double um=.5*(lo+hi);geo(um,t,h,x0,v0,al,DD,WW,ee);sdir(k,t+um*h,ee,s);if(ff(DD,WW,s,w,vw)<0)lo=um;else hi=um;}
        double b=sqrt(w[0]*w[0]+w[1]*w[1]+w[2]*w[2]);double tt=t+hi*h;
        if(b<BMAX&&tt>=TSTART){long o=atomic_fetch_add(&NO,1);if(o<OCAP){Occ*O=OO+o;O->id=id;O->star=k;O->t=tt+REF;O->b=b;O->dist=sqrt(DD[0]*DD[0]+DD[1]*DD[1]+DD[2]*DD[2]);memcpy(O->w,w,24);memcpy(O->vw,vw,24);}}}
      fp=f;}}}
static void one(int id,const double*s0,double t0,double t1,const double*A){
  double x[3],v[3],a[S][3],ap[S][3],X[S][3],V[S][3],P[S][3*NB+3];memcpy(x,s0,24);memcpy(v,s0+3,24);
  double t=t0,h=4,hp=0;int have=0;double g[3],PP[3*NB+3];
  // first bring the clock onto the table grid
  double tick=2.0;double k=ceil((t0-T0)/tick-1e-9);double tg=T0+k*tick;
  while(t<t1-1e-9){
    double hh;const double*tab=0;
    if(t<tg-1e-9){hh=fmin(h,tg-t);if(tg-t-hh<1e-7)hh=tg-t;}
    else{h=exp2(floor(log2(h)+1e-9));hh=h;if(hh>=tick){double n=(t-T0)/hh;while(hh>=tick&&fabs(n-round(n))>1e-6){hh/=2;n=(t-T0)/hh;}}
      if(hh>=tick-1e-12){int l=(int)round(log2(HMAX/hh));tab=TAB[l]+lround((t-T0)/hh)*S*(3*NB+3);}
      else {double nt=T0+(floor((t-T0)/tick+1e-9)+1)*tick;if(t+hh>nt-1e-7)hh=nt-t;}}
    if(FIN&&t+hh>t1){hh=t1-t;tab=0;}
    if(have){double r=hh/hp;int q=fabs(r-1)<1e-12?1:fabs(r-.5)<1e-12?0:fabs(r-2)<1e-12?2:-1;
      double M[S][S];double(*Q)[S]=M;if(q>=0)Q=PRED[q];else for(int i=0;i<S;i++){double u=1+c_[i]*r;for(int j=0;j<S;j++){double s=0,pw=1;for(int m=0;m<S;m++){s+=pw*Vi[m][j];pw*=u;}M[i][j]=s;}}
      if(r<=2.01)for(int i=0;i<S;i++)for(int d=0;d<3;d++){double s=0;for(int j=0;j<S;j++)s+=Q[i][j]*ap[j][d];a[i][d]=s;}
      else{ephem(t,PP);acc(PP,x,v,A,g);for(int i=0;i<S;i++)memcpy(a[i],g,24);}
    }else{ephem(t,PP);acc(PP,x,v,A,g);for(int i=0;i<S;i++)memcpy(a[i],g,24);}
    double e=step(t,hh,tab,x,v,A,a,X,V,P);
    if(e>EPS&&hh>1e-5){h=hh/2;have=have&&0;continue;}
    double xn[3],vn[3];for(int d=0;d<3;d++){double q=0,w=0;for(int j=0;j<S;j++){q+=bx[j]*a[j][d];w+=bv[j]*a[j][d];}xn[d]=x[d]+hh*(v[d]+hh*q);vn[d]=v[d]+hh*w;}
    if(NST&&t+hh>TSTART){double al[S][3];for(int n=0;n<S;n++)for(int d=0;d<3;d++){double s=0;for(int j=0;j<S;j++)s+=Vi[n][j]*a[j][d];al[n][d]=s;}scan(id,t,hh,x,v,al);}
    memcpy(x,xn,24);memcpy(v,vn,24);memcpy(ap,a,sizeof a);hp=hh;have=1;t+=hh;if(tab)t=T0+round((t-T0)/hh)*hh;
    if(e<EPS/300&&hh<HMAX)h=hh*2;else h=hh;
    if(t+h>t1+HMAX&&!FIN)break;
  }
  if(FIN){memcpy(FIN+6*id,x,24);memcpy(FIN+6*id+3,v,24);}
}
typedef struct{int n;const double*s,*t0,*A;double t1;atomic_int*next;}Job;
static void*work(void*p){Job*j=p;for(;;){int i=atomic_fetch_add(j->next,8);if(i>=j->n)break;for(int k=i;k<i+8&&k<j->n;k++)one(k,j->s+6*k,j->t0[k]-REF,j->t1-REF,j->A+3*k);}return 0;}
long run(int n,const double*s,const double*t0,const double*A,double tstart,double t1,double thr,double eps,int nth,Rec*out,long cap,double*fin){
  FIN=fin;OUT=out;CAP=cap;atomic_store(&NOUT,0);THR=thr;EPS=eps;TSTART=tstart-REF;atomic_int nx=0;Job j={n,s,t0,A,t1,&nx};pthread_t th[64];
  for(int i=0;i<nth;i++)pthread_create(th+i,0,work,&j);for(int i=0;i<nth;i++)pthread_join(th[i],0);return atomic_load(&NOUT);
}
void sunpv(double t,double*o){cheb(0,t-REF,o,o+3);}
void bodies(int b,double t,double*o){bodypv(b,t-REF,o,o+3);}

long occ(int n,const double*s,const double*t0,double tstart,double t1,int nst,double*st,double bmax,double eps,int nth,Occ*o,long cap){
  NST=nst;ST=st;OO=o;OCAP=cap;BMAX=bmax;atomic_store(&NO,0);double*A=calloc(3*n,8);Rec r[1];run(n,s,t0,A,tstart,t1,1.0,eps,nth,r,1,0);free(A);NST=0;return atomic_load(&NO);}
