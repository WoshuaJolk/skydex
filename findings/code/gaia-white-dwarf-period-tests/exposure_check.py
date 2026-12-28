"""Sensitivity at the 68.84 s Gaia period, not an upper limit on intrinsic variability."""
from pathlib import Path
from collections import defaultdict
import numpy as np
import csv

def read(path):
    with path.open(encoding='utf8') as f:
        return list(csv.DictReader(f))

def experiment(root):
    sid='4525742661987823104'
    ref=next(r for r in read(root/'catalog.csv') if r['id']==sid)
    p=float(ref['period_min'])*60
    observed=float(ref['pp_mmag'])*np.sinc(30/p)
    data=defaultdict(list)
    for file in sorted(root.glob('ztf_epochs_*.csv')):
        for r in read(file):
            data[r['oid']].append([float(r[k]) for k in ('hjd','mag','magerr')])
    for source in read(root/'ztf_targets.csv'):
        if source['source_id']!=sid:
            continue
        oid=source['oid']
        t,y,e=np.array(sorted(data[oid])).T
        w=e**-2
        ang=2*np.pi*(t-t[0])*86400/p
        a=np.column_stack([np.cos(ang),np.sin(ang)])
        a-=np.average(a,axis=0,weights=w)
        b=np.linalg.pinv(a/e[:,None])
        yy=(y-np.average(y,weights=w))/e
        days,idx=np.unique(np.floor(t),return_inverse=True)
        parts=np.zeros((len(days),2))
        np.add.at(parts,idx,b.T*yy[:,None])
        rng=np.random.default_rng(int(oid))
        simulated=np.vstack([(rng.integers(0,2,size=(500,len(days)),dtype=np.int8)*2-1)@parts for _ in range(40)])
        threshold=np.quantile(2000*np.linalg.norm(simulated[:10000],axis=1),.99)
        phases=rng.uniform(0,2*np.pi,10000)
        unit=np.column_stack([np.cos(phases),np.sin(phases)])
        recovery=np.mean(2000*np.linalg.norm(simulated[10000:]+observed/2000*unit,axis=1)>threshold)
        yield [oid,source['band'],len(t),round(observed,3),round(threshold,3),round(2000*np.linalg.norm(b@yy),3),round(float(recovery),4)]
if __name__=='__main__':
    for row in experiment(Path(__file__).resolve().parent):
        print(*row)

