// Tempered DE search: star + hidden body m2 (inner orbit) + hidden body m3 (outer orbit), hierarchical, stability required. Linear terms solved exactly.
// 12 parameters: lnP,e,phase,om,cosi,Om for inner then outer (phase and angles in turns)
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#include <stdint.h>
#define NP 12
#define NW 40
static uint64_t S[2];static inline uint64_t rot(uint64_t x,int k){return x<<k|x>>(64-k);}
static inline double U(){uint64_t a=S[0],b=S[1],r=a+b;b^=a;S[0]=rot(a,24)^b^(b<<16);S[1]=rot(b,37);return (r>>11)*0x1p-53;}
static double Gs(){return sqrt(-2*log(1-U()))*cos(2*M_PI*U());}
static int nd,nv,no;static double Y[400],w[400],er[400],s[400],c[400],pf[400],vy[200],v[200],ve[200],ot[60],oE[60],oN[60],eE[60],eN[60],M1=.95,M2,M3,bias=0;
static double K(double M,double e){M-=2*M_PI*floor(M/(2*M_PI)+.5);double E=e>.8?(M<0?-M_PI:M_PI):M+e*sin(M);for(int k=0;k<60;k++){double d=(E-e*sin(E)-M)/(1-e*cos(E));E-=d;if(fabs(d)<1e-9)break;}return E;}
typedef struct{double P,e,ph,A,B,F,G,q,kk,co,so;}Orb;
static Orb mk(const double*p,double mi,double mo){Orb o;o.P=exp(p[0]);o.e=p[1];o.ph=p[2];double ci=p[4],si=sqrt(1-ci*ci),a=mo*pow(o.P/(mi+mo),2./3);o.q=sqrt(1-o.e*o.e);o.co=cos(2*M_PI*p[3]);o.so=sin(2*M_PI*p[3]);double cO=cos(2*M_PI*p[5]),sO=sin(2*M_PI*p[5]);
 o.A=a*(o.co*cO-o.so*sO*ci);o.B=a*(o.co*sO+o.so*cO*ci);o.F=a*(-o.so*cO-o.co*sO*ci)*o.q;o.G=a*(-o.so*sO+o.co*cO*ci)*o.q;o.kk=4.740470*si*2*M_PI*a/o.P;return o;}
static inline void at(const Orb*o,double t,double*E_,double*N_,double*V){double E=K(2*M_PI*(o->ph+t/o->P),o->e),sE=sin(E),cE=cos(E),x=cE-o->e;*E_+=o->B*x+o->G*sE;*N_+=o->A*x+o->F*sE;*V+=o->kk/(1-o->e*cE)*(-o->so*sE+o->co*o->q*cE);}
static double stab(const double*p){double a1=cbrt((M1+M2)*exp(2*p[0])),a2=cbrt((M1+M2+M3)*exp(2*p[6]));return a2*(1-p[7])/a1/(2.8*pow((1+M3/(M1+M2))*(1+p[7])/sqrt(1-p[7]),.4));}
static double chi(const double*p){Orb a=mk(p,M1,M2),b=mk(p+6,M1+M2,M3);double N[6][7];memset(N,0,sizeof N);double rr=0;
#define ADD(h,L) for(int j=0;j<L;j++){for(int k=j;k<L;k++)N[j][k]+=h[j]*h[k];N[j][6]+=h[j]*h[6];}rr+=h[6]*h[6];
 for(int i=0;i<nd;i++){double e=0,n=0,z=0;at(&a,Y[i],&e,&n,&z);at(&b,Y[i],&e,&n,&z);double W=1/er[i],h[7]={s[i]*W,c[i]*W,Y[i]*s[i]*W,Y[i]*c[i]*W,(pf[i]+e*s[i]+n*c[i])*W,0,(w[i]-bias*(e*s[i]+n*c[i]))*W};ADD(h,5)}
 for(int i=0;i<nv;i++){double e=0,n=0,z=0;at(&a,vy[i],&e,&n,&z);at(&b,vy[i],&e,&n,&z);double W=1/ve[i],d=(v[i]-z)*W;N[5][5]+=W*W;N[5][6]+=W*d;rr+=d*d;}
 for(int i=0;i<no;i++){double e=0,n=0,z=0;at(&a,ot[i],&e,&n,&z);at(&b,ot[i],&e,&n,&z);double W=1/eE[i],X=1/eN[i],h[7]={W,0,ot[i]*W,0,e*W,0,(oE[i]-bias*e)*W},g[7]={0,X,0,ot[i]*X,n*X,0,(oN[i]-bias*n)*X};ADD(h,5)ADD(g,5)}
 double L[6][6],u[6];for(int j=0;j<6;j++){double t=N[j][j];for(int k=0;k<j;k++)t-=L[j][k]*L[j][k];if(!(t>0))return 1e300;L[j][j]=sqrt(t);for(int i=j+1;i<6;i++){double q=N[j][i];for(int k=0;k<j;k++)q-=L[i][k]*L[j][k];L[i][j]=q/L[j][j];}double q=N[j][6];for(int k=0;k<j;k++)q-=L[j][k]*u[k];u[j]=q/L[j][j];rr-=u[j]*u[j];}
 return rr;}
static int bad(const double*p){return !(p[0]>log(4.5)&&p[0]<log(400)&&p[1]>=0&&p[1]<.95&&fabs(p[4])<1&&p[6]>log(15)&&p[6]<log(3000)&&p[7]>=0&&p[7]<.95&&fabs(p[10])<1&&stab(p)>1);}
int main(int n,char**a){// data starts m2 m3 seed steps nT Tmax
 FILE*f=fopen(a[1],"r");fscanf(f,"%d %d %d",&nd,&nv,&no);for(int i=0;i<nd;i++)fscanf(f,"%lf%lf%lf%lf%lf%lf",Y+i,w+i,er+i,s+i,c+i,pf+i);for(int i=0;i<nv;i++)fscanf(f,"%lf%lf%lf",vy+i,v+i,ve+i);for(int i=0;i<no;i++)fscanf(f,"%lf%lf%lf%lf%lf",ot+i,oE+i,oN+i,eE+i,eN+i);fclose(f);
 static double st[400][6];int ns=0;f=fopen(a[2],"r");while(ns<400&&fscanf(f,"%lf%lf%lf%lf%lf%lf",st[ns],st[ns]+1,st[ns]+2,st[ns]+3,st[ns]+4,st[ns]+5)==6)ns++;fclose(f);
 M2=atof(a[3]);M3=atof(a[4]);S[0]=atoi(a[5])*0x9E3779B97F4A7C15ull+1;S[1]=88172645463325252ull;for(int i=0;i<50;i++)U();long NS=atol(a[6]);int nT=atoi(a[7]);double Tm=atof(a[8]);if(n>9)bias=atof(a[9]);
 static double X[40][NW][NP],l[40][NW];double be[40],B[NP],bc=1e300;for(int t=0;t<nT;t++)be[t]=pow(Tm,-(double)t/(nT-1));
 for(int t=0;t<nT;t++)for(int k=0;k<NW;k++){l[t][k]=1e300;for(int r=0;r<300;r++){double p[NP];memcpy(p,st[(int)(U()*ns)],48);p[6]=log(30)+U()*log(50);p[7]=U()*.7;p[8]=U();p[9]=U();p[10]=2*U()-1;p[11]=U();if(bad(p))continue;double q=chi(p);if(q<l[t][k]){l[t][k]=q;memcpy(X[t][k],p,sizeof p);}}}
 double sc[NP]={.1,.05,.03,.05,.1,.05,.3,.1,.1,.1,.2,.1};
 for(long g=0;g<NS;g++){for(int t=0;t<nT;t++)for(int k=0;k<NW;k++){double p[NP];memcpy(p,X[t][k],sizeof p);
   if(U()<.8){int i,j;do i=U()*NW;while(i==k);do j=U()*NW;while(j==k||j==i);double G=U()<.12?1:2.38/sqrt(2*NP)*(.2+1.1*U());int sub=U()*3;for(int m=0;m<NP;m++){if((sub==1&&m>5)||(sub==2&&m<6))continue;double d=X[t][i][m]-X[t][j][m];int r=m%6;if(r==2||r==3||r==5)d-=floor(d+.5);p[m]+=G*d+1e-6*Gs();}}
   else {int m=U()*NP;p[m]+=sc[m]*Gs()*pow(10,-4*U());if(U()<.4){m=U()*NP;p[m]+=sc[m]*Gs()*pow(10,-4*U());}if(U()<.05){p[9]+=.5;p[11]+=.5;}}
   if(bad(p))continue;double q=chi(p);if(log(1-U())<-.5*be[t]*(q-l[t][k])){memcpy(X[t][k],p,sizeof p);l[t][k]=q;if(q<bc){bc=q;memcpy(B,p,sizeof p);}}}
  for(int t=nT-1;t>0;t--)for(int k=0;k<NW;k++){int j=U()*NW;if(log(1-U())<-.5*(be[t]-be[t-1])*(l[t-1][j]-l[t][k])){double b[NP];memcpy(b,X[t][k],sizeof b);memcpy(X[t][k],X[t-1][j],sizeof b);memcpy(X[t-1][j],b,sizeof b);double q=l[t][k];l[t][k]=l[t-1][j];l[t-1][j]=q;}}}
 // greedy polish
 double h=1;for(int r=0;r<400000;r++){double p[NP];memcpy(p,B,sizeof p);for(int m=0;m<NP;m++)if(U()<.4)p[m]+=sc[m]*Gs()*pow(10,-1-5*U());if(bad(p))continue;double q=chi(p);if(q<bc){bc=q;memcpy(B,p,sizeof p);}}
 printf("%.3f",bc);for(int m=0;m<NP;m++)printf(" %.8g",B[m]);printf(" stab %.3f\n",stab(B));}
