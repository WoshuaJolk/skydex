"""Reproduce the fixed-period ZTF g/r checks. Run with Python 3 and NumPy."""
from pathlib import Path
import csv
from collections import defaultdict
import numpy as np

def read(path):
    with path.open(encoding='utf8') as stream:
        return list(csv.DictReader(stream))

def score(t, y, e, freq):
    x = 2*np.pi*freq*(t-t[0])
    a = np.column_stack([np.ones(len(t)), np.cos(x), np.sin(x)])
    fit = np.linalg.lstsq(a/e[:,None], y/e, rcond=None)[0]
    power = 1-np.sum(((y-a@fit)/e)**2)/np.sum(((y-np.average(y,weights=e**-2))/e)**2)
    return power, 2000*np.linalg.norm(fit[1:]), np.arctan2(fit[2],fit[1])/(2*np.pi)

def measure(rows, freq, seed):
    t,y,e = np.asarray([[float(r[k]) for k in ('hjd','mag','magerr')] for r in rows]).T
    t = t-t[0]+float(rows[0]['hjd'])
    w = e**-2
    n = len(t)
    p,amp,_ = score(t,y,e,freq)
    # Compare against nearby daily aliases. Keep the trial frequency fixed.
    trial = [freq+j*v for j in (-2,-1,1,2) for v in (1.,1.00273791)]
    alias = max(score(t,y,e,f)[0] for f in trial)
    def half_phase(s):
        return score(t[s]-t[0],y[s],e[s],freq)[2]+(t[s][0]-t[0])*freq
    drift = (half_phase(slice(n//2,None))-half_phase(slice(None,n//2))+.5)%1-.5
    # Randomly flip the sign of each night's centred residuals as a unit.
    # The test statistic is the weighted RSS drop for adding the sinusoid.
    ang=2*np.pi*freq*(t-t[0])
    a=np.column_stack([np.cos(ang),np.sin(ang)])
    a-=np.average(a,axis=0,weights=w)
    q=np.linalg.qr(a/e[:,None],mode='reduced')[0]
    nights,group=np.unique(np.floor(t),return_inverse=True)
    by_night=np.zeros((len(nights),2))
    np.add.at(by_night,group,q*((y-np.average(y,weights=w))/e)[:,None])
    observed=np.sum(by_night.sum(axis=0)**2)
    rng=np.random.default_rng(seed)
    exceed=0
    for _ in range(20):
        signs=rng.integers(0,2,size=(500,len(nights)),dtype=np.int8)*2-1
        exceed+=int(np.sum(np.sum((signs@by_night)**2,axis=1)>=observed))
    return [n,len(nights),round(float(p),6),round(float(alias),6),round(float(amp),3),
            round(float(drift),5),exceed]

def run(root):
    targets={r['oid']:r for r in read(root/'ztf_targets.csv')}
    groups=defaultdict(list)
    for src in sorted(root.glob('ztf_epochs_*.csv')):
        for r in read(src):
            groups[r['oid']].append(r)
    assert set(targets)==set(groups)
    result=[]
    for oid,meta in targets.items():
        visits=sorted(groups[oid],key=lambda r:float(r['hjd']))
        x=measure(visits,1440/float(meta['period_min']),int(oid))
        result.append([meta['source_id'],meta['band'],oid,*x])
    return result

if __name__=='__main__':
    root=Path(__file__).resolve().parent
    table=run(root)
    with (root/'ztf_results.csv').open(encoding='utf8') as stream:
        dest=list(csv.reader(stream))[1:]
    assert len(dest)==len(table)
    for x,y in zip(table,dest):
        assert x[:3]==y[:3] and np.allclose(np.asarray(x[3:],float),np.asarray(y[3:],float),rtol=0,atol=1.e-5)
        print(*x)

