"""Draw the event profiles directly from the published light curves."""
from check import read, series, dt, root, np
import matplotlib.pyplot as plt

catalog = read('catalog.csv')
plt.rcParams.update({'font.size':10,'axes.spines.top':False,'axes.spines.right':False})
fig,axes = plt.subplots(5,2,figsize=(10,12))
fig.subplots_adjust(left=.09,right=.98,top=.91,bottom=.06,wspace=.25,hspace=.65)
fig.text(.06,.962,'Five repeating fades in TESS and Gaia',weight='bold',size=19,color='#123e54')
fig.text(.06,.935,'Shading shows the fitted TESS model window. Orange points mark deep Gaia fades.',size=11)
for j,r in enumerate(catalog):
    sid=r['source_id']
    lim=21
    p,epoch,w = [float(r[k]) for k in ('period_h','t0_btjd','width_min')]
    p /= 24

    a,b = axes[j]
    ss = [(t,y) for n,t,y in series(sid[:4]) if str(n) in r['fit_sectors'].split(',')]
    t,y = np.hstack([np.vstack(z) for z in ss])
    def profile(ax,per,center,step):
        x=dt(t,per,center)
        bins=np.arange(-lim,lim+step,step)
        means=[]
        for l in bins[:-1]:
            v=y[(x>=l)&(x<l+step)]
            if len(v)>1:
                means.append([l+step/2,v.mean(),v.std()/np.sqrt(len(v))])
        X,Y,E=np.asarray(means).T
        ax.errorbar(X,Y,yerr=E,fmt='.-',ms=3,lw=1.2,ecolor='#8ab2c0',color='#076580')
        ax.set_ylabel('Flux / sector scatter')
    profile(a,p,epoch,.8)
    a.set_title((f"TESS   /   {p*1440:.3f} min    /    ")+str(len(ss))+' sectors',loc='left',size=11)
    def scatter(ax,file):
        t0,y0=np.array([(float(v['btjd']),float(v['g_mag'])) for v in read(file) if v['source_id']==sid]).T
        y0 -= np.median(y0)
        x=dt(t0,p,epoch)
        ax.scatter(x,y0,c=np.where(y0>=float(r['cut_mag']),'#cf5220','#134666'),s=26,zorder=3)
        ax.axhline(0,color='#69818b',lw=.7)
        ax.set_ylabel('G minus median (mag)')
        ax.set_ylim((max(y0)+.22,min(y0)-.18))
    scatter(b,'gaia.csv')
    b.set_title('Gaia DR4 '+sid,loc='left',size=11)
    for ax in [a,b]:
        ax.axvspan(-w/2,w/2,color='#e7eff1',zorder=-2)
        ax.axvline(0,color='#6e8c9a',ls=':',lw=.8)
        ax.set_xlim(-lim,lim)
        ax.grid(axis='y',lw=.45,alpha=.3)
for ax in axes[-1]:
    ax.set_xlabel('Minutes from folded centre')
fig.savefig(root/'profiles.webp',dpi=120,pil_kwargs={'quality':78})
