"""Re-run each sector search and test the TESS ephemeris against Gaia."""
from pathlib import Path
import csv
import numpy as np
from astropy.timeseries import BoxLeastSquares
from scipy.optimize import least_squares
from scipy.special import expit
root = Path(__file__).resolve().parent

def read(name):
    with (root / name).open() as stream:
        return list(csv.DictReader(stream))

def dt(t, p, t0):
    return ((t-t0+p/2) % p-p/2)*1440

def series(key):
    for f in sorted(root.glob(key+'_s*.csv')):
        if f.stem.endswith('b'):
            continue
        files = [f]
        if f.with_name(f.stem+'b.csv').exists():
            files.append(f.with_name(f.stem+'b.csv'))
        t,y = np.vstack([np.loadtxt(a, delimiter=',', skiprows=1) for a in files]).T
        yield int(f.stem.split('_s')[1]), t, y

def refine(parts, scale):
    # Use only independently recurring TESS peaks and a linear cycle count.
    centers = np.array([a[2]+round((np.median(a[0])-a[2])/a[3])*a[3] for a in parts])
    p = np.median([a[3] for a in parts])
    n = np.rint((centers-centers[0])/p)
    p, t0 = np.polyfit(n,centers,1)
    t,y,s = np.hstack([np.vstack([v,w,np.full(len(v),j)]) for j,(v,w,_,_) in enumerate(parts)])
    t0 += round((np.median(t)-t0)/p)*p
    use = abs(dt(t,p,t0)) < min(3*scale,p*1440*.45)
    T,Y,S = t[use],y[use],s[use].astype(int)
    m = len(parts)
    def residual(a):
        shift, dp, width, edge = a[:4]
        lag = dt(T,p+dp/86400,t0+shift/1440)
        return a[4+S]+a[4+m+S]*expit((width/2-abs(lag))/edge)-Y
    init = np.r_[0,0,scale,2,np.zeros(m),-np.ones(m)]
    lo = np.r_[-scale,-10,.35*scale,.35,np.full(m,-4),np.full(m,-40)]
    hi = np.r_[scale,10,2*scale,15,np.full(m,4),np.zeros(m)]
    a = least_squares(residual,init,bounds=(lo,hi),loss='soft_l1',max_nfev=90,x_scale='jac').x
    return p+a[1]/86400, t0+a[0]/1440, a[2]


from astropy.timeseries import LombScargle
from scipy.optimize import minimize_scalar

def run(row):
    sid=row['source_id']
    key=sid[:4]
    g=[a for a in read("gaia.csv") if a['source_id']==sid]
    gd=np.array([float(a['btjd']) for a in g if int(a['deep'])])
    print(sid, 'Gaia drops', [float(a['dG']) for a in g if int(a['deep'])])
    z=[a for a in read("ztf.csv") if a['source_id']==sid]
    for band in ['zg','zr','zi','all']:
        a=[v for v in z if band=='all' or v['band']==band]
        if len(a)<50:continue
        t,y=np.array([(float(v['btjd']),float(v['rel'])) for v in a]).T
        cap=max(.1,7*1.4826*np.median(abs(y)))
        ls=LombScargle(t,np.clip(y,-cap,cap))
        f,b=ls.autopower(minimum_frequency=.2,maximum_frequency=25,samples_per_peak=6,method='fast')
        j=f[b.argmax()]
        print('ZTF',band,len(t),1440/j)
        if key=='1854' and band=='all':
            best=minimize_scalar(lambda h:-ls.power(h),bounds=(j-.0001,j+.0001),method='bounded', options={'xatol':1e-10}).x
            ph=np.sort((gd*best)%1)
            print('refined min',1440/best,'Gaia phase span',1-max(np.diff(np.r_[ph,ph[0]+1])))
    grid=1/np.arange(18,.4,-.00042)
    widths=np.array([5,10,18,32,54])/1440
    parts=[]
    for sector,t,y in sorted(series(key),key=lambda v:v[0]):
        b=BoxLeastSquares(t,np.clip(y,-10,10),dy=1.).power(grid,widths,oversample=4)
        j=b.power.argmax()
        per=b.period[j]
        print('TESS',sector,per*1440)
        if key=='1854' or (key=='5185' and sector==4):continue
        u=b.transit_time[j]+round((np.median(t)-b.transit_time[j])/per)*per
        parts.append((t,y,u,per))
    if not parts:return
    gap=parts[-1][2]-parts[0][2]
    count=round(gap/np.median([a[-1] for a in parts]))
    for shift in range(-3,4):
        trial=gap/(count+shift)
        p,c,w=refine([(t,y,u,trial) for t,y,u,_ in parts],18)
        lags=dt(gd,p,c)
        score=[]
        for t,y,_,_ in parts:
            lag=abs(dt(t,p,c))
            m=lag<w/2
            ref=(lag>=w)&(lag<=2*w)
            score.append((np.mean(y[ref])-np.mean(y[m]))*np.sqrt(m.sum()) if m.any() and ref.any() else np.nan)
        print('count shift, period (min), epoch, width, sector contrasts, Gaia offsets (min)',shift,round(p*1440,7),round(c,7),round(w,2),np.round(score,1),np.round(lags,2))
if __name__=='__main__':
    for row in read('catalog.csv'):run(row)
