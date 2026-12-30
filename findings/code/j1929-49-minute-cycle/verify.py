"""Reproduce the independent searches and write fold.webp offline."""
from pathlib import Path
from io import BytesIO
import numpy as np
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
z = pd.read_csv(root / "ztf.csv")
sky = SkyCoord(star.ra, star.dec, unit="deg")
site = EarthLocation.from_geodetic(-116.863, 33.356, 1706)
obs = Time(z.mjd.to_numpy(), format="mjd", scale="utc", location=site)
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

def amplitude(ph, m, e):
    b, _ = fit(ph, m, e)
    return 2*np.hypot(*b[1:])

def bootstrap(frame, ph, m, e):
    groups = list(frame.groupby(np.floor(frame.mjd)).indices.values())
    rng = np.random.default_rng(4316)
    values = []
    for _ in range(2500):
        ids = rng.integers(len(groups), size=len(groups))
        use = np.concatenate([groups[j] for j in ids])
        values.append(amplitude(ph[use], m[use], e[use]))
    return np.percentile(values, [2.5, 97.5])

samples = [("Gaia G", d.g_obs_time.to_numpy()-2500, d.g_mag.to_numpy(),
            1.0857362/d.g_flux_over_error.to_numpy(), None)]
for band in ("r", "i"):
    data = z[z.filtercode == "z"+band]
    samples.append(("ZTF "+band, data.time.to_numpy(), data.mag.to_numpy(),
                    data.magerr.to_numpy(), data))
curves = []
i_times = z.loc[z.filtercode == "zi", "time"]
for label, t, m, e, data in samples:
    peaks = search(t, m, e)
    print(label, len(t), "leading periods (min)", 1440/np.array(peaks[:2]))
    if data is None:
        freq = peaks[0]
        b, _ = fit(t*freq, -m, e)
        phase0 = np.arctan2(b[2], b[1])/(2*np.pi) % 1
        print("Gaia frequency and phase origin", freq, phase0)
        print("Halves", [1440/search(t[I], m[I], e[I])[0]
                         for I in (t <= np.median(t), t > np.median(t))])
    ph = (t*freq - phase0) % 1
    b, _ = fit(ph, m, e)
    pp = amplitude(ph, m, e)
    print("Peak to peak", pp)
    if label == "ZTF r":
        keep = (t >= i_times.min()) & (t <= i_times.max())
        print("r in i date range, count and peak to peak", keep.sum(),
              amplitude(ph[keep], m[keep], e[keep]))
    if data is not None:
        print("Day bootstrap 95% interval", bootstrap(data, ph, m, e))
        dt = (data.mjd-57936.375)/365.25
        sep = np.hypot((data.ra-star.ra)*3600*np.cos(np.deg2rad(star.dec))-dt*star.pmra/1000,
                       (data.dec-star.dec)*3600-dt*star.pmdec/1000)
        print("Median separation (arcsec)", np.median(sep))
    for err in (e, np.ones_like(e)):
        _, r1 = fit(t*freq, m, err, (1, 2))
        _, r2 = fit(t*freq/2, m, err, (1, 2, 3, 4))
        print("BIC(2P) - BIC(P)", len(t)*np.log(r2/r1)+4*np.log(len(t)))
    curves.append((label, ph, m, e, b, pp))

ink = "#152f45"
fig, axes = plt.subplots(3, 1, figsize=(9.6, 8.0), sharex=True)
fig.subplots_adjust(left=.13, right=.96, top=.86, bottom=.13, hspace=.36)
fig.text(.055, .94, "J1929+1353   /   A 49.78-minute cycle", fontsize=20,
         weight="bold", color=ink)
fig.text(.056, .898, "Gaia DR4 4316641938676081280     •     One Gaia period and phase origin for all three bands",
         fontsize=11, color="#415e73")
grid = np.linspace(0, 1, 400)
for ax, (name, ph, m, e, b, pp), col in zip(axes, curves, ["#077b79", "#c25429", "#735696"]):
    y = (b[0]-m)*1000
    if name == "ZTF r":
        # Show means with empirical standard errors to resolve the small signal.
        for i in range(20):
            sel = (ph*20).astype(int) == i
            ax.errorbar(ph[sel].mean(), y[sel].mean(),
                        yerr=y[sel].std(ddof=1)/np.sqrt(sel.sum()), fmt="o",
                        ms=5, color=col, capsize=2, lw=1)
    else:
        ax.errorbar(ph, y, yerr=e*1000, fmt="o", ms=4, alpha=.76,
                    color=col, ecolor=col+"60", lw=.85)
    ax.plot(grid, -1000*(b[1]*np.cos(2*np.pi*grid)+b[2]*np.sin(2*np.pi*grid)),
            lw=2.1, color=ink)
    ax.set_title(f"{name}    /    {len(ph):,} observations", loc="left",
                 size=11, color=col, weight="bold")
    ax.set_title(f"{pp:.3f} mag peak to peak", loc="right", size=10, color=ink)
    ax.set_xlim(-.01, 1.01)
    ax.set_ylim(-235, 235)
    ax.set_yticks([-200,-100,0,100,200])
    ax.spines[["top", "right", "left"]].set_visible(False)
    ax.spines["bottom"].set_color("#ccd8df")
    ax.tick_params(colors="#426073", length=0, pad=6)
    ax.grid(color="#e4ebef", lw=.7)
    ax.set_axisbelow(True)
fig.text(.028,.50,"Relative brightness (mmag)     •     brighter up",rotation=90,
         ha="center",va="center",color=ink,fontsize=11)
axes[-1].set_xlabel("Phase",color=ink)
fig.text(.055,.026,"Gaia G and ZTF i show single visits. ZTF r shows 20 bin means. Curves fit the individual observations.",
         fontsize=10,color="#415e73")
buf = BytesIO()
fig.savefig(buf, format="png", dpi=160)
output = Path(__file__).resolve().parents[2] / "assets" / Path(__file__).resolve().parent.name / "fold.webp"
output.parent.mkdir(parents=True, exist_ok=True)
Image.open(buf).convert("RGB").save(output, quality=89, method=6)
