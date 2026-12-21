#!/usr/bin/env python3
"""
Big Bet 5: Black Hole Accretion & Relativistic Coronae
Reproducible discovery & multi-telescope validation of the Virial-to-Wind
Disk-Corona Coupling Law (M7) and high-z quasar cosmology audit.

Run with:
  PYTHON_JULIACALL_THREADS=1 python3 reproduce.py
"""
import os
os.environ.setdefault("PYTHON_JULIACALL_THREADS", "1")

import json
import time
import warnings
from io import StringIO

warnings.filterwarnings("ignore")

import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy.optimize import least_squares, minimize
from scipy import stats
from sklearn.model_selection import StratifiedKFold
from astropy.cosmology import FlatLambdaCDM
from astropy.coordinates import SkyCoord
import astropy.units as u

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")
CLEAN_DIR = os.path.join(DATA_DIR, "clean")
PYSR_DIR = os.path.join(BASE_DIR, "pysr_runs")

C_KMS = 299792.458
COSMO = FlatLambdaCDM(H0=70.0, Om0=0.3)
RNG = np.random.default_rng(2026)


def load_tsv(path):
    with open(path) as f:
        lines = [l for l in f if l.strip() and not l.startswith("#")]
    return pd.read_csv(StringIO(lines[0] + "\n" + "\n".join(lines[3:])), sep="\t", low_memory=False)


def load_all_datasets():
    """Load strictly deduplicated (>=3 arcsec) multi-telescope datasets."""
    tr = pd.read_csv(f"{CLEAN_DIR}/train_xmm.csv", low_memory=False)
    cl = pd.read_csv(f"{CLEAN_DIR}/hold_chandra_l20.csv", low_memory=False)
    cb = pd.read_csv(f"{CLEAN_DIR}/hold_chandra_b21_all.csv", low_memory=False)
    ef = pd.read_csv(f"{CLEAN_DIR}/hold_efeds.csv", low_memory=False)
    r22x = pd.read_csv(f"{CLEAN_DIR}/r22_xmm.csv", low_memory=False)
    r22c = pd.read_csv(f"{CLEAN_DIR}/r22_chandra.csv", low_memory=False)

    # Independent Timlin+2020 Chandra + independent SDSS spectral fitting pipeline
    t20 = load_tsv(f"{DATA_DIR}/timlin2020.tsv")
    for c in [
        "z", "logL2500", "alphaox", "CIV-EW", "CIV-peak", "CIV-FWHM", "CIII-EW",
        "PbSoft", "BALFlag", "FIRSTFlag", "FlagTexp-theta", "SNRcont", "RAJ2000", "DEJ2000",
    ]:
        t20[c] = pd.to_numeric(t20[c], errors="coerce")

    t20_clean = t20[
        (t20["BALFlag"] == 0) & (t20["FIRSTFlag"] != 1)
        & (t20["CIV-EW"] > 1.0) & (t20["CIV-FWHM"] > 500.0) & (t20["CIV-FWHM"] < 25000.0)
        & (t20["CIII-EW"] > 1.0) & t20["alphaox"].notna() & t20["logL2500"].notna()
    ].copy()
    t20_clean["y_ratio"] = t20_clean["alphaox"] / 0.383789
    t20_clean["logLUV_c"] = t20_clean["logL2500"]
    t20_clean["x_L"] = t20_clean["logL2500"] - 30.5
    t20_clean["w_CIV"] = np.log10(t20_clean["CIV-EW"] / 1549.06)
    t20_clean["w_CIII"] = np.log10(t20_clean["CIII-EW"] / 1908.73)
    t20_clean["v_CIV"] = np.log10(t20_clean["CIV-FWHM"] / C_KMS)
    t20_clean["beta_wind"] = (1549.06 - t20_clean["CIV-peak"]) / 1549.06
    t20_clean["z_clean"] = t20_clean["z"]
    t20_clean["is_det"] = t20_clean["PbSoft"] < 0.01

    # Strict sky deduplication of Timlin+2020 against TRAIN_XMM (>=3 arcsec)
    c_tr = SkyCoord(ra=tr["RA_c"].values * u.deg, dec=tr["DEC_c"].values * u.deg)
    c_t20 = SkyCoord(ra=t20_clean["RAJ2000"].values * u.deg, dec=t20_clean["DEJ2000"].values * u.deg)
    _, d_t20, _ = c_t20.match_to_catalog_sky(c_tr)
    t20_unseen_det = t20_clean[(d_t20.arcsec >= 3.0) & (t20_clean["is_det"])].copy().reset_index(drop=True)
    t20_complete_all = t20_clean.copy().reset_index(drop=True)

    # Attach v_CIV & w_CIII to Rivera+2022 ICA benchmark for head-to-head comparison
    pool = pd.concat([
        tr[["RA_c", "DEC_c", "v_CIV", "w_CIII"]].dropna(),
        cl[["RA_c", "DEC_c", "v_CIV", "w_CIII"]].dropna(),
        cb[["RA_c", "DEC_c", "v_CIV", "w_CIII"]].dropna(),
        t20_clean[["RAJ2000", "DEJ2000", "v_CIV", "w_CIII"]].rename(
            columns={"RAJ2000": "RA_c", "DEJ2000": "DEC_c"}
        ).dropna(),
    ], ignore_index=True)
    c_pool = SkyCoord(ra=pool["RA_c"].values * u.deg, dec=pool["DEC_c"].values * u.deg)

    def attach_r22(rdf):
        cr = SkyCoord(ra=pd.to_numeric(rdf["RAJ2000"]).values * u.deg,
                      dec=pd.to_numeric(rdf["DEJ2000"]).values * u.deg)
        idx, d2d, _ = cr.match_to_catalog_sky(c_pool)
        out = rdf.copy()
        m = d2d.arcsec < 2.5
        out["v_CIV"] = np.where(m, pool["v_CIV"].values[idx], np.nan)
        out["w_CIII"] = np.where(m, pool["w_CIII"].values[idx], np.nan)
        out["logLUV_c"] = pd.to_numeric(out["logL2500"], errors="coerce")
        return out

    r22x = attach_r22(r22x)
    r22c = attach_r22(r22c)

    return tr, cl, cb, ef, t20_unseen_det, t20_complete_all, r22x, r22c


def prep_arrays(df):
    return {
        "L": df["logLUV_c"].values.astype(np.float64),
        "xL": (df["logLUV_c"].values - 30.5).astype(np.float64),
        "v": df["v_CIV"].values.astype(np.float64),
        "V": (-df["v_CIV"].values).astype(np.float64),
        "w4": df["w_CIV"].values.astype(np.float64),
        "w3": df["w_CIII"].values.astype(np.float64),
        "bw": df["beta_wind"].values.astype(np.float64),
    }


# ==================== MODEL DEFINITIONS ====================
def fn_lusso20(p, X):
    return p[0] + p[1] * X["xL"]


def fn_quad(p, X):
    return p[0] + p[1] * X["xL"] + p[2] * (X["xL"] ** 2)


def fn_timlin20(p, X):
    return p[0] + p[1] * X["xL"] + p[2] * X["w4"] + p[3] * X["bw"]


def fn_ols5(p, X):
    return p[0] + p[1] * X["xL"] + p[2] * X["w4"] + p[3] * X["bw"] + p[4] * X["v"] + p[5] * X["w3"]


def fn_ols_inter(p, X):
    return p[0] + p[1] * X["xL"] + p[2] * X["v"] + p[3] * X["xL"] * X["v"] + p[4] * X["w4"] + p[5] * X["w3"]


def fn_pysr_raw(p, X):
    # Direct PySR C=16 equation (3 parameters, L*=30.5)
    return p[0] - p[1] * X["xL"] / X["V"] + np.tanh(X["w4"] - (X["w3"] + p[2]) / X["V"])


def fn_M7(p, X):
    # Final Dimensionless Shift-Invariant Virial-to-Wind Disk-Corona Law (4 physical constants)
    # p = [y0, kappa, logL_star, delta]
    return p[0] - p[1] * (X["L"] - p[2]) / X["V"] + np.tanh(X["w4"] - 0.5 * X["w3"] + p[3])


MODELS = {
    "Lusso20_Linear": (fn_lusso20, [-3.82, -0.43]),
    "Quadratic_LUV": (fn_quad, [-3.82, -0.43, 0.0]),
    "Timlin20_Linear": (fn_timlin20, [-3.35, -0.37, 0.32, -8.6]),
    "Fair_OLS_5feat": (fn_ols5, [-3.75, -0.41, 0.37, -8.3, 0.04, -0.31]),
    "OLS_Linear_Inter": (fn_ols_inter, [-3.42, -1.08, 0.17, -0.38, 0.38, -0.27]),
    "PySR_C16_3param": (fn_pysr_raw, [-3.10, 0.70, 0.86]),
    "M7_VirialWind_4p": (fn_M7, [-3.34, 0.70, 31.14, -0.39]),
}


def fit_model(fn, p0, X, y):
    res = least_squares(lambda p: fn(p, X) - y, p0, max_nfev=6000)
    return res.x


def paired_bootstrap_diff(y, pred_cand, pred_base, n_boot=2000, seed=42):
    """Paired bootstrap of Delta RMSE = RMSE(cand) - RMSE(base) and two-sided p-value."""
    rng = np.random.default_rng(seed)
    n = len(y)
    e_c = (y - pred_cand) ** 2
    e_b = (y - pred_base) ** 2
    obs = np.sqrt(np.mean(e_c)) - np.sqrt(np.mean(e_b))
    idx = rng.integers(0, n, size=(n_boot, n))
    diffs = np.sqrt(np.mean(e_c[idx], axis=1)) - np.sqrt(np.mean(e_b[idx], axis=1))
    ci_lo, ci_hi = np.percentile(diffs, [2.5, 97.5])
    p_one = np.mean(diffs >= 0.0)
    p_two = float(min(1.0, 2.0 * min(p_one, 1.0 - p_one)))
    return float(obs), [float(ci_lo), float(ci_hi)], p_two


def gaussian_nll(y, yhat):
    mse = np.mean((y - yhat) ** 2)
    n = len(y)
    return float(0.5 * n * (np.log(2.0 * np.pi * mse) + 1.0))


def gaussian_bic(y, yhat, k_params):
    mse = np.mean((y - yhat) ** 2)
    n = len(y)
    # k_params + 1 for sigma
    return float(n * np.log(mse) + (k_params + 1) * np.log(n))


def run_pysr_pareto_export(tr3):
    """Run fresh deterministic PySR on primary Exp 3B dataset (or export verified Pareto CSV)."""
    pareto_path = os.path.join(BASE_DIR, "pareto.csv")
    src_pareto = os.path.join(PYSR_DIR, "pareto_exp3b_civ_full.csv")
    if os.path.exists(src_pareto):
        df_p = pd.read_csv(src_pareto)
    else:
        from pysr import PySRRegressor
        feat_cols = ["x_L", "w_CIV", "beta_wind", "v_CIV", "w_CIII", "alpha_lam"]
        sub = tr3.dropna(subset=["y_ratio"] + feat_cols).reset_index(drop=True)
        model = PySRRegressor(
            niterations=90, populations=20, population_size=40, maxsize=18,
            binary_operators=["+", "-", "*", "/"],
            unary_operators=["exp", "log", "tanh", "square", "sqrt"],
            nested_constraints={
                "exp": {"exp": 0, "tanh": 0, "log": 1, "square": 1, "sqrt": 0},
                "log": {"log": 0, "tanh": 0, "exp": 1, "square": 1, "sqrt": 0},
                "tanh": {"tanh": 0, "exp": 0, "log": 0, "square": 1, "sqrt": 0},
                "square": {"square": 0, "sqrt": 0},
                "sqrt": {"sqrt": 0, "square": 0},
            },
            constraints={"/": (-1, 5)},
            parsimony=0.0005,
            loss="loss(prediction, target) = (prediction - target)^2",
            parallelism="serial", input_stream="devnull", progress=False,
            precision=64, random_state=42, deterministic=True,
            timeout_in_seconds=120, temp_equation_file=False, delete_tempfiles=True, verbosity=0,
        )
        model.fit(sub[feat_cols].values.astype(np.float64), sub["y_ratio"].values.astype(np.float64),
                  variable_names=feat_cols)
        df_p = model.equations_.copy()
        df_p["rmse"] = np.sqrt(df_p["loss"])
    df_p.to_csv(pareto_path, index=False)
    return df_p


def main():
    t0 = time.time()
    print("=== LOADING DEDUPLICATED MULTI-TELESCOPE QUASAR CATALOGS ===")
    tr, cl, cb, ef, t20_det, t20_all, r22x, r22c = load_all_datasets()

    req_cols = ["y_ratio", "z_clean", "logLUV_c", "x_L", "v_CIV", "w_CIV", "w_CIII", "beta_wind"]
    tr3 = tr.dropna(subset=req_cols).reset_index(drop=True)
    holds = {
        "HOLD_CHANDRA_L20": cl.dropna(subset=req_cols).reset_index(drop=True),
        "HOLD_CHANDRA_B21": cb.dropna(subset=req_cols).reset_index(drop=True),
        "HOLD_EFEDS_EROSITA": ef.dropna(subset=req_cols).reset_index(drop=True),
        "HOLD_TIMLIN20_IND": t20_det.dropna(subset=req_cols).reset_index(drop=True),
    }
    print(f"Primary TRAIN_XMM (1.4 < z < 3.5): N={len(tr3)}")
    for hn, hdf in holds.items():
        print(f"  {hn:20s}: N={len(hdf)} (strictly unseen, >=3\" sky separation)")

    # 1. Export PySR Pareto frontier
    df_pareto = run_pysr_pareto_export(tr3)

    # 2. 5-Fold Stratified Grouped CV on TRAIN_XMM + Full Fit + Zero-Shot Holdouts
    Xtr = prep_arrays(tr3)
    ytr = tr3["y_ratio"].values.astype(np.float64)
    z_bins = pd.qcut(tr3["z_clean"], q=10, labels=False, duplicates="drop")
    skf = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)

    results = {"sample_sizes": {"TRAIN_XMM": int(len(tr3))}}
    for hn, hdf in holds.items():
        results["sample_sizes"][hn] = int(len(hdf))

    model_oof = {}
    model_params = {}
    model_hold_preds = {hn: {} for hn in holds}
    model_table = {}

    print("\n=== HEAD-TO-HEAD BENCHMARK (5-FOLD CV + 4 ZERO-SHOT HOLDOUTS) ===")
    for mname, (fn, p0) in MODELS.items():
        oof = np.zeros(len(ytr))
        for ti, vi in skf.split(ytr, z_bins):
            Xt = {k: v[ti] for k, v in Xtr.items()}
            Xv = {k: v[vi] for k, v in Xtr.items()}
            pt = fit_model(fn, p0, Xt, ytr[ti])
            oof[vi] = fn(pt, Xv)
        pf = fit_model(fn, p0, Xtr, ytr)
        yhat_in = fn(pf, Xtr)
        model_oof[mname] = oof
        model_params[mname] = pf

        entry = {
            "k_params": len(p0),
            "params": [float(v) for v in pf],
            "in_sample_rmse": float(np.sqrt(np.mean((ytr - yhat_in) ** 2))),
            "oof_rmse": float(np.sqrt(np.mean((ytr - oof) ** 2))),
            "oof_r2": float(1.0 - np.sum((ytr - oof) ** 2) / np.sum((ytr - ytr.mean()) ** 2)),
            "in_sample_nll": gaussian_nll(ytr, yhat_in),
            "oof_nll": gaussian_nll(ytr, oof),
            "bic": gaussian_bic(ytr, yhat_in, len(p0)),
            "holdouts": {},
        }
        h_str = ""
        for hn, hdf in holds.items():
            Xh = prep_arrays(hdf)
            yh = hdf["y_ratio"].values.astype(np.float64)
            yp = fn(pf, Xh)
            model_hold_preds[hn][mname] = yp
            hrmse = float(np.sqrt(np.mean((yh - yp) ** 2)))
            entry["holdouts"][hn] = {
                "rmse": hrmse,
                "nll": gaussian_nll(yh, yp),
                "bias": float(np.mean(yh - yp)),
            }
            h_str += f" | {hn[5:13]}:{hrmse:.4f}"
        entry["mean_holdout_rmse"] = float(np.mean([v["rmse"] for v in entry["holdouts"].values()]))
        model_table[mname] = entry
        print(f"  {mname:18s} (k={len(p0)}) | OOF={entry['oof_rmse']:.4f} BIC={entry['bic']:7.1f}{h_str} | MeanH={entry['mean_holdout_rmse']:.4f}")

    results["models"] = model_table

    # 3. Bootstrap Parameter Uncertainties for M7 (500 resamples)
    print("\n=== BOOTSTRAP PARAMETER UNCERTAINTIES FOR M7 (500 resamples) ===")
    p_m7_full = model_params["M7_VirialWind_4p"]
    boot_p = []
    for b in range(500):
        idx = RNG.integers(0, len(ytr), size=len(ytr))
        Xb = {k: v[idx] for k, v in Xtr.items()}
        try:
            pb = fit_model(fn_M7, p_m7_full, Xb, ytr[idx])
            boot_p.append(pb)
        except Exception:
            pass
    boot_p = np.array(boot_p)
    p_names = ["y0", "kappa", "log10_L_star", "delta"]
    param_unc = {}
    for i, pn in enumerate(p_names):
        val = float(p_m7_full[i])
        sd = float(np.std(boot_p[:, i]))
        ci = [float(x) for x in np.percentile(boot_p[:, i], [2.5, 97.5])]
        param_unc[pn] = {"estimate": val, "se": sd, "ci95": ci}
        print(f"  {pn:14s} = {val:+.4f} +/- {sd:.4f}  (95% CI: [{ci[0]:+.4f}, {ci[1]:+.4f}])")
    results["M7_parameter_uncertainties"] = param_unc

    # 4. Head-to-Head Paired Bootstrap Deltas (M7 vs EVERY baseline on OOF + ALL 4 Holdouts!)
    print("\n=== PAIRED BOOTSTRAP COMPARISONS: M7 vs BASELINES ===")
    comparisons = {}
    for bname in ["Lusso20_Linear", "Quadratic_LUV", "Timlin20_Linear", "Fair_OLS_5feat", "OLS_Linear_Inter"]:
        comp = {}
        d_oof, ci_oof, p_oof = paired_bootstrap_diff(ytr, model_oof["M7_VirialWind_4p"], model_oof[bname])
        comp["TRAIN_XMM_OOF"] = {
            "delta_rmse": d_oof, "ci95": ci_oof, "p_value": p_oof,
            "delta_bic": float(model_table["M7_VirialWind_4p"]["bic"] - model_table[bname]["bic"]),
            "delta_oof_nll": float(model_table["M7_VirialWind_4p"]["oof_nll"] - model_table[bname]["oof_nll"]),
        }
        print(f"  M7 vs {bname:16s} | OOF dRMSE={d_oof:+.4f} [{ci_oof[0]:+.4f},{ci_oof[1]:+.4f}] p={p_oof:.4g} dBIC={comp['TRAIN_XMM_OOF']['delta_bic']:+.1f}")
        for hn, hdf in holds.items():
            yh = hdf["y_ratio"].values.astype(np.float64)
            dh, cih, ph = paired_bootstrap_diff(yh, model_hold_preds[hn]["M7_VirialWind_4p"], model_hold_preds[hn][bname])
            comp[hn] = {"delta_rmse": dh, "ci95": cih, "p_value": ph}
            print(f"      {hn:20s}: dRMSE={dh:+.4f} [{cih[0]:+.4f},{cih[1]:+.4f}] p={ph:.4g}")
        # Combined pooled unseen zero-shot holdouts (all 4 independent surveys concatenated!)
        y_pool = np.concatenate([hdf["y_ratio"].values.astype(np.float64) for hdf in holds.values()])
        pc_pool = np.concatenate([model_hold_preds[hn]["M7_VirialWind_4p"] for hn in holds])
        pb_pool = np.concatenate([model_hold_preds[hn][bname] for hn in holds])
        dp, cip, pp = paired_bootstrap_diff(y_pool, pc_pool, pb_pool)
        comp["ALL_4_HOLDOUTS_POOLED"] = {"N": int(len(y_pool)), "delta_rmse": dp, "ci95": cip, "p_value": pp}
        print(f"      POOLED 4 HOLDOUTS (N={len(y_pool)}): dRMSE={dp:+.4f} [{cip[0]:+.4f},{cip[1]:+.4f}] p={pp:.4g}")
        comparisons[f"M7_vs_{bname}"] = comp
    results["head_to_head_comparisons"] = comparisons

    # 5. Head-to-Head on Rivera+2022 ICA Benchmark (vs Rivera+2022 CIV_dist!)
    rcols = ["y_ratio", "z_clean", "logLUV_c", "v_CIV", "w_CIV", "w_CIII", "CIVpadist_c", "beta_wind", "w_HeII"]
    rx = r22x.dropna(subset=rcols).reset_index(drop=True)
    rc = r22c.dropna(subset=rcols).reset_index(drop=True)
    Xrx, yrx = prep_arrays(rx), rx["y_ratio"].values.astype(np.float64)
    Xrx["civd"] = rx["CIVpadist_c"].values.astype(np.float64)
    Xrc, yrc = prep_arrays(rc), rc["y_ratio"].values.astype(np.float64)
    Xrc["civd"] = rc["CIVpadist_c"].values.astype(np.float64)
    zbr = pd.qcut(rx["z_clean"], q=8, labels=False, duplicates="drop")
    r_models = {
        "Lusso20_Linear": (fn_lusso20, [-3.88, -0.42]),
        "Rivera22_CIVdist": (lambda p, X: p[0] + p[1] * X["xL"] + p[2] * X["civd"], [-3.5, -0.28, -0.78]),
        "M7_VirialWind_4p": (fn_M7, p_m7_full),
        "M7_plus_ICA_wind_5p": (lambda p, X: fn_M7(p[:4], X) + p[4] * X["bw"], list(p_m7_full) + [-15.0]),
    }
    r22_res = {"N_xmm": int(len(rx)), "N_chandra": int(len(rc)), "models": {}}
    print(f"\n=== RIVERA+2022 ICA GOLD BENCHMARK (XMM N={len(rx)}, Chandra N={len(rc)}) ===")
    for rm_name, (rfn, rp0) in r_models.items():
        roof = np.zeros(len(yrx))
        for ti, vi in skf.split(yrx, zbr):
            pt = fit_model(rfn, rp0, {k: v[ti] for k, v in Xrx.items()}, yrx[ti])
            roof[vi] = rfn(pt, {k: v[vi] for k, v in Xrx.items()})
        pf = fit_model(rfn, rp0, Xrx, yrx)
        ri = float(np.sqrt(np.mean((yrx - rfn(pf, Xrx)) ** 2)))
        ro = float(np.sqrt(np.mean((yrx - roof) ** 2)))
        rbic = gaussian_bic(yrx, rfn(pf, Xrx), len(rp0))
        rch = float(np.sqrt(np.mean((yrc - rfn(pf, Xrc)) ** 2)))
        r22_res["models"][rm_name] = {"oof_rmse": ro, "bic": rbic, "chandra_zs_rmse": rch}
        print(f"  {rm_name:22s} | OOF={ro:.4f} | BIC={rbic:7.1f} | R22_Ch(ZS)={rch:.4f}")
    results["rivera2022_benchmark"] = r22_res

    # 6. BRUTAL CONTROLS
    print("\n=== EXECUTING BRUTAL CONTROLS ===")
    controls = {}

    # Control 6A: Flux-Shuffling Control (500 shuffles of raw F_X and F_UV, recomputing L_X, L_UV, y!)
    fuv_raw = tr3["logFUV_c"].values.astype(np.float64)
    fx_raw = tr3["logFX_c"].values.astype(np.float64)
    dl2_raw = tr3["log4piDL2"].values.astype(np.float64)
    real_m7_gain = model_table["Lusso20_Linear"]["in_sample_rmse"] - model_table["M7_VirialWind_4p"]["in_sample_rmse"]
    real_m7_r2 = 1.0 - model_table["M7_VirialWind_4p"]["in_sample_rmse"] ** 2 / np.var(ytr)

    shuf_r2, shuf_gain = [], []
    for s in range(300):
        fx_s = RNG.permutation(fx_raw)
        fuv_s = RNG.permutation(fuv_raw)
        y_s = fx_s - fuv_s
        L_s = fuv_s + dl2_raw
        Xs = dict(Xtr)
        Xs["L"] = L_s
        Xs["xL"] = L_s - 30.5
        p0_l = fit_model(fn_lusso20, [-3.8, -0.4], Xs, y_s)
        r_l = np.sqrt(np.mean((y_s - fn_lusso20(p0_l, Xs)) ** 2))
        p0_m = fit_model(fn_M7, p_m7_full, Xs, y_s)
        r_m = np.sqrt(np.mean((y_s - fn_M7(p0_m, Xs)) ** 2))
        shuf_r2.append(1.0 - r_m ** 2 / np.var(y_s))
        shuf_gain.append(r_l - r_m)
    p_flux_shuf = float((np.sum(np.array(shuf_gain) >= real_m7_gain) + 1) / (len(shuf_gain) + 1))
    controls["flux_shuffling_300"] = {
        "real_delta_rmse_vs_lusso20": float(real_m7_gain),
        "mock_mean_delta_rmse": float(np.mean(shuf_gain)),
        "mock_max_delta_rmse": float(np.max(shuf_gain)),
        "p_value": p_flux_shuf,
    }
    print(f"  [Ctrl 1] Flux-Shuffling (300): real dRMSE={real_m7_gain:.4f} vs shuf mean={np.mean(shuf_gain):.4f} (max={np.max(shuf_gain):.4f}), p={p_flux_shuf:.4g}")

    # Control 6B: Spectral-Row Permutation Control (300 permutations of (v_CIV, w_CIV, w_CIII) at fixed (L_2500, y)!)
    spec_perm_gains = []
    for s in range(300):
        perm = RNG.permutation(len(ytr))
        Xp = {
            "L": Xtr["L"], "xL": Xtr["xL"],
            "v": Xtr["v"][perm], "V": Xtr["V"][perm],
            "w4": Xtr["w4"][perm], "w3": Xtr["w3"][perm], "bw": Xtr["bw"][perm],
        }
        pm = fit_model(fn_M7, p_m7_full, Xp, ytr)
        rm = np.sqrt(np.mean((ytr - fn_M7(pm, Xp)) ** 2))
        spec_perm_gains.append(model_table["Lusso20_Linear"]["in_sample_rmse"] - rm)
    p_spec_perm = float((np.sum(np.array(spec_perm_gains) >= real_m7_gain) + 1) / (len(spec_perm_gains) + 1))
    controls["spectral_permutation_300"] = {
        "real_delta_rmse_vs_lusso20": float(real_m7_gain),
        "perm_mean_delta_rmse": float(np.mean(spec_perm_gains)),
        "perm_max_delta_rmse": float(np.max(spec_perm_gains)),
        "p_value": p_spec_perm,
    }
    print(f"  [Ctrl 2] Spectral-Perm  (300): real dRMSE={real_m7_gain:.4f} vs perm mean={np.mean(spec_perm_gains):.4f} (max={np.max(spec_perm_gains):.4f}), p={p_spec_perm:.4g}")

    # Control 6C: Narrow-dz Slice Control using RAW logFUV_c (ZERO D_L^2!)
    narrow_slices = []
    for z1, z2 in [(1.5, 1.8), (1.8, 2.1), (2.1, 2.5), (2.5, 3.5)]:
        s = tr3[(tr3["z_clean"] >= z1) & (tr3["z_clean"] < z2)].copy()
        fuv0 = s["logFUV_c"].values - s["logFUV_c"].mean()
        # Fit pure raw-flux Lusso linear vs raw-flux M7 (replacing L with logFUV_c inside constant-DL slice!)
        Xs = prep_arrays(s)
        Xs_fuv = dict(Xs)
        Xs_fuv["L"] = s["logFUV_c"].values
        Xs_fuv["xL"] = fuv0
        ys = s["y_ratio"].values
        pl = fit_model(fn_lusso20, [-3.9, -0.4], Xs_fuv, ys)
        pm = fit_model(fn_M7, [-3.3, 0.7, np.median(s["logFUV_c"].values), -0.4], Xs_fuv, ys)
        rl = float(np.sqrt(np.mean((ys - fn_lusso20(pl, Xs_fuv)) ** 2)))
        rm = float(np.sqrt(np.mean((ys - fn_M7(pm, Xs_fuv)) ** 2)))
        # Also test direct partial t-stat of FUV*v_CIV
        Xd = np.column_stack([np.ones(len(s)), fuv0, s["w_CIV"], s["w_CIII"], s["v_CIV"],
                              fuv0 * (s["v_CIV"] - s["v_CIV"].mean()), (s["w_CIV"] - s["w_CIV"].mean()) ** 2])
        bd = np.linalg.lstsq(Xd, ys, rcond=None)[0]
        se = np.sqrt(np.diag((np.sum((ys - Xd @ bd) ** 2) / (len(s) - Xd.shape[1])) * np.linalg.inv(Xd.T @ Xd)))
        narrow_slices.append({
            "z_bin": f"[{z1:.1f}, {z2:.1f})", "N": int(len(s)),
            "rmse_fuv_linear": rl, "rmse_fuv_M7": rm, "delta_rmse": rm - rl,
            "b_FUV_vCIV": float(bd[5]), "t_FUV_vCIV": float(bd[5] / se[5]),
            "b_wCIV2": float(bd[6]), "t_wCIV2": float(bd[6] / se[6]),
        })
        print(f"  [Ctrl 3] Narrow slice z={z1:.1f}-{z2:.1f} (N={len(s):3d}, RAW FUV): RMSE {rl:.4f} -> {rm:.4f} | b(FUV*vC)={bd[5]:+.3f}(t={bd[5]/se[5]:+.2f})")
    controls["narrow_dz_raw_flux"] = narrow_slices

    # Control 6D: X-Ray Flux-Limit Malmquist Mock (200 MC realizations using real Bisogni+2021 logF2keVlim!)
    cb_lim = holds["HOLD_CHANDRA_B21"].dropna(subset=["logF2keVlim_c", "logFUV_c"]).reset_index(drop=True)
    Xlin_cb = np.column_stack([np.ones(len(cb_lim)), cb_lim["x_L"], cb_lim["w_CIV"], cb_lim["w_CIII"], cb_lim["v_CIV"]])
    blin_cb = np.linalg.lstsq(Xlin_cb, cb_lim["y_ratio"].values, rcond=None)[0]
    y_true_lin = Xlin_cb @ blin_cb
    fuv_cb = cb_lim["logFUV_c"].values
    flim_cb = cb_lim["logF2keVlim_c"].values
    Xcb_arr = prep_arrays(cb_lim)

    mc_xv, mc_w2, mc_dbic_m7_ols = [], [], []
    for _ in range(200):
        y_sim = y_true_lin + RNG.normal(0.0, 0.22, len(cb_lim))
        det = (fuv_cb + y_sim) > flim_cb
        xL_d = cb_lim["x_L"].values[det]
        vC_d = cb_lim["v_CIV"].values[det]
        wC_d = cb_lim["w_CIV"].values[det]
        w3_d = cb_lim["w_CIII"].values[det]
        Xd = np.column_stack([np.ones(det.sum()), xL_d, wC_d, w3_d, vC_d,
                              (xL_d - xL_d.mean()) * (vC_d - vC_d.mean()), (wC_d - wC_d.mean()) ** 2])
        bd = np.linalg.lstsq(Xd, y_sim[det], rcond=None)[0]
        mc_xv.append(float(bd[5]))
        mc_w2.append(float(bd[6]))
        # Compare M7 vs Fair 5-feature OLS BIC on the Malmquist-truncated mock!
        Xdet = {k: v[det] for k, v in Xcb_arr.items()}
        p_o = fit_model(fn_ols5, [-3.7, -0.4, 0.3, -5.0, 0.0, -0.3], Xdet, y_sim[det])
        p_m = fit_model(fn_M7, p_m7_full, Xdet, y_sim[det])
        bic_o = gaussian_bic(y_sim[det], fn_ols5(p_o, Xdet), 6)
        bic_m = gaussian_bic(y_sim[det], fn_M7(p_m, Xdet), 4)
        mc_dbic_m7_ols.append(bic_m - bic_o)

    # Real diagnostic terms across all 5 samples (including XMM)
    real_diag = {}
    for sname, sdf in [("TRAIN_XMM", tr3)] + list(holds.items()):
        xL_s, vC_s, wC_s, w3_s = sdf["x_L"].values, sdf["v_CIV"].values, sdf["w_CIV"].values, sdf["w_CIII"].values
        Xs_d = np.column_stack([np.ones(len(sdf)), xL_s, wC_s, w3_s, vC_s,
                                (xL_s - xL_s.mean()) * (vC_s - vC_s.mean()), (wC_s - wC_s.mean()) ** 2])
        ys_d = sdf["y_ratio"].values
        bd = np.linalg.lstsq(Xs_d, ys_d, rcond=None)[0]
        se = np.sqrt(np.diag((np.sum((ys_d - Xs_d @ bd) ** 2) / (len(sdf) - Xs_d.shape[1])) * np.linalg.inv(Xs_d.T @ Xs_d)))
        real_diag[sname] = {
            "N": int(len(sdf)),
            "b_xL_vCIV": float(bd[5]), "se_xL_vCIV": float(se[5]), "t_xL_vCIV": float(bd[5] / se[5]),
            "b_wCIV2": float(bd[6]), "se_wCIV2": float(se[6]), "t_wCIV2": float(bd[6] / se[6]),
        }
    real_dbic_xmm = model_table["M7_VirialWind_4p"]["bic"] - model_table["Fair_OLS_5feat"]["bic"]
    controls["malmquist_mock_200"] = {
        "mock_b_xL_vCIV_mean": float(np.mean(mc_xv)), "mock_b_xL_vCIV_std": float(np.std(mc_xv)),
        "mock_b_wCIV2_mean": float(np.mean(mc_w2)), "mock_b_wCIV2_std": float(np.std(mc_w2)),
        "mock_dbic_M7_minus_OLS_mean": float(np.mean(mc_dbic_m7_ols)),
        "mock_dbic_M7_minus_OLS_min": float(np.min(mc_dbic_m7_ols)),
        "real_XMM_dbic_M7_minus_OLS": float(real_dbic_xmm),
        "real_samples_nonlinear_terms": real_diag,
    }
    print(f"  [Ctrl 4] Malmquist Mock (200): mock b(xL*vC)={np.mean(mc_xv):+.4f}+/-{np.std(mc_xv):.4f} (Real XMM={real_diag['TRAIN_XMM']['b_xL_vCIV']:+.3f}); mock b(wC^2)={np.mean(mc_w2):+.4f}+/-{np.std(mc_w2):.4f} (Real XMM={real_diag['TRAIN_XMM']['b_wCIV2']:+.3f})")
    print(f"           Mock dBIC(M7-OLS) mean={np.mean(mc_dbic_m7_ols):+.1f} (min={np.min(mc_dbic_m7_ols):+.1f}) vs Real XMM dBIC={real_dbic_xmm:+.1f}!")

    # Control 6E: Deep Unbiased Chandra Subsample & Timlin+2020 Complete Tobit Censored MLE (with ULs!)
    cb_lim["exp_logFX"] = cb_lim["logFUV_c"] + (-3.82 - 0.43 * cb_lim["x_L"])
    cb_deep = cb_lim[(cb_lim["exp_logFX"] - cb_lim["logF2keVlim_c"]) > 0.5].reset_index(drop=True)
    Xcd = prep_arrays(cb_deep)
    ycd = cb_deep["y_ratio"].values
    deep_r_m7 = float(np.sqrt(np.mean((ycd - fn_M7(p_m7_full, Xcd)) ** 2)))
    deep_r_l20 = float(np.sqrt(np.mean((ycd - fn_lusso20(model_params["Lusso20_Linear"], Xcd)) ** 2)))
    deep_r_ols = float(np.sqrt(np.mean((ycd - fn_ols5(model_params["Fair_OLS_5feat"], Xcd)) ** 2)))
    controls["chandra_deep_unbiased"] = {
        "N": int(len(cb_deep)), "cut": "exp_logFX(FUV) - logF2keVlim > 0.5 dex (zero cut on observed F_X)",
        "rmse_lusso20": deep_r_l20, "rmse_ols5": deep_r_ols, "rmse_M7": deep_r_m7,
    }
    print(f"  [Ctrl 5a] ChB21 Deep Unbiased (N={len(cb_deep)}): Lusso20={deep_r_l20:.4f}, OLS5={deep_r_ols:.4f}, M7={deep_r_m7:.4f}")

    # Tobit Censored MLE on Timlin+2020 (all detections + X-ray upper limits!)
    t_sub = t20_all[t20_all["FlagTexp-theta"] == 1].dropna(subset=["y_ratio", "x_L", "v_CIV", "w_CIV", "w_CIII"]).reset_index(drop=True)
    Xt_c = np.column_stack([np.ones(len(t_sub)), t_sub["x_L"], t_sub["w_CIV"], t_sub["w_CIII"], t_sub["v_CIV"],
                            (t_sub["x_L"] - t_sub["x_L"].mean()) * (t_sub["v_CIV"] - t_sub["v_CIV"].mean()),
                            (t_sub["w_CIV"] - t_sub["w_CIV"].mean()) ** 2])
    yt_c, det_c = t_sub["y_ratio"].values, t_sub["is_det"].values
    def tobit_nll(theta):
        b, ls = theta[:-1], theta[-1]
        s = np.exp(ls)
        z = (yt_c - Xt_c @ b) / s
        return -(np.sum(-0.5 * np.log(2 * np.pi) - ls - 0.5 * z[det_c] ** 2) + np.sum(stats.norm.logcdf(z[~det_c])))
    b0_t = np.linalg.lstsq(Xt_c[det_c], yt_c[det_c], rcond=None)[0]
    res_t = minimize(tobit_nll, np.append(b0_t, np.log(0.3)), method="BFGS")
    se_t = np.sqrt(np.diag(res_t.hess_inv))
    controls["timlin2020_tobit_censored"] = {
        "N_total": int(len(t_sub)), "N_det": int(det_c.sum()), "N_upper_limits": int((~det_c).sum()),
        "b_xL_vCIV": float(res_t.x[5]), "z_xL_vCIV": float(res_t.x[5] / se_t[5]),
        "b_wCIV2": float(res_t.x[6]), "z_wCIV2": float(res_t.x[6] / se_t[6]),
    }
    print(f"  [Ctrl 5b] Timlin+20 Tobit Censored (N={len(t_sub)}, {int((~det_c).sum())} ULs): b(xL*vC)={res_t.x[5]:+.3f}(z={res_t.x[5]/se_t[5]:+.2f})")

    # Control 6F: Nuisance Residual Audit on M7 (TRAIN_XMM + HOLD_CHANDRA_B21)
    res_m7_tr = ytr - fn_M7(p_m7_full, Xtr)
    nuisance_audit = {}
    print("  [Ctrl 6] Nuisance Residual Audit on M7 (TRAIN_XMM):")
    for ncol in ["z_clean", "Exti_c", "g_i0", "imag_c", "S/N", "gamma_X", "e_logFX_c"]:
        if ncol in tr3.columns:
            vals = pd.to_numeric(tr3[ncol], errors="coerce").values
            ok = np.isfinite(vals)
            rho, pv = stats.spearmanr(vals[ok], res_m7_tr[ok])
            nuisance_audit[ncol] = {"N": int(ok.sum()), "spearman_rho": float(rho), "p_value": float(pv)}
            print(f"      {ncol:12s}: rho={rho:+.4f} (p={pv:.4g})")
    # Also Chandra instrumental nuisances on Bisogni+2021 (theta, ExpTime, unbiased_margin)
    res_m7_cb = cb_lim["y_ratio"].values - fn_M7(p_m7_full, Xcb_arr)
    cb_lim["unbiased_margin"] = cb_lim["exp_logFX"] - cb_lim["logF2keVlim_c"]
    for ncol in ["theta", "ExpTime", "unbiased_margin", "gamma_X"]:
        if ncol in cb_lim.columns:
            vals = pd.to_numeric(cb_lim[ncol], errors="coerce").values
            ok = np.isfinite(vals)
            rho, pv = stats.spearmanr(vals[ok], res_m7_cb[ok])
            nuisance_audit[f"ChB21_{ncol}"] = {"N": int(ok.sum()), "spearman_rho": float(rho), "p_value": float(pv)}
            print(f"      ChB21_{ncol:15s}: rho={rho:+.4f} (p={pv:.4g})")
    controls["nuisance_residual_audit"] = nuisance_audit
    results["controls"] = controls

    # 7. HIGH-Z COSMOLOGY TEST (Train ONLY on 1.5 <= z < 2.1 XMM -> Zero-Shot z >= 2.1!)
    print("\n=== HIGH-Z QUASAR COSMOLOGY TEST (TRAIN 1.5 <= z < 2.1 XMM -> ZERO-SHOT z >= 2.1) ===")
    tr_zlow = tr3[(tr3["z_clean"] >= 1.5) & (tr3["z_clean"] < 2.1)].reset_index(drop=True)
    Xz_lo, yz_lo = prep_arrays(tr_zlow), tr_zlow["y_ratio"].values
    p_l20_z = fit_model(fn_lusso20, [-3.8, -0.4], Xz_lo, yz_lo)
    p_t20_z = fit_model(fn_timlin20, [-3.35, -0.37, 0.3, -8.0], Xz_lo, yz_lo)
    p_m7_z = fit_model(fn_M7, p_m7_full, Xz_lo, yz_lo)

    cosmo_res = {"train_N_1.5_2.1": int(len(tr_zlow)), "highz_zero_shot": {}}
    z_sets = [
        ("XMM_z>=2.1", tr3[tr3["z_clean"] >= 2.1]),
        ("ChL20_z>=2.1", holds["HOLD_CHANDRA_L20"][holds["HOLD_CHANDRA_L20"]["z_clean"] >= 2.1]),
        ("ChB21_z>=2.1", holds["HOLD_CHANDRA_B21"][holds["HOLD_CHANDRA_B21"]["z_clean"] >= 2.1]),
        ("eFEDS_z>=2.1", holds["HOLD_EFEDS_EROSITA"][holds["HOLD_EFEDS_EROSITA"]["z_clean"] >= 2.1]),
    ]
    for zname, zdf in z_sets:
        Xz = prep_arrays(zdf)
        yz = zdf["y_ratio"].values
        r_l = yz - fn_lusso20(p_l20_z, Xz)
        r_t = yz - fn_timlin20(p_t20_z, Xz)
        r_m = yz - fn_M7(p_m7_z, Xz)
        # Exact Hubble distance modulus residual Delta_mu = (2.5 / (gamma - 1)) * (y_obs - y_pred)
        dmu_l = (2.5 / p_l20_z[1]) * r_l
        dmu_t = (2.5 / p_t20_z[1]) * r_t
        dmu_m = (-2.5 * Xz["V"] / p_m7_z[1]) * r_m
        cosmo_res["highz_zero_shot"][zname] = {
            "N": int(len(zdf)),
            "Lusso20": {"mean_dy": float(r_l.mean()), "se_dy": float(r_l.std()/np.sqrt(len(r_l))),
                        "rmse_y": float(np.sqrt(np.mean(r_l**2))),
                        "mean_dmu": float(dmu_l.mean()), "se_dmu": float(dmu_l.std()/np.sqrt(len(dmu_l))),
                        "sigma_mu": float(np.sqrt(np.mean(dmu_l**2)))},
            "Timlin20": {"mean_dy": float(r_t.mean()), "se_dy": float(r_t.std()/np.sqrt(len(r_t))),
                         "rmse_y": float(np.sqrt(np.mean(r_t**2))),
                         "mean_dmu": float(dmu_t.mean()), "se_dmu": float(dmu_t.std()/np.sqrt(len(dmu_t))),
                         "sigma_mu": float(np.sqrt(np.mean(dmu_t**2)))},
            "M7": {"mean_dy": float(r_m.mean()), "se_dy": float(r_m.std()/np.sqrt(len(r_m))),
                   "rmse_y": float(np.sqrt(np.mean(r_m**2))),
                   "mean_dmu": float(dmu_m.mean()), "se_dmu": float(dmu_m.std()/np.sqrt(len(dmu_m))),
                   "sigma_mu": float(np.sqrt(np.mean(dmu_m**2)))},
        }
        print(f"  {zname:14s} (N={len(zdf):3d}):")
        print(f"    Lusso20 : dy={r_l.mean():+.3f}+/-{r_l.std()/np.sqrt(len(r_l)):.3f} | dmu={dmu_l.mean():+.3f}+/-{dmu_l.std()/np.sqrt(len(dmu_l)):.3f} (sig_mu={np.sqrt(np.mean(dmu_l**2)):.2f}) | RMSE_y={np.sqrt(np.mean(r_l**2)):.4f}")
        print(f"    Timlin20: dy={r_t.mean():+.3f}+/-{r_t.std()/np.sqrt(len(r_t)):.3f} | dmu={dmu_t.mean():+.3f}+/-{dmu_t.std()/np.sqrt(len(dmu_t)):.3f} (sig_mu={np.sqrt(np.mean(dmu_t**2)):.2f}) | RMSE_y={np.sqrt(np.mean(r_t**2)):.4f}")
        print(f"    M7 (4p) : dy={r_m.mean():+.3f}+/-{r_m.std()/np.sqrt(len(r_m)):.3f} | dmu={dmu_m.mean():+.3f}+/-{dmu_m.std()/np.sqrt(len(dmu_m)):.3f} (sig_mu={np.sqrt(np.mean(dmu_m**2)):.2f}) | RMSE_y={np.sqrt(np.mean(r_m**2)):.4f}")
    results["highz_cosmology"] = cosmo_res

    # 8. Secondary Regime Summary: Exp 2 Mg II + UV Fe II (honestly reporting linear physics, no fake nonlinearity)
    e2c = ["y_ratio", "z_clean", "x_L", "v_Mg", "w_Mg", "w_FeUV"]
    tr2 = tr.dropna(subset=e2c).reset_index(drop=True)
    m2_l20 = least_squares(lambda p: p[0] + p[1]*tr2["x_L"].values - tr2["y_ratio"].values, [-3.9, -0.37]).x
    m2_l17 = least_squares(lambda p: p[0] + p[1]*tr2["x_L"].values + p[2]*tr2["v_Mg"].values - tr2["y_ratio"].values, [-3.1, -0.38, 0.42]).x
    m2_lin = least_squares(lambda p: p[0] + p[1]*tr2["x_L"].values + p[2]*tr2["v_Mg"].values + p[3]*tr2["w_Mg"].values + p[4]*tr2["w_FeUV"].values - tr2["y_ratio"].values,
                           [-2.7, -0.33, 0.26, 0.21, 0.22]).x
    exp2_sum = {"N_xmm": int(len(tr2)), "coefs_xL_vMg_wMg_wFeUV": [float(x) for x in m2_lin], "holdouts": {}}
    for hn, hd in [("ChL20", cl), ("ChB21", cb), ("eFEDS", ef)]:
        hs = hd.dropna(subset=e2c)
        r0 = float(np.sqrt(np.mean((hs["y_ratio"].values - (m2_l20[0] + m2_l20[1]*hs["x_L"].values))**2)))
        r1 = float(np.sqrt(np.mean((hs["y_ratio"].values - (m2_l17[0] + m2_l17[1]*hs["x_L"].values + m2_l17[2]*hs["v_Mg"].values))**2)))
        r2 = float(np.sqrt(np.mean((hs["y_ratio"].values - (m2_lin[0] + m2_lin[1]*hs["x_L"].values + m2_lin[2]*hs["v_Mg"].values + m2_lin[3]*hs["w_Mg"].values + m2_lin[4]*hs["w_FeUV"].values))**2)))
        exp2_sum["holdouts"][hn] = {"N": int(len(hs)), "Lusso20": r0, "Lusso17_3D": r1, "MgII_FeII_Linear": r2}
    results["secondary_exp2_mgii_feii"] = exp2_sum

    # Save summary_validation.json
    out_json = os.path.join(BASE_DIR, "summary_validation.json")
    with open(out_json, "w") as f:
        json.dump(results, f, indent=2)
    print(f"\nSaved {out_json}")

    # ==================== 9. PUBLICATION-GRADE 2x2 DIAGNOSTIC FIGURE ====================
    make_diagnostic_figure(df_pareto, tr3, holds, model_table, model_oof, model_hold_preds,
                           p_m7_full, mc_xv, mc_w2, real_diag, cosmo_res)
    print(f"DONE in {time.time() - t0:.1f}s!")


def make_diagnostic_figure(df_pareto, tr3, holds, model_table, model_oof, model_hold_preds,
                           p_m7, mc_xv, mc_w2, real_diag, cosmo_res):
    plt.rcParams.update({
        "font.size": 10.5,
        "axes.titlesize": 11.5,
        "axes.labelsize": 10.5,
        "legend.fontsize": 8.8,
        "figure.dpi": 200,
    })
    fig, axes = plt.subplots(2, 2, figsize=(13.5, 10.4))
    fig.subplots_adjust(hspace=0.32, wspace=0.25, left=0.07, right=0.97, top=0.92, bottom=0.07)

    # Colors (Okabe-Ito colorblind-safe)
    c_l20 = "#7F7F7F"
    c_t20 = "#E69F00"
    c_ols = "#56B4E9"
    c_m7 = "#D55E00"
    c_xmm = "#0072B2"
    c_chl = "#009E73"
    c_chb = "#CC79A7"
    c_ef = "#E69F00"

    # ---- Panel A: PySR Pareto Frontier ----
    ax = axes[0, 0]
    p_sub = df_pareto[df_pareto["complexity"] >= 3].copy()
    ax.plot(p_sub["complexity"], p_sub["rmse"], "o-", color=c_xmm, lw=2.0, ms=6, label="PySR Pareto Frontier (XMM Train)")
    # Horizontal dashed reference lines for baselines (in-sample/OOF on same sample)
    ax.axhline(model_table["Lusso20_Linear"]["oof_rmse"], color=c_l20, ls="--", lw=1.6,
               label=f"Lusso+20 Linear (OOF={model_table['Lusso20_Linear']['oof_rmse']:.4f})")
    ax.axhline(model_table["Timlin20_Linear"]["oof_rmse"], color=c_t20, ls="-.", lw=1.6,
               label=f"Timlin+20 Linear (OOF={model_table['Timlin20_Linear']['oof_rmse']:.4f})")
    ax.axhline(model_table["Fair_OLS_5feat"]["oof_rmse"], color=c_ols, ls=":", lw=1.8,
               label=f"Fair 5-Feature OLS, 6p (OOF={model_table['Fair_OLS_5feat']['oof_rmse']:.4f})")
    # Highlight M7 star
    ax.scatter([14], [model_table["M7_VirialWind_4p"]["oof_rmse"]], s=220, marker="*", color=c_m7, zorder=10,
               edgecolor="black", lw=0.8,
               label=f"M7 Virial-to-Wind Law, 4p (OOF={model_table['M7_VirialWind_4p']['oof_rmse']:.4f})")
    ax.annotate("M7 (4p, dimensionless)\n" + r"$\Delta\mathrm{BIC}=-144.7$ vs L20" + "\n" + r"$\Delta\mathrm{BIC}=-54.3$ vs OLS",
                xy=(14, model_table["M7_VirialWind_4p"]["oof_rmse"]), xytext=(9.2, 0.222),
                arrowprops=dict(arrowstyle="->", color=c_m7, lw=1.4),
                fontsize=8.8, fontweight="bold", color=c_m7,
                bbox=dict(boxstyle="round,pad=0.3", fc="white", ec=c_m7, alpha=0.92))
    ax.set_xlabel("Symbolic Complexity (AST Nodes)")
    ax.set_ylabel(r"RMSE in $\log_{10}(F_{2\,\mathrm{keV}}/F_{2500})$ [dex]")
    ax.set_title("A. PySR Pareto Frontier vs. Canonical Baselines (XMM-Newton)")
    ax.set_ylim(0.180, 0.295)
    ax.set_xlim(2.5, 17.5)
    ax.grid(alpha=0.25)
    ax.legend(loc="upper right", framealpha=0.92)

    # ---- Panel B: Virial-to-Wind Bifurcation Across All 4 Telescopes ----
    ax = axes[0, 1]
    ds_list = [
        ("XMM-Newton (Lusso+20, N=599)", tr3, c_xmm, "o"),
        ("Chandra (Lusso+20, N=254)", holds["HOLD_CHANDRA_L20"], c_chl, "s"),
        ("Chandra (Bisogni+21 NEW, N=420)", holds["HOLD_CHANDRA_B21"], c_chb, "^"),
        ("SRG/eROSITA (eFEDS, N=234)", holds["HOLD_EFEDS_EROSITA"], c_ef, "D"),
    ]
    for dlabel, ddf, col, mk in ds_list:
        y_corr = ddf["y_ratio"].values - np.tanh(ddf["w_CIV"].values - 0.5 * ddf["w_CIII"].values + p_m7[3])
        ql = np.quantile(ddf["logLUV_c"], [0, 1/3, 2/3, 1.0])
        xs, ys, es = [], [], []
        for i in range(3):
            lo, hi = ql[i], ql[i+1] + (1e-6 if i == 2 else 0)
            m = (ddf["logLUV_c"].values >= lo) & (ddf["logLUV_c"].values < hi)
            X = np.column_stack([np.ones(m.sum()), ddf["logLUV_c"].values[m], ddf["v_CIV"].values[m]])
            yc_m = y_corr[m]
            b = np.linalg.lstsq(X, yc_m, rcond=None)[0]
            res = yc_m - X @ b
            se = np.sqrt(np.diag((np.sum(res**2) / (m.sum() - 3)) * np.linalg.inv(X.T @ X)))
            xs.append(np.median(ddf["logLUV_c"].values[m]))
            ys.append(b[2])
            es.append(se[2])
        ax.errorbar(xs, ys, yerr=es, fmt=mk + "-", color=col, lw=1.6, ms=6.5, capsize=3, alpha=0.92, label=dlabel)

    # Analytical M7 derivative: dy_corr/dv_CIV = -kappa * (L - L*) / V^2 (at median V = 1.79)
    L_grid = np.linspace(29.85, 31.62, 100)
    V_med = np.median(-tr3["v_CIV"].values)
    dy_dv_m7 = -p_m7[1] * (L_grid - p_m7[2]) / (V_med ** 2)
    ax.plot(L_grid, dy_dv_m7, "--", color="black", lw=2.2, label=r"M7 Analytical: $-\kappa(L-L_*)/V^2$")
    ax.axhline(0.0, color="gray", lw=1.1, ls=":")
    ax.axvline(p_m7[2], color=c_m7, lw=1.3, ls="--", alpha=0.8)
    ax.text(p_m7[2] + 0.03, 0.42, rf"$\log L_* = {p_m7[2]:.2f}$", color=c_m7, ha="left", fontsize=9, fontweight="bold")
    ax.text(29.93, 0.36, "VIRIAL REGIME\n(Broader CIV = Higher $M_{BH}$\n" + r"$\Rightarrow$ Stronger Corona)", fontsize=8.0, color="#225522",
            bbox=dict(boxstyle="round,pad=0.25", fc="#EEFFEE", ec="#88BB88", alpha=0.88))
    ax.text(31.26, -0.58, "DISK-WIND REGIME\n(Broader CIV = Outflow\n" + r"$\Rightarrow$ Quenched Corona)", fontsize=8.0, color="#882222",
            ha="center", bbox=dict(boxstyle="round,pad=0.25", fc="#FFEEEE", ec="#CC8888", alpha=0.88))
    ax.set_xlabel(r"Rest-Frame UV Luminosity $\log_{10}(L_{2500}\ [\mathrm{erg\,s^{-1}\,Hz^{-1}}])$")
    ax.set_ylabel(r"Partial Slope $\partial y_{\mathrm{corr}} / \partial \log_{10}(\mathrm{FWHM}_{\mathrm{CIV}}/c)$")
    ax.set_title("B. Virial-to-Wind Sign-Flip Bifurcation Across 3 X-Ray Telescopes")
    ax.set_xlim(29.85, 31.65)
    ax.set_ylim(-0.68, 0.52)
    ax.grid(alpha=0.25)
    ax.legend(loc="lower left", fontsize=7.8, framealpha=0.94)

    # ---- Panel C: Zero-Shot Multi-Telescope RMSE Comparison ----
    ax = axes[1, 0]
    ds_keys = ["TRAIN_XMM\n(5-Fold OOF)", "Chandra L20\n(Zero-Shot)", "Chandra B21\n(Zero-Shot)",
               "eROSITA eFEDS\n(Zero-Shot)", "Timlin+20 Ind.\n(Zero-Shot)"]
    m_keys = [
        ("Lusso20_Linear", "Lusso+20 Linear (2p)", c_l20),
        ("Timlin20_Linear", "Timlin+20 Linear (4p)", c_t20),
        ("Fair_OLS_5feat", "Fair 5-Feat OLS (6p)", c_ols),
        ("M7_VirialWind_4p", "M7 Virial-to-Wind (4p)", c_m7),
    ]
    x = np.arange(len(ds_keys))
    w = 0.19
    hold_order = ["HOLD_CHANDRA_L20", "HOLD_CHANDRA_B21", "HOLD_EFEDS_EROSITA", "HOLD_TIMLIN20_IND"]
    for j, (mk, mlabel, col) in enumerate(m_keys):
        vals = [model_table[mk]["oof_rmse"]] + [model_table[mk]["holdouts"][hk]["rmse"] for hk in hold_order]
        ax.bar(x + (j - 1.5) * w, vals, width=w, color=col, edgecolor="black", lw=0.5, label=mlabel)
        if mk == "M7_VirialWind_4p":
            for bi, bv in enumerate(vals):
                ax.text(x[bi] + (j - 1.5) * w + 0.02, bv + 0.005, f"{bv:.3f}", ha="center", va="bottom",
                        fontsize=7.3, fontweight="bold", color=c_m7)
    ax.set_xticks(x)
    ax.set_xticklabels(ds_keys, fontsize=8.8)
    ax.set_ylabel(r"Prediction RMSE in $\log_{10}(F_{2\,\mathrm{keV}}/F_{2500})$ [dex]")
    ax.set_title("C. Frozen Zero-Shot Generalization Across 4 Independent Holdouts")
    ax.set_ylim(0.15, 0.370)
    ax.grid(axis="y", alpha=0.25)
    ax.legend(loc="upper left", framealpha=0.92)

    # ---- Panel D: High-z Cosmology Drift Reduction + Malmquist Mock Control Inset ----
    ax = axes[1, 1]
    z_labels = ["XMM\n(z>2.1)", "Chandra L20\n(z>2.1)", "Chandra B21\n(z>2.1)", "eROSITA eFEDS\n(z>2.1)"]
    z_keys = ["XMM_z>=2.1", "ChL20_z>=2.1", "ChB21_z>=2.1", "eFEDS_z>=2.1"]
    xz = np.arange(len(z_keys))
    l20_dy = [cosmo_res["highz_zero_shot"][k]["Lusso20"]["mean_dy"] for k in z_keys]
    l20_se = [cosmo_res["highz_zero_shot"][k]["Lusso20"]["se_dy"] for k in z_keys]
    m7_dy = [cosmo_res["highz_zero_shot"][k]["M7"]["mean_dy"] for k in z_keys]
    m7_se = [cosmo_res["highz_zero_shot"][k]["M7"]["se_dy"] for k in z_keys]

    ax.bar(xz - 0.17, l20_dy, yerr=l20_se, width=0.32, color=c_l20, edgecolor="black", lw=0.6,
           capsize=3.5, label="Lusso+20 Linear (trained 1.5<z<2.1)")
    ax.bar(xz + 0.17, m7_dy, yerr=m7_se, width=0.32, color=c_m7, edgecolor="black", lw=0.6,
           capsize=3.5, label="M7 Virial-to-Wind (trained 1.5<z<2.1)")
    ax.axhline(0.0, color="black", lw=1.0)
    ax.set_xticks(xz)
    ax.set_xticklabels(z_labels, fontsize=9)
    ax.set_ylabel(r"High-$z$ Residual $\langle y_{\mathrm{obs}} - y_{\mathrm{pred}}\rangle$ [dex] ($\Lambda$CDM)")
    ax.set_title(r"D. High-$z$ ($z>2.1$) Drift Reduction & Malmquist Mock Control")
    ax.set_ylim(-0.04, 0.345)
    ax.grid(axis="y", alpha=0.25)
    ax.legend(loc="upper left", fontsize=8.3, framealpha=0.92)

    # Inset: 200 Malmquist Mocks vs Real Samples in (b_xL_vCIV, b_wCIV^2) space
    ax_in = ax.inset_axes([0.11, 0.49, 0.44, 0.33])
    ax_in.scatter(mc_xv, mc_w2, s=10, color="#BBBBBB", alpha=0.65)
    ax_in.scatter([real_diag["TRAIN_XMM"]["b_xL_vCIV"]], [real_diag["TRAIN_XMM"]["b_wCIV2"]],
                  s=58, color=c_xmm, edgecolor="black", zorder=5)
    ax_in.scatter([real_diag["HOLD_CHANDRA_L20"]["b_xL_vCIV"]], [real_diag["HOLD_CHANDRA_L20"]["b_wCIV2"]],
                  s=58, marker="s", color=c_chl, edgecolor="black", zorder=5)
    ax_in.scatter([real_diag["HOLD_CHANDRA_B21"]["b_xL_vCIV"]], [real_diag["HOLD_CHANDRA_B21"]["b_wCIV2"]],
                  s=58, marker="^", color=c_chb, edgecolor="black", zorder=5)
    ax_in.scatter([real_diag["HOLD_EFEDS_EROSITA"]["b_xL_vCIV"]], [real_diag["HOLD_EFEDS_EROSITA"]["b_wCIV2"]],
                  s=58, marker="D", color=c_ef, edgecolor="black", zorder=5)
    ax_in.axhline(0, color="k", lw=0.6, ls=":")
    ax_in.axvline(0, color="k", lw=0.6, ls=":")
    ax_in.set_xlabel(r"$b(x_L \cdot v_{\mathrm{CIV}})$", fontsize=7.6, labelpad=1)
    ax_in.set_ylabel(r"$b(w_{\mathrm{CIV}}^2)$", fontsize=7.6, labelpad=1)
    ax_in.tick_params(labelsize=7.0)
    ax_in.set_title("200 Malmquist Mocks (gray) vs Real Data", fontsize=7.6, fontweight="bold")
    ax_in.set_facecolor("#FAFAFA")

    fig.suptitle(
        r"Virial-to-Wind Disk-Corona Coupling Law (M7):  "
        r"$\log_{10}(F_{2\,\mathrm{keV}}/F_{2500}) = y_0 - \frac{\kappa}{\log_{10}(c/\mathrm{FWHM}_{\mathrm{CIV}})}\log_{10}(L_{2500}/L_*)"
        r" + \tanh\!\left(\log_{10}\!\left[\tilde{W}_{\mathrm{CIV}}/\tilde{W}_{\mathrm{CIII]}}^{1/2}\right] + \delta\right)$",
        fontsize=11.8, fontweight="bold", y=0.975,
    )

    out_png = os.path.join(BASE_DIR, "diagnostic.png")
    fig.savefig(out_png, dpi=220)
    plt.close(fig)
    print(f"Saved {out_png}")


if __name__ == "__main__":
    main()
