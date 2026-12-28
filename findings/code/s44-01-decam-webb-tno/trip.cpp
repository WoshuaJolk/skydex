#include <cmath>
#include <vector>
#include <algorithm>
using namespace std;
struct Sky{double x,y;
 Sky operator+(Sky b)const{return {x+b.x,y+b.y};}
 Sky operator-(Sky b)const{return {x-b.x,y-b.y};}
 Sky operator*(double a)const{return {x*a,y*a};}
 double dot(Sky b)const{return x*b.x+y*b.y;}
 double cross(Sky b)const{return x*b.y-y*b.x;}
 double sq()const{return dot(*this);}
};
struct Sun{Sky xy;double z,t;};
struct Row{Sky xy;double mag;};
struct Tri{double i,j,k,Z,vr,err,w,lo,hi;};
constexpr double sec=206264.806247,gm=.00029631;
constexpr int n=512; // covers +/- 1.42 deg at 20 arcsec cells
constexpr double rad=20/sec;
static inline int cell(double x){return clamp(int(x/rad+n*.5),0,n-1);}
struct Grid{
 vector<int> next;vector<int> first;
 Grid(Row* m,int N):next(N),first(n*n,-1){
  for(int i=0;i<N;i++){int k=cell(m[i].xy.y)*n+cell(m[i].xy.x);next[i]=first[k];first[k]=i;}
 }
};
extern "C" int triples(Sun*s,Row*A,int na,Row*B,int nb,Row*C,int nc,Tri*out,int maxhits,double zmin,double zmax,double mdiff,double tol){
 Grid g(B,nb);
 int nr=0;
 Sun a=s[0],b=s[1],c=s[2];
 double T=c.t-a.t;
 if(T<2||T>90)return 0;
 // Approximate light-time correction for observed time spacing.
 double k=(b.t-a.t+(b.z-a.z)/173.14463267)/(T+(c.z-a.z)/173.14463267);
 double u=1-k;
 double dz=c.z-a.z,sz=u*a.z+k*c.z-b.z;
 Sky so=c.xy-a.xy,sp=a.xy*u+c.xy*k-b.xy;
 for(int i=0;i<na;i++)for(int l=0;l<nc;l++){
   double x=A[i].mag,y=C[l].mag;
   if(abs(x-y)>mdiff)continue;
   Sky v=A[i].xy,w=C[l].xy,d=w-v;
   double d2=d.sq();
   if(d2<16/(sec*sec))continue;
   Sky p=so-(v*k+w*u)*dz;
   // Maximum (tangential) speed is bounded at each possible line-of-sight distance.
   double xv=p.dot(d);double perp=p.cross(d);
   double margin=.0059*T+zmax*tol*1.5/sec;
   double delta=margin*margin*d2-perp*perp;
   if(delta<0)continue;
   double lo=max(zmin,(-xv-sqrt(delta))/d2),hi=min(zmax,(-xv+sqrt(delta))/d2);
   if(!(hi>lo))continue;
   double vmax=1.1*sqrt(2*gm/max(18.,lo-1.8));
   margin=vmax*T*1.05+hi*tol*1.5/sec;
   delta=margin*margin*d2-perp*perp;
   if(delta<0)continue;
   lo=max(lo,(-xv-sqrt(delta))/d2);hi=min(hi,(-xv+sqrt(delta))/d2);
   if(!(hi>lo))continue;
   Sky mid=v*u+w*k;
   Sky L=sp-mid*sz-d*(k*u*dz),R=d*(k*u*T);
   double extra=tol*1.1/sec+sqrt(R.sq())*vmax/(lo+sz)+gm*.5*T*T*k*u/(lo*pow(lo-1.5,3))*1.2;
   Sky m0=mid+L*(1/(lo+sz)),m1=mid+L*(1/(hi+sz));
   int xmin=cell(min(m0.x,m1.x)-extra),xmax=cell(max(m0.x,m1.x)+extra);
   int ymin=cell(min(m0.y,m1.y)-extra),ymax=cell(max(m0.y,m1.y)+extra);
   for(int by=ymin;by<=ymax;by++)for(int bx=xmin;bx<=xmax;bx++)for(int j=g.first[by*n+bx];j>=0;j=g.next[j]){
     double m=B[j].mag;
     if(abs(m-x)>mdiff||abs(m-y)>mdiff)continue;
     Sky D=B[j].xy-mid;
     double D2=D.sq()+1.e-24;double z0=clamp(D.dot(L)/D2-sz,lo,hi);
     if((L*(1/(z0+sz))-D).sq()>extra*extra)continue;
     double best=tol;Tri q{};
     // Profile the radial speed, refining the curvature from heliocentric acceleration.
     int nk=max(3,min(96,int(2.6*sqrt(R.sq())*vmax*sec/lo/tol)+1));
     for(int r=-nk;r<=nk;r++){
        double vr=(r*vmax)/nk;
        Sky L0=L+R*vr;
        double Z=clamp(D.dot(L0)/D2-sz,lo,hi);
        double h=Z+sz+b.z;
        double grav=gm*.5*T*T*k*u/(h*h*h);
        Sky corr=L0+(b.xy-B[j].xy*b.z)*grav;
        Z=clamp(D.dot(corr)/D2-sz,lo,hi);
        Sky tv=p+d*Z+(v*k+w*u)*(vr*T);
        double frac=(tv.sq()/(T*T)+vr*vr)*(Z+sz+b.z)/(2*gm);
        if(frac>1.26)continue;
        double err=sqrt((corr*(1/(Z+sz))-D).sq())*sec;
        if(err<best){best=err;q={double(i),double(j),double(l),Z,vr,err,frac,lo,hi};}
     }
     if(best<tol){
       if(nr>=maxhits)return -1;
       out[nr++]=q;
     }
   }
 }
 return nr;
}
