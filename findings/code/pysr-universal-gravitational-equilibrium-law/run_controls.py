#!/usr/bin/env python3
"""
Brutal Falsification Controls & Uncertainty Quantification for the
2-Parameter Universal Gravitational Equilibrium Law:
    Re = (k0 * sqrt(sigma0) / (2*pi*G*Ups0)) * sigma^(3/2) / (Ie + I0)
  <=>  Ups_dyn = Ups0 * sqrt(sigma / sigma0) * (1 + I0 / Ie)
"""
import os
import json
import numpy as np
import pandas as pd
from scipy.optimize import least_squares
from scipy.stats import spearmanr

from fetch_data import LOG10_K0_OVER_2PIG, G_PC_KMS2_MSUN, K0_VIRIAL, G_L_COEFF_MS2
from run_pillar1_baselines import pred_logRe_from_logUps, metrics_on_logRe, MODELS as BASELINES

DATA_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")


def pred_LawA(p, ls, li):
    # p = [log10(Ups0), log10(I0)]
    return p[0] + 0.5 * (ls - 2.0) + np.log10(1.0 + (10.0 ** (p[1] - li)))


def fit_LawA(ls, li, lr):
    y = LOG10_K0_OVER_2PIG + 2.0 * ls - li - lr
    res = least_squares(lambda p: pred_LawA(p, ls, li) - y, [0.55, 1.5], bounds=([-2.0, -3.0], [3.0, 6.0]))
    return res.x


def pred_LawA_free_exp(p, ls, li):
    # p = [log10(Ups0), log10(I0), alpha_sig, beta_I]
    return p[0] + p[2] * (ls - 2.0) + np.log10(1.0 + (10.0 ** (p[3] * (p[1] - li))))


def fit_LawA_free_exp(ls, li, lr):
    y = LOG10_K0_OVER_2PIG + 2.0 * ls - li - lr
    res = least_squares(lambda p: pred_LawA_free_exp(p, ls, li) - y, [0.55, 1.5, 0.5, 1.0],
                        bounds=([-2.0, -3.0, 0.0, 0.1], [3.0, 6.0, 1.5, 2.5]))
    return res.x


def rmse(a, b):
    return float(np.sqrt(np.mean((a - b) ** 2)))


def run_all_controls():
    rng = np.random.default_rng(42)
    dn = pd.read_csv(os.path.join(DATA_DIR, "norris14.csv"))
    ddf = pd.read_csv(os.path.join(DATA_DIR, "df16.csv"))
    dbh = pd.read_csv(os.path.join(DATA_DIR, "bh18_gc.csv"))
    dz = pd.read_csv(os.path.join(DATA_DIR, "zaritsky06.csv"))

    ls_n, li_n, lr_n = dn["log_sig"].values, dn["log_Ie"].values, dn["log_Re"].values
    fit_fp, pred_fp, _ = BASELINES["B1_LinearFP"]
    fit_z08, pred_z08, _ = BASELINES["B2_Zaritsky08"]
    fit_vir, pred_vir, _ = BASELINES["B0_Virial"]

    # Point estimates
    p_real = fit_LawA(ls_n, li_n, lr_n)
    pr_real = pred_logRe_from_logUps(ls_n, li_n, pred_LawA(p_real, ls_n, li_n))
    rmse_real = rmse(lr_n, pr_real)
    p_fp_real = fit_fp(ls_n, li_n, lr_n)
    rmse_fp_real = rmse(lr_n, pred_logRe_from_logUps(ls_n, li_n, pred_fp(p_fp_real, ls_n, li_n)))
    drmse_real_vs_fp = rmse_fp_real - rmse_real
    m_real = metrics_on_logRe(lr_n, pr_real, 2)
    m_fp_real = metrics_on_logRe(lr_n, pred_logRe_from_logUps(ls_n, li_n, pred_fp(p_fp_real, ls_n, li_n)), 3)
    dbic_real_vs_fp = m_real["BIC"] - m_fp_real["BIC"]

    out = {}

    # ------------------------------------------------------------------
    # Control 1: 500x Stratified Bootstrap for Parameters + Free Exponents
    # ------------------------------------------------------------------
    print("Running Control 1: 500x Stratified Bootstrap (Norris+14, DF16, Z06, + free exponents)...")
    n_boot = 500
    boot_p = np.zeros((n_boot, 2))
    boot_exp = np.zeros((n_boot, 4))
    classes = dn["Type"].values
    uniq_cls = np.unique(classes)
    cls_idx = {c: np.where(classes == c)[0] for c in uniq_cls}

    for b in range(n_boot):
        idx = np.concatenate([rng.choice(cls_idx[c], size=len(cls_idx[c]), replace=True) for c in uniq_cls])
        boot_p[b] = fit_LawA(ls_n[idx], li_n[idx], lr_n[idx])
        boot_exp[b] = fit_LawA_free_exp(ls_n[idx], li_n[idx], lr_n[idx])

    Ups0_b = 10.0 ** boot_p[:, 0]
    I0_b = 10.0 ** boot_p[:, 1]
    Sig0_b = Ups0_b * I0_b
    C_b = (K0_VIRIAL * np.sqrt(100.0)) / (2.0 * np.pi * G_PC_KMS2_MSUN * Ups0_b)
    g0_b = 2.0 * np.pi * 6.6743e-11 * (Sig0_b * 2.08843e-3)  # 2*pi*G*Sigma_0 in m/s^2

    # Independent DF16 & Z06 fits
    p_df16 = fit_LawA(ddf["log_sig"].values, ddf["log_Ie"].values, ddf["log_Re"].values)
    p_z06 = fit_LawA(dz["log_sig"].values, dz["log_Ie"].values, dz["log_Re"].values)

    out["bootstrap_params"] = {
        "Ups0_mean": float(10.0 ** p_real[0]),
        "Ups0_sd": float(np.std(Ups0_b)),
        "Ups0_ci95": [float(np.percentile(Ups0_b, 2.5)), float(np.percentile(Ups0_b, 97.5))],
        "I0_mean": float(10.0 ** p_real[1]),
        "I0_sd": float(np.std(I0_b)),
        "I0_ci95": [float(np.percentile(I0_b, 2.5)), float(np.percentile(I0_b, 97.5))],
        "Sigma0_mean_Msun_pc2": float((10.0 ** p_real[0]) * (10.0 ** p_real[1])),
        "Sigma0_sd": float(np.std(Sig0_b)),
        "Sigma0_ci95": [float(np.percentile(Sig0_b, 2.5)), float(np.percentile(Sig0_b, 97.5))],
        "g0_2piGSig0_1e10_ms2": float(2.0 * np.pi * 6.6743e-11 * ((10.0**p_real[0])*(10.0**p_real[1]) * 2.08843e-3) / 1e-10),
        "g0_ci95_1e10_ms2": [float(np.percentile(g0_b / 1e-10, 2.5)), float(np.percentile(g0_b / 1e-10, 97.5))],
        "C_mean": float((K0_VIRIAL * np.sqrt(100.0)) / (2.0 * np.pi * G_PC_KMS2_MSUN * (10.0 ** p_real[0]))),
        "C_ci95": [float(np.percentile(C_b, 2.5)), float(np.percentile(C_b, 97.5))],
        "free_alpha_sig_est": float(fit_LawA_free_exp(ls_n, li_n, lr_n)[2]),
        "free_alpha_sig_ci95": [float(np.percentile(boot_exp[:, 2], 2.5)), float(np.percentile(boot_exp[:, 2], 97.5))],
        "free_beta_I_est": float(fit_LawA_free_exp(ls_n, li_n, lr_n)[3]),
        "free_beta_I_ci95": [float(np.percentile(boot_exp[:, 3], 2.5)), float(np.percentile(boot_exp[:, 3], 97.5))],
        "independent_fit_DF16": {"Ups0": float(10**p_df16[0]), "I0": float(10**p_df16[1]), "Sigma0": float(10**(p_df16[0]+p_df16[1]))},
        "independent_fit_Z06":  {"Ups0": float(10**p_z06[0]),  "I0": float(10**p_z06[1]),  "Sigma0": float(10**(p_z06[0]+p_z06[1]))},
    }
    print(f"  Ups0 = {out['bootstrap_params']['Ups0_mean']:.3f} +/- {out['bootstrap_params']['Ups0_sd']:.3f} (95% CI {np.round(out['bootstrap_params']['Ups0_ci95'],3)})")
    print(f"  I0   = {out['bootstrap_params']['I0_mean']:.2f} +/- {out['bootstrap_params']['I0_sd']:.2f} (95% CI {np.round(out['bootstrap_params']['I0_ci95'],2)})")
    print(f"  Sig0 = {out['bootstrap_params']['Sigma0_mean_Msun_pc2']:.1f} +/- {out['bootstrap_params']['Sigma0_sd']:.1f} Msun/pc^2 -> 2piG*Sig0 = {out['bootstrap_params']['g0_2piGSig0_1e10_ms2']:.3f} x 10^-10 m/s^2")
    print(f"  Free exponents: alpha_sig = {out['bootstrap_params']['free_alpha_sig_est']:.4f} (95% CI {np.round(out['bootstrap_params']['free_alpha_sig_ci95'],3)}), "
          f"beta_I = {out['bootstrap_params']['free_beta_I_est']:.4f} (95% CI {np.round(out['bootstrap_params']['free_beta_I_ci95'],3)})")

    # ------------------------------------------------------------------
    # Control 2: 300x Target Permutation Test (shuffle log_Re)
    # ------------------------------------------------------------------
    print("Running Control 2: 300x Target Permutation Control (shuffling log_Re)...")
    n_perm = 300
    perm_rmses = np.zeros(n_perm)
    perm_r2s = np.zeros(n_perm)
    ss_tot = float(np.sum((lr_n - np.mean(lr_n)) ** 2))
    for i in range(n_perm):
        lr_shuf = rng.permutation(lr_n)
        pp = fit_LawA(ls_n, li_n, lr_shuf)
        pr = pred_logRe_from_logUps(ls_n, li_n, pred_LawA(pp, ls_n, li_n))
        perm_rmses[i] = rmse(lr_shuf, pr)
        perm_r2s[i] = 1.0 - float(np.sum((lr_shuf - pr) ** 2)) / ss_tot
    p_perm = float((1 + np.sum(perm_rmses <= rmse_real)) / (n_perm + 1))
    out["target_permutation"] = {
        "n_trials": n_perm,
        "real_RMSE": rmse_real,
        "real_R2": float(m_real["R2"]),
        "perm_RMSE_mean": float(np.mean(perm_rmses)),
        "perm_RMSE_min": float(np.min(perm_rmses)),
        "perm_R2_mean": float(np.mean(perm_r2s)),
        "p_value": p_perm,
    }
    print(f"  Real RMSE={rmse_real:.4f} (R2={m_real['R2']:.4f}) vs Permuted mean={np.mean(perm_rmses):.4f} (min={np.min(perm_rmses):.4f}), p={p_perm:.4f}")

    # ------------------------------------------------------------------
    # Control 3: 300x Raw Flux / Luminosity Shuffling (recomputing Ie!)
    # ------------------------------------------------------------------
    print("Running Control 3: 300x Raw Luminosity & Sigma Shuffling (recomputing Ie from scratch)...")
    log_L_n = dn["log_L"].values
    flux_rmses_lawA = np.zeros(n_perm)
    flux_rmses_fp = np.zeros(n_perm)
    flux_drmse = np.zeros(n_perm)
    for i in range(n_perm):
        # Shuffle raw luminosity L_V AND sigma independently -> recompute Ie = L_shuf / (2*pi*Re^2)
        l_shuf = rng.permutation(log_L_n)
        s_shuf = rng.permutation(ls_n)
        li_shuf = l_shuf - np.log10(2.0 * np.pi) - 2.0 * lr_n
        pA_s = fit_LawA(s_shuf, li_shuf, lr_n)
        pF_s = fit_fp(s_shuf, li_shuf, lr_n)
        rA = rmse(lr_n, pred_logRe_from_logUps(s_shuf, li_shuf, pred_LawA(pA_s, s_shuf, li_shuf)))
        rF = rmse(lr_n, pred_logRe_from_logUps(s_shuf, li_shuf, pred_fp(pF_s, s_shuf, li_shuf)))
        flux_rmses_lawA[i] = rA
        flux_rmses_fp[i] = rF
        flux_drmse[i] = rF - rA
    # Also test shuffling ONLY L_V (keeping sigma paired with Re, destroying true Ie!)
    flux_onlyL_lawA = np.zeros(n_perm)
    flux_onlyL_drmse = np.zeros(n_perm)
    for i in range(n_perm):
        l_shuf = rng.permutation(log_L_n)
        li_shuf = l_shuf - np.log10(2.0 * np.pi) - 2.0 * lr_n
        pA_s = fit_LawA(ls_n, li_shuf, lr_n)
        pF_s = fit_fp(ls_n, li_shuf, lr_n)
        rA = rmse(lr_n, pred_logRe_from_logUps(ls_n, li_shuf, pred_LawA(pA_s, ls_n, li_shuf)))
        rF = rmse(lr_n, pred_logRe_from_logUps(ls_n, li_shuf, pred_fp(pF_s, ls_n, li_shuf)))
        flux_onlyL_lawA[i] = rA
        flux_onlyL_drmse[i] = rF - rA

    p_flux_both = float((1 + np.sum(flux_rmses_lawA <= rmse_real)) / (n_perm + 1))
    p_flux_onlyL = float((1 + np.sum(flux_onlyL_lawA <= rmse_real)) / (n_perm + 1))
    out["flux_shuffling"] = {
        "n_trials": n_perm,
        "real_RMSE": rmse_real,
        "real_dRMSE_vs_FP": drmse_real_vs_fp,
        "shuf_L_and_sig_RMSE_mean": float(np.mean(flux_rmses_lawA)),
        "shuf_L_and_sig_RMSE_min": float(np.min(flux_rmses_lawA)),
        "shuf_L_and_sig_dRMSE_vs_FP_mean": float(np.mean(flux_drmse)),
        "p_value_L_and_sig": p_flux_both,
        "shuf_L_only_RMSE_mean": float(np.mean(flux_onlyL_lawA)),
        "shuf_L_only_RMSE_min": float(np.min(flux_onlyL_lawA)),
        "shuf_L_only_dRMSE_vs_FP_mean": float(np.mean(flux_onlyL_drmse)),
        "p_value_L_only": p_flux_onlyL,
    }
    print(f"  Shuffle L & sig: mean RMSE={np.mean(flux_rmses_lawA):.4f} (dRMSE vs FP={np.mean(flux_drmse):+.4f}), p={p_flux_both:.4f}")
    print(f"  Shuffle L only : mean RMSE={np.mean(flux_onlyL_lawA):.4f} (dRMSE vs FP={np.mean(flux_onlyL_drmse):+.4f}), p={p_flux_onlyL:.4f}")

    # ------------------------------------------------------------------
    # Control 4: +/- 30% Distance Perturbation Control (in DF16!)
    # ------------------------------------------------------------------
    print("Running Control 4: +30% Uniform & +/-30% Random Distance Perturbation (DF16)...")
    # Reconstruct raw angular theta_e and apparent flux from DF16 (Re = D*theta, L = 4*pi*D^2*F)
    D0 = ddf["Dist_Mpc"].values
    Re0 = ddf["Re_pc"].values
    L0 = 10.0 ** ddf["log_L"].values
    ls_d = ddf["log_sig"].values
    li_d0 = ddf["log_Ie"].values
    lr_d0 = ddf["log_Re"].values
    p_d0 = fit_LawA(ls_d, li_d0, lr_d0)

    # 4a: Uniform +30% distance shift
    f_unif = 1.30
    Re_u = Re0 * f_unif
    L_u = L0 * (f_unif ** 2)
    li_u = np.log10(L_u / (2.0 * np.pi * Re_u ** 2))
    lr_u = np.log10(Re_u)
    max_d_logIe_unif = float(np.max(np.abs(li_u - li_d0)))
    p_du = fit_LawA(ls_d, li_u, lr_u)

    # 4b: 100x per-object random +/-30% log-normal distance noise (sigma_D = 0.30 -> 0.114 dex!)
    n_dp = 100
    dp_params = np.zeros((n_dp, 2))
    dp_rmses = np.zeros(n_dp)
    max_d_logIe_rand = 0.0
    for i in range(n_dp):
        fac = np.exp(rng.normal(0.0, 0.30, size=len(D0)))
        Re_r = Re0 * fac
        L_r = L0 * (fac ** 2)
        li_r = np.log10(L_r / (2.0 * np.pi * Re_r ** 2))
        lr_r = np.log10(Re_r)
        max_d_logIe_rand = max(max_d_logIe_rand, float(np.max(np.abs(li_r - li_d0))))
        pr_i = fit_LawA(ls_d, li_r, lr_r)
        dp_params[i] = pr_i
        dp_rmses[i] = rmse(lr_r, pred_logRe_from_logUps(ls_d, li_r, pred_LawA(pr_i, ls_d, li_r)))

    out["distance_perturbation"] = {
        "baseline_DF16_logUps0": float(p_d0[0]),
        "baseline_DF16_logI0": float(p_d0[1]),
        "uniform_plus30pct_max_abs_delta_logIe": max_d_logIe_unif,
        "uniform_plus30pct_delta_logI0": float(p_du[1] - p_d0[1]),
        "uniform_plus30pct_delta_logUps0": float(p_du[0] - p_d0[0]),
        "expected_delta_logUps0": float(-np.log10(1.30)),
        "random_30pct_max_abs_delta_logIe": max_d_logIe_rand,
        "random_30pct_logI0_mean": float(np.mean(dp_params[:, 1])),
        "random_30pct_logI0_sd": float(np.std(dp_params[:, 1])),
        "random_30pct_logUps0_mean": float(np.mean(dp_params[:, 0])),
        "random_30pct_logUps0_sd": float(np.std(dp_params[:, 0])),
    }
    print(f"  +30% uniform D: max|dlogIe|={max_d_logIe_unif:.2e}, dlogI0={p_du[1]-p_d0[1]:+.2e}, dlogUps0={p_du[0]-p_d0[0]:+.5f} (exact theory={-np.log10(1.3):+.5f})")
    print(f"  +/-30% random D (100x): max|dlogIe|={max_d_logIe_rand:.2e}, logI0={np.mean(dp_params[:,1]):.4f}+/-{np.std(dp_params[:,1]):.4f} (orig {p_d0[1]:.4f})")

    # ------------------------------------------------------------------
    # Control 5: 200x Malmquist / Survey Selection-Cut Mock Control!
    # ------------------------------------------------------------------
    print("Running Control 5: 200x Malmquist & Selection-Cut Null Mock Control...")
    n_mock = 200
    # Mock A: Null universe obeys PURE LINEAR FP (3 params, NO I0 break!), with matched scatter
    # and exact observed (sigma, Ie) support + survey magnitude/sigma/SB selection cuts!
    mock_linfp_drmse = np.zeros(n_mock)
    mock_linfp_dbic = np.zeros(n_mock)
    # Mock B: Null universe obeys PURE NEWTONIAN VIRIAL PLANE (constant M/L, NO tilt, NO I0!) + survey cuts!
    mock_vir_drmse = np.zeros(n_mock)
    mock_vir_dbic = np.zeros(n_mock)

    p_vir_real = fit_vir(ls_n, li_n, lr_n)
    # Draw larger oversampled pool from KDE/Gaussian mixture of observed (log_sig, log_Ie) per class,
    # generate true log_Re from null linear FP or Virial + Gaussian scatter, then impose survey cuts:
    # M_V < -1.5 (luminosity limit), log_sig > -0.4, Re > 0.7 pc, and class-specific detection cuts
    # (GCs: M_V < -4.8; dSphs: mu_V < 30 mag/arcsec^2; Es: M_V < -17.5 & sigma > 50 km/s)
    for m in range(n_mock):
        # Generate 3x oversampled pool preserving class covariate distributions
        ls_pool, li_pool, cls_pool = [], [], []
        for c in uniq_cls:
            idx_c = cls_idx[c]
            n_draw = len(idx_c) * 4
            pick = rng.choice(idx_c, size=n_draw, replace=True)
            # Slight jitter around observed covariates
            ls_pool.append(ls_n[pick] + rng.normal(0.0, 0.05, size=n_draw))
            li_pool.append(li_n[pick] + rng.normal(0.0, 0.10, size=n_draw))
            cls_pool.append(np.full(n_draw, c))
        ls_p = np.concatenate(ls_pool)
        li_p = np.concatenate(li_pool)
        cl_p = np.concatenate(cls_pool)

        # --- Mock A: True Linear FP + 0.22 dex intrinsic scatter ---
        lr_true_A = pred_logRe_from_logUps(ls_p, li_p, pred_fp(p_fp_real, ls_p, li_p)) + rng.normal(0.0, 0.22, size=len(ls_p))
        logL_A = li_p + np.log10(2.0 * np.pi) + 2.0 * lr_true_A
        MV_A = 4.83 - 2.5 * logL_A
        # Apply realistic survey selection cuts (luminosity, size, sigma, SB cuts)
        keep_A = (lr_true_A > np.log10(0.7)) & (ls_p > np.log10(0.4)) & (MV_A < -1.5) & (
            ((cl_p == 1) & (MV_A < -17.5) & (ls_p > np.log10(50.0))) |
            ((cl_p == 2) & (MV_A < -15.0) & (ls_p > np.log10(15.0))) |
            ((cl_p == 3) & (li_p > -1.8) & (MV_A < -1.5)) |
            ((cl_p >= 5) & (MV_A < -4.8))
        )
        # Subsample back to N=700
        kidx = np.where(keep_A)[0]
        if len(kidx) > len(lr_n):
            kidx = rng.choice(kidx, size=len(lr_n), replace=False)
        ls_m, li_m, lr_m = ls_p[kidx], li_p[kidx], lr_true_A[kidx]
        pA_m = fit_LawA(ls_m, li_m, lr_m)
        pF_m = fit_fp(ls_m, li_m, lr_m)
        mA = metrics_on_logRe(lr_m, pred_logRe_from_logUps(ls_m, li_m, pred_LawA(pA_m, ls_m, li_m)), 2)
        mF = metrics_on_logRe(lr_m, pred_logRe_from_logUps(ls_m, li_m, pred_fp(pF_m, ls_m, li_m)), 3)
        mock_linfp_drmse[m] = mF["RMSE"] - mA["RMSE"]
        mock_linfp_dbic[m] = mA["BIC"] - mF["BIC"]

        # --- Mock B: True Newtonian Virial Plane + 0.22 dex scatter ---
        lr_true_B = pred_logRe_from_logUps(ls_p, li_p, pred_vir(p_vir_real, ls_p, li_p)) + rng.normal(0.0, 0.22, size=len(ls_p))
        logL_B = li_p + np.log10(2.0 * np.pi) + 2.0 * lr_true_B
        MV_B = 4.83 - 2.5 * logL_B
        keep_B = (lr_true_B > np.log10(0.7)) & (ls_p > np.log10(0.4)) & (MV_B < -1.5)
        kidxB = np.where(keep_B)[0]
        if len(kidxB) > len(lr_n):
            kidxB = rng.choice(kidxB, size=len(lr_n), replace=False)
        ls_mB, li_mB, lr_mB = ls_p[kidxB], li_p[kidxB], lr_true_B[kidxB]
        pA_mB = fit_LawA(ls_mB, li_mB, lr_mB)
        pF_mB = fit_fp(ls_mB, li_mB, lr_mB)
        mAB = metrics_on_logRe(lr_mB, pred_logRe_from_logUps(ls_mB, li_mB, pred_LawA(pA_mB, ls_mB, li_mB)), 2)
        mFB = metrics_on_logRe(lr_mB, pred_logRe_from_logUps(ls_mB, li_mB, pred_fp(pF_mB, ls_mB, li_mB)), 3)
        mock_vir_drmse[m] = mFB["RMSE"] - mAB["RMSE"]
        mock_vir_dbic[m] = mAB["BIC"] - mFB["BIC"]

    p_mock_linfp = float((1 + np.sum(mock_linfp_drmse >= drmse_real_vs_fp)) / (n_mock + 1))
    p_mock_vir = float((1 + np.sum(mock_vir_drmse >= drmse_real_vs_fp)) / (n_mock + 1))
    out["malmquist_mock"] = {
        "n_mocks": n_mock,
        "real_dRMSE_FP_minus_LawA": drmse_real_vs_fp,
        "real_dBIC_LawA_minus_FP": dbic_real_vs_fp,
        "mock_LinearFP_dRMSE_mean": float(np.mean(mock_linfp_drmse)),
        "mock_LinearFP_dRMSE_max": float(np.max(mock_linfp_drmse)),
        "mock_LinearFP_dBIC_mean": float(np.mean(mock_linfp_dbic)),
        "p_value_vs_LinearFP_mock": p_mock_linfp,
        "mock_Virial_dRMSE_mean": float(np.mean(mock_vir_drmse)),
        "mock_Virial_dRMSE_max": float(np.max(mock_vir_drmse)),
        "mock_Virial_dBIC_mean": float(np.mean(mock_vir_dbic)),
        "p_value_vs_Virial_mock": p_mock_vir,
    }
    print(f"  Real dRMSE(FP - LawA) = {drmse_real_vs_fp:+.4f} dex (dBIC = {dbic_real_vs_fp:+.1f})")
    print(f"  Linear-FP Malmquist Mock: mean dRMSE = {np.mean(mock_linfp_drmse):+.4f} (max={np.max(mock_linfp_drmse):+.4f}), mean dBIC={np.mean(mock_linfp_dbic):+.1f}, p={p_mock_linfp:.4f}")
    print(f"  Virial Malmquist Mock   : mean dRMSE = {np.mean(mock_vir_drmse):+.4f} (max={np.max(mock_vir_drmse):+.4f}), mean dBIC={np.mean(mock_vir_dbic):+.1f}, p={p_mock_vir:.4f}")

    # ------------------------------------------------------------------
    # Control 6: Paired Bootstrap Significance (LawA vs Zaritsky08, RAR, FP, Virial)
    # ------------------------------------------------------------------
    print("Running Control 6: Paired Bootstrap 95% CIs & p-values vs All Published Baselines...")
    # Compute paired squared-error diffs on: (a) Norris+14 5F-CV, (b) Norris+14 LOCO, (c) DF16-Unseen, (d) Virgo, (e) Z06-All
    from sklearn.model_selection import StratifiedGroupKFold
    from run_pillar1_baselines import build_sky_groups
    groups = build_sky_groups(dn, 15.0)
    strat = dn["Type"].replace({7: 5, 6: 5}).values
    sgkf = StratifiedGroupKFold(n_splits=5)
    loco_map = {
        "Giant_E_S0": dn["Type"] == 1,
        "dE":         dn["Type"] == 2,
        "dSph_UFD":   dn["Type"] == 3,
        "GC_UCD_CSS": dn["Type"].isin([5, 6, 7]),
    }

    all_m = {
        "LawA_2p":       (fit_LawA, pred_LawA, 2),
        "B0_Virial":     BASELINES["B0_Virial"],
        "B1_LinearFP":   BASELINES["B1_LinearFP"],
        "B2_Zaritsky08": BASELINES["B2_Zaritsky08"],
        "B3_RAR_MOND":   BASELINES["B3_RAR_MOND"],
        "B4_ConstSigDM": BASELINES["B4_ConstSigmaDM"],
        "B5_CosmoVir":   BASELINES["B5_CosmoVirial"],
    }

    preds = {k: {} for k in all_m}
    ddf_u = ddf[~ddf["in_norris14"]].reset_index(drop=True)
    ddf_v = ddf[ddf["is_Virgo"]].reset_index(drop=True)
    ddf_c = ddf[ddf["is_Coma"]].reset_index(drop=True)
    dz_cl = dz[dz["is_Cluster"]].reset_index(drop=True)

    for mname, (ffn, pfn, k) in all_m.items():
        pf = ffn(ls_n, li_n, lr_n)
        # 5F CV
        o5 = np.zeros_like(lr_n)
        for tr, va in sgkf.split(ls_n, strat, groups):
            p_f = ffn(ls_n[tr], li_n[tr], lr_n[tr])
            o5[va] = pred_logRe_from_logUps(ls_n[va], li_n[va], pfn(p_f, ls_n[va], li_n[va]))
        # LOCO
        ol = np.zeros_like(lr_n)
        for cname, mask in loco_map.items():
            va = mask.values
            tr = ~va
            p_l = ffn(ls_n[tr], li_n[tr], lr_n[tr])
            ol[va] = pred_logRe_from_logUps(ls_n[va], li_n[va], pfn(p_l, ls_n[va], li_n[va]))
        preds[mname]["cv5"] = lr_n - o5
        preds[mname]["loco"] = lr_n - ol
        preds[mname]["df16_u"] = ddf_u["log_Re"].values - pred_logRe_from_logUps(ddf_u["log_sig"].values, ddf_u["log_Ie"].values, pfn(pf, ddf_u["log_sig"].values, ddf_u["log_Ie"].values))
        preds[mname]["virgo"] = ddf_v["log_Re"].values - pred_logRe_from_logUps(ddf_v["log_sig"].values, ddf_v["log_Ie"].values, pfn(pf, ddf_v["log_sig"].values, ddf_v["log_Ie"].values))
        preds[mname]["coma"] = ddf_c["log_Re"].values - pred_logRe_from_logUps(ddf_c["log_sig"].values, ddf_c["log_Ie"].values, pfn(pf, ddf_c["log_sig"].values, ddf_c["log_Ie"].values))
        preds[mname]["z06_all"] = dz["log_Re"].values - pred_logRe_from_logUps(dz["log_sig"].values, dz["log_Ie"].values, pfn(pf, dz["log_sig"].values, dz["log_Ie"].values))
        preds[mname]["z06_cl"] = dz_cl["log_Re"].values - pred_logRe_from_logUps(dz_cl["log_sig"].values, dz_cl["log_Ie"].values, pfn(pf, dz_cl["log_sig"].values, dz_cl["log_Ie"].values))

    paired = {}
    for bname in ["B0_Virial", "B1_LinearFP", "B2_Zaritsky08", "B3_RAR_MOND", "B4_ConstSigDM", "B5_CosmoVir"]:
        paired[bname] = {}
        for split in ["cv5", "loco", "df16_u", "virgo", "coma", "z06_all", "z06_cl"]:
            eA = preds["LawA_2p"][split] ** 2
            eB = preds[bname][split] ** 2
            n_s = len(eA)
            diffs = np.zeros(2000)
            for b in range(2000):
                ix = rng.integers(0, n_s, size=n_s)
                diffs[b] = np.sqrt(np.mean(eB[ix])) - np.sqrt(np.mean(eA[ix]))  # positive = LawA better!
            obs_diff = float(np.sqrt(np.mean(eB)) - np.sqrt(np.mean(eA)))
            pval = float((1 + np.sum(diffs <= 0.0)) / 2001)
            paired[bname][split] = {
                "dRMSE_base_minus_LawA": obs_diff,
                "ci95": [float(np.percentile(diffs, 2.5)), float(np.percentile(diffs, 97.5))],
                "p_one_sided": pval,
            }
        print(f"  LawA vs {bname:13s}: 5F-CV d={paired[bname]['cv5']['dRMSE_base_minus_LawA']:+.4f} (p={paired[bname]['cv5']['p_one_sided']:.4f}) | "
              f"LOCO d={paired[bname]['loco']['dRMSE_base_minus_LawA']:+.4f} (p={paired[bname]['loco']['p_one_sided']:.4f}) | "
              f"DF16U d={paired[bname]['df16_u']['dRMSE_base_minus_LawA']:+.4f} (p={paired[bname]['df16_u']['p_one_sided']:.4f}) | "
              f"Virgo d={paired[bname]['virgo']['dRMSE_base_minus_LawA']:+.4f} (p={paired[bname]['virgo']['p_one_sided']:.4f}) | "
              f"Z06 d={paired[bname]['z06_all']['dRMSE_base_minus_LawA']:+.4f} (p={paired[bname]['z06_all']['p_one_sided']:.4f})")

    out["paired_bootstrap_vs_baselines"] = paired

    with open(os.path.join(DATA_DIR, "controls_results.json"), "w") as f:
        json.dump(out, f, indent=2)
    print("Saved controls_results.json!")


if __name__ == "__main__":
    run_all_controls()
