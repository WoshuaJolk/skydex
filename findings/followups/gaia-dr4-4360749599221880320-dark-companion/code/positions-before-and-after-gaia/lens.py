"""Gravitational lens: does it still fit the positions, and how bright would the star have become at Gaia's visits?"""
from fitall import *
def xl(D,t0,tE,u0):
    s=(D.t-t0)/tE;u2=s*s+u0*u0;a,b=s/(u2+2),u0/(u2+2);return np.column_stack([a*D.ce+b*D.cn,-b*D.ce+a*D.cn]),u2
def fit(D):
    f=lambda q:lsq(D,xl(D,q[0],np.exp(q[1]),q[2])[0])[0] if -1<q[1]<5 and abs(q[2])<20 else 1e9;return min((minimize(f,[t0,np.log(tE),u0],method='Nelder-Mead',options=dict(maxiter=1500)) for t0 in(-1.8,-1.,-.2) for tE in(1.,3.,8.) for u0 in(-2,-.3,.3,2)),key=lambda r:r.fun)
def A(u2):u=np.sqrt(u2);return (u2+2)/(u*np.sqrt(u2+4))
def bright(D,cap):
    """positions with the largest predicted brightening at Gaia visits capped"""
    n=len(raw_gaia())
    def f(q):
        if not(-1<q[1]<5 and abs(q[2])<20):return 1e9
        X,u2=xl(D,q[0],np.exp(q[1]),q[2]);m=A(u2[:n]);return lsq(D,X)[0]+(max(0,m.max()/m.min()-1-cap)/.005)**2
    return min((minimize(f,[t0,np.log(tE),u0],method='Nelder-Mead',options=dict(maxiter=2500)) for t0 in(-1.8,-1.,-.2) for tE in(1.,3.,8.) for u0 in(-4,-2,2,4)),key=lambda r:r.fun)
for lab,D in(('Gaia',joint(raw_gaia())),('all mine',joint(raw_gaia(),[new()]))):
    r=fit(D);n=len(raw_gaia());u2=xl(D,r.x[0],np.exp(r.x[1]),r.x[2])[1][:n];b=bright(D,.03);print(lab,'lens chi2 %.1f'%r.fun,'t0 %.2f tE %.2f u0 %.2f'%(r.x[0]+2017.5,np.exp(r.x[1]),r.x[2]),'max/min brightness at Gaia visits %.2f'%(A(u2).max()/A(u2).min()),'| brightness steady within 3%%: %.1f'%b.fun,'| orbit %.1f'%best_orbit(D)[0],flush=True)
