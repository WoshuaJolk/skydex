"""Test the seven fixed ephemerides on the additional TESS sectors.
Run after check_tess.py with the same cutouts directory as the argument.
"""
import csv,io,sys,zipfile
from pathlib import Path
import numpy as np
import pandas as pd
from astropy.io import fits
from check_tess import check

N=9999
GRID=1024

def score(row,path,rng):
    t,f=check(row,path,series=True)
    with zipfile.ZipFile(path) as z:
        with fits.open(io.BytesIO(z.read(next(n for n in z.namelist() if n.endswith('.fits'))))) as hd:
            dt=hd[1].header['TIMEDEL']*1440
    P,t0,w=[float(row[k]) for k in ('period_d','mid_eclipse_bjd_tdb','length_min')]
    cycles=(t-t0)/P
    ang=2*np.pi*cycles
    Q=np.linalg.qr(np.column_stack([np.ones_like(t),np.sin(ang),np.cos(ang),np.sin(2*ang),np.cos(2*ang)]),mode='reduced')[0]
    res=(f-Q @ (Q.T @ f))/f.std()
    choices=np.arange(GRID)/GRID
    day=(t-t.min()).astype(int)
    totals=np.zeros((N+1,7))
    for d in np.unique(day):
        ix=day==d
        phase=cycles[ix]-np.rint(cycles[ix])
        dist=phase[None,:]-choices[:,None]
        dist=abs(dist-np.rint(dist))*P*1440
        H=np.clip((w+dt)/2-dist,0,min(w,dt))/dt
        # Project each assembled template off the five nuisance columns.
        stats=np.column_stack([H @ res[ix],(H*H).sum(axis=1),H @ Q[ix]])
        totals+=stats[np.r_[0,rng.integers(GRID,size=N)]]
    return totals[:,0]/np.sqrt(totals[:,1]-(totals[:,2:]**2).sum(axis=1))

def main(cache):
    path=Path(__file__).with_name('tess_checks.csv')
    rng=np.random.default_rng(20261224)
    trials={}
    for row in csv.DictReader(path.open()):
        if row['sample']!='extra': continue
        star=row['star']
        key=star.split()[-1][:5]
        data=cache/(key+'_s'+row['sector']+'.zip')
        trials.setdefault(star,[]).append(score(row,data,rng))
    rows=[]
    for star,a in trials.items():
        scores=np.sum(a,axis=0)/np.sqrt(len(a))
        k=int((scores[1:]>=scores[0]).sum())
        rows.append((star,len(a),scores[0],k,N,(k+1)/(N+1)))
    out=pd.DataFrame(rows,columns='star sectors signed_score exceedances draws p_one_sided'.split())
    out=out.sort_values('p_one_sided')
    out['p_holm']=(out.p_one_sided*np.arange(len(out),0,-1)).cummax().clip(upper=1)
    out.to_csv(sys.stdout,index=False,float_format='%.8g')

if __name__=='__main__':
    main(Path(sys.argv[1]))
