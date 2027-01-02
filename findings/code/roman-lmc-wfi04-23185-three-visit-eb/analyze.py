#!/usr/bin/env python3
"""Roman J052248.99-692033.1 (WFI04-23185): three eclipses and the period they allow.

Recomputes every quoted number from the attached CSV files and compares the result with
measurements.json. Exit code 0 means that all values agree.

    python3 -I findings/code/roman-lmc-wfi04-23185-three-visit-eb/analyze.py
    (add --write to regenerate measurements.json and chart_data.csv)

Needs Python 3.9+, numpy and scipy.
"""
import csv
import json
import re
import sys
import warnings
from pathlib import Path

import numpy as np
from scipy.ndimage import map_coordinates
from scipy.optimize import brentq, least_squares, minimize, minimize_scalar

HERE = Path(__file__).resolve().parent
VISITS = ("PID 1006", "PID 1018 visit 1", "PID 1018 visit 2")
T_EPOCH = 2461350.0  # taken off every time before any fit, and put back only when a time is reported
OUT = {}


def table(*names):
    rows = []
    for name in names:
        with open(HERE / name, newline="", encoding="utf-8") as f:
            rows += list(csv.DictReader(f))
    cols = {}
    for k in rows[0]:
        v = [r[k] for r in rows]
        try:
            cols[k] = np.array([float(x) if x != "" else np.nan for x in v])
        except ValueError:
            cols[k] = np.array(v)
    return cols


def pick(d, mask):
    return {k: v[mask] for k, v in d.items()}


def eclipse(t, t0, depth, half, power):
    u = np.minimum(np.abs(t - t0) / half, 1)
    return 1 - depth * (1 - u**power)


def best_converged(residual, starts, x_scale, bounds):
    """Least squares to tight tolerances from every start. The best answer must be a converged one."""
    runs = [least_squares(residual, p, x_scale=x_scale, bounds=bounds, ftol=1e-12, xtol=1e-12, gtol=1e-12, max_nfev=300) for p in starts]
    r = min(runs, key=lambda v: (v.cost, not v.success))
    assert r.success and r.status > 0, r.message
    return r


def fit_shape(t, y, p0):
    """Free mid-time, depth, half-duration (d) and shape power. Times are relative to T_EPOCH.

    The model has a corner at first and last contact, which makes small false minima. Twelve starts are tried and the best is kept.
    """
    box = ([p0[0] - .3, .05, .05, .4], [p0[0] + .3, .9, .3, 5])
    starts = [[p0[0] + dt, p0[1], p0[2] + dh, p0[3] + dp] for dt in (-.01, 0, .01) for dh in (-.008, .004) for dp in (-.15, .15)]
    return best_converged(lambda p: eclipse(t, *p) - y, starts, [.01, .01, .01, .1], box)


def fit_time(t, y, t0, shape, free_depth=False):
    """Mid-eclipse time, and the depth if asked, with the rest of the shape held fixed.

    For any trial time the best depth follows exactly from linear least squares, so only the time is searched:
    a grid over +-0.1 d, then a polish around the best point.
    """
    def profile(x):
        g = 1 - eclipse(t[:, None], np.atleast_1d(x), 1.0, *shape[1:])
        depth = (g * (1 - y[:, None])).sum(0) / np.maximum((g * g).sum(0), 1e-12) if free_depth else np.full(np.size(x), shape[0])
        return ((1 - depth * g - y[:, None])**2).sum(0), depth
    grid = t0 + np.arange(-.1, .1, .0005)
    x = grid[np.argmin(profile(grid)[0])]
    assert grid[0] < x < grid[-1], "mid-eclipse time ran into the edge of the search window"
    r = minimize_scalar(lambda v: profile(v)[0][0], bounds=(x - .0006, x + .0006), method="bounded", options=dict(xatol=1e-8))
    assert r.success, r.message
    return (r.x, profile(r.x)[1][0]) if free_depth else r.x


def scan_spacings(visits, T3, shape, rms, T31):
    """Chi-square of evenly spaced eclipses against all the data, dips and flat parts alike. Every local minimum is refined."""
    def misfit(s):
        tot = 0
        for (t, y), r in zip(visits, rms):
            ph = (t - T3 + s / 2) % s - s / 2
            tot += (((y - eclipse(ph, 0, *shape)) / r)**2).sum()
        return tot
    trial = T31 / np.arange(1, 40, .004)
    val = np.array([misfit(s) for s in trial])
    fits = []
    for k in range(1, len(val) - 1):
        if val[k] <= val[k - 1] and val[k] <= val[k + 1]:
            r = minimize_scalar(misfit, bounds=(trial[k + 1], trial[k - 1]), method="bounded", options=dict(xatol=1e-9))
            assert r.success, r.message
            fits.append(min((float(r.fun), float(r.x)), (float(val[k]), float(trial[k]))))
    fits.sort()
    return misfit, trial, fits


def analyse_eclipses():
    everything = table("lightcurves_p1006_p1008_p1018.csv")
    d = pick(everything, everything["used_in_fit"] == 1)
    tgt = {v: pick(d, (d["visit"] == v) & (d["star"] == "target")) for v in VISITS}
    ctl = {v: pick(d, (d["visit"] == v) & (d["star"] == "control")) for v in VISITS}
    (t1, y1), (t2, y2), (t3, y3) = [(tgt[v]["bjd_tdb"] - T_EPOCH, tgt[v]["rel_flux"]) for v in VISITS]
    OUT["n_points"] = {v: len(tgt[v]["bjd_tdb"]) for v in VISITS}
    OUT["n_points"]["PID 1008"] = int((everything["visit"] == "PID 1008").sum())
    OUT["left_out_target_rows"] = [dict(visit=v, filter=b, bjd_tdb=t, rel_flux=None if np.isnan(y) else y, reason=r) for v, b, t, y, r, u, s in
                                   zip(*(everything[k] for k in ("visit", "filter", "bjd_tdb", "rel_flux", "rejection_reason", "used_in_fit", "star")))
                                   if not u and s == "target"]

    # 1. Shape from visit 2 (the only eclipse seen through minimum), then times with that shape.
    best = fit_shape(t3, y3, [25.245, .3, .14, 1.4])
    T3, *shape = best.x
    for other in ([25.23, .25, .12, 1.0], [25.26, .35, .16, 2.0]):  # distant first guesses must lead to the same minimum
        assert abs(fit_shape(t3, y3, other).x - best.x).max() < 1e-5
    check = minimize(lambda p: ((eclipse(t3, *p) - y3)**2).sum(), best.x, method="Nelder-Mead", options=dict(xatol=1e-9, fatol=1e-14, maxiter=9000, maxfev=9000))
    assert check.success and abs(check.x - best.x).max() < 1e-5  # a second method agrees
    T2, T1 = fit_time(t2, y2, 12.51, shape), fit_time(t1, y1, 4.88, shape)
    free = fit_time(t1, y1, T1, shape, free_depth=True)
    rng = np.random.default_rng(20270101)
    boot = []
    for _ in range(300):
        i, j, k = (rng.integers(0, len(t), len(t)) for t in (t1, t2, t3))
        b = fit_shape(t3[k], y3[k], best.x).x
        boot.append([fit_time(t1[i], y1[i], T1, b[1:]), fit_time(t2[j], y2[j], T2, b[1:]), b[0], b[1], 48 * b[2], b[3],
                     fit_time(t1[i], y1[i], T1, b[1:], free_depth=True)[1]])
    boot = np.array(boot)
    err = boot.std(0)
    bands = np.unique(tgt["PID 1006"]["filter"])
    drop = [fit_time(t1[tgt["PID 1006"]["filter"] != b], y1[tgt["PID 1006"]["filter"] != b], T1, shape) for b in bands]
    rms = [np.std(y - eclipse(t, T, *shape)) for t, y, T in ((t1, y1, T1), (t2, y2, T2), (t3, y3, T3))]
    OUT["eclipses"] = dict(T1=T1 + T_EPOCH, T1_err=err[0], T2=T2 + T_EPOCH, T2_err=err[1], T3=T3 + T_EPOCH, T3_err=err[2], depth_pct=100 * shape[0],
                           depth_pct_err=100 * err[3], duration_h=48 * shape[1], duration_h_err=err[4], shape_power=shape[2],
                           T1_drop_one_band_min=min(drop) + T_EPOCH, T1_drop_one_band_max=max(drop) + T_EPOCH, T1_free_depth=free[0] + T_EPOCH,
                           free_depth_pct=100 * free[1], free_depth_pct_err=100 * err[6], rms_pct=[100 * r for r in rms],
                           T2_last_point_before_mid_h=24 * (T2 - t2.max()),
                           visit1_deepest_binned_pct=100 * (1 - np.median(y2[-9:])))
    inside = abs(t1 - T1) < shape[1]
    OUT["eclipses"].update(n_bootstrap=len(boot), T1_in_eclipse_exposures=int(inside.sum()),
                           T1_in_eclipse_by_filter={b: int((inside & (tgt["PID 1006"]["filter"] == b)).sum()) for b in bands},
                           visit1_last_point_bjd=t2.max() + T_EPOCH, visit2_last_point_after_mid_h=24 * (t3.max() - T3), visit2_last_contact_after_mid_h=24 * shape[1])

    # 2. Controls in the same exposures: the middle of the eclipse, and the whole of it.
    c1 = ctl["PID 1006"]
    for label, width in (("core_2.2h", 2.2 / 24), ("full_eclipse", shape[1])):
        _, i, j = np.intersect1d(t1[abs(t1 - T1) < width], c1["bjd_tdb"] - T_EPOCH, return_indices=True)
        f, y = c1["rel_flux"][j], y1[abs(t1 - T1) < width][i]
        OUT.setdefault("controls", {})[label] = dict(half_window_h=24 * width, n=len(j), control_min=f.min(), control_max=f.max(), control_median=np.median(f),
                                                     target_min=y.min(), target_max=y.max(), target_median=np.median(y))
    start = t3 < t3[0] + 14 / 24
    c3 = ctl["PID 1018 visit 2"]
    _, i, j = np.intersect1d(t3[start], c3["bjd_tdb"] - T_EPOCH, return_indices=True)
    OUT["controls"].update(pre_eclipse_corr_with_control=np.corrcoef(y3[start][i], c3["rel_flux"][j])[0, 1], corr_n=len(i))

    # 3. Which spacings between consecutive eclipses fit all the data?
    T31 = T3 - T1

    def summary(visits, rms, T31):
        misfit, trial, fits = scan_spacings(visits, T3, shape, rms, T31)
        low = fits[0][0]
        good = [(c, s) for c, s in fits if c - low < 25]
        other = [(c, s) for c, s in fits if c - low >= 25 and all(abs(s / g - 1) > .005 for _, g in good)]
        return misfit, low, dict(searched_d=[trial.min(), trial.max()], n_minima_refined=len(fits),
                                 accepted=[dict(spacing_d=s, dchi2=max(c - low, 0.)) for c, s in sorted(good, key=lambda v: v[1])],
                                 next_best=[dict(spacing_d=s, dchi2=c - low) for c, s in other[:5]])
    visits = [(t1, y1), (t2, y2), (t3, y3)]
    misfit, low, OUT["spacing_scan"] = summary(visits, rms, T31)
    OUT["rejected_spacings_dchi2"] = {lab: misfit(s) - low for lab, s in
                                      (("1.5 d", 1.5), ("0.75 d", .75), ("T31/24 = 0.849 d", T31 / 24), ("T31/32 = 0.637 d", T31 / 32))}
    P = T31 / 8
    eP = np.hypot(err[0], err[2]) / 8
    OUT["period"] = dict(P_same_d=P, P_same_err=eP, P_twin_d=2 * P, P_twin_err=2 * eP, cycles_T1_T2=(T2 - T1) / P,
                         cycles_T2_T3=(T3 - T2) / P, T2_residual_min=1440 * ((T3 - T2) - 5 * P),
                         T2_residual_err_min=1440 * np.std((boot[:, 2] - boot[:, 1]) - 5 * (boot[:, 2] - boot[:, 0]) / 8))

    # 3b. Put the rejected F087 exposure back and repeat.
    extra = (everything["visit"] == "PID 1006") & (everything["star"] == "target") & np.isfinite(everything["rel_flux"])
    ta, ya = everything["bjd_tdb"][extra] - T_EPOCH, everything["rel_flux"][extra]
    Ta = fit_time(ta, ya, T1, shape)
    fa = fit_time(ta, ya, T1, shape, free_depth=True)
    ra = np.std(ya - eclipse(ta, Ta, *shape))
    OUT["f087_exposure_restored_test"] = dict(n_points=len(ta), T1=Ta + T_EPOCH, shift_of_T1_s=86400 * (Ta - T1), P_same_d=(T3 - Ta) / 8, free_depth_pct=100 * fa[1],
                                              rms_pct_p1006=100 * ra, scan_with_larger_rms=summary([(ta, ya)] + visits[1:], [ra] + rms[1:], T3 - Ta)[2],
                                              scan_with_original_rms=summary([(ta, ya)] + visits[1:], rms, T3 - Ta)[2])

    # 4. Ellipsoidal modulation before the last eclipse, and what each period would require.
    t, y = t3[start] - T3, y3[start] - 1
    ell = {}
    for lab, p in (("P/2", P / 2), ("P", P), ("2P", 2 * P)):
        for trend in (False, True):
            X = np.column_stack([np.ones_like(t), -np.cos(4 * np.pi * t / p), np.sin(4 * np.pi * t / p)] + ([t] if trend else []))
            k, *_ = np.linalg.lstsq(X, y, rcond=None)
            e = np.sqrt(np.linalg.inv(X.T @ X)[1, 1] * ((y - X @ k)**2).sum() / (len(y) - X.shape[1]))
            ell[f"{lab}{' with trend' if trend else ''}"] = dict(period_d=p, semi_amplitude_pct=100 * k[1], err_pct=100 * e, upper95_pct=100 * (max(k[1], 0) + 1.645 * e))
    OUT["ellipsoidal"] = ell
    OUT["baseline_rms_pct"] = 100 * y.std()

    rows = []
    cols = ("pid1006", "visit1", "visit2")
    for n, (t, y, T) in enumerate(((t1, y1, T1), (t2, y2, T2), (t3, y3, T3))):
        h = 24 * (t - T)
        for a, b in zip(h[abs(h) <= 8], y[abs(h) <= 8]):
            rows.append({"hours_from_mid_eclipse": f"{a:.6f}", **{c: (f"{b:.6f}" if c == cols[n] else "") for c in cols}, "model_rel_flux": ""})
    for a in np.linspace(-8, 8, 321):
        rows.append({"hours_from_mid_eclipse": f"{a:.6f}", **{c: "" for c in cols}, "model_rel_flux": f"{eclipse(a / 24, 0, *shape):.6f}"})
    return rows, P, shape


def analyse_sed(P, shape, distance_pc=49590.0):
    s = table("multiband_sed_p1006.csv")
    nu = 2.99792458e10 / (s["lam_um"] * 1e-4)
    mag = 31.4 - 2.5 * np.log10(s["median_flux_njy"])
    OUT["sed_ab_mag"] = dict(zip(s["filter"].tolist(), mag))
    OUT["sed_n_exposures"] = dict(zip(s["filter"].tolist(), s["n_exposures"].astype(int).tolist()))
    OUT["sed_fits"] = {}
    for av in (.35, .55):
        def model(p):
            B = 2 * 6.62607e-27 * nu**3 / 2.99792458e10**2 / np.expm1(6.62607e-27 * nu / (1.380649e-16 * p[0]))
            return 31.4 - 2.5 * np.log10(np.pi * (p[1] * 6.957e10 / (distance_pc * 3.0857e18))**2 * B * 1e32) + av * s["a_over_av"]
        nm = lambda f, x0: minimize(f, x0, method="Nelder-Mead", options=dict(xatol=1e-8, fatol=1e-12, maxiter=6000, maxfev=12000))
        r = nm(lambda p: ((mag - model(p))**2).sum() if 3000 < p[0] < 20000 and .1 < p[1] < 20 else 1e9,
               [6500., 2.7])
        assert r.success, r.message
        OUT["sed_fits"][f"AV_{av:.2f}"] = dict(T_eff_K=r.x[0], R_total_sun=r.x[1], R_twin_sun=r.x[1] / 2**.5, rms_mag=np.sqrt(r.fun / len(nu)))
    R = np.mean([f["R_twin_sun"] for f in OUT["sed_fits"].values()])

    # Two identical uniform discs: the centre distance (in units of R) that hides twice the observed depth of one disc.
    lens = lambda q: (2 * np.arccos(q / 2) - q / 2 * np.sqrt(4 - q * q)) / np.pi
    q0 = brentq(lambda q: lens(q) - 2 * shape[0], 1e-6, 2)
    dur = {}
    for mass in (2.4, 2.8, 3.2):
        for lab, p in (("P/2", P / 2), ("P", P), ("2P", 2 * P)):
            a = (mass * (p / 365.25)**2)**(1 / 3) * 215.03
            sin_half = np.sqrt((2 * R / a)**2 - (q0 * R / a)**2) / np.sqrt(1 - (q0 * R / a)**2)
            dur[f"{lab}, M={mass}"] = dict(a_sun=a, central_h=24 * p / np.pi * np.arcsin(2 * R / a), equal_twins_h=24 * p / np.pi * np.arcsin(sin_half),
                                          ellipsoidal_pct=100 * 1.1 * (R / a)**3)
    OUT["kepler"] = dict(R_twin_used=R, twin_overlap_separation=q0, cases=dur)


# ---------------------------------------------------------------- Level-2 pixels
def register(px, fr, tag, masked=False, half=22, step=.11):
    """Bilinear resampling to north up, east left, 0.11 arcsec per pixel, sky annulus removed.

    Flagged pixels (DQ = 4, a cosmic-ray jump found in the ramp) are counted and kept. With masked=True they get
    zero weight, and output pixels that depend mostly on them become NaN.
    """
    p, i = pick(px, px["frame"] == tag), int(np.flatnonzero(fr["frame"] == tag)[0])
    x0, y0 = int(p["x"].min()), int(p["y"].min())
    shape = (int(p["y"].max()) - y0 + 1, int(p["x"].max()) - x0 + 1)
    r, c = np.mgrid[:2 * half + 1, :2 * half + 1]
    north, east = (half - r) * step, (half - c) * step
    yi = fr["y_target"][i] - y0 + north * fr["dy_n"][i] + east * fr["dy_e"][i]
    xi = fr["x_target"][i] - x0 + north * fr["dx_n"][i] + east * fr["dx_e"][i]
    q = p["dq"].reshape(shape).astype(int)
    good = (q == 0).astype(float) if masked else np.ones(shape)
    weight = map_coordinates(good, [yi, xi], order=1, mode="nearest")
    im, er = (np.where(weight >= .5, map_coordinates(p[k].reshape(shape) * good, [yi, xi], order=1, mode="nearest")
                       / np.maximum(weight, .5), np.nan) for k in ("flux", "err"))
    rad = np.hypot(r - half, c - half)
    yy, xx = np.mgrid[:shape[0], :shape[1]]
    near = np.hypot(yy - fr["y_target"][i] + y0, xx - fr["x_target"][i] + x0) <= 2.5
    return im - np.nanmedian(im[(rad >= 12) & (rad <= 20)]), er, q[near & (q != 0)].tolist()


def difference(px, fr, high, low, masked=False, half=22, step_mas=110.0):
    """Centroid of the changing light against the star. centroid_noise_mas is an approximate formal scatter: it treats the
    resampled pixels as independent and leaves out registration errors, so it is not a full astrometric uncertainty."""
    H, L = [register(px, fr, t, masked) for t in high], [register(px, fr, t, masked) for t in low]
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", RuntimeWarning)  # pixels masked in every frame stay NaN
        hi, lo = np.nanmean([h[0] for h in H], 0), np.nanmean([v[0] for v in L], 0)
        er = np.sqrt(sum(np.nanmean([f[1]**2 for f in F], 0) / np.maximum(np.isfinite([f[1] for f in F]).sum(0), 1) for F in (H, L)))
    r, c = np.mgrid[:2 * half + 1, :2 * half + 1] - half
    rad = np.hypot(r, c)
    df = hi - lo
    valid = np.isfinite(df)
    disc = rad <= 2.5
    core, ring = disc & valid, (rad >= 8) & (rad <= 18) & valid
    mad = 1.4826 * np.median(abs(df[ring] - np.median(df[ring])))

    def centroid(im):
        w = np.where(core & (im > 0), im, 0)
        return np.array([(w * c).sum(), (w * r).sum()]) / w.sum()
    off = centroid(df) - centroid(hi)
    rng = np.random.default_rng(7)
    noise = np.where(valid, er, 0)
    sim = [np.hypot(*(centroid(df + rng.normal(0, 1, er.shape) * noise) - centroid(df))) for _ in range(300)]
    return dict(dq_masked=masked, core_pixels_used=int(core.sum()), core_pixels_total=int(disc.sum()),
                flagged_core_pixels_high=sum(len(h[2]) for h in H), flagged_core_pixels_low=sum(len(v[2]) for v in L),
                flagged_core_dq_values=sorted({q for f in H + L for q in f[2]}),
                flux_high=hi[core].sum(), flux_low=lo[core].sum(), fade_pct=100 * (1 - lo[core].sum() / hi[core].sum()),
                field_flux_ratio_low_over_high=lo[ring].sum() / hi[ring].sum(),
                fade_pct_scaled_to_field=100 * (1 - lo[core].sum() / hi[core].sum() * hi[ring].sum() / lo[ring].sum()),
                snr_formal=df[core].sum() / np.sqrt((er[core]**2).sum()),
                snr_empirical=df[core].sum() / (mad * np.sqrt(core.sum())), centroid_offset_px=np.hypot(*off),
                centroid_offset_mas=step_mas * np.hypot(*off), centroid_noise_mas=step_mas * np.sqrt(np.mean(np.square(sim))))


def analyse_pixels():
    fr = table("l2_frames.csv")
    OUT["level2_p1018"] = difference(table("l2_pixels_p1018.csv"), fr, ["d1_ref_0", "d1_ref_1"], ["d1_ecl_0"])
    px, pair = table("l2_pixels_p1006.csv"), (["1006_ref_0", "1006_ref_1"], ["1006_ecl_0", "1006_ecl_1"])
    OUT["level2_p1006"] = difference(px, fr, *pair)
    OUT["level2_p1006_masked"] = difference(px, fr, *pair, masked=True)


def clean(v):
    if isinstance(v, dict):
        return {str(k): clean(x) for k, x in v.items()}
    if isinstance(v, (list, tuple)):
        return [clean(x) for x in v]
    if isinstance(v, (bool, np.bool_)):
        return bool(v)
    if isinstance(v, (float, np.floating)):
        return float(f"{v:.8g}") if abs(v) < 1e5 else round(float(v), 6)
    if isinstance(v, np.integer):
        return int(v)
    return str(v) if isinstance(v, np.str_) else v


def tolerance(key, stored):
    """Largest allowed absolute difference for a field. Counts and text must match exactly."""
    if key in {"bjd_tdb", "visit1_last_point_bjd"}:
        return 1e-5
    if re.search(r"(^|_)T\d($|_drop|_free_depth$)", key) or re.fullmatch(r"(P\w*_[hd](_err)?|P_\w+_(d|err)|spacing_d|period_d|ratio(_err)?)", key):
        return 1e-5  # BJD and periods, in the unit of the field
    if "chi2" in key:
        return max(1e-3, 1e-5 * abs(stored))
    return max(1e-6, 1e-4 * abs(stored))


def compare(a, b, path=""):
    if isinstance(a, dict) and isinstance(b, dict):
        return [m for k in sorted(set(a) | set(b)) for m in
                (compare(a[k], b[k], f"{path}/{k}") if k in a and k in b else [f"{path}/{k} missing"])]
    if isinstance(a, list) and isinstance(b, list):
        return [f"{path} length"] if len(a) != len(b) else [m for x, y in zip(a, b) for m in compare(x, y, path)]
    if isinstance(a, float) and isinstance(b, (int, float)):
        return [] if abs(a - b) <= tolerance(path.rsplit("/", 1)[-1], b) * (1 + 1e-9) else [f"{path}: computed {a}, stored {b}"]
    return [] if type(a) is type(b) and a == b else [f"{path}: computed {a}, stored {b}"]


def compare_chart(rows, name="chart_data.csv", limit=1e-4):
    """Same rows, same empty cells, and every number within the limit."""
    with open(HERE / name, newline="", encoding="utf-8") as f:
        old = list(csv.DictReader(f))
    if len(old) != len(rows) or list(old[0]) != list(rows[0]):
        return [f"{name}: rows or columns differ"]
    bad = []
    for k in rows[0]:
        a, b = (np.array([float(r[k] or "nan") for r in t]) for t in (rows, old))
        if not np.array_equal(np.isnan(a), np.isnan(b)):
            bad.append(f"{name}: empty cells of {k} differ")
        elif np.nanmax(abs(a - b)) > limit:
            bad.append(f"{name}: column {k} differs by {np.nanmax(abs(a - b)):.2g}")
    return bad


def main():
    chart, period, shape = analyse_eclipses()
    analyse_sed(period, shape)
    analyse_pixels()
    result = clean(OUT)
    print(json.dumps(result, indent=1))
    if "--write" in sys.argv:
        (HERE / "measurements.json").write_text(json.dumps(result, indent=1) + "\n", encoding="utf-8", newline="\n")
        with open(HERE / "chart_data.csv", "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, chart[0], lineterminator="\n")
            w.writeheader()
            w.writerows(chart)
        return 0
    bad = compare(result, json.loads((HERE / "measurements.json").read_text(encoding="utf-8")))
    bad += compare_chart(chart)
    print("\nMISMATCH\n" + "\n".join(bad) if bad else "\nAll values match measurements.json and chart_data.csv")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
