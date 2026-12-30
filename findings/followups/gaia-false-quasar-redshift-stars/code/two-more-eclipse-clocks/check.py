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

def run(row):
    sid = row['source_id']
    key = sid[:4]
    other = {'6429':1/39.8604621887207,'5198':0.0412112,'4871':1/0.48787664290308286}[key]
    print(sid,'comparison hours',other*24)
    parts = []
    grid = 1/np.arange(18,.4,-.00042)
    widths = np.array([5,10,18,32,54])/1440
    for sector,t,y in series(key):
        fit = BoxLeastSquares(t,np.clip(y,-10,10),dy=1.)
        b = fit.power(grid,widths,oversample=4)
        j = b.power.argmax()
        old = fit.power([other],widths[widths<other],oversample=4)
        print('sector',sector,'peak h, depth/S.E., comparison depth/S.E.',
              round(24*b.period[j],7),round(b.depth_snr[j],2),round(old.depth_snr[0],2))
        if str(sector) in row['fit_sectors'].split(','):
            parts.append((t,y,b.transit_time[j],b.period[j]))
    p,t0,w = refine(parts,{'6429':9,'5198':13,'4871':31}[key])
    print('TESS only: hours, center BTJD, width (min)',p*24,t0,w)
    # Compare times modulo P so that the choice of reference cycle is immaterial.
    assert abs(p*24-float(row['period_h']))<.00001 and abs(dt(float(row['t0_btjd']),p,t0))<.1
    g = [r for r in read('gaia.csv') if r['source_id']==sid]
    t,y = np.array([(float(a['btjd']),float(a['g_mag'])) for a in g]).T
    y -= np.median(y)
    dip = y>=float(row['cut_mag'])
    lag = dt(t,p,t0)
    print('Gaia dip offsets (min)',np.round(lag[dip],2),'other visits inside',sum((abs(lag)<w/2)&~dip))
    for b in [p,other]:
        x = np.sort(t[dip]%b)
        arc = b-max(np.diff(np.r_[x,x[0]+b]))
        print('minimum interval covering all Gaia drops (min)', round(arc*1440,3))
    if key=='4871':
        tn,yn = np.array([(float(a['btjd']),float(a['g_mag'])) for a in read('companion.csv')]).T
        j = np.argmin(abs(tn[None,:]-t[dip,None]),axis=1)
        print('neighbour seconds, mag deviations',np.round(86400*(tn[j]-t[dip]),4),np.round(yn[j]-np.median(yn),5))
    return p,t0,w

if __name__=='__main__':
    for row in read('catalog.csv'):
        run(row)
