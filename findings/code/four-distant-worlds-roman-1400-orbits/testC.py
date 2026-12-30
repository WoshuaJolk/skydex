"""S140, S068, S117 on DECam images before mid-2024: best score over orbits drawn from the frozen fit (errors doubled), against shifted sky; then planted objects with the object masked."""
from finB import *; i=sys.argv[1]; o=objB(i); p0,P=pickle.load(open(f'froz_{i}.pkl','rb')); rng=np.random.default_rng(7); M=oldmaps(o,sorted(glob.glob(f'oldC/{i}_*.npz')),np.load(f'ls_{i}.npy')); T=np.array([m['mjd'] for m in M]); td=utc2tdb(T); ob=obs_ctio(T); path=lambda p:o.proj(o.sky(p,td,ob)[0]); s=np.array([m['s'] for m in M])
C=4*np.cov(((P-p0)/st).T); D=np.vstack([np.zeros(6),rng.multivariate_normal(np.zeros(6),C,4000)]); f0=path(p0); J=np.stack([path(p0+st*np.eye(6)[k])-f0 for k in range(6)],-1); X=f0+np.einsum('nk,tdk->ntd',D,J); print(i,'images',len(M),'spread 1sig" max',X.std(0).max(0).round(1),'linear error',max(np.abs(path(p0+D[n]*st)-X[n]).max() for n in range(1,6)).round(3))
def best(ims,dx=0,dy=0):
    U=np.zeros(len(X));W=np.zeros(len(X))
    for t,m in enumerate(ims):
        a=np.rint((X[:,t,0]+dx)/PX).astype(int)-M[t]['lo'][0]; b=np.rint((X[:,t,1]+dy)/PX).astype(int)-M[t]['lo'][1]; h,w=m.shape; k=(a>=0)&(a<w)&(b>=0)&(b<h); v=np.zeros(len(X)); v[k]=m[b[k],a[k]]; U+=v*s[t]; W+=(v!=0)*s[t]**2
    Z=np.where(W>.4*(s**2).sum(),U/np.sqrt(W.clip(1e-9)),-9); return Z.max(),int(Z.argmax()),np.sqrt(np.median(W)),Z[0]
I=[m['im'] for m in M]; z,k,w,z0=best(I); r0={'R1400-S140':24.6,'R1400-S068':24.45,'R1400-S117':24.6}[i]; print('best %.2f'%z,'at the central orbit %.2f'%z0,'expected at r=%.2f: %.1f'%(r0,w*10**(-.4*(r0-25))),'orbit offset',np.sqrt(D[k]@np.linalg.solve(C,D[k])).round(1)); v=vals(o,p0+D[k]*st,M)
for y in sorted({m['night'][:4] for m in M}): q=[n for n,m in enumerate(M) if m['night'][:4]==y]; print('  ',y,len(q),'images score %.2f'%(sc(v[q],[M[n] for n in q]) if (v[q]!=0).any() else 0),end=';')
for b in 'griz':
    q=[n for n,m in enumerate(M) if m['band']==b]
    if q and (v[q]!=0).any(): print('  ',b,len(q),'%.2f'%sc(v[q],[M[n] for n in q]),end=';')
print('\n   positive',(v>0).sum(),'of',(v!=0).sum()); N=[]
sh=[(rng.uniform(15,90),rng.uniform(0,6.283)) for _ in range(1000)]
for t,m in enumerate(M): h,w_=m['im'].shape; yy,xx=np.mgrid[:h,:w_]; m['mk']=np.where(np.hypot(xx+m['lo'][0]-X[k,t,0]/PX,yy+m['lo'][1]-X[k,t,1]/PX)<2.5/PX,0,m['im'])
N=np.array([best(I,r*np.cos(a),r*np.sin(a))[0] for r,a in sh]); K=[m['mk'] for m in M]; th=np.percentile(N,99.9); np.savetxt(f'shiftC_{i}.csv',N,fmt='%.3f'); print('   shifted 1000: median %.2f 99.9%% %.2f max %.2f at or above %d | masked best %.2f'%(np.median(N),th,N.max(),(N>=z).sum(),best(K)[0]),flush=True); pickle.dump((p0+D[k]*st,z,N),open(f'testC_{i}.pkl','wb'))
for r in(r0,r0+.3,r0+.6):
    R=[]
    for n in range(60):
        q=rng.integers(len(X)); J2=[]
        for t,m in enumerate(M):
            h,w_=m['mk'].shape; yy,xx=np.mgrid[:h,:w_]; e=s[t]*10**(-.4*(r-25))*np.exp(-((xx+m['lo'][0]-X[q,t,0]/PX)**2+(yy+m['lo'][1]-X[q,t,1]/PX)**2)/(4*(m['fwhm']/2.355/PX)**2)); J2.append(np.where(m['mk']!=0,np.clip(m['mk']+e,-3.5,3.5),0))
        R.append(best(J2)[0])
    print('   planted r %.2f pass %d / 60 median %.1f'%(r,sum(q>th for q in R),np.median(R)),flush=True)
