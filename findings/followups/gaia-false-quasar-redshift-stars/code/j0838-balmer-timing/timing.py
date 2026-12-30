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

def run():
    parts = []
    for sector,t,y in sorted(series("5302"),key=lambda row: row[0]):
        fit = BoxLeastSquares(t,np.clip(y,-10,10),dy=1.)
        b = fit.power(1/np.arange(18,.4,-.00042),np.array([5,10,18,32,54])/1440,oversample=4)
        j = b.power.argmax()
        print("sector, strongest period (min)", sector, round(b.period[j]*1440,5))
        if abs(b.period[j]*1440/126.629-1)<.003:
            center = b.transit_time[j]+round((np.median(t)-b.transit_time[j])/b.period[j])*b.period[j]
            parts.append((t,y,center,b.period[j]))
    u = np.array([r[2] for r in parts])
    n = round((u[-1]-u[0])*1440/126.629)
    for j in [0,-3,-1,1,-2,2,3]:
        pp = (u[-1]-u[0])/(n+j)
        subset = [(t,y,c,pp) for t,y,c,_ in parts]
        p,t0,w = refine(subset,18)
        ph = [(float(a["btjd"])-t0)/p%1 for a in read("epochs.csv")]
        score = []
        for t,y,c,_ in subset:
            offset = abs(dt(t,p,t0))
            score.append((np.mean(y[(offset>w)&(offset<=2*w)])-np.mean(y[offset<w/2]))*np.sqrt(sum(offset<w/2)))
        print("cycle offset, period, epoch, width, phases and dip contrasts", j, p*1440,t0,w,np.round(ph,4),np.round(score,1),flush=True)
        if j==0:
            g = read("gaia.csv")
            lag = dt(np.array([float(a["btjd"]) for a in g]),p,t0)
            print("deep Gaia offsets",lag[[a["deep"]=="1" for a in g]],"number in half-depth window",sum(abs(lag)<w/2))
            for k in [2,0]:
                sample = subset[k:] if k else subset[-5:]
                a,b,c = refine(sample,18)
                print("shorter cadence only",len(sample),a*1440,b,c,[(float(r["btjd"])-b)/a%1 for r in read("epochs.csv")])
            for sector in (62,63,64,89,90):
                row=max((r for r in read("pixels.csv") if int(r["sector"])==sector),key=lambda r:float(r["drop_e_s"]))
                print("brightest difference pixel distance",sector,np.hypot(float(row["dx_pix"]),float(row["dy_pix"])))
if __name__=="__main__":
    run()
