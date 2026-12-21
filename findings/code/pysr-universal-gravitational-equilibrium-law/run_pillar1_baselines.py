#!/usr/bin/env python3
"""
Evaluate all 6 pre-registered Pillar 1 canonical baselines on:
  - Norris+14 (in-sample, 5-fold grouped/stratified CV, Leave-One-Class-Out CV)
  - Zero-shot independent surveys: Dabringhausen+16 (all, unseen, Virgo, Coma),
    Baumgardt+18 MW GCs (all, unseen), Zaritsky+06 (all, Galaxy Clusters),
    plus massive galaxy surveys (SDSS Bernardi+03, 6dFGS, MaNGA DynPop).
"""
import os
import json
import numpy as np
import pandas as pd
from scipy.optimize import least_squares
from sklearn.model_selection import StratifiedGroupKFold
from astropy.coordinates import SkyCoord
import astropy.units as u

from fetch_data import LOG10_K0_OVER_2PIG, G_L_COEFF_MS2, A0_MOND, H0_SI

DATA_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")


def pred_logRe_from_logUps(log_sig, log_Ie, log_Ups_pred):
    return LOG10_K0_OVER_2PIG + 2.0 * log_sig - log_Ie - log_Ups_pred


def metrics_on_logRe(y_true, y_pred, k_params):
    resid = y_true - y_pred
    n = len(y_true)
    mse = float(np.mean(resid ** 2))
    rmse = float(np.sqrt(mse))
    mae = float(np.mean(np.abs(resid)))
    ss_tot = float(np.sum((y_true - np.mean(y_true)) ** 2))
    r2 = float(1.0 - np.sum(resid ** 2) / ss_tot) if ss_tot > 0 else np.nan
    # Gaussian NLL (profiled over sigma_err)
    nll = 0.5 * n * (np.log(2.0 * np.pi * max(mse, 1e-12)) + 1.0)
    bic = 2.0 * nll + k_params * np.log(max(n, 1))
    bias = float(np.mean(resid))
    return {"N": n, "k": k_params, "RMSE": rmse, "MAE": mae, "R2": r2, "Bias": bias, "NLL": float(nll), "BIC": float(bic)}


def build_sky_groups(df, radius_arcsec=15.0):
    """Assign same group ID to objects within radius_arcsec of each other."""
    n = len(df)
    groups = np.arange(n)
    valid = df["RA"].notna() & df["Dec"].notna()
    idx = np.where(valid.values)[0]
    if len(idx) > 1:
        coords = SkyCoord(df.loc[valid, "RA"].values * u.deg, df.loc[valid, "Dec"].values * u.deg)
        i1, i2, _, _ = coords.search_around_sky(coords, radius_arcsec * u.arcsec)
        # Union-find
        parent = list(range(n))
        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x
        for a, b in zip(i1, i2):
            ra, rb = find(idx[a]), find(idx[b])
            if ra != rb:
                parent[rb] = ra
        groups = np.array([find(i) for i in range(n)])
    return groups


# ------------------------------------------------------------------
# Baseline model definitions: each returns (fit_fn, pred_logUps_fn, k)
# ------------------------------------------------------------------
def fit_B0_Virial(log_sig, log_Ie, log_Re):
    log_Ups = LOG10_K0_OVER_2PIG + 2.0 * log_sig - log_Ie - log_Re
    c0 = float(np.mean(log_Ups))
    return np.array([c0])

def pred_B0_Virial(params, log_sig, log_Ie):
    return np.full_like(log_sig, params[0], dtype=float)


def fit_B1_LinearFP(log_sig, log_Ie, log_Re):
    # log_Re = a*log_sig + b*log_Ie + c  <=>  log_Ups = (LOG10_K0 - c) + (2-a)*log_sig + (-1-b)*log_Ie
    log_Ups = LOG10_K0_OVER_2PIG + 2.0 * log_sig - log_Ie - log_Re
    X = np.column_stack([np.ones_like(log_sig), log_sig, log_Ie])
    beta, *_ = np.linalg.lstsq(X, log_Ups, rcond=None)
    return beta

def pred_B1_LinearFP(params, log_sig, log_Ie):
    return params[0] + params[1] * log_sig + params[2] * log_Ie


def fit_B2_Zaritsky08_FM(log_sig, log_Ie, log_Re):
    log_Ups = LOG10_K0_OVER_2PIG + 2.0 * log_sig - log_Ie - log_Re
    X = np.column_stack([np.ones_like(log_sig), log_sig, log_Ie, log_sig**2, log_Ie**2, log_sig * log_Ie])
    beta, *_ = np.linalg.lstsq(X, log_Ups, rcond=None)
    return beta

def pred_B2_Zaritsky08_FM(params, log_sig, log_Ie):
    return (params[0] + params[1]*log_sig + params[2]*log_Ie
            + params[3]*log_sig**2 + params[4]*log_Ie**2 + params[5]*log_sig*log_Ie)


def pred_B3_RAR_MOND(params, log_sig, log_Ie):
    # params = [log10(Ups_star), log10(a0 / 1.2e-10)]
    ups_star = 10.0 ** params[0]
    a0 = A0_MOND * (10.0 ** params[1])
    Ie = 10.0 ** log_Ie
    g_bar = ups_star * G_L_COEFF_MS2 * Ie
    x = np.sqrt(np.clip(g_bar / a0, 1e-12, 1e12))
    # g_dyn = g_bar / (1 - exp(-x)) => Ups_dyn = Ups_star / (1 - exp(-x))
    denom = -np.expm1(-x)  # numerically exact 1 - exp(-x)
    ups_dyn = ups_star / np.clip(denom, 1e-12, None)
    return np.log10(ups_dyn)

def fit_B3_RAR_MOND(log_sig, log_Ie, log_Re):
    log_Ups = LOG10_K0_OVER_2PIG + 2.0 * log_sig - log_Ie - log_Re
    res = least_squares(lambda p: pred_B3_RAR_MOND(p, log_sig, log_Ie) - log_Ups,
                        x0=[0.5, 0.0], bounds=([-1.0, -3.0], [2.0, 3.0]))
    return res.x


def pred_B3b_RAR_fixed_a0(params, log_sig, log_Ie):
    return pred_B3_RAR_MOND(np.array([params[0], 0.0]), log_sig, log_Ie)

def fit_B3b_RAR_fixed_a0(log_sig, log_Ie, log_Re):
    log_Ups = LOG10_K0_OVER_2PIG + 2.0 * log_sig - log_Ie - log_Re
    res = least_squares(lambda p: pred_B3b_RAR_fixed_a0(p, log_sig, log_Ie) - log_Ups,
                        x0=[0.5], bounds=([-1.0], [2.0]))
    return res.x


def pred_B4_ConstSigmaDM(params, log_sig, log_Ie):
    # Ups_dyn = Ups_star + Sigma_DM / Ie
    ups_star = 10.0 ** params[0]
    sig_dm = 10.0 ** params[1]
    Ie = 10.0 ** log_Ie
    return np.log10(ups_star + sig_dm / Ie)

def fit_B4_ConstSigmaDM(log_sig, log_Ie, log_Re):
    log_Ups = LOG10_K0_OVER_2PIG + 2.0 * log_sig - log_Ie - log_Re
    res = least_squares(lambda p: pred_B4_ConstSigmaDM(p, log_sig, log_Ie) - log_Ups,
                        x0=[0.4, 2.0], bounds=([-1.0, -2.0], [2.0, 6.0]))
    return res.x


def pred_B5_CosmoVirial(params, log_sig, log_Ie):
    # Ups_dyn = (Ups_star/2) * (1 + sqrt(1 + eta * (H0 * sigma / (Ups_star * g_L))^2))
    ups_star = 10.0 ** params[0]
    eta = 10.0 ** params[1]
    sig_ms = (10.0 ** log_sig) * 1e3
    g_bar = ups_star * G_L_COEFF_MS2 * (10.0 ** log_Ie)
    chi = (H0_SI * sig_ms) / g_bar
    ups_dyn = 0.5 * ups_star * (1.0 + np.sqrt(1.0 + eta * (chi ** 2)))
    return np.log10(ups_dyn)

def fit_B5_CosmoVirial(log_sig, log_Ie, log_Re):
    log_Ups = LOG10_K0_OVER_2PIG + 2.0 * log_sig - log_Ie - log_Re
    res = least_squares(lambda p: pred_B5_CosmoVirial(p, log_sig, log_Ie) - log_Ups,
                        x0=[0.4, 2.0], bounds=([-1.0, -4.0], [2.0, 10.0]))
    return res.x


MODELS = {
    "B0_Virial":       (fit_B0_Virial, pred_B0_Virial, 1),
    "B1_LinearFP":     (fit_B1_LinearFP, pred_B1_LinearFP, 3),
    "B2_Zaritsky08":   (fit_B2_Zaritsky08_FM, pred_B2_Zaritsky08_FM, 6),
    "B3_RAR_MOND":     (fit_B3_RAR_MOND, pred_B3_RAR_MOND, 2),
    "B3b_RAR_fix_a0":  (fit_B3b_RAR_fixed_a0, pred_B3b_RAR_fixed_a0, 1),
    "B4_ConstSigmaDM": (fit_B4_ConstSigmaDM, pred_B4_ConstSigmaDM, 2),
    "B5_CosmoVirial":  (fit_B5_CosmoVirial, pred_B5_CosmoVirial, 2),
}


def run_all():
    df_n = pd.read_csv(os.path.join(DATA_DIR, "norris14.csv"))
    df_df16 = pd.read_csv(os.path.join(DATA_DIR, "df16.csv"))
    df_bh18 = pd.read_csv(os.path.join(DATA_DIR, "bh18_gc.csv"))
    df_z06 = pd.read_csv(os.path.join(DATA_DIR, "zaritsky06.csv"))

    # Define 4 major LOCO classes in Norris+14
    loco_map = {
        "Giant_E_S0": df_n["Type"] == 1,
        "dE":         df_n["Type"] == 2,
        "dSph_UFD":   df_n["Type"] == 3,
        "GC_UCD_CSS": df_n["Type"].isin([5, 6, 7]),
    }

    groups = build_sky_groups(df_n, radius_arcsec=15.0)
    # Stratify by major class (merge rare Type 7 into 5)
    strat = df_n["Type"].replace({7: 5, 6: 5}).values
    sgkf = StratifiedGroupKFold(n_splits=5)

    ls_n = df_n["log_sig"].values
    li_n = df_n["log_Ie"].values
    lr_n = df_n["log_Re"].values

    print("=" * 115)
    print(f"{'Model':16s} | {'k':2s} | {'In-RMSE':7s} {'BIC':8s} | {'5F-CV':7s} | {'LOCO-All':8s} {'(dSph':7s} {'GC':6s} {'dE':6s} {'E)':6s} | {'DF16-U':7s} {'BH18-U':7s} {'Z06-Cl':7s}")
    print("-" * 115)

    results = {}
    for name, (fit_fn, pred_fn, k) in MODELS.items():
        # Full Norris+14 fit
        p_full = fit_fn(ls_n, li_n, lr_n)
        pred_in = pred_logRe_from_logUps(ls_n, li_n, pred_fn(p_full, ls_n, li_n))
        m_in = metrics_on_logRe(lr_n, pred_in, k)

        # 5-fold stratified grouped CV
        oof_5f = np.zeros_like(lr_n)
        for tr, va in sgkf.split(ls_n, strat, groups):
            p_f = fit_fn(ls_n[tr], li_n[tr], lr_n[tr])
            oof_5f[va] = pred_logRe_from_logUps(ls_n[va], li_n[va], pred_fn(p_f, ls_n[va], li_n[va]))
        m_5f = metrics_on_logRe(lr_n, oof_5f, k)

        # LOCO CV
        oof_loco = np.zeros_like(lr_n)
        loco_rmses = {}
        for cname, mask in loco_map.items():
            va = mask.values
            tr = ~va
            p_l = fit_fn(ls_n[tr], li_n[tr], lr_n[tr])
            pred_va = pred_logRe_from_logUps(ls_n[va], li_n[va], pred_fn(p_l, ls_n[va], li_n[va]))
            oof_loco[va] = pred_va
            loco_rmses[cname] = float(np.sqrt(np.mean((lr_n[va] - pred_va) ** 2)))
        m_loco = metrics_on_logRe(lr_n, oof_loco, k)

        # Zero-shot evaluations
        def eval_zs(sub_df):
            pr = pred_logRe_from_logUps(sub_df["log_sig"].values, sub_df["log_Ie"].values,
                                        pred_fn(p_full, sub_df["log_sig"].values, sub_df["log_Ie"].values))
            return metrics_on_logRe(sub_df["log_Re"].values, pr, k)

        zs_df16_all = eval_zs(df_df16)
        zs_df16_u = eval_zs(df_df16[~df_df16["in_norris14"]])
        zs_virgo = eval_zs(df_df16[df_df16["is_Virgo"]])
        zs_coma = eval_zs(df_df16[df_df16["is_Coma"]])
        zs_bh18_all = eval_zs(df_bh18)
        zs_bh18_u = eval_zs(df_bh18[~df_bh18["in_norris14"]])
        zs_z06_all = eval_zs(df_z06)
        zs_z06_cl = eval_zs(df_z06[df_z06["is_Cluster"]])

        print(f"{name:16s} | {k:2d} | {m_in['RMSE']:7.4f} {m_in['BIC']:8.1f} | {m_5f['RMSE']:7.4f} | "
              f"{m_loco['RMSE']:8.4f} {loco_rmses['dSph_UFD']:7.4f} {loco_rmses['GC_UCD_CSS']:6.3f} "
              f"{loco_rmses['dE']:6.3f} {loco_rmses['Giant_E_S0']:6.3f} | "
              f"{zs_df16_u['RMSE']:7.4f} {zs_bh18_u['RMSE']:7.4f} {zs_z06_cl['RMSE']:7.4f}")

        results[name] = {
            "params": [float(x) for x in p_full],
            "in_sample": m_in,
            "cv_5fold": m_5f,
            "loco_all": m_loco,
            "loco_by_class": loco_rmses,
            "zs_df16_all": zs_df16_all,
            "zs_df16_unseen": zs_df16_u,
            "zs_df16_virgo": zs_virgo,
            "zs_df16_coma": zs_coma,
            "zs_bh18_all": zs_bh18_all,
            "zs_bh18_unseen": zs_bh18_u,
            "zs_z06_all": zs_z06_all,
            "zs_z06_clusters": zs_z06_cl,
        }

    print("=" * 115)
    for name, r in results.items():
        print(f"  {name:16s} params={np.round(r['params'], 4)} | Virgo={r['zs_df16_virgo']['RMSE']:.4f} | Coma={r['zs_df16_coma']['RMSE']:.4f} | Z06_all={r['zs_z06_all']['RMSE']:.4f}")

    with open(os.path.join(DATA_DIR, "pillar1_baselines.json"), "w") as f:
        json.dump(results, f, indent=2)


if __name__ == "__main__":
    run_all()
