"""Run offline with Python 3.10+, numpy, scipy, astropy, pandas and matplotlib.
All times in days relative to JD 2459200. dt uses TDB, with approximate
solar-to-barycentre correction for ZTF and geocentre correction for PS1.
raw_time keeps ZTF HJD for the frequency search. G is converted from TCB.
dmag is magnitude minus the median per object ID (per filter for PS1).
day is an integer observing-day group within each survey. err is in mag.
"""
import os
for key in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ[key] = "1"
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.optimize import minimize_scalar
from astropy.timeseries import LombScargle
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

here = Path(__file__).resolve().parent
sources = pd.read_csv(here/"sources.csv", dtype={"gaia_id":str})

def wave(phase):
    return np.column_stack((np.cos(2*np.pi*phase), np.sin(2*np.pi*phase)))

def search(x, band):
    t = (x.raw_time-x.raw_time.min()).values
    ls = LombScargle(t, x.dmag.values, None if band=="G" else x.err.values)
    df = 1/(5*np.ptp(t))
    grid = np.arange(.05,100,df)
    tops = grid[np.argpartition(ls.power(grid, method="fast", assume_regular_frequency=True),-48)[-48:]]
    best = tops[np.argmax(ls.power(tops,method="cython"))]
    fit = minimize_scalar(lambda f:-ls.power(f,method="cython"),bounds=(best-1.4*df,best+1.4*df),
                          method="bounded",options={"xatol":1e-10})
    print(band, len(x), "minutes %.8f  power %.4f" % (1440/fit.x,-fit.fun))
    return 1440/fit.x

def offsets(x):
    return pd.get_dummies(x.oid,dtype=float).to_numpy()

def blocks(x, values):
    return pd.DataFrame(values,index=x.day).groupby(level=0).sum().values

def colorfit(x, period):
    A = np.column_stack((offsets(x), wave(x.dt.values*1440/period)))/x.err.values[:,None]
    y = (x.dmag/x.err).values
    inv = np.linalg.pinv(A)
    b = inv@y
    amp = np.linalg.norm(b[-2:])
    influence = (inv[-2:].T @ (b[-2:]/amp)) * (y-A@b)
    # Day-cluster sandwich uncertainty on peak-to-peak amplitude
    return 2*amp,2*np.linalg.norm(blocks(x,influence))

def binned(ax,x,phase,values,shade,label,bins=16,shift=0):
    for j in range(bins):
        ok = (phase*bins).astype(int)==j
        if not ok.any():
            continue
        y = values[ok]
        w = x.err.values[ok]**-2
        w /= w.sum()
        mean = y@w
        err = np.linalg.norm(blocks(x.loc[ok],w*(y-mean))) if ok.sum()>1 else np.nan
        ax.errorbar((j+.5)/bins+shift,mean,err,fmt="o",ms=4,color=shade,capsize=2,
                    label=label if j==0 else None)

def project(x, period):
    phase = x.dt.values*1440/period
    err = x.err.values[:,None]
    a = np.column_stack([offsets(x)]+[wave(j*phase) for j in (1,2,3)])/err
    q = np.linalg.qr(a)[0]
    b = np.column_stack([wave(phase/2), wave(1.5*phase)])/err
    y = (x.dmag/x.err).values
    return y-q@(q.T@y), b-q@(q.T@b)

def assess(x, period):
    y,z = project(x,period)
    q = np.linalg.qr(z)[0][:,:2]
    v = blocks(x,q*y[:,None])
    obs = np.sum(v.sum(0)**2)
    rng = np.random.default_rng(14047)
    hits = 0
    for _ in range(50):
        signs = rng.integers(0,2,(1000,len(v)),dtype=np.int8)*2.-1.
        hits += (np.sum((signs@v)**2,axis=1)>=obs-1e-8).sum()
    b = np.linalg.lstsq(z,y,rcond=None)[0]
    print("  f/2 semi-amplitude %.3f mmag   score p %.6f" %
          (1000*np.linalg.norm(b[:2]),(hits+1)/50001))
    return y*x.err.values

def transfer(g, bands, period, width):
    y,z = project(g,period)
    coef = np.linalg.lstsq(z[:,:width],y,rcond=None)[0]
    scores = []
    base = norm = 0.
    for x in bands:
        y,z = project(x,period)
        template = z[:,:width]@coef
        scores.append(pd.Series(y*template,index=x.day))
        base += y@y
        norm += template@template
    v = pd.concat(scores).groupby(level=0).sum().values
    hits = 0
    rng = np.random.default_rng(307)
    for _ in range(100):
        signs = rng.integers(0,2,(1000,len(v)),dtype=np.int8)*2.-1.
        hits += (abs(signs@v)>=abs(v.sum())-1e-9).sum()
    p = (hits+1)/100001
    print("Template",width,"terms, SSE gain %.6f, p %.6g, 18p %.6g" %
          ((2*v.sum()-norm)/base,p,min(1,18*p)))

fig,axs = plt.subplots(2,2,figsize=(10,6),layout="constrained")
for i,row in enumerate(sources.itertuples()):
    print(row.gaia_id)
    data = pd.read_csv(here/(row.gaia_id+".csv"),dtype={"oid":str})
    x = {b:d for b,d in data.groupby("band")}
    for band in ("G","g","r"):
        search(x[band],band)
    P = row.P_min
    print("Fold %.8f min, double %.8f min"%(P,2*P))
    print("PS1 fixed-period amplitude and error",colorfit(x["PS"],P))
    for b in ("G","g","r","diff"):
        if b not in x:
            continue
        print(b,end=" ")
        residual = assess(x[b],P)
        if b=="r":
            phase = x[b].dt.values*720/P%1
            for ax,values in zip(axs[i],[-1000*x[b].dmag.values,-1000*residual]):
                binned(ax,x[b],phase,values,"#086c85",None,20)
                ax.axvline(.5,color="#adb5bd",ls=":")
                ax.set_xlim(0,1)
            z = project(x[b],P)
            coef = np.linalg.lstsq(z[1],z[0],rcond=None)[0]
            t = np.linspace(0,1,300)
            axs[i,1].plot(t,-1000*wave(t)@coef[:2],color="#a73f1b")
            for oid,a in x[b].groupby("oid"):
                print(oid,end=" ")
                assess(a,P)
    for width in (2,4):
        transfer(x["G"],[x["g"],x["r"]],P,width)
    axs[i,0].set_ylabel("Gaia "+row.gaia_id[:4]+"…\nBrightening (mmag)")
    for ax in axs[i]:
        ax.set_xlabel("Phase at %.5f min"%(2*P))
axs[0,0].set_title("ZTF r  |  two consecutive cycles")
axs[0,1].set_title("Residuals  |  fitted half-frequency in orange")
output = Path(__file__).resolve().parents[2] / "assets" / Path(__file__).resolve().parent.name / "figure.webp"
output.parent.mkdir(parents=True, exist_ok=True)
fig.savefig(output, dpi=150, pil_kwargs={"quality": 90, "method": 6})
