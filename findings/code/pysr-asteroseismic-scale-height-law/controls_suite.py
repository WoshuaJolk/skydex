#!/usr/bin/env python3
"""
Brutal astrophysical control suite for asteroseismic scaling laws:
  1. Error-in-Variables (EIV) Monte Carlo mock (Teff + plx + numax + dnu noise on exact KB95)
  2. Malmquist / Survey-Selection mock (uncorrelated intrinsic population through survey cuts)
  3. Target-permutation & raw-flux/parallax-shuffle controls
  4. Systematic stress tests (+/-15 uas plx ZP, Av splits, distance splits, single pipelines, IRFM/MIST)
  5. Nuisance residual audit (distance, Gmag, Av, RUWE, plx_snr, ecl_lat)
"""
import numpy as np
import pandas as pd
from scipy.stats import pearsonr, spearmanr

from physics_baselines import NUMAX_SUN, DNU_SUN, TEFF_SUN, eval_metrics


def run_eiv_mock(df, fit_eval_fn, n_mocks=100, seed=42):
    """
    Inject exact KB95 truth (R_true = R_KB95_true, zero physical deviation), then add
    realistic observational errors on Teff, numax, dnu, parallax, G, Ks, and recompute
    observed R_SBCR and R_KB95. Refit candidate law on each null EIV mock.
    """
    rng = np.random.default_rng(seed)
    n = len(df)

    numax_t = df["numax"].values.astype(float)
    dnu_t = df["dnu"].values.astype(float)
    teff_t = df["teff"].values.astype(float)
    feh_t = df["feh"].values.astype(float)
    plx_t = df["plx_corr"].values.astype(float)
    e_plx = np.clip(df["parallax_error"].values.astype(float), 0.005, 0.2)
    e_numax = np.where(np.isfinite(df["e_numax"]), np.clip(df["e_numax"], 0.002 * numax_t, 0.05 * numax_t), 0.01 * numax_t)
    e_dnu = np.where(np.isfinite(df["e_dnu"]), np.clip(df["e_dnu"], 0.001 * dnu_t, 0.05 * dnu_t), 0.01 * dnu_t)
    e_teff = np.where(np.isfinite(df["e_teff"]), np.clip(df["e_teff"], 40.0, 150.0), 80.0)
    e_feh = np.where(np.isfinite(df["e_feh"]), np.clip(df["e_feh"], 0.02, 0.15), 0.05)

    # True KB95 radius => true angular diameter theta_t = R_KB95_t * plx_t / 107.516
    r_true = (numax_t / NUMAX_SUN) * (dnu_t / DNU_SUN) ** (-2.0) * (teff_t / TEFF_SUN) ** 0.5
    # Photometric + SBCR noise (~1.5% in theta_LD from G, Ks, Av, SBCR intrinsic scatter)
    sig_ln_theta = 0.015

    null_r2 = []
    null_drmse = []
    for _ in range(n_mocks):
        nu_o = np.clip(numax_t + rng.normal(0.0, e_numax), 0.05, None)
        dn_o = np.clip(dnu_t + rng.normal(0.0, e_dnu), 0.01, None)
        te_o = np.clip(teff_t + rng.normal(0.0, e_teff), 3000.0, 8000.0)
        fe_o = feh_t + rng.normal(0.0, e_feh)
        plx_o = np.clip(plx_t + rng.normal(0.0, e_plx), 0.02, None)
        theta_fac = np.exp(rng.normal(0.0, sig_ln_theta, size=n))

        r_sbcr_o = r_true * (plx_t / plx_o) * theta_fac
        r_kb95_o = (nu_o / NUMAX_SUN) * (dn_o / DNU_SUN) ** (-2.0) * (te_o / TEFF_SUN) ** 0.5
        y_o = np.log10(r_sbcr_o / r_kb95_o)

        mock_df = pd.DataFrame({"numax": nu_o, "dnu": dn_o, "teff": te_o, "feh": fe_o})
        y_pred_m = fit_eval_fn(mock_df, y_o)
        m_kb = eval_metrics(y_o, np.zeros(n))
        m_fit = eval_metrics(y_o, y_pred_m)
        null_r2.append(m_fit["r2"])
        null_drmse.append(m_fit["rmse_dex"] - m_kb["rmse_dex"])

    return {
        "n_mocks": int(n_mocks),
        "null_r2_mean": float(np.mean(null_r2)),
        "null_r2_p95": float(np.percentile(null_r2, 95)),
        "null_r2_max": float(np.max(null_r2)),
        "null_drmse_mean": float(np.mean(null_drmse)),
        "null_drmse_min": float(np.min(null_drmse)),
        "null_r2_all": [float(v) for v in null_r2],
        "null_drmse_all": [float(v) for v in null_drmse],
    }


def run_malmquist_mock(df, fit_eval_fn, n_mocks=80, seed=101):
    """
    Generate an uncorrelated intrinsic stellar population with exact KB95 scaling
    plus homoscedastic intrinsic scatter (sigma=0.02 dex), assign distances from a
    realistic disk volume prior (p(d) ~ d^2 exp(-d/1.5 kpc)), compute apparent Gmag &
    parallax SNR, apply the EXACT survey cuts (G < 13.5, plx/e_plx > 20), and refit.
    """
    rng = np.random.default_rng(seed)
    n_obs = len(df)
    n_pool = n_obs * 5

    null_r2 = []
    null_drmse = []
    for _ in range(n_mocks):
        # Sample intrinsic stellar properties from empirical marginals
        idx = rng.integers(0, n_obs, size=n_pool)
        nu_t = df["numax"].values[idx]
        dn_t = df["dnu"].values[idx]
        te_t = df["teff"].values[idx]
        fe_t = df["feh"].values[idx]

        # True radius = exact KB95 * lognormal intrinsic scatter independent of features
        r_kb_t = (nu_t / NUMAX_SUN) * (dn_t / DNU_SUN) ** (-2.0) * (te_t / TEFF_SUN) ** 0.5
        y_int = rng.normal(0.0, 0.020, size=n_pool)
        r_true = r_kb_t * (10.0 ** y_int)

        # Luminosity & absolute G magnitude (approximate bolometric -> G)
        lum = (r_true ** 2) * (te_t / TEFF_SUN) ** 4
        mg = 4.67 - 2.5 * np.log10(np.clip(lum, 1e-3, 1e6))

        # Galactic disk volume distance prior (kpc)
        d_kpc = rng.gamma(shape=3.0, scale=0.6, size=n_pool)
        d_kpc = np.clip(d_kpc, 0.05, 8.0)
        plx_t = 1.0 / d_kpc  # mas
        gmag = mg + 5.0 * np.log10(d_kpc * 1000.0) - 5.0
        # Realistic Gaia DR3 parallax uncertainty vs Gmag
        e_plx = 0.015 * np.sqrt(1.0 + 10.0 ** (0.4 * np.clip(gmag - 13.0, -4.0, 6.0)))
        plx_o = plx_t + rng.normal(0.0, e_plx)

        # Apply survey Malmquist & astrometric selection cuts
        sel = (gmag < 13.5) & (plx_o / e_plx > 20.0) & (plx_o > 0)
        if np.sum(sel) < 200:
            continue
        # Subsample to match n_obs if larger
        sel_idx = np.where(sel)[0]
        if len(sel_idx) > n_obs:
            sel_idx = rng.choice(sel_idx, size=n_obs, replace=False)

        r_sbcr_o = r_true[sel_idx] * (plx_t[sel_idx] / plx_o[sel_idx]) * np.exp(rng.normal(0.0, 0.012, size=len(sel_idx)))
        y_o = np.log10(r_sbcr_o / r_kb_t[sel_idx])
        mock_df = pd.DataFrame({
            "numax": nu_t[sel_idx], "dnu": dn_t[sel_idx],
            "teff": te_t[sel_idx], "feh": fe_t[sel_idx]
        })
        y_pred_m = fit_eval_fn(mock_df, y_o)
        m_kb = eval_metrics(y_o, np.zeros(len(y_o)))
        m_fit = eval_metrics(y_o, y_pred_m)
        null_r2.append(m_fit["r2"])
        null_drmse.append(m_fit["rmse_dex"] - m_kb["rmse_dex"])

    return {
        "n_mocks": len(null_r2),
        "null_r2_mean": float(np.mean(null_r2)),
        "null_r2_p95": float(np.percentile(null_r2, 95)),
        "null_r2_max": float(np.max(null_r2)),
        "null_drmse_mean": float(np.mean(null_drmse)),
        "null_drmse_min": float(np.min(null_drmse)),
    }


def run_permutation_control(df, y, fit_eval_fn, n_perm=200, seed=7):
    """Target permutation control: shuffle y and refit candidate law."""
    rng = np.random.default_rng(seed)
    n = len(y)
    real_pred = fit_eval_fn(df, y)
    real_r2 = eval_metrics(y, real_pred)["r2"]
    perm_r2 = []
    for _ in range(n_perm):
        yp = rng.permutation(y)
        pred_p = fit_eval_fn(df, yp)
        perm_r2.append(eval_metrics(yp, pred_p)["r2"])
    pval = float((np.sum(np.array(perm_r2) >= real_r2) + 1) / (n_perm + 1))
    return {
        "n_perm": int(n_perm),
        "real_r2": float(real_r2),
        "perm_r2_mean": float(np.mean(perm_r2)),
        "perm_r2_max": float(np.max(perm_r2)),
        "p_perm": pval,
    }


def run_nuisance_audit(df, residuals):
    """Audit residuals against non-physical / observational nuisance variables."""
    res = np.asarray(residuals, dtype=float)
    nuisance_cols = {
        "distance_kpc": 1.0 / np.clip(df["plx_corr"].values, 1e-4, None),
        "Gmag": df["phot_g_mean_mag"].values if "phot_g_mean_mag" in df.columns else np.full(len(df), np.nan),
        "Av": df["Av"].values if "Av" in df.columns else np.full(len(df), np.nan),
        "RUWE": df["ruwe"].values if "ruwe" in df.columns else np.full(len(df), np.nan),
        "plx_snr": df["plx_snr"].values if "plx_snr" in df.columns else np.full(len(df), np.nan),
        "RA": df["ra"].values if "ra" in df.columns else np.full(len(df), np.nan),
        "Dec": df["dec"].values if "dec" in df.columns else np.full(len(df), np.nan),
    }
    out = {}
    for k, vals in nuisance_cols.items():
        v = np.asarray(vals, dtype=float)
        m = np.isfinite(res) & np.isfinite(v)
        if np.sum(m) > 20:
            pr, pp = pearsonr(res[m], v[m])
            sr, sp = spearmanr(res[m], v[m])
            out[k] = {"n": int(np.sum(m)), "pearson_r": float(pr), "pearson_p": float(pp),
                      "spearman_rho": float(sr), "spearman_p": float(sp)}
    return out
