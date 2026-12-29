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
                    label=None)

fig,axes = plt.subplots(1,2,figsize=(10,4.4),layout="constrained")
for ax,row in zip(axes,sources.itertuples()):
    print(row.gaia_id)
    table = pd.read_csv(here/(row.gaia_id+".csv"),dtype={"oid":str})
    x = {b:d for b,d in table.groupby("band")}
    for b in ("G","g","r"):
        search(x[b],b)
    for d in ("dr3","dr4"):
        pc = getattr(row,d+"_pc")
        pm = row.dr3_mu if d=="dr3" else row.mu_masyr
        plx = row.dr3_plx if d=="dr3" else row.plx_mas
        print(d,"nominal transverse km/s from GSP-Phot and inverse parallax",
              round(4.74047*pc*pm/1000,1),round(4.74047*pm/plx,1))
    print("DR4 at parallax +2 formal errors",4.74047*row.mu_masyr/(row.plx_mas+2*row.eplx))
    for b in ("g","r","PS"):
        print(b,"peak-to-peak mag and day-cluster error",colorfit(x[b],row.P_min))
    shared = set(x["g"].day) & set(x["r"].day)
    print("Shared ZTF days", len(shared))
    for band in ("g", "r"):
        data = x[band][x[band].day.isin(shared)]
        if len(shared) >= 10:
            print("Shared days", band, colorfit(data, row.P_min))
    # Propagate shared nights in g and r to the error of their difference.
    influence = []
    for b,shade,shift in [("g","#007664",-.007),("r","#ae4222",.007)]:
        a = x[b]
        phase = a.dt.values*1440/row.P_min%1
        z = np.column_stack((offsets(a),wave(phase)))/a.err.values[:,None]
        y = (a.dmag/a.err).values
        inv = np.linalg.pinv(z)
        c = inv@y
        u = (y-z@c)*(inv[-2:].T@(c[-2:]/np.linalg.norm(c[-2:])))
        influence.append(pd.Series(2*u*(1 if b=="g" else -1),index=a.day))
        binned(ax,a,phase,-1000*a.dmag.values,shade,"ZTF "+b,14,shift)
        t = np.linspace(0,1,301)
        ax.plot(t,-1000*wave(t)@c[-2:],color=shade,label="ZTF "+b)
    print("g minus r amplitude uncertainty", np.linalg.norm(pd.concat(influence).groupby(level=0).sum()))
    ax.set(xlim=(0,1),ylim=(-138,155),xlabel="Phase at %.6f min"%row.P_min,
           title="Gaia DR4 "+row.gaia_id)
    ax.legend(loc="lower left",ncol=2)
axes[0].set_ylabel("Brightening (mmag)")
output = Path(__file__).resolve().parents[2] / "assets" / Path(__file__).resolve().parent.name / "figure.webp"
output.parent.mkdir(parents=True, exist_ok=True)
fig.savefig(output, dpi=150, pil_kwargs={"quality": 90, "method": 6})
