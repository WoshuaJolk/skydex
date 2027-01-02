#!/usr/bin/env python3
"""Roman J052155.05-693558.8: microlensing candidate toward the LMC.

Recomputes every quoted number from the CSV files next to this script. No network access.

    python3 -I analyze.py            writes measurements.json and chart_data.csv
    python3 -I analyze.py --verify   writes nothing, compares with those two files, exit code 0 if all agree

Needs Python 3.9+, numpy and scipy. Runs in under a minute.

Light-curve model, for a shape S(t) with S = A(t) - 1 for a point lens:
    Level-2 aperture flux = base + fs * S(t)          (linear terms solved exactly at each step)
    Level-4 PSF flux      = base4 + fs4 * S(t)        (own linear terms: a PSF fit excludes most of the blend)
"""
import csv
import json
import sys
from pathlib import Path

import numpy as np
from scipy.optimize import brentq, minimize
from scipy.stats import chi2 as chi2_dist
from scipy.stats import linregress

HERE = Path(__file__).resolve().parent
T_REF = 61356.0            # MJD; all times in the fits are relative to this
PIX_MAS = 110.0
FLOOR_L2, FLOOR_L4 = 0.015, 0.004   # fractional error floors, added in quadrature
TE_GRID = (15, 17.5, 20, 22.5, 25, 27.5, 30, 35, 40, 45, 50, 60, 70, 80, 100, 120)
TE_LONG = (200, 400, 1000, 1e4, 1e5)   # the last one stands for the limit of an endless event
TE_MAX = TE_LONG[-1]
BANDS = ("F062", "F087", "F106", "F129", "F146", "F158", "F184", "F213")
LAM = dict(zip(BANDS, (0.620, 0.869, 1.060, 1.293, 1.464, 1.577, 1.842, 2.125)))   # micron
OUT = {}


def table(name):
    with open(HERE / name, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    cols = {}
    for k in rows[0]:
        v = [r[k] for r in rows]
        try:
            cols[k] = np.array([float(x) if x != "" else np.nan for x in v])
        except ValueError:
            cols[k] = np.array(v)
    return cols


def mag(x):
    return -2.5 * np.log10(x)


def ab(njy):
    return 31.4 + mag(njy)


# ---------------------------------------------------------------- shapes
def magnification(u):
    return (u * u + 2) / (u * np.sqrt(u * u + 4))


def pspl(p, t):            # t0, ln u0, ln tE
    return magnification(np.hypot(np.exp(p[1]), (t - p[0]) / np.exp(p[2]))) - 1


def fred(p, t):            # t0, ln tau_rise, ln tau_decay; exponential rise and decay
    d = t - p[0]
    return np.exp(-np.where(d < 0, -d / np.exp(p[1]), d / np.exp(p[2])))


def gauss_rise(p, t):      # Gaussian rise, exponential decay
    d = t - p[0]
    return np.exp(-np.where(d < 0, (d / np.exp(p[1]))**2 / 2, d / np.exp(p[2])))


def lorentz(p, t):         # t0, ln half-width
    return 1 / (1 + ((t - p[0]) / np.exp(p[1]))**2)


def sinusoid(p, t):        # t of maximum, ln period
    return (1 + np.cos(2 * np.pi * (t - p[0]) / np.exp(p[1]))) / 2


SHAPES = {"pspl": pspl, "fred": fred, "gauss_rise": gauss_rise, "lorentz": lorentz, "sinusoid": sinusoid}
LN = np.log
STARTS = {
    "pspl": [(a, b, c) for a in (-1, 0, 1) for b in (-3.5, -2, -1) for c in (3.2, 4.2)],
    "fred": [(a, b, c) for a in (-3, -1, 1) for b in (1, 2, 3) for c in (1.5, 2.5)],
    "gauss_rise": [(a, b, c) for a in (-3, -1, 1) for b in (1, 2, 3) for c in (1.5, 2.5)],
    "lorentz": [(a, b) for a in (-3, -1, 1) for b in (1, 2, 3)],
    "sinusoid": [(a, b) for a in (-6, 0, 6) for b in (LN(40), LN(60), LN(90), LN(140))]}
BOUNDS = {"pspl": [(-15, 7), (-8, 1), (LN(15), LN(120))], "fred": [(-15, 7), (-1, 5), (-1, 5)],
          "gauss_rise": [(-15, 7), (-1, 5), (-1, 5)], "lorentz": [(-15, 7), (-1, 5)],
          "sinusoid": [(-60, 60), (LN(20), LN(200))]}


def linear(s, y, e, lens):
    """Best base and amplitude. Lens: 0 <= source flux <= base flux. Others: amplitude >= 0 and base >= 0."""
    w = e**-2
    sw, ss, sy = w.sum(), (w * s).sum(), (w * y).sum()
    d = sw * (w * s * s).sum() - ss**2
    fs = (sw * (w * s * y).sum() - ss * sy) / d if d > 0 else 0.0
    base = (sy - fs * ss) / sw
    if fs < 0:
        fs, base = 0.0, sy / sw
    elif lens and base < fs:
        fs = base = (w * (s + 1) * y).sum() / (w * (s + 1)**2).sum()
    elif base < 0:
        fs, base = (w * s * y).sum() / (w * s * s).sum(), 0.0
    return (w * (y - base - fs * s)**2).sum(), fs, base


class Data:
    """Level-2 F146 points, plus (optionally) the Level-4 bins with their own linear terms."""

    def __init__(self, t, y, e, t4=None, y4=None, e4=None):
        self.sets = [(t, y, e)] + ([(t4, y4, e4)] if t4 is not None else [])
        self.n = sum(len(s[0]) for s in self.sets)

    def parts(self, name, p):
        return [linear(SHAPES[name](p, t), y, e, name == "pspl") for t, y, e in self.sets]

    def chi2(self, name, p):
        return sum(x[0] for x in self.parts(name, p))

    def without(self, i):
        t, y, e = (np.delete(v, i) for v in self.sets[0])
        return Data(t, y, e, *(self.sets[1] if len(self.sets) > 1 else ()))


def simplex(f, starts, bounds):
    """Multi-start Nelder-Mead. The best start must converge, and a restart from it must not find better."""
    opt = dict(xatol=1e-7, fatol=1e-9, maxiter=4000, maxfev=4000)
    coarse = sorted((minimize(f, s, method="Nelder-Mead", bounds=bounds, options=dict(xatol=1e-2, fatol=1e-2)) for s in starts),
                    key=lambda r: r.fun)[:2]
    res = min((minimize(f, r.x, method="Nelder-Mead", bounds=bounds, options=opt) for r in coarse), key=lambda r: r.fun)
    again = minimize(f, res.x, method="Nelder-Mead", bounds=bounds, options=opt)
    assert res.success and again.success, res.message
    assert res.fun - again.fun < 1e-3, "optimizer had not converged"
    return again


def fit(data, name):
    return simplex(lambda p: data.chi2(name, p), STARTS[name], BOUNDS[name])


def fixed_te(data, te, hint=None):
    f = lambda p: data.chi2("pspl", (p[0], p[1], LN(te)))
    starts = [hint] if hint is not None else [(a, b) for a in (-1, 0, 1) for b in (-3, -2, -1)]
    return simplex(f, starts, BOUNDS["pspl"][:1] + [(-15, 1)])


def describe(data, p):
    parts = data.parts("pspl", p)
    u0, te = np.exp(p[1]), np.exp(p[2])
    _, fs, base = parts[0]
    d = dict(t0_mjd=T_REF + p[0], u0=u0, tE_d=te, t_eff_d=u0 * te, A_max=magnification(u0), f_blend=1 - fs / base,
             F_base=base, F_source=fs, chi2=sum(x[0] for x in parts))
    if len(parts) > 1:
        d.update(level4_F_source=parts[1][1], level4_F_base=parts[1][2])
    return d


def profile(data):
    """chi2 at fixed tE, minimised over t0, u0 and the linear terms. Bounds come from a root search, not the grid.
    chi2 keeps falling slowly beyond 120 d, so limits are measured from the lowest chi2 out to tE = 1e5 d, not from 120 d."""
    rows, hint = [], None
    for te in TE_GRID + TE_LONG:
        r = min((fixed_te(data, te, h) for h in (hint, None) if h is not None or hint is None), key=lambda r: r.fun)
        hint = r.x
        rows.append(describe(data, (*r.x, LN(te))))
    short = min((r for r in rows if r["tE_d"] <= 120.001), key=lambda r: r["chi2"])
    ref = min(rows, key=lambda r: r["chi2"])
    best = ref["chi2"]
    res = dict(chi2_min_15_120=short["chi2"], tE_at_min_15_120_d=short["tE_d"], chi2_reference=best, tE_at_reference_d=ref["tE_d"])
    for name, d in (("2sigma", 4.0), ("3sigma", 9.0)):
        over = [r for r in rows if r["chi2"] - best > d and r["tE_d"] < ref["tE_d"]]
        if not over:
            res[f"tE_lower_{name}_d"] = None
            continue
        lo = max(over, key=lambda r: r["tE_d"])
        hi = min((r for r in rows if r["tE_d"] > lo["tE_d"]), key=lambda r: r["tE_d"])
        start = (lo["t0_mjd"] - T_REF, LN(lo["u0"]))
        x = brentq(lambda q: fixed_te(data, np.exp(q), start).fun - best - d, LN(lo["tE_d"]), LN(hi["tE_d"]), xtol=1e-5)
        res[f"tE_lower_{name}_d"] = float(np.exp(x))
        res[f"at_tE_lower_{name}"] = describe(data, (*fixed_te(data, np.exp(x), start).x, x))
    res["delta_chi2"] = {f"{r['tE_d']:g}": r["chi2"] - best for r in rows}
    res["grid"] = rows
    return res


def interval(data, key, centre, step, level=1.0):
    """Range of t0 or t_eff or A_max with chi2 within `level` of the reference minimum, all else free and tE in 15-1e5 d."""
    def f(v):
        def g(p):
            te = np.exp(p[1])
            if key == "t0":
                return data.chi2("pspl", (v, p[0], p[1]))
            u0 = np.exp(v) / te if key == "t_eff" else brentq(lambda u: magnification(u) - np.exp(v), 1e-9, 5)
            return data.chi2("pspl", (p[0], LN(u0), p[1]))
        first = [(-15, 1)] if key == "t0" else [(-15, 7)]
        starts = [(a, b) for a in ((-3.5, -2, -1) if key == "t0" else (-0.5, 0.5)) for b in (3.0, 3.7, 4.5, 7.0, 10.0)]
        return simplex(g, starts, first + [(LN(15), LN(TE_MAX))]).fun
    best = f(centre)
    out = []
    for sign in (-1, 1):
        a, b = centre, centre + sign * step
        for _ in range(12):
            if f(b) - REF[0] > level:
                out.append(brentq(lambda v: f(v) - REF[0] - level, a, b, xtol=1e-3))
                break
            a, b = b, b + sign * step
        else:
            out.append(None)
    assert best - REF[0] < level
    return out


REF = [0.0]


# ---------------------------------------------------------------- input
def load():
    L2 = table("j1_l2_master_photometry.csv")
    d = table("j1_pid1018_f146_lc.csv")
    ok = d["quality_flag"] == "OK"
    OUT["level4_rows"] = {v: dict(all=int((d["visit"] == v).sum()), valid=int((ok & (d["visit"] == v)).sum()))
                          for v in ("wfi10_d0", "wfi10_d1")}
    # Four Level-4 rows come from the same exposures as the four Program 1018 Level-2 frames. Each exposure may count
    # once only, so these rows stay in the CSV but are left out of the bins and of the slopes inside each visit.
    frames = L2["mjd_mid"][(L2["filter"] == "F146") & (L2["pid"] == 1018)]
    twin = np.min(abs(d["mjd_utc"][:, None] - frames), axis=1) < 1e-5
    assert twin.sum() == len(frames) == 4 and ok[twin].all()
    OUT["level4_overlap_excluded"] = [dict(csv_line=int(i) + 2, mjd=d["mjd_utc"][i], visit=d["visit"][i], psf_flux=d["psf_flux"][i])
                                      for i in np.where(twin)[0]]
    for v, c in OUT["level4_rows"].items():
        c.update(overlap_excluded=int((twin & (d["visit"] == v)).sum()), clipped=0, contributing=0)
    ok = ok & ~twin
    visits, bins = {}, []
    for v, n in (("wfi10_d0", 6), ("wfi10_d1", 8)):
        m = ok & (d["visit"] == v)
        t, y = d["mjd_utc"][m] - T_REF, d["psf_flux"][m]
        visits[v] = (t, y)
        for k in np.array_split(np.arange(len(t)), n):
            med = np.median(y[k])
            s = 1.4826 * np.median(abs(y[k] - med))
            good = k[abs(y[k] - med) < 5 * s]
            OUT["level4_rows"][v]["clipped"] += len(k) - len(good)
            OUT["level4_rows"][v]["contributing"] += len(good)
            bins.append((t[good].mean(), y[good].mean(),
                         np.hypot(y[good].std(ddof=1) / np.sqrt(len(good)), FLOOR_L4 * y[good].mean())))
    rows = OUT["level4_rows"]
    OUT["level4_rows"]["total"] = {k: sum(c[k] for c in rows.values()) for k in rows["wfi10_d0"]}
    OUT["fractional_error_floors"] = dict(level2=FLOOR_L2, level4_bins=FLOOR_L4)
    return L2, visits, np.array(bins).T


def check_inputs(L2):
    """comp_scale and comp_mad from the comparison-star table; target fluxes from the two published images."""
    st = table("comparison_stars_f146.csv")
    ds, dm = [], []
    for i in np.where(L2["filter"] == "F146")[0]:
        m = st["obs_id"] == L2["obs_id"][i]
        q = st["ap25"][m] / st["ref25"][m]
        s = np.median(q)
        ds.append(abs(s - L2["comp_scale"][i]))
        dm.append(abs(1.4826 * np.median(abs(q - s)) / s - L2["comp_mad"][i]))
    im = table("l2_cutouts_f146.csv")
    r = np.hypot(im["x_px"] - 50, im["y_px"] - 50)
    da = []
    for p in (1006, 1008):
        s = im[f"pid{p}"] - np.median(im[f"pid{p}"][(r >= 8) & (r <= 13)])
        da += [abs(s[r <= a].sum() - pick(L2, "F146", p)[k]) for a, k in ((2.2, "ap22_raw"), (3, "ap30_raw"), (4, "ap40_raw"))]
    assert max(ds) < 1e-4 and max(dm) < 1e-4, "comparison stars do not reproduce comp_scale, comp_mad"
    assert max(da) < 2e-3, "image pixels do not reproduce the target fluxes"
    OUT["input_checks"] = dict(comp_scale_reproduced_within_1e_4=True, comp_mad_reproduced_within_1e_4=True,
                               target_apertures_from_pixels_within_2e_3_counts=True)


def level2(L2, aperture):
    m = L2["filter"] == "F146"
    y = L2[f"{aperture}_corr"][m]
    return L2["mjd_mid"][m] - T_REF, y, y * np.hypot(L2["comp_mad"][m], FLOOR_L2)


def bjd_offset(L2, mjd):
    o = np.argsort(L2["mjd_mid"])
    return float(np.interp(mjd, L2["mjd_mid"][o], (L2["bjd_tdb"] - 2400000 - L2["mjd_mid"])[o]))


# ---------------------------------------------------------------- 1. light curve
def light_curve(L2, bins):
    t, y, e = level2(L2, "ap40")
    joint, only = Data(t, y, e, *bins), Data(t, y, e)
    t2, y2, e2 = level2(L2, "ap22")
    small = Data(t2, y2, e2, *bins)
    OUT["n_points"] = dict(level2_f146=len(t), level2_f146_not_1018=int(((L2["filter"] == "F146") & (L2["pid"] != 1018)).sum()),
                           level4_bins=len(bins[0]))
    OUT["profile_tE"] = {}
    best = {}
    for name, d in (("joint", joint), ("level2_only", only), ("joint_small_aperture", small)):
        pr = profile(d)
        OUT["profile_tE"][name] = pr
        best[name] = fit(d, "pspl")
        assert abs(best[name].fun - pr["chi2_min_15_120"]) < 0.01
    OUT["pspl_best_15_120"] = {k: describe(d, best[k].x) for k, d in (("joint", joint), ("level2_only", only), ("joint_small_aperture", small))}

    # limits are measured from the lowest chi2 out to tE = 1e5 d; central values are taken there as well
    pr = OUT["profile_tE"]["joint"]
    REF[0] = pr["chi2_reference"]
    far = pr["grid"][-1]
    c = (far["t0_mjd"] - T_REF, LN(far["u0"]), LN(far["tE_d"]))
    lo, hi = interval(joint, "t0", c[0], 0.3)
    off = bjd_offset(L2, T_REF + c[0])
    OUT["t0"] = dict(mjd=T_REF + c[0], minus_d=c[0] - lo, plus_d=hi - c[0], bjd_tdb=2400000 + T_REF + c[0] + off, bjd_minus_mjd=off,
                     two_sigma_mjd=[T_REF + v for v in interval(joint, "t0", c[0], 0.4, 4.0)])
    for lab, lev in (("1sigma", 1.0), ("2sigma", 4.0)):
        v = interval(joint, "t_eff", c[1] + c[2], 0.15, lev)
        OUT.setdefault("t_eff", dict(best_d=float(np.exp(c[1] + c[2]))))[lab + "_d"] = [None if q is None else float(np.exp(q)) for q in v]
    OUT["A_max_lower"] = {}
    c = best["joint"].x              # from here on, the best fit with tE in 15-120 d, which is also the curve in the chart
    a0 = LN(magnification(np.exp(c[1])))
    for lab, lev in (("2sigma", 4.0), ("3sigma", 9.0)):
        OUT["A_max_lower"][lab] = float(np.exp(interval(joint, "A_max", a0, -0.6, lev)[1]))

    # models on the same points; k counts shape parameters, Level-2 base and amplitude, and the two Level-4 linear terms
    shape = {"pspl": 3, "fred": 3, "gauss_rise": 3, "lorentz": 2, "sinusoid": 2}
    OUT["models"], fits = {}, {}
    for lab, d in (("joint", joint), ("level2_only", only), ("joint_small_aperture", small)):
        rows = {}
        for m, ns in shape.items():
            r = best[lab] if m == "pspl" else fit(d, m)
            if lab == "joint":
                fits[m] = r.x
            k = ns + 2 * len(d.sets)
            rows[m] = dict(k_physical=ns + 2, k_total=k, chi2=r.fun, dof=d.n - k, p_value=float(chi2_dist.sf(r.fun, d.n - k)),
                           bic=r.fun + k * LN(d.n), shape=r.x)
        for m in rows:
            rows[m]["delta_bic_vs_pspl"] = rows[m]["bic"] - rows["pspl"]["bic"]
        OUT["models"][lab] = rows
        OUT.setdefault("flare_minus_lens_chi2", {})[lab] = dict(
            lens_tE_to_120=rows["fred"]["chi2"] - rows["pspl"]["chi2"], lens_tE_to_1e5=rows["fred"]["chi2"] - OUT["profile_tE"][lab]["chi2_reference"])
    OUT["models"]["note"] = "dof is nominal: some parameters sit on a boundary (tE, source flux) and the errors are estimates."
    OUT["leave_one_out"] = {}
    for i in range(len(t)):
        d = joint.without(i)
        a, b = (minimize(lambda p, q=m: d.chi2(q, p), fits[m], method="Nelder-Mead", bounds=BOUNDS[m],
                         options=dict(xatol=1e-6, fatol=1e-7, maxiter=4000)) for m in ("pspl", "fred"))
        assert a.success and b.success
        OUT["leave_one_out"][f"{T_REF + t[i]:.3f}"] = dict(chi2_pspl=a.fun, chi2_fred=b.fun, delta=b.fun - a.fun)
    # frames the result leans on: the first epoch, the poor second epoch, both together, and the 2-sigma-high third epoch
    OUT["timescale_without_frame"] = {}
    for i in ([0], [1], [2], [0, 1]):
        d = joint.without(i)
        pr, flare = profile(d), fit(d, "fred").fun
        row = {k: pr.get(k) for k in ("chi2_min_15_120", "chi2_reference", "tE_at_reference_d", "tE_lower_2sigma_d", "tE_lower_3sigma_d")}
        row.update(chi2_fred=flare, delta_lens_tE_to_120=flare - pr["chi2_min_15_120"], delta_lens_tE_to_1e5=flare - pr["chi2_reference"])
        OUT["timescale_without_frame"]["+".join(f"{T_REF + t[j]:.3f}" for j in i)] = row
    OUT["early_frames"] = [dict(mjd=L2["mjd_mid"][j], nonzero_dq_5x5=int(L2["dq_nz_5x5"][j]), dq_or_5x5=int(L2["dq_or_5x5"][j]),
                               do_not_use_5x5=int(L2["dnu_5x5"][j]), comp_mad=L2["comp_mad"][j])
                           for j in np.where(L2["filter"] == "F146")[0][:4]]
    OUT["leave_one_out_min_delta"] = min(v["delta"] for v in OUT["leave_one_out"].values())
    _, fs, base = joint.parts("pspl", c)[0]
    OUT["residual_sigma_level2"] = {f"{T_REF + a:.3f}": float(r) for a, r in zip(t, (y - base - fs * pspl(c, t)) / e)}
    return joint, only, small, best, fits


# ---------------------------------------------------------------- 2. slopes inside each visit
def slopes(visits, only, best):
    """Slope / (flux difference between the two Program 1018 visits): free of both blending and flux scale.
    The prediction uses the Level-2 points alone, so the comparison is not circular."""
    def line(t, y):
        good = np.ones(len(t), bool)
        for _ in range(5):
            q = np.polyfit(t[good] - t.mean(), y[good], 1)
            r = y - np.polyval(q, t - t.mean())
            good = abs(r) < 4 * 1.4826 * np.median(abs(r[good]))
        f = linregress(t[good] - t.mean(), y[good])
        return dict(n=int(len(t)), n_used=int(good.sum()), t_mid_mjd=T_REF + t.mean(), flux=f.intercept, slope_per_d=f.slope,
                    slope_err=f.stderr, percent_per_d=100 * f.slope / f.intercept, percent_err=100 * f.stderr / f.intercept)
    res = {v: line(*visits[v]) for v in visits}
    q = table("j1_pid1006_f146_lc.csv")
    res["pid1006"] = {}
    for col in ("psf", "corr"):
        m = np.isfinite(q[col])
        res["pid1006"][col] = line(q["mjd"][m] - T_REF, q[col][m])
    res["pid1006"]["rows_total"] = len(q["mjd"])
    gap = res["wfi10_d0"]["flux"] - res["wfi10_d1"]["flux"]
    mid = {v: res[v]["t_mid_mjd"] - T_REF for v in visits}
    at2s = OUT["profile_tE"]["level2_only"]["at_tE_lower_2sigma"]
    models = {"pspl_best": ("pspl", best["level2_only"].x),
              "pspl_at_2sigma_tE": ("pspl", (at2s["t0_mjd"] - T_REF, LN(at2s["u0"]), LN(at2s["tE_d"]))),
              "fred": ("fred", OUT["models"]["level2_only"]["fred"]["shape"])}
    res["slope_over_flux_drop_per_d"] = {}
    for v in visits:
        row = dict(observed=res[v]["slope_per_d"] / gap, error=res[v]["slope_err"] / gap)
        for lab, (m, p) in models.items():
            s = lambda x: float(SHAPES[m](p, np.array([x]))[0])
            row[lab] = (s(mid[v] + 0.05) - s(mid[v] - 0.05)) / 0.1 / (s(mid["wfi10_d0"]) - s(mid["wfi10_d1"]))
        row["difference_in_slope_errors"] = {lab: (row[lab] - row["observed"]) / row["error"] for lab in models}
        res["slope_over_flux_drop_per_d"][v] = row
    res["slope_note"] = ("difference_in_slope_errors is in units of the measured slope standard errors alone; "
                         "it omits the uncertainty of the model predictions.")
    # Program 1006, in percent per day of the blended Level-2 flux
    a, b = (np.array(v) for v in (only.sets[0][0], only.sets[0][1]))
    i = np.where((a + T_REF > 61353) & (a + T_REF < 61355))[0]
    _, fs, base = only.parts("pspl", best["level2_only"].x)[0]
    s = pspl(best["level2_only"].x, a[i]) * fs + base
    res["pid1006"]["level2_pair_percent_per_d"] = 100 * (b[i[1]] - b[i[0]]) / (a[i[1]] - a[i[0]]) / b[i].mean()
    res["pid1006"]["pspl_percent_per_d"] = 100 * (s[1] - s[0]) / (a[i[1]] - a[i[0]]) / s.mean()
    OUT["slopes"] = res


# ---------------------------------------------------------------- 3. eight bands
def pick(L2, band, pid):
    i = np.where((L2["filter"] == band) & (L2["pid"] == pid))[0][0]
    return {k: L2[k][i] for k in L2}


def achromaticity(L2, sets):
    """Brightness ratio Program 1006 / 1008 in each band, each corrected to the same pair of times with the F146 model."""
    OUT["achromaticity"] = {}
    for ap, (d, p) in sets.items():
        _, fs, base = d.parts("pspl", p)[0]
        model = lambda mjd: float(base + fs * pspl(p, np.array([mjd - T_REF]))[0])
        want = mag(model(61353.95) / model(61337.34))
        rows = {}
        for b in BANDS:
            hi, lo = pick(L2, b, 1006), pick(L2, b, 1008)
            obs = mag(hi[f"{ap}_corr"] / lo[f"{ap}_corr"])
            shift = want - mag(model(hi["mjd_mid"]) / model(lo["mjd_mid"]))
            mad = max(hi["comp_mad"], lo["comp_mad"])
            rows[b] = dict(ratio=hi[f"{ap}_corr"] / lo[f"{ap}_corr"], dmag_observed=obs, dmag_aligned=obs + shift,
                           err=1.0857 * np.hypot(mad, FLOOR_L2))
        y, e = (np.array([rows[b][k] for b in BANDS]) for k in ("dmag_aligned", "err"))
        mean = np.average(y, weights=e**-2)
        c, c0 = (((y - v) / e)**2 for v in (mean, want))
        x = np.log10([LAM[b] for b in BANDS])
        W = np.column_stack([np.ones(8), x]) / e[:, None]
        cov = np.linalg.inv(W.T @ W)
        q = cov @ W.T @ (y / e)
        OUT["achromaticity"][ap] = dict(
            bands=rows, mean_dmag=mean, rms_mag=float(np.std(y, ddof=1)), chi2_constant=c.sum(), dof_constant=7,
            p_constant=float(chi2_dist.sf(c.sum(), 7)), pspl_dmag=want, chi2_vs_pspl=c0.sum(), dof_vs_pspl=8,
            p_vs_pspl=float(chi2_dist.sf(c0.sum(), 8)), trend_mag_per_dex=q[1], trend_err=np.sqrt(cov[1, 1]))
    # F158 has a third usable date. Ratio of flux changes: free of any constant blend.
    d, p = sets["ap40"]
    a, b, c = (L2["ap40_corr"][(L2["filter"] == "F158") & (abs(L2["mjd_mid"] - m) < 0.5)][0] for m in (61325.96, 61337.36, 61353.83))
    mad = L2["comp_mad"][(L2["filter"] == "F158") & (abs(L2["mjd_mid"] - 61325.96) < 0.5)][0]
    s = pspl(p, np.array([61325.964, 61337.356, 61353.828]) - T_REF)
    OUT["f158_third_date"] = dict(change_ratio=(b - a) / (c - b), error=np.hypot(a * np.hypot(mad, FLOOR_L2), b * FLOOR_L2) / (c - b),
                                  pspl_f146=float((s[1] - s[0]) / (s[2] - s[1])))


# ---------------------------------------------------------------- 4. source colour from the flux change
def ccm(lam, rv=3.1):
    """A(lambda)/A(V), Cardelli, Clayton & Mathis (1989)."""
    x = 1 / lam
    if x < 1.1:
        return 0.574 * x**1.61 - 0.527 * x**1.61 / rv
    y = x - 1.82
    a = np.polyval([0.32999, -0.77530, 0.01979, 0.72085, -0.02427, -0.50447, 0.17699, 1.0], y)
    b = np.polyval([-2.09002, 5.30260, -0.62251, -5.38434, 1.07233, 2.28305, 1.41338, 0.0], y)
    return a + b / rv


def sed(L2, joint, best):
    """ap*_corr is on the count scale of a reference frame, so it must be multiplied by that frame's calibration:
        F(1006) = ap40_raw(1006) * k(1006),   F(1008) = ap40_corr(1008) * comp_scale(1006) * k(1006),
    with k = conv_mjysr * pixel_area_sr * 1e15 (nJy per DN/s). Program 1006 is the anchor (it reproduces the Level-4 magnitude).
    Two other conventions are kept as systematic checks."""
    _, fs, base = joint.parts("pspl", best["joint"].x)[0]
    S = lambda mjd: float(pspl(best["joint"].x, np.array([mjd - T_REF]))[0])
    k = lambda r: r["conv_mjysr"] * r["pixel_area_sr"] * 1e15
    a = pick(L2, "F146", 1006)
    h = table("j1_pid1006_f146_lc.csv")
    first = np.isfinite(h["corr"]) & (h["mjd"] < 61354)          # the first Program 1006 visit, same night as the Level-2 frame
    OUT["zero_point_check"] = dict(f146_ab_raw=ab(a["ap40_raw"] * k(a)), f146_ab_from_corr=ab(a["ap40_corr"] * k(a)),
                                   level4_catalogue_ab=ab(np.median(h["corr"][first])), level4_n=int(first.sum()),
                                   level4_selection="median of the finite corr values (nJy) in j1_pid1006_f146_lc.csv before MJD 61354, as AB magnitude")
    OUT["source_sed"] = dict(method="Program 1006 minus Program 1008, 4-pixel aperture, scaled to MJD 61353.95", bands={}, fits={})
    conventions = {"anchor_1006": {}, "anchor_1008": {}, "corr_times_own_frame": {}}
    err = {}
    for b in BANDS:
        hi, lo = pick(L2, b, 1006), pick(L2, b, 1008)
        align = (S(61353.95) - S(61337.34)) / (S(hi["mjd_mid"]) - S(lo["mjd_mid"]))
        H, L = hi["ap40_corr"], lo["ap40_corr"]
        conventions["anchor_1006"][b] = (H - L) * hi["comp_scale"] * k(hi) * align
        conventions["anchor_1008"][b] = (H - L) * lo["comp_scale"] * k(lo) * align
        conventions["corr_times_own_frame"][b] = (H * k(hi) - L * k(lo)) * align
        mad = max(hi["comp_mad"], lo["comp_mad"])
        err[b] = np.hypot(H * np.hypot(mad, FLOOR_L2), L * FLOOR_L2) / (H - L)
        OUT["source_sed"]["bands"][b] = dict(lam_um=LAM[b], align=align, delta_njy=conventions["anchor_1006"][b], frac_err=err[b],
                                             ab_mag=ab(conventions["anchor_1006"][b]), ab_err=1.0857 * err[b])
    use = [b for b in BANDS if b != "F146"]
    lam = np.array([LAM[b] for b in use])
    for conv, v in conventions.items():
        y = np.array([ab(v[b]) for b in use])
        e = np.array([1.0857 * np.hypot(err[b], 0.03) for b in use])       # 3% for band-to-band calibration
        for ebv in (0.08, 0.13, 0.18):
            ext = 3.1 * ebv * np.array([ccm(x) for x in lam])

            def chi(T):
                x = 14387.77 / (lam * T)
                m = mag(lam**-3 / np.expm1(x)) + ext
                off = np.average(y - m, weights=e**-2)
                return (((y - m - off) / e)**2).sum()
            grid = np.exp(np.linspace(LN(2500), LN(30000), 400))
            c = np.array([chi(T) for T in grid])
            T = grid[c.argmin()]
            r = minimize(lambda q: chi(np.exp(q[0])), [LN(T)], method="Nelder-Mead", options=dict(xatol=1e-8, fatol=1e-10))
            assert r.success
            T = float(np.exp(r.x[0]))
            lo1 = brentq(lambda q: chi(q) - r.fun - 1, 2000, T)
            hi1 = brentq(lambda q: chi(q) - r.fun - 1, T, 60000)
            OUT["source_sed"]["fits"].setdefault(conv, {})[f"EBV_{ebv:.2f}"] = dict(T_K=T, minus_K=T - lo1, plus_K=hi1 - T, chi2=r.fun, dof=5)
    # unmagnified source brightness depends on the blending; range allowed at 2 sigma
    kk = a["comp_scale"] * k(a)
    at2s = OUT["profile_tE"]["joint"]["at_tE_lower_2sigma"]
    OUT["source_f146_ab"] = dict(at_2sigma_tE=ab(at2s["F_source"] * kk), at_tE_120=ab(fs * kk), base_at_2sigma_tE=ab(at2s["F_base"] * kk),
                                 base_at_tE_120=ab(base * kk))


# ---------------------------------------------------------------- 5. position shift
def centroid_shift(L2, small, best):
    """A blended source pulls the light centre along a straight line in 1 - F_base/F. Position zero point of each
    frame: median of 15 comparison stars. x is west, y is north. Flux: 2.2-pixel aperture, close to the 2.5-pixel centroid window."""
    m = np.where(L2["filter"] == "F146")[0]
    st = table("comparison_stars_f146.csv")
    D = np.array([[[st[c][(st["obs_id"] == L2["obs_id"][i]) & (st["star"] == j)][0] for c in ("dx_px", "dy_px")]
                   for j in range(1, 16)] for i in m]) * PIX_MAS
    D = D - np.median(D, 0)
    frame = np.median(D, 1)
    raw = np.column_stack([L2["dx_px"][m], L2["dy_px"][m]]) * PIX_MAS
    clean = L2["comp_mad"][m] < 0.08
    flux = L2["ap22_corr"][m]
    pr = OUT["profile_tE"]["joint_small_aperture"]
    fb = dict(tE_120=small.parts("pspl", best["joint_small_aperture"].x)[0][2], tE_2sigma=pr["at_tE_lower_2sigma"]["F_base"],
              tE_1e5=pr["grid"][-1]["F_base"])
    res = dict(n_clean=int(clean.sum()), n_all=len(m), F_base=fb, excluded_mjd=L2["mjd_mid"][m][~clean], excluded_comp_mad=L2["comp_mad"][m][~clean])
    for lab, pos in (("registered", raw - frame), ("unregistered", raw)):
        for sel, mask in (("clean", clean), ("all", clean | True)):
            x = 1 - fb["tE_120"] / flux[mask]
            row = {}
            for a, name in enumerate(("west", "north")):
                f = linregress(x, pos[mask, a])
                row[name] = dict(slope_mas=f.slope, err_mas=f.stderr, r=f.rvalue, t=f.slope / f.stderr, p=f.pvalue)
            w, n = row["west"]["slope_mas"], row["north"]["slope_mas"]
            row["offset_mas"] = np.hypot(w, n)
            row["offset_err_mas"] = np.hypot(w * row["west"]["err_mas"], n * row["north"]["err_mas"]) / np.hypot(w, n)
            row["pa_deg_east_of_north"] = np.degrees(np.arctan2(-w, n)) % 360
            for lab2 in ("tE_2sigma", "tE_1e5"):
                row[f"offset_mas_if_{lab2}"] = row["offset_mas"] * fb["tE_120"] / fb[lab2]
            row["fitted_displacement_over_observed_fluxes_mas"] = row["offset_mas"] * np.ptp(x)      # same for every tE
            res[f"{lab}_{sel}"] = row
    x = 1 - fb["tE_120"] / flux[clean]
    ctl = np.array([[linregress(x, (D[clean, j] - frame[clean])[:, a]).slope for a in (0, 1)] for j in range(15)])
    size = np.hypot(*ctl.T)
    res["offset_meaning"] = "inferred source-to-baseline photocentre offset: the regression slope, extrapolated to infinite brightening"
    res["comparison_star_control"] = dict(what="the same regression on each comparison star", n=15, median_offset_mas=float(np.median(size)), max_offset_mas=size.max())
    OUT["centroid"] = res


# ---------------------------------------------------------------- output
def clean(v):
    if isinstance(v, dict):
        return {str(k): clean(x) for k, x in v.items()}
    if isinstance(v, (list, tuple, np.ndarray)):
        return [clean(x) for x in v]
    if isinstance(v, (bool, np.bool_)):
        return bool(v)
    if isinstance(v, (float, np.floating)):
        return round(float(v), 5) if abs(v) >= 1e4 else float(f"{v:.7g}")
    if isinstance(v, np.integer):
        return int(v)
    return str(v) if isinstance(v, np.str_) else v


TOLERANCES = {
    "counts and text": "exact",
    "MJD and BJD": "0.005 d",
    "chi2, BIC and their differences": "0.01",
    "p-values": "2% of the value or 1e-6",
    "other fitted or derived numbers": "0.5% of the value or 0.002",
    "chart_data.csv": "every number finite; mjd, images and error 0.0001; catalogue, lens and flare 0.001 microjansky"}
CHART_TOL = dict(mjd=1e-4, images=1e-4, error=1e-4, catalogue=1e-3, lens=1e-3, flare=1e-3)


def tolerance(path, stored):
    key = path.rsplit("/", 1)[-1]
    if "mjd" in path or key == "bjd_tdb":
        return 0.005
    if "chi2" in path or "bic" in key or "leave_one_out" in path:
        return 0.01
    if key.startswith("p_") or key == "p":
        return max(1e-6, 0.02 * abs(stored))
    return max(0.002, 0.005 * abs(stored))


def chart_cell(new, old, tol):
    """True if the two cells agree: both empty, or both finite and equal within tol (plus float rounding)."""
    if new == "" or old == "":
        return new == old
    try:
        a, b = float(new), float(old)
    except ValueError:
        return False
    return bool(np.isfinite(a) and np.isfinite(b) and abs(a - b) <= tol + 1e-9)


def compare(a, b, path=""):
    """Returns (number of leaves compared, list of differences)."""
    if isinstance(a, dict) and isinstance(b, dict):
        n, bad = 0, [f"{path}/{k} missing" for k in set(a) ^ set(b)]
        for k in set(a) & set(b):
            i, j = compare(a[k], b[k], f"{path}/{k}")
            n, bad = n + i, bad + j
        return n, bad
    if isinstance(a, list) and isinstance(b, list) and len(a) == len(b):
        parts = [compare(x, y, path) for x, y in zip(a, b)]
        return sum(p[0] for p in parts), [m for p in parts for m in p[1]]
    num = all(isinstance(v, (int, float)) and not isinstance(v, bool) for v in (a, b))
    if num and (isinstance(a, float) or isinstance(b, float)):
        if not (np.isfinite(a) and np.isfinite(b)):
            return 1, [f"{path}: nonfinite value (computed {a}, stored {b})"]
        return 1, [] if abs(a - b) <= tolerance(path, b) else [f"{path}: computed {a}, stored {b}"]
    return 1, [] if a == b else [f"{path}: computed {a}, stored {b}"]


def chart(L2, joint, fits, bins):
    """Microjansky within 4 pixels (0.44 arcsec), Program 1006 calibration. Level-4 bins moved to that scale by the fit."""
    a = pick(L2, "F146", 1006)
    k = a["comp_scale"] * a["conv_mjysr"] * a["pixel_area_sr"] * 1e12
    (_, fs, base), (_, fs4, base4) = joint.parts("pspl", fits["pspl"])
    (_, gs, gbase), _ = joint.parts("fred", fits["fred"])
    t, y, e = joint.sets[0]
    rows = [dict(mjd=T_REF + a, images=b * k, error=c * k) for a, b, c in zip(t, y, e)]
    rows += [dict(mjd=T_REF + a, catalogue=(base + (b - base4) * fs / fs4) * k) for a, b in zip(bins[0], bins[1])]
    g = np.unique(np.concatenate([np.arange(-56, 28.01, 1.0), np.arange(-8, 8.01, 0.25)]))
    rows += [dict(mjd=T_REF + a, lens=p * k, flare=q * k) for a, p, q in
             zip(g, base + fs * pspl(fits["pspl"], g), gbase + gs * fred(fits["fred"], g))]
    cols = ("mjd", "images", "error", "catalogue", "lens", "flare")
    return [{c: (f"{r[c]:.4f}" if c in r else "") for c in cols} for r in rows]


def main():
    L2, visits, bins = load()
    check_inputs(L2)
    joint, only, small, best, fits = light_curve(L2, bins)
    slopes(visits, only, best)
    achromaticity(L2, {"ap22": (small, best["joint_small_aperture"].x), "ap40": (joint, best["joint"].x)})
    sed(L2, joint, best)
    centroid_shift(L2, small, best)
    result = json.loads(json.dumps(clean(OUT)))
    rows = chart(L2, joint, fits, bins)
    if "--verify" not in sys.argv:
        with open(HERE / "measurements.json", "w", encoding="utf-8", newline="\n") as f:
            f.write(json.dumps(result, indent=1) + "\n")
        with open(HERE / "chart_data.csv", "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, rows[0], lineterminator="\n")
            w.writeheader()
            w.writerows(rows)
        print(json.dumps({k: v for k, v in result.items() if k != "profile_tE"}, indent=1))
        print("wrote measurements.json and chart_data.csv")
        return 0
    n, bad = compare(result, json.loads((HERE / "measurements.json").read_text(encoding="utf-8")))
    with open(HERE / "chart_data.csv", newline="", encoding="utf-8") as f:
        old = list(csv.DictReader(f))
    if len(old) != len(rows) or list(old[0]) != list(rows[0]):
        bad.append("chart_data.csv: rows or columns differ")
    else:
        bad += [f"chart_data.csv row {i + 1} {c}" for i, (a, b) in enumerate(zip(rows, old)) for c in a
                if not chart_cell(a[c], b[c], CHART_TOL[c])]
    for what, tol in TOLERANCES.items():
        print(f"tolerance, {what}: {tol}")
    print("MISMATCH\n" + "\n".join(bad) if bad else f"VERIFIED: {n} values in measurements.json and {len(rows)} chart rows agree")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
