"""Reproducible verification of archival ground-based RVs for HD 9540 and HIP 14614 (HD 19518).

Inputs (public VizieR exports, bundled alongside this script):
  - hd9540_hires_34.csv    : Rosenthal et al. (2021), ApJS 255, 8 (VizieR J/ApJS/255/8/table6, CPS=9540a)
  - hip14614_harps_35.csv  : Trifonov et al. (2020), A&A 636, A74 (VizieR J/A+A/636/A74/rvbank, Name=HD19518)

Also checks linear FWHMDRS / dLW activity decorrelation on HARPS-03 (pre-2015 fiber)
and HARPS-15 (post-2015 fiber) for HD 19518 (HIP 14614).
Usage: python verify_archival_ground_rvs.py
"""
from __future__ import annotations

import csv
import json
import math
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent

# Pinned Gaia DR4 orbital & 3-sigma floor predictions (gaia-dr4-rv-vet v0.1.8)
TARGETS = {
    "HD 9540": {
        "source_id": "5038817840251308288",
        "period_d": 4.545631570513515,
        "ecc": 0.66153,
        "omega_deg": 7.263,
        "k1_3sig_ms": 7215.375,
    },
    "HIP 14614": {
        "source_id": "31251045334952960",
        "period_d": 29.2167152343,
        "ecc": 0.235148,
        "omega_deg": 127.965,
        "k1_3sig_ms": 1940.205,
    },
}
HARPS_FIBER_SPLIT_BJD = 2457174.5  # May 2015 HARPS fiber upgrade


def load_csv(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8") as f:
        return list(csv.DictReader(f))


def solve_kepler(ma: np.ndarray, ecc: float) -> np.ndarray:
    ma = np.mod(ma, 2.0 * np.pi)
    ea = np.where(
        ecc > 0.8,
        np.where(ma < np.pi, np.minimum(ma + 0.85 * ecc, np.pi), np.maximum(ma - 0.85 * ecc, np.pi)),
        ma,
    )
    for _ in range(30):
        step = (ea - ecc * np.sin(ea) - ma) / (1.0 - ecc * np.cos(ea))
        ea = ea - step
        if float(np.max(np.abs(step))) < 1e-12:
            break
    return ea


def kepler_basis(t_bjd: np.ndarray, period_d: float, ecc: float, omega_deg: float, f0: float) -> np.ndarray:
    ma = 2.0 * np.pi * ((t_bjd - t_bjd[0]) / period_d - f0)
    ea = solve_kepler(ma, ecc)
    nu = 2.0 * np.arctan2(np.sqrt(1.0 + ecc) * np.sin(0.5 * ea), np.sqrt(1.0 - ecc) * np.cos(0.5 * ea))
    om = math.radians(omega_deg)
    return np.cos(nu + om) + ecc * math.cos(om)


def ols_fit(X: np.ndarray, y: np.ndarray) -> tuple[np.ndarray, np.ndarray, np.ndarray, float]:
    cov_u = np.linalg.inv(X.T @ X)
    beta = cov_u @ (X.T @ y)
    res = y - X @ beta
    s2 = float(np.sum(res * res)) / (len(y) - X.shape[1])
    return beta, np.sqrt(np.diag(s2 * cov_u)), res, math.sqrt(s2)


def wls_fit(X: np.ndarray, y: np.ndarray, sig: np.ndarray) -> tuple[np.ndarray, np.ndarray, np.ndarray, float]:
    w = 1.0 / (sig * sig)
    cov = np.linalg.inv((X.T * w) @ X)
    beta = cov @ ((X.T * w) @ y)
    res = y - X @ beta
    chi2 = float(np.sum(w * res * res))
    return beta, np.sqrt(np.diag(cov)), res, chi2


def scan_72_ols(t: np.ndarray, y: np.ndarray, X0: np.ndarray, P: float, e: float, om: float) -> dict[str, float]:
    max_k, best_se, max_k3 = 0.0, 0.0, 0.0
    for g in range(72):
        X = np.column_stack([X0, kepler_basis(t, P, e, om, g / 72.0)])
        b, se, _, _ = ols_fit(X, y)
        if abs(float(b[-1])) > max_k:
            max_k, best_se = abs(float(b[-1])), float(se[-1])
        max_k3 = max(max_k3, abs(float(b[-1])) + 3.0 * float(se[-1]))
    return {"max_abs_k_ms": round(max_k, 2), "err_at_max_ms": round(best_se, 2), "max_k_plus_3sig_ms": round(max_k3, 2)}


def scan_72_wls(t: np.ndarray, y: np.ndarray, sig: np.ndarray, X0: np.ndarray, P: float, e: float, om: float) -> dict[str, float]:
    max_k, best_se, max_k3 = 0.0, 0.0, 0.0
    for g in range(72):
        X = np.column_stack([X0, kepler_basis(t, P, e, om, g / 72.0)])
        b, se, _, _ = wls_fit(X, y, sig)
        if abs(float(b[-1])) > max_k:
            max_k, best_se = abs(float(b[-1])), float(se[-1])
        max_k3 = max(max_k3, abs(float(b[-1])) + 3.0 * float(se[-1]))
    return {"max_abs_k_ms": round(max_k, 2), "err_at_max_ms": round(best_se, 2), "max_k_plus_3sig_ms": round(max_k3, 2)}


def pearson_r(a: np.ndarray, b: np.ndarray) -> float | None:
    if float(np.std(a)) == 0.0 or float(np.std(b)) == 0.0:
        return None
    return round(float(np.corrcoef(a, b)[0, 1]), 4)


def main() -> None:
    # --- 1. HD 9540 (Rosenthal+21, Keck/HIRES) ---
    hd9_rows = load_csv(HERE / "hd9540_hires_34.csv")
    cfg9 = TARGETS["HD 9540"]
    t9 = np.array([float(r["bjd"]) for r in hd9_rows])
    y9 = np.array([float(r["rv_ms"]) for r in hd9_rows])
    e9 = np.array([float(r["rv_err_ms"]) for r in hd9_rows])
    is_j9 = np.array([1.0 if r["inst"] == "j" else 0.0 for r in hd9_rows])
    is_k9 = 1.0 - is_j9
    t9_yr = (t9 - t9[0]) / 365.25
    X0_9 = np.column_stack([is_k9, is_j9])
    X0_9_sl = np.column_stack([is_k9, is_j9, t9_yr])

    # Empirical null jitter so chi2_red == 1
    jit9 = 0.0
    for jt in np.linspace(0.0, 20.0, 2001):
        _, _, _, c2 = wls_fit(X0_9, y9, np.sqrt(e9 * e9 + jt * jt))
        if c2 <= len(y9) - 2:
            jit9 = float(jt)
            break
    sig9_jit = np.sqrt(e9 * e9 + jit9 * jit9)

    s9_ols = scan_72_ols(t9, y9, X0_9, cfg9["period_d"], cfg9["ecc"], cfg9["omega_deg"])
    s9_wls_jit = scan_72_wls(t9, y9, sig9_jit, X0_9, cfg9["period_d"], cfg9["ecc"], cfg9["omega_deg"])
    s9_wls_circ = scan_72_wls(t9, y9, sig9_jit, X0_9, cfg9["period_d"], 0.0, 0.0)
    s9_ols_sl = scan_72_ols(t9, y9, X0_9_sl, cfg9["period_d"], cfg9["ecc"], cfg9["omega_deg"])
    b_sl9, se_sl9, _, rmse_sl9 = ols_fit(X0_9_sl, y9)

    rec9 = 0
    for g in range(72):
        basis = kepler_basis(t9, cfg9["period_d"], cfg9["ecc"], cfg9["omega_deg"], g / 72.0)
        y_inj = y9 + cfg9["k1_3sig_ms"] * basis
        b, se, _, _ = wls_fit(np.column_stack([X0_9, basis]), y_inj, sig9_jit)
        if abs(float(b[2]) - cfg9["k1_3sig_ms"]) / cfg9["k1_3sig_ms"] < 0.01 and float(b[2]) / float(se[2]) >= 5.0:
            rec9 += 1

    has_s = np.array([r["s_value"] != "" for r in hd9_rows])
    sval9 = np.array([float(r["s_value"]) if r["s_value"] else 0.0 for r in hd9_rows])
    tj_yr = (t9[has_s] - t9[has_s][0]) / 365.25
    yj = y9[has_s]
    sj = sval9[has_s] - sval9[has_s].mean()
    bj_t, sej_t, _, rmsej_t = ols_fit(np.column_stack([np.ones_like(tj_yr), tj_yr]), yj)
    bj_ts, sej_ts, _, rmsej_ts = ols_fit(np.column_stack([np.ones_like(tj_yr), tj_yr, sj]), yj)

    hd9_out = {
        "n_rvs": len(hd9_rows),
        "n_pre_2004_k": int(is_k9.sum()),
        "n_post_2004_j": int(is_j9.sum()),
        "span_yr": round(float((t9.max() - t9.min()) / 365.25), 2),
        "k1_3sig_pred_ms": cfg9["k1_3sig_ms"],
        "null_emp_jitter_ms": round(jit9, 2),
        "scan_kj_ols_dr4": s9_ols,
        "ratio_ols": round(cfg9["k1_3sig_ms"] / s9_ols["max_k_plus_3sig_ms"], 1),
        "scan_kj_wls_jit_dr4": s9_wls_jit,
        "ratio_wls_jit": round(cfg9["k1_3sig_ms"] / s9_wls_jit["max_k_plus_3sig_ms"], 1),
        "scan_kj_wls_jit_circ": s9_wls_circ,
        "scan_kj_slope_ols_dr4": s9_ols_sl,
        "ols_slope_ms_yr": round(float(b_sl9[2]), 3),
        "ols_slope_err_ms_yr": round(float(se_sl9[2]), 3),
        "ols_slope_sigma": round(float(b_sl9[2] / se_sl9[2]), 2),
        "ols_slope_resid_std_ms": round(rmse_sl9, 2),
        "hires_j_sval_r_rv_s": pearson_r(yj, sval9[has_s]),
        "hires_j_sval_r_s_t": pearson_r(sval9[has_s], tj_yr),
        "hires_j_sval_decorr": {
            "n": int(has_s.sum()),
            "time_only": {
                "slope_ms_yr": round(float(bj_t[1]), 3),
                "slope_err_ms_yr": round(float(sej_t[1]), 3),
                "sigma": round(float(bj_t[1] / sej_t[1]), 2),
                "resid_std_ms": round(rmsej_t, 2),
            },
            "time_plus_sval": {
                "slope_ms_yr": round(float(bj_ts[1]), 3),
                "slope_err_ms_yr": round(float(sej_ts[1]), 3),
                "sigma": round(float(bj_ts[1] / sej_ts[1]), 2),
                "resid_std_ms": round(rmsej_ts, 2),
            },
        },
        "injection_recovery_72": rec9,
    }

    # --- 2. HIP 14614 / HD 19518 (Trifonov+20, HARPS RVBank) ---
    h14_rows = load_csv(HERE / "hip14614_harps_35.csv")
    cfg14 = TARGETS["HIP 14614"]
    t14 = np.array([float(r["bjd"]) for r in h14_rows])
    y14 = np.array([float(r["drv_mlc_nzp_ms"]) for r in h14_rows])
    fwhm14 = np.array([float(r["fwhm_drs_kms"]) for r in h14_rows])
    dlw14 = np.array([float(r["dlw"]) for r in h14_rows])
    bis14 = np.array([float(r["bis_ms"]) for r in h14_rows])
    crx14 = np.array([float(r["crx_ms"]) for r in h14_rows])
    is_post = (t14 >= HARPS_FIBER_SPLIT_BJD).astype(float)
    is_pre = 1.0 - is_post
    m03 = is_pre == 1.0
    m15 = is_post == 1.0
    t14_c = (t14 - t14.mean()) / 365.25

    X0_fib = np.column_stack([is_pre, is_post])
    X0_fib_csl = np.column_stack([is_pre, is_post, t14_c])
    X0_fib_psl = np.column_stack([is_pre, is_post, is_pre * t14_c, is_post * t14_c])

    s14_noslope = scan_72_ols(t14, y14, X0_fib, cfg14["period_d"], cfg14["ecc"], cfg14["omega_deg"])
    s14_csl = scan_72_ols(t14, y14, X0_fib_csl, cfg14["period_d"], cfg14["ecc"], cfg14["omega_deg"])
    s14_psl = scan_72_ols(t14, y14, X0_fib_psl, cfg14["period_d"], cfg14["ecc"], cfg14["omega_deg"])
    s14_circ = scan_72_ols(t14, y14, X0_fib_csl, cfg14["period_d"], 0.0, 0.0)

    rec14 = 0
    for g in range(72):
        basis = kepler_basis(t14, cfg14["period_d"], cfg14["ecc"], cfg14["omega_deg"], g / 72.0)
        y_inj = y14 + cfg14["k1_3sig_ms"] * basis
        b, se, _, _ = ols_fit(np.column_stack([X0_fib, basis]), y_inj)
        if abs(float(b[2]) - cfg14["k1_3sig_ms"]) / cfg14["k1_3sig_ms"] < 0.02 and float(b[2]) / float(se[2]) >= 5.0:
            rec14 += 1

    def fiber_activity(mask: np.ndarray) -> dict:
        ty = (t14[mask] - t14[mask][0]) / 365.25
        yy = y14[mask]
        ff = (fwhm14[mask] - fwhm14[mask].mean()) * 1000.0
        dd = dlw14[mask] - dlw14[mask].mean()
        out = {
            "n": int(mask.sum()),
            "span_yr": round(float(ty.max()), 2),
            "r_rv_time": pearson_r(yy, ty),
            "r_rv_fwhmdrs": pearson_r(yy, fwhm14[mask]),
            "r_rv_dlw": pearson_r(yy, dlw14[mask]),
            "r_rv_bis": pearson_r(yy, bis14[mask]),
            "r_rv_crx": pearson_r(yy, crx14[mask]),
            "r_fwhmdrs_time": pearson_r(fwhm14[mask], ty),
            "r_dlw_time": pearson_r(dlw14[mask], ty),
            "r_fwhmdrs_dlw": pearson_r(fwhm14[mask], dlw14[mask]),
            "models": {},
        }
        for key, X in (
            ("time_only", np.column_stack([np.ones_like(ty), ty])),
            ("time_plus_fwhmdrs", np.column_stack([np.ones_like(ty), ty, ff])),
            ("time_plus_dlw", np.column_stack([np.ones_like(ty), ty, dd])),
            ("time_plus_fwhmdrs_dlw", np.column_stack([np.ones_like(ty), ty, ff, dd])),
        ):
            b, se, _, rmse = ols_fit(X, yy)
            out["models"][key] = {
                "slope_ms_yr": round(float(b[1]), 3),
                "slope_err_ms_yr": round(float(se[1]), 3),
                "sigma": round(float(b[1] / se[1]), 2),
                "resid_std_ms": round(rmse, 3),
            }
        # Sequential 2-step check (shows collinearity when r(FWHM, t) is large)
        _, _, res_f, _ = ols_fit(np.column_stack([np.ones_like(ty), ff]), yy)
        b2, se2, _, rmse2 = ols_fit(np.column_stack([np.ones_like(ty), ty]), res_f)
        out["models"]["two_step_fwhm_then_time"] = {
            "slope_ms_yr": round(float(b2[1]), 3),
            "slope_err_ms_yr": round(float(se2[1]), 3),
            "sigma": round(float(b2[1] / se2[1]), 2),
            "resid_std_ms": round(rmse2, 3),
        }
        return out

    m03_nodlw = m03 & (dlw14 < 20.0)
    h14_out = {
        "n_rvs": len(h14_rows),
        "n_harps03": int(m03.sum()),
        "n_harps15": int(m15.sum()),
        "k1_3sig_pred_ms": cfg14["k1_3sig_ms"],
        "scan_fib_no_slope_dr4": s14_noslope,
        "ratio_fib_no_slope": round(cfg14["k1_3sig_ms"] / s14_noslope["max_k_plus_3sig_ms"], 1),
        "scan_fib_common_slope_dr4": s14_csl,
        "ratio_fib_common_slope": round(cfg14["k1_3sig_ms"] / s14_csl["max_k_plus_3sig_ms"], 1),
        "scan_fib_per_fiber_slope_dr4": s14_psl,
        "ratio_fib_per_fiber_slope": round(cfg14["k1_3sig_ms"] / s14_psl["max_k_plus_3sig_ms"], 1),
        "scan_fib_common_slope_circ": s14_circ,
        "injection_recovery_post_split_72": rec14,
        "harps03_activity": fiber_activity(m03),
        "harps03_excl_dlw_outlier": fiber_activity(m03_nodlw),
        "harps15_activity": fiber_activity(m15),
    }

    res = {"hd9540_hires_34": hd9_out, "hip14614_harps_35": h14_out}
    (HERE / "archival_ground_rv_results.json").write_text(json.dumps(res, indent=2), encoding="utf-8")
    print(json.dumps(res, indent=2))


if __name__ == "__main__":
    main()
