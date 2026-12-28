#include <algorithm>
#include <cmath>
#include <cstdint>
#include <cstdlib>
inline float bilinear(const int8_t* im, const int nx, const int ny, const float x, const float y) {
    if (!(x>=0 && x<nx-1 && y>=0 && y<ny-1)) return -128.f;
    const int u=(int)x,v=(int)y;
    const float a=x-u,b=y-v;
    const int8_t* ico=im+(v*nx+u);
    const float p=ico[0],q=ico[1],r=ico[nx],s=ico[nx+1];
    if (std::min(std::min(p,q),std::min(r,s))<-126.f) return -128.f;
    const float t=p+(q-p)*a;
    return (t + (r+(s-r)*a-t)*b)*.1f;
}
extern "C" void score(const int n,const int nf,const int nc, const int mindates,
    const float minw, const float kclip, const float dclip,
    const float* p,const float* frames,const int8_t** im,const float* shift,float* output) {
    if (nc>64 || nc<1) return;
    for(int i=0;i<n;++i) {
        float num[64]={},den[64]={},u[64]={},v[64]={};int days[64]={};
        const float* xyz=p+i*6;
        for (int j=0;j<nf;++j) {
            const float* par=frames+j*18;
            const float* s=shift+j*2*nc;
            float x=par[0],y=par[1];
            for (int a=0;a<6;++a) { x+=xyz[a]*par[2*a+2];y+=xyz[a]*par[2*a+3];}
            const int nx=(int)par[14],ny=(int)par[15];
            const float w=par[16];
            for (int l=0;l<nc;++l) {
                float z=bilinear(im[j],nx,ny,x+s[2*l],y+s[2*l+1]);
                if (z>-20.f) {
                    u[l]+=w*std::max(-kclip,std::min(kclip,z));v[l]+=w*w;
                }
            }
            if(par[17]>.5f) {
                for(int l=0;l<nc;++l) {
                    if (v[l]>0) {
                       const float d=dclip*std::sqrt(v[l]);
                       num[l]+=std::max(-d,std::min(d,u[l]));den[l]+=v[l];days[l]+=1;
                       u[l]=v[l]=0.f;
                    }
                }
            }
        }
        for(int l=0;l<nc;++l) {
            output[i*nc+l] = days[l]>=mindates && den[l]>=minw ? num[l]/std::sqrt(den[l]):-99.f;
        }
    }
}
