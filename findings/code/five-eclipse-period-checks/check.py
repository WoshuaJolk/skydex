"""Run with Python 3, NumPy, SciPy, pandas, Matplotlib, Pillow and Astropy."""
from pathlib import Path
import numpy as np
import pandas as pd
from astropy.timeseries import LombScargle
from scipy.stats import binned_statistic
import matplotlib.pyplot as plt

root = Path(__file__).resolve().parent
epochs = pd.read_csv(root/'epochs.csv')
catalog = pd.read_csv(root/'sample.csv',dtype={'source_id':str})
fig, axes = plt.subplots(2, 3, figsize=(12, 6.8))
fig.subplots_adjust(left=.067, right=.985, bottom=.125, top=.81, hspace=.43, wspace=.16)
fig.text(.058,.93,'One deep dip and a smaller dip half a cycle later',
         fontsize=20, weight='bold', color='#142f49')
fig.text(.058,.868,'Gaia DR4 G    /    Five known eclipse candidates    /    Same magnitude scale, no fitted curves',
         fontsize=12,color='#3b617a')
rng=np.random.default_rng(157)
def contrast(p,y):
    d=abs(p-.5)
    a=y[d<.04]
    b=y[(d>=.075)&(d<.14)]
    return a,b
def fold(t,y,f):
    # Anchor the minimum on the circular mean phase of the five faintest points.
    cycles=(t-2600)*f
    cen=np.angle(np.exp(2j*np.pi*cycles[np.argsort(y)[-5:]]).mean())/(2*np.pi)
    return (cycles-cen+.25)%1-.25
def style(ax):
    ax.set_xlim(-.24,.74)
    ax.axvspan(.46,.54,color='#ffdfad',alpha=.7,zorder=0)
    ax.set_xticks([0,.25,.5])
    ax.grid(axis='y',alpha=.17)
    ax.spines[['right','top']].set_visible(False)
    ax.spines[['left','bottom']].set_color('#adc0ce')
    ax.tick_params(colors='#37596b',labelsize=9)
for j,row in enumerate(catalog.itertuples()):
    a=epochs.loc[epochs.label==row.label].sort_values('g_obs_time')
    t=a.g_obs_time.to_numpy()
    y=a.g_mag.to_numpy()
    f=row.hybrid_frequency
    p=fold(t,y,f)
    y=y-np.median(y[np.minimum(abs(p),1-abs(p))>.14])
    l,r=contrast(p,y)
    val=np.median(l)-np.median(r)
    boot=np.median(rng.choice(l,(5000,len(l))),axis=1)-np.median(rng.choice(r,(5000,len(r))),axis=1)
    # A fixed-fold permutation diagnostic only. The frequency was already selected.
    pool=np.r_[l,r]
    null=rng.permuted(np.tile(pool,(5000,1)),axis=1)
    dif=np.median(null[:,:len(l)],axis=1)-np.median(null[:,len(l):],axis=1)
    halves=[]
    for h in np.array_split(np.arange(len(t)),2):
        x,z=contrast(p[h],y[h])
        halves.append(round(np.median(x)-np.median(z),3) if len(x)*len(z) else None)
    print(row.label,len(t),round(1440/f,6),len(l),len(r),round(val,4),
          np.round(np.percentile(boot,[2.5,97.5]),4),'half contrasts',halves,
          'null >= observed',int(sum(dif>=val)),'/ 5000')
    ax=axes.flat[j]
    style(ax)
    ax.set_ylim(1.08,-.16)
    if j%3:ax.tick_params(labelleft=False)
    else:ax.set_ylabel('G offset (mag)')
    ax.set_title(f'{row.label}    {1440/f:.3f} min',loc='left',color='#142f49',fontsize=11,weight='bold')
    ax.scatter(p,y,s=14,color='#087b82',alpha=.85,lw=0)
    ax.text(.97,.08,f'{len(t)} epochs',transform=ax.transAxes,ha='right',color='#41667e')
    if j>=3:ax.set_xlabel('Phase')
z=pd.read_csv(root/'ztf.csv')
ax=axes.flat[-1]
style(ax)
ax.set_title('J2203+4824    ZTF check',loc='left',color='#142f49',fontsize=11,weight='bold')
ax.set_ylim(1.08,-.16)
ax.tick_params(labelleft=False)
for band,color in [('zg','#087b82'),('zr','#bd4b24')]:
    b=z[z.filtercode==band]
    l,r=contrast(b.phase.values,b.y.values)
    print(band,len(b),round(np.median(l)-np.median(r),4))
    edges=np.linspace(-.25,.75,41)
    y=binned_statistic(b.phase,b.y,bins=edges,statistic='median')[0]
    ax.scatter((edges[1:]+edges[:-1])/2,y,color=color,s=14,label=band[1])
ax.legend(loc='lower right',frameon=False,ncol=2)
ax.set_xlabel('Phase')
fig.text(.057,.018,'Down is fainter. Orange bands mark phases 0.46 to 0.54. ZTF points are medians in 40 bins per filter.',color='#37596b',fontsize=10)
fig.savefig('eclipse-check.webp',dpi=140,pil_kwargs={'quality':88,'method':6})
for s in [61,88]:
    b=pd.read_csv(root/f's{s}.csv')
    f,p=LombScargle(b.t.to_numpy(),b.aperture.to_numpy()).autopower(minimum_frequency=1,maximum_frequency=100,samples_per_peak=6)
    print('J0731, sector',s,'highest LS peak (min)',round(1440/f[p.argmax()],5))

