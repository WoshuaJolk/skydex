"""Offline period search, alias test and figure for Gaia DR4 6613823540724703872."""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from astropy.timeseries import LombScargle
from scipy.optimize import minimize_scalar

HERE = Path(__file__).resolve().parent
rng = np.random.default_rng(2215)


def best(t, y, err):
    model = LombScargle(t, y, err)
    df = 0.1 / np.ptp(t)
    grid = np.arange(0.1, 100.0, df)
    power = model.power(grid, method="fast", assume_regular_frequency=True,
                        method_kwds={"trig_sum_kwds": {"oversampling": 8}})
    f = grid[power.argmax()]
    opt = minimize_scalar(lambda x: -model.power(x, method="cython"),
                          bounds=(f-1.5*df, f+1.5*df), method="bounded",
                          options={"xatol": 1e-11})
    return opt.x, -opt.fun


def phase(model, f):
    offset, sn, cs = model.model_parameters(f)
    return np.arctan2(sn, cs) / (2*np.pi)


def amplitude_interval(t, y, err, f):
    """Conditional on the selected frequency. Resample whole observing dates."""
    theta = 2*np.pi*t*f
    x = np.column_stack([np.ones(len(t)), np.sin(theta), np.cos(theta)])
    xw = x / err[:, None]
    yw = y / err
    night, group = np.unique(np.floor(t), return_inverse=True)
    group = group.ravel()
    amps = []
    for _ in range(3000):
        mult = np.bincount(rng.integers(len(night), size=len(night)), minlength=len(night))
        w = np.sqrt(mult[group])
        co = np.linalg.lstsq(xw*w[:, None], yw*w, rcond=None)[0]
        amps.append(2*np.hypot(*co[1:]))
    return np.percentile(amps, [2.5, 97.5])


cat = pd.read_csv(HERE/"source.csv", dtype={"source_id": str}).iloc[0]
g = pd.read_csv(HERE/"gaia.csv").sort_values("g_obs_time")
sm = pd.read_csv(HERE/"skymapper.csv")
t, y = g.g_obs_time.values, g.g_mag.values
err = 1.0857362 / g.g_flux_over_error.values
f, power = best(t, y, err)
print(cat.source_id, cat.phot_variable_best_class, "G", cat.phot_g_mean_mag)
print("Gaia frequency, period (min), power", f, 1440/f, power)
print("Unweighted period (min)", 1440 / best(t, y, None)[0])
for sel in np.array_split(np.arange(len(t)), 2):
    fh, ph = best(t[sel], y[sel], err[sel])
    print("Half", len(sel), "period (min), power", 1440/fh, ph)

gaia = LombScargle(t, y, err)
prediction = gaia.model(t, f)
long_wave = gaia.model(t, cat.ls_frequency)
print("Long-wave simulation at short frequency",
      LombScargle(t, long_wave, err).power(f))
residual = LombScargle(t, y-prediction, err)
for a in (cat.ls_frequency, cat.hybrid_frequency):
    print("DR4 frequency, period (min), delta f", a, 1440/a, f-a)
    print("Observed, fitted-sine-only and residual powers at that frequency",
          gaia.power(a), LombScargle(t, prediction, err).power(a), residual.power(a))

series = [("Gaia G", t, y, err)]
for band in ("g", "r"):
    q = sm[sm["filter"] == band]
    series.append(("SkyMapper "+band, q.bjd_tcb_offset.values,
                   q.mag_psf.values, q.e_mag_psf.values))

plt.rcParams.update({"font.size": 12, "axes.spines.top": False, "axes.spines.right": False})
fig, axes = plt.subplots(1, 3, figsize=(12.6, 4.55), sharey=True)
fig.subplots_adjust(left=.083, right=.98, bottom=.225, top=.72, wspace=.13)
fig.text(.038, .89, "J2215-3152   /   A 64.26-minute cycle", fontsize=20, weight="bold")
fig.text(.038, .807, "Gaia DR4 6613823540724703872    |    One frequency, separate fits in each band", color="#485567")
u = np.linspace(0, 1, 401)
ref = phase(gaia, f)
zero = ref + .5 - .30
for ax, (label, t, y, e), color in zip(axes, series, ["#27507c", "#097360", "#ac432c"]):
    model = LombScargle(t, y, e)
    amp = 2*np.linalg.norm(model.model_parameters(f)[1:])
    delta = (phase(model, f) - ref + .5) % 1 - .5
    peak, strength = best(t, y, e)
    print(label, len(y), "free search (min, power)", 1440/peak, strength)
    print("Power at Gaia period and catalog LS feature", model.power(f),
          model.power(cat.ls_frequency))
    print("Peak-to-peak mag, conditional 95% range, peak lag in cycles",
          amp, amplitude_interval(t, y, e, f), delta)
    mean = model.offset() + model.model_parameters(f)[0]
    ax.errorbar((t*f-zero) % 1, y-mean, e, fmt="o", ms=4.5, color=color,
                alpha=.73, elinewidth=.85)
    ax.plot(u, model.model((u+zero)/f, f)-mean, lw=2.3, color=color)
    ax.set(xlim=(-.02, 1.02), ylim=(.41, -.41), xticks=[0,.25,.5,.75,1], xlabel="Phase")
    ax.set_title(f"{label}  /  {len(y)} points", loc="left", fontsize=13)
    ax.grid(color="#e3e8eb", linewidth=.7)
    ax.set_axisbelow(True)
axes[0].set_ylabel("Relative magnitude")
fig.text(.04,.033,"Brighter is up. Bars show reported errors. The two ground-based series sample only part of the cycle.",fontsize=11)
output = Path(__file__).resolve().parents[2] / "assets" / Path(__file__).resolve().parent.name / "fold.webp"
output.parent.mkdir(parents=True, exist_ok=True)
fig.savefig(output, dpi=125, pil_kwargs={"quality": 89})
