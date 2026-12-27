"""Offline tests and display for J1828+3236. Run from any directory."""
from pathlib import Path
import numpy as np
from astropy.timeseries import LombScargle
from scipy.optimize import minimize_scalar
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

root = Path(__file__).resolve().parent
data = np.genfromtxt(root / 'ztf.csv', delimiter=',', names=True, dtype=None, encoding='ascii')
freq = 3.5394034   # Gaia DR4 hybrid_frequency, cycles per day
print("Trial double period (hours)", 48/freq)


def blind(t, y):
    model = LombScargle(t, np.clip(y, -.6, .8))
    step = .08/np.ptp(t)
    grid = np.arange(.45, 12., step)
    peak = grid[np.argmax(model.power(grid, method='fast'))]
    result = minimize_scalar(lambda x: -model.power(peak+x), bounds=(-step, step),
                             method='bounded', options={'xatol': 1e-11})
    return 24/(peak+result.x), -result.fun


def contrast(t, y, p, w=.04):
    # Resample integer HJD days together to preserve within-night associations.
    use = (abs(p)<w) | (abs(p-.5)<w)
    night = np.unique(np.floor(t[use]), return_inverse=True)[1].ravel()
    a = y[use]
    group = p[use]>.25
    n = night.max()+1
    counts = np.random.default_rng(4592).multinomial(n, np.ones(n)/n, 5000)[:, night]
    def med(mask):
        k = np.flatnonzero(mask)
        k = k[np.argsort(a[k])]
        u = counts[:,k].cumsum(axis=1)
        b = (a[k[np.argmax(2*u >= u[:, -1:], axis=1)]] +
             a[k[np.argmax(2*u > u[:, -1:], axis=1)]])/2
        b[u[:, -1]==0] = np.nan
        return b
    v = med(~group)-med(group)
    return [sum(~group), sum(group), n, np.median(a[~group])-np.median(a[group]),
            *np.nanpercentile(v,[2.5,97.5])]


def shape_check(t, y, p):
    # Shared shape plus one offset contrast. Allow for uneven phase coverage.
    a = 4*np.pi*np.outer(p, np.arange(1,7))
    diff = ((abs(p)<.04)*.5 - (abs(p-.5)<.04)*.5)
    x = np.column_stack((np.ones(len(t)), np.cos(a), np.sin(a), diff))
    z = np.clip(y, -.6, .8)
    inv = np.linalg.pinv(x)
    coeff = inv@z
    day = np.unique(np.floor(t), return_inverse=True)[1].ravel()
    per_day = np.bincount(day, weights=inv[-1]*(z-x@coeff))
    ss = np.sum((z-x@coeff)**2)
    # Also compare against a less constrained double-period Fourier series.
    a = 2*np.pi*np.outer(p, np.arange(1,13,2))
    wide = np.column_stack((x[:,:-1], np.cos(a), np.sin(a)))
    def bic(model):
        res = z-model@np.linalg.lstsq(model,z,rcond=None)[0]
        return len(t)*np.log(res@res/len(t))+model.shape[1]*np.log(len(t))
    base = bic(x[:,:-1])
    return coeff[-1],np.linalg.norm(per_day),base-bic(x),base-bic(wide)


fig, axes = plt.subplots(2, 2, figsize=(10, 6.5), sharex=True, sharey='row',
                         gridspec_kw={'height_ratios':[2.2,1]}, layout='constrained')
for col, band in enumerate(('zg','zr')):
    color = ['#067459','#a43c21'][col]
    for row, label in enumerate(('target','neighbor')):
        a = np.sort(data[(data['object']==label)&(data['filtercode']==band)], order='hjd')
        assert len(np.unique(a['oid'])) == 1
        t = a['hjd']-2459000
        y = a['mag']-np.median(a['mag'])
        p = (t*freq/2-.18+.25)%1-.25
        print(label, band, len(t), 'power at Gaia frequency', LombScargle(t,y).power(freq))
        if row==0:
            print('blind peak (hours, power)', blind(t,y))
            print('contrast, day-cluster SE, BIC gains (one contrast, free harmonics)',
                  np.round(shape_check(t,y,p),5))
            for mask in (t<np.median(t), t>=np.median(t)):
                print('half', np.round(contrast(t[mask],y[mask],p[mask]),5))
        for w in (.025,.04,.055):
            print(w,'n1 n2 days diff 95% interval',np.round(contrast(t,y,p,w),5))
        ax = axes[row,col]
        ax.axhline(0,color='#b6c0c6',lw=.7)
        for pos in (0,.5):
            ax.axvspan(pos-.04,pos+.04,color='#ecc971',alpha=.23)
        ax.scatter(p,y,s=6,alpha=.19,c=color,edgecolors='none')
        mid = np.arange(-9,30)/40
        values = [np.median(y[abs(p-v)<.0125]) for v in mid]
        ax.plot(mid,values,'o-',color=color,ms=3.5,lw=1.7)
        ax.set_title(('J1828+3236' if not row else 'Neighbor at 3.28 arcsec')+
                     '   /   ZTF '+band[-1]+'   /   '+str(len(y))+' points',loc='left',fontsize=11)
        ax.set(xlim=(-.25,.75),ylim=(.46,-.24) if not row else (.15,-.15))
        if col==0:
            ax.set_ylabel('Relative mag')
        if row:
            ax.set_xlabel('Phase at 13.5616 hours')
fig.suptitle('J1828+3236    |    Alternating dips in two filters',fontsize=16)
out = root.parents[1] / 'assets' / root.name
out.mkdir(exist_ok=True,parents=True)
fig.savefig(out/'figure.webp',dpi=150,pil_kwargs={'quality':87})
