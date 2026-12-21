"""Self-contained stdlib-only verifier for the TOI-1416 205-RV follow-up audit.

Recomputes every metric directly from the bundled Deeg et al. (2023) CSV
(deeg2023_toi1416_205rv.csv; VizieR J/A+A/677/A12/allrv) and the pinned
Gaia DR4 live TAP row (source_id 1491634483976350720, Gaia-ASOI-01949), then
asserts agreement with toi1416_rv_test_results.json without modifying it.

License: MIT
Dependencies: Python 3 standard library only (zero third-party packages).
Usage:
    python3 findings/followups/gaia-dr4-known-planet-hosts-census/code/toi-1416-deeg23-205rv-audit/verify_toi1416_205rv.py
"""
from __future__ import annotations

import csv
import json
import math
from pathlib import Path
import statistics
import sys

HERE = Path(__file__).resolve().parent
CSV_PATH = HERE / "deeg2023_toi1416_205rv.csv"
REF_JSON_PATH = HERE / "toi1416_rv_test_results.json"

# Pinned live ESA Gaia DR4 TAP row for TOI-1416 (Gaia-ASOI-01949)
DR4_LIVE = {
    "source_id": "1491634483976350720",
    "period_d": 12.503999320402404,
    "period_err_d": 0.006027954,
    "ecc": 0.35870174997917953,
    "ecc_err": 0.3127724,
    "arg_periastron_deg": 325.48784788534175,
    "t_periastron_j2017_5": 1.7122512062281388,
    "inc_deg": 82.7215403102134,
    "inc_err_deg": 8.39739,
    "m1_msun": 0.8348934,
    "m1_upper_msun": 0.84811276,
    "m2_msun": 0.030900266,
    "m2_lower_msun": 0.026083557,
    "m2_upper_msun": 0.036759645,
}

# Exact IAU 2015 constants matching gaia-dr4-rv-vet v0.1.8
GM_SUN = 1.3271244e20
GM_JUP = 1.2668653e17
SEC_PER_JY = 365.25 * 86400.0
M_SUN_OVER_M_JUP = GM_SUN / GM_JUP
K1_PREF = ((2.0 * math.pi / SEC_PER_JY) ** (1.0 / 3.0)) * GM_JUP / (GM_SUN ** (2.0 / 3.0))
P_TOI1416_B_D = 1.0697568  # Deeg et al. (2023) orbital period of super-Earth TOI-1416 b
BJD_J2017_5 = 2457936.375
TWO_PI = 2.0 * math.pi
LOG_TWO_PI = math.log(TWO_PI)


def kepler_k1_ms(period_d: float, m1_msun: float, m2_msun: float, ecc: float, sin_i: float) -> float:
    m2_mjup = m2_msun * M_SUN_OVER_M_JUP
    return (
        K1_PREF
        * (period_d / 365.25) ** (-1.0 / 3.0)
        * (m2_mjup * abs(sin_i))
        * ((m1_msun + m2_msun) ** (-2.0 / 3.0))
        / math.sqrt(max(1.0 - ecc * ecc, 1e-12))
    )


def fit_circular_sinusoid_wls(
    t: list[float],
    y: list[float],
    w: list[float],
    inst_idx: list[int],
    n_inst: int,
    period_d: float,
) -> tuple[float, float, float, float, list[float], list[float]]:
    """Closed-form Schur-complement WLS for y = sum_j gamma_j I_j + A cos(wt) + B sin(wt).

    Returns (a_hat, b_hat, k_amp, sig_k_eigmax, cos_basis, sin_basis), where
    sig_k_eigmax = sqrt(lambda_max(Cov(A, B))) is a conservative upper bound on sigma_K.
    """
    scale = TWO_PI / period_d
    cf = [math.cos(scale * ti) for ti in t]
    sf = [math.sin(scale * ti) for ti in t]
    sw = [0.0] * n_inst
    swy = [0.0] * n_inst
    swc = [0.0] * n_inst
    sws = [0.0] * n_inst
    scc = 0.0
    sss = 0.0
    scs = 0.0
    scy = 0.0
    ssy = 0.0
    for yi, wi, ji, ci, si in zip(y, w, inst_idx, cf, sf):
        sw[ji] += wi
        swy[ji] += wi * yi
        swc[ji] += wi * ci
        sws[ji] += wi * si
        scc += wi * ci * ci
        sss += wi * si * si
        scs += wi * ci * si
        scy += wi * ci * yi
        ssy += wi * si * yi
    g0 = [swy[j] / sw[j] for j in range(n_inst)]
    for j in range(n_inst):
        scc -= (swc[j] * swc[j]) / sw[j]
        sss -= (sws[j] * sws[j]) / sw[j]
        scs -= (swc[j] * sws[j]) / sw[j]
        scy -= swc[j] * g0[j]
        ssy -= sws[j] * g0[j]
    det = scc * sss - scs * scs
    a_hat = (sss * scy - scs * ssy) / det
    b_hat = (scc * ssy - scs * scy) / det
    cov_aa = sss / det
    cov_bb = scc / det
    cov_ab = -scs / det
    k_amp = math.hypot(a_hat, b_hat)
    tr = cov_aa + cov_bb
    disc = math.sqrt((cov_aa - cov_bb) ** 2 + 4.0 * cov_ab * cov_ab)
    sig_k_eigmax = math.sqrt(0.5 * (tr + disc))
    return a_hat, b_hat, k_amp, sig_k_eigmax, cf, sf


def solve_kepler_scalar(mean_anom: float, ecc: float, iters: int = 40) -> float:
    m = mean_anom % TWO_PI
    if ecc > 0.8:
        ea = min(m + 0.85 * ecc, math.pi) if m < math.pi else max(m - 0.85 * ecc, math.pi)
    else:
        ea = m
    for _ in range(iters):
        step = (ea - ecc * math.sin(ea) - m) / (1.0 - ecc * math.cos(ea))
        ea -= step
        if abs(step) < 1e-13:
            break
    return ea


def kepler_unit_curve(t: list[float], period_d: float, ecc: float, omega_rad: float, t0: float) -> list[float]:
    s1 = math.sqrt(1.0 + ecc)
    s2 = math.sqrt(1.0 - ecc)
    e_cos_w = ecc * math.cos(omega_rad)
    scale = TWO_PI / period_d
    out = []
    for ti in t:
        ea = solve_kepler_scalar((ti - t0) * scale, ecc)
        nu = 2.0 * math.atan2(s1 * math.sin(0.5 * ea), s2 * math.cos(0.5 * ea))
        out.append(math.cos(nu + omega_rad) + e_cos_w)
    return out


def load_rv_csv(path: Path) -> tuple[list[float], list[float], list[float], list[str]]:
    t: list[float] = []
    y: list[float] = []
    err: list[float] = []
    insts: list[str] = []
    with path.open(encoding="utf-8", newline="") as fh:
        for row in csv.DictReader(fh):
            t.append(float(row["bjd"]))
            y.append(float(row["rv_ms"]))
            err.append(float(row["rv_err_ms"]))
            insts.append(row["inst"].strip())
    return t, y, err, insts


def fit_wls_linear(
    y: list[float],
    w: list[float],
    inst_idx: list[int],
    n_inst: int,
    f: list[float],
) -> tuple[float, float, list[float], float, float]:
    """Closed-form block-eliminated WLS for y = sum_j gamma_j * I_j + K * f(t).

    Exploits the diagonal instrument-offset block so no general matrix inversion
    is needed, matching the full (n_inst+1)x(n_inst+1) normal equations exactly.
    """
    sw = [0.0] * n_inst
    swy = [0.0] * n_inst
    swf = [0.0] * n_inst
    sff = 0.0
    sfy = 0.0
    for yi, wi, ji, fi in zip(y, w, inst_idx, f):
        wy = wi * yi
        wf = wi * fi
        sw[ji] += wi
        swy[ji] += wy
        swf[ji] += wf
        sff += wf * fi
        sfy += wf * yi

    # Schur complement for K after eliminating per-instrument offsets gamma_j
    a = sff
    b = sfy
    g0 = [swy[j] / sw[j] for j in range(n_inst)]
    for j in range(n_inst):
        a -= (swf[j] * swf[j]) / sw[j]
        b -= swf[j] * g0[j]

    k_hat = b / a
    sig_k = math.sqrt(1.0 / a)
    gammas = [(swy[j] - k_hat * swf[j]) / sw[j] for j in range(n_inst)]

    chi2 = 0.0
    chi2_0 = 0.0
    for yi, wi, ji, fi in zip(y, w, inst_idx, f):
        r = yi - gammas[ji] - k_hat * fi
        r0 = yi - g0[ji]
        chi2 += wi * r * r
        chi2_0 += wi * r0 * r0
    return k_hat, sig_k, gammas, chi2, chi2_0


def nelder_mead_bounded(
    func,
    x0: list[float],
    lo: list[float],
    hi: list[float],
    max_iter: int = 800,
    tol: float = 1e-9,
) -> tuple[list[float], float]:
    """Pure-stdlib bounded Nelder-Mead + 2-pass golden-section coordinate polish."""
    n = len(x0)

    def clip(x: list[float]) -> list[float]:
        return [lo[i] if x[i] < lo[i] else (hi[i] if x[i] > hi[i] else x[i]) for i in range(n)]

    def f_clip(x: list[float]) -> float:
        return func(clip(x))

    simplex: list[list[float]] = [clip(x0)]
    for i in range(n):
        pt = simplex[0][:]
        pt[i] = pt[i] + 0.5 if pt[i] + 0.5 <= hi[i] else simplex[0][i] - 0.5
        simplex.append(clip(pt))
    vals = [f_clip(p) for p in simplex]

    for _ in range(max_iter):
        order = sorted(range(n + 1), key=vals.__getitem__)
        simplex = [simplex[idx] for idx in order]
        vals = [vals[idx] for idx in order]
        f0 = vals[0]
        p0 = simplex[0]
        if (
            max(abs(v - f0) for v in vals) < tol
            and max(abs(p[i] - p0[i]) for p in simplex for i in range(n)) < 1e-6
        ):
            break
        centroid = [sum(simplex[k][i] for k in range(n)) / n for i in range(n)]
        pw = simplex[-1]
        xr = clip([centroid[i] + (centroid[i] - pw[i]) for i in range(n)])
        fr = f_clip(xr)
        if f0 <= fr < vals[-2]:
            simplex[-1], vals[-1] = xr, fr
        elif fr < f0:
            xe = clip([centroid[i] + 2.0 * (xr[i] - centroid[i]) for i in range(n)])
            fe = f_clip(xe)
            if fe < fr:
                simplex[-1], vals[-1] = xe, fe
            else:
                simplex[-1], vals[-1] = xr, fr
        else:
            if fr < vals[-1]:
                xc = clip([centroid[i] + 0.5 * (xr[i] - centroid[i]) for i in range(n)])
                fc = f_clip(xc)
                if fc <= fr:
                    simplex[-1], vals[-1] = xc, fc
                    continue
            else:
                xc = clip([centroid[i] + 0.5 * (pw[i] - centroid[i]) for i in range(n)])
                fc = f_clip(xc)
                if fc < vals[-1]:
                    simplex[-1], vals[-1] = xc, fc
                    continue
            for k in range(1, n + 1):
                simplex[k] = clip([p0[i] + 0.5 * (simplex[k][i] - p0[i]) for i in range(n)])
                vals[k] = f_clip(simplex[k])

    x_best = simplex[0][:]
    f_best = vals[0]
    phi = (math.sqrt(5.0) - 1.0) / 2.0
    for _pass in range(2):
        for i in range(n):
            a = max(lo[i], x_best[i] - 0.25)
            b = min(hi[i], x_best[i] + 0.25)
            c = b - phi * (b - a)
            d = a + phi * (b - a)
            xc = x_best[:]
            xc[i] = c
            fc = f_clip(xc)
            xd = x_best[:]
            xd[i] = d
            fd = f_clip(xd)
            for _ in range(30):
                if fc < fd:
                    b, d, fd = d, c, fc
                    c = b - phi * (b - a)
                    xc[i] = c
                    fc = f_clip(xc)
                else:
                    a, c, fc = c, d, fd
                    d = a + phi * (b - a)
                    xd[i] = d
                    fd = f_clip(xd)
            if fc < f_best:
                x_best[i], f_best = c, fc
            if fd < f_best:
                x_best[i], f_best = d, fd
    return x_best, f_best


def fit_profile_jitter_mle(
    y: list[float],
    err2: list[float],
    inst_idx: list[int],
    n_inst: int,
    f: list[float],
    fix_k: float | None = None,
) -> dict:
    """Jointly optimize per-instrument white jitter s_j, offsets gamma_j, and K."""
    if fix_k is None:
        y_adj = y
    else:
        y_adj = [yi - fix_k * fi for yi, fi in zip(y, f)]

    def nll(log_s: list[float]) -> float:
        s2 = [math.exp(2.0 * ls) for ls in log_s]
        sw = [0.0] * n_inst
        swy = [0.0] * n_inst
        log_sum = 0.0
        if fix_k is None:
            swf = [0.0] * n_inst
            sff = 0.0
            sfy = 0.0
            ws: list[float] = []
            for yi, e2i, ji, fi in zip(y, err2, inst_idx, f):
                var = e2i + s2[ji]
                wi = 1.0 / var
                ws.append(wi)
                log_sum += math.log(var)
                sw[ji] += wi
                swy[ji] += wi * yi
                wf = wi * fi
                swf[ji] += wf
                sff += wf * fi
                sfy += wf * yi
            a = sff
            b = sfy
            g0 = [swy[j] / sw[j] for j in range(n_inst)]
            for j in range(n_inst):
                a -= (swf[j] * swf[j]) / sw[j]
                b -= swf[j] * g0[j]
            k_hat = b / a
            gammas = [(swy[j] - k_hat * swf[j]) / sw[j] for j in range(n_inst)]
            quad = 0.0
            for yi, wi, ji, fi in zip(y, ws, inst_idx, f):
                r = yi - gammas[ji] - k_hat * fi
                quad += wi * r * r
        else:
            ws = []
            for yi, e2i, ji in zip(y_adj, err2, inst_idx):
                var = e2i + s2[ji]
                wi = 1.0 / var
                ws.append(wi)
                log_sum += math.log(var)
                sw[ji] += wi
                swy[ji] += wi * yi
            gammas = [swy[j] / sw[j] for j in range(n_inst)]
            quad = 0.0
            for yi, wi, ji in zip(y_adj, ws, inst_idx):
                r = yi - gammas[ji]
                quad += wi * r * r
        return 0.5 * (quad + log_sum + len(y) * LOG_TWO_PI)

    lo = [math.log(1e-3)] * n_inst
    hi = [math.log(500.0)] * n_inst
    best_x: list[float] | None = None
    best_f = math.inf
    for init_s in (2.0, 5.0, 0.5):
        x, fun = nelder_mead_bounded(nll, [math.log(init_s)] * n_inst, lo, hi)
        if fun < best_f:
            best_x, best_f = x, fun

    assert best_x is not None
    jitters = [math.exp(ls) for ls in best_x]
    s2 = [s * s for s in jitters]
    w = [1.0 / (e2i + s2[ji]) for e2i, ji in zip(err2, inst_idx)]
    if fix_k is None:
        k_hat, sig_k, gammas, _, _ = fit_wls_linear(y, w, inst_idx, n_inst, f)
    else:
        sw = [0.0] * n_inst
        swy = [0.0] * n_inst
        for yi, wi, ji in zip(y_adj, w, inst_idx):
            sw[ji] += wi
            swy[ji] += wi * yi
        gammas = [swy[j] / sw[j] for j in range(n_inst)]
        k_hat = fix_k
        sig_k = 0.0
    return {
        "nll": best_f,
        "lnL": -best_f,
        "K_ms": k_hat,
        "sig_K_ms": sig_k,
        "jitters_ms": jitters,
        "gammas_ms": gammas,
    }


def assert_close(label: str, actual: float, expected: float, tol: float) -> None:
    diff = abs(actual - expected)
    if diff > tol:
        raise AssertionError(
            f"Mismatch in {label}: computed={actual:.10g}, stored={expected:.10g}, diff={diff:.3g} > tol={tol}"
        )


def main() -> int:
    t, y, err, insts = load_rv_csv(CSV_PATH)
    err2 = [e * e for e in err]
    assert len(t) == 205, f"Expected 205 RVs in {CSV_PATH.name}, got {len(t)}"

    p = DR4_LIVE["period_d"]
    p_err = DR4_LIVE["period_err_d"]
    ecc = DR4_LIVE["ecc"]
    w_deg = DR4_LIVE["arg_periastron_deg"]
    w_rad = math.radians(w_deg)
    t0_exact = BJD_J2017_5 + DR4_LIVE["t_periastron_j2017_5"]
    inc_deg = DR4_LIVE["inc_deg"]
    inc_err = DR4_LIVE["inc_err_deg"]
    m1 = DR4_LIVE["m1_msun"]
    m1_hi = DR4_LIVE["m1_upper_msun"]
    m2 = DR4_LIVE["m2_msun"]
    m2_lo = DR4_LIVE["m2_lower_msun"]

    sini_nom = abs(math.sin(math.radians(inc_deg)))
    sini_3s = min(
        abs(math.sin(math.radians(inc_deg - 3.0 * inc_err))),
        abs(math.sin(math.radians(inc_deg + 3.0 * inc_err))),
    )
    k1_preds = {
        "nom_m2_nom_i": kepler_k1_ms(p, m1, m2, ecc, sini_nom),
        "m2lo_nom_i": kepler_k1_ms(p, m1, m2_lo, ecc, sini_nom),
        "m2lo_3s_i": kepler_k1_ms(p, m1, m2_lo, ecc, sini_3s),
        "m2lo_3s_i_e0": kepler_k1_ms(p, m1, m2_lo, 0.0, sini_3s),
        "m2lo_nom_i_e0": kepler_k1_ms(p, m1, m2_lo, 0.0, sini_nom),
        "m1hi_m2lo_3s_i": kepler_k1_ms(p, m1_hi, m2_lo, ecc, sini_3s),
        "m1hi_m2lo_3s_i_e0": kepler_k1_ms(p, m1_hi, m2_lo, 0.0, sini_3s),
    }

    inst_names = sorted(set(insts))
    inst_idx = [inst_names.index(nm) for nm in insts]
    n_inst = len(inst_names)
    t_min = min(t)
    t_max = max(t)
    phases = sorted(((ti - t_min) / p) % 1.0 for ti in t)
    gaps = [phases[i + 1] - phases[i] for i in range(len(phases) - 1)] + [phases[0] + 1.0 - phases[-1]]
    max_gap = max(gaps)

    inst_summary = {}
    for j, nm in enumerate(inst_names):
        ts = [t[i] for i in range(len(t)) if inst_idx[i] == j]
        ys = [y[i] for i in range(len(t)) if inst_idx[i] == j]
        es = [err[i] for i in range(len(t)) if inst_idx[i] == j]
        mean_y = sum(ys) / len(ys)
        rms = math.sqrt(sum((v - mean_y) ** 2 for v in ys) / len(ys))
        inst_summary[nm] = {
            "n": len(ts),
            "span_d": max(ts) - min(ts),
            "rms_ms": rms,
            "median_err_ms": statistics.median(es),
            "min_ms": min(ys),
            "max_ms": max(ys),
        }

    # 1. Null MLE per-instrument offsets & white jitters
    zeros = [0.0] * len(t)
    null_mle = fit_profile_jitter_mle(y, err2, inst_idx, n_inst, zeros, fix_k=0.0)
    eff_w = [1.0 / (err2[i] + null_mle["jitters_ms"][inst_idx[i]] ** 2) for i in range(len(t))]

    # 2. Exact Gaia DR4 ephemeris fits (omega and omega + 180 deg)
    k_inj = k1_preds["m2lo_3s_i"]
    exact_results = {}
    for label, om in (("exact_w", w_rad), ("exact_w180", w_rad + math.pi)):
        f_ex = kepler_unit_curve(t, p, ecc, om, t0_exact)
        res_ex = fit_profile_jitter_mle(y, err2, inst_idx, n_inst, f_ex, fix_k=None)
        res_forced = fit_profile_jitter_mle(y, err2, inst_idx, n_inst, f_ex, fix_k=k_inj)
        kw, sw, _, _, _ = fit_wls_linear(y, eff_w, inst_idx, n_inst, f_ex)
        exact_results[label] = {
            "K_fit_mle_ms": res_ex["K_ms"],
            "sig_K_mle_ms": res_ex["sig_K_ms"],
            "dlnL_vs_null": res_ex["lnL"] - null_mle["lnL"],
            "forced_K_dlnL_rej": null_mle["lnL"] - res_forced["lnL"],
            "K_wls_ms": kw,
            "sig_K_wls_ms": sw,
            "z_rej_fixed_jitter": (k_inj - kw) / sw,
        }

    # 3. 72-phase WLS and profile-MLE scans at published (P, e, omega)
    phase_wls = []
    phase_mle = []
    for k in range(72):
        phi = k / 72.0
        f_k = kepler_unit_curve(t, p, ecc, w_rad, BJD_J2017_5 + phi * p)
        kw, sw, _, chi2_w, chi2_0w = fit_wls_linear(y, eff_w, inst_idx, n_inst, f_k)
        phase_wls.append((abs(kw), kw, abs(kw) + 3.0 * sw, chi2_0w - chi2_w))
        rm = fit_profile_jitter_mle(y, err2, inst_idx, n_inst, f_k, fix_k=None)
        phase_mle.append({
            "phase": phi,
            "K_ms": rm["K_ms"],
            "absK_ms": abs(rm["K_ms"]),
            "sig_ms": rm["sig_K_ms"],
            "absK_plus_3sig_ms": abs(rm["K_ms"]) + 3.0 * rm["sig_K_ms"],
            "dlnL": rm["lnL"] - null_mle["lnL"],
        })

    max_abs_k_wls = max(x[0] for x in phase_wls)
    max_k_wls = max(x[1] for x in phase_wls)
    max_k3s_wls = max(x[2] for x in phase_wls)
    max_dchi2_wls = max(x[3] for x in phase_wls)

    max_abs_k_mle = max(x["absK_ms"] for x in phase_mle)
    sig_min_mle = min(x["sig_ms"] for x in phase_mle)
    sig_max_mle = max(x["sig_ms"] for x in phase_mle)
    max_k3s_mle = max(x["absK_plus_3sig_ms"] for x in phase_mle)
    best_mle = max(phase_mle, key=lambda x: x["dlnL"])

    # 4. Free-(omega, T0) 24x72 grid scan
    max_abs_k_free = 0.0
    max_k3s_free = 0.0
    best_free = None
    for wi in range(24):
        om = math.radians(wi * 15.0)
        for k in range(72):
            phi = k / 72.0
            f_k = kepler_unit_curve(t, p, ecc, om, BJD_J2017_5 + phi * p)
            kw, sw, _, chi2_w, chi2_0w = fit_wls_linear(y, eff_w, inst_idx, n_inst, f_k)
            dchi2 = chi2_0w - chi2_w
            if abs(kw) > max_abs_k_free:
                max_abs_k_free = abs(kw)
            if abs(kw) + 3.0 * sw > max_k3s_free:
                max_k3s_free = abs(kw) + 3.0 * sw
            if best_free is None or dchi2 > best_free["dchi2"]:
                best_free = {"w_deg": wi * 15.0, "phase": phi, "K_ms": kw, "sig_ms": sw, "dchi2": dchi2}
    assert best_free is not None

    # 4b. Circular sinusoid at published DR4 period (conservative sqrt(eig_max) uncertainty)
    _, _, k_circ, sig_circ_eigmax, _, _ = fit_circular_sinusoid_wls(t, y, eff_w, inst_idx, n_inst, p)
    k3s_circ = k_circ + 3.0 * sig_circ_eigmax

    # 4c. 72-phase WLS scan after subtracting circular fit at TOI-1416 b's period (1.0697568 d)
    ab_b, bb_b, k_b, _, cb_b, sb_b = fit_circular_sinusoid_wls(t, y, eff_w, inst_idx, n_inst, P_TOI1416_B_D)
    y_sub_b = [yi - (ab_b * ci + bb_b * si) for yi, ci, si in zip(y, cb_b, sb_b)]
    sub_b_max_abs_k = 0.0
    sub_b_max_k3s = 0.0
    for k in range(72):
        f_k = kepler_unit_curve(t, p, ecc, w_rad, BJD_J2017_5 + (k / 72.0) * p)
        kw, sw, _, _, _ = fit_wls_linear(y_sub_b, eff_w, inst_idx, n_inst, f_k)
        sub_b_max_abs_k = max(sub_b_max_abs_k, abs(kw))
        sub_b_max_k3s = max(sub_b_max_k3s, abs(kw) + 3.0 * sw)

    # 5. Raw errors (no jitter) 72-phase WLS scan
    raw_w = [1.0 / e2 for e2 in err2]
    raw_max_abs_k = 0.0
    raw_max_k3s = 0.0
    for k in range(72):
        f_k = kepler_unit_curve(t, p, ecc, w_rad, BJD_J2017_5 + (k / 72.0) * p)
        kw, sw, _, _, _ = fit_wls_linear(y, raw_w, inst_idx, n_inst, f_k)
        raw_max_abs_k = max(raw_max_abs_k, abs(kw))
        raw_max_k3s = max(raw_max_k3s, abs(kw) + 3.0 * sw)

    # 5b. 5-sigma period window (11 uniform periods across P +/- 5 sigma_P) x 72 phases WLS scan
    p_win_min = p - 5.0 * p_err
    p_win_max = p + 5.0 * p_err
    p_win_max_abs_k = 0.0
    p_win_max_k3s = 0.0
    for pi_idx in range(11):
        pi = p_win_min + (p_win_max - p_win_min) * (pi_idx / 10.0)
        for k in range(72):
            f_k = kepler_unit_curve(t, pi, ecc, w_rad, BJD_J2017_5 + (k / 72.0) * pi)
            kw, sw, _, _, _ = fit_wls_linear(y, eff_w, inst_idx, n_inst, f_k)
            p_win_max_abs_k = max(p_win_max_abs_k, abs(kw))
            p_win_max_k3s = max(p_win_max_k3s, abs(kw) + 3.0 * sw)

    # 6. 72/72 Injection-recovery at K_inj = K1(m2_lower, i +/- 3 sigma)
    rec_k: list[float] = []
    rec_err: list[float] = []
    rec_dchi2: list[float] = []
    rec_5s = 0
    rec_100s = 0
    rec_1pct = 0
    for k in range(72):
        f_k = kepler_unit_curve(t, p, ecc, w_rad, BJD_J2017_5 + (k / 72.0) * p)
        y_inj = [yi + k_inj * fi for yi, fi in zip(y, f_k)]
        kw, _, _, chi2_w, chi2_0w = fit_wls_linear(y_inj, eff_w, inst_idx, n_inst, f_k)
        dchi2 = chi2_0w - chi2_w
        snr = math.sqrt(max(dchi2, 0.0))
        rec_k.append(kw)
        rec_err.append(abs(kw - k_inj))
        rec_dchi2.append(dchi2)
        if snr >= 5.0:
            rec_5s += 1
        if snr >= 100.0:
            rec_100s += 1
        if abs(kw - k_inj) / k_inj <= 0.01:
            rec_1pct += 1

    worst_idx = min(range(72), key=rec_dchi2.__getitem__)
    f_w = kepler_unit_curve(t, p, ecc, w_rad, BJD_J2017_5 + (worst_idx / 72.0) * p)
    y_inj_w = [yi + k_inj * fi for yi, fi in zip(y, f_w)]
    mle_null_inj = fit_profile_jitter_mle(y_inj_w, err2, inst_idx, n_inst, f_w, fix_k=0.0)
    mle_fit_inj = fit_profile_jitter_mle(y_inj_w, err2, inst_idx, n_inst, f_w, fix_k=None)
    worst_dlnl = mle_fit_inj["lnL"] - mle_null_inj["lnL"]

    # 7. Extreme Roche eccentricity stress test (e = 0.925, 12 omega x 72 phases = 864 trials)
    e_roche = 0.9250
    k1_roche = kepler_k1_ms(p, m1, m2_lo, e_roche, sini_3s)
    roche_pass = 0
    roche_max_k = 0.0
    roche_max_k3s = 0.0
    roche_min_snr = math.inf
    for wi in range(12):
        om = math.radians(wi * 30.0)
        for k in range(72):
            f_k = kepler_unit_curve(t, p, e_roche, om, BJD_J2017_5 + (k / 72.0) * p)
            kw_r, sw_r, _, _, _ = fit_wls_linear(y, eff_w, inst_idx, n_inst, f_k)
            roche_max_k = max(roche_max_k, abs(kw_r))
            roche_max_k3s = max(roche_max_k3s, abs(kw_r) + 3.0 * sw_r)
            y_ir = [yi + k1_roche * fi for yi, fi in zip(y, f_k)]
            _, _, _, chi2_ir, chi2_0ir = fit_wls_linear(y_ir, eff_w, inst_idx, n_inst, f_k)
            snr_ir = math.sqrt(max(chi2_0ir - chi2_ir, 0.0))
            roche_min_snr = min(roche_min_snr, snr_ir)
            if snr_ir >= 5.0:
                roche_pass += 1

    # 8. 3-sigma companion mass upper limit (at published P, e, sin i_3s)
    m2_lim_mjup = (
        max_k3s_mle
        * math.sqrt(1.0 - ecc * ecc)
        * (m1 ** (2.0 / 3.0))
        * ((p / 365.25) ** (1.0 / 3.0))
        / (K1_PREF * sini_3s)
    )

    # Print recomputed summary
    print("=== TOI-1416 Recomputed Verification (stdlib-only from deeg2023_toi1416_205rv.csv) ===")
    print(f"Dataset: N={len(t)}, instruments={inst_names}, span={t_max - t_min:.4f} d, max_phase_gap={max_gap:.6f}")
    print(f"K1_3sigma prediction: {k_inj:.2f} m/s (nominal {k1_preds['nom_m2_nom_i']:.2f} m/s)")
    print(
        f"Exact DR4 ephemeris (MLE): exact_w K={exact_results['exact_w']['K_fit_mle_ms']:+.4f} "
        f"+/- {exact_results['exact_w']['sig_K_mle_ms']:.4f} m/s (forced dlnL_rej={exact_results['exact_w']['forced_K_dlnL_rej']:.2f}); "
        f"exact_w180 K={exact_results['exact_w180']['K_fit_mle_ms']:+.4f} +/- {exact_results['exact_w180']['sig_K_mle_ms']:.4f} m/s"
    )
    print(
        f"72-phase WLS scan: max|K|={max_abs_k_wls:.4f} m/s, max(|K|+3sig)={max_k3s_wls:.4f} m/s, max_dchi2={max_dchi2_wls:.4f}"
    )
    print(
        f"72-phase profile-MLE scan: max|K|={max_abs_k_mle:.4f} m/s, max(|K|+3sig)={max_k3s_mle:.4f} m/s, "
        f"best phase={best_mle['phase']:.4f} (dlnL={best_mle['dlnL']:.4f})"
    )
    print(
        f"Free-(w,T0) 24x72 scan: max|K|={max_abs_k_free:.4f} m/s, max(|K|+3sig)={max_k3s_free:.4f} m/s, "
        f"best dchi2={best_free['dchi2']:.4f}"
    )
    print(
        f"Circular sinusoid (eig_max sigma): K={k_circ:.4f} +/- {sig_circ_eigmax:.4f} m/s, "
        f"K+3sig={k3s_circ:.4f} m/s"
    )
    print(
        f"After TOI-1416 b subtraction (P_b={P_TOI1416_B_D} d): K_b={k_b:.4f} m/s, "
        f"max|K|={sub_b_max_abs_k:.4f} m/s, max(|K|+3sig)={sub_b_max_k3s:.4f} m/s"
    )
    print(
        f"5-sigma period window [{p_win_min:.6f}, {p_win_max:.6f}] d (11x72 WLS): "
        f"max|K|={p_win_max_abs_k:.4f} m/s, max(|K|+3sig)={p_win_max_k3s:.4f} m/s"
    )
    print(
        f"Injection-recovery (72 phases): >=5sig={rec_5s}/72, >=100sig={rec_100s}/72, within_1pct={rec_1pct}/72, "
        f"max_rel_err={100.0 * max(rec_err) / k_inj:.4f}%, SNR=[{math.sqrt(min(rec_dchi2)):.1f}, {math.sqrt(max(rec_dchi2)):.1f}], "
        f"worst profile-MLE dlnL={worst_dlnl:.2f}"
    )
    print(
        f"Roche e={e_roche:.3f} (864 trials): K1={k1_roche:.2f} m/s, real max(|K|+3sig)={roche_max_k3s:.2f} m/s, "
        f"recovered={roche_pass}/864, min_SNR={roche_min_snr:.1f}"
    )
    print(f"3-sigma upper limit: M2 < {m2_lim_mjup:.6f} MJup (rounded: {m2_lim_mjup:.3f} MJup)")

    # Assert agreement with stored reference JSON
    ref = json.loads(REF_JSON_PATH.read_text(encoding="utf-8"))
    for key, val in DR4_LIVE.items():
        if isinstance(val, str):
            assert ref["dr4_live"][key] == val, f"dr4_live.{key} mismatch"
        else:
            assert_close(f"dr4_live.{key}", val, ref["dr4_live"][key], 1e-12)
    for key, val in k1_preds.items():
        assert_close(f"k1_predictions_ms.{key}", val, ref["k1_predictions_ms"][key], 1e-6)

    assert ref["rv_dataset"]["source"] == "Deeg et al. (2023), A&A 677, A12, VizieR J/A+A/677/A12/allrv"
    assert ref["rv_dataset"]["n_total"] == len(t)
    assert_close("rv_dataset.span_d", t_max - t_min, ref["rv_dataset"]["span_d"], 1e-6)
    assert_close("rv_dataset.bjd_min", t_min, ref["rv_dataset"]["bjd_min"], 1e-6)
    assert_close("rv_dataset.bjd_max", t_max, ref["rv_dataset"]["bjd_max"], 1e-6)
    assert_close("rv_dataset.max_phase_gap", max_gap, ref["rv_dataset"]["max_phase_gap"], 1e-9)
    for nm, stats_d in inst_summary.items():
        r_inst = ref["rv_dataset"]["instruments"][nm]
        assert stats_d["n"] == r_inst["n"], f"count mismatch for {nm}"
        for fkey in ("span_d", "rms_ms", "median_err_ms", "min_ms", "max_ms"):
            assert_close(f"instruments.{nm}.{fkey}", stats_d[fkey], r_inst[fkey], 1e-6)
    for j, nm in enumerate(inst_names):
        assert_close(f"null_mle_jitters_ms.{nm}", null_mle["jitters_ms"][j], ref["rv_dataset"]["null_mle_jitters_ms"][nm], 1e-3)
        assert_close(f"null_mle_gammas_ms.{nm}", null_mle["gammas_ms"][j], ref["rv_dataset"]["null_mle_gammas_ms"][nm], 1e-3)

    for label in ("exact_w", "exact_w180"):
        for fkey, tol in (
            ("K_fit_mle_ms", 1e-3),
            ("sig_K_mle_ms", 1e-3),
            ("dlnL_vs_null", 1e-3),
            ("forced_K_dlnL_rej", 1e-2),
            ("K_wls_ms", 1e-3),
            ("sig_K_wls_ms", 1e-3),
            ("z_rej_fixed_jitter", 1e-1),
        ):
            assert_close(f"exact_gaia_ephemeris_fits.{label}.{fkey}", exact_results[label][fkey], ref["exact_gaia_ephemeris_fits"][label][fkey], tol)

    assert_close("phase_scan_72_wls.max_absK_ms", max_abs_k_wls, ref["phase_scan_72_wls"]["max_absK_ms"], 1e-3)
    assert_close("phase_scan_72_wls.max_K_ms", max_k_wls, ref["phase_scan_72_wls"]["max_K_ms"], 1e-3)
    assert_close("phase_scan_72_wls.max_absK_plus_3sig_ms", max_k3s_wls, ref["phase_scan_72_wls"]["max_absK_plus_3sig_ms"], 1e-3)
    assert_close("phase_scan_72_wls.max_dchi2", max_dchi2_wls, ref["phase_scan_72_wls"]["max_dchi2"], 1e-3)

    assert_close("phase_scan_72_mle.max_absK_ms", max_abs_k_mle, ref["phase_scan_72_mle"]["max_absK_ms"], 1e-3)
    assert_close("phase_scan_72_mle.sig_min_ms", sig_min_mle, ref["phase_scan_72_mle"]["sig_min_ms"], 1e-3)
    assert_close("phase_scan_72_mle.sig_max_ms", sig_max_mle, ref["phase_scan_72_mle"]["sig_max_ms"], 1e-3)
    assert_close("phase_scan_72_mle.max_absK_plus_3sig_ms", max_k3s_mle, ref["phase_scan_72_mle"]["max_absK_plus_3sig_ms"], 1e-3)
    assert_close("phase_scan_72_mle.best.phase", best_mle["phase"], ref["phase_scan_72_mle"]["best"]["phase"], 1e-9)
    assert_close("phase_scan_72_mle.best.K_ms", best_mle["K_ms"], ref["phase_scan_72_mle"]["best"]["K_ms"], 1e-3)
    assert_close("phase_scan_72_mle.best.absK_ms", best_mle["absK_ms"], ref["phase_scan_72_mle"]["best"]["absK_ms"], 1e-3)
    assert_close("phase_scan_72_mle.best.sig_ms", best_mle["sig_ms"], ref["phase_scan_72_mle"]["best"]["sig_ms"], 1e-3)
    assert_close(
        "phase_scan_72_mle.best.K_plus_3sig_ms",
        best_mle["K_ms"] + 3.0 * best_mle["sig_ms"],
        ref["phase_scan_72_mle"]["best"]["K_plus_3sig_ms"],
        1e-3,
    )
    assert_close(
        "phase_scan_72_mle.best.absK_plus_3sig_ms",
        best_mle["absK_plus_3sig_ms"],
        ref["phase_scan_72_mle"]["best"]["absK_plus_3sig_ms"],
        1e-3,
    )
    assert_close("phase_scan_72_mle.best.dlnL", best_mle["dlnL"], ref["phase_scan_72_mle"]["best"]["dlnL"], 1e-3)

    assert_close("free_w_t0_24x72.max_absK_ms", max_abs_k_free, ref["free_w_t0_24x72"]["max_absK_ms"], 1e-3)
    assert_close("free_w_t0_24x72.max_absK_plus_3sig_ms", max_k3s_free, ref["free_w_t0_24x72"]["max_absK_plus_3sig_ms"], 1e-3)
    assert_close("free_w_t0_24x72.best.w_deg", best_free["w_deg"], ref["free_w_t0_24x72"]["best"]["w_deg"], 1e-9)
    assert_close("free_w_t0_24x72.best.phase", best_free["phase"], ref["free_w_t0_24x72"]["best"]["phase"], 1e-9)
    assert_close("free_w_t0_24x72.best.K_ms", best_free["K_ms"], ref["free_w_t0_24x72"]["best"]["K_ms"], 1e-3)
    assert_close("free_w_t0_24x72.best.sig_ms", best_free["sig_ms"], ref["free_w_t0_24x72"]["best"]["sig_ms"], 1e-3)
    assert_close("free_w_t0_24x72.best.dchi2", best_free["dchi2"], ref["free_w_t0_24x72"]["best"]["dchi2"], 1e-3)

    assert_close("circular_sinusoid.K_ms", k_circ, ref["circular_sinusoid"]["K_ms"], 1e-3)
    assert_close("circular_sinusoid.sig_ms", sig_circ_eigmax, ref["circular_sinusoid"]["sig_ms"], 1e-3)
    assert_close("circular_sinusoid.K_plus_3sig_ms", k3s_circ, ref["circular_sinusoid"]["K_plus_3sig_ms"], 1e-3)

    assert_close("after_toi1416b_sub.K_b_ms", k_b, ref["after_toi1416b_sub"]["K_b_ms"], 1e-3)
    assert_close("after_toi1416b_sub.max_absK_ms", sub_b_max_abs_k, ref["after_toi1416b_sub"]["max_absK_ms"], 1e-3)
    assert_close("after_toi1416b_sub.max_absK_plus_3sig_ms", sub_b_max_k3s, ref["after_toi1416b_sub"]["max_absK_plus_3sig_ms"], 1e-3)

    assert_close("raw_errors_no_jitter_72.max_absK_ms", raw_max_abs_k, ref["raw_errors_no_jitter_72"]["max_absK_ms"], 1e-3)
    assert_close("raw_errors_no_jitter_72.max_absK_plus_3sig_ms", raw_max_k3s, ref["raw_errors_no_jitter_72"]["max_absK_plus_3sig_ms"], 1e-3)

    assert_close("period_window_5sig_x_72.p_min", p_win_min, ref["period_window_5sig_x_72"]["p_min"], 1e-9)
    assert_close("period_window_5sig_x_72.p_max", p_win_max, ref["period_window_5sig_x_72"]["p_max"], 1e-9)
    assert_close("period_window_5sig_x_72.max_absK_ms", p_win_max_abs_k, ref["period_window_5sig_x_72"]["max_absK_ms"], 1e-3)
    assert_close("period_window_5sig_x_72.max_absK_plus_3sig_ms", p_win_max_k3s, ref["period_window_5sig_x_72"]["max_absK_plus_3sig_ms"], 1e-3)

    r_inj = ref["injection_recovery_72"]
    assert rec_5s == r_inj["recovered_ge_5sig"] == 72
    assert rec_100s == r_inj["recovered_ge_100sig"] == 72
    assert rec_1pct == r_inj["recovered_within_1pct"] == 72
    assert_close("injection_recovery_72.K_inj_ms", k_inj, r_inj["K_inj_ms"], 1e-6)
    assert_close("injection_recovery_72.K_rec_min_ms", min(rec_k), r_inj["K_rec_min_ms"], 1e-3)
    assert_close("injection_recovery_72.K_rec_max_ms", max(rec_k), r_inj["K_rec_max_ms"], 1e-3)
    assert_close("injection_recovery_72.K_rec_median_ms", statistics.median(rec_k), r_inj["K_rec_median_ms"], 1e-3)
    assert_close("injection_recovery_72.max_abs_err_ms", max(rec_err), r_inj["max_abs_err_ms"], 1e-3)
    assert_close("injection_recovery_72.max_rel_err_pct", 100.0 * max(rec_err) / k_inj, r_inj["max_rel_err_pct"], 1e-4)
    assert_close("injection_recovery_72.dchi2_min", min(rec_dchi2), r_inj["dchi2_min"], 1e1)
    assert_close("injection_recovery_72.dchi2_max", max(rec_dchi2), r_inj["dchi2_max"], 1e1)
    assert_close("injection_recovery_72.snr_min", math.sqrt(min(rec_dchi2)), r_inj["snr_min"], 1e-1)
    assert_close("injection_recovery_72.snr_max", math.sqrt(max(rec_dchi2)), r_inj["snr_max"], 1e-1)
    assert_close("injection_recovery_72.worst_phase_profile_mle_dlnL", worst_dlnl, r_inj["worst_phase_profile_mle_dlnL"], 1e-1)

    r_roche = ref["roche_extreme_e0925"]
    assert_close("roche_extreme_e0925.e", e_roche, r_roche["e"], 1e-9)
    assert roche_pass == r_roche["recovered_ge_5sig_of_864"] == 864
    assert_close("roche_extreme_e0925.K1_inj_ms", k1_roche, r_roche["K1_inj_ms"], 1e-3)
    assert_close("roche_extreme_e0925.max_absK_real_ms", roche_max_k, r_roche["max_absK_real_ms"], 1e-3)
    assert_close("roche_extreme_e0925.max_absK_plus_3sig_real_ms", roche_max_k3s, r_roche["max_absK_plus_3sig_real_ms"], 1e-3)
    assert_close("roche_extreme_e0925.min_snr", roche_min_snr, r_roche["min_snr"], 1e-1)

    assert_close("m2_upper_limit_3sig_mjup", m2_lim_mjup, ref["m2_upper_limit_3sig_mjup"], 1e-5)

    print("PASS: all recomputed TOI-1416 metrics match toi1416_rv_test_results.json.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
