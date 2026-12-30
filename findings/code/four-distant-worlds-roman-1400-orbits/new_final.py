"""Final orbit with the older images that passed the trace-back test; then older years left out and predicted."""
from finB import *; from elem import el; i=sys.argv[1]; o=objB(i); _,_,_,_,A,H=pickle.load(open(f'finE_{i}.pkl','rb')); start,z,N=pickle.load(open(f'testC_{i}.pkl','rb')); assert z>np.percentile(N,99.9)
D=oldmaps(o,sorted(glob.glob(f'decam_oldC/{i}_*.npz')),np.load(f'ls_{i}.npy')); p,P,b=fit(o,A+H+D,start); print(i,'joint %.2f Roman chi2 %.1f/%d'%(b[1],b[2],2*len(o.t)-6),'recent %.2f old %.2f'%(sc(vals(o,p,A+H),A+H),sc(vals(o,p,D),D)))
print('bary a e i q r',bary(o,p).round(4),'+-',np.array([bary(o,q) for q in P[::3]]).std(0).round(4)); print('helio',{k:round(float(v),3) for k,v in el(o,p).items()}); pickle.dump((p,P,D),open(f'finO_{i}.pkl','wb')); ys=sorted({m['night'][:4] for m in D}); mid=ys[len(ys)//2]
for nm,f in(('before '+mid,lambda m:m['night'][:4]<mid),(mid+' on',lambda m:m['night'][:4]>=mid)):
    K=[m for m in D if f(m)]; R=[m for m in D if not f(m)]
    if len(K)<5 or len(R)<5: print('  too few images to split',nm,len(K),len(R)); continue
    p1,P1,_=fit(o,A+H+R,p,N=12000,reps=2); T=np.array([m['mjd'] for m in K]); X=lambda q:o.proj(o.sky(q,utc2tdb(T),obs_ctio(T))[0]); f0=X(p1); e=np.array([X(q) for q in P1[::15]]).std(0).max(0); s=np.array([m['s'] for m in K])
    def at(dx,dy):
        v=np.zeros(len(K))
        for k,m in enumerate(K):
            a,c=np.rint((f0[k]+[dx,dy])/PX).astype(int)-m['lo']; h,w=m['im'].shape; v[k]=m['im'][c,a] if 0<=a<w and 0<=c<h else 0
        return sc(v,K) if (v!=0).any() else 0
    g=np.arange(-50,50.1,2.5); Z=np.array([at(x,y) for x in g for y in g if 8<np.hypot(x,y)<=50]); h=np.arange(-2.16,2.2,.27); print('  left out',nm,len(K),'images: a %.2f'%bary(o,p1)[0],'score %.2f'%at(0,0),'1sig"',e.round(2),'shifted max %.2f of %d'%(Z.max(),len(Z)),'nearby peak',np.round(max((at(x,y),x,y) for x in h for y in h),2),flush=True)
