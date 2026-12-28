"""Polish the best starts; then add ASAS-SN"""
import multiprocessing as mp,sys
from tri import *
import tri
def go(a):
    v,p,s,seed=a;v=1e9;tri.sim.__defaults__=(80.,4400.,.03);g=np.random.default_rng(seed);t=time.time();best=(v,p)
    q=p.copy()
    while time.time()-t<85:
        try:
            r=least_squares(res,np.clip(q,lo+1e-9,hi-1e-9),args=(1,True),bounds=(lo,hi),x_scale='jac',loss='soft_l1',f_scale=5,max_nfev=14,diff_step=1e-7);v=np.sum(res(r.x,1,True)**2)
            if v<best[0]:best=(v,r.x)
        except Exception:pass
        q=best[1]+SC*g.normal(size=13)*g.choice([.3,1,3])
    return best[0],best[1],s
if __name__=='__main__':
    R=sum([pickle.load(open(f,'rb')) for f in glob.glob(sys.argv[2])],[]);R.sort(key=lambda a:a[0]);u=[]
    for a in R:
        if all(abs(np.log(a[1][7]/b[1][7]))>.004 or abs(a[1][11]-b[1][11])>.15 for b in u):u.append(a)
    J=[(a[0],a[1],a[2],i) for i,a in enumerate(u)][int(sys.argv[3]):]
    with mp.Pool(10) as P_:O=P_.map(go,J[:10],chunksize=1)
    O.sort(key=lambda a:a[0]);pickle.dump(O,open(f'pol_{sys.argv[1]}.pkl','wb'))
    for c,p,s in O:print(round(c,1),s,{a:round(float(b),3) for a,b in zip(N,p)},'e2 %.2f'%np.hypot(p[8],p[9]))
