#!/usr/bin/env python3
"""Four TESS dips of TIC 448567661, measured from public light curves.

Needs numpy, scipy, astropy, matplotlib. Run in an empty folder:
    python3 analyze.py
Downloads nine public files (about 9 MB) into ./tess_data, then writes
results.json, dips.csv (binned points around each dip) and figure.png.
"""
import csv, json, os, urllib.request
from concurrent.futures import ThreadPoolExecutor
import numpy as np
from astropy.io import fits
from scipy.optimize import least_squares

TIC = "0000000448567661"
S3 = "https://stpubdata.s3.amazonaws.com/tess/public/tid"
MAST = "https://mast.stsci.edu/api/v0.1/Download/file?uri=mast:HLSP/qlp"
SPOC = {99: ("2026005125623", "0300"), 100: ("2026033082000", "0302"),
        101: ("2026060005000", "0303"), 102: ("2026086090000", "0304")}
QLP = [11, 12, 38, 39, 65]
GUESS = {39: 2367.45, 65: 3069.54, 101: 4101.64, 102: 4142.92}
CYCLE = {39: -42, 65: -25, 101: 0, 102: 1}
HALF = 0.9          # days of data used on each side of a dip
BIN = 10 / 1440.0   # fit on 10-minute bins
RNG = np.random.default_rng(448567661)


def fetch(sector):
    d = f"{TIC[:4]}/{TIC[4:8]}/{TIC[8:12]}/{TIC[12:]}"
    if sector in SPOC:
        stamp, run = SPOC[sector]
        name = f"tess{stamp}-s{sector:04d}-{TIC}-{run}-s_lc.fits"
        url = f"{S3}/s{sector:04d}/{d}/{name}"
    else:
        name = f"hlsp_qlp_tess_ffi_s{sector:04d}-{TIC}_tess_v01_llc.fits"
        url = f"{MAST}/s{sector:04d}/{d}/{name}"
    path = os.path.join("tess_data", name)
    if not os.path.exists(path):
        req = urllib.request.Request(url, headers={"User-Agent": "generic-client"})
        with urllib.request.urlopen(req, timeout=90) as r:
            data = r.read()
        with open(path, "wb") as f:
            f.write(data)
    return sector, path


def load(sector, path):
    with fits.open(path) as h:
        d = h[1].data
        t = np.asarray(d["TIME"], float)
        ok = (np.asarray(d["QUALITY"]) == 0) & np.isfinite(t)
        names = d.columns.names
        detr = next(c for c in ("PDCSAP_FLUX", "DET_FLUX", "KSPSAP_FLUX") if c in names)
        out = {"start": float(np.nanmin(t)), "end": float(np.nanmax(t))}
        for key, col in (("corrected", detr), ("raw", "SAP_FLUX")):
            y = np.asarray(d[col], float)
            m = ok & np.isfinite(y)
            out[key] = (t[m], y[m] / np.median(y[m]))
    return out


def binned(t, y, step):
    k = np.floor(t / step).astype(int)
    rows = []
    for u in np.unique(k):
        m = k == u
        if m.sum() >= 1:
            rows.append((t[m].mean(), np.mean(y[m]), m.sum()))
    return np.array(rows).T


def trap(t, c, depth, t14, ing):
    """Trapezoid: t14 total duration, ing length of each slope (days)."""
    x = np.abs(t - c)
    return -depth * np.clip((t14 / 2 - x) / max(ing, 1e-4), 0, 1)


def fit_dip(t, y, c0, order=2):
    m = np.abs(t - c0) < HALF
    tb, yb, n = binned(t[m], y[m], BIN)
    w = np.sqrt(n / n.max())

    def parts(p, yy):
        shape = trap(tb, c0 + p[0], 1.0, p[1], p[2])
        A = np.vstack([shape] + [(tb - c0) ** k for k in range(order + 1)]).T
        coef = np.linalg.lstsq(A * w[:, None], yy * w, rcond=None)[0]
        return coef, A @ coef

    def solve(yy, starts):
        best = None
        for s in starts:
            r = least_squares(lambda p: (yy - parts(p, yy)[1]) * w, s,
                              bounds=([-0.15, 0.12, 0.005], [0.15, 0.45, 0.06]),
                              diff_step=1e-2)
            if best is None or r.cost < best.cost:
                best = r
        return best.x

    p = solve(yb, [[dc, 0.29, i] for dc in (-0.03, 0, 0.03) for i in (0.015, 0.045)])
    coef, model = parts(p, yb)
    res = yb - model
    # Errors: resample residuals in 50-minute blocks, which keeps short-term red noise.
    L, N, boot = 5, len(res), []
    for _ in range(200):
        i0 = RNG.integers(0, N - L + 1, N // L + 1)
        r = np.concatenate([res[i:i + L] for i in i0])[:N]
        q = solve(model + r, [p])
        boot.append([c0 + q[0], parts(q, model + r)[0][0] * 1e6, q[1] * 24, q[2] * 24])
    err = np.std(boot, axis=0)
    base = np.vstack([(tb - c0) ** k for k in range(order + 1)]).T @ coef[1:]
    return {"center_btjd": c0 + p[0], "center_err": err[0],
            "depth_ppm": coef[0] * 1e6, "depth_err": err[1],
            "duration_h": p[1] * 24, "duration_err": err[2],
            "ingress_h": p[2] * 24, "ingress_err": err[3]}, (tb, yb - base, n)


def box(t, y, c, half_in=0.125, lo=0.17, hi=0.7, order=1):
    """Mean flux change (ppm, negative = dip) in a fixed box, polynomial baseline outside."""
    x = t - c
    i, o = np.abs(x) < half_in, (np.abs(x) > lo) & (np.abs(x) < hi)
    if i.sum() < 5 or min((o & (x < 0)).sum(), (o & (x > 0)).sum()) < 10:
        return None
    # The gap test: at least 80% of the box and 50% of each shoulder must hold data.
    dt = np.median(np.diff(t))
    if i.sum() * dt < 0.8 * 2 * half_in or min((o & (x < 0)).sum(), (o & (x > 0)).sum()) * dt < 0.5 * (hi - lo):
        return None
    c_ = np.polyfit(x[o], y[o], order)
    return float(np.mean(y[i] - np.polyval(c_, x[i])) * 1e6)


def clock(cent, err, sectors, extra=None):
    n = np.array([CYCLE[s] for s in sectors], float)
    t = np.array([cent[s] for s in sectors])
    e = np.array([max(err[s], (extra or {}).get(s, 0)) for s in sectors])
    A = np.vstack([np.ones_like(n), n]).T / e[:, None]
    (t0, p), *_ = np.linalg.lstsq(A, t / e, rcond=None)
    r = t - t0 - p * n
    return {"period_d": p, "t0_btjd": t0, "chi2": float(np.sum((r / e) ** 2)),
            "dof": len(n) - 2, "late_hours": {s: float(v * 24) for s, v in zip(sectors, r)}}


def main():
    os.makedirs("tess_data", exist_ok=True)
    with ThreadPoolExecutor(3) as ex:
        paths = dict(ex.map(fetch, QLP + list(SPOC)))
    lc = {s: load(s, p) for s, p in paths.items()}
    out, points = {"fits": {}, "checks": {}}, {}

    for s, c0 in GUESS.items():
        out["fits"][s] = {}
        for kind in ("corrected", "raw"):
            for order in (1, 2, 3):
                r, pts = fit_dip(*lc[s][kind], c0, order)
                out["fits"][s][f"{kind}_poly{order}"] = r
                if kind == "corrected" and order == 2:
                    points[s] = pts
        t = lc[s]["corrected"][0]
        out["fits"][s]["days_after_first_good_exposure"] = out["fits"][s]["corrected_poly2"]["center_btjd"] - float(t[0])

    f = {s: out["fits"][s]["corrected_poly2"] for s in GUESS}
    cen, err = {s: v["center_btjd"] for s, v in f.items()}, {s: v["center_err"] for s, v in f.items()}
    ck = out["checks"]
    ck["clock_all_four"] = clock(cen, err, [39, 65, 101, 102])
    # Equal 15-minute errors: the quoted result, because it does not hang on small error changes.
    ck["clock_all_four_15min_floor"] = clock(cen, err, [39, 65, 101, 102], {s: 0.0104 for s in GUESS})
    P = cen[102] - cen[101]
    sP = float(np.hypot(err[101], err[102]))
    ck["recent_pair"] = {"separation_d": P, "err_d": sP}
    ck["older_dips_from_recent_pair"] = {
        s: {"predicted_btjd": cen[101] + CYCLE[s] * P,
            "prediction_err_d": float(np.hypot((1 - CYCLE[s]) * err[101], CYCLE[s] * err[102])),
            "observed_minus_predicted_d": cen[s] - cen[101] - CYCLE[s] * P} for s in (39, 65)}
    # Pairwise mean periods: a fixed clock would make these equal.
    ck["mean_period_between"] = {
        f"{a}-{b}": [(cen[b] - cen[a]) / (CYCLE[b] - CYCLE[a]),
                     float(np.hypot(err[a], err[b])) / (CYCLE[b] - CYCLE[a])]
        for a, b in ((39, 65), (65, 101), (101, 102))}

    # Same box depth against every other position in the sector: is the dip the deepest?
    ck["box_scan"] = {}
    for s in lc:
        for kind in ("corrected", "raw"):
            t, y = lc[s][kind]
            # Count individual good exposures, not partly filled bins, for coverage.
            g = np.arange(t[0], t[-1], 1 / 24)
            v = [(c, box(t, y, c)) for c in g]
            v = np.array([a for a in v if a[1] is not None])
            if not len(v):
                continue
            far = np.ones(len(v), bool)
            if s in cen:
                far = np.abs(v[:, 0] - cen[s]) > 0.5
            lo, hi = v[np.argmin(v[:, 1])], v[np.argmax(v[:, 1])]
            ck["box_scan"][f"S{s}_{kind}"] = {
                "deepest_btjd": lo[0], "deepest_ppm": lo[1], "brightest_btjd": hi[0], "brightest_ppm": hi[1],
                "scatter_away_ppm": float(np.std(v[far, 1])), "deepest_away_ppm": float(v[far, 1].min()),
                "positions": len(v)}

    # S65: the box value depends on the time and shoulders that are chosen.
    ck["s65_box_ppm"] = {}
    for kind in ("corrected", "raw"):
        for label, c in (("at_fitted_center", cen[65]), ("at_first_find_time_3069.62", 3069.62),
                         ("at_first_find_clock_3069.70", 4101.6457 - 25 * 41.2778)):
            for hi in (0.5, 0.7):
                for order in (0, 1, 2):
                    ck["s65_box_ppm"][f"{kind}|{label}|shoulder_to_{hi}d|poly{order}"] = box(
                        *lc[65][kind], c, 0.13, 0.22, hi, order)
    mid = cen[101] + P / 2
    ck["half_period"] = {"btjd": mid, "ppm_corrected": box(*lc[101]["corrected"], mid),
                         "ppm_raw": box(*lc[101]["raw"], mid)}

    depth = np.array([f[s]["depth_ppm"] for s in f]); de = np.array([f[s]["depth_err"] for s in f])
    dm = float(np.sum(depth / de**2) / np.sum(1 / de**2))
    ck["mean_depth_ppm"] = [dm, float(np.sum(de**-2.0) ** -0.5)]
    # Inferred, not measured: needs the star to be the source and its catalogue radius.
    ck["radius_if_planet_on_target"] = {"assumed_star_radius_rsun": 1.388,
                                        "earth_radii": float(np.sqrt(dm * 1e-6) * 1.388 * 109.08)}

    with open("results.json", "w") as fh:
        json.dump(out, fh, indent=1, default=lambda x: x.item() if hasattr(x, "item") else str(x))
    with open("dips.csv", "w", newline="") as fh:
        w = csv.writer(fh); w.writerow(["sector", "hours_from_center", "flux_change_ppt", "err_ppt"])
        for s, (tb, r, _) in points.items():
            x = (tb - cen[s]) * 24
            for lo in np.arange(-14, 14, 0.5):
                m = (x >= lo) & (x < lo + 0.5)
                if m.sum() >= 2:
                    w.writerow([s, f"{x[m].mean():.3f}", f"{r[m].mean()*1e3:.3f}",
                                f"{r[m].std(ddof=1)/np.sqrt(m.sum())*1e3:.3f}"])
    plot(points, f, ck)
    show(f, ck, out)


def plot(points, f, ck):
    import matplotlib; matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    col = {39: "#9a4a12", 65: "#c2571a", 101: "#0b6b6b", 102: "#1d4f9e"}
    fig, ax = plt.subplots(1, 5, figsize=(13, 3.4), gridspec_kw={"width_ratios": [1, 1, 1, 1, .8]})
    for a, s in zip(ax, f):
        tb, r, _ = points[s]; x = (tb - f[s]["center_btjd"]) * 24
        a.plot(x, r * 1e3, ".", ms=2, color=col[s], alpha=.35)
        g = np.arange(-14, 14, .5)
        bins = [(x >= b) & (x < b + .5) for b in g]
        bins = [m for m in bins if m.sum() >= 2]  # the same rule as dips.csv
        a.plot([x[m].mean() for m in bins], [r[m].mean() * 1e3 for m in bins], "o", ms=3.5, color=col[s])
        q = np.linspace(-14, 14, 500)
        a.plot(q, trap(q / 24, 0, f[s]["depth_ppm"] / 1e3, f[s]["duration_h"] / 24, f[s]["ingress_h"] / 24), "k", lw=1.3)
        a.set(title=f"S{s}, BTJD {f[s]['center_btjd']:.3f}", xlim=(-14, 14), ylim=(-7.5, 4), xlabel="hours from fitted center")
    for a in ax[1:4]: a.set_yticklabels([])
    ax[0].set_ylabel("flux change (ppt)")
    late = ck["clock_all_four_15min_floor"]["late_hours"]
    for i, s in enumerate(f):
        ax[4].errorbar(i, late[s], f[s]["center_err"] * 24, fmt="o", color=col[s])
    ax[4].axhline(0, color="gray", lw=.8)
    ax[4].set(title="late vs best ~41 d clock (h)", xticks=range(4), xticklabels=[f"S{s}" for s in f])
    fig.tight_layout(); fig.savefig("figure.png", dpi=110)


def show(f, ck, out):
    for s, v in f.items():
        print(f"S{s}: {v['center_btjd']:.4f}+-{v['center_err']:.4f}  {v['depth_ppm']:.0f}+-{v['depth_err']:.0f} ppm  "
              f"{v['duration_h']:.2f}+-{v['duration_err']:.2f} h  ingress {v['ingress_h']:.2f}+-{v['ingress_err']:.2f}  "
              f"{out['fits'][s]['days_after_first_good_exposure']:.2f} d after first good exposure")
        print("   ", {k: (round(float(x["depth_ppm"])), round(float(x["center_btjd"]), 3)) for k, x in out["fits"][s].items() if isinstance(x, dict)})
    print(json.dumps(ck, indent=1, default=lambda x: x.item() if hasattr(x, "item") else str(x)))


if __name__ == "__main__":
    main()
