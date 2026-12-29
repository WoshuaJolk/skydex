"""Offline box searches and night-bootstrap test for Gaia DR4 15489954171887232."""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numba as nb
import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
nb.set_num_threads(min(4, nb.get_num_threads()))
rng = np.random.default_rng(3281)


@nb.njit(parallel=True)
def box_power(times, mag, freqs):
    """Fraction of the unweighted variance accounted for by one dimming window."""
    scores = np.zeros(len(freqs))
    y = mag - mag.mean()
    n = len(y)
    ss = np.dot(y, y)
    for i in nb.prange(len(freqs)):
        hist = np.zeros(101)
        ct = np.zeros(101)
        for j in range(n):
            ph = times[j] * freqs[i]
            b = min(100, int(100 * (ph-np.floor(ph))) + 1)
            hist[b] += y[j]
            ct[b] += 1
        for b in range(1, 101):
            hist[b] += hist[b-1]
            ct[b] += ct[b-1]
        for b in range(100):
            for width in (4, 6, 8, 10):
                a = b + width
                if a > 100:
                    value = hist[a-100] - hist[b] + hist[100]
                    k = ct[a-100] - ct[b] + n
                else:
                    value = hist[a] - hist[b]
                    k = ct[a] - ct[b]
                if value <= 0 or k < 4 or k > 0.30*n:
                    continue
                scores[i] = max(scores[i], value*value*n/(k*(n-k)*ss))
    return scores


def search(t, y, upper):
    freqs = np.arange(0.4, upper, 0.00001)
    score = box_power(np.ascontiguousarray(t-t[0]), np.ascontiguousarray(y), freqs)
    best = freqs[score.argmax()]
    def local(f):
        return score[abs(freqs - f) < 1/np.ptp(t)].max()
    print("Peak min, power, best half-period and double-period powers",
          1440/best, score.max(), local(2*best), local(best/2))


def wrap(ph):
    return (ph + .5) % 1 - .5


def night_test(t, y, ph):
    # Two equal windows fixed from Gaia. Preserve multiple exposures within a night.
    a, b = abs(ph) < .06, abs(ph) > .44
    _, groups = np.unique(np.floor(t+.5), return_inverse=True)
    print("Nights in both windows", len(np.intersect1d(groups[a], groups[b])))
    blocks = np.stack([np.bincount(groups.ravel(), weights=v)
                       for v in (a, b, y*a, y*b)], axis=1)
    values = []
    for _ in range(20):
        r = rng.integers(len(blocks), size=(500, len(blocks)))
        ca, cb, ma, mb = blocks[r].sum(axis=1).T
        valid = (ca > 0) & (cb > 0)
        values.extend(ma[valid]/ca[valid] - mb[valid]/cb[valid])
    print("Window counts, difference (mag), conditional 95% interval",
          a.sum(), b.sum(), y[a].mean()-y[b].mean(), np.percentile(values, [2.5, 97.5]))
    for half in np.array_split(np.arange(len(t)), 2):
        print("Time half, window difference", y[half][a[half]].mean()-y[half][b[half]].mean())


cat = pd.read_csv(HERE/"source.csv", dtype={"source_id": str}).iloc[0]
print(cat.source_id, cat.phot_variable_best_class, "G", cat.phot_g_mean_mag)
print("Classification feature periods", 1440/cat.ls_frequency, 1440/cat.hybrid_frequency)
g = pd.read_csv(HERE/"gaia.csv").sort_values("g_obs_time")
ztf = pd.read_csv(HERE/"ztf.csv").sort_values("hjd")
assert ztf.expid.is_unique and g.transit_id.is_unique
ztf["dm"] = ztf.mag - ztf.groupby("oid").mag.transform("median")
t, y = g.g_obs_time.values, g.g_mag.values
series = [("Gaia G", t, y - np.median(y))]
for band in ("g", "r"):
    q = ztf[ztf.filtercode == "z"+band]
    series.append(("ZTF "+band, q.hjd.values - 2455197.5, q.dm.values))
for label, times, mag in series:
    print(label, len(mag))
    search(times, mag, 12.1 if label == "Gaia G" else 6.)

# The original Gaia search period is kept fixed for the independent ZTF window test.
period = 878.5309
idx = np.argsort(-y)[:6]
dt = wrap((t[idx]-t[idx[0]])*1440/period)
t0 = t[idx[0]] + (dt.min()+dt.max())*.5 * period/1440
print("Gaia time anchor, offset from JD 2455197.5", t0)
plt.rcParams.update({"font.size": 12, "axes.spines.top": False, "axes.spines.right": False})
fig, axes = plt.subplots(1, 3, figsize=(12.6, 4.65), sharey=True)
fig.subplots_adjust(left=.083, right=.98, bottom=.224, top=.72, wspace=.13)
fig.text(.038,.89,"J0309+1022   /   The two minima differ in depth",fontsize=20,weight="bold")
fig.text(.038,.807,"Gaia DR4 15489954171887232    |    One 14.64-hour cycle per panel",color="#485567")
for ax, (label, t, y), color in zip(axes, series, ["#27507c", "#097360", "#ac432c"]):
    ph = wrap((t-t0)*1440/period)
    x = (ph + .25) % 1
    for mid in (.25, .75):
        ax.axvspan(mid-.06, mid+.06, color="#dfe6eb", alpha=.8, lw=0)
    if label == "Gaia G":
        ax.errorbar(x, y, 1.0857362/g.g_flux_over_error.values, fmt="o", ms=4.5,
                    color=color, elinewidth=.9, alpha=.8)
    else:
        print(label)
        night_test(t, y, ph)
        ax.scatter(x, y, color=color, s=10, alpha=.29, edgecolor="none")
        bins = (x*40).astype(int)
        avg = [y[bins == k].mean() if (bins == k).sum() >= 3 else np.nan for k in range(40)]
        ax.plot((np.arange(40)+.5)/40, avg, "o-", lw=2, ms=3, color=color)
    ax.set(xlim=(-.02, 1.02), ylim=(.91, -.62), xticks=[0,.25,.5,.75,1], xlabel="Phase")
    ax.set_title(f"{label}  /  {len(y)} points", loc="left", fontsize=13)
    ax.grid(color="#e3e8eb", linewidth=.7)
    ax.set_axisbelow(True)
axes[0].set_ylabel("Relative magnitude")
fig.text(.04,.033,"Brighter is up. Shading marks the windows compared in ZTF. Lines show means in 40 phase bins.",fontsize=11)
output = Path(__file__).resolve().parents[2] / "assets" / Path(__file__).resolve().parent.name / "fold.webp"
output.parent.mkdir(parents=True, exist_ok=True)
fig.savefig(output, dpi=125, pil_kwargs={"quality": 89})
