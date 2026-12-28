"""Extra chi2 for each forced speed in a chosen year; twin and heavy weights"""
from fit import *
def warm(a):
    m,X,yr_,v=a;b=(1e9,None)
    for x in X:
        def f(q):
            o=resid(q,1.07,m,CFG)
            if o[0]==1e2:return np.r_[o,1e2]
            z2=resid(q,1.07,m,CFG,True)[2];return np.r_[o,(star(q,1.07,m,np.array([yr_]))[2][0]+z2[0]-v)/.05]
        r=least_squares(f,x,x_scale=[.1,.05,.05,.5,.1,.1,.03],diff_step=1e-5,max_nfev=60)
        if 2*r.cost<b[0]:b=(2*r.cost,r.x)
    return m,yr_,v,b[0]
if __name__=='__main__':
    t0=time.time();ms=(1.4,1.55,1.75,1.95,2.1,2.41)
    with mp.Pool(6) as po:
        r=profile(po,ns=2);c0=min(x[2] for x in r);S={float(x[1]):x[3] for x in r};X=list(S.values())
        for y in(2024.,2027.,2028.):
            V=np.arange(-32,-13.9,1.);J=po.map(warm,[(m,[X[i] for i in range(5,12)][::2]+[S[m]],y,v) for m in ms for v in V],chunksize=2)
            for m in ms:print(y,'m2',m,{int(x[2]):round(float(x[3]-c0),1) for x in J if x[0]==m and x[3]-c0<9.5},round(time.time()-t0),flush=True)
