#!/usr/bin/env python3
"""
Published asteroseismic scaling baselines, statistical evaluation suite,
spatial-block cross-validation, and rigorous control generators.
"""
import numpy as np
import pandas as pd
from scipy.optimize import minimize
from sklearn.linear_model import LinearRegression

NUMAX_SUN = 3090.0
DNU_SUN = 135.1
TEFF_SUN = 5772.0
NMAX_SUN = NUMAX_SUN / DNU_SUN


def build_features(df):
    """
    Build strictly non-leaking dimensionless observables from raw (numax, dnu, teff, feh, [afe]).
    """
    numax = np.asarray(df["numax"], dtype=float)
    dnu = np.asarray(df["dnu"], dtype=float)
    teff = np.asarray(df["teff"], dtype=float)
    feh = np.asarray(df["feh"], dtype=float)

    nmax = numax / dnu
    nu_rel = numax / NUMAX_SUN
    dnu_rel = dnu / DNU_SUN
    t_rel = teff / TEFF_SUN
    n_rel = nmax / NMAX_SUN

    feats = pd.DataFrame({
        "nmax": nmax,
        "inv_nmax": 1.0 / nmax,
        "x_n": np.log10(n_rel),
        "x_nu": np.log10(nu_rel),
        "x_dnu": np.log10(dnu_rel),
        "x_T": np.log10(t_rel),
        "x_Fe": feh,
        "nu_rel": nu_rel,
        "t_rel": t_rel,
        "n_rel": n_rel,
    }, index=df.index)
    if "afe" in df.columns:
        feats["x_a"] = np.asarray(df["afe"], dtype=float)
    return feats


def baseline_kb95(df):
    """Canonical Kjeldsen & Bedding (1995): y = log10(R_true / R_KB95) = 0."""
    return np.zeros(len(df), dtype=float)


def baseline_viani17_fixed(df):
    """
    Viani et al. (2017, ApJ 843, 11): nu_max proportional to g * Teff^(-1/2) * mu^(1/2).
    Using standard galactic chemical enrichment Z = Z_sun * 10^[Fe/H], Y = Y_p + (dY/dZ)*Z,
    neutral photospheric mean molecular weight mu_ph = (X + Y/4 + Z/16)^(-1).
    Since R_true / R_KB95 = f_Dnu^2 / f_numax and f_numax = (mu/mu_sun)^(1/2):
      y_Viani17 = -0.5 * log10(mu_ph / mu_ph_sun).
    """
    feh = np.clip(np.asarray(df["feh"], dtype=float), -3.0, 0.8)
    z_sun = 0.0134
    y_p = 0.2485
    y_sun = 0.2703
    dydz = (y_sun - y_p) / z_sun
    z = np.clip(z_sun * (10.0 ** feh), 1e-5, 0.10)
    y = np.clip(y_p + dydz * z, 0.24, 0.45)
    x = 1.0 - y - z
    mu = 1.0 / (x + 0.25 * y + z / 16.0)
    mu_sun = 1.0 / ((1.0 - y_sun - z_sun) + 0.25 * y_sun + z_sun / 16.0)
    return -0.5 * np.log10(mu / mu_sun)


def baseline_guggenberger16(df):
    """
    Exact published Guggenberger et al. (2016, MNRAS 460, 4277) reference function
    for Delta_nu_ref(Teff, [Fe/H]):
      Delta_nu_ref = A * exp(lam * t) * cos(omega * t + phi) + B,  t = Teff / 10^4 K
      A = 0.64*[Fe/H] + 1.78, lam = -0.55*[Fe/H] + 1.23, omega = 22.21,
      phi = 0.48*[Fe/H] + 0.12, B = 0.66*[Fe/H] + 134.92.
    Predicts f_Dnu = Delta_nu_ref / 135.1 => y = 2 * log10(f_Dnu).
    """
    t = np.asarray(df["teff"], dtype=float) / 1e4
    feh = np.clip(np.asarray(df["feh"], dtype=float), -2.5, 0.6)
    A = 0.64 * feh + 1.78
    lam = -0.55 * feh + 1.23
    omega = 22.21
    phi = 0.48 * feh + 0.12
    B = 0.66 * feh + 134.92
    dnu_ref = A * np.exp(lam * t) * np.cos(omega * t + phi) + B
    f_dnu = np.clip(dnu_ref / DNU_SUN, 0.7, 1.3)
    return 2.0 * np.log10(f_dnu)


def make_spatial_folds(ra, dec, n_splits=5, n_ra=5, n_dec=4):
    """
    Deterministic spatial-block folds across (RA, Dec) so spatially correlated
    Gaia parallax zero-point errors never leak between train and validation folds.
    """
    ra = np.asarray(ra, dtype=float)
    dec = np.asarray(dec, dtype=float)
    ra_q = pd.qcut(ra, q=n_ra, labels=False, duplicates="drop")
    dec_q = pd.qcut(dec, q=n_dec, labels=False, duplicates="drop")
    tile_id = ra_q * 10 + dec_q
    # Assign tiles greedily to balance fold counts
    unique_tiles = np.unique(tile_id)
    tile_counts = sorted([(int(np.sum(tile_id == t)), t) for t in unique_tiles], reverse=True)
    fold_sizes = np.zeros(n_splits, dtype=int)
    tile_to_fold = {}
    for cnt, t in tile_counts:
        f = int(np.argmin(fold_sizes))
        tile_to_fold[t] = f
        fold_sizes[f] += cnt
    folds = np.array([tile_to_fold[t] for t in tile_id], dtype=int)
    return folds


def eval_metrics(y_true, y_pred, k_params=0, y_err=None):
    """
    Compute RMSE (dex), MAE (dex), median bias (dex), fractional radius RMSE (%),
    R^2, Gaussian NLL, and BIC.
    """
    y_true = np.asarray(y_true, dtype=float)
    y_pred = np.asarray(y_pred, dtype=float)
    m = np.isfinite(y_true) & np.isfinite(y_pred)
    yt, yp = y_true[m], y_pred[m]
    n = len(yt)
    res = yt - yp
    mse = float(np.mean(res ** 2))
    rmse = float(np.sqrt(mse))
    mae = float(np.mean(np.abs(res)))
    med_bias = float(np.median(res))
    mad_sigma = float(1.4826 * np.median(np.abs(res - med_bias)))
    ss_tot = float(np.sum((yt - np.mean(yt)) ** 2))
    r2 = float(1.0 - np.sum(res ** 2) / ss_tot) if ss_tot > 0 else np.nan
    # Profile Gaussian log-likelihood (homoscedastic sigma_hat = sqrt(MSE))
    nll = 0.5 * n * (np.log(2.0 * np.pi * max(mse, 1e-18)) + 1.0)
    bic = 2.0 * nll + (k_params + 1) * np.log(max(n, 1))
    # Fractional radius RMSE: std of (10^res - 1) in percent
    frac_rmse_pct = float(100.0 * np.sqrt(np.mean((10.0 ** res - 1.0) ** 2)))
    out = {
        "n": int(n),
        "k_params": int(k_params),
        "rmse_dex": rmse,
        "mad_sigma_dex": mad_sigma,
        "mae_dex": mae,
        "med_bias_dex": med_bias,
        "frac_rmse_pct": frac_rmse_pct,
        "r2": r2,
        "nll": float(nll),
        "bic": float(bic),
    }
    if y_err is not None:
        ye = np.asarray(y_err, dtype=float)[m]
        ok = np.isfinite(ye) & (ye > 0)
        if np.sum(ok) > 0:
            out["red_chi2"] = float(np.mean((res[ok] / ye[ok]) ** 2))
    return out


def bootstrap_delta_rmse(y_true, y_pred_model, y_pred_base, n_boot=2000, seed=42):
    """Paired bootstrap 95% CI and p-value for delta_RMSE = RMSE(model) - RMSE(base)."""
    rng = np.random.default_rng(seed)
    yt = np.asarray(y_true, dtype=float)
    ym = np.asarray(y_pred_model, dtype=float)
    yb = np.asarray(y_pred_base, dtype=float)
    m = np.isfinite(yt) & np.isfinite(ym) & np.isfinite(yb)
    yt, ym, yb = yt[m], ym[m], yb[m]
    e_m2 = (yt - ym) ** 2
    e_b2 = (yt - yb) ** 2
    n = len(yt)
    idx = rng.integers(0, n, size=(n_boot, n))
    dr = np.sqrt(np.mean(e_m2[idx], axis=1)) - np.sqrt(np.mean(e_b2[idx], axis=1))
    obs = float(np.sqrt(np.mean(e_m2)) - np.sqrt(np.mean(e_b2)))
    lo, hi = float(np.percentile(dr, 2.5)), float(np.percentile(dr, 97.5))
    pval = float(np.mean(dr >= 0.0)) if obs < 0 else float(np.mean(dr <= 0.0))
    return {"delta_rmse_dex": obs, "ci95_lo": lo, "ci95_hi": hi, "p_boot": max(pval, 1.0 / (n_boot + 1))}
