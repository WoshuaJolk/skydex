"""D031: (1) free refits from starts spread over all allowed orbits, using all DECam maps; (2) fit with only 2025-26 DECam plus Roman, predicting 2024; (3) fit with no DECam from one half of the nights; (4) positions measured night group by night group and residuals to the orbit and to an ordinary (low-eccentricity) orbit."""
import sys; from runE import *; from finB import fit,bary,vals,sc,st; from elem import el
i=sys.argv[1]; o=objB(i); p,P,z,C,A,H=pickle.load(open(f'finE_{i}.pkl','rb')); M=A+H; print('elements',{k:round(float(v),3) for k,v in el(o,p).items()})
q=np.array([bary(o,x) for x in P]); print('a 1-99%%: %.1f %.1f  q %.2f %.2f'%(*np.percentile(q[:,0],[1,99]),*np.percentile(q[:,3],[1,99])))
def test(nm,K,R,seed):
    p1,P1,b=fit(o,R,p,seed=seed,N=12000,reps=2); T=np.array([m['mjd'] for m in K]); f0=o.proj(o.sky(p1,utc2tdb(T),obs_ctio(T))[0]); e=np.array([o.proj(o.sky(x,utc2tdb(T),obs_ctio(T))[0]) for x in P1[::20]]).std(0).max(); s=np.array([m['s'] for m in K])
    def at(dx,dy):
        v=np.zeros(len(K))
        for k,m in enumerate(K):
            a,c=np.rint((f0[k]+[dx,dy])/PX).astype(int)-m['lo']; h,w=m['im'].shape; v[k]=m['im'][c,a] if 0<=a<w and 0<=c<h else 0
        return (v*s).sum()/np.sqrt(((v!=0)*s*s).sum().clip(1e-9))
    rng=np.random.default_rng(seed); r=rng.uniform(8,60,1000); t=rng.uniform(0,6.283,1000); N=np.array([at(x*np.cos(y),x*np.sin(y)) for x,y in zip(r,t)]); g=np.arange(-1.62,1.63,.27); print(nm,'| orbit without them a %.1f+-%.1f q %.2f'%(bary(o,p1)[0],np.std([bary(o,x)[0] for x in P1[::5]]),bary(o,p1)[3]),'Roman chi2 %.1f'%b[2],'| score %.2f, shifted max %.2f'%(at(0,0),N.max()),'forecast "%.2f'%e,'best nearby',np.round(max((at(x,y),x,y) for x in g for y in g),2),flush=True)
n=sorted({m['night'] for m in M}); test('even nights left out',[m for m in M if n.index(m['night'])%2==0],[m for m in M if n.index(m['night'])%2],1); test('odd nights left out',[m for m in M if n.index(m['night'])%2],[m for m in M if n.index(m['night'])%2==0],2); test('2024 left out',A,H,3)
