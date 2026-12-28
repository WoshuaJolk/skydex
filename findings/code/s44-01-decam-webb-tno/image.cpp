#include <cmath>
#include <algorithm>
#include <cstdint>
// Polynomial map and Keys bicubic interpolation, target grid to reference.
static inline float val(const float *p,float f){
 auto a=(p[1]-p[-1])*0.5f;
 auto b=p[-1]-2.5f*p[0]+2.0f*p[1]-0.5f*p[2];
 auto c=(p[2]-p[-1])*0.5f+1.5f*(p[0]-p[1]);
 return p[0]+f*(a+f*(b+c*f));
}
static inline double map1(const double *p,double x,double y){
 return p[0]+x*(p[1]+x*(p[3]+x*p[6]+y*p[7])+y*(p[4]+y*p[8]))+y*(p[2]+y*(p[5]+y*p[9]));
}
extern "C" void resample(int H,int W,float* im,double* coeff,float* out){
 for(int y=0;y<H;y++)for(int x=0;x<W;x++){
    double u=(x-1024.)/1024.,v=(y-2048.)/2048.;
    double a=x+map1(coeff,u,v),b=y+map1(coeff+10,u,v);
    int j=int(a),i=int(b);
    if(j<1||i<1||j>W-3||i>H-3){out[y*W+x]=NAN;continue;}
    float s[4];
    for(int k=0;k<4;k++)s[k]=val(im+(i+k-1)*W+j,float(a-j));
    out[y*W+x]=val(s+1,float(b-i));
 }
}
extern "C" void combine(int H,int W,int step,int n,float* tpl,float* sci,float* out,int* shift,float* coef){
 int nc=(W+step-1)/step;
 for(int y=4;y<H-4;y++)for(int ix=0;ix<nc;ix++){
   auto v=coef+((y/step)*nc+ix)*(n+1);
   int start=y*W+std::max(4,ix*step),end=y*W+std::min(W-4,(ix+1)*step);
   for(int i=start;i<end;i++) out[i]=sci[i]-v[n];
   for(int j=0;j<n;j++){
    auto p=tpl+shift[j];
    for(int i=start;i<end;i++)out[i]-=v[j]*p[i];
   }
 }
}
extern "C" int extrema(int H,int W,float* img,float* ref,float sigma,float scale,float floor,float cutoff,int nmax,int* output){
 int n=0;
 for(int i=16*W;i<(H-16)*W;i++){
    float x=img[i],m=std::abs(x);
    if(!(m>sigma*cutoff))continue;
    if(i%W<16||i%W>W-17)continue;
    float b=std::abs(ref[i]);
    if(!(m*m>cutoff*cutoff*(sigma*sigma+scale*b+floor*floor*b*b))) continue;
    bool ok=true;
    for(int y=-2;y<=2&&ok;y++)for(int j=-2;j<=2;j++)
      if((y||j)&&!(std::abs(img[i+y*W+j])<m)){ok=false;break;}
    if(ok){if(n>=nmax)return n;output[n++]=i;}
 }
 return n;
}
// Iterative windowed centroid of isolated peaks for registration.
extern "C" int centers(int H,int W,float* im,float floor,float stddev,int nmax,double* output){
 int n=0;
 const float inv=-0.5f/(stddev*stddev);
 for(int i=16*W;i<(H-16)*W;i++){
    float p=im[i];
    if(!(p>floor&&p<21000))continue;
    int x=i%W,y=i/W;
    if(x<16||x>W-17)continue;
    bool ok=true;
    for(int k=-2;k<=2&&ok;k++)for(int j=-2;j<=2;j++)
      if((k||j)&&!(im[i+k*W+j]<p)){ok=false;break;}
    if(!ok||im[i-W]+im[i+W]+im[i-1]+im[i+1]<2.25*p)continue;
    float a=0,b=0,s=0;
    for(int r=0;r<5;r++){
      float sx=0,sy=0,wx[13],wy[13];
      for(int k=-6;k<=6;k++){wx[k+6]=expf((k-a)*(k-a)*inv);wy[k+6]=expf((k-b)*(k-b)*inv);}
      s=0;
      for(int k=-6;k<=6;k++)for(int j=-6;j<=6;j++){
          float z=im[i+k*W+j]*wx[j+6]*wy[k+6];
          sx+=j*z;sy+=k*z;s+=z;
      }
      if(s<p*2.f){ok=false;break;}
      float ax=(sx/s-a)*1.6f,by=(sy/s-b)*1.6f;
      a+=ax;b+=by;
      if(!(std::abs(a)<1.25&&std::abs(b)<1.25)){ok=false;break;}
      if(ax*ax+by*by<1.e-6)break;
    }
    if(!ok)continue;
    if(n>=nmax)return n;
    output[3*n]=x+double(a);output[3*n+1]=y+double(b);output[3*n+2]=s;n++;
 }
 return n;
}
