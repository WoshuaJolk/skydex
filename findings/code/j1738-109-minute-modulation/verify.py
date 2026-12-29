"""Offline reproduction of J1738 photometry. Run with Python 3."""
from pathlib import Path
from itertools import permutations
import numpy as np
import pandas as pd
from astropy.timeseries import LombScargle
from scipy.optimize import minimize_scalar
import matplotlib
matplotlib.use("Agg")
from matplotlib import pyplot as plt

base = Path(__file__).resolve().parent
G = pd.read_csv(base / "gaia.csv")
ztf = pd.read_csv(base / "ztf.csv")
ps = pd.read_csv(base / "ps1.csv")
g, r, g2, r2 = [ztf[(ztf.field == k) & (ztf.filtercode == b)]
                for k in [536, 1582] for b in ["zg", "zr"]]
cat = 1.2385972

def basis(o, freq, terms=(1,)):
    u = 2*np.pi*o.time.to_numpy()*freq
    return np.column_stack([np.ones(len(o))] +
                           [op(u*k) for k in terms for op in (np.cos, np.sin)])

def solve(o, freq, terms=(1,), weights=None):
    w = 1/o.fit_error.to_numpy()
    if weights is not None:
        w = w*np.sqrt(weights)
    x = basis(o, freq, terms)*w[:, None]
    y = o.mag.to_numpy()*w
    b = np.linalg.lstsq(x, y, rcond=None)[0]
    return b, np.sum((x@b-y)**2)

def peak(o):
    ls = LombScargle(o.time, o.mag, o.fit_error)
    step = 1/(6*np.ptp(o.time.to_numpy()))
    fr = np.arange(.002, 30, step)
    p = ls.power(fr, method="fast", assume_regular_frequency=True)
    grid = (fr[np.argpartition(p, -40)[-40:], None] +
            step*np.linspace(-.6,.6,11)).ravel()
    best = grid[np.argmax(ls.power(grid, method="cython"))]
    fit = minimize_scalar(lambda df:-ls.power(best+df), bounds=(-step/4,step/4),
                          method="bounded", options={"xatol":1e-12})
    print("N, period (min), power, catalog power", len(o),1440/(best+fit.x),
          -fit.fun, ls.power(cat))
    return best+fit.x

def amp(o, weights=None):
    return 2*np.linalg.norm(solve(o, f, weights=weights)[0][1:])

for o in [G,g,r]:
    f0 = peak(o)
fit = minimize_scalar(lambda df:sum(solve(o,f0+df)[1] for o in [g,r]),
                      bounds=(-.00012,.00012),method="bounded",options={"xatol":1e-12})
f = f0+fit.x
print("Joint ZTF period and g,r amplitudes",1440/f,amp(g),amp(r))
for o in [G,g,r]:
    chi1 = solve(o,f,[1,2])[1]
    chi2 = solve(o,f,[1,2,.5,1.5])[1]
    print("BIC(2P)-BIC(P)",len(o)*np.log(chi2/chi1)+4*np.log(len(o)))
model = basis(G,f)@solve(G,f)[0]
print("Simulated catalog power", LombScargle(G.time,model,G.fit_error).power(cat))
rng = np.random.default_rng(4494)
nights = np.unique(np.floor(np.r_[g.mjd,r.mjd]))
ix = [np.searchsorted(nights,np.floor(o.mjd)) for o in [g,r]]
ratios = []
for _ in range(4000):
    w = rng.multinomial(len(nights), np.ones(len(nights))/len(nights))
    ratios.append(amp(r,w[ix[1]])/amp(g,w[ix[0]]))
print("r/g, conditional 95% interval",amp(r)/amp(g),np.percentile(ratios,[2.5,97.5]))

def validate(train,other):
    b = solve(train,f)[0]
    pred = basis(other,f)@b
    y = other.mag.to_numpy()
    w = other.fit_error.to_numpy()**-2
    def chi(d):
        return np.sum(w*(d-np.average(d,weights=w))**2)
    print("Test N, correlation, constant chi2, prediction chi2",
          len(other),np.corrcoef(pred,y)[0,1],chi(y),chi(y-pred))
    return pred

validate(g,g2)
validate(r,r2)
old = ps[ps.band=="r"].sort_values("time")
pred = validate(r,old)
y = old.mag.to_numpy().reshape(6,2)
scores = [np.corrcoef(pred,y[list(order)].ravel())[0,1]
          for order in permutations(range(6))]
print("Pair permutations at least as good",sum(s>=scores[0]-1e-10 for s in scores))
print("Leave one pair out", [np.corrcoef(np.delete(pred.reshape(6,2),i,0).ravel(),
                                    np.delete(y,i,0).ravel())[0,1] for i in range(6)])
plt.rcParams.update({"font.size":12,"axes.spines.top":False,"axes.spines.right":False})
fig, axs = plt.subplots(3,1,figsize=(8.6,8.3),sharex=True,sharey=True)
fig.subplots_adjust(left=.13,right=.97,top=.91,bottom=.095,hspace=.25)
fig.suptitle("J1738+1408    /    A 109.20-minute cycle",weight="bold",fontsize=17)
b = solve(r,f)[0]
zero = np.arctan2(-b[2],-b[1])/(2*np.pi)
xx = np.linspace(0,1,300)
for ax,o,train,label,c in zip(axs,[g,r,old],[g,r,r],
    ["ZTF g  /  421 points","ZTF r  /  758 points","Pan-STARRS r  /  6 earlier nights"],
    ["#007a76","#b04927","#15354b"]):
    b = solve(train,f)[0]
    ph = (o.time*f-zero)%1
    level = np.average(o.mag-basis(o,f)@b,weights=o.fit_error**-2)+b[0]
    if o is old:
        ax.errorbar(ph,level-o.mag,yerr=o.fit_error,fmt="o",ms=6,capsize=3,color=c)
        ax.text(.5,.055,"ZTF prediction",color="#b04927",ha="center",transform=ax.transAxes)
    else:
        ax.scatter(ph,level-o.mag,s=12,alpha=.36,color=c,edgecolors="none")
    a = (xx+zero)*2*np.pi
    ax.plot(xx,-b[1]*np.cos(a)-b[2]*np.sin(a),color=c if o is not old else "#b04927",lw=2.4)
    ax.set(xlim=(0,1),ylim=(-.85,.85),yticks=[-.5,0,.5])
    ax.text(.5,.89,label,transform=ax.transAxes,ha="center",color=c,weight="bold")
    ax.grid(axis="y",alpha=.17)
axs[-1].set_xlabel("Phase from ZTF r maximum")
fig.supylabel("Relative brightness (mag, brighter up)",x=.013)
output = Path(__file__).resolve().parents[2] / "assets" / Path(__file__).resolve().parent.name / "fold.webp"
output.parent.mkdir(parents=True, exist_ok=True)
fig.savefig(output,dpi=145,pil_kwargs={"quality":86})
