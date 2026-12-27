/* Called by rebound after every step. Keeps orbital angles over time and the true distance of every requested pair.
   Extra force: slow change of orbit size (sunlight push) and the main relativity term. Units AU, yr, Msun. */
#include <math.h>
#include "rebound.h"
int NACT,NT; double *dadt;            /* per test particle, AU/yr (forward in time) */
int NP; int *pa,*pb; double *dmin,*tmin,*vmin; int NB; double BW; float *bd; float *bv; /* per pair and time bin: least distance and speed there */
double OUTDT; int NOUT; double *El; double *Tout; static int iout; static double GMs=39.476926421373;
void setup(int nact,int nt,double*da,int np,int*a,int*b,double*d,double*t,double*v,int nb,double bw,float*bbd,float*bbv,double od,int no,double*el,double*to){NACT=nact;NT=nt;dadt=da;NP=np;pa=a;pb=b;dmin=d;tmin=t;vmin=v;NB=nb;BW=bw;bd=bbd;bv=bbv;OUTDT=od;NOUT=no;El=el;Tout=to;iout=0;}
void force(struct reb_simulation* r){ struct reb_particle*p=r->particles; struct reb_particle s=p[0]; const double c2=63241.077*63241.077, gr=6*GMs*GMs/c2;
  for(int k=0;k<NT;k++){ struct reb_particle*q=p+NACT+k; double x=q->x-s.x,y=q->y-s.y,z=q->z-s.z,r2=x*x+y*y+z*z,g=-gr/(r2*r2); q->ax+=g*x;q->ay+=g*y;q->az+=g*z;
    if(dadt[k]!=0){double u=q->vx-s.vx,v=q->vy-s.vy,w=q->vz-s.vz,v2=u*u+v*v+w*w,a=1/(2/sqrt(r2)-v2/GMs),f=dadt[k]*GMs/(2*a*a*v2); q->ax+=f*u;q->ay+=f*v;q->az+=f*w;} } }
void beat(struct reb_simulation* r){ struct reb_particle*p=r->particles; double t=r->t,at=fabs(t); int b=(int)(at/BW); 
  for(int k=0;k<NP;k++){ struct reb_particle*A=p+NACT+pa[k],*B=p+NACT+pb[k]; double x=A->x-B->x,y=A->y-B->y,z=A->z-B->z,d=x*x+y*y+z*z; 
    if(b<NB && d<bd[(long)k*NB+b]){bd[(long)k*NB+b]=d; double u=A->vx-B->vx,v=A->vy-B->vy,w=A->vz-B->vz,s=u*u+v*v+w*w; bv[(long)k*NB+b]=s; if(d<dmin[k]){dmin[k]=d;tmin[k]=t;vmin[k]=s;}} }
  if(iout<NOUT && at>=iout*OUTDT-1e-9){ struct reb_particle s=p[0]; Tout[iout]=t;
    for(int k=0;k<NT;k++){ struct reb_particle*q=p+NACT+k; double x=q->x-s.x,y=q->y-s.y,z=q->z-s.z,u=q->vx-s.vx,v=q->vy-s.vy,w=q->vz-s.vz,R=sqrt(x*x+y*y+z*z),v2=u*u+v*v+w*w,a=1/(2/R-v2/GMs),hx=y*w-z*v,hy=z*u-x*w,hz=x*v-y*u,h=sqrt(hx*hx+hy*hy+hz*hz),ex=(v*hz-w*hy)/GMs-x/R,ey=(w*hx-u*hz)/GMs-y/R,ez=(u*hy-v*hx)/GMs-z/R,e=sqrt(ex*ex+ey*ey+ez*ez),I=acos(hz/h),O=atan2(hx,-hy),cx=cos(O),cy=sin(O),om=atan2((ez*h - 0)/ (sin(I)*h), ex*cx+ey*cy),E=atan2((x*u+y*v+z*w)/sqrt(GMs*a),1-R/a),M=E-e*sin(E); double*o=El+((long)iout*NT+k)*6; o[0]=a;o[1]=e;o[2]=I;o[3]=O;o[4]=O+om;o[5]=O+om+M; }
    iout++; } }
