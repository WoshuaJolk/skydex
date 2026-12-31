#!/usr/bin/env python3
"""HIP 98645: how often do the star's own dips line up by chance as strongly as the real signal (10.53 sigma)? Same test as the 'copies' of blind_search.py (all sectors shifted against each other by random times, the dips
kept, a single dip counts for at most 5 sigma), but about a million shifts instead of 40. To be fast enough it only looks at periods that join two dips of 4.3 sigma or more, and only if the dips of 3 sigma or more on that
clock, divided by the root of the number of moments with data (at least half the average number), come within 1.5 sigma of the goal; then a coarse look (within 1.5 sigma again), then the complete one.
This is valid for strengths well above the noise. Check: the strongest of the 40 copies of the complete search come out the same (python3 lineup.py cpu).
The limit was fixed before the run: 95 % upper limit of the chance x 15,000 stars searched must be 0.1 or less.
usage: first blind_search_gpu.py (leaves blind_noise.pkl), then python3 lineup.py [cpu]          needs numpy, scipy, cupy and an NVIDIA card; about a minute"""
import os
import sys,json,pickle,time,numpy as np
sys.argv=[sys.argv[0],os.path.dirname(os.path.abspath(__file__)),'10.53','4','55','cpu' if 'cpu' in sys.argv[1:] else 'card']          # folder, strength, millions of shifts at most, seconds, part
if len(sys.argv)<6 or sys.argv[5]!='cpu': import cupy as cp
D0=sys.argv[1].rstrip('/')+'/'; S0=float(sys.argv[2]); M=float(sys.argv[3]) if len(sys.argv)>3 else 1.; DT=1/144.; CAP=5.
k,S=pickle.load(open(D0+'blind_noise.pkl','rb')); src=open(D0+'blind_search.py',encoding='utf8').read(); SEED=int(src.split('default_rng(')[1].split(')')[0]); LN=sorted(S[0]['stat'].keys()); K=len(S); f0=min(s['first'] for s in S)
first=np.array([s['first']-f0 for s in S],np.int64); size=np.array([s['size'] for s in S],np.int64); mx=size.max(); N=np.zeros((K,len(LN),mx)); D=np.zeros((K,len(LN),mx))
for i,s in enumerate(S):
    for j,m in enumerate(LN): a,b=np.asarray(s['stat'][m][0],float),np.asarray(s['stat'][m][1],float); lim=CAP*np.sqrt(b); N[i,j,:len(a)]=np.clip(a,-lim,lim); D[i,j,:len(b)]=b
et,ez,es=[],[],[]
for i in range(K):
    z=np.where(D[i]>0,N[i]/np.sqrt(np.maximum(D[i],1e-30)),0).max(0)
    while z.max()>=3.: j=int(z.argmax()); et.append((first[i]+j+.5)*DT); ez.append(z[j]); es.append(i); z[max(0,j-30):j+31]=0
et,ez,es=map(np.array,(et,ez,es)); o=np.argsort(-ez); et,ez,es=et[o],ez[o],es[o]

SRC=r"""
__device__ float full(double T,double P,const double* sh,const int* first,const int* size,const float* N,const float* D,int K,int L,int mx,int dm,int qs){
  float best=0; const double DT=1.0/144;
  for(int m=0;m<L;m++) for(int dp=-dm;dp<=dm;dp++){ double p=P+dp*.03*P/1000.;
    for(int q=-18;q<=18;q+=qs){ double t0=T+q*DT; float n=0,d=0; int c=0;
      for(int i=0;i<K;i++){ double a=first[i]*DT-sh[i],b=a+size[i]*DT,t=t0+ceil((a-t0)/p)*p; const float *Ni=N+(i*L+m)*mx,*Di=D+(i*L+m)*mx;
        for(;t<b;t+=p){ int j=(int)((t-a)/DT); if(j>=0&&j<size[i]&&Di[j]>0){ n+=Ni[j]; d+=Di[j]; c++; } } }
      if(c>=3&&d>0){ float s=n/sqrtf(d); if(s>best) best=s; } } }
  return best; }
extern "C" __global__ void run(const double* SH,int nS,const double* et,const float* ez,const int* es,int nE,int nA,const int* first,const int* size,const float* N,const float* D,int K,int L,int mx,float need,float days,float* out){
  int g=blockIdx.x*blockDim.x+threadIdx.x; if(g>=nS) return; const double* sh=SH+(long long)g*K; float tt[256]; double T0=0; for(int e=0;e<nE;e++){ double v=et[e]-sh[es[e]]; if(e==0) T0=v; tt[e]=(float)(v-T0); } float best=0;
  for(int a=0;a<nA;a++) for(int b=a+1;b<nA;b++){ float dl=fabsf(tt[a]-tt[b]); if(dl<5) continue; int n0=(int)ceilf(dl/160.f); if(n0<1) n0=1; int n1=(int)(dl/5.f);
    for(int n=n0;n<=n1;n++){ float P=dl/n,iP=n/dl,u=0,w=0,c=0,lim=need>best?need:best;
      for(int e=0;e<nE;e++){ float x=(tt[e]-tt[a])*iP; x=fabsf(x-rintf(x))*P; if(x<.15f){ u+=ez[e]*ez[e]; w+=ez[e]; c+=1; } }
      float cc=.5f*days/P; if(cc>c) c=cc;
      if(w>=(lim-1.5f)*sqrtf(c)){ double Pd=fabs((et[a]-sh[es[a]])-(et[b]-sh[es[b]]))/n; double Ta=et[a]-sh[es[a]]; if(full(Ta,Pd,sh,first,size,N,D,K,L,mx,0,6)>=lim-1.5f){ float s=full(Ta,Pd,sh,first,size,N,D,K,L,mx,3,1); if(s>best) best=s; } } } }
  out[g]=best; }
"""
def cpu(sh,need,anchor=4.3):
    tt=et-sh[es]; best=0.; nA=int((ez>=anchor).sum()); C=[]
    for i in range(nA):
        for j in range(i+1,nA):
            dl=abs(tt[i]-tt[j]); n=np.arange(max(1,int(np.ceil(dl/160))),int(dl/5)+1)
            if dl<5 or not len(n): continue
            p=dl/n; x=(tt[None]-tt[i])/p[:,None]; x=abs(x-np.round(x))*p[:,None]; u=np.sqrt(((x<.15)*ez[None]**2).sum(1)); w=((x<.15)*ez[None]).sum(1); c=np.maximum((x<.15).sum(1),.5*size.sum()*DT/p); C+=[(w[q]/np.sqrt(c[q])+2.5,tt[i],p[q]) for q in np.where(w>=(need-1.5)*np.sqrt(c))[0]]
    for u,T,p0 in sorted(C,reverse=True):
        if u<=best: break
        for p in p0*(1+np.array([0,-3,-2,-1,1,2,3])*3e-5):
            t0=T+np.arange(-18,19)*DT; n=np.zeros((len(LN),37)); d=n.copy(); c=n.copy()
            for q in range(K):
                a=first[q]*DT-sh[q]; e=np.arange(np.floor((a-T)/p)-1,np.ceil((a+size[q]*DT-T)/p)+2); jj=np.floor((t0[None]+e[:,None]*p-a)/DT).astype(int); ok=(jj>=0)&(jj<size[q]); jj=np.where(ok,jj,0); dd=np.where(ok[None],D[q][:,jj],0); n+=np.where(dd>0,N[q][:,jj],0).sum(1); d+=dd.sum(1); c+=(dd>0).sum(1)
            v=float(np.where((c>=3)&(d>0),n/np.sqrt(np.maximum(d,1e-30)),0).max()); best=max(best,v)
            if v<max(need,best)-1.5: break
    return best
MODE=sys.argv[5] if len(sys.argv)>5 else 'card'
if __name__=='__main__' and MODE=='cpu':
    from multiprocessing import Pool
    sh=np.random.default_rng(SEED).uniform(0,1000,(40,K)); t=time.time()
    with Pool(9) as pool: r=pool.starmap(cpu,[(np.zeros(K),8.)]+[(x,7.5) for x in sh],chunksize=1)
    B=json.load(open(D0+'blind_gpu.json'))['copies_strongest']; c=np.sort(r[1:41]); print('real light: %.2f (card search %.2f) | the 40 copies, ten strongest: here'%(r[0],S0),[round(float(x),2) for x in c[-10:]],'card search',B[-10:],'| %.0f s'%(time.time()-t),flush=True); sys.exit()
if __name__=='__main__':
    KF=cp.RawModule(code=SRC).get_function('run'); keep=ez>=3.; et,ez,es=et[keep][:256],ez[keep][:256],es[keep][:256]; g=lambda a,t: cp.asarray(np.ascontiguousarray(a,t)); G=(g(et,'f8'),g(ez,'f4'),g(es,'i4')); H=(g(first,'i4'),g(size,'i4'),g(N,'f4'),g(D,'f4'))
    def run(sh,anchor,need):
        sh=cp.asarray(sh,'f8'); n=len(sh); out=cp.zeros(n,'f4'); nA=int((ez>=anchor).sum()); KF(((n+63)//64,),(64,),(sh,np.int32(n),*G,np.int32(len(et)),np.int32(nA),*H,np.int32(K),np.int32(len(LN)),np.int32(mx),np.float32(need),np.float32(size.sum()*DT),out)); return cp.asnumpy(out)
    print('HIP 98645','strongest dips (sector, time, sigma):',[(int(k[s][1]),round(float(t+f0*DT),2),round(float(z),1)) for t,z,s in list(zip(et,ez,es))[:12]],'| dips used',len(et),flush=True)
    tot=hit=0; every=[]; t=time.time(); n=4000; rng=np.random.default_rng(1); T=float(sys.argv[4]) if len(sys.argv)>4 else 60
    while tot<M*1e6 and time.time()-t<T:
        t1=time.time(); o=run(rng.uniform(0,1000,(n,K)),4.3,S0-1.); tot+=n; hit+=int((o>=S0).sum()); every+=list(o[o>S0-1]); u=time.time()-t1; n=int(min(400000,max(1000,n*min(4,.6/max(u,1e-3)))))
    from scipy.stats import chi2
    up=chi2.ppf(.95,2*(hit+1))/2/tot; e=np.array(every); print('%d shifts, %d at least as strong as the real signal (%.2f): chance %.1e, 95 %% upper limit %.1e | times 15,000 stars: %.3f, upper limit %.3f -> %s | %.0f s'%(tot,hit,S0,hit/tot,up,hit/tot*15000,up*15000,'LIMIT MET' if up*15000<=.1 else 'LIMIT NOT MET',time.time()-t)); print('shifts above the real strength minus x:',[(x,int((e>=S0-x).sum())) for x in (1,.8,.6,.4,.2,0)])
