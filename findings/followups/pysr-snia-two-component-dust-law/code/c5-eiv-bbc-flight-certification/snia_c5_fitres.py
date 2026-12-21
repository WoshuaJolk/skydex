#!/usr/bin/env python3
"""
snia_c5_fitres.py — Drop-in CLI to standardize any SNANA FITRES / SALT2 / SALT3
catalog with the Two-Component Dust-Host Law (C5) and closed-form noise-aware
EMG Bayes-optimal law (C5-EIV), outputting BBC/CosmoSIS-ready distance moduli.

Usage:
  python3 snia_c5_fitres.py --input DES-Dovekie_Metadata.csv --output des_c5_hd.csv --mode c5_eiv
  python3 snia_c5_fitres.py --input DES-Dovekie_Metadata.csv --des-pure --compare-all
"""
import argparse
import os
import sys
import numpy as np
import pandas as pd
from scipy import optimize, special

C_LIGHT = 299792.458
_GL_X, _GL_W = np.polynomial.legendre.leggauss(24)


def mu_wcdm(z_cmb, z_hel=None, om=0.30, w=-1.0, H0=70.0):
    z_cmb = np.asarray(z_cmb, dtype=float)
    z_hel = z_cmb if z_hel is None else np.asarray(z_hel, dtype=float)
    zp = 0.5 * z_cmb[:, None] * (_GL_X[None, :] + 1.0)
    ez = np.sqrt(np.maximum(om * (1.0 + zp) ** 3 + (1.0 - om) * (1.0 + zp) ** (3.0 * (1.0 + w)), 1e-12))
    dc = 0.5 * z_cmb * np.sum(_GL_W[None, :] / ez, axis=1)
    dl = (C_LIGHT / H0) * (1.0 + z_hel) * dc
    return 5.0 * np.log10(np.maximum(dl, 1e-12)) + 25.0


def mills_ratio(u):
    """Exact phi(u)/Phi(u) stable across all u in R."""
    u = np.asarray(u, dtype=float)
    out = np.empty_like(u)
    hi = u > -10.0
    if np.any(hi):
        uh = u[hi]
        out[hi] = np.exp(-0.5 * np.log(2.0 * np.pi) - 0.5 * uh * uh - special.log_ndtr(uh))
    if np.any(~hi):
        ul = u[~hi]
        inv2 = 1.0 / (ul * ul)
        out[~hi] = -ul / (1.0 - inv2 + 3.0 * inv2**2 - 15.0 * inv2**3 + 105.0 * inv2**4)
    return out


def read_fitres(path):
    """Read SNANA FITRES (VARNAMES:/SN:) or standard whitespace/CSV catalog."""
    with open(path, "r") as f:
        lines = []
        for _ in range(40):
            line = f.readline()
            if not line:
                break
            lines.append(line)

    var_idx = None
    for i, line in enumerate(lines):
        if line.lstrip().startswith("VARNAMES:"):
            var_idx = i
            break

    if var_idx is not None:
        header = lines[var_idx].strip().split()
        df = pd.read_csv(path, sep=r"\s+", skiprows=var_idx + 1, names=header, comment="#", low_memory=False)
        if "VARNAMES:" in df.columns:
            df = df.drop(columns=["VARNAMES:"])
    else:
        sep = "," if path.endswith(".csv") else r"\s+"
        df = pd.read_csv(path, sep=sep, comment="#", low_memory=False)

    for col in [
        "zHD", "zHEL", "zCMB", "zHDERR", "mB", "mBERR", "x1", "x1ERR",
        "c", "cERR", "x0", "COV_c_x0", "HOST_LOGMASS", "HOST_DDLR",
        "PROBCC_BEAMS", "IDSURVEY", "MU", "biasCor_mu",
    ]:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors="coerce")
    return df


def eval_dust_law(mode, theta, x1, c, m, c_err=None, cov_mc=None, d_dlr=None,
                  s_dust=0.06, c0=-0.084, sig_int_c=0.042, tau_dust=0.10):
    """
    Return predicted (mB - mu) standardization term:
      mu_hat = mB - eval_dust_law(...)
    """
    if mode == "tripp":
        M0, a, b = theta
        return M0 - a * x1 + b * c
    elif mode == "tripp_step":
        M0, a, b, g = theta
        return M0 - a * x1 + b * c + g * (m > 0.0)
    elif mode == "c5":
        M0, a, b_int, dR0, dRm = theta
        E = 0.5 * (c + np.sqrt(c * c + s_dust * s_dust))
        host_mod = np.tanh(m) if d_dlr is None else np.tanh(m) / (1.0 + np.clip(d_dlr, 0.05, 10.0))
        return M0 - a * x1 + b_int * c + (dR0 - dRm * host_mod) * E
    elif mode == "c5_eiv":
        M0, a, b_int, dR0, dRm = theta
        sig_c = np.zeros_like(c) if c_err is None else c_err
        cov = np.zeros_like(c) if cov_mc is None else cov_mc
        s_tot2 = sig_int_c * sig_int_c + sig_c * sig_c
        s_tot = np.sqrt(s_tot2)
        mu_E = c - c0 - s_tot2 / tau_dust
        E_hat = np.maximum(mu_E + s_tot * mills_ratio(mu_E / s_tot), 0.0)
        host_mod = np.tanh(m) if d_dlr is None else np.tanh(m) / (1.0 + np.clip(d_dlr, 0.05, 10.0))
        edd = ((b_int * sig_c * sig_c - cov) / s_tot2) * (c - c0 - E_hat)
        return M0 - a * x1 + b_int * c + (dR0 - dRm * host_mod) * E_hat - edd
    else:
        raise ValueError(f"Unknown mode: {mode}")


def fit_fitres(df, mode="c5_eiv", use_ddlr=False, s_dust=0.06, c0=-0.084, sig_int_c=0.042, tau_dust=0.10):
    z = df["zHD"].values
    z_hel = df["zHEL"].values if "zHEL" in df.columns else z
    mu_fid = mu_wcdm(z, z_hel)
    y = df["mB"].values - mu_fid
    x1 = df["x1"].values
    c = df["c"].values
    m = df["HOST_LOGMASS"].values - 10.0
    c_err = df["cERR"].values
    cov_mc = (
        -(2.5 / np.log(10.0)) * (df["COV_c_x0"].values / df["x0"].values)
        if ("COV_c_x0" in df.columns and "x0" in df.columns)
        else np.zeros_like(c)
    )
    d_dlr = df["HOST_DDLR"].values if (use_ddlr and "HOST_DDLR" in df.columns) else None
    z_err = df["zHDERR"].values if "zHDERR" in df.columns else np.full_like(z, 0.001)
    sig_mu_z = (5.0 / np.log(10.0)) * np.sqrt((250.0 / C_LIGHT) ** 2 + z_err**2) / np.maximum(z, 1e-4)
    vm = df["mBERR"].values ** 2 + (0.15 * df["x1ERR"].values) ** 2 + (3.0 * c_err) ** 2 + sig_mu_z**2
    w0 = 1.0 / (vm + 0.12**2)

    p0_map = {
        "tripp": [-19.35, 0.14, 3.0],
        "tripp_step": [-19.35, 0.14, 3.0, -0.06],
        "c5": [-19.35, 0.14, 1.9, 1.4, 0.9],
        "c5_eiv": [-19.35, 0.14, 2.2, 1.0, 0.8],
    }
    p0 = np.array(p0_map[mode], dtype=float)

    def pred(th):
        return eval_dust_law(mode, th, x1, c, m, c_err, cov_mc, d_dlr, s_dust, c0, sig_int_c, tau_dust)

    r0 = optimize.minimize(lambda th: float(np.sum(w0 * (y - pred(th)) ** 2)), p0, method="BFGS")

    def nll(p):
        r = y - pred(p[:-1])
        var = vm + np.exp(p[-1]) ** 2
        return 0.5 * float(np.sum(r * r / var + np.log(2.0 * np.pi * var)))

    res = optimize.minimize(nll, np.append(r0.x, np.log(0.10)), method="BFGS")
    th = res.x[:-1]
    sig_int = float(np.exp(res.x[-1]))
    mu_hat = df["mB"].values - pred(th)
    mures = mu_hat - mu_fid
    bic = float(2.0 * res.fun + (len(p0) + 1) * np.log(len(y)))
    nmad = float(1.4826 * np.median(np.abs(mures - np.median(mures))))
    return {
        "mode": mode, "theta": th, "sig_int": sig_int, "nll": float(res.fun),
        "bic": bic, "nmad": nmad, "mu_hat": mu_hat, "mures": mures, "muerr": np.sqrt(vm + sig_int**2),
    }


def main():
    ap = argparse.ArgumentParser(description="Standardize SNANA FITRES files with C5 / C5-EIV.")
    ap.add_argument("--input", required=True, help="Path to SNANA FITRES / SALT catalog")
    ap.add_argument("--output", default=None, help="Optional output CSV path for standardized Hubble diagram")
    ap.add_argument("--mode", default="c5_eiv", choices=["tripp", "tripp_step", "c5", "c5_eiv"])
    ap.add_argument("--use-ddlr", action="store_true", help="Enable zero-extra-param radial tanh(m)/(1+d_DLR)")
    ap.add_argument("--des-pure", action="store_true", help="Apply DES Pure Ia cuts (IDSURVEY==10, PROBCC_BEAMS<0.05)")
    ap.add_argument("--c-max", type=float, default=0.30, help="Upper color cut (e.g. 0.30 or 0.60 for dusty SNe)")
    ap.add_argument("--compare-all", action="store_true", help="Print side-by-side Tripp, MassStep, C5, C5-EIV table")
    args = ap.parse_args()

    df = read_fitres(args.input)
    mask = (
        df["HOST_LOGMASS"].gt(5.0)
        & df["x1"].between(-3.0, 3.0)
        & df["c"].between(-0.30, args.c_max)
        & df["mB"].notna() & df["zHD"].gt(0.01)
    )
    if args.des_pure:
        if "IDSURVEY" in df.columns:
            mask &= df["IDSURVEY"] == 10
        if "PROBCC_BEAMS" in df.columns:
            mask &= df["PROBCC_BEAMS"] < 0.05
    df = df[mask].copy().reset_index(drop=True)
    print(f"Loaded {args.input}: N = {len(df)} SNe (c <= {args.c_max})")

    modes = ["tripp", "tripp_step", "c5", "c5_eiv"] if args.compare_all else [args.mode]
    out_fits = {}
    bic_ref = None
    for m in modes:
        f = fit_fitres(df, mode=m, use_ddlr=args.use_ddlr)
        if bic_ref is None:
            bic_ref = f["bic"]
        out_fits[m] = f
        pstr = ", ".join(f"{v:+.4f}" for v in f["theta"])
        print(f"  {m:10s}: dBIC={f['bic']-bic_ref:+8.2f}  sig_int={f['sig_int']:.4f}  NMAD={f['nmad']:.4f}  theta=[{pstr}]")

    if args.output:
        chosen = out_fits[args.mode]
        out_df = pd.DataFrame({
            "CID": df["CID"] if "CID" in df.columns else np.arange(len(df)),
            "zHD": df["zHD"],
            "MU_STD": chosen["mu_hat"],
            "MUERR_STD": chosen["muerr"],
            "MURES_STD": chosen["mures"],
            "c": df["c"],
            "cERR": df["cERR"],
            "HOST_LOGMASS": df["HOST_LOGMASS"],
        })
        out_df.to_csv(args.output, index=False)
        print(f"Wrote {len(out_df)} standardized SNe to {args.output}")


if __name__ == "__main__":
    main()
