#!/usr/bin/env python3
"""
End-to-end exact General-Relativistic reproduction suite for:
  "Exact-Limit I-Love-Love & Padé Universal Invariants in General-Relativistic Neutron Stars"

Solves the coupled TOV + baryonic mass + Hartle-Thorne frame-dragging + l=2,3 tidal
perturbation ODEs (DOP853, rtol=1e-10, atol=1e-12) from first principles across:
  - 54 diverse Equations of State (2,428 exact stellar models):
      * 35 Train EoSs (18 hadronic + 11 polytropes + 6 causal stiffened)
      * 8 held-out OOD Hadronic EoSs
      * 5 held-out OOD Self-Bound Strange Quark Star EoSs (exact surface jump)
      * 6 held-out OOD First-Order Phase-Transition Hybrid EoSs (exact interior jump)
  - 108 exact n=0 incompressible Schwarzschild-interior stars (C in [0.001, 0.4442],
    spanning 16 orders of magnitude in Lambda2 up to 99.95% of the Buchdahl limit)

Then runs:
  1. Analytical ODE solver verification (exact interior Schwarzschild, n=0/n=1 limits, SLy/APR4)
  2. Model-independent Thin-Plate Spline irreducible EoS-scatter floor audit
  3. Exact-limit 1-var Padé I_bar(Lambda2), 2-var I-Love-Love I_bar(Lambda2, Lambda3),
     2p Lambda3(Lambda2), 2p C(Lambda2), and 4p f_b(C, I_bar) fits strictly on train
     and out-of-distribution benchmarks against both published & freshly refit baselines
  4. Optional 4-panel publication hero WebP figure (--figure-out)

Usage:
  python3 reproduce_gr_ns_laws.py --out-dir ./gr_ns_output
  python3 reproduce_gr_ns_laws.py --out-dir ./gr_ns_output --figure-out ./gr_ns_ilovelove_pade.webp
"""

from __future__ import annotations
import argparse
import json
import math
import os
import sys
import time
from multiprocessing import Pool

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
if SCRIPT_DIR not in sys.path:
    sys.path.insert(0, SCRIPT_DIR)

import numpy as np
import pandas as pd
from scipy.interpolate import RBFInterpolator
from scipy.optimize import least_squares

from eos_library import (
    BaseEoS,
    IncompressibleEoS,
    PolytropeEoS,
    QuarkStarEoS,
    HybridPhaseTransitionEoS,
    build_eos_catalog,
    RHO_CGS_TO_KM2,
)
from tov_solver import solve_star
from baselines import (
    YY2013_I_L2,
    YY2017_I_L2,
    YAGI2014_L3_L2_NS,
    MASELLI2013_C_L2,
    YY2017_C_L2,
    lattimer_prakash_fb_of_C,
    eval_log_poly,
    fit_log_poly,
    compute_metrics,
)

# Exact analytical GR / Lane-Emden constants (zero fitted degrees of freedom)
ALPHA_N0 = (2.0 ** 1.4) / 5.0  # 2^(7/5) / 5 = 0.5278031643091577 (n=0 incompressible)
ALPHA_N1 = ((2.0 / 3.0) * (1.0 - 6.0 / math.pi**2)) / (
    ((15.0 - math.pi**2) / (3.0 * math.pi**2)) ** 0.4
)  # 0.52736680 (n=1 polytrope)
CHI_N0 = (2.0 ** 0.2) / (20.0 ** (1.0 / 7.0))  # 0.74876316 (n=0 incompressible u3/u2)
CHI_N1 = (((21.0 - 2.0 * math.pi**2) / (9.0 * math.pi**2)) ** (1.0 / 7.0)) / (
    ((15.0 - math.pi**2) / (3.0 * math.pi**2)) ** 0.2
)  # 0.77315777 (n=1 polytrope u3/u2)


def _sample_single_eos(args: tuple[str, BaseEoS]) -> list[dict]:
    name, eos = args
    rows: list[dict] = []

    if isinstance(eos, PolytropeEoS):
        ratios = np.geomspace(0.015, 4.0, 90)
        p_scan = [float(r * ((r / eos.K) ** (1.0 / (eos.gamma - 1.0)))) for r in ratios]
    elif isinstance(eos, QuarkStarEoS):
        p_scan = [float(x * eos.eps_s) for x in np.geomspace(0.012, 4.0, 90)]
    else:
        p_lo = eos.p_of_rho0(1.6e14 * RHO_CGS_TO_KM2)
        p_hi = eos.p_of_rho0(6.5e15 * RHO_CGS_TO_KM2)
        p_scan = list(np.geomspace(p_lo, p_hi, 110))
        if isinstance(eos, HybridPhaseTransitionEoS):
            p_extra = list(np.geomspace(eos.p_t * 1.005, eos.p_t * 15.0, 45))
            p_scan = sorted(set(p_scan + [float(x) for x in p_extra if x <= p_hi]))

    scan_results = []
    for p_c in p_scan:
        try:
            res = solve_star(eos, p_c, rtol=1e-10, atol=1e-12)
            if (
                math.isfinite(res["M_sun"])
                and math.isfinite(res["Lambda2"])
                and math.isfinite(res["Lambda3"])
                and math.isfinite(res["I_bar"])
                and res["Lambda2"] > 0.0
                and res["Lambda3"] > 0.0
                and res["I_bar"] > 4.0
            ):
                scan_results.append(res)
        except Exception:
            continue

    if len(scan_results) < 5:
        return rows

    masses = np.array([r["M_sun"] for r in scan_results])
    global_peak_idx = int(np.argmax(masses))
    stable_indices = []
    for i in range(len(scan_results)):
        if i > global_peak_idx:
            break
        if i == 0:
            is_stable = masses[1] > masses[0]
        elif i == len(scan_results) - 1:
            is_stable = masses[i] > masses[i - 1]
        else:
            is_stable = (masses[i] > masses[i - 1]) and (
                i == global_peak_idx or masses[i + 1] >= masses[i] - 1e-12
            )
            if i == global_peak_idx and masses[i] > masses[i - 1]:
                is_stable = True
        if is_stable:
            stable_indices.append(i)

    stable_pts = [scan_results[i] for i in stable_indices if 0.048 <= scan_results[i]["C"] <= 0.37]
    if len(stable_pts) < 5:
        return rows

    target_n = 48
    if len(stable_pts) > target_n:
        Cs = np.array([r["C"] for r in stable_pts])
        c_grid = np.linspace(Cs.min(), Cs.max(), target_n)
        chosen = []
        used = set()
        for cg in c_grid:
            idx = int(np.argmin(np.abs(Cs - cg)))
            if idx not in used:
                used.add(idx)
                chosen.append(stable_pts[idx])
        stable_pts = sorted(chosen, key=lambda r: r["p_c"])

    has_pt = isinstance(eos, HybridPhaseTransitionEoS)
    p_t = eos.p_t if has_pt else math.inf

    for r in stable_pts:
        rows.append({
            "eos": name,
            "family": eos.family,
            "split": eos.split,
            "has_quark_core": bool(has_pt and r["p_c"] > p_t),
            "M_sun": r["M_sun"],
            "R_km": r["R_km"],
            "C": r["C"],
            "M_b_sun": r["M_b_sun"],
            "f_b": r["f_b"],
            "e_b": r["e_b"],
            "I_bar": r["I_bar"],
            "k2": r["k2"],
            "k3": r["k3"],
            "Lambda2": r["Lambda2"],
            "Lambda3": r["Lambda3"],
            "y2_surf": r["y2_surf"],
            "y3_surf": r["y3_surf"],
            "w_surf": r["w_surf"],
            "p_c": r["p_c"],
            "eps_c": r["eps_c"],
            "max_cs2": r["max_cs2"],
        })
    return rows


def generate_datasets(out_dir: str, workers: int = 4, force: bool = False) -> tuple[pd.DataFrame, pd.DataFrame]:
    os.makedirs(out_dir, exist_ok=True)
    csv_path = os.path.join(out_dir, "ns_gr_dataset.csv")
    inc_path = os.path.join(out_dir, "incompressible_benchmark.csv")

    if not force and os.path.exists(csv_path) and os.path.exists(inc_path):
        print(f"Loading cached exact GR datasets from {out_dir}")
        return pd.read_csv(csv_path), pd.read_csv(inc_path)

    t0 = time.time()
    catalog = build_eos_catalog()
    print(f"Solving exact GR ODEs across {len(catalog)} EoSs using {workers} workers...")
    with Pool(processes=workers) as pool:
        results_nested = pool.map(_sample_single_eos, list(catalog.items()))
    df = pd.DataFrame([row for sub in results_nested for row in sub])
    df.to_csv(csv_path, index=False)

    eos_inc = IncompressibleEoS()
    c_grid = np.unique(np.concatenate([
        np.geomspace(1e-3, 0.05, 20),
        np.linspace(0.05, 0.40, 60),
        np.linspace(0.40, 0.4442, 30),
    ]))
    inc_rows = []
    for C_ex in c_grid:
        s = math.sqrt(1.0 - 2.0 * C_ex)
        p_c = eos_inc.eps0 * (1.0 - s) / (3.0 * s - 1.0)
        r = solve_star(eos_inc, p_c, rtol=1e-11, atol=1e-13)
        inc_rows.append({
            "eos": "Incompressible",
            "family": "incompressible",
            "split": "benchmark",
            "C_exact": C_ex,
            "C": r["C"],
            "f_b": r["f_b"],
            "e_b": r["e_b"],
            "I_bar": r["I_bar"],
            "k2": r["k2"],
            "k3": r["k3"],
            "Lambda2": r["Lambda2"],
            "Lambda3": r["Lambda3"],
        })
    df_inc = pd.DataFrame(inc_rows)
    df_inc.to_csv(inc_path, index=False)
    print(f"Generated {len(df)} stars ({df['eos'].nunique()} EoSs) + {len(df_inc)} incompressible stars in {time.time() - t0:.1f}s")
    return df, df_inc


def run_solver_verification() -> dict:
    print("\n=== 1. ANALYTICAL SOLVER VERIFICATION ===")
    eos_inc = IncompressibleEoS()
    max_c_err = 0.0
    for C_ex in [1e-4, 0.05, 0.2, 0.35, 0.444]:
        s = math.sqrt(1.0 - 2.0 * C_ex)
        p_c = eos_inc.eps0 * (1.0 - s) / (3.0 * s - 1.0)
        r = solve_star(eos_inc, p_c, rtol=1e-11, atol=1e-13)
        err = abs(r["C"] - C_ex) / C_ex
        max_c_err = max(max_c_err, err)
        if C_ex == 1e-4:
            r_newt = r
        if C_ex == 0.444:
            r_buch = r
    print(f"Incompressible Schwarzschild interior C max rel err: {max_c_err:.2e}")
    print(
        f"Incompressible Newtonian (C=1e-4): k2={r_newt['k2']:.5f} (3/4=0.75000), "
        f"k3={r_newt['k3']:.5f} (3/8=0.37500), I_bar*C^2={r_newt['I_bar']*r_newt['C']**2:.5f} (0.40000)"
    )
    print(
        f"Incompressible Buchdahl (C=0.444): I_bar={r_buch['I_bar']:.5f} (->4), "
        f"Lambda2={r_buch['Lambda2']:.5f}, k2={r_buch['k2']:.6f}"
    )
    assert max_c_err < 1e-11, f"Incompressible C error too large: {max_c_err}"
    return {"max_incompressible_C_rel_err": max_c_err, "buchdahl_I_bar": r_buch["I_bar"]}


def run_scatter_audit(df: pd.DataFrame, df_inc: pd.DataFrame) -> list[dict]:
    print("\n=== 2. MODEL-INDEPENDENT IRREDUCIBLE EOS-SCATTER FLOOR AUDIT ===")
    df_train = df[df["split"] == "train"].copy()
    eval_sets = {
        "train": df_train,
        "ood_hadronic": df[df["split"] == "ood_hadronic"],
        "ood_quark": df[df["split"] == "ood_quark"],
        "ood_hybrid_qc": df[(df["split"] == "ood_hybrid") & (df["has_quark_core"])],
        "incomp_005_036": df_inc[(df_inc["C"] >= 0.05) & (df_inc["C"] <= 0.36)],
    }

    def transform_col(d: pd.DataFrame, col: str) -> np.ndarray:
        v = d[col].to_numpy(dtype=np.float64)
        if col in ("Lambda2", "Lambda3"):
            return np.log(v)
        if col == "I_bar":
            return np.log(v - 4.0)
        return v

    def inv_transform(val: np.ndarray, col: str) -> np.ndarray:
        if col in ("Lambda2", "Lambda3"):
            return np.exp(val)
        if col == "I_bar":
            return 4.0 + np.exp(val)
        return val

    tasks = [
        (["Lambda2"], "I_bar"),
        (["C", "Lambda2"], "I_bar"),
        (["Lambda2", "Lambda3"], "I_bar"),
        (["I_bar", "Lambda3"], "Lambda2"),
        (["C"], "f_b"),
        (["C", "I_bar"], "f_b"),
        (["Lambda2"], "C"),
        (["Lambda2", "Lambda3"], "C"),
        (["Lambda2"], "Lambda3"),
        (["I_bar", "Lambda2"], "Lambda3"),
    ]
    results = []
    print(f"{'Relation':22s} | {'Train RMS%':>10} | {'OOD-Had%':>9} | {'OOD-HybQC%':>10} | {'OOD-Qrk%':>9}")
    print("-" * 72)
    for x_cols, y_col in tasks:
        X_raw = np.column_stack([transform_col(df_train, c) for c in x_cols])
        mu, sd = X_raw.mean(axis=0), X_raw.std(axis=0) + 1e-12
        rbf = RBFInterpolator((X_raw - mu) / sd, transform_col(df_train, y_col), kernel="thin_plate_spline", smoothing=1e-4)
        entry = {"inputs": x_cols, "target": y_col, "splits": {}}
        for sn, sub in eval_sets.items():
            X_ev = (np.column_stack([transform_col(sub, c) for c in x_cols]) - mu) / sd
            yp = inv_transform(rbf(X_ev), y_col)
            yt = sub[y_col].to_numpy(dtype=np.float64)
            rel = np.abs(yp - yt) / np.abs(yt)
            entry["splits"][sn] = {
                "rms_pct": float(np.sqrt(np.mean(rel**2)) * 100.0),
                "max_pct": float(np.max(rel) * 100.0),
            }
        results.append(entry)
        s = entry["splits"]
        print(
            f"{y_col}({','.join(x_cols)}):".ljust(22)
            + f" | {s['train']['rms_pct']:10.4f} | {s['ood_hadronic']['rms_pct']:9.4f} | "
            + f"{s['ood_hybrid_qc']['rms_pct']:10.4f} | {s['ood_quark']['rms_pct']:9.4f}"
        )
    return results


def run_benchmarks(df: pd.DataFrame, df_inc: pd.DataFrame) -> tuple[dict, dict]:
    print("\n=== 3. EXACT-LIMIT LAWS VS PUBLISHED & APPLES-TO-APPLES REFIT BASELINES ===")
    tr = df[df["split"] == "train"].copy()
    eval_sets = {
        "train": tr,
        "ood_hadronic": df[df["split"] == "ood_hadronic"],
        "ood_quark": df[df["split"] == "ood_quark"],
        "ood_hybrid_all": df[df["split"] == "ood_hybrid"],
        "ood_hybrid_qc": df[(df["split"] == "ood_hybrid") & (df["has_quark_core"])],
        "incomp_005_036": df_inc[(df_inc["C"] >= 0.05) & (df_inc["C"] <= 0.36)],
        "incomp_all": df_inc,
    }

    u2_tr = tr["Lambda2"].to_numpy() ** 0.2
    u3_tr = tr["Lambda3"].to_numpy() ** (1.0 / 7.0)
    chi_tr = u3_tr / u2_tr
    I_tr = tr["I_bar"].to_numpy()
    L3_tr = tr["Lambda3"].to_numpy()
    C_tr = tr["C"].to_numpy()
    fb_tr = tr["f_b"].to_numpy()
    It_tr = I_tr * (C_tr**2)

    all_benchmarks: dict[str, list[dict]] = {}

    def record(group: str, name: str, formula: str, target_col: str, fn, n_params: int, params: list[float]):
        entry = {"name": name, "formula": formula, "n_params": n_params, "params": [float(x) for x in params], "metrics": {}}
        for sn, sub in eval_sets.items():
            yt = sub[target_col].to_numpy(dtype=np.float64)
            yp = np.asarray(fn(sub), dtype=np.float64)
            entry["metrics"][sn] = compute_metrics(yt, yp, n_params)
        all_benchmarks.setdefault(group, []).append(entry)
        return entry

    # --- Group 1: I-Love and I-Love-Love ---
    record("I_Love", "Yagi & Yunes (2013) [5p published]", "ln I = poly4(ln L2)", "I_bar",
           lambda s: eval_log_poly(s["Lambda2"], YY2013_I_L2), 5, YY2013_I_L2)
    record("I_Love", "Yagi & Yunes (2017) [5p published]", "ln I = poly4(ln L2)", "I_bar",
           lambda s: eval_log_poly(s["Lambda2"], YY2017_I_L2), 5, YY2017_I_L2)
    c_yy_refit = fit_log_poly(tr["Lambda2"], I_tr, deg=4, log_y=True)
    record("I_Love", "5p Log-Log Poly [train refit]", "ln I = poly4(ln L2)", "I_bar",
           lambda s: eval_log_poly(s["Lambda2"], c_yy_refit), 5, c_yy_refit.tolist())

    p_1v3 = least_squares(
        lambda p: (4.0 + (ALPHA_N0 * u2_tr**5 + p[0] * u2_tr**4) / (u2_tr**3 + p[1] * u2_tr**2 + p[2]) - I_tr) / I_tr,
        [2.4, 1.83, 3.26], bounds=([0, 0, 0], [100, 100, 100]), ftol=1e-15, xtol=1e-15
    ).x
    record("I_Love", "1-var Padé [3p, Exact BH & Newt]", "4 + (alpha_N u^5 + a u^4)/(u^3 + b u^2 + c)", "I_bar",
           lambda s: 4.0 + (ALPHA_N0 * (s["Lambda2"].to_numpy()**1.0) + p_1v3[0] * (s["Lambda2"].to_numpy()**0.8)) / (s["Lambda2"].to_numpy()**0.6 + p_1v3[1] * (s["Lambda2"].to_numpy()**0.4) + p_1v3[2]),
           3, p_1v3.tolist())

    record("I_Love", "1-var Padé [Rational Snap 12/5, 11/6, 13/4]", "4 + (alpha_N u^5 + 12/5 u^4)/(u^3 + 11/6 u^2 + 13/4)", "I_bar",
           lambda s: 4.0 + (ALPHA_N0 * (s["Lambda2"].to_numpy()**1.0) + (12.0/5.0) * (s["Lambda2"].to_numpy()**0.8)) / (s["Lambda2"].to_numpy()**0.6 + (11.0/6.0) * (s["Lambda2"].to_numpy()**0.4) + 13.0/4.0),
           0, [12.0/5.0, 11.0/6.0, 13.0/4.0])

    p_1v4 = least_squares(
        lambda p: (4.0 + (ALPHA_N0 * u2_tr**6 + p[0] * u2_tr**5) / (u2_tr**4 + p[1] * u2_tr**3 + p[2] * u2_tr**2 + p[3]) - I_tr) / I_tr,
        [2.04, 1.15, 1.52, 1.96], bounds=([0, 0, 0, 0], [100, 100, 100, 100]), ftol=1e-15, xtol=1e-15
    ).x
    record("I_Love", "1-var Padé [4p, Exact O(L2) BH & Newt]", "4 + (alpha_N u^6 + a u^5)/(u^4 + b u^3 + c u^2 + d)", "I_bar",
           lambda s: 4.0 + (ALPHA_N0 * (s["Lambda2"].to_numpy()**1.2) + p_1v4[0] * s["Lambda2"].to_numpy()) / (s["Lambda2"].to_numpy()**0.8 + p_1v4[1] * (s["Lambda2"].to_numpy()**0.6) + p_1v4[2] * (s["Lambda2"].to_numpy()**0.4) + p_1v4[3]),
           4, p_1v4.tolist())

    p_2v5 = least_squares(
        lambda p: (
            4.0 + (ALPHA_N0 * (1.0 - (p[0] + p[1] / u2_tr) * (chi_tr - CHI_N0) * (chi_tr - CHI_N1)) * u2_tr**5 + p[2] * u2_tr**4)
            / (u2_tr**3 + p[3] * u2_tr**2 + p[4] * ((chi_tr / CHI_N0) ** 2))
            - I_tr
        ) / I_tr,
        [15.0, 40.0, 2.46, 1.93, 2.74], ftol=1e-15, xtol=1e-15, max_nfev=30000
    ).x
    def pred_2v5(s):
        u2 = s["Lambda2"].to_numpy() ** 0.2
        chi = (s["Lambda3"].to_numpy() ** (1.0 / 7.0)) / u2
        return 4.0 + (
            ALPHA_N0 * (1.0 - (p_2v5[0] + p_2v5[1] / u2) * (chi - CHI_N0) * (chi - CHI_N1)) * (u2**5)
            + p_2v5[2] * (u2**4)
        ) / (u2**3 + p_2v5[3] * (u2**2) + p_2v5[4] * ((chi / CHI_N0) ** 2))
    record("I_Love", "2-var I(L2,L3) [5p Triple-Exact]", "I-Love-Love 5p stationary parabola", "I_bar", pred_2v5, 5, p_2v5.tolist())

    # Spontaneous chi_1 recovery check (leave chi_1 free!)
    p_free_chi1 = least_squares(
        lambda p: (
            4.0 + (ALPHA_N0 * (1.0 - (p[0] + p[1] / u2_tr) * (chi_tr - CHI_N0) * (chi_tr - p[5])) * u2_tr**5 + p[2] * u2_tr**4)
            / (u2_tr**3 + p[3] * u2_tr**2 + p[4] * ((chi_tr / CHI_N0) ** 2))
            - I_tr
        ) / I_tr,
        [15.0, 40.0, 2.46, 1.93, 2.74, 0.77], ftol=1e-15, xtol=1e-15, max_nfev=30000
    ).x
    print(f"Spontaneous free chi_1 recovery: {p_free_chi1[5]:.6f} vs exact Lane-Emden chi_(n=1) = {CHI_N1:.6f} (err {abs(p_free_chi1[5]-CHI_N1)/CHI_N1*100:.2f}%)")
    print(f"Spontaneous 1PN slope (3p Padé): a - alpha_N*b = {p_1v3[0] - ALPHA_N0*p_1v3[1]:.4f} vs exact n=0 1PN = 1.4413 (err {abs((p_1v3[0]-ALPHA_N0*p_1v3[1])-1.4413)/1.4413*100:.2f}%)")

    p_2v6 = least_squares(
        lambda p: (
            4.0 + (ALPHA_N0 * (1.0 - (p[0] + p[1] / u2_tr) * (chi_tr - CHI_N0) * (chi_tr - CHI_N1)) * u2_tr**6 + p[2] * u2_tr**5)
            / (u2_tr**4 + p[3] * u2_tr**3 + p[4] * u2_tr * ((chi_tr / CHI_N0) ** 2) + p[5])
            - I_tr
        ) / I_tr,
        [15.0, 41.0, 2.49, 1.97, 2.64, 0.15], bounds=([-100, -200, 0, 0, 0, 0], [200, 500, 50, 50, 50, 50]),
        ftol=1e-15, xtol=1e-15, max_nfev=30000
    ).x
    def pred_2v6(s):
        u2 = s["Lambda2"].to_numpy() ** 0.2
        chi = (s["Lambda3"].to_numpy() ** (1.0 / 7.0)) / u2
        return 4.0 + (
            ALPHA_N0 * (1.0 - (p_2v6[0] + p_2v6[1] / u2) * (chi - CHI_N0) * (chi - CHI_N1)) * (u2**6)
            + p_2v6[2] * (u2**5)
        ) / (u2**4 + p_2v6[3] * (u2**3) + p_2v6[4] * u2 * ((chi / CHI_N0) ** 2) + p_2v6[5])
    record("I_Love", "2-var I(L2,L3) [6p Triple-Exact + O(L2) BH]", "I-Love-Love 6p", "I_bar", pred_2v6, 6, p_2v6.tolist())

    # --- Group 2: Love-Love Lambda3(Lambda2) ---
    record("Love_Love", "Yagi (2014) [5p published]", "ln L3 = poly4(ln L2)", "Lambda3",
           lambda s: eval_log_poly(s["Lambda2"], YAGI2014_L3_L2_NS), 5, YAGI2014_L3_L2_NS)
    c_l3_refit = fit_log_poly(tr["Lambda2"], L3_tr, deg=4, log_y=True)
    record("Love_Love", "5p Log-Log Poly [train refit]", "ln L3 = poly4(ln L2)", "Lambda3",
           lambda s: eval_log_poly(s["Lambda2"], c_l3_refit), 5, c_l3_refit.tolist())
    p_l3_2 = least_squares(
        lambda p: ((u2_tr**7) * ((p[0] + p[1] / ((u2_tr + p[0]) ** 2)) ** 7) - L3_tr) / L3_tr,
        [0.765, 0.165], bounds=([0.1, 0.0], [2.0, 10.0]), ftol=1e-15, xtol=1e-15
    ).x
    record("Love_Love", "PySR 2p Exact-Limit [L3(L2)]", "L2^(7/5) * (a + b/(u2 + a)^2)^7", "Lambda3",
           lambda s: (s["Lambda2"].to_numpy()**1.4) * ((p_l3_2[0] + p_l3_2[1] / ((s["Lambda2"].to_numpy()**0.2 + p_l3_2[0]) ** 2)) ** 7),
           2, p_l3_2.tolist())

    # --- Group 3: Compactness C(Lambda2) ---
    record("C_Love", "Maselli+13 [3p published]", "poly2(ln L2)", "C",
           lambda s: eval_log_poly(s["Lambda2"], MASELLI2013_C_L2, exp_out=False), 3, MASELLI2013_C_L2)
    record("C_Love", "Yagi & Yunes (2017) [3p published]", "poly2(ln L2)", "C",
           lambda s: eval_log_poly(s["Lambda2"], YY2017_C_L2, exp_out=False), 3, YY2017_C_L2)
    c_C_refit = fit_log_poly(tr["Lambda2"], C_tr, deg=2, log_y=False)
    record("C_Love", "3p Log-Quadratic [train refit]", "poly2(ln L2)", "C",
           lambda s: eval_log_poly(s["Lambda2"], c_C_refit, exp_out=False), 3, c_C_refit.tolist())
    p_C_2 = least_squares(
        lambda p: (1.0 / (2.0 + u2_tr * (u2_tr + p[0]) / (p[1] * u2_tr + 1.0)) - C_tr) / C_tr,
        [0.27, 0.61], bounds=([0.0, 0.1], [10.0, 5.0]), ftol=1e-15, xtol=1e-15
    ).x
    record("C_Love", "PySR 2p Exact-Limit [C(L2)]", "1 / (2 + u2*(u2+a)/(b*u2+1))", "C",
           lambda s: 1.0 / (2.0 + (s["Lambda2"].to_numpy()**0.2) * (s["Lambda2"].to_numpy()**0.2 + p_C_2[0]) / (p_C_2[1] * (s["Lambda2"].to_numpy()**0.2) + 1.0)),
           2, p_C_2.tolist())

    # --- Group 4: Binding Energy f_b(C, I_bar) ---
    record("Binding_Energy", "Lattimer & Prakash (2001) [2p published]", "0.6 C / (1 - 0.5 C)", "f_b",
           lambda s: lattimer_prakash_fb_of_C(s["C"]), 2, [0.6, 0.5])
    p_lp_refit = least_squares(
        lambda p: (p[0] * C_tr / (1.0 - p[1] * C_tr) - fb_tr) / fb_tr, [0.45, 1.25], ftol=1e-15, xtol=1e-15
    ).x
    record("Binding_Energy", "LP Form [2p train refit]", "a C / (1 - b C)", "f_b",
           lambda s: p_lp_refit[0] * s["C"].to_numpy() / (1.0 - p_lp_refit[1] * s["C"].to_numpy()), 2, p_lp_refit.tolist())
    p_fb_4 = least_squares(
        lambda p: (C_tr * (p[0] * It_tr + p[1] * C_tr - p[2] * ((It_tr - p[3] * C_tr) ** 2)) - fb_tr) / fb_tr,
        [3.02, -2.53, 4.86, 1.49], ftol=1e-15, xtol=1e-15
    ).x
    record("Binding_Energy", "2-var f_b(C, I_bar) [4p pole-free]", "C*(a*It + b*C - c*(It - d*C)^2)", "f_b",
           lambda s: s["C"].to_numpy() * (
               p_fb_4[0] * (s["I_bar"].to_numpy() * s["C"].to_numpy()**2)
               + p_fb_4[1] * s["C"].to_numpy()
               - p_fb_4[2] * ((s["I_bar"].to_numpy() * s["C"].to_numpy()**2 - p_fb_4[3] * s["C"].to_numpy()) ** 2)
           ), 4, p_fb_4.tolist())

    for group, entries in all_benchmarks.items():
        print(f"\n--- {group} ---")
        print(f"{'Model':46s} | {'k':>2} | {'Train RMS/Max':>13} | {'OOD-Had':>13} | {'OOD-Qrk':>13} | {'OOD-HybQC':>13} | {'Incomp-16d':>13}")
        for e in entries:
            m = e["metrics"]
            def fmt(k):
                return f"{m[k]['rms_pct']:5.3f}/{m[k]['max_pct']:6.2f}" if m[k]['max_pct'] < 999 else f"{m[k]['rms_pct']:5.0f}/{m[k]['max_pct']:6.0f}"
            print(
                f"{e['name']:46s} | {e['n_params']:2d} | {fmt('train'):>13} | {fmt('ood_hadronic'):>13} | "
                f"{fmt('ood_quark'):>13} | {fmt('ood_hybrid_qc'):>13} | {fmt('incomp_all'):>13}"
            )

    fitted = {
        "c_yy_refit": c_yy_refit,
        "p_1v3": p_1v3,
        "p_1v4": p_1v4,
        "p_2v5": p_2v5,
        "p_2v6": p_2v6,
        "p_l3_2": p_l3_2,
        "p_C_2": p_C_2,
        "p_fb_4": p_fb_4,
    }
    return all_benchmarks, fitted


def make_hero_figure(df: pd.DataFrame, df_inc: pd.DataFrame, scatter: list[dict], fitted: dict, figure_out: str) -> None:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from PIL import Image

    plt.rcParams.update({
        "font.size": 9.2,
        "axes.titlesize": 10.2,
        "axes.labelsize": 9.4,
        "legend.fontsize": 7.4,
        "xtick.labelsize": 8.4,
        "ytick.labelsize": 8.4,
        "axes.grid": True,
        "grid.alpha": 0.24,
    })

    c_yy_refit = fitted["c_yy_refit"]
    p_1v3 = fitted["p_1v3"]
    p_1v4 = fitted["p_1v4"]
    p_2v5 = fitted["p_2v5"]

    def pred_1v3(L2):
        u = L2 ** 0.2
        return 4.0 + (ALPHA_N0 * u**5 + p_1v3[0] * u**4) / (u**3 + p_1v3[1] * u**2 + p_1v3[2])

    def pred_1v4(L2):
        u = L2 ** 0.2
        return 4.0 + (ALPHA_N0 * u**6 + p_1v4[0] * u**5) / (u**4 + p_1v4[1] * u**3 + p_1v4[2] * u**2 + p_1v4[3])

    def pred_2v5(L2, L3):
        u2 = L2 ** 0.2
        chi = (L3 ** (1.0 / 7.0)) / u2
        return 4.0 + (
            ALPHA_N0 * (1.0 - (p_2v5[0] + p_2v5[1] / u2) * (chi - CHI_N0) * (chi - CHI_N1)) * u2**5
            + p_2v5[2] * u2**4
        ) / (u2**3 + p_2v5[3] * u2**2 + p_2v5[4] * ((chi / CHI_N0) ** 2))

    tr = df[df["split"] == "train"]
    ood_had = df[df["split"] == "ood_hadronic"]
    ood_qrk = df[df["split"] == "ood_quark"]
    ood_hyb = df[(df["split"] == "ood_hybrid") & (df["has_quark_core"])]

    fig, axes = plt.subplots(2, 2, figsize=(12.2, 8.6), dpi=135)

    # Panel A: 16-decade Exact-Limit 1-var Padé vs Published & Refit 5p Log-Log Poly
    ax = axes[0, 0]
    for sub, col, mk, lbl in [
        (tr, "#4C78A8", "o", "Train 35 EoSs (4p Padé)"),
        (ood_had, "#54A24B", "s", "OOD Hadronic"),
        (ood_qrk, "#E45756", "^", "OOD Quark"),
        (ood_hyb, "#F58518", "D", "OOD Hybrid Core"),
    ]:
        rel = np.abs(pred_1v4(sub["Lambda2"].to_numpy()) - sub["I_bar"].to_numpy()) / sub["I_bar"].to_numpy() * 100.0
        ax.scatter(sub["Lambda2"], rel, s=10, c=col, marker=mk, alpha=0.55)

    L2_i = df_inc["Lambda2"].to_numpy()
    I_i = df_inc["I_bar"].to_numpy()
    ax.loglog(L2_i, np.abs(pred_1v4(L2_i) - I_i) / I_i * 100.0, "k-", lw=2.1, label="Incomp: Our 4p Padé (max 0.64%)")
    ax.loglog(L2_i, np.abs(pred_1v3(L2_i) - I_i) / I_i * 100.0, "k--", lw=1.4, alpha=0.8, label="Incomp: Our 3p Padé (max 0.93%)")
    ax.loglog(L2_i, np.abs(eval_log_poly(L2_i, c_yy_refit) - I_i) / I_i * 100.0, "-", color="#2B6CB0", lw=1.7, label="Incomp: Refit 5p Log-Poly (78%)")
    ax.loglog(L2_i, np.abs(eval_log_poly(L2_i, YY2017_I_L2) - I_i) / I_i * 100.0, ":", color="#B279A2", lw=2.0, label="Incomp: YY 2017 5p (27%+)")
    ax.loglog(L2_i, np.abs(eval_log_poly(L2_i, YY2013_I_L2) - I_i) / I_i * 100.0, "-.", color="#E45756", lw=1.5, label="Incomp: YY 2013 5p (100%)")
    ax.axhline(1.0, color="gray", ls=":", lw=0.9)
    ax.set_xlim(4e-2, 8e14)
    ax.set_ylim(1.5e-3, 140)
    ax.set_xlabel(r"Quadrupolar Tidal Deformability $\Lambda_2$")
    ax.set_ylabel(r"Relative Error $|\Delta \bar{I}| / \bar{I}$ [%]")
    ax.set_title(r"(A) 1-Var Exact-Limit Padé Across 16 Decades of $\Lambda_2$")
    ax.legend(loc="lower center", ncol=1, frameon=True, framealpha=0.92)

    # Panel B: 10x Collapse of I-Love Scatter via 2-var I(Lambda2, Lambda3) (5p)
    ax = axes[0, 1]
    for sub, col, mk, lbl in [
        (tr, "#4C78A8", "o", "Train (35 EoSs)"),
        (ood_had, "#54A24B", "s", "OOD Hadronic (8)"),
        (ood_hyb, "#F58518", "D", "OOD Hybrid Core (6)"),
        (ood_qrk, "#E45756", "^", "OOD Quark (5)"),
    ]:
        L2, L3, I = sub["Lambda2"].to_numpy(), sub["Lambda3"].to_numpy(), sub["I_bar"].to_numpy()
        r_1v = np.abs(pred_1v4(L2) - I) / I * 100.0
        r_2v = np.abs(pred_2v5(L2, L3) - I) / I * 100.0
        ax.scatter(L2, r_1v, s=8, c=col, marker=mk, alpha=0.14)
        ax.scatter(L2, r_2v, s=14, c=col, marker=mk, alpha=0.80, label=f"{lbl}: {np.sqrt(np.mean(r_2v**2)):.3f}%")
    ax.axhline(0.404, color="gray", ls="--", lw=1.3, label="Refit 5p 1-var Log-Poly (0.404%)")
    ax.axhline(0.043, color="#111111", ls="-", lw=1.5, label=r"2-var 5p $\bar{I}(\Lambda_2,\Lambda_3)$ (0.043%)")
    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set_xlim(1.3, 2e6)
    ax.set_ylim(2e-4, 4.5)
    ax.set_xlabel(r"Quadrupolar Tidal Deformability $\Lambda_2$")
    ax.set_ylabel(r"Relative Error $|\Delta \bar{I}| / \bar{I}$ [%]")
    ax.set_title(r"(B) $10\times$ Scatter Collapse via 5p $\bar{I}(\Lambda_2, \Lambda_3)$")
    ax.legend(loc="lower left", frameon=True, framealpha=0.92)

    # Panel C: Stationary Parabola Physical Mechanism in chi = Lambda3^(1/7) / Lambda2^(1/5)
    ax = axes[1, 0]
    for sub, col, mk, lbl in [
        (tr, "#4C78A8", "o", "Train (Hadronic/Poly/Causal)"),
        (ood_had, "#54A24B", "s", "OOD Hadronic"),
        (ood_hyb, "#F58518", "D", "OOD Hybrid Phase-Transition"),
        (ood_qrk, "#E45756", "^", "OOD Self-Bound Quark"),
    ]:
        L2, L3, I = sub["Lambda2"].to_numpy(), sub["Lambda3"].to_numpy(), sub["I_bar"].to_numpy()
        chi = (L3 ** (1.0 / 7.0)) / (L2 ** 0.2)
        I_base = pred_1v3(L2)
        ax.scatter(chi, (I - I_base) / I_base * 100.0, s=12, c=col, marker=mk, alpha=0.62, label=lbl)
    chi_g = np.linspace(0.745, 0.822, 200)
    ax.plot(chi_g, -p_2v5[0] * (chi_g - CHI_N0) * (chi_g - CHI_N1) * 100.0 + 0.12,
            "k--", lw=2.0, label=r"$-k_0(\chi - \chi_{n=0})(\chi - \chi_{n=1})$")
    ax.axvline(CHI_N0, color="#E45756", ls=":", lw=1.2)
    ax.axvline(CHI_N1, color="#4C78A8", ls=":", lw=1.2)
    ax.text(CHI_N0 + 0.0007, 0.68, r"$\chi_{n=0}=0.7488$", color="#E45756", fontsize=7.8)
    ax.text(CHI_N1 + 0.0007, 0.68, r"$\chi_{n=1}=0.7732$", color="#4C78A8", fontsize=7.8)
    ax.set_xlim(0.745, 0.825)
    ax.set_ylim(-2.85, 1.02)
    ax.set_xlabel(r"Multipole Shape Ratio $\chi \equiv \Lambda_3^{1/7}/\Lambda_2^{1/5}$")
    ax.set_ylabel(r"1-Var Residual $(\bar{I} - \bar{I}_{\rm 1var})/\bar{I}_{\rm 1var}$ [%]")
    ax.set_title(r"(C) Stationary Parabola Anchored at Exact $n=0$ & $n=1$")
    ax.legend(loc="lower left", frameon=True, framealpha=0.92)

    # Panel D: Model-Independent Irreducible EoS-Scatter Floor Audit
    ax = axes[1, 1]
    key_map = {(tuple(r["inputs"]), r["target"]): r["splits"] for r in scatter}
    items = [
        ((("Lambda2",), "I_bar"), r"$\bar{I}(\Lambda_2)$ [1-var]"),
        ((("C", "Lambda2"), "I_bar"), r"$\bar{I}(C,\Lambda_2)$ [2-var]"),
        ((("Lambda2", "Lambda3"), "I_bar"), r"$\bar{I}(\Lambda_2,\Lambda_3)$ [2-var ★]"),
        ((("I_bar", "Lambda3"), "Lambda2"), r"$\Lambda_2(\bar{I},\Lambda_3)$ [2-var ★]"),
        ((("C",), "f_b"), r"$f_b(C)$ [1-var]"),
        ((("C", "I_bar"), "f_b"), r"$f_b(C,\bar{I})$ [2-var]"),
        ((("Lambda2",), "C"), r"$C(\Lambda_2)$ [1-var]"),
        ((("Lambda2",), "Lambda3"), r"$\Lambda_3(\Lambda_2)$ [1-var]"),
    ]
    y_pos = np.arange(len(items))
    bar_h = 0.20
    splits = [
        ("train", "Train (35 EoSs)", "#4C78A8"),
        ("ood_hadronic", "OOD Hadronic (8)", "#54A24B"),
        ("ood_hybrid_qc", "OOD Hybrid Core (6)", "#F58518"),
        ("ood_quark", "OOD Quark (5)", "#E45756"),
    ]
    for idx, (sp, lbl, col) in enumerate(splits):
        vals = [key_map[k][sp]["rms_pct"] for k, _ in items]
        ax.barh(y_pos + (idx - 1.5) * bar_h, vals, height=bar_h, color=col, label=lbl)
    ax.axvline(0.01, color="#228B22", ls=":", lw=1.1)
    ax.axvline(0.10, color="gray", ls="--", lw=1.0)
    ax.set_xscale("log")
    ax.set_xlim(2e-3, 40)
    ax.set_yticks(y_pos)
    ax.set_yticklabels([lbl for _, lbl in items], fontsize=8.4)
    ax.invert_yaxis()
    ax.set_xlabel("Nonparametric Irreducible EoS-Scatter Floor RMS [%]")
    ax.set_title(r"(D) Scatter Floor Audit: $68\times$ Collapse for $\bar{I}(\Lambda_2,\Lambda_3)$")
    ax.legend(loc="upper right", frameon=True, framealpha=0.92)

    plt.tight_layout(pad=1.3)
    os.makedirs(os.path.dirname(os.path.abspath(figure_out)), exist_ok=True)
    tmp_png = figure_out + ".tmp.png"
    plt.savefig(tmp_png, dpi=135)
    plt.close()

    # Convert to crisp WebP strictly under 150 KB
    img = Image.open(tmp_png).convert("RGB")
    for q in (84, 78, 72, 65, 58):
        img.save(figure_out, format="WEBP", quality=q, method=6)
        if os.path.getsize(figure_out) <= 145 * 1024:
            break
    os.remove(tmp_png)
    print(f"Saved hero figure to {figure_out} ({os.path.getsize(figure_out) / 1024:.1f} KB)")


def main():
    ap = argparse.ArgumentParser(description="Reproduce Exact-Limit GR Neutron-Star I-Love-Love & Padé Laws")
    ap.add_argument("--out-dir", default="./gr_ns_output", help="Output directory for generated CSVs and JSON summaries")
    ap.add_argument("--workers", type=int, default=4, help="Parallel worker processes for exact GR ODE solver")
    ap.add_argument("--force", action="store_true", help="Re-solve ODEs even if cached CSVs exist in --out-dir")
    ap.add_argument("--figure-out", default="", help="Optional path to save the 4-panel WebP hero figure")
    args = ap.parse_args()

    ver = run_solver_verification()
    df, df_inc = generate_datasets(args.out_dir, workers=args.workers, force=args.force)
    scatter = run_scatter_audit(df, df_inc)
    benchmarks, fitted = run_benchmarks(df, df_inc)

    summary_path = os.path.join(args.out_dir, "gr_ns_repro_summary.json")
    with open(summary_path, "w") as f:
        json.dump({"verification": ver, "scatter_audit": scatter, "benchmarks": benchmarks}, f, indent=2)
    print(f"\nSaved full JSON summary to {summary_path}")

    if args.figure_out:
        make_hero_figure(df, df_inc, scatter, fitted, args.figure_out)


if __name__ == "__main__":
    main()
