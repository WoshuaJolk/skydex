"""What the same measurement would give for true cycles whose length changes from one cycle to the next (no noise). Needs the raw data like run_all.py; the result is cycle_lengths.csv.
For every star of the main and repeat samples listed at 600 d or more: cycles with lengths period*(1+scatter*Gaussian), sampled at that star's Gaia visits and ZTF nights;
the best period between 0.7 and 1.4 times the listed one (200 to 1400 d) is found from the Gaia visits and carried on.  uv run --with numpy,pandas,pyarrow python cycle_lengths.py"""
import numpy as np,pandas as pd
from measure import *
from run_all import ztf
rng=np.random.default_rng(55); S=pd.read_csv('stars.csv'); S=S[S['sample'].isin(['main','repeat'])&(S.period_d>=600)]; G=dict(tuple(pd.read_parquet('data/gaia.parquet').groupby('source_id'))); Z={s:ztf(s) for s in S.source_id}; S=S[[Z[s] is not None for s in S.source_id]]; R=[]
def cycles(P,j):
    L=P*np.clip(1+j*rng.normal(size=14),.3,1.9); e=1600.-rng.uniform(0,P)-P+np.r_[0,np.cumsum(L)]
    def y(t): i=np.clip(np.searchsorted(e,t)-1,0,13); return .02*np.cos(2*np.pi*(np.asarray(t)-e[i])/L[i])
    return y
def rss(t,g,P): w=2*np.pi/P; M=np.c_[np.ones(len(t)),np.cos(w*t),np.sin(w*t)]; r=g-M@np.linalg.lstsq(M,g,rcond=None)[0]; return r@r
for j in (0,.1,.2,.3,.5):
    V={w:[] for w in 'abc'}
    for r in S.itertuples():
        t=G[r.source_id].t.to_numpy(); y=cycles(r.period_d,j); g=y(t); P=r.period_d*np.linspace(.7,1.4,36); P=P[(P>=200)&(P<=1400)]; f=gaia_wave(t,g,P[np.argmin([rss(t,g,p) for p in P])]); o=shares(f,[(b,a,y(a)) for b,a,_ in Z[r.source_id]])
        for w in 'abc':
            v=both(o,w)
            if v: V[w].append(v)
    R.append([j]+[round(sum(v[1] for v in V[w])/sum(v[0] for v in V[w]),2) for w in 'abc']); print(R[-1],flush=True)
pd.DataFrame(R,columns=['length_scatter','share_both_watching','share_next_two_years','share_later']).to_csv('cycle_lengths.csv',index=False)
