"""Run with Python 3, NumPy, SciPy and Astropy. Add --plot to draw with Matplotlib."""
import sys
from pathlib import Path
import numpy as np
from scipy.optimize import minimize_scalar
from astropy.timeseries import LombScargle

root=Path(__file__).resolve().parent
stars=["1427190797505253248","1984806435907713920","4295803989999279744"]
def peak(x):
    t,y,e=x
    t=t-t.min()
    ls=LombScargle(t,y,e)
    df=1/(6*np.ptp(t))
    freq=np.arange(.01,48,df)
    q=ls.power(freq,method="fast",assume_regular_frequency=True)
    peaks=[]
    for best in freq[np.argpartition(q,-20)[-20:]]:
        u=minimize_scalar(lambda v:-ls.power(best+v,method="cython"),bounds=(-df,df),
                          method="bounded",options={"xatol":1e-12})
        peaks.append((-u.fun,best+u.x))
    return 1440/max(peaks)[1]

def curve(phase,n=1):
    a=2*np.pi*phase
    return np.column_stack([np.ones(len(phase))]+[v(k*a) for k in range(1,n+1) for v in (np.cos,np.sin)])

def fit(x,f,n=1):
    t,y,e=x
    return np.linalg.lstsq(curve(t*f,n)/e[:,None],y/e,rcond=None)[0]

def pars(b):
    return 2*np.hypot(*b[1:3]),np.arctan2(b[2],b[1])/(2*np.pi)

def bootstrap(x,f,rng):
    # Resample observing days with replacement, separately by filter.
    k,idx=np.unique(np.floor(x[0]),return_inverse=True)
    a=curve(x[0]*f)/x[2][:,None]
    gram=np.zeros((len(k),3,3))
    rhs=np.zeros((len(k),3))
    np.add.at(gram,idx,a[:,:,None]*a[:,None,:])
    np.add.at(rhs,idx,a*(x[1]/x[2])[:,None])
    out=[]
    for _ in range(1500):
        w=np.bincount(rng.integers(len(k),size=len(k)),minlength=len(k))
        out.append(pars(np.linalg.solve(np.einsum('i,ijk->jk',w,gram),w@rhs))[0])
    return np.array(out)

plot='--plot' in sys.argv
if plot:
    import matplotlib.pyplot as plt
    fig,axes=plt.subplots(1,3,figsize=(12.6,4.25),sharey=True)
rng=np.random.default_rng(142719)
grid=np.linspace(0,1,1001)
for i,sid in enumerate(stars):
    load=lambda b: np.loadtxt(root/(sid+'_'+b+'.csv'),delimiter=',',skiprows=1).T
    G=load('gaia')
    p=peak(G)
    flux=curve(grid,2)@fit(G,1440/p,2)
    print(sid,len(G[0]),'G min, range in mag',p,2.5*np.log10(flux.max()/flux.min()))
    f=1440/p/(1-1.550519768e-8) # approximate TCB rate correction for the fixed ZTF trial
    samples=[]
    amps=[]
    phases=[]
    for b,col in [('g','#007777'),('r','#bb482c')]:
        x=load('ztf'+b)
        days=np.floor(x[0])
        ranges=[pars(fit(x[:,days!=d],f))[0] for d in np.unique(days)]
        print(b,'omit one day, min and max range',min(ranges),max(ranges))
        amp,ph=pars(fit(x,f))
        amps.append(amp)
        phases.append(ph)
        samples.append(bootstrap(x,f,rng))
        print(b,len(x[0]),'full, halves (min)',peak(x),*[peak(a) for a in np.array_split(x,2,axis=1)],'range',amp)
        if plot:
            ax=axes[i]
            phase=(x[0]*f-phases[0]+0.5)%1
            coeff=fit(x,f)
            ax.plot(grid,curve(grid+phases[0]-.5)@coeff-coeff[0],color=col,label='ZTF '+b,lw=2)
            points=[]
            for k in range(14):
                z=(phase*14).astype(int)==k
                if z.sum()>=2:
                    points.append(((k+.5)/14,np.average(x[1,z],weights=x[2,z]**-2)-coeff[0],1/np.linalg.norm(1/x[2,z])))
            ax.errorbar(*np.array(points).T,fmt='o',ms=4,color=col,capsize=2)
    ratio=amps[1]/amps[0]
    print('r/g',ratio,'95% day bootstrap',np.percentile(samples[1]/samples[0],[2.5,97.5]),'r-g phase',(phases[1]-phases[0]+.5)%1-.5)
    if plot:
        ax.set_title('Gaia DR4 '+sid+'\n'+f'{p:.4f} min     r/g = {ratio:.2f}',fontsize=11,pad=11)
        ax.set(xlim=(0,1),xlabel="Phase",ylim=(-.48,.48))
        ax.grid(axis='y',alpha=.2)
        ax.spines[['top','right']].set_visible(False)
if plot:
    axes[0].set_ylabel('Relative brightness (mag, brighter up)')
    axes[0].legend(frameon=False,ncol=2,loc='lower center')
    fig.tight_layout()
    fig.savefig('colours.webp',dpi=165)

