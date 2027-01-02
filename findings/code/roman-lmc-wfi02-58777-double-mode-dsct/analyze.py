#!/usr/bin/env python3
"""Roman J052056.19-693138.1 (WFI02-58777): double-mode delta Scuti analysis.

Recomputes every quoted number from the attached CSV files and compares the result with
measurements.json. Exit code 0 means that all values agree.

    python3 -I findings/code/roman-lmc-wfi02-58777-double-mode-dsct/analyze.py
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
from scipy.optimize import minimize
from scipy.signal import lombscargle

HERE = Path(__file__).resolve().parent
LAM = {"F062": .620, "F087": .869, "F106": 1.060, "F129": 1.293, "F146": 1.464, "F158": 1.577, "F184": 1.842}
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


def pick(d, mask):
    return {k: v[mask] for k, v in d.items()}


# ---------------------------------------------------------------- light-curve model
# flux = offset(program, band) + (lam/1.464)^-alpha * sum_k A_k cos(2 pi f_k t + phi_k + m_k beta ln(lam/1.464))
def prepare(d, t0):
    groups = np.array([f"{int(p)}{b}" for p, b in zip(d["program"], d["filter"])])
    names = np.unique(groups)
    return dict(t=d["bjd_tdb"] - t0, y=d["rel_flux"], e=d["rel_err"].copy(),
                L=np.log(np.array([LAM[b] for b in d["filter"]]) / 1.464),
                G=np.column_stack([groups == n for n in names]).astype(float), names=list(names))


def waves(t, L, freqs, ab):
    s, cols = np.exp(-ab[0] * L), []
    for f, m in freqs:
        ph = 2 * np.pi * f * t + m * ab[1] * L
        cols += [s * np.cos(ph), s * np.sin(ph)]
    return np.column_stack(cols) if cols else np.empty((len(t), 0))


def solve(D, freqs, ab):
    X = np.hstack([D["G"], waves(D["t"], D["L"], freqs, ab)]) / D["e"][:, None]
    k, *_ = np.linalg.lstsq(X, D["y"] / D["e"], rcond=None)
    r = D["y"] / D["e"] - X @ k
    return float(r @ r), k, X


def chi2(D, freqs, ab):
    return solve(D, freqs, ab)[0]


def modes(f0, f1, comb=True):
    return [(f0, 1), (2 * f0, 2), (f1, 1)] + ([(f0 + f1, 2), (f1 - f0, 0)] if comb else [])


def simplex(fun, p0, start=None):
    """Nelder-Mead to tight tolerances, restarted once from its own answer. Fails loudly if it does not converge."""
    for _ in range(2):
        r = minimize(fun, p0, method="Nelder-Mead",
                     options=dict(xatol=1e-8, fatol=1e-8, maxiter=6000, maxfev=12000, **({} if start is None else dict(initial_simplex=start))))
        assert r.success, r.message
        p0, start = r.x, None
    return r


def refine(D, f0, f1, lag=True):
    def loss(p):
        return chi2(D, modes(p[0], p[1]), (p[2], p[3] if lag else 0.0))
    p0 = np.array([f0, f1, 1.1, -.1])
    start = np.vstack([p0, p0 + [.01, 0, 0, 0], p0 + [0, .02, 0, 0], p0 + [0, 0, .2, 0], p0 + [0, 0, 0, -.2]])
    r = simplex(loss, p0, start)
    return r.x, float(r.fun)


def covariance(D, x):
    """Full linearised covariance, scaled by the reduced chi-square."""
    c2, k, X = solve(D, modes(x[0], x[1]), x[2:])
    J = []
    for i, h in enumerate([1e-5, 1e-5, 1e-4, 1e-4]):
        a, b = x.copy(), x.copy()
        a[i] += h
        b[i] -= h
        J.append((solve(D, modes(a[0], a[1]), a[2:])[2] @ k - solve(D, modes(b[0], b[1]), b[2:])[2] @ k) / (2 * h))
    A = np.column_stack([X] + J)
    dof = len(D["y"]) - np.linalg.matrix_rank(A)
    return np.linalg.pinv(A.T @ A)[-4:, -4:] * c2 / dof, c2 / dof


def periods(x, C):
    f0, f1 = x[:2]
    s0, s1 = np.sqrt(C[0, 0]), np.sqrt(C[1, 1])
    q = f0 / f1
    sq = q * np.sqrt(C[0, 0] / f0**2 + C[1, 1] / f1**2 - 2 * C[0, 1] / (f0 * f1))
    return dict(f0=f0, f0_err=s0, f1=f1, f1_err=s1, P0_h=24 / f0, P0_h_err=24 * s0 / f0**2,
                P1_h=24 / f1, P1_h_err=24 * s1 / f1**2, ratio=q, ratio_err=sq)


def one_program(d, t0):
    grid = np.arange(4, 40, .005)
    D = prepare(d, t0)
    ab = (1.1, 0.0)
    f0 = grid[np.argmin([chi2(D, [(f, 1)], ab) for f in grid])]
    rest = grid[abs(grid - f0) > 1]
    f1 = rest[np.argmin([chi2(D, [(f0, 1), (2 * f0, 2), (f, 1)], ab) for f in rest])]
    x, _ = refine(D, f0, f1)
    C, red = covariance(D, x)
    one = simplex(lambda p: chi2(D, [(p[0], 1), (2 * p[0], 2)], p[1:]), [f0, 1.1, 0.]).fun
    two = simplex(lambda p: chi2(D, modes(p[0], p[1], False), p[2:]), [f0, f1, 1.1, 0.]).fun
    return dict(blind_f0=f0, blind_f1=f1, chi2_red_raw=red, dchi2_second_mode=(one - two) / red, **periods(x, C)), red


def analyse_light_curve():
    d = table("lightcurves_p1006_p1008_p1018.csv")
    main = pick(d, d["used_in_fit"] == 1)
    t0 = main["bjd_tdb"].min()
    OUT["n_points"] = {str(p): dict(matched=int((d["program"] == p).sum()), used_in_fit=int((main["program"] == p).sum())) for p in (1006, 1008, 1018)}
    p6 = d["program"] == 1006
    keep = (d["n_comparison"] >= 10) & (d["ensemble_mad"] < .25)
    assert np.array_equal(keep[p6], d["used_in_fit"][p6] == 1)
    OUT["pid1006_quality_cut"] = dict(rule="n_comparison >= 10 and ensemble_mad < 0.25", matched=int(p6.sum()), used=int((p6 & keep).sum()),
                                      rejected=int((p6 & ~keep).sum()), rejected_no_comparison_stars=int((p6 & (d["n_comparison"] < 10)).sum()),
                                      rejected_by_filter={b: int((p6 & ~keep & (d["filter"] == b)).sum()) for b in np.unique(d["filter"][p6 & ~keep])})

    # 1. Each program on its own. Blind search, then the full fit; errors are rescaled to chi2_red = 1.
    for prog in (1006, 1018):
        OUT[f"pid{prog}_only"], red = one_program(pick(main, main["program"] == prog), t0)
        main["rel_err"] = np.where(main["program"] == prog, main["rel_err"] * np.sqrt(red), main["rel_err"])

    # 2. Joint coherent fit and its alias comb (gap of 8 days: teeth every ~0.13 c/d).
    D = prepare(main, t0)
    ab = (1.1, -.2)
    g0, g1 = np.arange(14.8, 16.01, .0125), np.arange(18.9, 20.81, .0125)
    M = np.array([[chi2(D, modes(a, b), ab) for b in g1] for a in g0])
    starts = [(M[i, j], g0[i], g1[j]) for i in range(len(g0)) for j in range(len(g1))
              if M[i, j] == M[max(0, i - 3):i + 4, max(0, j - 3):j + 4].min() and M[i, j] < M.min() + 150]  # wide net: the grid value is always above the refined one
    sols = []
    for _, a, b in sorted(starts):
        x, c = refine(D, a, b)
        if not any(abs(x[0] - s[1][0]) < .01 and abs(x[1] - s[1][1]) < .01 for s in sols):
            sols.append((c, x))
    sols = sorted((s for s in sols if 14.8 <= s[1][0] <= 16 and 18.9 <= s[1][1] <= 20.8), key=lambda s: s[0])
    best, x = sols[0]
    C, red = covariance(D, x)
    scale = max(red, 1.0)
    OUT["joint"] = dict(chi2_red=red, alpha=x[2], alpha_err=np.sqrt(C[2, 2]), beta=x[3], beta_err=np.sqrt(C[3, 3]), **periods(x, C))
    OUT["aliases"] = [dict(dchi2=(c - best) / scale, f0=s[0], f1=s[1], P0_h=24 / s[0], P1_h=24 / s[1], ratio=s[0] / s[1])
                      for c, s in sols if (c - best) / scale < 60]
    OUT["alias_search"] = dict(f0_range=[14.8, 16.0], f1_range=[18.9, 20.8], grid_step=.0125, n_starts=len(starts), listed_up_to_dchi2=60)
    OUT["n_aliases_within_10"] = sum(a["dchi2"] < 10 for a in OUT["aliases"])
    _, k, X = solve(D, modes(x[0], x[1]), x[2:])
    r18 = (D["y"] - X @ k * D["e"])[main["program"] == 1018]  # rows are in time order
    lag1 = np.corrcoef(r18[:-1], r18[1:])[0, 1]
    OUT["pid1018_residuals"] = dict(n=len(r18), lag1_autocorrelation=lag1, ar1_error_factor=np.sqrt((1 + lag1) / (1 - lag1)),
                                    note="Errors are rescaled for white noise and are conditional on the alias. Rescaling does not remove this correlation.")
    OUT["next_f0_alias_dchi2"] = min(a["dchi2"] for a in OUT["aliases"] if abs(a["f0"] - x[0]) > .05)
    nolag = min(refine(D, s[0], s[1], lag=False)[1] for _, s in sols[:3])
    OUT["phase_lag_dchi2"] = (nolag - best) / scale

    # 3. Combination frequencies against random pairs, a two-eclipse binary, and a single mode.
    f0, f1 = x[:2]
    AB = x[2:]
    base = [(f0, 1), (2 * f0, 2), (f1, 1)]
    b0 = chi2(D, base, AB)
    rng = np.random.default_rng(20270101)
    avoid = np.array([f0, 2 * f0, f1, f0 + f1, f1 - f0])

    def draw(lo, hi):
        while True:
            v = rng.uniform(lo, hi)
            if abs(avoid - v).min() > 1:
                return v
    null = [(b0 - chi2(D, base + [(draw(28, 45), 2), (draw(1.5, 10), 0)], AB)) / scale for _ in range(200)]
    OUT["combination"] = dict(dchi2_pair=(b0 - chi2(D, modes(f0, f1), AB)) / scale,
                              dchi2_sum=(b0 - chi2(D, base + [(f0 + f1, 2)], AB)) / scale,
                              dchi2_difference=(b0 - chi2(D, base + [(f1 - f0, 0)], AB)) / scale,
                              null_n=200, null_median=np.median(null), null_p99=np.percentile(null, 99), null_max=max(null))
    opt = lambda fr: simplex(lambda p: chi2(D, fr, p), [1., -.1]).fun
    single = opt([(f0, 1), (2 * f0, 2)])
    OUT["binary_test"] = dict(dchi2_double_mode=(single - best) / scale,
                              dchi2_half_orbit_harmonics=(single - opt([(f0, 1), (2 * f0, 2), (f0 / 2, 1), (1.5 * f0, 1)])) / scale)

    # 3b. Same analysis with the rejected Program 1006 points put back (all that have a comparison-star calibration).
    full = pick(d, p6 & np.isfinite(d["rel_flux"]))
    alone, red_all = one_program(full, t0)
    full["rel_err"] = full["rel_err"] * np.sqrt(red_all)
    m18 = pick(main, main["program"] == 1018)
    Da = prepare({key: np.concatenate([full[key], m18[key]]) for key in full}, t0)
    again = []
    for c, v in sorted((refine(Da, s[0], s[1])[::-1] for _, s in sols[:8]), key=lambda w: w[0]):
        if not any(abs(v[:2] - w[:2]).max() < .01 for _, w in again):
            again.append((c, v))
    Ca, reda = covariance(Da, again[0][1])
    OUT["pid1006_all_points_test"] = dict(n_1006=len(full["rel_flux"]), n_without_calibration=int(p6.sum()) - len(full["rel_flux"]), pid1006_only=alone,
                                          joint=periods(again[0][1], Ca), joint_second_alias=dict(dchi2=(again[1][0] - again[0][0]) / max(reda, 1),
                                          P0_h=24 / again[1][1][0], P1_h=24 / again[1][1][1], ratio=again[1][1][0] / again[1][1][1]))

    # 4. Amplitude and phase band by band at the joint frequencies (no colour law assumed).
    OUT["per_band"] = {}
    for b in ("F062", "F087", "F146"):
        Db = prepare(pick(main, main["filter"] == b), t0)
        c, k, X = solve(Db, [(f0, 0), (f1, 0)], (0, 0))
        n = Db["G"].shape[1]
        cov = np.linalg.inv(X.T @ X) * max(1, c / (len(Db["y"]) - X.shape[1]))
        A0, A1 = np.hypot(k[n], k[n + 1]), np.hypot(k[n + 2], k[n + 3])
        sig = np.sqrt((cov[n, n] + cov[n + 1, n + 1]) / 2)
        OUT["per_band"][b] = dict(n=len(Db["y"]), A0_pct=100 * A0, A0_pct_err=100 * sig, A1_pct=100 * A1,
                                  A1_pct_err=100 * np.sqrt((cov[n + 2, n + 2] + cov[n + 3, n + 3]) / 2),
                                  phi0_deg=np.degrees(np.arctan2(-k[n + 1], k[n])), phi0_deg_err=np.degrees(sig / A0))

    # 5. Program 1008: scale the joint prediction to the data, with a free offset per band.
    q = pick(d, d["program"] == 1008)
    Dq = prepare(q, t0)
    band_median = np.array([np.median(q["ensemble_scale"][q["filter"] == b]) for b in q["filter"]])
    steady = abs(q["ensemble_scale"] / band_median - 1) < .05  # leave out exposures whose zero point jumps by > 5%
    res = {}
    for label, keep in (("all", np.ones(len(q["bjd_tdb"]), bool)), ("steady_zero_point", steady)):
        amps = []
        for _, s in sols[:2]:
            k = solve(D, modes(s[0], s[1]), s[2:])[1][D["G"].shape[1]:]
            model = waves(Dq["t"], Dq["L"], modes(s[0], s[1]), s[2:]) @ k
            X = np.column_stack([model[keep], Dq["G"][keep]])
            X = X[:, np.abs(X).sum(0) > 0]
            c, *_ = np.linalg.lstsq(X, Dq["y"][keep], rcond=None)
            r = Dq["y"][keep] - X @ c
            amps.append((c[0], np.sqrt(np.linalg.inv(X.T @ X)[0, 0] * (r @ r) / max(1, len(r) - X.shape[1]))))
        res[label] = dict(n=int(keep.sum()), scale_alias1=amps[0][0], scale_alias1_err=amps[0][1],
                          scale_alias2=amps[1][0], scale_alias2_err=amps[1][1])
    res["within_filter_scale_max_over_min"] = {b: np.ptp(np.log(q["ensemble_scale"][q["filter"] == b])) for b in np.unique(q["filter"])}
    res["within_filter_scale_max_over_min"] = {b: np.exp(v) for b, v in res["within_filter_scale_max_over_min"].items()}
    OUT["pid1008_check"] = res

    # 6. Chart: Program 1018 light curve with the joint model.
    m = main["program"] == 1018
    _, k, X = solve(D, modes(f0, f1), AB)
    model = (X @ k * D["e"])[m]
    hours = (main["bjd_tdb"][m] - main["bjd_tdb"][m].min()) * 24
    fine = np.linspace(hours[0], hours[-1], 4000)
    tf = main["bjd_tdb"][m].min() - t0 + fine / 24
    mf = waves(tf, np.zeros_like(tf), modes(f0, f1), AB) @ k[D["G"].shape[1]:] + k[D["names"].index("1018F146")]
    up = [i for i in range(1, len(fine) - 1) if mf[i] > mf[i - 1] and mf[i] >= mf[i + 1] and mf[i] > .02]
    OUT["pid1018_shape"] = dict(span_h=hours[-1], model_maxima_h=[fine[i] for i in up], model_maxima_pct=[100 * mf[i] for i in up],
                                rms_residual_pct=100 * np.std(main["rel_flux"][m] - model),
                                observed_min_pct=100 * main["rel_flux"][m].min(), observed_max_pct=100 * main["rel_flux"][m].max())
    return [dict(hours=f"{h:.6f}", rel_flux_pct=f"{100*y:.6f}", err_pct=f"{100*e:.6f}", model_pct=f"{100*v:.6f}")
            for h, y, e, v in zip(hours, main["rel_flux"][m], main["rel_err"][m], model)]


def analyse_controls():
    d = table("comparison_stars_p1018.csv")
    w = 2 * np.pi * np.linspace(4, 40, 4000)
    stars = {}
    for s in dict.fromkeys(d["star"]):
        g = pick(d, d["star"] == s)
        y = g["flux_njy"] / np.median(g["flux_njy"]) - 1
        p = lombscargle(g["bjd_tdb"] - g["bjd_tdb"][0], y - y.mean(), w, normalize=True)
        stars[s] = dict(role=g["role"][0], sep_arcsec=g["sep_arcsec"][0], median_flux_njy=np.median(g["flux_njy"]),
                        rms_pct=100 * y.std(), max_ls_power=p.max())
    t, r = pick(d, d["role"] == "target"), pick(d, d["role"] == "OGLE-LMC-RRLYR-12244")
    both, i, j = np.intersect1d(t["bjd_tdb"], r["bjd_tdb"], return_indices=True)
    comps = [v["max_ls_power"] for v in stars.values() if v["role"] == "comparison"]
    OUT["controls"] = dict(stars=stars, n_comparison=len(comps), comparison_max_ls_power=max(comps),
                           target_ls_power=next(v["max_ls_power"] for v in stars.values() if v["role"] == "target"),
                           corr_with_rrlyr_12244=np.corrcoef(t["flux_njy"][i], r["flux_njy"][j])[0, 1], corr_n=len(both))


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
                flagged_core_dq_values=sorted({q for f in H + L for q in f[2]}), flux_high=hi[core].sum(), flux_low=lo[core].sum(),
                change_pct=100 * (hi[core].sum() / lo[core].sum() - 1), snr_formal=df[core].sum() / np.sqrt((er[core]**2).sum()),
                snr_empirical=df[core].sum() / (mad * np.sqrt(core.sum())), centroid_offset_px=np.hypot(*off),
                centroid_offset_mas=step_mas * np.hypot(*off), centroid_noise_mas=step_mas * np.sqrt(np.mean(np.square(sim))))


def analyse_pixels():
    px, fr = table("l2_pixels.csv"), table("l2_frames.csv")
    OUT["level2_single_pair"] = difference(px, fr, ["peak_0"], ["trough_0"])
    pair = (["peak_0", "peak_1"], ["trough_0", "trough_1"])
    OUT["level2_two_plus_two"] = difference(px, fr, *pair)
    OUT["level2_two_plus_two_masked"] = difference(px, fr, *pair, masked=True)


# ---------------------------------------------------------------- spectral energy distribution
def analyse_sed(distance_pc=49590.0):
    s = table("multiband_sed_p1006.csv")
    nu = 2.99792458e10 / (s["lam_um"] * 1e-4)
    mag = 31.4 - 2.5 * np.log10(s["median_flux_njy"])
    OUT["sed_ab_mag"] = dict(zip(s["filter"].tolist(), mag))
    OUT["sed_fits"] = {}
    for av in (.35, .55):
        def model(p):
            B = 2 * 6.62607e-27 * nu**3 / 2.99792458e10**2 / np.expm1(6.62607e-27 * nu / (1.380649e-16 * p[0]))
            return 31.4 - 2.5 * np.log10(np.pi * (p[1] * 6.957e10 / (distance_pc * 3.0857e18))**2 * B * 1e32) + av * s["a_over_av"]
        r = simplex(lambda p: ((mag - model(p))**2).sum() if 3000 < p[0] < 20000 and .1 < p[1] < 20 else 1e9,
                    [7000., 2.])
        T, R = r.x
        OUT["sed_fits"][f"AV_{av:.2f}"] = dict(T_eff_K=T, R_sun=R, M_bol=4.74 - 2.5 * np.log10(R**2 * (T / 5772)**4),
                                              rms_mag=np.sqrt(r.fun / len(nu)))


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
    chart = analyse_light_curve()
    analyse_controls()
    analyse_pixels()
    analyse_sed()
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
