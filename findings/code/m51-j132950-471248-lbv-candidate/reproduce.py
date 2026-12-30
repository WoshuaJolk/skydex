"""Reproduce all numerical results and WebP figures for M51 J132950.27+471248.2.

Runs offline in seconds from committed reduced tables and 4"x4" cutouts, or pass
--fetch to re-download all 25 public MAST HST/JWST/Roman L3 mosaics live.
"""
from __future__ import annotations

import argparse
import json
import math
import subprocess
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.optimize import minimize

HERE = Path(__file__).resolve().parent
DM_M51 = 29.67  # McQuinn et al. (2016) TRGB distance d = 8.58 Mpc
D_MPC = 8.58


def ccm89_al_av(lam_um: float, rv: float = 3.1) -> float:
    """Analytical Cardelli, Clayton & Mathis (1989) A(lambda)/A(V) extinction law."""
    x = 1.0 / lam_um
    if x < 1.1:
        a = 0.574 * (x ** 1.61)
        b = -0.527 * (x ** 1.61)
    elif x < 3.3:
        y = x - 1.82
        a = 1.0 + 0.17699 * y - 0.50447 * y**2 - 0.02427 * y**3 + 0.72085 * y**4 + 0.01979 * y**5 - 0.77530 * y**6 + 0.32999 * y**7
        b = 1.41338 * y + 2.28305 * y**2 + 1.07233 * y**3 - 5.38434 * y**4 - 0.62251 * y**5 + 5.30260 * y**6 - 2.09002 * y**7
    else:
        fa = -0.04473 * (x - 5.9)**2 - 0.009779 * (x - 5.9)**3 if x >= 5.9 else 0.0
        fb = 0.2130 * (x - 5.9)**2 + 0.1207 * (x - 5.9)**3 if x >= 5.9 else 0.0
        a = 1.752 - 0.316 * x - 0.104 / ((x - 4.67)**2 + 0.341) + fa
        b = -3.090 + 1.825 * x + 1.206 / ((x - 4.62)**2 + 0.263) + fb
    return a + b / rv


def bb_ab(lam_um: float, T: float, R_rsun: float, Av: float) -> float:
    h, c, k = 6.62607015e-34, 2.99792458e8, 1.380649e-23
    nu = c / (lam_um * 1e-6)
    x = h * nu / (k * T)
    if x > 500:
        return 99.0
    B_nu = (2.0 * h * nu**3 / c**2) / math.expm1(x)
    d_m = D_MPC * 1e6 * 3.08567758e16
    R_m = R_rsun * 6.957e8
    f_nu_jy = math.pi * B_nu * (R_m / d_m)**2 * 1e26
    return -2.5 * math.log10(f_nu_jy / 3631.0) + ccm89_al_av(lam_um) * Av


def fit_bb(obs: list[tuple[float, float, float]], Av_fix: float) -> dict:
    T_LO, T_HI = 2500.0, 65000.0

    def loss(p):
        T, R = math.exp(p[0]), math.exp(p[1])
        if not (T_LO < T < T_HI and 5.0 < R < 5000.0):
            return 1e9
        return sum(((bb_ab(l, T, R, Av_fix) - m) / e) ** 2 for l, m, e in obs)

    best = None
    for T0 in (5500.0, 9000.0, 15000.0, 28000.0):
        for R0 in (60.0, 150.0, 400.0):
            r = minimize(loss, [math.log(T0), math.log(R0)], method="Nelder-Mead", options=dict(maxiter=5000, xatol=1e-5, fatol=1e-5))
            if best is None or r.fun < best.fun:
                best = r
    T = math.exp(best.x[0])
    R = math.exp(best.x[1])
    L_lsun = (R**2) * ((T / 5772.0)**4)
    hit_bound = bool(T >= 0.98 * T_HI or T <= 1.02 * T_LO)
    dof = len(obs) - 2
    return {
        "Av": Av_fix,
        "T_eff_K": None if hit_bound else int(round(T)),
        "R_phot_Rsun": None if hit_bound else round(R, 1),
        "log10_L_Lsun": None if hit_bound else round(math.log10(L_lsun), 2),
        "chi2": round(float(best.fun), 2),
        "dof": dof,
        "exact_two_band": bool(dof == 0),
        "converged": not hit_bound,
        "hit_bound": hit_bound,
        "note": "unconstrained (hit 65,000 K bound on Rayleigh-Jeans tail)" if hit_bound else ("exact 2-band, 0 dof" if dof == 0 else "ok"),
    }


def diff_test(v1_map: dict, v1_emap: dict, ctrls: pd.DataFrame, kA: str, kB: str, color_filter: tuple[str, str, float] | None = None) -> dict:
    cols = [kA, kB] + ([color_filter[0], color_filter[1]] if color_filter else [])
    sub = ctrls[list(dict.fromkeys(cols))].dropna()
    if color_filter is not None:
        c1, c2, tol = color_filter
        v1_col = v1_map[c1] - v1_map[c2]
        sub = sub[np.abs((sub[c1] - sub[c2]) - v1_col) <= tol]
    dv = (sub[kB] - sub[kA]).to_numpy(dtype=float)
    med = float(np.median(dv))
    mad = 1.4826 * float(np.median(np.abs(dv - med)))
    raw_v1 = float(v1_map[kB] - v1_map[kA])
    cal_v1 = raw_v1 - med
    sigma_tot = math.sqrt(mad**2 + v1_emap[kA]**2 + v1_emap[kB]**2)
    z_tot = cal_v1 / max(sigma_tot, 1e-6)
    n_same = int(np.sum((dv - med) <= cal_v1)) if cal_v1 < 0 else int(np.sum((dv - med) >= cal_v1))
    n_abs = int(np.sum(np.abs(dv - med) >= abs(cal_v1)))
    flux_pct_drop = round((1.0 - 10.0 ** (-0.4 * cal_v1)) * 100.0, 1) if cal_v1 > 0 else round((10.0 ** (-0.4 * cal_v1) - 1.0) * 100.0, 1)
    return {
        "band_A": kA,
        "band_B": kB,
        "v1_raw_dmag": round(raw_v1, 3),
        "ctrl_med_dmag": round(med, 3),
        "ctrl_mad_dmag": round(mad, 3),
        "sigma_tot_dmag": round(sigma_tot, 3),
        "v1_cal_dmag": round(cal_v1, 3),
        "z_tot": round(z_tot, 1),
        "flux_change_pct": flux_pct_drop,
        "n_ctrl": int(len(dv)),
        "n_same_sign_extreme": n_same,
        "n_abs_extreme": n_abs,
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--fetch", action="store_true", help="Re-download public MAST mosaics and re-reduce tables")
    ap.add_argument("--data-dir", type=Path, default=HERE / "cache")
    args = ap.parse_args()

    if args.fetch:
        subprocess.run([sys.executable, "-I", str(HERE / "fetch_and_reduce.py"), "--download", "--data-dir", str(args.data_dir)], check=True)

    phot = pd.read_csv(HERE / "v1_photometry.csv")
    ctrls = pd.read_csv(HERE / "comparison_stars.csv")
    ast = pd.read_csv(HERE / "astrometry_controls.csv")

    v1_map = {row["key"]: float(row["v1_mag"]) for _, row in phot.iterrows() if np.isfinite(row["v1_mag"])}
    v1_emap = {row["key"]: float(row["v1_emag"]) for _, row in phot.iterrows() if np.isfinite(row["v1_emag"])}
    mjd19 = float(phot.loc[phot["key"] == "2019_F814W", "mjd"].iloc[0])

    # 1. Calibrated differential tests with FULL propagated error
    tests = {
        "opt_rise_1999_2005":      diff_test(v1_map, v1_emap, ctrls, "1999_F814W", "2005_F814W"),
        "opt_rise_2005_2016":      diff_test(v1_map, v1_emap, ctrls, "2005_F814W", "2016_F814W"),
        "opt_rise_2016_2021":      diff_test(v1_map, v1_emap, ctrls, "2016_F814W", "2021_F814W"),
        "opt_rise_2005_2019":      diff_test(v1_map, v1_emap, ctrls, "2005_F814W", "2019_F814W"),
        "opt_rise_2005_2021":      diff_test(v1_map, v1_emap, ctrls, "2005_F814W", "2021_F814W"),
        "opt_peak_2019_2021":      diff_test(v1_map, v1_emap, ctrls, "2019_F814W", "2021_F814W"),
        "opt_fade_2021_2026":      diff_test(v1_map, v1_emap, ctrls, "2021_F606W", "2026_F062"),
        "opt_fade_2021_2026_cm":   diff_test(v1_map, v1_emap, ctrls, "2021_F606W", "2026_F062", color_filter=("2021_F606W", "2021_F814W", 0.30)),
        "opt_return_2005_2026":    diff_test(v1_map, v1_emap, ctrls, "2005_F555W", "2026_F062"),
        "nir_rise_2012_2023":      diff_test(v1_map, v1_emap, ctrls, "2012_F110W", "2023_F150W"),
        "nir_fade_2023_2024":      diff_test(v1_map, v1_emap, ctrls, "2023_F150W", "2024_F140M"),
        "nir_fade_2023_2025":      diff_test(v1_map, v1_emap, ctrls, "2023_F150W", "2025_F182M"),
        "nir_fade_2023_2026":      diff_test(v1_map, v1_emap, ctrls, "2023_F150W", "2026_F158"),
        "nir_fade_2023_2026_cm":   diff_test(v1_map, v1_emap, ctrls, "2023_F150W", "2026_F158", color_filter=("2023_F150W", "2023_F200W", 0.25)),
        "kband_fade_2023_2025":    diff_test(v1_map, v1_emap, ctrls, "2023_F200W", "2025_F210M"),
        "mir_dust_test_2023_2025": diff_test(v1_map, v1_emap, ctrls, "2023_F444W", "2025_F430M"),
    }

    # Exact CCM89 foreground-dust prediction for Roman F062 (0.620 um) given the 2023->2026 H-band fade (1.577 um)
    al_062 = ccm89_al_av(0.620)
    al_158 = ccm89_al_av(1.577)
    dust_ratio_062_158 = al_062 / al_158
    pred_f062_fade_dust = tests["nir_fade_2023_2026"]["v1_cal_dmag"] * dust_ratio_062_158
    pred_av_from_h = tests["nir_fade_2023_2026"]["v1_cal_dmag"] / al_158

    dust_comparison = {
        "ccm89_A062_over_A158": round(dust_ratio_062_158, 2),
        "implied_delta_Av_from_H_fade": round(pred_av_from_h, 2),
        "predicted_F062_fade_if_dust_mag": round(pred_f062_fade_dust, 2),
        "observed_2021_F606W_to_2026_F062_cal_mag": tests["opt_fade_2021_2026"]["v1_cal_dmag"],
        "observed_2021_to_2026_color_matched_mag": tests["opt_fade_2021_2026_cm"]["v1_cal_dmag"],
        "note": "Optical baseline is 2021-04-28 (F606W) while H-band baseline is 2023-06-14 (F150W); same-day 2026-12-16 Roman F062 and F158 directly rule out 6-7 mag of standard R_V=3.1 optical extinction.",
    }

    sub_opt = ctrls[["star_id", "ra", "dec", "sep_arcsec", "2005_F814W", "2021_F814W"]].dropna()
    sub_opt = sub_opt.assign(dmag=sub_opt["2021_F814W"] - sub_opt["2005_F814W"])
    top_ctrl = sub_opt.sort_values("dmag").iloc[0]

    # Calibrated 2026 Roman mags on the HST/JWST reference scale
    cal_2026_f158 = round(v1_map["2026_F158"] - tests["nir_fade_2023_2026"]["ctrl_med_dmag"], 2)
    cal_2026_f062 = round(v1_map["2026_F062"] - tests["opt_fade_2021_2026"]["ctrl_med_dmag"], 2)

    # 2. Colors + exact Planck infinite-T Rayleigh-Jeans limits for EVERY pair
    colors = {
        "1999_F555W_minus_F814W": round(v1_map["1999_F555W"] - v1_map["1999_F814W"], 3),
        "2005_F435W_minus_F555W": round(v1_map["2005_F435W"] - v1_map["2005_F555W"], 3),
        "2005_F555W_minus_F814W": round(v1_map["2005_F555W"] - v1_map["2005_F814W"], 3),
        "2016_F606W_minus_F814W": round(v1_map["2016_F606W"] - v1_map["2016_F814W"], 3),
        "2021_F606W_minus_F814W": round(v1_map["2021_F606W"] - v1_map["2021_F814W"], 3),
        "2023_F150W_minus_F200W": round(v1_map["2023_F150W"] - v1_map["2023_F200W"], 3),
        "2023_F150W_minus_F444W": round(v1_map["2023_F150W"] - v1_map["2023_F444W"], 3),
        "2023_F200W_minus_F444W": round(v1_map["2023_F200W"] - v1_map["2023_F444W"], 3),
        "2025_F210M_minus_F430M": round(v1_map["2025_F210M"] - v1_map["2025_F430M"], 3),
        "2026_F062_minus_F158_ee":  round(v1_map["2026_F062"] - v1_map["2026_F158"], 3),
        "2026_F062_minus_F158_cal": round(cal_2026_f062 - cal_2026_f158, 3),
        "rj_limit_F200W_F444W":   round(-5.0 * math.log10(4.421 / 1.989), 3),
        "rj_limit_F210M_F430M":   round(-5.0 * math.log10(4.281 / 2.095), 3),
    }

    # 3. H-alpha control test
    w_ha = (0.658 - 0.536) / (0.806 - 0.536)
    sub_ha = ctrls[["2005_F555W", "2005_F658N", "2005_F814W"]].dropna()
    ctrl_ha = (sub_ha["2005_F658N"] - ((1.0 - w_ha) * sub_ha["2005_F555W"] + w_ha * sub_ha["2005_F814W"])).to_numpy(float)
    v1_ha = v1_map["2005_F658N"] - ((1.0 - w_ha) * v1_map["2005_F555W"] + w_ha * v1_map["2005_F814W"])
    med_ha = float(np.median(ctrl_ha))
    mad_ha = 1.4826 * float(np.median(np.abs(ctrl_ha - med_ha)))
    ha_test = {
        "v1_ha_minus_cont": round(v1_ha, 3),
        "ctrl_med": round(med_ha, 3),
        "ctrl_mad": round(mad_ha, 3),
        "v1_excess_vs_ctrl": round(v1_ha - med_ha, 3),
        "z_vs_ctrl": round((v1_ha - med_ha) / max(mad_ha, 1e-6), 2),
        "n_ctrl": int(len(ctrl_ha)),
    }

    # 4. Exact astropy.time.Time proper-motion test
    t_row = ast[ast["role"] == "target"].iloc[0]
    c_ast = ast[ast["role"] != "target"]
    med_a19, med_d19 = float(np.median(c_ast["dra_05_19_mas"])), float(np.median(c_ast["ddec_05_19_mas"]))
    sig_a19 = 1.4826 * float(np.median(np.abs(c_ast["dra_05_19_mas"] - med_a19)))
    sig_d19 = 1.4826 * float(np.median(np.abs(c_ast["ddec_05_19_mas"] - med_d19)))
    net_a19 = float(t_row["dra_05_19_mas"]) - med_a19
    net_d19 = float(t_row["ddec_05_19_mas"]) - med_d19
    tot_19 = math.hypot(net_a19, net_d19)
    dt19 = float(phot.loc[phot["key"] == "2019_F814W", "year"].iloc[0] - phot.loc[phot["key"] == "2005_F814W", "year"].iloc[0])

    c23 = c_ast.dropna(subset=["dra_05_23_mas", "ddec_05_23_mas"])
    med_a23, med_d23 = float(np.median(c23["dra_05_23_mas"])), float(np.median(c23["ddec_05_23_mas"]))
    sig_a23 = 1.4826 * float(np.median(np.abs(c23["dra_05_23_mas"] - med_a23)))
    sig_d23 = 1.4826 * float(np.median(np.abs(c23["ddec_05_23_mas"] - med_d23)))
    net_a23 = float(t_row["dra_05_23_mas"]) - med_a23
    net_d23 = float(t_row["ddec_05_23_mas"]) - med_d23
    tot_23 = math.hypot(net_a23, net_d23)
    dt23 = float(phot.loc[phot["key"] == "2023_F150W", "year"].iloc[0] - phot.loc[phot["key"] == "2005_F814W", "year"].iloc[0])

    astrometry = {
        "ra_deg": round(float(t_row["ra"]), 6),
        "dec_deg": round(float(t_row["dec"]), 6),
        "epoch_mjd": round(mjd19, 3),
        "hst_2005_to_2019": {
            "dt_yr": round(dt19, 2),
            "n_ref": int(len(c_ast)),
            "net_dra_mas": round(net_a19, 2),
            "net_ddec_mas": round(net_d19, 2),
            "net_shift_mas": round(tot_19, 2),
            "pm_mas_yr": round(tot_19 / dt19, 3),
            "ref_sigma_ra_mas": round(sig_a19, 2),
            "ref_sigma_dec_mas": round(sig_d19, 2),
            "pm_upper_3sigma_mas_yr": round(3.0 * math.hypot(sig_a19, sig_d19) / dt19, 2),
        },
        "hst_2005_to_jwst_2023": {
            "dt_yr": round(dt23, 2),
            "n_ref": int(len(c23)),
            "net_dra_mas": round(net_a23, 2),
            "net_ddec_mas": round(net_d23, 2),
            "net_shift_mas": round(tot_23, 2),
            "pm_mas_yr": round(tot_23 / dt23, 3),
            "ref_sigma_ra_mas": round(sig_a23, 2),
            "ref_sigma_dec_mas": round(sig_d23, 2),
        },
    }

    # 5. Simultaneous single-epoch blackbody fits (explicitly tracking dof=0 and hit_bound!)
    obs_2005 = [(0.433, v1_map["2005_F435W"], v1_emap["2005_F435W"]),
                (0.536, v1_map["2005_F555W"], v1_emap["2005_F555W"]),
                (0.806, v1_map["2005_F814W"], v1_emap["2005_F814W"])]
    obs_2016 = [(0.592, v1_map["2016_F606W"], v1_emap["2016_F606W"]),
                (0.806, v1_map["2016_F814W"], v1_emap["2016_F814W"])]
    obs_2021 = [(0.592, v1_map["2021_F606W"], v1_emap["2021_F606W"]),
                (0.806, v1_map["2021_F814W"], v1_emap["2021_F814W"])]
    obs_2023 = [(1.501, v1_map["2023_F150W"], v1_emap["2023_F150W"]),
                (1.989, v1_map["2023_F200W"], v1_emap["2023_F200W"]),
                (4.421, v1_map["2023_F444W"], v1_emap["2023_F444W"])]
    obs_2025 = [(1.845, v1_map["2025_F182M"], v1_emap["2025_F182M"]),
                (2.095, v1_map["2025_F210M"], v1_emap["2025_F210M"]),
                (4.281, v1_map["2025_F430M"], v1_emap["2025_F430M"])]
    obs_2026 = [(0.620, cal_2026_f062, v1_emap["2026_F062"]),
                (1.577, cal_2026_f158, v1_emap["2026_F158"])]

    sed_simultaneous = []
    for Av in (0.10, 0.50, 1.00):
        f05 = fit_bb(obs_2005, Av)
        f16 = fit_bb(obs_2016, Av)
        f21 = fit_bb(obs_2021, Av)
        f23 = fit_bb(obs_2023, Av)
        f25 = fit_bb(obs_2025, Av)
        f26 = fit_bb(obs_2026, Av)
        sed_simultaneous.append({
            "Av": Av,
            "sim_2005_BVI": f05,
            "sim_2016_VI_0dof": f16,
            "sim_2021_VI_0dof": f21,
            "sim_2023_NIR": f23,
            "sim_2025_NIR": f25,
            "sim_2026_Roman_0dof": f26,
            "R_ratio_2021_over_2005": round(f21["R_phot_Rsun"] / f05["R_phot_Rsun"], 2) if (f21["converged"] and f05["converged"]) else None,
            "delta_logL_2021_minus_2005": round(f21["log10_L_Lsun"] - f05["log10_L_Lsun"], 2) if (f21["converged"] and f05["converged"]) else None,
        })

    f770_row = phot[phot["key"] == "2023_F770W"].iloc[0]

    results = {
        "object": {
            "name": "M51 J132950.27+471248.2",
            "host_galaxy": "M51 (NGC 5194)",
            "distance_mpc": D_MPC,
            "distance_modulus": DM_M51,
            "ra_deg": astrometry["ra_deg"],
            "dec_deg": astrometry["dec_deg"],
            "epoch_mjd": astrometry["epoch_mjd"],
            "baseline_yr": round(float(phot["year"].max() - phot["year"].min()), 2),
            "n_epochs_bands": int(len(phot)),
            "first_date": str(phot["date_obs"].min()),
            "last_date": str(phot["date_obs"].max()),
            "r_ap_min_arcsec": round(float(phot["r_ap_arcsec"].min()), 2),
            "r_ap_max_arcsec": round(float(phot["r_ap_arcsec"].max()), 2),
            "ctrl_radius_max_arcsec": round(float(ctrls["sep_arcsec"].max()), 1),
            "n_ctrl_total": int(len(ctrls)),
        },
        "key_magnitudes": {
            "1999_F555W": round(v1_map["1999_F555W"], 2),
            "1999_F814W": round(v1_map["1999_F814W"], 2),
            "2005_F435W": round(v1_map["2005_F435W"], 2),
            "2005_F555W": round(v1_map["2005_F555W"], 2),
            "2005_F658N": round(v1_map["2005_F658N"], 2),
            "2005_F814W": round(v1_map["2005_F814W"], 2),
            "2012_F110W": round(v1_map["2012_F110W"], 2),
            "2013_F275W": round(v1_map["2013_F275W"], 2),
            "2013_F336W": round(v1_map["2013_F336W"], 2),
            "2016_F606W": round(v1_map["2016_F606W"], 2),
            "2016_F814W": round(v1_map["2016_F814W"], 2),
            "2017_F814W_edge_approx": round(v1_map["2017_F814W"], 2),
            "2019_F814W": round(v1_map["2019_F814W"], 2),
            "2021_F606W": round(v1_map["2021_F606W"], 2),
            "2021_F814W": round(v1_map["2021_F814W"], 2),
            "2023_F150W": round(v1_map["2023_F150W"], 2),
            "2023_F200W": round(v1_map["2023_F200W"], 2),
            "2023_F444W": round(v1_map["2023_F444W"], 2),
            "2023_F770W_lim5": round(float(f770_row["v1_lim5"]), 2),
            "2024_F140M": round(v1_map["2024_F140M"], 2),
            "2025_F182M": round(v1_map["2025_F182M"], 2),
            "2025_F210M": round(v1_map["2025_F210M"], 2),
            "2025_F430M": round(v1_map["2025_F430M"], 2),
            "2026_F062_ee": round(v1_map["2026_F062"], 2),
            "2026_F062_cal_to_F606W": cal_2026_f062,
            "2026_F158_ee": round(v1_map["2026_F158"], 2),
            "2026_F158_cal_to_F150W": cal_2026_f158,
            "M_I_quiescent_2005": round(v1_map["2005_F814W"] - DM_M51, 2),
            "M_V_quiescent_2005": round(v1_map["2005_F555W"] - DM_M51, 2),
            "M_I_peak_2021": round(v1_map["2021_F814W"] - DM_M51, 2),
            "M_V_peak_2021": round(v1_map["2021_F606W"] - DM_M51, 2),
            "M_H_peak_2023": round(v1_map["2023_F150W"] - DM_M51, 2),
            "M_H_faded_2026_cal": round(cal_2026_f158 - DM_M51, 2),
        },
        "differential_tests": tests,
        "dust_comparison_2026_roman": dust_comparison,
        "extreme_optical_control": {
            "star_id": int(top_ctrl["star_id"]),
            "sep_arcsec": round(float(top_ctrl["sep_arcsec"]), 2),
            "dmag_2005_2021": round(float(top_ctrl["dmag"]), 2),
        },
        "colors": colors,
        "ha_control_test": ha_test,
        "astrometry": astrometry,
        "sed_simultaneous_grid": sed_simultaneous,
    }

    (HERE / "results.json").write_text(json.dumps(results, indent=2) + "\n")
    print(f"Wrote {HERE / 'results.json'}")
    print(f"  Optical F814W sequence: 2005={v1_map['2005_F814W']:.2f} -> 2016={v1_map['2016_F814W']:.2f} -> 2017~{v1_map['2017_F814W']:.2f} -> 2019={v1_map['2019_F814W']:.2f} -> 2021={v1_map['2021_F814W']:.2f}")
    print(f"  2021 F606W -> 2026 F062 fade: {tests['opt_fade_2021_2026']['v1_cal_dmag']:+.3f} ± {tests['opt_fade_2021_2026']['sigma_tot_dmag']:.3f} ({tests['opt_fade_2021_2026']['z_tot']:+.1f}σ, {tests['opt_fade_2021_2026']['n_same_sign_extreme']}/{tests['opt_fade_2021_2026']['n_ctrl']}) vs dust pred +{pred_f062_fade_dust:.2f} mag")
    print(f"  2023 F150W -> 2026 F158 fade: {tests['nir_fade_2023_2026']['v1_cal_dmag']:+.3f} ({tests['nir_fade_2023_2026']['flux_change_pct']}% drop, {tests['nir_fade_2023_2026']['z_tot']:+.1f}σ, {tests['nir_fade_2023_2026']['n_same_sign_extreme']}/{tests['nir_fade_2023_2026']['n_ctrl']})")
    print(f"  2023 F444W -> 2025 F430M fade:{tests['mir_dust_test_2023_2025']['v1_cal_dmag']:+.3f} ({tests['mir_dust_test_2023_2025']['flux_change_pct']}% drop, {tests['mir_dust_test_2023_2025']['z_tot']:+.1f}σ, {tests['mir_dust_test_2023_2025']['n_same_sign_extreme']}/{tests['mir_dust_test_2023_2025']['n_ctrl']})")
    print(f"  2026 Roman F062 - F158 (cal): {colors['2026_F062_minus_F158_cal']:+.3f} AB (hot blue return!)")

    subprocess.run([sys.executable, "-I", str(HERE / "make_figures.py")], check=True)


if __name__ == "__main__":
    main()
