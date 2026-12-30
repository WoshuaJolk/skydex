"""Final orbit of one object. If it passed the trace-back test, the older images join the fit; one older year at a time is also left out and predicted."""
from finB import *; from elem import el; import json
i,passed=sys.argv[1],sys.argv[2]=='pass'; o=objB(i); p0,_=pickle.load(open(f'froz_{i}.pkl','rb')); A=load(o,files(i))+load(o,sorted(glob.glob(f'hold/{i}_*.npz')),static=False); D=oldmaps(o,sorted(glob.glob(f'oldC/{i}_*.npz')),np.load(f'ls_{i}.npy')); start,z,N=pickle.load(open(f'testC_{i}.pkl','rb')); out=dict(object=i)
if passed:
    p,P,b=fit(o,A+D,start); print(i,'joint score %.2f Roman chi2 %.1f / %d'%(b[1],b[2],2*len(o.t)-6),'recent %.2f old %.2f'%(sc(vals(o,p,A),A),sc(vals(o,p,D),D)))
    ys=sorted({m['night'][:4] for m in D}); mid=ys[len(ys)//2]
    for nm,f in(('before '+mid,lambda m:m['night'][:4]<mid),(mid+' and later',lambda m:m['night'][:4]>=mid)):
        K=[m for m in D if f(m)]; R=[m for m in D if not f(m)]
        if len(K)<5 or len(R)<5: continue
        p1,P1,_=fit(o,A+R,p,N=12000,reps=2); T=np.array([m['mjd'] for m in K]); X=lambda q:o.proj(o.sky(q,utc2tdb(T),obs_ctio(T))[0]); f0=X(p1); e=np.array([X(q) for q in P1[::15]]).std(0).max(0); s=np.array([m['s'] for m in K])
        def at(dx,dy):
            v=np.zeros(len(K))
            for k,m in enumerate(K):
                a,b=np.rint((f0[k]+[dx,dy])/PX).astype(int)-m['lo']; h,w=m['im'].shape; v[k]=m['im'][b,a] if 0<=a<w and 0<=b<h else 0
            return sc(v,K) if (v!=0).any() else 0
        g=np.arange(-60,60.1,2.5); Z=np.array([at(x,y) for x in g for y in g if 8<np.hypot(x,y)<=60]); near=max((at(x,y),x,y) for x in np.arange(-2.16,2.2,.27) for y in np.arange(-2.16,2.2,.27)); print('  left out',nm,len(K),'images: score %.2f'%at(0,0),'1sig"',e.round(2),'shifted max %.2f, %d of %d as high'%(Z.max(),(Z>=at(0,0)).sum(),len(Z)),'nearby peak',np.round(near,2),flush=True)
else: p,P=pickle.load(open(f'froz_{i}.pkl','rb'))
B=np.array([bary(o,q) for q in P[::3]]).std(0); print('  bary a e i q r',bary(o,p).round(4),'+-',B.round(4)); print('  helio',{k:round(float(v),4) for k,v in el(o,p).items()}); pickle.dump((p,P,passed),open(f'fin_{i}.pkl','wb'))
