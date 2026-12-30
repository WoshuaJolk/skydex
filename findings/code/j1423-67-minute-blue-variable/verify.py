"""Offline checks for TIC 1043031031. Run with Python 3 from any directory."""
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.optimize import minimize_scalar
from astropy.timeseries import LombScargle
from scipy.stats import f as ftest

here = Path(__file__).resolve().parent
ids = ['5898939673264802304', '5898939668966875136', '5898939668967087104']
g = pd.read_csv(here / 'gaia.csv', dtype={'source_id':str})
stars = [g[g.source_id==sid].sort_values('btjd') for sid in ids]
target = stars[0]
epochs = target.btjd.to_numpy()-3000
error = (2.5/np.log(10)*target.g_flux_error/target.g_flux).to_numpy()
def scan(t, y, e, lo, hi):
    ls = LombScargle(t,y,e)
    step = 1/(10*np.ptp(t))
    nu = np.arange(lo,hi,step)
    power = ls.power(nu,method='fast',assume_regular_frequency=True)
    ii = np.argpartition(power,-25)[-25:]
    guess = nu[ii[ls.power(nu[ii],method='cython').argmax()]]
    r = minimize_scalar(lambda f:-ls.power(f),bounds=(guess-2*step,guess+2*step),
                        method='bounded',options={'xatol':1e-12})
    return r.x,-r.fun

def fit(t,y,e,f,modes):
    z = np.stack([np.ones(len(t))]+[fn(2*np.pi*t*h*f)
                  for h in modes for fn in (np.cos,np.sin)],axis=1)/e[:,None]
    b = np.linalg.lstsq(z,y/e,rcond=None)[0]
    return b,np.sum((y/e-z@b)**2)

def check(t,y,e,f):
    b,_=fit(t,y,e,f,[1])
    _,s1=fit(t,y,e,f,[1,2])
    _,s2=fit(t,y,e,f,[1,2,.5,1.5])
    p=ftest.sf(max((s1/s2-1)*(len(t)-7)/4,0),4,len(t)-7)
    return np.arctan2(b[2],b[1])/(2*np.pi),2*np.hypot(*b[1:]),p

def run():
    t,y,e=epochs,-target.g_mag.to_numpy(),error
    f,p=scan(t,y,e,.05,100)
    phi,pp,dbl=check(t,y,e,f)
    print('Gaia period (min), reference maximum (BJD TDB), pp mag, p(2P)',1440/f,2460000+phi/f,pp,dbl)
    print('Matched Gaia transits, fixed-frequency power and semi-amplitude in e/s')
    times=[v.btjd.to_numpy() for v in stars]
    idx=[abs(times[0][:,None]-tt).argmin(axis=1) for tt in times]
    take=np.all([abs(tt[ii]-times[0])*86400<10 for tt,ii in zip(times,idx)],axis=0)
    for d,i in zip(stars,idx):
        a=d.iloc[i[take]]
        assert a.transit_id.is_unique
        ls=LombScargle(a.btjd-3000,a.g_flux,a.g_flux_error)
        print(a.source_id.iloc[0],len(a),ls.power(f),np.linalg.norm(ls.model_parameters(f)[1:]))
    curves=[('Gaia G',t,y,e)]
    for n in [11,65,101,102]:
        d=pd.read_csv(here/f's{n}.csv')
        t=d.btjd.to_numpy()-3000
        e=np.ones_like(t)
        hi=min(150,.5/np.median(np.diff(t)))
        a=d.psf.to_numpy()
        nu,pow0=scan(t,a,e,3,hi)
        ph,_,p2=check(t,a,e,f)
        print(n,len(d),'P, power, phase offset, nominal p(2P)',1440/nu,pow0,(ph-phi+.5)%1-.5,p2)
        print('Other apertures, blind periods (min)',[1440/scan(t,d[k].values,e,3,hi)[0] for k in ['center','raw']])
        curves.append((f'TESS {n}',t,a,e))
    print('Baseline (yr)', (max(v[1].max() for v in curves)-epochs.min())/365.25)
    print(pd.read_csv(here/'centroids.csv').groupby('filter').proj.agg(['size','median']))
    return f,phi,curves
def plot(f,phi,curves):
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    fig,axes=plt.subplots(5,1,figsize=(8.4,8.7),sharex=True)
    for i,(ax,(name,t,y,e)) in enumerate(zip(axes,curves)):
        x=(t*f-phi+.5)%1-.5
        y=y-np.median(y)
        if not i:
            ax.errorbar(x,1000*y,1000*e,fmt='.',ms=6,color='#12665f',alpha=.87,elinewidth=.8)
            ax.set_ylim(-64,67)
        else:
            y=y-np.mean(y)
            for j in range(16):
                u=y[np.floor((x+.5)*16)==j]
                ax.errorbar((j+.5)/16-.5,np.mean(u),np.std(u,ddof=1)/np.sqrt(len(u)),fmt='o',ms=4,color='#245184',elinewidth=1)
        b,_=fit(t,y,e,f,[1])
        z=np.linspace(-.5,.5,300)
        model=b[0]+b[1]*np.cos(2*np.pi*(z+phi))+b[2]*np.sin(2*np.pi*(z+phi))
        ax.plot(z,model*(1000 if not i else 1),color='#d65b2f',lw=2)
        ax.axvline(0,color='#8e9daa',linewidth=.8,linestyle=':')
        ax.set_ylabel('mmag' if not i else 'e/s')
        ax.spines[['top','right']].set_visible(False)
        ax.text(.01,.89,name,transform=ax.transAxes,weight='bold',color='#172e49')
        ax.grid(axis='y',alpha=.12)
    axes[-1].set(xlim=(-.5,.5),xlabel='Phase relative to Gaia maximum light')
    fig.suptitle('TIC 1043031031    /    One 67.52-minute cycle',weight='bold',fontsize=16)
    fig.tight_layout()
    fig.savefig(here.parents[1]/'assets'/here.name/'cycles.webp',dpi=145,pil_kwargs={'quality':83})
if __name__=='__main__':
    import sys
    r=run()
    if '--plot' in sys.argv: plot(*r)
