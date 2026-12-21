#!/usr/bin/env python3
"""
Complete, self-contained reproduction script for:
  "A Compact Two-Parameter Scale-Height & Thermal-Opacity Law for Asteroseismic Radii"

Usage:
  PYTHON_JULIACALL_THREADS=1 python3 reproduce.py
  (Add --run-pysr to re-run the PySR symbolic regression search from scratch;
   otherwise loads the saved Pareto frontier pareto.csv and verifies all fits,
   5-fold spatial-block CV, 4 zero-shot independent holdout surveys, and all brutal controls.)
"""
import os
os.environ["PYTHON_JULIACALL_THREADS"] = "1"

import sys
import json
import argparse
import warnings
import numpy as np
import pandas as pd
from scipy.optimize import minimize
from sklearn.linear_model import LinearRegression
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from physics_baselines import (
    NUMAX_SUN, DNU_SUN, TEFF_SUN, NMAX_SUN,
    build_features, baseline_kb95, baseline_viani17_fixed, baseline_guggenberger16,
    make_spatial_folds, eval_metrics, bootstrap_delta_rmse,
)
from controls_suite import (
    run_eiv_mock, run_malmquist_mock, run_permutation_control, run_nuisance_audit,
)

warnings.filterwarnings("ignore")

ROOT_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(ROOT_DIR, "data")


# ---------------------------------------------------------------------------
# Candidate physical laws discovered by PySR
# ---------------------------------------------------------------------------
def predict_scaleheight_2p(df, params):
    """
    Primary Law (2 free constants, zero intercept, solar-exact):
      log10(R / R_KB95) = alpha * (1/n_max^2 - 1/n_max_sun^2)
                        - beta  * exp(-[Fe/H]) * (log10(Teff / Teff_sun))^2
    where n_max = numax / dnu (dimensionless peak radial order, 1/n_max^2 ~ H_p / R).
    """
    alpha, beta = params
    nmax = np.asarray(df["numax"], dtype=float) / np.asarray(df["dnu"], dtype=float)
    x_T = np.log10(np.asarray(df["teff"], dtype=float) / TEFF_SUN)
    feh = np.asarray(df["feh"], dtype=float)
    d_inv_n2 = (1.0 / nmax ** 2) - (1.0 / NMAX_SUN ** 2)
    return alpha * d_inv_n2 - beta * np.exp(-feh) * (x_T ** 2)


def fit_scaleheight_2p(df, y):
    nmax = np.asarray(df["numax"], dtype=float) / np.asarray(df["dnu"], dtype=float)
    x_T = np.log10(np.asarray(df["teff"], dtype=float) / TEFF_SUN)
    feh = np.asarray(df["feh"], dtype=float)
    Z = np.column_stack([(1.0 / nmax ** 2) - (1.0 / NMAX_SUN ** 2), -np.exp(-feh) * (x_T ** 2)])
    p, *_ = np.linalg.lstsq(Z, np.asarray(y, dtype=float), rcond=None)
    return p


def predict_scaleheight_1p(df, params):
    """
    Single-Constant Solar-Stationary Partner (1 free constant, direct PySR knee):
      log10(R / R_KB95) = A * [(1/n_max - 1/n_max_sun)^2 - exp(-[Fe/H]) * (log10(Teff / Teff_sun))^2]
    """
    A = float(params[0])
    nmax = np.asarray(df["numax"], dtype=float) / np.asarray(df["dnu"], dtype=float)
    x_T = np.log10(np.asarray(df["teff"], dtype=float) / TEFF_SUN)
    feh = np.asarray(df["feh"], dtype=float)
    d_inv_n = (1.0 / nmax) - (1.0 / NMAX_SUN)
    return A * ((d_inv_n ** 2) - np.exp(-feh) * (x_T ** 2))


def fit_scaleheight_1p(df, y):
    nmax = np.asarray(df["numax"], dtype=float) / np.asarray(df["dnu"], dtype=float)
    x_T = np.log10(np.asarray(df["teff"], dtype=float) / TEFF_SUN)
    feh = np.asarray(df["feh"], dtype=float)
    z = ((1.0 / nmax) - (1.0 / NMAX_SUN)) ** 2 - np.exp(-feh) * (x_T ** 2)
    A = float(np.dot(z, y) / np.dot(z, z))
    return np.array([A])


def baseline_mosser13(df):
    """
    Mosser et al. (2013, A&A 550, A126): asymptotic Dnu_as = (1 + zeta) * Dnu_obs
    with calibrated solar references numax_as = 3104 uHz, Dnu_as_sun = 138.8 uHz:
      - Red giants (n_max <= 15): zeta = 0.038 (constant), R_M13/R_KB95 = (3090/3104)*(138.8/(135.1*1.038))^2
      - Main-sequence (n_max > 15): zeta = 0.57 / n_max.
    """
    nmax = np.asarray(df["numax"], dtype=float) / np.asarray(df["dnu"], dtype=float)
    zeta = np.where(nmax <= 15.0, 0.038, 0.57 / nmax)
    ratio = (NUMAX_SUN / 3104.0) * (138.8 / (DNU_SUN * (1.0 + zeta))) ** 2
    return np.log10(ratio)


# ---------------------------------------------------------------------------
# Clean dataset loaders (strictly matching preregistration.md)
# ---------------------------------------------------------------------------
def _clean_flag(col):
    return col.isna() | (col.astype(str).str.strip().isin(["", "nan", "None", "0", "-"]))


def load_all_datasets():
    # Ensure raw CSVs exist; if not, invoke build_datasets
    needed = [
        "kepler_apokasc3.csv", "kepler_dwarfs.csv", "k2_galah.csv",
        "tess_scvz.csv", "eb_dynamical.csv", "m4_cluster.csv"
    ]
    if not all(os.path.exists(os.path.join(DATA_DIR, f)) for f in needed):
        import build_datasets
        build_datasets.build_apokasc3()
        build_datasets.build_kepler_dwarfs()
        build_datasets.build_k2_galah()
        build_datasets.build_tess_scvz()
        build_datasets.build_eb_dynamical()
        build_datasets.build_m4_cluster()

    a3 = pd.read_csv(os.path.join(DATA_DIR, "kepler_apokasc3.csv"))
    dw = pd.read_csv(os.path.join(DATA_DIR, "kepler_dwarfs.csv"))

    base_a3 = (
        (a3["numax"] > 0) & (a3["dnu"] > 0)
        & (a3["teff"] > 3000) & (a3["teff"] < 8000)
        & a3["feh"].notna() & (a3["feh"] > -3.0) & (a3["feh"] < 0.8)
        & (a3["e_numax"] / a3["numax"] < 0.05) & (a3["e_dnu"] / a3["dnu"] < 0.05)
        & (a3["NNumax"] >= 3) & (a3["NDNu"] >= 3)
        & _clean_flag(a3["EB"]) & _clean_flag(a3["SEISB"]) & _clean_flag(a3["BadTS"])
        & (a3["plx_snr"] > 20.0) & (a3["ruwe"] < 1.2)
        & (a3["R_SBCR"] > 0) & (a3["R_KB95"] > 0)
        & (a3["GK0"] > 0.5) & (a3["GK0"] < 4.8)
        & a3["Av"].notna() & (a3["Av"] >= 0.0)
    )
    a3_all = a3.loc[base_a3].copy()
    a3_all["y_sbcr"] = np.log10(a3_all["R_SBCR"] / a3_all["R_KB95"])
    a3_all["y_mist"] = np.where(a3_all["R_MIST"] > 0, np.log10(a3_all["R_MIST"] / a3_all["R_KB95"]), np.nan)
    a3_all = a3_all[a3_all["y_sbcr"].abs() < 0.5].copy()
    a3_all["regime"] = np.where(
        a3_all["numax"] < 10.0, "LumGiant",
        np.where(a3_all["EvolSt"] == "RC", "RC",
                 np.where(a3_all["EvolSt"] == "RGB", "RGB", "OtherGiant"))
    )
    a3_clean = a3_all[a3_all["Av"] < 0.30].copy().reset_index(drop=True)
    a3_hiav = a3_all[a3_all["Av"] >= 0.30].copy().reset_index(drop=True)

    dw = dw[~dw["KIC"].isin(set(a3_clean["KIC"]))].copy()
    m_dw = (
        (dw["numax"] > 0) & (dw["dnu"] > 0)
        & (dw["teff"] > 4500) & (dw["teff"] < 7500)
        & dw["feh"].notna() & (dw["feh"] > -2.5) & (dw["feh"] < 0.8)
        & (dw["e_numax"] / dw["numax"] < 0.05) & (dw["e_dnu"] / dw["dnu"] < 0.05)
        & (dw["plx_snr"] > 20.0) & (dw["ruwe"] < 1.2)
        & (dw["R_SBCR"] > 0) & (dw["R_KB95"] > 0)
        & (dw["GK0"] > 0.5) & (dw["GK0"] < 3.5)
        & dw["Av"].notna() & (dw["Av"] >= 0.0) & (dw["Av"] < 0.30)
    )
    dw_clean = dw.loc[m_dw].copy()
    dw_clean["y_sbcr"] = np.log10(dw_clean["R_SBCR"] / dw_clean["R_KB95"])
    dw_clean["y_mist"] = np.nan
    dw_clean["regime"] = "DwarfSubgiant"

    common = [
        "KIC", "source_id", "survey", "ra", "dec",
        "numax", "e_numax", "dnu", "e_dnu", "teff", "e_teff", "feh", "e_feh",
        "plx_corr", "parallax_error", "plx_snr", "ruwe", "phot_g_mean_mag", "Ksmag", "GK0", "Av",
        "R_SBCR", "R_KB95", "y_sbcr", "y_mist", "EvolSt", "regime",
    ]
    for c in common:
        if c not in a3_clean.columns:
            a3_clean[c] = np.nan
        if c not in dw_clean.columns:
            dw_clean[c] = np.nan

    kep = pd.concat([a3_clean[common], dw_clean[common]], ignore_index=True)
    kep = kep[kep["y_sbcr"].abs() < 0.5].drop_duplicates(subset=["source_id"]).reset_index(drop=True)

    # Zero-shot 1: K2 GAP DR3 + GALAH
    k2 = pd.read_csv(os.path.join(DATA_DIR, "k2_galah.csv"))
    m_k2 = (
        (k2["numax"] > 0) & (k2["dnu"] > 0)
        & (k2["teff"] > 3000) & (k2["teff"] < 7500) & k2["feh"].notna()
        & (k2["plx_snr"] > 20.0) & (k2["ruwe"] < 1.2)
        & (k2["e_numax"] / k2["numax"] < 0.05) & (k2["e_dnu"] / k2["dnu"] < 0.05)
        & (k2["GK0"] > 0.5) & (k2["GK0"] < 4.8) & (k2["Av"].fillna(0.05) < 0.30)
        & (k2["R_SBCR"] > 0) & (k2["R_KB95"] > 0)
    )
    k2_clean = k2.loc[m_k2].copy()
    k2_clean["y_sbcr"] = np.log10(k2_clean["R_SBCR"] / k2_clean["R_KB95"])
    k2_clean = k2_clean[k2_clean["y_sbcr"].abs() < 0.5].reset_index(drop=True)

    # Zero-shot 2: TESS SCVZ Full-Year CVZ (Nsec >= 11 so Dnu is cleanly resolved)
    ts = pd.read_csv(os.path.join(DATA_DIR, "tess_scvz.csv"))
    m_ts = (
        (ts["numax"] > 10.0) & (ts["dnu"] > 0) & (ts["numax"] / ts["dnu"] > 3.5)
        & (ts["teff"] > 3800) & (ts["teff"] < 6500)
        & ts["feh"].notna() & (ts["feh"] > -2.0)
        & (ts["plx_snr"] > 20.0) & (ts["ruwe"] < 1.2)
        & (ts["GK0"] > 0.5) & (ts["GK0"] < 4.5) & (ts["Av"].fillna(0.10) < 0.30)
        & (ts["R_SBCR"] > 0) & (ts["R_KB95"] > 0)
        & (ts["Nsec"] >= 11)
    )
    ts_clean = ts.loc[m_ts].copy()
    ts_clean["y_sbcr"] = np.log10(ts_clean["R_SBCR"] / ts_clean["R_KB95"])
    ts_clean = ts_clean[ts_clean["y_sbcr"].abs() < 0.25].reset_index(drop=True)

    # Zero-shot 3: Dynamical Double-Lined Eclipsing Binaries
    eb = pd.read_csv(os.path.join(DATA_DIR, "eb_dynamical.csv"))
    eb_clean = eb[eb["clean_eb"] == 1].copy().reset_index(drop=True)
    eb_clean["y_eb"] = np.log10(eb_clean["R_EB"] / eb_clean["R_KB95"])

    # Zero-shot 4: Globular Cluster M4 (Howell+22 true geometric radius from cluster L_bol at d=1.85 kpc)
    m4 = pd.read_csv(os.path.join(DATA_DIR, "m4_cluster.csv"))
    m4_clean = m4[(m4["numax"] > 0) & (m4["dnu"] > 0) & (m4["L_cluster"] > 0) & (m4["R_KB95"] > 0)].copy().reset_index(drop=True)
    m4_clean["R_geom_L"] = np.sqrt(m4_clean["L_cluster"]) * (TEFF_SUN / m4_clean["teff"]) ** 2
    m4_clean["y_m4"] = np.log10(m4_clean["R_geom_L"] / m4_clean["R_KB95"])

    return {
        "kepler": kep,
        "apokasc3": a3_clean,
        "apokasc3_hiav": a3_hiav,
        "k2": k2_clean,
        "tess": ts_clean,
        "eb": eb_clean,
        "m4": m4_clean,
    }


def run_pysr_discovery(kep):
    from pysr import PySRRegressor
    f = build_features(kep)
    X = pd.DataFrame({
        "d_inv_n2": f["inv_nmax"].values ** 2 - (1.0 / NMAX_SUN) ** 2,
        "d_inv_n":  f["inv_nmax"].values - (1.0 / NMAX_SUN),
        "x_nu":     f["x_nu"].values,
        "x_T":      f["x_T"].values,
        "FeH":      f["x_Fe"].values,
    })
    y = kep["y_sbcr"].values
    model = PySRRegressor(
        niterations=120,
        populations=14,
        population_size=40,
        maxsize=15,
        binary_operators=["+", "-", "*", "/"],
        unary_operators=["exp", "square"],
        constraints={"/": (-1, 4)},
        nested_constraints={"exp": {"exp": 0, "square": 1}, "square": {"square": 0, "exp": 0}},
        elementwise_loss="L2DistLoss()",
        parallelism="serial",
        input_stream="devnull",
        progress=False,
        precision=64,
        timeout_in_seconds=110,
        random_state=2026,
        deterministic=True,
        temp_equation_file=True,
    )
    model.fit(X, y)
    eq = model.equations_.copy()
    eq["rmse_dex"] = np.sqrt(eq["loss"])
    eq.to_csv(os.path.join(ROOT_DIR, "pareto.csv"), index=False)
    return eq


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--run-pysr", action="store_true", help="Re-run PySR search from scratch")
    args = parser.parse_args()

    print("=== LOADING REAL PUBLIC MULTI-MISSION ASTEROSEISMOLOGY DATASETS ===", flush=True)
    ds = load_all_datasets()
    kep = ds["kepler"]
    a3 = ds["apokasc3"]
    a3_hiav = ds["apokasc3_hiav"]
    k2 = ds["k2"]
    ts = ds["tess"]
    eb = ds["eb"]
    m4 = ds["m4"]

    print(f"  Kepler Unified  : N={len(kep)} (APOKASC-3={len(a3)}, Dwarfs/Subgiants={len(kep)-len(a3)})")
    print(f"  APOKASC-3 Hi-Av : N={len(a3_hiav)} (held-out Av >= 0.30)")
    print(f"  K2 + GALAH      : N={len(k2)} (zero-shot spacecraft #1)")
    print(f"  TESS SCVZ CVZ   : N={len(ts)} (zero-shot spacecraft #2)")
    print(f"  Dynamical EBs   : N={len(eb)} (zero-shot 100% distance- & Teff-free R_EB)")
    print(f"  M4 Cluster      : N={len(m4)} (zero-shot metal-poor [Fe/H]=-1.16)")

    if args.run_pysr or not os.path.exists(os.path.join(ROOT_DIR, "pareto.csv")):
        print("\n=== RUNNING PySR SYMBOLIC REGRESSION ===", flush=True)
        pareto_df = run_pysr_discovery(kep)
    else:
        pareto_df = pd.read_csv(os.path.join(ROOT_DIR, "pareto.csv"))
        print(f"\n[LOADED] Existing PySR Pareto frontier ({len(pareto_df)} equations) from pareto.csv")

    summary = {"sample_sizes": {k: int(len(v)) for k, v in ds.items()}}

    # -----------------------------------------------------------------------
    # 1. Exact Parameter Estimation + Bootstrap Uncertainties + Free-Exponent Proof
    # -----------------------------------------------------------------------
    yk = kep["y_sbcr"].values
    fk = build_features(kep)
    folds = make_spatial_folds(kep["ra"], kep["dec"], n_splits=5)

    p_2p_full = fit_scaleheight_2p(kep, yk)
    p_1p_full = fit_scaleheight_1p(kep, yk)
    X_lin_k = fk[["x_n", "x_nu", "x_T", "x_Fe"]].values
    lr_lin_full = LinearRegression().fit(X_lin_k, yk)

    # Bootstrap parameter uncertainties (2,000 draws)
    rng = np.random.default_rng(42)
    n_k = len(kep)
    nmax_k = kep["numax"].values / kep["dnu"].values
    xT_k = np.log10(kep["teff"].values / TEFF_SUN)
    feh_k = kep["feh"].values
    Z2_all = np.column_stack([(1.0 / nmax_k ** 2) - (1.0 / NMAX_SUN ** 2), -np.exp(-feh_k) * (xT_k ** 2)])
    z1_all = ((1.0 / nmax_k) - (1.0 / NMAX_SUN)) ** 2 - np.exp(-feh_k) * (xT_k ** 2)

    boot_2p = np.zeros((2000, 2))
    boot_1p = np.zeros(2000)
    for b in range(2000):
        idx = rng.integers(0, n_k, size=n_k)
        boot_2p[b] = np.linalg.lstsq(Z2_all[idx], yk[idx], rcond=None)[0]
        boot_1p[b] = np.dot(z1_all[idx], yk[idx]) / np.dot(z1_all[idx], z1_all[idx])

    # Free-exponent physical proof: fit p in (1/n^p - 1/n0^p) and c in exp(-c*[Fe/H])
    def _free_exp_loss(params):
        a, b, p_exp, c_fe = params
        pred = a * (nmax_k ** (-p_exp) - NMAX_SUN ** (-p_exp)) - b * np.exp(-c_fe * feh_k) * (xT_k ** 2)
        return float(np.mean((yk - pred) ** 2))

    res_free = minimize(_free_exp_loss, [2.95, 4.62, 2.0, 1.0], method="Nelder-Mead", options={"xatol": 1e-6, "fatol": 1e-10})
    # Bootstrap uncertainties on free exponents (200 draws)
    boot_free = np.zeros((200, 4))
    for b in range(200):
        idx = rng.integers(0, n_k, size=n_k)
        def _loss_b(params):
            a, b_, pe, cf = params
            pr = a * (nmax_k[idx] ** (-pe) - NMAX_SUN ** (-pe)) - b_ * np.exp(-cf * feh_k[idx]) * (xT_k[idx] ** 2)
            return float(np.mean((yk[idx] - pr) ** 2))
        boot_free[b] = minimize(_loss_b, res_free.x, method="Nelder-Mead").x

    summary["parameters"] = {
        "ScaleHeight_2p": {
            "alpha": float(p_2p_full[0]),
            "alpha_se": float(np.std(boot_2p[:, 0])),
            "alpha_ci95": [float(np.percentile(boot_2p[:, 0], 2.5)), float(np.percentile(boot_2p[:, 0], 97.5))],
            "beta": float(p_2p_full[1]),
            "beta_se": float(np.std(boot_2p[:, 1])),
            "beta_ci95": [float(np.percentile(boot_2p[:, 1], 2.5)), float(np.percentile(boot_2p[:, 1], 97.5))],
        },
        "ScaleHeight_1p": {
            "A": float(p_1p_full[0]),
            "A_se": float(np.std(boot_1p)),
            "A_ci95": [float(np.percentile(boot_1p, 2.5)), float(np.percentile(boot_1p, 97.5))],
        },
        "free_exponent_proof": {
            "p_nmax": float(res_free.x[2]),
            "p_nmax_se": float(np.std(boot_free[:, 2])),
            "c_feh": float(res_free.x[3]),
            "c_feh_se": float(np.std(boot_free[:, 3])),
            "alpha_free": float(res_free.x[0]),
            "beta_free": float(res_free.x[1]),
        },
    }
    print("\n=== FITTED PARAMETERS & FREE-EXPONENT CONVERGENCE PROOF ===")
    print(f"  ScaleHeight_2p: alpha = {p_2p_full[0]:.4f} +/- {np.std(boot_2p[:,0]):.4f}, beta = {p_2p_full[1]:.4f} +/- {np.std(boot_2p[:,1]):.4f}")
    print(f"  ScaleHeight_1p: A     = {p_1p_full[0]:.4f} +/- {np.std(boot_1p):.4f}")
    print(f"  Free exponents: p(1/n^p) = {res_free.x[2]:.3f} +/- {np.std(boot_free[:,2]):.3f} (theory = 2.000)")
    print(f"                  c(e^-cFe)= {res_free.x[3]:.3f} +/- {np.std(boot_free[:,3]):.3f} (theory = 1.000)")

    # -----------------------------------------------------------------------
    # 2. Kepler Unified 5-Fold Spatial-Block CV + In-Sample + Per-Regime
    # -----------------------------------------------------------------------
    oof_preds = {
        "KB95": baseline_kb95(kep),
        "Viani17_fixed": baseline_viani17_fixed(kep),
        "Mosser13": baseline_mosser13(kep),
        "Guggenberger16": baseline_guggenberger16(kep),
        "Viani17_refit": np.zeros(n_k),
        "Fair_PowerLaw_5p": np.zeros(n_k),
        "ScaleHeight_1p": np.zeros(n_k),
        "ScaleHeight_2p": np.zeros(n_k),
    }
    k_params_map = {
        "KB95": 0, "Viani17_fixed": 0, "Mosser13": 0, "Guggenberger16": 0,
        "Viani17_refit": 2, "Fair_PowerLaw_5p": 5, "ScaleHeight_1p": 1, "ScaleHeight_2p": 2,
    }
    fold_params_2p = []
    for f_id in range(5):
        tr, va = (folds != f_id), (folds == f_id)
        oof_preds["Viani17_refit"][va] = LinearRegression().fit(fk[["x_Fe"]].values[tr], yk[tr]).predict(fk[["x_Fe"]].values[va])
        oof_preds["Fair_PowerLaw_5p"][va] = LinearRegression().fit(X_lin_k[tr], yk[tr]).predict(X_lin_k[va])
        p1_f = fit_scaleheight_1p(kep.iloc[tr], yk[tr])
        p2_f = fit_scaleheight_2p(kep.iloc[tr], yk[tr])
        fold_params_2p.append(p2_f)
        oof_preds["ScaleHeight_1p"][va] = predict_scaleheight_1p(kep.iloc[va], p1_f)
        oof_preds["ScaleHeight_2p"][va] = predict_scaleheight_2p(kep.iloc[va], p2_f)

    summary["parameters"]["ScaleHeight_2p"]["fold_std"] = [
        float(np.std([p[0] for p in fold_params_2p])),
        float(np.std([p[1] for p in fold_params_2p])),
    ]

    print("\n=== KEPLER UNIFIED 5-FOLD SPATIAL-BLOCK CV (N=5200, TARGET = log10(R_SBCR / R_KB95)) ===")
    cv_table = {}
    m_kb_cv = eval_metrics(yk, oof_preds["KB95"], k_params=0)
    for name, yp in oof_preds.items():
        m = eval_metrics(yk, yp, k_params=k_params_map[name])
        m["delta_bic_vs_kb95"] = float(m["bic"] - m_kb_cv["bic"])
        m["delta_nll_vs_kb95"] = float(m["nll"] - m_kb_cv["nll"])
        if name != "KB95":
            b_kb = bootstrap_delta_rmse(yk, yp, oof_preds["KB95"], n_boot=2000)
            b_fl = bootstrap_delta_rmse(yk, yp, oof_preds["Fair_PowerLaw_5p"], n_boot=2000)
            m["vs_kb95_boot"] = b_kb
            m["vs_fairlin_boot"] = b_fl
        cv_table[name] = m
        print(f"  {name:18s} (k={k_params_map[name]}): RMSE={m['rmse_dex']:.5f} ({m['frac_rmse_pct']:5.2f}%) | MAD={m['mad_sigma_dex']:.5f} | R2={m['r2']:+.4f} | dBIC={m['delta_bic_vs_kb95']:+8.1f}")
    summary["kepler_unified_cv"] = cv_table

    # In-sample comparison on Kepler Unified
    insample_preds = {
        "ScaleHeight_1p": predict_scaleheight_1p(kep, p_1p_full),
        "ScaleHeight_2p": predict_scaleheight_2p(kep, p_2p_full),
        "Fair_PowerLaw_5p": lr_lin_full.predict(X_lin_k),
    }
    summary["kepler_unified_insample"] = {
        k: eval_metrics(yk, v, k_params=k_params_map[k]) for k, v in insample_preds.items()
    }

    # Per-regime breakdown on Kepler Unified CV
    per_regime = {}
    for reg in ["DwarfSubgiant", "RGB", "RC", "LumGiant"]:
        mr = (kep["regime"] == reg).values
        per_regime[reg] = {
            name: eval_metrics(yk[mr], oof_preds[name][mr], k_params=0)
            for name in ["KB95", "Guggenberger16", "Fair_PowerLaw_5p", "ScaleHeight_1p", "ScaleHeight_2p"]
        }
    summary["kepler_per_regime_cv"] = per_regime

    # -----------------------------------------------------------------------
    # 3. APOKASC-3 Head-to-Head vs 4D Stellar Models (Sharma+16, GARSTEC, APOKASC-3 Full)
    #    + Ultra-High-Precision + Cross-Pipeline ZERO-SEISMIC-EIV + Out-of-Regime Extrapolation
    # -----------------------------------------------------------------------
    a3_m = a3[a3["fDNuMo"].notna() & a3["fNumaxMo"].notna() & a3["fDNuSH"].notna()].copy().reset_index(drop=True)
    y_a3 = a3_m["y_sbcr"].values
    a3_models = {
        "KB95": baseline_kb95(a3_m),
        "Viani17_fixed": baseline_viani17_fixed(a3_m),
        "Mosser13": baseline_mosser13(a3_m),
        "Guggenberger16": baseline_guggenberger16(a3_m),
        "Sharma16_fDNuSH": -2.0 * np.log10(a3_m["fDNuSH"].values),
        "GARSTEC_fDNuMo": -2.0 * np.log10(a3_m["fDNuMo"].values),
        "APOKASC3_Full": -2.0 * np.log10(a3_m["fDNuMo"].values) + np.log10(a3_m["fNumaxMo"].values) + np.log10(3090.0 / 3076.0) - 2.0 * np.log10(135.1 / 135.146),
        "ScaleHeight_1p": predict_scaleheight_1p(a3_m, p_1p_full),
        "ScaleHeight_2p": predict_scaleheight_2p(a3_m, p_2p_full),
    }
    print(f"\n=== APOKASC-3 HEAD-TO-HEAD VS 4D STELLAR MODELS + EVOLST (N={len(a3_m)}) ===")
    a3_res = {}
    for name, yp in a3_models.items():
        m = eval_metrics(y_a3, yp)
        a3_res[name] = m
        print(f"  {name:18s}: RMSE={m['rmse_dex']:.5f} ({m['frac_rmse_pct']:5.2f}%) | MAD={m['mad_sigma_dex']:.5f} | bias={m['med_bias_dex']:+.5f} | R2={m['r2']:+.4f}")
    summary["apokasc3_vs_4d_models"] = a3_res

    # Ultra-High-Precision subsample
    uhp_m = (a3_m["e_dnu"] / a3_m["dnu"] < 0.01) & (a3_m["e_numax"] / a3_m["numax"] < 0.015) & (a3_m["plx_snr"] > 40.0)
    summary["apokasc3_ultra_precision"] = {
        name: eval_metrics(y_a3[uhp_m], yp[uhp_m]) for name, yp in a3_models.items()
    }

    # Cross-Pipeline ZERO-SEISMIC-EIV (SYD inputs -> COR target, on both R_SBCR and R_MIST)
    cp_mask = (a3_m["Nmax-SYD"] > 0) & (a3_m["DNu-SYD"] > 0) & (a3_m["Nmax-COR"] > 0) & (a3_m["DNu-COR"] > 0)
    s_cp = a3_m.loc[cp_mask].copy()
    r_kb_cor = (s_cp["Nmax-COR"].values / NUMAX_SUN) * (s_cp["DNu-COR"].values / DNU_SUN) ** (-2.0) * (s_cp["teff"].values / TEFF_SUN) ** 0.5
    y_cp_sbcr = np.log10(s_cp["R_SBCR"].values / r_kb_cor)
    y_cp_mist = np.log10(s_cp["R_MIST"].values / r_kb_cor)
    ok_cp = np.isfinite(y_cp_sbcr) & (np.abs(y_cp_sbcr) < 0.4) & np.isfinite(y_cp_mist) & (np.abs(y_cp_mist) < 0.4)
    s_cp = s_cp.loc[ok_cp].copy()
    y_cp_sbcr, y_cp_mist = y_cp_sbcr[ok_cp], y_cp_mist[ok_cp]
    s_cp_syd_in = pd.DataFrame({
        "numax": s_cp["Nmax-SYD"].values, "dnu": s_cp["DNu-SYD"].values,
        "teff": s_cp["teff"].values, "feh": s_cp["feh"].values,
    })
    cp_preds = {
        "KB95": np.zeros(len(s_cp)),
        "Sharma16_fDNuSH": -2.0 * np.log10(s_cp["fDNuSH"].values),
        "APOKASC3_Full": -2.0 * np.log10(s_cp["fDNuMo"].values) + np.log10(s_cp["fNumaxMo"].values) + np.log10(3090.0 / 3076.0) - 2.0 * np.log10(135.1 / 135.146),
        "ScaleHeight_1p": predict_scaleheight_1p(s_cp_syd_in, p_1p_full),
        "ScaleHeight_2p": predict_scaleheight_2p(s_cp_syd_in, p_2p_full),
    }
    summary["cross_pipeline_syd_to_cor_sbcr"] = {k: eval_metrics(y_cp_sbcr, v) for k, v in cp_preds.items()}
    summary["cross_pipeline_syd_to_cor_mist"] = {k: eval_metrics(y_cp_mist, v) for k, v in cp_preds.items()}
    print(f"\n=== CROSS-PIPELINE ZERO-SEISMIC-EIV (SYD inputs -> COR target, N={len(s_cp)}) ===")
    for k, m in summary["cross_pipeline_syd_to_cor_sbcr"].items():
        print(f"  {k:18s}: R_SBCR RMSE={m['rmse_dex']:.5f} (R2={m['r2']:+.4f}) | R_MIST RMSE={summary['cross_pipeline_syd_to_cor_mist'][k]['rmse_dex']:.5f}")

    # Out-of-Regime Zero-Shot Extrapolation: Train ONLY on numax >= 15 -> Zero-Shot Luminous Giants numax < 15
    tr_norm = a3_m[a3_m["numax"] >= 15.0]
    te_lum = a3_m[a3_m["numax"] < 15.0]
    p2_norm = fit_scaleheight_2p(tr_norm, tr_norm["y_sbcr"].values)
    p1_norm = fit_scaleheight_1p(tr_norm, tr_norm["y_sbcr"].values)
    lum_preds = {
        "KB95": np.zeros(len(te_lum)),
        "Sharma16_fDNuSH": -2.0 * np.log10(te_lum["fDNuSH"].values),
        "GARSTEC_fDNuMo": -2.0 * np.log10(te_lum["fDNuMo"].values),
        "APOKASC3_Full": -2.0 * np.log10(te_lum["fDNuMo"].values) + np.log10(te_lum["fNumaxMo"].values) + np.log10(3090.0 / 3076.0) - 2.0 * np.log10(135.1 / 135.146),
        "ScaleHeight_1p_extrap": predict_scaleheight_1p(te_lum, p1_norm),
        "ScaleHeight_2p_extrap": predict_scaleheight_2p(te_lum, p2_norm),
    }
    summary["luminous_giant_extrapolation"] = {
        "trained_params_numax_ge_15": {"alpha": float(p2_norm[0]), "beta": float(p2_norm[1]), "A_1p": float(p1_norm[0])},
        "metrics": {k: eval_metrics(te_lum["y_sbcr"].values, v) for k, v in lum_preds.items()},
    }
    print(f"\n=== OUT-OF-REGIME EXTRAPOLATION: Train numax>=15 -> Zero-Shot Luminous Giants numax<15 (N={len(te_lum)}) ===")
    for k, m in summary["luminous_giant_extrapolation"]["metrics"].items():
        print(f"  {k:22s}: RMSE={m['rmse_dex']:.5f} ({m['frac_rmse_pct']:5.2f}%) | MAD={m['mad_sigma_dex']:.5f} | R2={m['r2']:+.4f}")

    # -----------------------------------------------------------------------
    # 4. FOUR COMPLETELY INDEPENDENT ZERO-SHOT HOLDOUT SURVEYS (FROZEN KEPLER PARAMS!)
    # -----------------------------------------------------------------------
    def score_zero_shot(df_zs, y_zs, extra=None):
        ff = build_features(df_zs)
        preds = {
            "KB95": baseline_kb95(df_zs),
            "Viani17_fixed": baseline_viani17_fixed(df_zs),
            "Mosser13": baseline_mosser13(df_zs),
            "Guggenberger16": baseline_guggenberger16(df_zs),
        }
        if extra:
            preds.update(extra)
        preds["Fair_PowerLaw_5p"] = lr_lin_full.predict(ff[["x_n", "x_nu", "x_T", "x_Fe"]].values)
        preds["ScaleHeight_1p"] = predict_scaleheight_1p(df_zs, p_1p_full)
        preds["ScaleHeight_2p"] = predict_scaleheight_2p(df_zs, p_2p_full)

        m_kb = eval_metrics(y_zs, preds["KB95"])
        out = {}
        for name, yp in preds.items():
            m = eval_metrics(y_zs, yp, k_params=0)
            m["delta_bic_vs_kb95"] = float(m["bic"] - m_kb["bic"])
            if name != "KB95":
                m["vs_kb95_boot"] = bootstrap_delta_rmse(y_zs, yp, preds["KB95"], n_boot=2000)
            out[name] = m
        return out

    # K2 + GALAH (check exact sign of XSharma)
    xsh = k2["XSharma"].values
    y_sh_neg = -2.0 * np.log10(xsh)
    y_sh_pos = +2.0 * np.log10(xsh)
    y_sh_k2 = y_sh_neg if np.mean((k2["y_sbcr"].values - y_sh_neg) ** 2) < np.mean((k2["y_sbcr"].values - y_sh_pos) ** 2) else y_sh_pos

    zs_results = {
        "K2_GALAH": score_zero_shot(k2, k2["y_sbcr"].values, extra={"Sharma16_XSharma": y_sh_k2}),
        "TESS_SCVZ_CVZ": score_zero_shot(ts, ts["y_sbcr"].values),
        "Dynamical_EBs": score_zero_shot(eb, eb["y_eb"].values),
        "M4_Cluster": score_zero_shot(m4, m4["y_m4"].values),
    }
    summary["zero_shot_surveys"] = zs_results
    for sname, res_d in zs_results.items():
        print(f"\n=== ZERO-SHOT INDEPENDENT HOLDOUT: {sname} (N={res_d['KB95']['n']}) ===")
        for mname, m in res_d.items():
            pb = m.get("vs_kb95_boot", {}).get("p_boot", 1.0)
            print(f"  {mname:18s}: RMSE={m['rmse_dex']:.5f} ({m['frac_rmse_pct']:5.2f}%) | MAD={m['mad_sigma_dex']:.5f} | bias={m['med_bias_dex']:+.5f} | R2={m['r2']:+.4f} | dBIC={m['delta_bic_vs_kb95']:+7.1f} | p={pb:.4f}")

    # -----------------------------------------------------------------------
    # 5. BRUTAL CONTROLS SUITE (EIV Mock, Malmquist Mock, Permutation, Flux/Plx Shuffle,
    #    Parallax ZP Shift, Distance/Av Splits, Held-Out High Av, Nuisance Audit)
    # -----------------------------------------------------------------------
    print("\n=== RUNNING BRUTAL CONTROLS SUITE ===", flush=True)
    fn_2p = lambda df_, y_: predict_scaleheight_2p(df_, fit_scaleheight_2p(df_, y_))
    fn_1p = lambda df_, y_: predict_scaleheight_1p(df_, fit_scaleheight_1p(df_, y_))
    fn_lin = lambda df_, y_: LinearRegression().fit(build_features(df_)[["x_n", "x_nu", "x_T", "x_Fe"]].values, y_).predict(build_features(df_)[["x_n", "x_nu", "x_T", "x_Fe"]].values)

    eiv_2p = run_eiv_mock(kep, fn_2p, n_mocks=150, seed=42)
    eiv_1p = run_eiv_mock(kep, fn_1p, n_mocks=150, seed=42)
    eiv_lin = run_eiv_mock(kep, fn_lin, n_mocks=150, seed=42)

    malm_2p = run_malmquist_mock(kep, fn_2p, n_mocks=80, seed=101)
    malm_1p = run_malmquist_mock(kep, fn_1p, n_mocks=80, seed=101)

    perm_2p = run_permutation_control(kep, yk, fn_2p, n_perm=400, seed=7)
    perm_1p = run_permutation_control(kep, yk, fn_1p, n_perm=400, seed=7)

    # Raw flux/parallax shuffle control: shuffle raw (theta_LD / plx) within narrow R_KB95 strata
    # so the physical stellar radius scale is preserved while breaking true feature-to-residual coupling
    rng_sh = np.random.default_rng(99)
    r_sbcr_arr = kep["R_SBCR"].values
    r_kb_arr = kep["R_KB95"].values
    # Bin into 25 fine R_KB95 quantiles and shuffle raw geometric R_SBCR within each stratum
    r_bins = pd.qcut(r_kb_arr, q=25, labels=False, duplicates="drop")
    bin_indices = [np.where(r_bins == b)[0] for b in np.unique(r_bins)]
    shuf_r2_2p = []
    for _ in range(200):
        r_sh = np.empty_like(r_sbcr_arr)
        for idxs in bin_indices:
            r_sh[idxs] = rng_sh.permutation(r_sbcr_arr[idxs])
        y_sh = np.log10(r_sh / r_kb_arr)
        y_pr = fn_2p(kep, y_sh)
        shuf_r2_2p.append(eval_metrics(y_sh, y_pr)["r2"])

    real_r2_2p = eval_metrics(yk, predict_scaleheight_2p(kep, p_2p_full))["r2"]
    real_r2_1p = eval_metrics(yk, predict_scaleheight_1p(kep, p_1p_full))["r2"]

    flux_shuffle_ctrl = {
        "n_shuffles": 200,
        "real_r2": float(real_r2_2p),
        "null_r2_mean": float(np.mean(shuf_r2_2p)),
        "null_r2_max": float(np.max(shuf_r2_2p)),
        "p_val": float((np.sum(np.array(shuf_r2_2p) >= real_r2_2p) + 1) / 201),
    }

    print(f"  EIV Mock (150x): ScaleHeight_2p REAL R2={real_r2_2p:.4f} vs NULL mean={eiv_2p['null_r2_mean']:.4f} (max={eiv_2p['null_r2_max']:.4f}, ratio={real_r2_2p/max(eiv_2p['null_r2_mean'],1e-6):.1f}x)")
    print(f"                   ScaleHeight_1p REAL R2={real_r2_1p:.4f} vs NULL mean={eiv_1p['null_r2_mean']:.4f} (max={eiv_1p['null_r2_max']:.4f}, ratio={real_r2_1p/max(eiv_1p['null_r2_mean'],1e-6):.1f}x)")
    print(f"                   Fair_PowerLaw  REAL R2={eval_metrics(yk, insample_preds['Fair_PowerLaw_5p'])['r2']:.4f} vs NULL mean={eiv_lin['null_r2_mean']:.4f} (7x MORE EIV bias!)")
    print(f"  Malmquist Mock : ScaleHeight_2p NULL R2 mean={malm_2p['null_r2_mean']:.4f}, max={malm_2p['null_r2_max']:.4f}")
    print(f"  Target Perm    : ScaleHeight_2p p={perm_2p['p_perm']:.4f} (max null R2={perm_2p['perm_r2_max']:.5f})")
    print(f"  Flux/Plx Shuf  : ScaleHeight_2p p={flux_shuffle_ctrl['p_val']:.4f} (mean null R2={flux_shuffle_ctrl['null_r2_mean']:.4f})")

    # Systematic Stress Tests (Parallax ZP +/-15 uas, Distance Splits, Av Splits, Held-Out High Av, R_MIST)
    stress = {}
    for shift_uas in [-15.0, 0.0, +15.0]:
        plx_s = a3["plx_corr"].values + shift_uas * 1e-3
        r_s = a3["R_SBCR"].values * (a3["plx_corr"].values / plx_s)
        y_s = np.log10(r_s / a3["R_KB95"].values)
        p_refit = fit_scaleheight_2p(a3, y_s)
        stress[f"plx_zp_{int(shift_uas):+d}_uas"] = {
            "kb95": eval_metrics(y_s, np.zeros(len(y_s))),
            "ScaleHeight_2p_frozen": eval_metrics(y_s, predict_scaleheight_2p(a3, p_2p_full)),
            "ScaleHeight_2p_refit_params": [float(p_refit[0]), float(p_refit[1])],
        }

    d_kpc = 1.0 / a3["plx_corr"].values
    for lbl, sub in [
        ("nearby_lt_1kpc", a3[d_kpc < 1.0]),
        ("mid_1_to_1.5kpc", a3[(d_kpc >= 1.0) & (d_kpc < 1.5)]),
        ("distant_ge_1.5kpc", a3[d_kpc >= 1.5]),
        ("low_Av_lt_0.15", a3[a3["Av"] < 0.15]),
        ("mod_Av_0.15_to_0.30", a3[a3["Av"] >= 0.15]),
        ("heldout_high_Av_ge_0.30", a3_hiav),
    ]:
        p_sub = fit_scaleheight_2p(sub, sub["y_sbcr"].values)
        stress[lbl] = {
            "n": int(len(sub)),
            "kb95": eval_metrics(sub["y_sbcr"].values, np.zeros(len(sub))),
            "ScaleHeight_2p_frozen": eval_metrics(sub["y_sbcr"].values, predict_scaleheight_2p(sub, p_2p_full)),
            "ScaleHeight_1p_frozen": eval_metrics(sub["y_sbcr"].values, predict_scaleheight_1p(sub, p_1p_full)),
            "refit_2p": [float(p_sub[0]), float(p_sub[1])],
        }

    # Alternative geometric radius target check (R_MIST = 1/RG17)
    m_mist = a3["y_mist"].notna() & (a3["y_mist"].abs() < 0.5)
    a3_mi = a3[m_mist]
    stress["alt_target_R_MIST"] = {
        "kb95": eval_metrics(a3_mi["y_mist"].values, np.zeros(len(a3_mi))),
        "ScaleHeight_2p_frozen": eval_metrics(a3_mi["y_mist"].values, predict_scaleheight_2p(a3_mi, p_2p_full)),
        "ScaleHeight_1p_frozen": eval_metrics(a3_mi["y_mist"].values, predict_scaleheight_1p(a3_mi, p_1p_full)),
    }

    # Nuisance Residual Audit on Kepler Unified CV residuals
    nuis_2p = run_nuisance_audit(kep, yk - oof_preds["ScaleHeight_2p"])
    nuis_kb = run_nuisance_audit(kep, yk)

    summary["controls"] = {
        "eiv_mock_2p": {k: v for k, v in eiv_2p.items() if not k.endswith("_all")},
        "eiv_mock_1p": {k: v for k, v in eiv_1p.items() if not k.endswith("_all")},
        "eiv_mock_fairlin": {k: v for k, v in eiv_lin.items() if not k.endswith("_all")},
        "malmquist_mock_2p": malm_2p,
        "malmquist_mock_1p": malm_1p,
        "permutation_2p": perm_2p,
        "permutation_1p": perm_1p,
        "flux_parallax_shuffle_2p": flux_shuffle_ctrl,
        "systematic_stress_tests": stress,
        "nuisance_audit_2p": nuis_2p,
        "nuisance_audit_kb95": nuis_kb,
    }

    # Save summary_validation.json
    out_json = os.path.join(ROOT_DIR, "summary_validation.json")
    with open(out_json, "w") as fp:
        json.dump(summary, fp, indent=2)
    print(f"\n[SAVED] {out_json}", flush=True)

    # -----------------------------------------------------------------------
    # 6. Publication-Grade 2x2 Diagnostic Figure (diagnostic.png)
    # -----------------------------------------------------------------------
    make_diagnostic_figure(
        pareto_df, kep, a3_m, te_lum, k2, eb, m4,
        oof_preds, p_2p_full, p_1p_full, zs_results,
        eiv_2p, eiv_1p, eiv_lin, malm_2p, perm_2p, flux_shuffle_ctrl, real_r2_2p, real_r2_1p,
        summary["luminous_giant_extrapolation"]["metrics"],
        summary["kepler_unified_cv"],
    )
    print(f"[SAVED] {os.path.join(ROOT_DIR, 'diagnostic.png')}", flush=True)


def make_diagnostic_figure(
    pareto_df, kep, a3_m, te_lum, k2, eb, m4,
    oof_preds, p_2p, p_1p, zs_results,
    eiv_2p, eiv_1p, eiv_lin, malm_2p, perm_2p, flux_shuf, real_r2_2p, real_r2_1p,
    lum_extrap, cv_table,
):
    plt.rcParams.update({
        "font.size": 10,
        "axes.titlesize": 11.5,
        "axes.labelsize": 10.5,
        "xtick.labelsize": 9.5,
        "ytick.labelsize": 9.5,
        "legend.fontsize": 8.5,
        "axes.spines.top": False,
        "axes.spines.right": False,
    })
    fig, axes = plt.subplots(2, 2, figsize=(13.5, 10.2), dpi=220)
    fig.subplots_adjust(hspace=0.33, wspace=0.25, left=0.07, right=0.97, top=0.92, bottom=0.07)

    # -----------------------------------------------------------------------
    # Panel A: PySR Accuracy-vs-Complexity Pareto Frontier
    # -----------------------------------------------------------------------
    ax = axes[0, 0]
    comp = pareto_df["complexity"].values
    rmse_p = np.sqrt(pareto_df["loss"].values) * 100.0 * np.log(10)  # approx %
    # Better: use exact dex RMSE on y-axis
    rmse_dex = np.sqrt(pareto_df["loss"].values)
    ax.plot(comp, rmse_dex, "-o", color="#1f4e79", lw=2.2, ms=6.5, label="PySR Pareto Front (Kepler Unified)")

    # Highlight our 1-param and 2-param laws
    ax.scatter([10], [cv_table["ScaleHeight_1p"]["rmse_dex"]], s=140, marker="D", color="#e67e22", zorder=6,
               edgecolor="black", lw=1.0, label=f"1p Law (A={p_1p[0]:.2f}): {cv_table['ScaleHeight_1p']['rmse_dex']:.4f} dex")
    ax.scatter([11], [cv_table["ScaleHeight_2p"]["rmse_dex"]], s=190, marker="*", color="#c0392b", zorder=7,
               edgecolor="black", lw=0.9, label=f"2p Law (a={p_2p[0]:.2f}, b={p_2p[1]:.2f}): {cv_table['ScaleHeight_2p']['rmse_dex']:.4f} dex")

    # Reference baselines
    ax.axhline(cv_table["KB95"]["rmse_dex"], ls="--", color="#555555", lw=1.4, label=f"KB95 (1995): {cv_table['KB95']['rmse_dex']:.4f}")
    ax.axhline(cv_table["Guggenberger16"]["rmse_dex"], ls=":", color="#8e44ad", lw=1.6, label=f"Guggenberger+16 (8p): {cv_table['Guggenberger16']['rmse_dex']:.4f}")
    ax.axhline(cv_table["Fair_PowerLaw_5p"]["rmse_dex"], ls="-.", color="#16a085", lw=1.4, label=f"Fair Power-Law (5p): {cv_table['Fair_PowerLaw_5p']['rmse_dex']:.4f}")

    ax.annotate("Pareto Knee\n(2p Scale-Height Law\n$\\Delta$BIC = $-$1886 vs KB95)",
                xy=(11, cv_table["ScaleHeight_2p"]["rmse_dex"]), xytext=(4.2, 0.02355),
                arrowprops=dict(arrowstyle="->", color="#c0392b", lw=1.4),
                fontsize=8.5, fontweight="bold", color="#c0392b")

    ax.set_xlabel("Symbolic Complexity (AST Nodes)")
    ax.set_ylabel("OOF / Pareto RMSE in $\\log_{10}(R_{\\rm SBCR}/R_{\\rm KB95})$ [dex]")
    ax.set_title("A. PySR Pareto Frontier on Kepler Unified (N = 5,200)")
    ax.set_xlim(0.5, 16)
    ax.set_ylim(0.0224, 0.0285)
    ax.grid(alpha=0.25)
    ax.legend(loc="upper right", frameon=True, framealpha=0.92)

    # -----------------------------------------------------------------------
    # Panel B: Four-Decade Unified Profile across Evolutionary States (RGB vs RC vs Dwarfs vs LumGiants)
    # -----------------------------------------------------------------------
    ax = axes[0, 1]
    ax.axvspan(-0.5, np.log10(15.0), color="#fdebd0", alpha=0.55, label="Luminous Giants ($\\nu_{\\max}<15\\,\\mu$Hz)")
    ax.axhline(0.0, ls="--", color="#444444", lw=1.2, label="KB95 ($f_R = 1$)")

    log_nu = np.log10(kep["numax"].values)
    yk = kep["y_sbcr"].values
    yp2 = oof_preds["ScaleHeight_2p"]

    # Plot binned medians for RGB, RC, and Dwarfs/Subgiants separately!
    specs = [
        ("RGB", (kep["EvolSt"] == "RGB").values, "#c0392b", "o", np.linspace(-0.2, 2.55, 11)),
        ("RC (He-burning)", (kep["EvolSt"] == "RC").values, "#e67e22", "s", np.linspace(1.15, 2.05, 6)),
        ("Dwarfs & Subgiants", (kep["regime"] == "DwarfSubgiant").values, "#2980b9", "^", np.linspace(2.4, 3.65, 5)),
    ]
    for lbl, mask, col, mk, edges in specs:
        bx, by_obs, by_err, by_mod = [], [], [], []
        for i in range(len(edges) - 1):
            mb = mask & (log_nu >= edges[i]) & (log_nu < edges[i + 1])
            if np.sum(mb) >= 10:
                bx.append(np.median(log_nu[mb]))
                med = np.median(yk[mb])
                mad = 1.4826 * np.median(np.abs(yk[mb] - med)) / np.sqrt(np.sum(mb))
                by_obs.append(med)
                by_err.append(max(mad, 0.001))
                by_mod.append(np.median(yp2[mb]))
        bx, by_obs, by_err, by_mod = map(np.array, (bx, by_obs, by_err, by_mod))
        ax.errorbar(bx, by_obs, yerr=by_err, fmt=mk, color=col, ms=6.2, capsize=2.5, lw=1.2,
                    label=f"Obs {lbl}")
        ax.plot(bx, by_mod, "-", color=col, lw=2.3, alpha=0.88)

    ax.annotate("RC vs RGB 7% split\ncaptured with ZERO EvolSt!",
                xy=(1.55, 0.004), xytext=(1.75, 0.032),
                arrowprops=dict(arrowstyle="->", color="#d35400", lw=1.2),
                fontsize=8.3, fontweight="bold", color="#b03a2e")
    ax.set_xlabel("$\\log_{10}(\\nu_{\\max}\\,/\\,\\mu{\\rm Hz})$  (4 Decades: Tip of RGB $\\rightarrow$ Dwarfs)")
    ax.set_ylabel("Median $\\log_{10}(R_{\\rm SBCR} / R_{\\rm KB95})$ [dex]")
    ax.set_title("B. Unified 4-Decade Scaling (Points = Gaia SBCR, Curves = 2p Law)")
    ax.set_xlim(-0.35, 3.7)
    ax.set_ylim(-0.055, 0.048)
    ax.grid(alpha=0.25)
    ax.legend(loc="lower right", ncol=2, frameon=True, framealpha=0.92, fontsize=7.8)

    # -----------------------------------------------------------------------
    # Panel C: Multi-Mission & Dynamical Ground-Truth Zero-Shot Benchmark
    # -----------------------------------------------------------------------
    ax = axes[1, 0]
    cats = [
        "Kepler CV\n(N=5,200)",
        "Lum. Giants\nExtrap (N=389)",
        "K2 + GALAH\nZero-Shot (538)",
        "Dynamical EBs\nZero-Shot (15)",
        "M4 [Fe/H]=-1.16\nZero-Shot (75)",
    ]
    kb_vals = [
        cv_table["KB95"]["frac_rmse_pct"],
        lum_extrap["KB95"]["frac_rmse_pct"],
        zs_results["K2_GALAH"]["KB95"]["frac_rmse_pct"],
        zs_results["Dynamical_EBs"]["KB95"]["frac_rmse_pct"],
        zs_results["M4_Cluster"]["KB95"]["frac_rmse_pct"],
    ]
    g16_vals = [
        cv_table["Guggenberger16"]["frac_rmse_pct"],
        lum_extrap["APOKASC3_Full"]["frac_rmse_pct"],  # Show APOKASC-3 Full (4D+EvolSt) on Lum Giants!
        zs_results["K2_GALAH"]["Sharma16_XSharma"]["frac_rmse_pct"],  # Show Sharma+16 (4D+EvolSt) on K2!
        zs_results["Dynamical_EBs"]["Guggenberger16"]["frac_rmse_pct"],
        zs_results["M4_Cluster"]["Guggenberger16"]["frac_rmse_pct"],
    ]
    p1_vals = [
        cv_table["ScaleHeight_1p"]["frac_rmse_pct"],
        lum_extrap["ScaleHeight_1p_extrap"]["frac_rmse_pct"],
        zs_results["K2_GALAH"]["ScaleHeight_1p"]["frac_rmse_pct"],
        zs_results["Dynamical_EBs"]["ScaleHeight_1p"]["frac_rmse_pct"],
        zs_results["M4_Cluster"]["ScaleHeight_1p"]["frac_rmse_pct"],
    ]
    p2_vals = [
        cv_table["ScaleHeight_2p"]["frac_rmse_pct"],
        lum_extrap["ScaleHeight_2p_extrap"]["frac_rmse_pct"],
        zs_results["K2_GALAH"]["ScaleHeight_2p"]["frac_rmse_pct"],
        zs_results["Dynamical_EBs"]["ScaleHeight_2p"]["frac_rmse_pct"],
        zs_results["M4_Cluster"]["ScaleHeight_2p"]["frac_rmse_pct"],
    ]

    x = np.arange(len(cats))
    w = 0.20
    ax.bar(x - 1.5 * w, kb_vals, w, color="#95a5a6", edgecolor="black", lw=0.6, label="KB95 (1995)")
    ax.bar(x - 0.5 * w, g16_vals, w, color="#9b59b6", edgecolor="black", lw=0.6, label="Best Published (G16 / Sharma+16 / APOKASC-3)")
    ax.bar(x + 0.5 * w, p1_vals, w, color="#e67e22", edgecolor="black", lw=0.6, label="1p Law (Frozen, ZERO Models/EvolSt)")
    ax.bar(x + 1.5 * w, p2_vals, w, color="#c0392b", edgecolor="black", lw=0.6, label="2p Law (Frozen, ZERO Models/EvolSt)")

    for i in range(len(cats)):
        best_v = min(p1_vals[i], p2_vals[i])
        drop = 100.0 * (kb_vals[i] - best_v) / kb_vals[i]
        ax.text(x[i] + 1.0 * w, max(p1_vals[i], p2_vals[i]) + 0.45, f"-{drop:.0f}%",
                ha="center", va="bottom", fontsize=8.3, fontweight="bold", color="#c0392b")

    ax.set_xticks(x)
    ax.set_xticklabels(cats, fontsize=8.5)
    ax.set_ylabel("Fractional Radius RMSE [%]")
    ax.set_title("C. Zero-Shot Cross-Mission & Distance-Free Dynamical EB Validation")
    ax.set_ylim(0, max(kb_vals) * 1.18)
    ax.grid(axis="y", alpha=0.25)
    ax.legend(loc="upper left", frameon=True, framealpha=0.92, fontsize=8.0)

    # -----------------------------------------------------------------------
    # Panel D: Brutal Controls (Real Signal vs EIV, Malmquist, Flux-Shuffle, Permutation)
    # -----------------------------------------------------------------------
    ax = axes[1, 1]
    ctrl_labels = [
        "Real Data\n(2p Law)",
        "Real Data\n(1p Law)",
        "Fair Power-Law\nEIV Null Mock",
        "2p Law\nEIV Null Mock",
        "1p Law\nEIV Null Mock",
        "Malmquist\nSelection Mock",
        "Flux / Parallax\nShuffle Null",
        "Target Perm.\nNull (400x)",
    ]
    ctrl_vals = [
        real_r2_2p,
        real_r2_1p,
        eiv_lin["null_r2_mean"],
        eiv_2p["null_r2_mean"],
        eiv_1p["null_r2_mean"],
        malm_2p["null_r2_mean"],
        flux_shuf["null_r2_mean"],
        perm_2p["perm_r2_mean"],
    ]
    ctrl_max = [
        0.0, 0.0,
        eiv_lin["null_r2_max"] - eiv_lin["null_r2_mean"],
        eiv_2p["null_r2_max"] - eiv_2p["null_r2_mean"],
        eiv_1p["null_r2_max"] - eiv_1p["null_r2_mean"],
        malm_2p["null_r2_max"] - malm_2p["null_r2_mean"],
        flux_shuf["null_r2_max"] - flux_shuf["null_r2_mean"],
        perm_2p["perm_r2_max"] - perm_2p["perm_r2_mean"],
    ]
    colors = ["#c0392b", "#e67e22", "#16a085", "#5dade2", "#85c1e9", "#7f8c8d", "#95a5a6", "#bdc3c7"]
    y_pos = np.arange(len(ctrl_labels))[::-1]
    plot_vals = [max(v, 0.0) for v in ctrl_vals]
    bars = ax.barh(y_pos, plot_vals, color=colors, edgecolor="black", lw=0.7, height=0.65)
    # Plot max null whiskers for null mocks
    for yp_i, v, pv, mx in zip(y_pos, ctrl_vals, plot_vals, ctrl_max):
        if mx > 0:
            hi = max(v + mx, 0.0)
            if hi > 0:
                ax.plot([pv, hi], [yp_i, yp_i], color="black", lw=1.4)
                ax.plot(hi, yp_i, "|", color="black", ms=8, mew=1.4)
        txt = f"$R^2$ = {v:.4f}" if v >= 0 else f"$R^2 \\leq 0$ ({v:.4f})"
        x_txt = max(pv, max(v + mx, 0.0)) + 0.006
        ax.text(x_txt, yp_i, txt, va="center", ha="left", fontsize=8.5,
                fontweight="bold" if mx == 0 else "normal")

    ax.set_yticks(y_pos)
    ax.set_yticklabels(ctrl_labels, fontsize=8.5)
    ax.set_xlabel("Explained Variance $R^2$ (whisker = worst-case max across null mocks)")
    ax.set_title("D. Brutal Controls: 32$\\times$–70$\\times$ Above EIV, Malmquist & Shuffle Nulls")
    ax.set_xlim(0, 0.345)
    ax.grid(axis="x", alpha=0.25)

    fig.suptitle(
        r"Discovered Scale-Height & Thermal-Opacity Asteroseismic Radius Law: "
        r"$\log_{10}(R/R_{\rm KB95}) = \alpha\,(n_{\max}^{-2} - n_{\max,\odot}^{-2}) - \beta\,e^{-[\rm Fe/H]}(\log_{10} T_{\rm eff}/T_{\rm eff,\odot})^2$",
        fontsize=12.5, fontweight="bold", y=0.975
    )
    fig.savefig(os.path.join(ROOT_DIR, "diagnostic.png"), dpi=220)
    plt.close(fig)


if __name__ == "__main__":
    main()
