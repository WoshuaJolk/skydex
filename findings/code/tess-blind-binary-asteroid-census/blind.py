"""Blind mutual-event scan of one TESS asteroid light curve (period unknown).
Same cleaning as the frozen Gaia test (test_lc.py); then scan 6 h .. min(150 h, baseline/4), skipping
spin harmonics, and keep the top peaks with their jackknife score."""
import numpy as np, sys, json
sys.path.insert(0,'.'); import esearch as E
HARM=sorted({n/k for n in range(1,5) for k in range(1,5)})
def prep(fn,spin_h):
    L=E.load(fn)
    if L is None: return None,'no data'
    t,m,c=L; z=np.load(fn); _,cf=E.clean_flux(z)
    if len(t)<200 or cf<0.4: return None,'thin'
    k=E.trim_edges(t,m)&E.calm(t,m); t,m=t[k],m[k]
    if len(t)<200: return None,'thin'
    m=E.detrend(t,m)
    P,r=E.spin_fit(t,m,spin_h if spin_h else None)
    sd=E.robust_sd(r)
    k=(r>-5*sd)&(r<max(5*sd,0.6)); t,r=t[k],r[k]; r=np.clip(r,-4*sd,4*sd)
    if sd>0.12: return None,'noisy'
    return (t,r,P,sd),'ok'
def peaks(t,r,P,lo=6.,hi=150.,skip_extra=(),top=5,fixed=None):
    T=t.max()-t.min(); hi=min(hi,T*24/4)
    H=np.array(HARM)*P if P else np.array([])
    def skip(x): return (len(H) and (np.abs(x/H-1)<0.03).any()) or any(abs(x/e-1)<0.01 for e in skip_extra)
    sd=E.robust_sd(r); rf=E.red_factor(r)
    if fixed: lo,hi=fixed
    grid=[]; x=lo/24
    while x<=hi/24: grid.append(x); x*=1+0.02*x/T
    res=[]
    for p in grid:
        if skip(p*24): continue
        s,a=E.pair_stat(t,r,p,sd,rf)
        if np.isfinite(s): res.append((s,p*24,a))
    if not res: return []
    res.sort(key=lambda z:-z[0]); out=[]
    for s,p,a in res:
        if any(abs(p/q-1)<0.02 for _,q,_,_ in out): continue
        out.append((s,p,a,E.jackknife(t,r,p,a,sd,rf)))
        if len(out)>=top: break
    return [dict(S=float(s),P=float(p),phase=a,Sjk=float(j)) for s,p,a,j in out]
def run(fn,spin_h):
    d,why=prep(fn,spin_h)
    if d is None: return {'testable':False,'why':why}
    t,r,P,sd=d
    if (t.max()-t.min())*24/4<6: return {'testable':False,'why':'short'}
    return {'testable':True,'sd':float(sd),'spin_fit_h':float(P),'days':float(t.max()-t.min()),'peaks':peaks(t,r,P)}
if __name__=='__main__':
    print(json.dumps(run(sys.argv[1],float(sys.argv[2]) if len(sys.argv)>2 else None)))
