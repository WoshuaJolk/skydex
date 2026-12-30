"""Offline. Requires Python 3.10+, numpy, scipy, pandas, astropy, matplotlib, Pillow.
Gaia columns: time in TDB days relative to JD 2459200, median-subtracted
magnitudes and their errors. TESS dt = TIME - 2200 (same origin).
Flux is detrended central-pixel flux in units of each sector's scatter.
"""
from pathlib import Path
import os
for k in ['OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS']:
    os.environ[k]='1'
from io import BytesIO
import numpy as np
import pandas as pd
from scipy.optimize import minimize_scalar
from astropy.timeseries import LombScargle
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from PIL import Image
root=Path(__file__).resolve().parent
s='5530231814829019008'
raw=pd.read_csv(root/(s+'.csv'))
star=raw[raw.source=='target']
near=raw[raw.source!='target']
tess=pd.concat([pd.read_csv(p) for p in sorted(root.glob('tess*.csv'))],ignore_index=True)
def peak(d,y,e,low,high,samples):
    t=d.dt.values
    step=1/(np.ptp(t)*samples)
    grid=np.arange(low,high,step)
    ls=LombScargle(t-t.min(),y,e)
    z=ls.power(grid,method='fast',assume_regular_frequency=True)
    ix=np.argpartition(z,-100)[-100:]
    k=ix[np.argmax(ls.power(grid[ix],method='cython'))]
    f=grid[k]
    m=minimize_scalar(lambda v:-ls.power(v,method='cython'),bounds=(f-step,f+step),
                      method='bounded',options={'xatol':1e-11})
    return m.x,-m.fun

def design(t,f):
    a=2*np.pi*t*f
    return np.c_[np.cos(a),np.sin(a)]
def phase(b):
    return np.arctan2(b[1],b[0])/(2*np.pi)
def diff(b,a):
    return (phase(b)-phase(a)+.5)%1-.5
def fit(d,f):
    gaia='dmag' in d
    t=d.dt.values
    y=d.dmag.values if gaia else -d.flux.values
    E=d.magerr.values if gaia else np.ones(len(t))
    offset=np.ones((len(t),1)) if gaia else pd.get_dummies(d.sector,dtype=float).values
    base=np.column_stack([offset]+[design(t,i*f) for i in [1,2,3]])/E[:,None]
    other=design(t,f/2)/E[:,None]
    Q=np.linalg.qr(base)[0]
    full=np.c_[base,other,design(t,1.5*f)/E[:,None]]
    b=np.linalg.lstsq(full,y/E,rcond=None)[0]
    return b[-10:-8],b[-4:-2],y/E-Q@(Q.T@(y/E)),other-Q@(Q.T@other)

f,p=peak(star,star.dmag,star.magerr,.05,100,5)
gs,gh,_,_=fit(star,f)
print('Gaia period, power, points',1440/f,p,len(star))
print('Neighbor power',LombScargle(near.dt,near.dmag,near.magerr).power(f))
hits=0
seasons=[]
for sector,d in tess.groupby('sector'):
    dt=np.median(np.diff(d.dt))
    best,pw=peak(d,d.flux,None,3,min(100,.49/dt),20)
    ok=abs(best-f)*np.ptp(d.dt)<.5
    hits+=int(ok)
    print('TESS',sector,len(d),round(1440/best,6),ok)
    seasons.append((sector,1440/best))
print('Matched sectors',hits,'points',len(tess))
ts,th,res,H=fit(tess,f)
print('TESS minus Gaia phase, main and half',diff(ts,gs),diff(th,gh))
# Transfer Gaia's subharmonic template and randomize by whole TESS days.
days,j=np.unique(np.floor(tess.dt),return_inverse=True)
v=np.bincount(j,weights=(H@gh)*res)
rng=np.random.default_rng(437)
cnt=sum(np.count_nonzero((2.*rng.integers(0,2,(1000,len(v)),dtype=np.int8)-1)@v>=v.sum()-1e-9) for _ in range(20))
print('One-sided day sign test at twice the period',(1+cnt)/20001)

fig,axes=plt.subplots(1,3,figsize=(11,3.9),gridspec_kw={'width_ratios':[1,1,1.1]})
for ax,d,y,title,unit,c in [(axes[0],star,-1000*star.dmag,'Gaia G','Brightness (mmag)','#006b79'),
 (axes[1],tess,tess.flux,'TESS, nine sectors','Flux (sector scatter)','#ae531d')]:
    phase0=(d.dt*f)%1
    b=y.groupby(np.floor(phase0*16))
    if len(y)<100:
        ax.scatter(phase0,y,s=9,alpha=.3,color=c)
    ax.errorbar((b.mean().index+.5)/16,b.mean(),yerr=b.sem(),fmt='o-',ms=4,c=c,capsize=2)
    ax.set(xlim=(0,1),xticks=[0,.25,.5,.75,1],xlabel='Phase',ylabel=unit)
    ax.set_title(title,loc='left',weight='bold')
ax=axes[2]
sec,per=zip(*seasons)
ax.scatter(per,range(len(per)),c='#ae531d',s=25)
ax.axvline(1440/f,color='#006b79',ls='--',label='Gaia')
ax.set_yticks(range(len(per)),[str(i) for i in sec])
ax.set(xlabel='Period (min)',ylabel='Sector',xticks=[37.10,37.11,37.12,37.13])
ax.set_title('Strongest TESS peak',loc='left',weight='bold')
ax.legend(frameon=False)
for ax in axes:
    ax.spines[['right','top']].set_visible(False)
    ax.grid(axis='y',alpha=.15)
fig.tight_layout(pad=1.1)
b=BytesIO()
fig.savefig(b,format='png',dpi=145)
path=root.parents[1]/'assets'/root.name/'figure.webp'
path.parent.mkdir(exist_ok=True,parents=True)
Image.open(b).convert('RGB').save(path,quality=88)
