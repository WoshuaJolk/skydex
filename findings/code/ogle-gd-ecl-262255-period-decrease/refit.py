"""Period estimates for OGLE-GD-ECL-262255. See README.md for assumptions and provenance."""
from pathlib import Path
import sys
import numpy as np
import pandas as pd
from scipy.linalg import orth
from scipy.optimize import least_squares

here = Path(__file__).resolve().parent
base = 1.5675 * 86400
# Only for comparisons and null simulations. Flink v1 eph.npz and v2, page 1.
ref_p = 1.5675103765465148 * 86400
ref_d = -12.023538720945652
years = np.arange(2022,2027)
grid = np.arange(-648.,649.,4.)

def year(t):
    return 2000 + (t-1545.)/365.25

def ref_period(t):
    return ref_p / (1 - ref_d * ((t-8000.)/365.25) / ref_p)

def angle(t, pivot, offset, drift):
    u = (t - pivot) * 86400. / (base + offset)
    return 2*np.pi*(u - .5*(drift/(86400.*365.25))*u*u)

class Fit:
    def __init__(self, d, pivot=None, flat=False, separate=False, harmonics=(2,), neighbor=False):
        self.t = d.t.to_numpy()
        self.pivot = self.t.mean() if pivot is None else pivot
        self.w = np.ones(len(d)) if flat else d.w.to_numpy()
        self.harmonics = harmonics
        self.b = pd.get_dummies(d.bandsite,dtype=float).to_numpy()
        self.separate = separate
        self.days = np.unique(np.floor(self.t),return_inverse=True)[1]
        # Include intercepts by original season and site/filter plus z and z^2 trends.
        n = pd.get_dummies(d.bandsite+'_'+d.season.astype(str),dtype=float).to_numpy()
        z = d.z.to_numpy()[:,None]
        n = np.column_stack([n,self.b*z,self.b*z*z])
        if neighbor:
            q = 2*np.pi*self.t[:,None]/1.46653*np.arange(1,3)
            n = np.column_stack([n,np.cos(q),np.sin(q)])
        self.Q = orth(n*self.w[:,None])
        self.y = self.project(d.f.to_numpy()*self.w)

    def project(self,a):
        return a - self.Q@(self.Q.T@a)

    def resid(self,q):
        ph = angle(self.t,self.pivot,q[0],q[1] if len(q)>1 else 0.)
        a = np.outer(ph,self.harmonics)
        x = np.column_stack([np.cos(a),np.sin(a)])
        if self.separate:
            x = np.column_stack([x*b[:,None] for b in self.b.T])
        x = self.project(x*self.w[:,None])
        return self.y - x@np.linalg.lstsq(x,self.y,rcond=None)[0]

    def solve(self,start,days=1):
        def jac(q):
            return np.array([(self.resid(q+h)-self.resid(q-h))/.04 for h in np.eye(len(q))*.02]).T
        fit = least_squares(self.resid,np.atleast_1d(start),jac=jac,ftol=1e-12,xtol=1e-11)
        if not fit.success:
            raise RuntimeError(fit.message)
        # Linearized day-cluster sandwich errors for the profiled fit.
        groups = np.unique(np.floor(self.t/days),return_inverse=True)[1]
        s = [np.linalg.norm(np.bincount(groups,i*fit.fun)) for i in np.linalg.pinv(fit.jac)]
        return fit.x,np.array(s)

    def axes(self,offset,rate):
        a = 2*angle(self.t[:,None],self.pivot,offset,rate)
        u = self.project(self.w[:,None]*np.cos(a))
        v = self.project(self.w[:,None]*np.sin(a))
        u /= np.linalg.norm(u,axis=0)
        v -= u*(u*v).sum(0)
        v /= np.linalg.norm(v,axis=0)
        return u.T,v.T

    def best(self):
        # Scan even the weaker site and aperture controls over the same range.
        u,v = self.axes(grid,0.)
        return grid[((u@self.y)**2 + (v@self.y)**2).argmax()]

    def simulate(self, rng, runs=2000, days=1, fitted=None, no_signal=False):
        # Null uses the old clock, refitting amplitude, phase and nuisance within each year.
        # The omitted nuisance prediction has zero projection onto the search bases.
        u,v = self.axes(grid,0.)
        if no_signal:
            r = self.y
        elif fitted is None:
            old = self.pivot
            self.pivot = 8000.
            r = self.resid([ref_p-base,ref_d])
            self.pivot = old
        else:
            r = self.resid([fitted])
        groups = np.unique(np.floor(self.t/days),return_inverse=True)[1]
        out = []
        for _ in range(runs//200):
            draws = rng.choice([-1.,1.],size=(groups.max()+1,200))
            f = (self.y-r)[:,None] + draws[groups]*r[:,None]
            gain = (u@f)**2+(v@f)**2
            if no_signal:
                out.extend(gain.max(axis=0))
                continue
            i = gain.argmax(0)
            j = np.clip(i,1,len(grid)-2)
            a,b,c = (gain[j+k,np.arange(len(i))] for k in (-1,0,1))
            out.extend(grid[i]+np.where(i==j,2*(a-c)/(a-2*b+c),0.))
        return np.array(out)

def slope(x,y):
    u = x-np.mean(x)
    return u@y/(u@u)

def annual(d,label,by='year',**opts):
    fits = [Fit(d[d[by]==k],**opts) for k in years]
    x = np.array([year(f.pivot) for f in fits])
    p,e = np.array([f.solve(f.best()) for f in fits])[:,:,0].T
    print(label, 'offsets',p.round(1),'SE',e.round(1),'slope',round(slope(x,p),2))
    return fits,x,p,e

def apertures():
    a = pd.read_csv(here/'apertures.csv')
    a['year'] = a['season'] = np.floor(year(a.t)).astype(int)
    a['z'] = (a.width-a.width.median()).clip(-1.5,1.5)
    for col in ['y15','y20','y25','y30','y40']:
        # Per aperture, keep finite values within four robust scales of each group median.
        a['f'] = a[col]
        g = a.groupby(['year','bandsite']).f
        dif = abs(a.f-g.transform('median'))
        mad = 1.4826*dif.groupby([a.year,a.bandsite]).transform('median')
        a['w'] = 1/mad
        h = a[(g.transform('count')>=8)&(dif<4*mad)&a.z.notna()].copy()
        h['bandsite'] += h.year.astype(str)
        annual(h,col+' N='+str(len(h)))

def main():
    d = pd.read_csv(here/'atlas.csv')
    d['year'] = np.floor(year(d.t)).astype(int)
    assert len(d)==1986 and (d.w>0).all()
    print('Offsets from',base,'s. Slopes in s/yr.')
    fits,x,p,e = annual(d,'primary')
    rng = np.random.default_rng(20261230)
    draws = np.array([f.simulate(rng,fitted=o) for f,o in zip(fits,p)])
    print('bootstrap SD by year',draws.std(axis=1,ddof=1).round(2))
    print('2026 minus 2022',p[-1]-p[0],'+/-',(draws[-1]-draws[0]).std(ddof=1))
    for i in range(3):
        print('starting',years[i],slope(x[i:],p[i:]),'+/-',slope(x[i:],draws[i:]).std(ddof=1))
    print('bootstrap 2.5 / 97.5 percentiles',np.quantile(slope(x,draws),[.025,.975]))
    table = pd.DataFrame(dict(epoch=x,period=base+p,error=draws.std(axis=1,ddof=1),reference=ref_period(np.array([f.pivot for f in fits])),
                              count=[len(f.t) for f in fits],days=[f.days.max()+1 for f in fits]))
    print(table.round(4).to_string(index=False))
    if len(sys.argv)>1:
        table.to_csv(sys.argv[1],index=False,float_format='%.6f')
    print('reference endpoint difference',table.reference.iloc[-1]-table.reference.iloc[0])
    print('linearized slope SE',np.linalg.norm((x-x.mean())*e)/np.sum((x-x.mean())**2))
    print('drop each year',[round(float(slope(np.delete(x,i),np.delete(p,i))),2) for i in range(5)])
    rng = np.random.default_rng(262255)
    for block in [1,7]:
        sims = np.array([f.simulate(rng,days=block) for f in fits])
        slopes = slope(x,sims)
        print(block,'day blocks, null draws <= observed',sum(slopes<=slope(x,p)),'of',len(slopes),
              'null quantiles',np.quantile(slopes,[.025,.5,.975]).round(2))
    # With no periodic component, can noise at the real sampling mimic each peak?
    for k,f in zip(years,fits):
        u,v = f.axes(grid,0.)
        gain = ((u@f.y)**2+(v@f.y)**2).max()
        draws = f.simulate(rng,no_signal=True)
        print('no wave',k,'gain',round(gain,2),'matches',sum(draws>=gain),'of',len(draws))
    annual(d,'archive seasons',by='season')
    annual(d,'flat weights',flat=True)
    annual(d.assign(w=np.sqrt(d.w)),'square-root weights')
    for fraction in [.05,.10,.25]:
        cut = d.groupby(['year','bandsite']).w.transform('quantile',q=fraction)
        subset = d[d.w>=cut]
        annual(subset,'flat excluding bottom '+str(fraction)+' N='+str(len(subset)),flat=True)
    annual(d,'nearby binary',neighbor=True)
    annual(d,'four harmonics',harmonics=(1,2,3,4))
    annual(d,'separate waveforms',separate=True)
    tests = {b:d[d.bandsite.str.contains(b)] for b in 'CSco'}
    for b,h in tests.items():
        annual(h,b)
    apertures()

    # Secondary, phase-connected fit. Start from a 2D search over the same period interval.
    model = Fit(d,10500.)
    pairs = np.array([(o,r) for r in np.arange(-144.,145.,12.) for o in np.arange(-648.,649.,12.)])
    gains = []
    for batch in np.array_split(pairs,48):
        u,v = model.axes(*batch.T)
        gains.extend((u@model.y)**2+(v@model.y)**2)
    best,err = model.solve(pairs[np.argmax(gains)])
    print('coherent offset and effective slope',best.round(3),'SE',err.round(3))
    for label,h in {**tests,**{str(k):d[d.year!=k] for k in years}}.items():
        v,s = Fit(h,10500.).solve(best)
        print('coherent subset or omitted year',label,round(v[1],2),round(s[1],2))
    print('coherent four harmonics by channel',Fit(d,10500.,separate=True,harmonics=(1,2,3,4)).solve(best))

if __name__=='__main__':
    main()

