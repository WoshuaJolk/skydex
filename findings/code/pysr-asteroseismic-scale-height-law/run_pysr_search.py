#!/usr/bin/env python3
"""
Step 1: Data audit, clean sample construction (strictly per preregistration.md),
baseline benchmarks, and PySR symbolic regression discovery on Kepler Unified.
"""
import os
os.environ["PYTHON_JULIACALL_THREADS"] = "1"

import json
import warnings
import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression
from pysr import PySRRegressor

from physics_baselines import (
    NUMAX_SUN, DNU_SUN, TEFF_SUN, NMAX_SUN,
    build_features, baseline_kb95, baseline_viani17_fixed, baseline_guggenberger16,
    make_spatial_folds, eval_metrics, bootstrap_delta_rmse,
)

warnings.filterwarnings("ignore")

DATA_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")
OUT_DIR = os.path.dirname(os.path.abspath(__file__))


def load_clean_kepler():
    """Load Kepler APOKASC-3 + Dwarfs/Subgiants with exact pre-registered clean cuts."""
    a3 = pd.read_csv(os.path.join(DATA_DIR, "kepler_apokasc3.csv"))
    dw = pd.read_csv(os.path.join(DATA_DIR, "kepler_dwarfs.csv"))

    # Clean cuts for APOKASC-3 (per preregistration.md)
    # Exclude flagged binaries/outliers from table1
    def _clean_flag(col):
        return col.isna() | (col.astype(str).str.strip().isin(["", "nan", "None", "0", "-"]))

    m_a3 = (
        a3["numax"].notna() & (a3["numax"] > 0)
        & a3["dnu"].notna() & (a3["dnu"] > 0)
        & a3["teff"].notna() & (a3["teff"] > 3000) & (a3["teff"] < 8000)
        & a3["feh"].notna() & (a3["feh"] > -3.0) & (a3["feh"] < 0.8)
        & (a3["e_numax"] / a3["numax"] < 0.05)
        & (a3["e_dnu"] / a3["dnu"] < 0.05)
        & (a3["NNumax"] >= 3) & (a3["NDNu"] >= 3)
        & _clean_flag(a3["EB"]) & _clean_flag(a3["SEISB"]) & _clean_flag(a3["BadTS"])
        & (a3["plx_snr"] > 20.0)
        & (a3["ruwe"] < 1.2)
        & a3["R_SBCR"].notna() & (a3["R_SBCR"] > 0)
        & a3["R_KB95"].notna() & (a3["R_KB95"] > 0)
        & (a3["GK0"] > 0.5) & (a3["GK0"] < 4.8)
        & a3["Av"].notna() & (a3["Av"] >= 0) & (a3["Av"] < 0.30)
    )
    a3_clean = a3.loc[m_a3].copy()
    a3_clean["y_sbcr"] = np.log10(a3_clean["R_SBCR"] / a3_clean["R_KB95"])
    a3_clean["y_irfm"] = np.where(a3_clean["R_IRFM"] > 0, np.log10(a3_clean["R_IRFM"] / a3_clean["R_KB95"]), np.nan)
    a3_clean["y_mist"] = np.where(a3_clean["R_MIST"] > 0, np.log10(a3_clean["R_MIST"] / a3_clean["R_KB95"]), np.nan)
    # Regime label (for diagnostics ONLY — NEVER as input feature!)
    a3_clean["regime"] = np.where(
        a3_clean["numax"] < 10.0, "LumGiant",
        np.where(a3_clean["EvolSt"] == "RC", "RC",
                 np.where(a3_clean["EvolSt"] == "RGB", "RGB", "OtherGiant"))
    )

    # Clean cuts for Dwarfs & Subgiants (deduplicate against APOKASC-3 KICs)
    dw = dw[~dw["KIC"].isin(set(a3_clean["KIC"]))].copy()
    m_dw = (
        dw["numax"].notna() & (dw["numax"] > 0)
        & dw["dnu"].notna() & (dw["dnu"] > 0)
        & dw["teff"].notna() & (dw["teff"] > 4500) & (dw["teff"] < 7500)
        & dw["feh"].notna() & (dw["feh"] > -2.5) & (dw["feh"] < 0.8)
        & (dw["e_numax"] / dw["numax"] < 0.05)
        & (dw["e_dnu"] / dw["dnu"] < 0.05)
        & (dw["plx_snr"] > 20.0)
        & (dw["ruwe"] < 1.2)
        & dw["R_SBCR"].notna() & (dw["R_SBCR"] > 0)
        & dw["R_KB95"].notna() & (dw["R_KB95"] > 0)
        & (dw["GK0"] > 0.5) & (dw["GK0"] < 3.5)
        & dw["Av"].notna() & (dw["Av"] >= 0) & (dw["Av"] < 0.30)
    )
    dw_clean = dw.loc[m_dw].copy()
    dw_clean["y_sbcr"] = np.log10(dw_clean["R_SBCR"] / dw_clean["R_KB95"])
    dw_clean["y_irfm"] = np.nan
    dw_clean["y_mist"] = np.nan
    dw_clean["regime"] = "DwarfSubgiant"

    common_cols = [
        "KIC", "source_id", "survey", "ra", "dec",
        "numax", "e_numax", "dnu", "e_dnu", "teff", "e_teff", "feh", "e_feh", "afe",
        "plx_corr", "parallax_error", "plx_snr", "ruwe", "phot_g_mean_mag", "Ksmag", "GK0", "Av",
        "R_SBCR", "R_KB95", "y_sbcr", "y_irfm", "y_mist", "EvolSt", "regime"
    ]
    for c in common_cols:
        if c not in a3_clean.columns:
            a3_clean[c] = np.nan
        if c not in dw_clean.columns:
            dw_clean[c] = np.nan

    # Keep APOKASC-3 extra columns on a3_clean separately for baseline comparison
    kep = pd.concat([a3_clean[common_cols], dw_clean[common_cols]], ignore_index=True)
    # Remove any 5-sigma catastrophic outliers in y_sbcr? NO — inspect first, clip only non-physical |y| > 0.5 (>3x error = bad cross-match/blend)
    n_before = len(kep)
    kep = kep[kep["y_sbcr"].abs() < 0.5].drop_duplicates(subset=["source_id"]).reset_index(drop=True)
    print(f"Kepler Unified Clean Sample: N={len(kep)} (dropped {n_before - len(kep)} |y|>0.5 blends/dups)")
    print("  By regime:", kep["regime"].value_counts().to_dict())
    print("  numax range:", f"[{kep['numax'].min():.2f}, {kep['numax'].max():.1f}] uHz")
    print("  R_SBCR range:", f"[{kep['R_SBCR'].min():.2f}, {kep['R_SBCR'].max():.1f}] R_sun")
    print("  [Fe/H] range:", f"[{kep['feh'].min():.2f}, {kep['feh'].max():.2f}] dex")
    return kep, a3_clean


def main():
    kep, a3_clean = load_clean_kepler()
    feats = build_features(kep)
    y = kep["y_sbcr"].values
    folds = make_spatial_folds(kep["ra"], kep["dec"], n_splits=5)

    # 1. Print baseline summary across regimes BEFORE PySR
    print("\n=== PRE-REGISTERED BASELINES ON KEPLER UNIFIED (5-FOLD SPATIAL CV, TARGET = log10(R_SBCR / R_KB95)) ===")
    preds = {
        "KB95": baseline_kb95(kep),
        "Viani17_fixed": baseline_viani17_fixed(kep),
        "Guggenberger16": baseline_guggenberger16(kep),
    }

    # Refit Viani17 linear in [Fe/H] (2 params) and Fair Power-Law in (x_n, x_nu, x_T, x_Fe) (5 params) in 5-fold CV
    X_lin = feats[["x_n", "x_nu", "x_T", "x_Fe"]].values
    X_fe = feats[["x_Fe"]].values
    oof_viani_refit = np.zeros_like(y)
    oof_fair_lin = np.zeros_like(y)
    for f in range(5):
        tr, va = (folds != f), (folds == f)
        m1 = LinearRegression().fit(X_fe[tr], y[tr])
        oof_viani_refit[va] = m1.predict(X_fe[va])
        m2 = LinearRegression().fit(X_lin[tr], y[tr])
        oof_fair_lin[va] = m2.predict(X_lin[va])
    preds["Viani17_refit"] = oof_viani_refit
    preds["Fair_PowerLaw_5p"] = oof_fair_lin

    k_map = {"KB95": 0, "Viani17_fixed": 0, "Guggenberger16": 0, "Viani17_refit": 2, "Fair_PowerLaw_5p": 5}
    for name, yp in preds.items():
        m = eval_metrics(y, yp, k_params=k_map[name])
        print(f"  {name:18s}: RMSE={m['rmse_dex']:.5f} dex ({m['frac_rmse_pct']:.2f}%), MAD={m['mad_sigma_dex']:.5f}, bias={m['med_bias_dex']:+.5f}, R2={m['r2']:.4f}, BIC={m['bic']:.1f}")

    # Inspect per-regime bias & RMSE of KB95 and Fair PowerLaw
    print("\n  Per-regime breakdown (KB95 vs Fair_PowerLaw_5p):")
    for reg in ["DwarfSubgiant", "RGB", "RC", "LumGiant"]:
        mr = (kep["regime"] == reg).values
        if mr.sum() < 5:
            continue
        m0 = eval_metrics(y[mr], preds["KB95"][mr])
        mL = eval_metrics(y[mr], preds["Fair_PowerLaw_5p"][mr])
        print(f"    {reg:14s} (N={mr.sum():4d}): KB95 med={m0['med_bias_dex']:+.4f} RMSE={m0['rmse_dex']:.4f} | FairLin med={mL['med_bias_dex']:+.4f} RMSE={mL['rmse_dex']:.4f}")

    # Print full-sample Fair Power-Law coefficients for physical intuition
    lr_full = LinearRegression().fit(X_lin, y)
    print(f"\n  Fair PowerLaw fit (full Kepler): y = {lr_full.intercept_:+.5f} {lr_full.coef_[0]:+.5f}*x_n {lr_full.coef_[1]:+.5f}*x_nu {lr_full.coef_[2]:+.5f}*x_T {lr_full.coef_[3]:+.5f}*[Fe/H]")

    # Also check APOKASC-3 published model baselines (Sharma+16 fDNuSH, GARSTEC fDNuMo, APOKASC-3 full) on a3_clean
    a3_s = a3_clean[a3_clean["y_sbcr"].abs() < 0.5].copy()
    print(f"\n=== APOKASC-3 PUBLISHED MODEL BASELINES (N={len(a3_s)}, target=y_sbcr) ===")
    y_a3 = a3_s["y_sbcr"].values
    for bname, col_expr in [
        ("KB95", np.zeros(len(a3_s))),
        ("Sharma16_fDNuSH (4D model+EvolSt)", -2.0 * np.log10(a3_s["fDNuSH"].values)),
        ("GARSTEC_fDNuMo (4D model+EvolSt)", -2.0 * np.log10(a3_s["fDNuMo"].values)),
        ("APOKASC3_Full (fDNuMo+fNumaxMo)", -2.0 * np.log10(a3_s["fDNuMo"].values) + np.log10(a3_s["fNumaxMo"].values) + np.log10(3090.0/3076.0) - 2.0*np.log10(135.1/135.146)),
    ]:
        ok = np.isfinite(col_expr)
        m = eval_metrics(y_a3[ok], col_expr[ok])
        print(f"  {bname:38s}: N={m['n']}, RMSE={m['rmse_dex']:.5f} ({m['frac_rmse_pct']:.2f}%), MAD={m['mad_sigma_dex']:.5f}, bias={m['med_bias_dex']:+.5f}, R2={m['r2']:.4f}")

    # 2. Run PySR Symbolic Regression on Kepler Unified (balanced regime weights + unweighted check)
    # Build balanced sample weights so Dwarfs/Subgiants, RGB, RC, and Luminous Giants all carry strong physical signal
    reg_counts = kep["regime"].value_counts()
    # Mild sqrt-inverse balancing (prevents 300 dwarfs/lumgiants from being drowned out by 5000 RGB/RC, without blowing up variance)
    w_bal = np.array([1.0 / np.sqrt(reg_counts[r]) for r in kep["regime"]], dtype=float)
    w_bal = w_bal / np.mean(w_bal)

    # Basis A: Solar-centered dimensionless physics basis
    X_A = pd.DataFrame({
        "inv_n": feats["inv_nmax"] - (1.0 / NMAX_SUN),
        "x_n": feats["x_n"],
        "x_nu": feats["x_nu"],
        "x_T": feats["x_T"],
        "FeH": feats["x_Fe"],
    })

    # Basis B: Direct radial order nmax + dimensionless log ratios
    X_B = pd.DataFrame({
        "nmax": feats["nmax"],
        "x_nu": feats["x_nu"],
        "x_T": feats["x_T"],
        "FeH": feats["x_Fe"],
    })

    print("\n=== RUNNING PySR SEARCH 1: Solar-Centered Dimensionless Basis (Balanced Weights, L2) ===", flush=True)
    model_A = PySRRegressor(
        niterations=100,
        populations=12,
        population_size=40,
        maxsize=16,
        binary_operators=["+", "-", "*", "/"],
        unary_operators=["exp", "square"],
        constraints={"/": (-1, 5)},
        nested_constraints={"exp": {"exp": 0, "square": 1}, "square": {"square": 0, "exp": 0}},
        elementwise_loss="L2DistLoss()",
        parallelism="serial",
        input_stream="devnull",
        progress=False,
        precision=64,
        timeout_in_seconds=120,
        random_state=42,
        deterministic=True,
        temp_equation_file=True,
    )
    model_A.fit(X_A, y, weights=w_bal)
    eq_A = model_A.equations_.copy()
    eq_A["search"] = "BasisA_balanced"
    print("\nPareto Front A (Solar-Centered Basis, Balanced):")
    print(eq_A[["complexity", "loss", "score", "equation"]].to_string(index=False))

    print("\n=== RUNNING PySR SEARCH 2: Direct nmax Physical Ratio Basis (Unweighted, L2) ===", flush=True)
    model_B = PySRRegressor(
        niterations=100,
        populations=12,
        population_size=40,
        maxsize=16,
        binary_operators=["+", "-", "*", "/"],
        unary_operators=["exp", "square", "log"],
        constraints={"/": (-1, 5)},
        nested_constraints={"exp": {"exp": 0, "log": 0}, "log": {"log": 0, "exp": 0}, "square": {"square": 0}},
        elementwise_loss="L2DistLoss()",
        parallelism="serial",
        input_stream="devnull",
        progress=False,
        precision=64,
        timeout_in_seconds=120,
        random_state=123,
        deterministic=True,
        temp_equation_file=True,
    )
    model_B.fit(X_B, y)
    eq_B = model_B.equations_.copy()
    eq_B["search"] = "BasisB_unweighted"
    print("\nPareto Front B (Direct nmax Basis, Unweighted):")
    print(eq_B[["complexity", "loss", "score", "equation"]].to_string(index=False))

    # Also test Search 3: APOKASC-3 with [a/Fe] included (to test H- opacity electron donors!)
    print("\n=== RUNNING PySR SEARCH 3: APOKASC-3 Giants with [a/Fe] (H- Opacity Test) ===", flush=True)
    m_afe = a3_clean["y_sbcr"].abs().lt(0.5) & a3_clean["afe"].notna()
    a3_afe = a3_clean.loc[m_afe].copy()
    fa3 = build_features(a3_afe)
    X_C = pd.DataFrame({
        "inv_n": fa3["inv_nmax"] - (1.0 / NMAX_SUN),
        "x_nu": fa3["x_nu"],
        "x_T": fa3["x_T"],
        "FeH": fa3["x_Fe"],
        "aFe": fa3["x_a"],
    })
    model_C = PySRRegressor(
        niterations=80,
        populations=12,
        population_size=40,
        maxsize=15,
        binary_operators=["+", "-", "*", "/"],
        unary_operators=["exp", "square"],
        constraints={"/": (-1, 5)},
        nested_constraints={"exp": {"exp": 0}, "square": {"square": 0}},
        elementwise_loss="L2DistLoss()",
        parallelism="serial",
        input_stream="devnull",
        progress=False,
        precision=64,
        timeout_in_seconds=100,
        random_state=77,
        deterministic=True,
        temp_equation_file=True,
    )
    model_C.fit(X_C, a3_afe["y_sbcr"].values)
    eq_C = model_C.equations_.copy()
    eq_C["search"] = "BasisC_APOKASC3_aFe"
    print("\nPareto Front C (APOKASC-3 with [a/Fe]):")
    print(eq_C[["complexity", "loss", "score", "equation"]].to_string(index=False))

    pareto_all = pd.concat([eq_A, eq_B, eq_C], ignore_index=True)
    pareto_all.to_csv(os.path.join(OUT_DIR, "pareto_initial.csv"), index=False)
    print(f"\nSaved combined Pareto frontiers to {os.path.join(OUT_DIR, 'pareto_initial.csv')}")


if __name__ == "__main__":
    main()
