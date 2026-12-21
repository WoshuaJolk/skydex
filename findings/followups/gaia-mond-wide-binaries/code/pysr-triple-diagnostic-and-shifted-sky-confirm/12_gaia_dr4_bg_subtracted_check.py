"""
12_gaia_dr4_bg_subtracted_check.py
Exact empirical shifted-sky chance-alignment subtraction + PySR-discovered photometric-triple cut
(dmg_min > -0.25) + v_tilde ceiling sensitivity check on brand-new Gaia DR4 wide binaries.
"""
import os
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from scipy.stats import ks_2samp

OUT_DIR = os.path.join(os.environ.get("WB_WORK_DIR", "./wb_data"), "results")
FIG_DIR = os.path.join(os.environ.get("WB_WORK_DIR", "./wb_data"), "figures")

wb = pd.read_csv(os.path.join(OUT_DIR, "gaia_dr4_wide_binaries.csv.gz"))
wb_bg = pd.read_csv(os.path.join(OUT_DIR, "gaia_dr4_chance_align_bg.csv.gz"))
wb["dmg_min"] = np.minimum(wb["dmg_ms1"], wb["dmg_ms2"])
wb_bg["dmg_min"] = np.minimum(wb_bg["dmg_ms1"], wb_bg["dmg_ms2"])

# Import simulator functions from script 11
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import importlib.util
spec = importlib.util.spec_from_file_location("wb11", os.path.join(os.path.dirname(os.path.abspath(__file__)), "11_gaia_dr4_wb_analysis.py"))
wb11 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(wb11)


def bg_subtracted_median(obs_v, bg_v, bg_weight=0.5, n_boot=500, seed=42):
    """
    Exact non-parametric empirical background subtraction of the CDF:
      N_true(<= v) = N_obs(<= v) - bg_weight * N_bg(<= v)
    Find median v where N_true(<= v) / N_true(max) = 0.5, with bootstrap uncertainty!
    """
    def calc_med(ov, bv):
        grid = np.sort(np.unique(np.concatenate([ov, bv])))
        if len(grid) == 0:
            return np.nan
        cdf_obs = np.searchsorted(np.sort(ov), grid, side="right")
        cdf_bg = np.searchsorted(np.sort(bv), grid, side="right") * bg_weight
        cdf_net = np.maximum(cdf_obs - cdf_bg, 0.0)
        tot = cdf_net[-1]
        if tot <= 5:
            return np.nan
        cdf_norm = np.maximum.accumulate(cdf_net) / tot
        return float(np.interp(0.5, cdf_norm, grid))

    med0 = calc_med(obs_v, bg_v)
    rng = np.random.default_rng(seed)
    boots = []
    for _ in range(n_boot):
        ov_b = rng.choice(obs_v, size=len(obs_v), replace=True)
        bv_b = rng.choice(bg_v, size=len(bg_v), replace=True) if len(bg_v) > 0 else bg_v
        boots.append(calc_med(ov_b, bv_b))
    return med0, float(np.nanstd(boots))


def run_check(label, dmg_cut=-0.45, vt_max=2.0, ruwe_cut=1.15):
    rv_bad = (wb["has_both_rv"] == 1) & (wb["drv"] > np.maximum(4.0 * wb["sig_drv"], 3.0))
    m_c = (
        (wb["isolated_pair"] == 1) & (wb["is_ms_both"] == 1) & (wb["nss_any"] == 0) &
        (wb["ruwe_max"] < ruwe_cut) & (wb["ipd_mp_max"] == 0) & (wb["rv_out_max"] < 0.5) &
        (wb["dmg_min"] > dmg_cut) & (wb["dplx_sigma"] < 2.5) & (wb["sig_v_tilde"] < 0.12) &
        (wb["s_au"] >= 300.0) & (wb["s_au"] <= 30000.0) & (wb["v_tilde"] < vt_max) & (~rv_bad)
    )
    m_bg = (
        (wb_bg["is_ms_both"] == 1) & (wb_bg["nss_any"] == 0) &
        (wb_bg["ruwe_max"] < ruwe_cut) & (wb_bg["ipd_mp_max"] == 0) &
        (wb_bg["dmg_min"] > dmg_cut) & (wb_bg["dplx_sigma"] < 2.5) & (wb_bg["sig_v_tilde"] < 0.12) &
        (wb_bg["s_au"] >= 300.0) & (wb_bg["s_au"] <= 30000.0) & (wb_bg["v_tilde"] < vt_max)
    )
    cl = wb[m_c].copy()
    bg = wb_bg[m_bg].copy()

    # Exact Keplerian MC matched to cl
    M_REP = 40
    sig_rep = np.repeat(cl["sig_v_tilde"].values, M_REP)
    lg_rep = np.repeat(cl["log_gN_a0"].values, M_REP)
    gn_rep = 10.0 ** lg_rep
    rng = np.random.default_rng(77)

    # Calibrate alpha_0 on high-acc anchor (log_gN_a0 >= 1.0)
    anc_obs = cl[cl["log_gN_a0"] >= 1.0]["v_tilde"].values
    vt_raw = wb11.simulate_kepler_vtilde(len(sig_rep), gamma_ecc=1.35, seed=202)
    vt_n0 = wb11.add_2d_pm_noise(vt_raw, sig_rep, rng)
    anc_mc = vt_n0[(lg_rep >= 1.0) & (vt_n0 < vt_max)]
    alpha_0 = np.median(anc_obs) / np.median(anc_mc)

    vt_newt = wb11.add_2d_pm_noise(vt_raw * alpha_0, sig_rep, rng)
    vt_aqual = wb11.add_2d_pm_noise(vt_raw * alpha_0 * wb11.aqual_velocity_boost(gn_rep, 1.8), sig_rep, rng)

    # Low-g (g_N < a_0) raw AND background-subtracted!
    lo_obs = cl[cl["log_gN_a0"] < 0.0]["v_tilde"].values
    lo_bg = bg[bg["log_gN_a0"] < 0.0]["v_tilde"].values
    lo_newt = vt_newt[(lg_rep < 0.0) & (vt_newt < vt_max)]
    lo_aqual = vt_aqual[(lg_rep < 0.0) & (vt_aqual < vt_max)]

    med_n = np.median(lo_newt)
    med_a = np.median(lo_aqual)
    med_raw, err_raw = bg_subtracted_median(lo_obs, np.array([]), bg_weight=0.0, n_boot=500)
    med_sub, err_sub = bg_subtracted_median(lo_obs, lo_bg, bg_weight=0.5, n_boot=500)

    r_raw, er_raw = med_raw / med_n, err_raw / med_n
    r_sub, er_sub = med_sub / med_n, err_sub / med_n
    r_aq = med_a / med_n

    # Also test deep low-g (g_N < 0.3 a_0)!
    dl_obs = cl[cl["log_gN_a0"] < -0.5]["v_tilde"].values
    dl_bg = bg[bg["log_gN_a0"] < -0.5]["v_tilde"].values
    dl_newt = vt_newt[(lg_rep < -0.5) & (vt_newt < vt_max)]
    dl_aqual = vt_aqual[(lg_rep < -0.5) & (vt_aqual < vt_max)]
    dmed_sub, derr_sub = bg_subtracted_median(dl_obs, dl_bg, bg_weight=0.5, n_boot=500)
    dr_sub, der_sub = dmed_sub / np.median(dl_newt), derr_sub / np.median(dl_newt)
    dr_aq = np.median(dl_aqual) / np.median(dl_newt)

    print(f"\n[{label}] N_tot={len(cl)}, N_low(g<a0)={len(lo_obs)} (est bg={len(lo_bg)/2:.1f})")
    print(f"  g_N < a_0      : Raw OBS/Newt = {r_raw:.4f}±{er_raw:.4f} | BG-SUB OBS/Newt = {r_sub:.4f}±{er_sub:.4f} "
          f"(vs Newton: {(r_sub-1)/er_sub:+.2f}σ | vs AQUAL {r_aq:.3f}: {(r_sub-r_aq)/er_sub:+.2f}σ)")
    print(f"  g_N < 0.3 a_0  : N={len(dl_obs)} (est bg={len(dl_bg)/2:.1f}) | BG-SUB OBS/Newt = {dr_sub:.4f}±{der_sub:.4f} "
          f"(vs Newton: {(dr_sub-1)/der_sub:+.2f}σ | vs AQUAL {dr_aq:.3f}: {(dr_sub-dr_aq)/der_sub:+.2f}σ)")

    return cl, bg, vt_newt, vt_aqual, lg_rep, alpha_0


print("=== SENSITIVITY & EMPIRICAL BACKGROUND-SUBTRACTION CHECK (GAIA DR4) ===")
cl1, bg1, vn1, va1, lg1, _ = run_check("Ultra-Clean (dMG>-0.45, v_t<2.5, RUWE<1.15)", dmg_cut=-0.45, vt_max=2.5, ruwe_cut=1.15)
cl2, bg2, vn2, va2, lg2, _ = run_check("Ultra-Clean (dMG>-0.45, v_t<2.0, RUWE<1.15)", dmg_cut=-0.45, vt_max=2.0, ruwe_cut=1.15)
cl3, bg3, vn3, va3, lg3, _ = run_check("PySR-Purified (dMG>-0.25, v_t<2.0, RUWE<1.15)", dmg_cut=-0.25, vt_max=2.0, ruwe_cut=1.15)
cl4, bg4, vn4, va4, lg4, _ = run_check("PySR-Purified Strict (dMG>-0.25, v_t<1.6, RUWE<1.12)", dmg_cut=-0.25, vt_max=1.6, ruwe_cut=1.12)

# Recompute full 8-bin background-subtracted profile for the PySR-Purified (dMG>-0.25, v_t<2.0) AND Ultra-Clean (dMG>-0.45, v_t<2.5)
print("\n=== FULL 8-BIN EMPIRICAL BACKGROUND-SUBTRACTED PROFILE (Ultra-Clean, v_t<2.5, dMG>-0.45) ===")
bins = [-1.5, -0.75, -0.35, 0.0, 0.3, 0.7, 1.2, 1.8, 2.6]
rows_sub = []
for i in range(len(bins) - 1):
    lo, hi = bins[i], bins[i + 1]
    ov = cl1[(cl1["log_gN_a0"] >= lo) & (cl1["log_gN_a0"] < hi)]["v_tilde"].values
    bv = bg1[(bg1["log_gN_a0"] >= lo) & (bg1["log_gN_a0"] < hi)]["v_tilde"].values
    nv = vn1[(lg1 >= lo) & (lg1 < hi) & (vn1 < 2.5)]
    av = va1[(lg1 >= lo) & (lg1 < hi) & (va1 < 2.5)]
    med_s, err_s = bg_subtracted_median(ov, bv, bg_weight=0.5, n_boot=500, seed=10+i)
    mn, ma = float(np.median(nv)), float(np.median(av))
    r_s, er_s = med_s / mn, err_s / mn
    r_a = ma / mn
    mlg = float(cl1[(cl1["log_gN_a0"] >= lo) & (cl1["log_gN_a0"] < hi)]["log_gN_a0"].median())
    print(f"  [{lo:+5.2f}, {hi:+5.2f}) | N={len(ov):4d} (bg={len(bv)/2:4.1f}) | BG-SUB OBS/Newt = {r_s:.4f} ± {er_s:.4f} | AQUAL/Newt = {r_a:.4f}")
    rows_sub.append(dict(lo=lo, hi=hi, med_log_gN_a0=mlg, n=len(ov), bg=len(bv)/2, ratio_sub=r_s, err_sub=er_s, ratio_aqual=r_a))

sdf = pd.DataFrame(rows_sub)
chi2_n = np.sum(((sdf["ratio_sub"] - 1.0) / sdf["err_sub"])**2)
chi2_a = np.sum(((sdf["ratio_sub"] - sdf["ratio_aqual"]) / sdf["err_sub"])**2)
print(f"\n  BG-SUBTRACTED 8-bin chi2: Pure Newton = {chi2_n:.2f}/8 | AQUAL-EFE = {chi2_a:.2f}/8 (Δchi2 = {chi2_a - chi2_n:+.2f}, ΔBIC = {chi2_a - chi2_n:+.2f}!)")
sdf.to_csv(os.path.join(OUT_DIR, "gaia_dr4_wb_bg_subtracted.csv"), index=False)
