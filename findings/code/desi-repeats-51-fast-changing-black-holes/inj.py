"""Planted changes: shrink the fitted broad line of the later epoch by a known factor in unchanged pairs; also time-reversed (grow)."""
import numpy as np,multiprocessing as mp,sys;import joint;from joint import *
from cand import *
fac=float(sys.argv[1]);rng=np.random.default_rng(5)
g=np.where((T['dt']<30)&(T['dt']>0.5)&np.isfinite(T['k'])&((T['Hb_b1']>8*T['Hb_e1'])|(T['Ha_b1']>8*T['Ha_e1'])))[0];u,ix=np.unique(T['lab'][g],return_index=True);g=rng.choice(g[ix],500,False)
def one(n):
    t=T[n];z=t.z;S0=spec(t.j);f2=S0[0].copy();L='Ha' if np.isfinite(t.Ha_b1) and t.Ha_b1>8*t.Ha_e1 else 'Hb'
    for M in LINES:
        if not np.isfinite(t[M+'_b1']) : continue
        q=jfit(t,M,1.0);l0=LINES[M][0];w=W/(1+z); f2=f2-max(q[2],0)*(1-1/fac)*gau(w,l0,l0*q[4]/2.3548/C)
    o=joint.spec; import meas
    def sp(r): return (f2,S0[1]) if r==t.j else o(r)
    meas.spec=sp; joint.spec=sp; meas.oiii=meas.oiii
    try:
        r=meas.pair(t.i,t.j,z); R=np.rec.fromrecords([(t.i,t.j,t.dt,z,t.lab,*r)],names=['i','j','dt','z','lab']+COL)
        ok=False
        for L in LINES:
            c,_=robust(R,L)
            if c[0]:
                v=R[0]; a=jfit(v,L);b=jfit(v,L,1.0); 
                if a[2]<a[0] and b[2]<b[0] and min(ratio(*a[:4])[1],ratio(*b[:4])[1])>1.5: ok=True
        return ok
    finally: meas.spec=o; joint.spec=o
if __name__=='__main__':
    with mp.Pool(1 if len(sys.argv)>2 else 2) as p: r=p.map(one,g)
    print('planted factor',fac,'recovered',sum(r),'of',len(r))
