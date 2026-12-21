#!/usr/bin/env python3
"""
12_followup_c5eiv_and_biascor.py

Follow-Up A + B1:
1. Exact closed-form noise-aware C5-EIV (analytic EMG Bayes-optimal dust estimator
   with per-SN sigma_c and Cov(mB, c) Eddington/Jensen correction — zero MCMC).
2. Benchmark B0 (Tripp), B1 (+Mass Step), B4 (BS21 split-beta), C5 (fixed s=0.06),
   and C5-EIV across ZTF DR2 VL, DES-Dovekie Pure Ia, and Pantheon+ Non-DES:
   - Per-survey dBIC, sig_int, and physical parameter consistency across low-z vs high-z
   - High-z DES sigma_c-bin & z-bin drift audit (Hurdle #2 test)
   - 3x3 zero-shot cross-survey transfer & OOD red-SN extrapolation (0.3 < c <= 0.8)
3. Direct real-data audit against official collaboration BBC5D bias corrections:
   - DES-Dovekie `biasCor_mu` & `MU` (DES-SN5YR/Dovekie)
   - Pantheon+ `biasCor_m_b` & `m_b_corr` (Brout+22 / Popovic+23)
"""
import json
import os
import sys
import numpy as np
import pandas as pd
from scipy import optimize, special

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../code/pysr-snia-two-component-dust-law")))
import reproduce_snia_dust_law as rep

OUT_DIR = "./followup_results"
os.makedirs(OUT_DIR, exist_ok=True)


def mills_ratio(u):
    """Numerically exact phi(u)/Phi(u) for all u in R (stable down to u=-100)."""
    u = np.asarray(u, dtype=float)
    out = np.empty_like(u)
    hi = u > -10.0
    if np.any(hi):
        uh = u[hi]
        log_phi = -0.5 * np.log(2.0 * np.pi) - 0.5 * uh * uh
        log_Phi = special.log_ndtr(uh)
        out[hi] = np.exp(log_phi - log_Phi)
    if np.any(~hi):
        ul = u[~hi]
        inv2 = 1.0 / (ul * ul)
        denom = 1.0 - inv2 + 3.0 * inv2**2 - 15.0 * inv2**3 + 105.0 * inv2**4
        out[~hi] = -ul / denom
    return out


def fit_emg_color_prior(c_obs, sig_c):
    """
    1D EMG MLE on color c and cERR ALONE (completely blind to mB and Hubble residuals!).
    Model: c_obs = c_int + E_dust + eps_c,
      c_int ~ N(c0, sig_int_c^2), E_dust ~ Exp(tau), eps_c ~ N(0, sig_c^2).
    """
    c_obs = np.asarray(c_obs, dtype=float)
    sig_c = np.asarray(sig_c, dtype=float)

    def nll(p):
        c0, log_s0, log_tau = p
        s0 = np.exp(log_s0)
        tau = np.exp(log_tau)
        s_tot = np.sqrt(s0 * s0 + sig_c * sig_c)
        mu_E = c_obs - c0 - (s_tot * s_tot) / tau
        u = mu_E / s_tot
        ll = -np.log(tau) + 0.5 * (s_tot / tau) ** 2 - (c_obs - c0) / tau + special.log_ndtr(u)
        if not np.all(np.isfinite(ll)):
            return 1e12
        return -float(np.sum(ll))

    res = optimize.minimize(
        nll,
        [-0.06, np.log(0.045), np.log(0.11)],
        method="Nelder-Mead",
        options={"maxiter": 5000},
    )
    c0, log_s0, log_tau = res.x
    return {"c0": float(c0), "sig_int_c": float(np.exp(log_s0)), "tau": float(np.exp(log_tau))}


def emg_posterior_E(c_obs, sig_c, c0, sig_int_c, tau):
    """Exact closed-form posterior mean E[E_dust | c_obs, sig_c]."""
    s_tot2 = sig_int_c * sig_int_c + sig_c * sig_c
    s_tot = np.sqrt(s_tot2)
    mu_E = c_obs - c0 - s_tot2 / tau
    u = mu_E / s_tot
    lam = mills_ratio(u)
    E_hat = np.maximum(mu_E + s_tot * lam, 0.0)
    return E_hat, s_tot2


def f_C5_EIV(th, df, prior, include_cov=True):
    """
    Predicted y_raw = mB - mu_fid:
      E[mB_obs - mu | c_obs, x1, m, sig_c, COV_mB_c]
        = M0 - alpha*x1 + beta_int*c_obs + (dR0 - dRm*tanh(m))*E_hat(c_obs, sig_c)
          - [(beta_int*sig_c^2 - COV_mB_c) / (sig_int_c^2 + sig_c^2)] * (c_obs - c0 - E_hat)
    Notice:
      - When sig_c -> 0, Eddington term -> 0 and E_hat -> smooth rectifier of c_obs (recovers C5!).
      - When sig_c is large (high-z DES / LSST), Eddington + Cov(mB,c) term automatically
        attenuates noisy blue-wing color slope and shifts the dust knee by sqrt(s0^2 + sig_c^2).
      - Zero MCMC, zero extra Hubble parameters (still 5p: M0, alpha, beta_int, dR0, dRm).
    """
    M0, alpha, beta_int, dR0, dRm = th
    x1 = df["x1"].values
    c = df["c"].values
    m = df["m"].values
    sig_c = df["cERR"].values
    cov_mc = df["COV_mB_c"].values if include_cov else np.zeros_like(c)

    c0, s0, tau = prior["c0"], prior["sig_int_c"], prior["tau"]
    E_hat, s_tot2 = emg_posterior_E(c, sig_c, c0, s0, tau)
    dR = dR0 - dRm * np.tanh(m)
    edd_term = ((beta_int * sig_c * sig_c - cov_mc) / s_tot2) * (c - c0 - E_hat)
    return M0 - alpha * x1 + beta_int * c + dR * E_hat - edd_term


def fit_c5_eiv(df, prior, include_cov=True):
    """Fixed-measurement-variance Gaussian profile MLE matching reproduce_snia_dust_law.fit_mle."""
    y = df["y_raw"].values
    vm = rep.get_vm(df)
    w0 = 1.0 / (vm + 0.12**2)
    p0 = np.array([-19.15, 0.145, 2.0, 1.5, 0.8])
    r0 = optimize.minimize(lambda th: np.sum(w0 * (y - f_C5_EIV(th, df, prior, include_cov)) ** 2), p0, method="BFGS")

    def nll(p):
        r = y - f_C5_EIV(p[:-1], df, prior, include_cov)
        var = vm + np.exp(p[-1]) ** 2
        return 0.5 * float(np.sum(r**2 / var + np.log(2.0 * np.pi * var)))

    res = optimize.minimize(nll, np.append(r0.x, np.log(0.10)), method="BFGS")
    res2 = optimize.minimize(nll, res.x, method="Nelder-Mead", options={"maxiter": 4000})
    best = res2 if res2.fun < res.fun else res
    th = best.x[:-1]
    sig = float(np.exp(best.x[-1]))
    r = y - f_C5_EIV(th, df, prior, include_cov)
    bic = float(2.0 * best.fun + (len(p0) + 1) * np.log(len(y)))
    wrms = float(np.sqrt(np.sum(w0 * r**2) / np.sum(w0)))
    return {"theta": th, "sig_int": sig, "nll": float(best.fun), "bic": bic, "wrms": wrms, "r": r}


def eval_zs_eiv(df, th, prior, include_cov=True):
    y = df["y_raw"].values
    vm = rep.get_vm(df)
    pred0 = f_C5_EIV(th, df, prior, include_cov)
    w0 = 1.0 / (vm + 0.12**2)
    res = optimize.minimize(
        lambda p: 0.5 * float(np.sum((y - pred0 - p[0]) ** 2 / (vm + np.exp(p[1]) ** 2) + np.log(2.0 * np.pi * (vm + np.exp(p[1]) ** 2)))),
        [0.0, np.log(0.10)],
        method="BFGS",
    )
    r = y - pred0 - res.x[0]
    return {"nll": float(res.fun), "sig_int": float(np.exp(res.x[1])), "wrms": float(np.sqrt(np.sum(w0 * r**2) / np.sum(w0)))}


def eval_red_eiv(df_c03, df_red, th, prior, include_cov=True):
    w03 = 1.0 / (rep.get_vm(df_c03) + 0.12**2)
    r03 = df_c03["y_raw"].values - f_C5_EIV(th, df_c03, prior, include_cov)
    dm = float(np.sum(w03 * r03) / np.sum(w03))
    rred = df_red["y_raw"].values - f_C5_EIV(th, df_red, prior, include_cov) - dm
    return {
        "bias": float(np.median(rred)),
        "nmad": float(1.4826 * np.median(np.abs(rred - np.median(rred)))),
        "rms": float(np.sqrt(np.mean(rred**2))),
    }


def main():
    print("=" * 78)
    print("FOLLOW-UP A + B1: CLOSED-FORM C5-EIV & OFFICIAL BIASCOR AUDIT")
    print("=" * 78)

    paths = {
        "ztf_snia.csv": "./snia_law_data/ztf/snia_data.csv",
        "ztf_salt3.csv": "./snia_law_data/ztf/snia_data_salt3.csv",
        "ztf_globalhost.csv": "./snia_law_data/ztf/globalhost_data.csv",
        "DES-Dovekie_Metadata.csv": "./snia_law_data/des/DES-Dovekie_Metadata.csv",
        "Pantheon+SH0ES.dat": "./snia_law_data/pantheon/Pantheon+SH0ES.dat",
    }
    ds = rep.load_datasets(paths)
    ztf_vl = ds["ztf_vl"]
    ztf_c03 = ds["ztf_c03"]
    ztf_red = ds["ztf_red"]
    des_pure = ds["des_pure"]
    pp_nondes = ds["pp_nondes"]

    print(f"Loaded exact Track-1 samples: ZTF VL N={len(ztf_vl)}, DES Pure N={len(des_pure)}, PP Non-DES N={len(pp_nondes)}")
    for name, df in [("ZTF VL", ztf_vl), ("DES Pure", des_pure), ("PP Non-DES", pp_nondes)]:
        rho = df["COV_mB_c"] / (df["mBERR"] * df["cERR"] + 1e-12)
        print(f"  {name:10s}: med cERR={df['cERR'].median():.4f} (p95={df['cERR'].quantile(0.95):.4f}), med rho(mB,c)={rho.median():.3f}")

    # 1. Fit 1D EMG color prior strictly on unbiased volume-limited ZTF DR2 color alone!
    prior_ztf = fit_emg_color_prior(ztf_vl["c"].values, ztf_vl["cERR"].values)
    prior_bs21 = {"c0": -0.084, "sig_int_c": 0.042, "tau": 0.10}
    print(f"\n1D EMG Color Prior (ZTF VL c-only, blind to mB): {prior_ztf}")
    print(f"BS21 literature canonical prior:                 {prior_bs21}")

    results = {"prior_ztf": prior_ztf, "prior_bs21": prior_bs21, "per_survey": {}}

    print("\n--- 1. PER-SURVEY BENCHMARK: B0 vs B1 vs B4 vs C5 vs C5-EIV ---")
    fits = {}
    for name, df in [("ztf_vl", ztf_vl), ("des_pure", des_pure), ("pp_nondes", pp_nondes)]:
        f_b0 = rep.fit_mle(df, rep.f_B0, [-19.1, 0.14, 3.0])
        f_b1 = rep.fit_mle(df, rep.f_B1, [-19.1, 0.14, 3.0, -0.06])
        f_b4 = rep.fit_mle(df, rep.f_B4, [-19.1, 0.14, 3.2, 2.5, -0.04])
        f_c5 = rep.fit_mle(df, rep.f_C5, [-19.15, 0.14, 1.9, 1.4, 0.9])
        f_eiv = fit_c5_eiv(df, prior_ztf, include_cov=True)
        f_eiv_bs21 = fit_c5_eiv(df, prior_bs21, include_cov=True)
        f_eiv_nocov = fit_c5_eiv(df, prior_ztf, include_cov=False)

        fits[name] = {
            "B0": f_b0, "B1": f_b1, "B4": f_b4, "C5": f_c5,
            "C5_EIV": f_eiv, "C5_EIV_BS21": f_eiv_bs21, "C5_EIV_NOCOV": f_eiv_nocov
        }
        bic0 = f_b0["bic"]

        print(f"\n[{name}] N={len(df)}")
        for tag, f in [
            ("B0 (Tripp 3p)      ", f_b0),
            ("B1 (+MassStep 4p)  ", f_b1),
            ("B4 (BS21 split 5p) ", f_b4),
            ("C5 (s=0.06, 5p)    ", f_c5),
            ("C5-EIV (ZTF pr, 5p)", f_eiv),
            ("C5-EIV (BS21 pr)   ", f_eiv_bs21),
            ("C5-EIV (no cov_mc) ", f_eiv_nocov),
        ]:
            th_str = ", ".join([f"{x:+.3f}" for x in f["theta"][1:]])
            print(f"  {tag}: dBIC={f['bic']-bic0:+7.2f}  sig_int={f['sig_int']:.4f}  wrms={f['wrms']:.4f}  params=[{th_str}]")

        results["per_survey"][name] = {
            "N": int(len(df)),
            "B0_bic": float(bic0),
            "B0_sig_int": float(f_b0["sig_int"]),
            "B1_dBIC": float(f_b1["bic"] - bic0),
            "B4_dBIC": float(f_b4["bic"] - bic0),
            "C5_dBIC": float(f_c5["bic"] - bic0),
            "C5_sig_int": float(f_c5["sig_int"]),
            "C5_theta": [float(x) for x in f_c5["theta"]],
            "C5_EIV_dBIC": float(f_eiv["bic"] - bic0),
            "C5_EIV_sig_int": float(f_eiv["sig_int"]),
            "C5_EIV_theta": [float(x) for x in f_eiv["theta"]],
            "C5_EIV_BS21_dBIC": float(f_eiv_bs21["bic"] - bic0),
            "C5_EIV_BS21_theta": [float(x) for x in f_eiv_bs21["theta"]],
            "C5_EIV_NOCOV_dBIC": float(f_eiv_nocov["bic"] - bic0),
        }

    # 2. Physical parameter consistency across surveys!
    print("\n--- 2. PHYSICAL PARAMETER CONSISTENCY (Low-z ZTF vs High-z DES vs PP) ---")
    print("Model       | Survey    | alpha  | beta_int | dR0    | dRm    | R_B(lowM) | R_B(highM)")
    param_cons = {}
    for mkey in ["C5", "C5_EIV", "C5_EIV_BS21"]:
        param_cons[mkey] = {}
        for sname in ["ztf_vl", "des_pure", "pp_nondes"]:
            _, a, b, dr0, drm = fits[sname][mkey]["theta"]
            rb_lo = b + dr0 + drm
            rb_hi = b + dr0 - drm
            param_cons[mkey][sname] = {
                "alpha": float(a), "beta_int": float(b), "dR0": float(dr0), "dRm": float(drm),
                "RB_lowM": float(rb_lo), "RB_highM": float(rb_hi)
            }
            print(f"{mkey:11s} | {sname:9s} | {a:.4f} | {b:8.3f} | {dr0:6.3f} | {drm:6.3f} | {rb_lo:9.2f} | {rb_hi:10.2f}")

    # 3. Hurdle #2 Audit: High-z DES sigma_c-bin & z-bin drift!
    print("\n--- 3. HURDLE #2 AUDIT: DES-DOVEKIE RESIDUAL DRIFT VS sigma_c & BLUE-WING NOISE ---")
    des = des_pure.copy()
    for mkey in ["B0", "B1", "B4", "C5", "C5_EIV"]:
        des[f"res_{mkey}"] = fits["des_pure"][mkey]["r"]

    des["cERR_q"] = pd.qcut(des["cERR"], 4, labels=["Q1(clean)", "Q2", "Q3", "Q4(noisy)"])
    des["z_q"] = pd.qcut(des["zHD"], 4, labels=["zQ1", "zQ2", "zQ3", "zQ4"])
    des["w"] = 1.0 / (rep.get_vm(des) + 0.09**2)

    drift = {"cERR_bins": {}, "z_bins": {}, "blue_wing_noisy_vs_clean": {}, "red_wing_noisy_vs_clean": {}}
    print("\nDES residual weighted mean (mag) by cERR quartile:")
    for q, grp in des.groupby("cERR_q", observed=False):
        row = {"med_cERR": float(grp["cERR"].median()), "N": int(len(grp))}
        parts = [f"{q:10s} (med_cERR={row['med_cERR']:.3f}):"]
        for mkey in ["B0", "B4", "C5", "C5_EIV"]:
            wm = float(np.sum(grp["w"] * grp[f"res_{mkey}"]) / np.sum(grp["w"]))
            se = float(np.sqrt(1.0 / np.sum(grp["w"])))
            row[mkey] = wm
            row[f"{mkey}_se"] = se
            parts.append(f"{mkey}={wm:+.4f}±{se:.4f}")
        drift["cERR_bins"][str(q)] = row
        print("  " + "  ".join(parts))

    print("\nDES residual weighted mean (mag) by redshift quartile:")
    for q, grp in des.groupby("z_q", observed=False):
        row = {"med_z": float(grp["zHD"].median()), "N": int(len(grp))}
        parts = [f"{q:4s} (med_z={row['med_z']:.3f}):"]
        for mkey in ["B0", "B4", "C5", "C5_EIV"]:
            wm = float(np.sum(grp["w"] * grp[f"res_{mkey}"]) / np.sum(grp["w"]))
            se = float(np.sqrt(1.0 / np.sum(grp["w"])))
            row[mkey] = wm
            row[f"{mkey}_se"] = se
            parts.append(f"{mkey}={wm:+.4f}±{se:.4f}")
        drift["z_bins"][str(q)] = row
        print("  " + "  ".join(parts))

    print("\nDES BLUE WING (c < -0.05) residual shift: Clean (cERR<0.04) vs Noisy (cERR>0.07):")
    bc = des[(des["c"] < -0.05) & (des["cERR"] < 0.04)]
    bn = des[(des["c"] < -0.05) & (des["cERR"] > 0.07)]
    for mkey in ["B0", "B4", "C5", "C5_EIV"]:
        mc = float(np.sum(bc["w"] * bc[f"res_{mkey}"]) / np.sum(bc["w"]))
        sc = float(np.sqrt(1.0 / np.sum(bc["w"])))
        mn = float(np.sum(bn["w"] * bn[f"res_{mkey}"]) / np.sum(bn["w"]))
        sn = float(np.sqrt(1.0 / np.sum(bn["w"])))
        diff = mn - mc
        sed = float(np.hypot(sc, sn))
        drift["blue_wing_noisy_vs_clean"][mkey] = {"clean": mc, "noisy": mn, "diff": diff, "se": sed, "sigma": diff / sed}
        print(f"  {mkey:6s}: clean={mc:+.4f}±{sc:.4f} (N={len(bc)}), noisy={mn:+.4f}±{sn:.4f} (N={len(bn)}), diff={diff:+.4f}±{sed:.4f} ({diff/sed:+.2f}σ)")

    # 4. 3x3 Zero-Shot Transfer AND OOD Red Extrapolation
    print("\n--- 4. 3x3 ZERO-SHOT TRANSFER & OOD RED EXTRAPOLATION ---")
    surveys = {"ZTF": ztf_vl, "DES": des_pure, "PP": pp_nondes}
    smap = {"ZTF": "ztf_vl", "DES": "des_pure", "PP": "pp_nondes"}
    transfer = {}
    for src in ["ZTF", "DES", "PP"]:
        for dst in ["ZTF", "DES", "PP"]:
            if src == dst:
                continue
            df_d = surveys[dst]
            nll_b0 = rep.eval_zs(df_d, rep.f_B0, fits[smap[src]]["B0"]["theta"])["nll"]
            nll_b4 = rep.eval_zs(df_d, rep.f_B4, fits[smap[src]]["B4"]["theta"])["nll"]
            nll_c5 = rep.eval_zs(df_d, rep.f_C5, fits[smap[src]]["C5"]["theta"])["nll"]
            nll_eiv = eval_zs_eiv(df_d, fits[smap[src]]["C5_EIV"]["theta"], prior_ztf, True)["nll"]
            transfer[f"{src}->{dst}"] = {
                "dNLL_B4_vs_B0": float(nll_b4 - nll_b0),
                "dNLL_C5_vs_B0": float(nll_c5 - nll_b0),
                "dNLL_EIV_vs_B0": float(nll_eiv - nll_b0),
                "dNLL_EIV_vs_C5": float(nll_eiv - nll_c5),
            }
            print(f"  {src}->{dst}: dNLL vs B0: B4={nll_b4-nll_b0:+7.2f}  C5={nll_c5-nll_b0:+7.2f}  C5-EIV={nll_eiv-nll_b0:+7.2f}  (EIV-C5={nll_eiv-nll_c5:+6.2f})")

    ood = {}
    print(f"\nOOD Red Extrapolation (ZTF 0.30 < c <= 0.80, N={len(ztf_red)}):")
    for src, skey in [("DES", "des_pure"), ("PP", "pp_nondes")]:
        ood[src] = {}
        for mkey, fn in [("B0", rep.f_B0), ("B4", rep.f_B4), ("C5", rep.f_C5)]:
            o = rep.eval_red_extrap(ztf_c03, ztf_red, fn, fits[skey][mkey]["theta"])
            ood[src][mkey] = o
            print(f"  {src}->ZTF_red {mkey:10s}: bias={o['bias']:+.4f}  NMAD={o['nmad']:.4f}")
        o_eiv = eval_red_eiv(ztf_c03, ztf_red, fits[skey]["C5_EIV"]["theta"], prior_ztf, True)
        o_eiv_bs = eval_red_eiv(ztf_c03, ztf_red, fits[skey]["C5_EIV_BS21"]["theta"], prior_bs21, True)
        ood[src]["C5_EIV"] = o_eiv
        ood[src]["C5_EIV_BS21"] = o_eiv_bs
        print(f"  {src}->ZTF_red {'C5_EIV':10s}: bias={o_eiv['bias']:+.4f}  NMAD={o_eiv['nmad']:.4f}")
        print(f"  {src}->ZTF_red {'C5_EIV_BS':10s}: bias={o_eiv_bs['bias']:+.4f}  NMAD={o_eiv_bs['nmad']:.4f}")

    # 5. REAL-DATA AUDIT AGAINST OFFICIAL COLLABORATION BBC5D `biasCor`!
    print("\n" + "=" * 78)
    print("5. REAL-DATA AUDIT: OFFICIAL COLLABORATION BBC5D `biasCor` ABSORPTION")
    print("=" * 78)
    biascor_audit = {}

    # 5A. DES-Dovekie `biasCor_mu` & `MU`
    d_ok = des_pure.copy()
    for col in ["biasCor_mu", "MU", "MUMODEL", "MUERR", "MURES"]:
        d_ok[col] = pd.to_numeric(d_ok[col], errors="coerce")
    d_ok = d_ok.dropna(subset=["biasCor_mu", "MU"]).copy()

    mu_models_des = {
        "B0": d_ok["mB"].values - rep.f_B0(fits["des_pure"]["B0"]["theta"], d_ok["x1"].values, d_ok["c"].values, d_ok["m"].values),
        "B1": d_ok["mB"].values - rep.f_B1(fits["des_pure"]["B1"]["theta"], d_ok["x1"].values, d_ok["c"].values, d_ok["m"].values),
        "B4": d_ok["mB"].values - rep.f_B4(fits["des_pure"]["B4"]["theta"], d_ok["x1"].values, d_ok["c"].values, d_ok["m"].values),
        "C5": d_ok["mB"].values - rep.f_C5(fits["des_pure"]["C5"]["theta"], d_ok["x1"].values, d_ok["c"].values, d_ok["m"].values),
        "C5_EIV": d_ok["mB"].values - f_C5_EIV(fits["des_pure"]["C5_EIV"]["theta"], d_ok, prior_ztf, True),
        "C5_EIV_BS21": d_ok["mB"].values - f_C5_EIV(fits["des_pure"]["C5_EIV_BS21"]["theta"], d_ok, prior_bs21, True),
    }

    d_ok["z_bin"] = pd.qcut(d_ok["zHD"], 10)
    bc_des = d_ok["biasCor_mu"].values
    bc_des_wz = (d_ok["biasCor_mu"] - d_ok.groupby("z_bin", observed=False)["biasCor_mu"].transform("mean")).values

    diff_b1_bbc = (mu_models_des["B1"] - d_ok["MU"].values)
    diff_b1_bbc -= np.mean(diff_b1_bbc)
    r_sign = float(np.corrcoef(diff_b1_bbc, bc_des)[0, 1])
    print(f"\n[DES-Dovekie, N={len(d_ok)}]")
    print(f"  Sign check: corr(mu_B1_raw - MU_official_BBC, biasCor_mu) = {r_sign:+.4f}")
    print(f"  Official biasCor_mu RMS: total = {np.std(bc_des):.4f} mag, within-z (dust/color/host) = {np.std(bc_des_wz):.4f} mag")

    hr_bbc_des = (d_ok["MU"].values - d_ok["mu_fid"].values)
    hr_bbc_des -= np.median(hr_bbc_des)
    des_audit = {
        "N": int(len(d_ok)),
        "sign_check_corr": r_sign,
        "std_biasCor_total": float(np.std(bc_des)),
        "std_biasCor_within_z": float(np.std(bc_des_wz)),
        "official_BBC_hr_std": float(np.std(hr_bbc_des)),
        "official_BBC_hr_nmad": float(1.4826 * np.median(np.abs(hr_bbc_des))),
        "models": {},
    }

    for mkey, mu_mod in mu_models_des.items():
        rem = mu_mod - d_ok["MU"].values
        rem -= np.median(rem)
        df_tmp = pd.DataFrame({"z_bin": d_ok["z_bin"].values, "r": rem})
        rem_wz = (df_tmp["r"] - df_tmp.groupby("z_bin", observed=False)["r"].transform("mean")).values

        shift_from_b1 = -(mu_mod - mu_models_des["B1"])
        r_b1_wz = float(np.corrcoef(shift_from_b1, bc_des_wz)[0, 1]) if np.std(shift_from_b1) > 1e-8 else 0.0
        shift_from_b0 = -(mu_mod - mu_models_des["B0"])
        r_b0_wz = float(np.corrcoef(shift_from_b0, bc_des_wz)[0, 1]) if np.std(shift_from_b0) > 1e-8 else 0.0

        hr = (mu_mod - d_ok["mu_fid"].values)
        hr -= np.median(hr)
        des_audit["models"][mkey] = {
            "corr_vs_biasCor_wz_from_B0": r_b0_wz,
            "corr_vs_biasCor_wz_from_B1": r_b1_wz,
            "rms_vs_official_BBC_total": float(np.std(rem)),
            "rms_vs_official_BBC_within_z": float(np.std(rem_wz)),
            "nmad_vs_official_BBC_within_z": float(1.4826 * np.median(np.abs(rem_wz - np.median(rem_wz)))),
            "hr_std": float(np.std(hr)),
            "hr_nmad": float(1.4826 * np.median(np.abs(hr))),
        }
        print(
            f"  {mkey:11s}: corr_with_biasCor_wz(from B1)={r_b1_wz:+.3f} (from B0={r_b0_wz:+.3f}) | "
            f"discrepancy vs official BBC MU: total={np.std(rem):.4f}, within-z={np.std(rem_wz):.4f} | "
            f"HR NMAD={des_audit['models'][mkey]['hr_nmad']:.4f}"
        )
    print(f"  [Ref] Official DES-Dovekie BBC5D MU HR: std={des_audit['official_BBC_hr_std']:.4f}, NMAD={des_audit['official_BBC_hr_nmad']:.4f}")
    biascor_audit["DES"] = des_audit

    # 5B. Pantheon+ `biasCor_m_b` & `m_b_corr`
    p_ok = pp_nondes.dropna(subset=["biasCor_m_b", "m_b_corr"]).copy()
    mu_models_pp = {
        "B0": p_ok["mB"].values - rep.f_B0(fits["pp_nondes"]["B0"]["theta"], p_ok["x1"].values, p_ok["c"].values, p_ok["m"].values),
        "B1": p_ok["mB"].values - rep.f_B1(fits["pp_nondes"]["B1"]["theta"], p_ok["x1"].values, p_ok["c"].values, p_ok["m"].values),
        "B4": p_ok["mB"].values - rep.f_B4(fits["pp_nondes"]["B4"]["theta"], p_ok["x1"].values, p_ok["c"].values, p_ok["m"].values),
        "C5": p_ok["mB"].values - rep.f_C5(fits["pp_nondes"]["C5"]["theta"], p_ok["x1"].values, p_ok["c"].values, p_ok["m"].values),
        "C5_EIV": p_ok["mB"].values - f_C5_EIV(fits["pp_nondes"]["C5_EIV"]["theta"], p_ok, prior_ztf, True),
        "C5_EIV_BS21": p_ok["mB"].values - f_C5_EIV(fits["pp_nondes"]["C5_EIV_BS21"]["theta"], p_ok, prior_bs21, True),
    }
    p_ok["z_bin"] = pd.qcut(p_ok["zHD"], 10)
    bc_pp = p_ok["biasCor_m_b"].values
    bc_pp_wz = (p_ok["biasCor_m_b"] - p_ok.groupby("z_bin", observed=False)["biasCor_m_b"].transform("mean")).values
    mu_off_pp = p_ok["m_b_corr"].values - np.median(p_ok["m_b_corr"].values - p_ok["mu_fid"].values)

    diff_b1_pp = (mu_models_pp["B1"] - mu_off_pp)
    diff_b1_pp -= np.mean(diff_b1_pp)
    r_sign_pp = float(np.corrcoef(diff_b1_pp, bc_pp)[0, 1])
    print(f"\n[Pantheon+ Non-DES, N={len(p_ok)}]")
    print(f"  Sign check: corr(mu_B1_raw - mu_official_BBC, biasCor_m_b) = {r_sign_pp:+.4f}")
    print(f"  Official biasCor_m_b RMS: total = {np.std(bc_pp):.4f} mag, within-z (dust/color/host) = {np.std(bc_pp_wz):.4f} mag")

    hr_bbc_pp = (mu_off_pp - p_ok["mu_fid"].values)
    hr_bbc_pp -= np.median(hr_bbc_pp)
    pp_audit = {
        "N": int(len(p_ok)),
        "sign_check_corr": r_sign_pp,
        "std_biasCor_total": float(np.std(bc_pp)),
        "std_biasCor_within_z": float(np.std(bc_pp_wz)),
        "official_BBC_hr_std": float(np.std(hr_bbc_pp)),
        "official_BBC_hr_nmad": float(1.4826 * np.median(np.abs(hr_bbc_pp))),
        "models": {},
    }
    for mkey, mu_mod in mu_models_pp.items():
        rem = mu_mod - mu_off_pp
        rem -= np.median(rem)
        df_tmp = pd.DataFrame({"z_bin": p_ok["z_bin"].values, "r": rem})
        rem_wz = (df_tmp["r"] - df_tmp.groupby("z_bin", observed=False)["r"].transform("mean")).values

        shift_from_b1 = -(mu_mod - mu_models_pp["B1"])
        r_b1_wz = float(np.corrcoef(shift_from_b1, bc_pp_wz)[0, 1]) if np.std(shift_from_b1) > 1e-8 else 0.0
        shift_from_b0 = -(mu_mod - mu_models_pp["B0"])
        r_b0_wz = float(np.corrcoef(shift_from_b0, bc_pp_wz)[0, 1]) if np.std(shift_from_b0) > 1e-8 else 0.0

        hr = (mu_mod - p_ok["mu_fid"].values)
        hr -= np.median(hr)
        pp_audit["models"][mkey] = {
            "corr_vs_biasCor_wz_from_B0": r_b0_wz,
            "corr_vs_biasCor_wz_from_B1": r_b1_wz,
            "rms_vs_official_BBC_total": float(np.std(rem)),
            "rms_vs_official_BBC_within_z": float(np.std(rem_wz)),
            "nmad_vs_official_BBC_within_z": float(1.4826 * np.median(np.abs(rem_wz - np.median(rem_wz)))),
            "hr_std": float(np.std(hr)),
            "hr_nmad": float(1.4826 * np.median(np.abs(hr))),
        }
        print(
            f"  {mkey:11s}: corr_with_biasCor_wz(from B1)={r_b1_wz:+.3f} (from B0={r_b0_wz:+.3f}) | "
            f"discrepancy vs official BBC MU: total={np.std(rem):.4f}, within-z={np.std(rem_wz):.4f} | "
            f"HR NMAD={pp_audit['models'][mkey]['hr_nmad']:.4f}"
        )
    print(f"  [Ref] Official Pantheon+ BBC5D m_b_corr HR: std={pp_audit['official_BBC_hr_std']:.4f}, NMAD={pp_audit['official_BBC_hr_nmad']:.4f}")
    biascor_audit["PP"] = pp_audit

    results["param_consistency"] = param_cons
    results["drift_audit"] = drift
    results["transfer"] = transfer
    results["ood_red"] = ood
    results["biascor_audit"] = biascor_audit

    def _ser(x):
        if isinstance(x, np.ndarray):
            return x.tolist()
        if isinstance(x, (np.floating, np.integer)):
            return x.item()
        raise TypeError(str(type(x)))

    out_json = os.path.join(OUT_DIR, "followup_a_b1_results.json")
    with open(out_json, "w") as f:
        json.dump(results, f, indent=2, default=_ser)
    print(f"\nSaved {out_json}")


if __name__ == "__main__":
    main()
