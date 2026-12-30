"""S067 on the 2015-2018 DES images: best score over orbits drawn from the frozen fit, against shifted sky."""
from runB import *; i='R1400-S067'; RATIO['z']=.65; o=objB(i); p0,P=pickle.load(open(f'orbitB_{i}_0.pkl','rb')); S=np.load('des_src.npy'); rng=np.random.default_rng(7)
fs=[f for f in sorted(glob.glob(f'old/{i}_*.npz')) if np.load(f)['fl'].size]; M=[resample(o,f) for f in fs]; T,buf,meta,_=pack(M) if 0 else (np.array([m['mjd'] for m in M]),0,0,0); td=utc2tdb(T); ob=obs_ctio(T); path=lambda p:o.proj(o.sky(p,td,ob)[0])
mk=[]
for m in M:
    c=o.proj(o.unit(S[:,0],S[:,1]))/PX-m['lo']; b={'g':2,'r':3,'i':4,'z':5}[m['band']]; h,w=m['im'].shape; k=(c[:,0]>-20)&(c[:,0]<w+20)&(c[:,1]>-20)&(c[:,1]<h+20); n0=np.isfinite(m['im']).sum()
    for (x,y),mag in zip(c[k],np.minimum(S[k,b],S[k,3])):
        r=(1.0 if mag>23.5 else 1.5 if mag>22 else 2.5 if mag>20 else 4 if mag>18 else 8)/PX; x0,x1=int(max(0,x-r)),int(min(w,x+r+2)); y0,y1=int(max(0,y-r)),int(min(h,y+r+2))
        if x1>x0 and y1>y0: yy,xx=np.mgrid[y0:y1,x0:x1]; q=m['im'][y0:y1,x0:x1]; q[np.hypot(xx-x,yy-y)<r]=np.nan
    v=m['im'][np.isfinite(m['im'])]; mk.append(1-v.size/n0); z=np.median(v); r=1.4826*np.median(abs(v-z)); m['im']=np.where(np.isfinite(m['im']),np.clip((m['im']-z)/r,-3.5,3.5),0).astype('f4'); m['s']/=max(1,r)
print('images',len(M),'masked fraction',np.round(np.mean(mk),2)); s=np.array([m['s'] for m in M])
C=np.cov(((P-p0)/np.array([.01,.01,.01,.01,1e-7,1e-6])).T); D=rng.multivariate_normal(np.zeros(6),C,4000)*np.array([.01,.01,.01,.01,1e-7,1e-6])+p0; st=np.array([.01,.01,.01,.01,1e-7,1e-6]); f0=path(p0); J=np.stack([path(p0+st*np.eye(6)[k])-f0 for k in range(6)],-1); X=f0+((D-p0)/st)@np.moveaxis(J,-1,1)if 0 else f0+np.einsum('nk,tdk->ntd',(D-p0)/st,J); print('linear error"',max(np.abs(path(D[n])-X[n]).max() for n in range(5)).round(3),'spread 1sig"',X.std(0).max(0).round(1))
def best(ims,dx=0,dy=0):
    U=np.zeros(len(X));W=np.zeros(len(X)); 
    for t,m in enumerate(ims):
        a=np.rint((X[:,t,0]+dx)/PX).astype(int)-M[t]['lo'][0]; b=np.rint((X[:,t,1]+dy)/PX).astype(int)-M[t]['lo'][1]; h,w=m.shape; k=(a>=0)&(a<w)&(b>=0)&(b<h); v=np.zeros(len(X)); v[k]=m[b[k],a[k]]; U+=v*s[t]; W+=(v!=0)*s[t]**2
    Z=np.where(W>.4*(s**2).sum(),U/np.sqrt(W.clip(1e-9)),-9); return Z.max(),Z.argmax(),np.sqrt(np.median(W))
I=[m['im'] for m in M]; z,k,w=best(I); print('best score %.2f'%z,'expected S/N at r=24.75 %.1f'%(w*10**(-.4*(24.75-25))),'orbit offset from centre in sigma',np.round(np.sqrt((D[k]-p0)/st@np.linalg.solve(C,(D[k]-p0)/st)),1))
for t,m in enumerate(M): a=int(round(X[k,t,0]/PX))-m['lo'][0]; b=int(round(X[k,t,1]/PX))-m['lo'][1]; h,w_=m['im'].shape; print('  ',m['night'],m['band'],'%.1f'%(m['im'][b,a] if 0<=a<w_ and 0<=b<h else 0),'exp %.1f'%(s[t]*10**(.1)),end=';')
for t,m in enumerate(M):
    h,w_=m['im'].shape; yy,xx=np.mgrid[:h,:w_]; m['im'][np.hypot(xx+m['lo'][0]-X[k,t,0]/PX,yy+m['lo'][1]-X[k,t,1]/PX)<2.5/PX]=0
I=[m['im'] for m in M]; print('\nS067 masked: best %.2f'%best(I)[0])
N=[]
for n in range(1000): r,t=rng.uniform(15,90),rng.uniform(0,6.283); N.append(best(I,r*np.cos(t),r*np.sin(t))[0])
N=np.array(N); print('\nshifted 1000: median %.2f 99%% %.2f 99.9%% %.2f max %.2f at or above %d'%(np.median(N),*np.percentile(N,[99,99.9]),N.max(),(N>=z).sum())); th=np.percentile(N,99.9)
for r in(24.45,24.75,25.05,25.35):
    R=[]
    for n in range(60):
        k=rng.integers(len(X)); J2=[]
        for t,m in enumerate(M):
            h,w_=m['im'].shape; yy,xx=np.mgrid[:h,:w_]; e=s[t]*10**(-.4*(r-25))*np.exp(-((xx+m['lo'][0]-X[k,t,0]/PX)**2+(yy+m['lo'][1]-X[k,t,1]/PX)**2)/(4*(m['fwhm']/2.355/PX)**2)); J2.append(np.where(m['im']!=0,np.clip(m['im']+e,-3.5,3.5),0))
        R.append(best(J2)[0])
    print('planted r',r,'pass',sum(q>th for q in R),'/ 60 median %.1f'%np.median(R),flush=True)
