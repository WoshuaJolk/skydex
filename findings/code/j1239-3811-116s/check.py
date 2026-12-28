"""Reproduce targeted period tests. Requires Python >=3.9, numpy and scipy."""
from pathlib import Path
import numpy as np
import csv,json
from scipy.optimize import minimize_scalar
root=Path(__file__).resolve().parent
obj=json.loads((root/'target.json').read_text())
seed=obj['seed_s']
nh=1
def fit(d,f,h=nh):
    t,y,e=d
    th=2*np.pi*f*t
    m=np.column_stack([np.ones(len(t))]+[fn(k*th) for k in range(1,h+1) for fn in (np.cos,np.sin)])
    b=np.linalg.lstsq(m/e[:,None],y/e,rcond=None)[0]
    cost=np.sum(((y-m@b)/e)**2)
    null=np.sum(((y-np.average(y,weights=e**-2))/e)**2)
    return dict(period_s=86400/f,power=1-cost/null,pp1_mmag=2*np.hypot(*b[1:3]),phase1=float(np.arctan2(b[2],b[1])/2/np.pi%1))
def peak(d,period,width=.002):
    f=86400/period
    def objfn(z):return -fit(d,f+z)['power']
    v=np.linspace(-width,width,101)
    i=np.argmin([objfn(z) for z in v])
    z=minimize_scalar(objfn,bounds=(v[max(0,i-1)],v[min(100,i+1)]),method='bounded',options={'xatol':1.e-12}).x
    return fit(d,f+z)
def check(d):
    t,y,e=d
    r=peak(d,seed)
    r.update(N=len(t),span_d=float(np.ptp(t)),day1=t[0],day2=t[-1])
    r['alternatives']=[peak(d,x) for x in obj['compare_s']]
    r['halves']=[peak(d[:,j],seed) for j in np.array_split(np.arange(len(t)),2)]
    f=86400/r['period_s']
    # Fixed peak family. Eight consecutive time-ordered blocks of equal population.
    vv=[]
    for k in np.array_split(np.arange(len(t)),8):
        keep=np.ones(len(t),bool);keep[k]=False
        v=peak(d[:,keep],r['period_s'],.18/np.ptp(t))
        vv.append(v['period_s'])
    r['local_jack_s']=float(np.std(vv)*np.sqrt(7))
    return r
def read():
    with open(root/'measurements.csv') as h: rows=list(csv.reader(h))[1:]
    return {k:np.array([r[1:] for r in rows if r[0]==k],float).T for k in sorted(set(r[0] for r in rows))}
def af():
    i,t,y,e=np.loadtxt(root/'ccd.csv',delimiter=',',skiprows=1).T
    i=i.astype(int);w=e**-2
    def center(r):return r-(np.bincount(i,weights=w*r)/np.bincount(i,weights=w))[i]
    y=center(y)
    def test(f):
        a=np.column_stack([center(fn(2*np.pi*f*t)) for fn in [np.cos,np.sin]])
        b=np.linalg.lstsq(a/e[:,None],y/e,rcond=None)[0]
        return 1-np.sum(w*(y-a@b)**2)/np.sum(w*y**2)
    f=86400/seed
    v=minimize_scalar(lambda x:-test(f+x),bounds=(-.0002,.0002),method='bounded',options={'xatol':1.e-12})
    return dict(n=len(i),n_transits=len(set(i)),period_s=86400/(f+v.x),power=-v.fun)
def compute():
    data=read();result={k:check(d) for k,d in data.items()}
    f=86400/result['G']['period_s']
    if 'r' in data:
        # Bootstrap whole observing nights jointly, conditioning on the Gaia frequency.
        rng=np.random.default_rng(7103)
        def delta(a,b):return (fit(b,f)['phase1']-fit(a,f)['phase1']+.5)%1-.5
        a,b=data['g'],data['r']
        val=delta(a,b);nights=np.unique(np.floor(np.r_[a[0],b[0]]))
        ga,gb=[np.searchsorted(nights,np.floor(d[0])) for d in [a,b]]
        boot=[]
        for j in range(600):
            w=np.bincount(rng.integers(len(nights),size=len(nights)),minlength=len(nights))
            boot.append(delta(np.repeat(a,w[ga],axis=1),np.repeat(b,w[gb],axis=1)))
        result['rg']=dict(r_minus_g_cycle=val,night_boot_sd=np.std((np.array(boot)-val+.5)%1-.5,ddof=1))
        common=np.intersect1d(np.floor(a[0]),np.floor(b[0]))
        if len(common)>=20:
            v1,v2=[d[:,np.isin(np.floor(d[0]),common)] for d in (a,b)]
            result['rg'].update(common_days=len(common),matched_phase=delta(v1,v2))
        result['rg']['phase_by_G_half_periods']=[]
        for h in result['G']['halves']:
            trial=86400/h['period_s']
            result['rg']['phase_by_G_half_periods'].append((fit(b,trial)['phase1']-fit(a,trial)['phase1']+.5)%1-.5)
        for k,d in [('g',a),('r',b)]:
            year=2014+np.searchsorted([2457023.5,2457388.5,2457754.5,2458119.5,2458484.5,2458849.5,2459215.5,2459580.5,2459945.5,2460310.5,2460676.5,2461041.5],d[0]+2459000)
            result[k]['by_year']={str(yr):dict(n=int(sum(year==yr)),**fit(d[:,year==yr],f)) for yr in sorted(set(year)) if sum(year==yr)>=18}
    if (root/'ccd.csv').exists():result['AF']=af()
    return result
if __name__=='__main__':print(json.dumps(compute(),indent=2))

