"""3,000 fake curves: the real spot wave, the real quiet noise and the 25 real dip shapes put at random times"""
import io,contextlib,numpy as np,pandas as pd
from multiprocessing import Pool
with contextlib.redirect_stdout(io.StringIO()):
    from robust import *
def one(seed):
    r=np.random.default_rng(seed);h=[]
    for _ in range(375):
        g=m+r.choice(qu,len(t))
        for dt,x in dips:c=r.choice(t);o=np.argsort(dt);g=g+np.interp(t-c,dt[o],x[o],0,0)
        z=hpf(grid(t,g-wave(t,g,P))[1],2,-.04,.02);h.append(near(z))
    return h
if __name__=='__main__':
    with Pool(8) as p:h=np.concatenate(p.map(one,range(100,108)))
    print('real %.2f; %d fake curves: median %.2f, 99%% %.2f, 99.9%% %.2f, highest %.2f; as high as the real one: %d'%(s,len(h),np.median(h),np.quantile(h,.99),np.quantile(h,.999),h.max(),(h>=s).sum()))
