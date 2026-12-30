// Integer shift-and-stack search for equally spaced dither triplets.
// Streams 4 standardized, winsorized filter maps per velocity without forming a data cube.
#include <stdint.h>
#include <math.h>
#include <vector>
#include <algorithm>
#include <cstring>
#include <immintrin.h>
using namespace std;
static inline float quantile(vector<float> &s,double p){
    size_t i=size_t((s.size()-1)*p);
    nth_element(s.begin(),s.begin()+i,s.end());return s[i];
}
struct Trail{
    int o[9]={};float a[9]={};int m=0;
    void set(int n,int dx,int dy,float fraction) {
        // Average samples over one exposure. Nearest-pixel kernel with symmetry.
        int r=max(0,min(4,int(round(sqrt(float(dx*dx+dy*dy))*fraction/2.f))));
        for(int j=-r;j<=r;j++) {
            double p=double(j)/(2*r+1)*fraction;
            int k=round(p*dx)+n*int(round(p*dy));
            int i=0;for(;i<m&&o[i]!=k;i++){}
            if(i==m)o[m++]=k;
            a[i]+=1.f/(2*r+1);
        }
    }
};
template<int M>
static inline void trail(const float* __restrict__ s,float* __restrict__ v, int lo,int hi,Trail& q){
    for(int i=lo;i<hi;i++){
        float f=0;
        #pragma GCC unroll 9
        for(int j=0;j<M;j++)f+=q.a[j]*s[i+q.o[j]];
        v[i]=f;
    }
}
static inline void compress(float * __restrict__ a,int8_t * __restrict__ s,int n,float mu,float f,float cap){
    // Use 10 integer bins for one sigma.
    for(int i=0;i<n;i++){
        float b=(a[i]-mu)*f;
        s[i]=(int8_t)nearbyintf(max(-cap,min(cap,b)));
    }
}
static int group(int n,const float * __restrict__ raw,int8_t* __restrict__ out,int dx,int dy, int pad, float fraction,float cap, vector<float>& t, vector<float>& b, float *diag) {
    int n2=n*n;
    int delta=dx+n*dy;
    int border=(max(abs(dx),abs(dy))+1)*n;
    int lo=pad*n,hi=n2-lo;
    for(int i=border;i<n2-border;i++) t[i]=raw[i-delta]+raw[n2+i]+raw[n2*2+i+delta];
    Trail q;q.set(n,dx,dy,fraction);
    switch(q.m){
        case 1: swap(t,b);break;
        case 3: trail<3>(t.data(),b.data(),lo,hi,q);break;
        case 5: trail<5>(t.data(),b.data(),lo,hi,q);break;
        case 7: trail<7>(t.data(),b.data(),lo,hi,q);break;
        case 9: trail<9>(t.data(),b.data(),lo,hi,q);break;
        default:return -1;
    }
    vector<float> sample;
    for(int j=lo+pad;j<hi;j+=211)if(fabs(b[j])>1e-12&&j%n>pad&&j%n<n-pad)sample.push_back(b[j]);
    if(sample.size()<300){memset(out,0,n2);diag[0]=diag[1]=0;return 0;}
    float mu=quantile(sample,.5);
    float sd=(quantile(sample,.8413447)-quantile(sample,.1586553))*.5f;
    diag[0]=mu;diag[1]=sd;
    if(sd<1.e-6){memset(out,0,n2);return 0;}
    compress(b.data()+lo,out+lo,hi-lo,mu,10.f/sd,cap);
    return 1;
}
extern "C" int search14(const float *raw,int n,int *orders,int count,float fraction,int threshold,int min3,int cap,int *results,int maxout,float *diag,int *stats) {
    int n2=n*n;
    vector<int8_t> planes(n2*4);
    vector<float> a(n2),b(n2);
    int written=0;
    int x0=-999,y0=-999;
    for(int j=0;j<count;j++){
        const int *p=orders+10*j;
        int u=p[0],v=p[1];
        int pad=3+int(ceil(max(abs(u),abs(v))*(1.+fraction*.5)));
        if(x0!=u||y0!=v){
            for(int m=0;m<4;m++){
                int present=group(n,raw+m*3*n2,planes.data()+m*n2,u,v,pad,fraction,cap,a,b,diag+8*j+2*m);
                if(present<0)return -2;
            }
            x0=u;y0=v;
        }else memcpy(diag+8*j,diag+8*(j-1),8*sizeof(float));
        int off[4]={};
        int xl=pad,xr=n-pad,yl=pad,yr=n-pad;
        for(int k=0;k<4;k++){
            int dx=p[2+2*k],dy=p[3+2*k];
            off[k]=k*n2+dx+n*dy;
            xl=max(xl,pad-dx);xr=min(xr,n-pad-dx);
            yl=max(yl,pad-dy);yr=min(yr,n-pad-dy);
        }
        if(xr<=xl||yr<=yl)continue;
        stats[2*j]=(xr-xl)*(yr-yl);
        for(int y=yl;y<yr;y++){
            for(int x=xl;x<xr;x+=16){
                auto *ptr=planes.data()+n*y+x;
                const __m256i A=_mm256_cvtepi8_epi16(_mm_loadu_si128((const __m128i*)(ptr+off[0])));
                const __m256i B=_mm256_cvtepi8_epi16(_mm_loadu_si128((const __m128i*)(ptr+off[1])));
                const __m256i C=_mm256_cvtepi8_epi16(_mm_loadu_si128((const __m128i*)(ptr+off[2])));
                const __m256i D=_mm256_cvtepi8_epi16(_mm_loadu_si128((const __m128i*)(ptr+off[3])));
                __m256i sum=_mm256_add_epi16(_mm256_add_epi16(A,B),_mm256_add_epi16(C,D));
                unsigned int mask=_mm256_movemask_epi8(_mm256_cmpgt_epi16(sum,_mm256_set1_epi16(threshold-1)))&0x55555555U;
                while(mask){
                    int bit=__builtin_ctz(mask);mask&=mask-1;
                    int xx=x+bit/2;if(xx>=xr)continue;
                    int s[4],cnt=0,score=0;
                    for(int k=0;k<4;k++){
                        int d=ptr[off[k]+bit/2];s[k]=d;score+=d;cnt+=d>=min3;
                    }
                    if(cnt<3)continue;
                    stats[2*j+1]++;
                    if(written>=maxout)return -3;
                    int *r=results+8*written++;
                    r[0]=j;r[1]=xx;r[2]=y;r[3]=score;
                    for(int k=0;k<4;k++)r[4+k]=s[k];
                }
            }
        }
    }
    return written;
}
