"""Reproduce the independent searches and write fold.webp offline."""
from pathlib import Path
from io import BytesIO
import numpy as np
from scipy.stats import f as fdist, spearmanr
import pandas as pd
from scipy.optimize import minimize_scalar
from astropy.timeseries import LombScargle
from astropy.coordinates import SkyCoord, EarthLocation
from astropy.time import Time
from astropy.utils import iers
from PIL import Image
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

iers.conf.auto_download = False
root = Path(__file__).resolve().parent
star = pd.read_csv(root / "source.csv", dtype={"source_id": str}).iloc[0]
d = pd.read_csv(root / "gaia.csv")
z = pd.read_csv(root / "virac.csv")
sky = SkyCoord(star.ra, star.dec, unit="deg")
site = EarthLocation.from_geodetic(-70.397, -24.615, 2635)
obs = Time(z.mjdobs.to_numpy(), format="mjd", scale="utc", location=site)
z["time"] = (obs.tcb.jd - 2457697.5) + obs.light_travel_time(sky).to_value("day")
print("Inverse parallax (pc), uncorrected M_G, feature period (min)")
print(1000 / star.parallax, star.phot_g_mean_mag + 5*np.log10(star.parallax)-10,
      1440 / star.ls_frequency)

def search(t, m, e):
    """Find separated peaks with no input period. Refine by direct GLS."""
    ls = LombScargle(t, m, e)
    step = 1 / (7 * np.ptp(t))
    candidates = []
    for start in range(0, 100, 10):
        grid = np.arange(max(.01, start), start + 10, step)
        power = ls.power(grid, method="fast", assume_regular_frequency=True,
                         method_kwds={"trig_sum_kwds": {"oversampling": 5}})
        candidates.extend(grid[np.argpartition(power, -80)[-80:]])
    candidates = np.asarray(candidates)
    order = np.argsort(-ls.power(candidates, method="cython"))
    peaks = []
    for j in order:
        x = candidates[j]
        if any(abs(x-f) < 1.5 / np.ptp(t) for f in peaks):
            continue
        radius = .45 / np.ptp(t)
        opt = minimize_scalar(lambda f: -ls.power(f, method="cython"),
                              bounds=(x-radius, x+radius), method="bounded",
                              options={"xatol": 1e-12})
        peaks.append(opt.x)
        if len(peaks) == 5:
            break
    return sorted(peaks, key=lambda f: -ls.power(f, method="cython"))

def fit(ph, m, e, harmonics=(1,)):
    a = 2*np.pi*np.outer(ph, harmonics)
    x = np.column_stack([np.ones(len(ph)), np.cos(a), np.sin(a)])
    b = np.linalg.lstsq(x/e[:, None], m/e, rcond=None)[0]
    return b, np.sum(((m - x@b)/e)**2)

def score(label, t, m, e, freq):
    b, rss = fit(t*freq, m, e)
    null = np.sum(((m - np.average(m, weights=e**-2))/e)**2)
    dof = len(m)-3
    print(label, len(m), "power, pp mag, nominal p at fixed frequency",
          1-rss/null, 2*np.hypot(*b[1:]), fdist.sf((null/rss-1)*dof/2, 2, dof))
    return b

t = d.g_obs_time.to_numpy()-2500
m = d.g_mag.to_numpy()
e = 1.0857362/d.g_flux_over_error.to_numpy()
peaks = search(t, m, e)
freq = peaks[0]
half = t <= np.median(t)
print("G leading periods (min)", 1440/np.array(peaks))
print("G half searches (min)", [1440/search(t[i], m[i], e[i])[0] for i in (half, ~half)])
b = score("G", t, m, e, freq)
phi = np.arctan2(-b[2], -b[1])/(2*np.pi) % 1
ph = (t*freq-phi) % 1
ph2 = ((t*freq-phi)/2) % 1
for band in ("bp", "rp"):
    y = d[band+"_mag"].to_numpy()
    x = d[band+"_obs_time"].to_numpy()-2500
    err = 1.0857362/d[band+"_flux_over_error"].to_numpy()
    dy = np.abs(y-np.nanmedian(y))
    ok = np.isfinite(x+y+err) & (err > 0) & (dy < 5*1.4826*np.nanmedian(dy))
    score(band, x[ok], y[ok], err[ok], freq)
for sid, rows in z.groupby("sourceid"):
    score(sid, rows.time.to_numpy(), rows.mag.to_numpy(), rows.emag.to_numpy(), freq)
    print("Ks rank correlation with seeing", spearmanr(rows.mag, rows.seeing)[0])

def design(phase, harmonics):
    theta = 2*np.pi*np.outer(phase, harmonics)
    return np.column_stack([np.ones(len(phase)), np.cos(theta), np.sin(theta)])

def compare(err, mask):
    rss, validation = [], []
    for terms in ((2,4), (1,2,3,4)):
        mat = design(ph2, terms)
        full = fit(ph2[mask], m[mask], err[mask], terms)
        rss.append(full[1])
        held = 0.
        for side in (half, ~half):
            train = mask & side
            test = mask & ~side
            coeff = fit(ph2[train], m[train], err[train], terms)[0]
            held += np.sum(((mat[test] @ coeff-m[test])/err[test])**2)
        validation.append(held)
    n = mask.sum()
    return n*np.log(rss[1]/rss[0])+4*np.log(n), validation[1]/validation[0]

for err in (e, np.hypot(e,.01), np.ones_like(e)):
    print("BIC(2P)-BIC(P), split prediction RSS ratio", compare(err, np.ones(len(t), bool)))
    jack = np.array([compare(err, np.arange(len(t)) != j) for j in range(len(t))])
    print("Delete-one ranges", jack.min(axis=0), jack.max(axis=0))

grid = np.linspace(0, 1, 600)
fig, axes = plt.subplots(2, 1, figsize=(9.8,7.3))
fig.subplots_adjust(left=.12, right=.96, top=.82, bottom=.15, hspace=.43)
ink = "#152f45"
fig.text(.048,.933,"J1642-4247   /   Does every other minimum differ?",weight="bold",color=ink,size=18)
fig.text(.05,.882,"Gaia DR4 5967770887866744448    •    58 observations in G over 1,863 days",color="#426073",size=11)
for j, ax in enumerate(axes):
    phase = ph if j == 0 else ph2
    for mask, col, name in [(half,"#087774","First half"), (~half,"#bb5128","Second half")]:
        ax.errorbar(phase[mask], m[mask], yerr=e[mask], fmt="o", color=col,
                    ecolor=col+"77", ms=4.5, lw=.85, label=name)
    for terms, color, style in ([((1,2),ink,"-")] if j == 0 else [((1,2,3,4),ink,"-"),((2,4),"#8e7eaf","--")]):
        coeff = fit(phase, m, e, terms)[0]
        ax.plot(grid, design(grid, terms) @ coeff, color=color, ls=style, lw=1.9)
    ax.set_title(["36.51754 min    /    Repeated brightness cycle",
                  "73.03508 min    /    Solid curve allows alternating cycles"][j],
                 loc="left", weight="bold", fontsize=11.5, color=ink)
    ax.set_xlim(-.01,1.01)
    ax.set_ylim(max(m+e)+.018, min(m-e)-.018)
    ax.spines[["top","right"]].set_visible(False)
    ax.set_ylabel("G magnitude", color=ink)
    ax.tick_params(colors="#426073")
    ax.grid(color="#e4ebef", lw=.7)
    ax.set_axisbelow(True)
axes[0].legend(loc="lower left", ncol=2, framealpha=.9, fontsize=9)
axes[1].set_xlabel("Phase", color=ink)
fig.text(.05,.035,"Brighter is up. The dashed curve repeats the upper fit twice. Both panels use the same observations.",size=10,color=ink)
buf = BytesIO()
fig.savefig(buf, format="png", dpi=160)
output = Path(__file__).resolve().parents[2] / "assets" / Path(__file__).resolve().parent.name / "fold.webp"
output.parent.mkdir(parents=True, exist_ok=True)
Image.open(buf).convert("RGB").save(output, quality=89, method=6)
