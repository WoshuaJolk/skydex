// Barycentric test particle, fixed-step RK4, cubic Hermite interpolation and iterative light time.
#include <cmath>
#include <vector>
#include <algorithm>
using namespace std;
struct R{
 double x,y,z;
 R operator+(R a) const{return {x+a.x,y+a.y,z+a.z};}
 R operator-(R a) const{return {x-a.x,y-a.y,z-a.z};}
 R operator*(double k) const{return {x*k,y*k,z*k};}
 double dot(R a)const{return x*a.x+y*a.y+z*a.z;}
 double len()const{return sqrt(dot(*this));}
};
extern "C" void integrate(R*st, double step, int lo,int hi, R* planets, double *gm,int n,double *time,R*obs,R*out){
 vector<R>x(hi-lo+1),v(hi-lo+1);
 x[-lo]=st[0];v[-lo]=st[1];
 auto acc=[&](R p,int j){R t{};for(int k=0;k<9;++k){
 R a=planets[j*9+k]-p;double d=a.len();t=t+a*(gm[k]/(d*d*d));
 }return t;};
 for(int sign:{-1,1}){
  double h=sign*step;
  for(int i=-lo;i+sign>=0&&i+sign<=hi-lo;i+=sign){
   R a=acc(x[i],2*i);
   R b=acc(x[i]+v[i]*(h/2)+a*(h*h/8),2*i+sign);
   R c=acc(x[i]+v[i]*h+b*(h*h/2),2*(i+sign));
   x[i+sign]=x[i]+v[i]*h+(a+b*2)*(h*h/6);
   v[i+sign]=v[i]+(a+b*4+c)*(h/6);
  }
 }
 for(int i=0;i<n;++i){
  double t=time[i];R p{};
  for(int h=0;h<4;h++){
   double w=t/step-lo;
   int k=clamp(int(floor(w)),0,hi-lo-1);
   double f=w-k,g=1-f;
   p=x[k]*(g*g*(1+2*f))+x[k+1]*(f*f*(1+2*g))+v[k]*(step*g*g*f)-v[k+1]*(step*f*f*g)-obs[i];
   t=time[i]-p.len()/173.14463267;
  }
  out[i]=p*(1/p.len());
 }
}
