"""Draw the event profiles directly from the published light curves."""
from check import read, series, dt, root, np
import matplotlib.pyplot as plt

catalog = read('catalog.csv')
single = len(catalog)==1
plt.rcParams.update({'font.size':10,'axes.spines.top':False,'axes.spines.right':False})
fig,axes = plt.subplots(2,2,figsize=(10.2,6),squeeze=False)
fig.subplots_adjust(left=.09,right=.98,top=.83,bottom=.12,wspace=.26,hspace=.55)
fig.text(.055,.938,'Which star fades in the TOI-2438 pair?' if single else 'Two more stars in eclipse',weight='bold',size=19,color='#123e54')
fig.text(.055,.875,'TESS gives the timing. Gaia separates the two stars, just 2.35 arcseconds apart.' if single else 'The shaded interval comes from TESS alone. Orange points mark deep fades in Gaia.',size=11)
for j,r in enumerate(catalog):
    sid = r['source_id']
    p,epoch,w = [float(r[k]) for k in ('period_h','t0_btjd','width_min')]
    p /= 24
    lim = 68 if single else 23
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
    profile(a,p,epoch,2 if single else .8)
    a.set_title(('TESS   /   46.62377 h' if single else f"TESS   /   {p*1440:.3f} min")+f"   /   S{r['fit_sectors']}",loc='left',size=11)
    def scatter(ax,file):
        t0,y0=np.array([(float(v['btjd']),float(v['g_mag'])) for v in read(file) if file!='gaia.csv' or v['source_id']==sid]).T
        y0 -= np.median(y0)
        x=dt(t0,p,epoch)
        ax.scatter(x,y0,c=np.where(y0>=float(r['cut_mag']),'#cf5220','#134666'),s=26,zorder=3)
        ax.axhline(0,color='#69818b',lw=.7)
        ax.set_ylabel('G minus median (mag)')
        ax.set_ylim((1.65,-.32) if single else (max(y0)+.22,min(y0)-.18))
    scatter(b,'gaia.csv')
    b.set_title('Gaia DR4 '+sid,loc='left',size=11)
    if single:
        c,d=axes[1]
        scatter(d,'companion.csv')
        d.set_title('Neighbour  4871521270570577024',loc='left',size=11)
        from astropy.timeseries import BoxLeastSquares
        old=1/0.48787664290308286
        zero=BoxLeastSquares(t,y).power([old],[w/1440]).transit_time[0]
        profile(c,old,zero,2)
        a.set_ylim(-5.2,1.0)
        c.set_ylim(a.get_ylim())
        c.set_title('TESS   /   Gaia catalogue period 49.19276 h',loc='left',size=11)
    for ax in ([a,b,c,d] if single else [a,b]):
        ax.axvspan(-w/2,w/2,color='#e7eff1',zorder=-2)
        ax.axvline(0,color='#6e8c9a',ls=':',lw=.8)
        ax.set_xlim(-lim,lim)
        ax.grid(axis='y',lw=.45,alpha=.3)
for ax in axes[-1]:
    ax.set_xlabel('Minutes from folded centre')
fig.savefig(root/'profiles.webp',dpi=148,pil_kwargs={'quality':85})
