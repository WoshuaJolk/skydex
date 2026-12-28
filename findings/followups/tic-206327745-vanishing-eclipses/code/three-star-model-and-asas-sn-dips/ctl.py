"""Controls: the model's eclipses moved to wrong times, and the same times in neighbour stars"""
from held import *
from as2 import visits
import os
rb=lambda x:25*np.arctan(x*x/25);p=uniq(76)[0][1];g=np.random.default_rng(1)
ec,V,sn=sim(p,t0=1300.,t1=4470.);F,R,f=lights(p);D_,W=depths(ec,R,f);k=(D_>.5);ec,D_,W=ec[k],D_[k],W[k]
def gain(v,dt):
    t=v.t.values;m=np.zeros(len(t))
    for (tm,b,vs,fr,sg) in ec:
        q=int(fr)
        for j in np.where(abs(t-tm-dt)<.3)[0]:
            s=np.hypot(b,vs*(t[j]-tm-dt))/RS
            if s<R.sum():m[j]+=100*f[1-q]*lost(R[q]/R[1-q],s/R[1-q])
    r=100*v.r.values;s=np.hypot(100*1.48*np.median(abs(v.r)),100*v.e.values/np.sqrt(v.n.values));k=m>0;return np.sum(rb(r[k]/s[k])-rb((r[k]+m[k])/s[k])),int((m>2).sum())
for nm,fn in(('target','as.csv'),('neighbour 1','n1.csv'),('neighbour 2','n2.csv'),('neighbour 3','n3.csv')):
    if not os.path.exists(fn):continue
    v=visits(fn);v=v[(v.n>=2)&(abs(v.r)<.3)];z=gain(v,0);S=np.array([gain(v,d)[0] for d in g.uniform(1,21.2,1000)]) if nm=='target' else None
    print(nm,'visits',len(v),'gain at the right time %.1f (%d visits deeper than 2%%)'%z,'' if S is None else 'wrong times: median %.1f, 99%% %.1f, highest %.1f'%(np.median(S),np.percentile(S,99),S.max()),'June 2023: %.1f%%'%(100*v.r.iloc[np.argmin(abs(v.t-3108.77))]))
