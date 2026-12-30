"""Reproduce the period searches and phase plots from the included measurements."""
from pathlib import Path
import numpy as np
import pandas as pd
from astropy.timeseries import LombScargle
from scipy.optimize import minimize_scalar
import matplotlib
matplotlib.use("Agg")
from matplotlib import pyplot as plt

folder = Path(__file__).resolve().parent

def peak(a, lo=0.002, hi=80.0):
    ls = LombScargle(a.t, a.mag, a.sigma)
    step = 1/(7*np.ptp(a.t.to_numpy()))
    freq, power = ls.autopower(minimum_frequency=lo, maximum_frequency=hi,
                               samples_per_peak=7, method="fast")
    candidates = np.nonzero((power[1:-1] > power[:-2]) & (power[1:-1] > power[2:]))[0]+1
    best = []
    for k in candidates[np.argsort(power[candidates])[-10:]]:
        f = freq[k]
        opt = minimize_scalar(lambda u: -ls.power(u,method="cython"),
                              bounds=(f-step, f+step), method="bounded",
                              options={"xatol":1e-11})
        best.append((-opt.fun, opt.x))
    return max(best)[1]

def fit(a,f):
    t = a.t.to_numpy()
    y = a.mag.to_numpy()
    e = a.sigma.to_numpy()
    x = np.stack([np.ones_like(t),np.sin(2*np.pi*f*t),np.cos(2*np.pi*f*t)],axis=1)
    b = np.linalg.lstsq(x/e[:,None],y/e,rcond=None)[0]
    return b, 1-np.sum(((y-x@b)/e)**2)/np.sum(((y-np.average(y,weights=e**-2))/e)**2)

def model(t,b):
    return b[0]+b[1]*np.sin(2*np.pi*t)+b[2]*np.cos(2*np.pi*t)

def gain(a,f,b):
    w = a.sigma.to_numpy()**-2
    y = a.mag.to_numpy()
    pred = model(a.t.to_numpy()*f,b)
    pred += np.average(y-pred,weights=w)
    return 1-np.sum(w*(y-pred)**2)/np.sum(w*(y-np.average(y,weights=w))**2)


fig, axes = plt.subplots(2, 3, figsize=(13.3, 7.65), sharex=True, sharey=True)
objects = [("J1039+3916", 7.464934), ("J1210+0944", 7.6528807)]
rows = []
for i, (name, feature) in enumerate(objects):
    data = pd.read_csv(folder / (name[:5]+".csv"))
    for j, (band, color) in enumerate(zip(["G","zg","zr","zi"],
                                         ["#304e78","#04785f","#ad4926","#655088"])):
        a = data[data.band==band].sort_values("t")
        if len(a)<40:
            continue
        n = len(a)//2
        f = peak(a)
        if name.startswith("J1210") and band == "zr":
            reduced = a.drop(a.mag.idxmin())
            print("Without brightest red point, N and peak in minutes",
                  len(reduced), 1440/peak(reduced))
        if name.startswith("J1210") and band == "zg":
            print("Later green half, 0.5 to 80 cycles/day, peak in minutes",
                  1440/peak(a.iloc[n:], lo=0.5))
        if j==0:
            ref = f
        b, power = fit(a, f)
        other = data[data.band==band+"2"]
        improvement = gain(other, f, b) if len(other)>2 else np.nan
        B, at_gaia = fit(a, ref)
        rows.append([name,band,len(a),1440/f,1440/peak(a.iloc[:n]),1440/peak(a.iloc[n:]),
                     power,at_gaia,fit(a,feature)[1],2*np.hypot(*b[1:]),len(other),improvement])
        if j==3:
            continue
        # Magnitude minimum (brightest light) at 0.5 for Gaia and g.
        # Both ZTF bands use the g origin. Gaia times have their own origin.
        if j<2:
            offset = np.arctan2(B[2],B[1])/(2*np.pi)-0.25
        ax = axes[i,j]
        phase = (a.t*ref+offset)%1
        ax.scatter(phase,a.mag-B[0],s=13,alpha=.42,c=color,linewidths=0)
        grid = np.linspace(0,1,401)
        ax.plot(grid,model(grid-offset,B)-B[0],color="#122736",lw=2.1)
        ax.set_xlim(0,1)
        ax.set_ylim(.96,-1.14)
        assert (a.mag-B[0]).between(-1.14,.96).all()
        ax.set_xticks(np.arange(0,1.01,.25))
        ax.set_title(f"{['Gaia G','ZTF g','ZTF r'][j]}   /   {len(a)} points",loc="left",color=color,weight="bold",fontsize=11)
        ax.grid(alpha=.13)
        ax.spines[["top","right"]].set_visible(False)
        if i==1:
            ax.set_xlabel("Phase")
        if j==0:
            ax.set_ylabel("Relative magnitude")
            ax.text(0,1.20,f"{name}    /    {1440/ref:.5f} min",transform=ax.transAxes,
                    fontsize=14,weight="bold",color="#102736")
tab = pd.DataFrame(rows,columns="star band N peak_min first_min last_min power power_at_G power_at_feature amplitude_pp_mag other_n other_gain".split())
print(tab.round(6).to_string(index=False))
tab.to_csv(folder/"peaks.csv", index=False, float_format="%.10g")
fig.subplots_adjust(left=.085,right=.975,top=.90,bottom=.155,hspace=.48,wspace=.13)
fig.text(.085,.035,"Brighter up. Each row uses the Gaia period. Both ZTF bands share a phase origin. Gaia has a separate time zero.",fontsize=11)
image = folder.parents[1]/"assets"/folder.name/"fold.webp"
image.parent.mkdir(parents=True,exist_ok=True)
fig.savefig(image,dpi=145)
