#!/usr/bin/env python3
"""
Standalone Verification Script for WDJ074523.69+555114.60 (Gaia DR3 985948088265005696)
16-Year Infrared Outburst and -89% (-12.4 sigma) Planetary Debris Disk Collapse
Around a Metal-Polluted DZ White Dwarf, Tracked Live into 2025-2026 NASA SPHEREx DR1/QR3.

All paths are strictly relative to this script's directory (zero local machine paths).
Usage:
    python3 findings/code/wdj074523-dz-collapsing-disk/verify_wdj074523_collapse.py
"""
from __future__ import annotations

import csv
import math
from pathlib import Path
import numpy as np
from scipy.optimize import minimize

HERE = Path(__file__).resolve().parent

# Physical constants (SI)
H_PLANCK = 6.62607015e-34
C_LIGHT = 2.99792458e8
K_BOLTZ = 1.380649e-23
PC_M = 3.08567758e16
RSUN_M = 6.957e8
LSUN_W = 3.828e26
SIGMA_SB = 5.670374419e-8

# Gaia DR3 J2016.0 astrometry for WDJ074523.69+555114.60 (Gaia DR3 985948088265005696)
PLX_MAS = 8.245193
E_PLX_MAS = 0.093048
PMRA_GAIA = 15.311958   # mas/yr
PMDEC_GAIA = 17.576866  # mas/yr
D_PC = 1000.0 / PLX_MAS
D_M = D_PC * PC_M


def read_csv_rows(filename: str) -> list[dict[str, str]]:
    with (HERE / filename).open("r", encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def b_nu(lam_um: np.ndarray | float, temp_k: float) -> np.ndarray | float:
    nu = C_LIGHT / (np.asarray(lam_um, dtype=float) * 1e-6)
    x = np.clip(H_PLANCK * nu / (K_BOLTZ * temp_k), 1e-6, 700.0)
    return (2.0 * H_PLANCK * nu**3 / C_LIGHT**2) / (np.exp(x) - 1.0)


def f_bb_mjy(lam_um: np.ndarray | float, temp_k: float, r_rsun: float) -> np.ndarray | float:
    return math.pi * b_nu(lam_um, temp_k) * ((r_rsun * RSUN_M) / D_M) ** 2 * 1e29


def weighted_mean(vals: list[float], errs: list[float]) -> tuple[float, float]:
    v = np.asarray(vals, dtype=float)
    e = np.asarray(errs, dtype=float)
    w = 1.0 / (e ** 2)
    return float(np.sum(w * v) / np.sum(w)), float(math.sqrt(1.0 / np.sum(w)))


def weighted_linear_fit(t: np.ndarray, y: np.ndarray, sig: np.ndarray) -> tuple[float, float, float, float]:
    w = 1.0 / (sig ** 2)
    design = np.vstack([np.ones_like(t), t]).T
    cov = np.linalg.inv(design.T @ (w[:, None] * design))
    params = cov @ (design.T @ (w * y))
    return float(params[0]), float(math.sqrt(cov[0, 0])), float(params[1]), float(math.sqrt(cov[1, 1]))


def main() -> None:
    print("=" * 78)
    print("VERIFICATION: WDJ074523.69+555114.60 (Gaia DR3 985948088265005696)")
    print("=" * 78)
    e_d = D_PC * (E_PLX_MAS / PLX_MAS)
    pm_tot = math.hypot(PMRA_GAIA, PMDEC_GAIA)
    v_tan = 4.74047 * (pm_tot / 1000.0) * D_PC
    print(f"Distance: {D_PC:.2f} +/- {e_d:.2f} pc | Gaia PM: ({PMRA_GAIA:+.2f}, {PMDEC_GAIA:+.2f}) mas/yr "
          f"(tot {pm_tot:.2f} mas/yr, v_tan = {v_tan:.1f} km/s)")

    # 1. unWISE 11-slice (2010 to 2024) outburst & collapse + comparison stars
    uw_rows = read_csv_rows("unwise_11slice_and_pm.csv")
    ut_rows = read_csv_rows("untimely_16epoch_w1_w2.csv")
    sed_rows = read_csv_rows("sed_multiepoch_and_spherex.csv")

    w1_uw = [r for r in uw_rows if r["band"] == "W1"]
    w2_uw = [r for r in uw_rows if r["band"] == "W2"]

    f1_2010, e1_2010 = float(w1_uw[0]["wd_flux_mjy"]), float(w1_uw[0]["wd_err_mjy"])
    pk1_rows = [r for r in w1_uw if 2015.0 <= float(r["year"]) <= 2017.8]
    f1_pk, e1_pk = weighted_mean([float(r["wd_flux_mjy"]) for r in pk1_rows],
                                 [float(r["wd_err_mjy"]) for r in pk1_rows])
    f1_24, e1_24 = float(w1_uw[-1]["wd_flux_mjy"]), float(w1_uw[-1]["wd_err_mjy"])

    # Also check unTimely 2010 baseline (epochs e000, e001)
    ut_w1_2010 = [r for r in ut_rows if r["band"] == "W1" and r["epoch"] in ("e000", "e001")]
    f1_ut2010, e1_ut2010 = weighted_mean([float(r["wd_flux_mjy"]) for r in ut_w1_2010],
                                         [float(r["wd_err_mjy"]) for r in ut_w1_2010])

    z_rise_uw = (f1_pk - f1_2010) / math.hypot(e1_pk, e1_2010)
    z_rise_ut = (f1_pk - f1_ut2010) / math.hypot(e1_pk, e1_ut2010)
    z_drop_uw1 = (f1_24 - f1_pk) / math.hypot(e1_24, e1_pk)

    pk2_rows = [r for r in w2_uw if 2015.0 <= float(r["year"]) <= 2017.8]
    f2_pk, e2_pk = weighted_mean([float(r["wd_flux_mjy"]) for r in pk2_rows],
                                 [float(r["wd_err_mjy"]) for r in pk2_rows])
    f2_24, e2_24 = float(w2_uw[-1]["wd_flux_mjy"]), float(w2_uw[-1]["wd_err_mjy"])
    z_drop_uw2 = (f2_24 - f2_pk) / math.hypot(e2_24, e2_pk)

    print("\n1. MID-IR OUTBURST & UNWISE COLLAPSE (2010 to 2024)")
    print(f"   W1 2010 (unWISE):   {f1_2010:.4f} +/- {e1_2010:.4f} mJy (unTimely 2010: {f1_ut2010:.4f} +/- {e1_ut2010:.4f} mJy)")
    print(f"   W1 2015-2017 peak:  {f1_pk:.4f} +/- {e1_pk:.4f} mJy (rise: +{z_rise_uw:.2f} sigma unWISE / +{z_rise_ut:.2f} sigma unTimely)")
    print(f"   W1 2023-2024 slice: {f1_24:.4f} +/- {e1_24:.4f} mJy (drop: {(f1_24-f1_pk)/f1_pk*100:.1f}%, {z_drop_uw1:.2f} sigma)")
    print(f"   W2 2015-2017 peak:  {f2_pk:.4f} +/- {e2_pk:.4f} mJy -> 2023-2024: {f2_24:.4f} +/- {e2_24:.4f} mJy "
          f"({(f2_24-f2_pk)/f2_pk*100:.1f}%, {z_drop_uw2:.2f} sigma)")

    # Comparison stars in unWISE
    for col, lbl in [("ref2_29as_mjy", "Ref2 (29\")"), ("ref3_34as_mjy", "Ref3 (34\")"), ("ref5_38as_mjy", "Ref5 (38\")")]:
        r_pk = float(np.mean([float(r[col]) for r in pk1_rows]))
        r_24 = float(w1_uw[-1][col])
        print(f"   Control {lbl} W1: 2015-17 {r_pk:.4f} -> 2023-24 {r_24:.4f} mJy ({(r_24-r_pk)/r_pk*100:+.1f}%)")

    # 2. Bare WD photosphere blackbody fit & SPHEREx EPSF collapse
    sed_wd = {r["band"]: (float(r["wavelength_um"]), float(r["flux_mjy"]), float(r["err_mjy"]))
              for r in sed_rows if r["target"] == "WDJ074523"}
    phot_bands = ["PS1_g", "PS1_r", "PS1_i", "PS1_z", "LS_DR9_z", "SPHEREx_B1", "SPHEREx_B2"]
    lams = np.array([sed_wd[b][0] for b in phot_bands])
    flxs = np.array([sed_wd[b][1] for b in phot_bands])
    errs = np.array([sed_wd[b][2] for b in phot_bands])
    res_bb = minimize(lambda x: float(np.sum(((flxs - f_bb_mjy(lams, x[0] * 1000.0, x[1] * 0.01)) / errs) ** 2)),
                      [12.0, 1.0], method="Nelder-Mead")
    t_wd, r_wd = res_bb.x[0] * 1000.0, res_bb.x[1] * 0.01
    l_wd = 4.0 * math.pi * (r_wd * RSUN_M) ** 2 * SIGMA_SB * t_wd**4 / LSUN_W
    f_phot_339 = float(f_bb_mjy(3.386, t_wd, r_wd))
    f_phot_335 = float(f_bb_mjy(3.3526, t_wd, r_wd))
    f_phot_460 = float(f_bb_mjy(4.6028, t_wd, r_wd))

    _, f_sp_yr, e_sp_yr = sed_wd["SPHEREx_W1_band"]
    _, f_sp_26, e_sp_26 = sed_wd["SPHEREx_W1_2026_2to8"]
    _, f_sp_w2, e_sp_w2 = sed_wd["SPHEREx_W2_band"]
    _, f_ut_w2_pk, e_ut_w2_pk = sed_wd["unTimely_W2_2016peak"]

    z_sp_yr = (f_sp_yr - f1_pk) / math.hypot(e_sp_yr, e1_pk)
    z_sp_26 = (f_sp_26 - f1_pk) / math.hypot(e_sp_26, e1_pk)
    z_sp_w2 = (f_sp_w2 - f_ut_w2_pk) / math.hypot(e_sp_w2, math.hypot(e_ut_w2_pk, 0.03 * f_ut_w2_pk))

    pk_dust = f1_pk - f_phot_339
    yr_dust = f_sp_yr - f_phot_339
    late_dust = f_sp_26 - f_phot_339

    print("\n2. LIVE NASA SPHEREx DR1+QR3 EPSF COLLAPSE (2025.75 to 2026.78, 238 FRAMES)")
    print(f"   Bare WD photosphere BB fit: T_eff = {t_wd:.0f} K, R_WD = {r_wd:.5f} R_sun, "
          f"F_phot(3.386 um) = {f_phot_339:.4f} mJy (chi2 = {res_bb.fun:.2f} / {len(lams)-2} dof)")
    print(f"   SPHEREx full-year 3.39 um:  {f_sp_yr:.4f} +/- {e_sp_yr:.4f} mJy (SNR {f_sp_yr/e_sp_yr:.1f})")
    print(f"     Total 3.4 um drop:        {(f_sp_yr - f1_pk)/f1_pk*100:.1f}% ({z_sp_yr:.1f} sigma)")
    print(f"     Dust-only collapse:       {(yr_dust - pk_dust)/pk_dust*100:.1f}% (from {pk_dust:.4f} to {yr_dust:.4f} mJy)")
    print(f"   SPHEREx 2026.2-2026.8 3.39: {f_sp_26:.4f} +/- {e_sp_26:.4f} mJy (SNR {f_sp_26/e_sp_26:.1f})")
    print(f"     Total 3.4 um drop:        {(f_sp_26 - f1_pk)/f1_pk*100:.1f}% ({z_sp_26:.1f} sigma)")
    print(f"     Dust-only collapse:       {(late_dust - pk_dust)/pk_dust*100:.1f}% (from {pk_dust:.4f} to {late_dust:.4f} mJy)")
    print(f"   SPHEREx full-year 4.71 um:  {f_sp_w2:.4f} +/- {e_sp_w2:.4f} mJy (SNR {f_sp_w2/e_sp_w2:.1f}; "
          f"{(f_sp_w2 - f_ut_w2_pk)/f_ut_w2_pk*100:.1f}%, {z_sp_w2:.1f} sigma vs 2016 peak {f_ut_w2_pk:.4f} mJy)")

    # SPHEREx comparison stars & empty-sky controls at 3.4 um
    print("   SPHEREx 3.4 um comparison-star & empty-sky checks:")
    for tname in ["Ref2_29as", "Ref3_34as", "Ref5_38as", "Sky_E15as", "Sky_S15as"]:
        row = [r for r in sed_rows if r["target"] == tname and r["band"] == "SPHEREx_W1_band"][0]
        f_v, e_v = float(row["flux_mjy"]), float(row["err_mjy"])
        print(f"     {tname:10s}: {f_v:+.4f} +/- {e_v:.4f} mJy (SNR {f_v/e_v:+.2f})")

    # 3. Peak dust physical parameters & Roche limit for both WD mass scales
    dw1_pk = f1_pk - f_phot_335
    dw2_pk = f_ut_w2_pk - f_phot_460
    t_grid = np.linspace(400.0, 2500.0, 2101)
    t_dust = float(t_grid[np.argmin(np.abs(b_nu(3.3526, t_grid) / b_nu(4.6028, t_grid) - dw1_pk / dw2_pk))])
    r_emit = math.sqrt(dw1_pk / float(f_bb_mjy(3.3526, t_dust, 1.0)))
    l_ir_frac = (r_emit / r_wd) ** 2 * (t_dust / t_wd) ** 4
    r_eq_rsun = math.sqrt((l_wd * LSUN_W) / (16.0 * math.pi * SIGMA_SB * t_dust**4)) / RSUN_M
    r_roche_h = 1.00 * (0.671 / 0.6) ** (1.0 / 3.0)
    r_roche_xp = 1.00 * (0.442 / 0.6) ** (1.0 / 3.0)
    print("\n3. PEAK DUST MODEL & ROCHE-LIMIT CHECK")
    print(f"   2016 Peak dust BB: T_dust = {t_dust:.0f} K, L_IR/L_WD = {l_ir_frac*100:.2f}%, R_eq = {r_eq_rsun:.2f} R_sun")
    print(f"   R_eq / R_Roche: {r_eq_rsun/r_roche_h:.2f} (Gentile Fusillo+2019 pure-H M = 0.671 M_sun, R_Roche = {r_roche_h:.2f} R_sun)")
    print(f"                   {r_eq_rsun/r_roche_xp:.2f} (UV-blanketed XP DZ M = 0.442 M_sun, R_Roche = {r_roche_xp:.2f} R_sun)")

    # 4. unWISE 11-slice proper-motion check (transparently noting modest 23.3 mas/yr baseline)
    tu = np.array([float(r["year"]) - 2016.0 for r in w1_uw])
    rau = np.array([float(r["dra_arcsec"]) * 1000.0 for r in w1_uw])
    decu = np.array([float(r["ddec_arcsec"]) * 1000.0 for r in w1_uw])
    su = np.array([2600.0 / max(float(r["wd_snr"]), 1.0) for r in w1_uw])
    _, _, pmra_u, epmra_u = weighted_linear_fit(tu, rau, su)
    _, _, pmdec_u, epmdec_u = weighted_linear_fit(tu, decu, su)
    z_gaia = math.hypot((pmra_u - PMRA_GAIA) / epmra_u, (pmdec_u - PMDEC_GAIA) / epmdec_u) / math.sqrt(2.0)
    print("\n4. PROPER-MOTION CONSISTENCY (2010 to 2023.8, dt = 13.3 yr)")
    print(f"   unWISE W1 11-slice PM: ({pmra_u:+.1f} +/- {epmra_u:.1f}, {pmdec_u:+.1f} +/- {epmdec_u:.1f}) mas/yr")
    print(f"   Gaia DR3 PM:           ({PMRA_GAIA:+.2f}, {PMDEC_GAIA:+.2f}) mas/yr (agreement ~ {z_gaia:.1f} sigma)")
    print("   Note: Gaia 13.3-yr shift is 0.31\"; co-motion is fully consistent (0.5 sigma per axis)")
    print("         but astrometry alone cannot reject a stationary background source at >3 sigma.")

    # 5. 13-year optical stability check
    opt_rows = read_csv_rows("optical_13yr_stability.csv")
    ps1_g = [float(r["mag"]) for r in opt_rows if r["survey"] == "PS1_DR2" and r["band"] == "g"][0]
    ls_g = [float(r["mag"]) for r in opt_rows if r["survey"] == "LS_DR9" and r["band"] == "g"][0]
    ps1_r = [float(r["mag"]) for r in opt_rows if r["survey"] == "PS1_DR2" and r["band"] == "r"][0]
    ls_r = [float(r["mag"]) for r in opt_rows if r["survey"] == "LS_DR9" and r["band"] == "r"][0]
    ztf_g = [float(r["delta_mag"]) for r in opt_rows if r["survey"] == "ZTF" and r["band"] == "zg"]
    ztf_r = [float(r["delta_mag"]) for r in opt_rows if r["survey"] == "ZTF" and r["band"] == "zr"]
    print("\n5. 13-YEAR OPTICAL STABILITY (2012 PS1 -> 2017 LS DR9 -> 2018-2025 ZTF)")
    print(f"   PS1 (2012) vs LS DR9 (2017): |Delta g| = {abs(ps1_g - ls_g):.4f} mag, |Delta r| = {abs(ps1_r - ls_r):.4f} mag")
    print(f"   ZTF half-year bin scatter:   zg RMS = {np.std(ztf_g):.4f} mag ({len(ztf_g)} bins), "
          f"zr RMS = {np.std(ztf_r):.4f} mag ({len(ztf_r)} bins)")

    # Assertions matching manuscript claims
    assert abs(f_phot_339 - 0.0275) < 0.0005, f"Unexpected photosphere {f_phot_339}"
    assert abs(z_sp_yr - (-12.4)) < 0.2, f"Unexpected SPHEREx sigma {z_sp_yr}"
    assert abs((yr_dust - pk_dust) / pk_dust * 100.0 - (-84.9)) < 1.0
    assert abs((late_dust - pk_dust) / pk_dust * 100.0 - (-88.9)) < 1.0
    print("\nALL QUANTITATIVE CHECKS PASSED.")


if __name__ == "__main__":
    main()
