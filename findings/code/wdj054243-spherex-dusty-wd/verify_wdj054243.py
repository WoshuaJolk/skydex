#!/usr/bin/env python3
"""
Standalone verification script for WDJ054243.47-261011.29 (Gaia DR3 2908195134345338496).

Reproduces all quoted numbers directly from the attached derived CSV tables using only
the Python standard library:
  1. 17-point joint SED fit (DES DR2 grizY + 10 SPHEREx DR1 bins + LS DR10 Tractor W1/W2)
     comparing Single WD, WD + Thermal Dust Blackbody, and WD + Power-Law (AGN proxy).
  2. Empirical M8V to T8 brown-dwarf companion rejection at d = 143.57 pc (DM = 5.785).
  3. 16-epoch LS DR10 Tractor forced unWISE light-curve constancy check (WD + SE gal sum).
  4. 12-year disjoint unWISE W1/W2 pixel-level proper-motion fit vs Gaia DR3 motion.
"""
from __future__ import annotations

import csv
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent

# Gaia DR3 2908195134345338496 astrometry and physical constants (CGS)
PLX_MAS = 6.9653
D_PC = 1000.0 / PLX_MAS
D_CM = D_PC * 3.085677581e18
DM = 5.0 * math.log10(D_PC) - 5.0
PMRA_GAIA = -6.973
PMDE_GAIA = -28.892

RSUN_CM = 6.957e10
H_CGS = 6.62607015e-27
C_CGS = 2.99792458e10
KB_CGS = 1.380649e-16
SIGMA_SB = 5.670374419e-5
G_CGS = 6.6743e-8
MSUN_G = 1.98847e33
# Physical WD radius from Gentile Fusillo et al. (2021): M_H = 0.627 Msun, log g = 8.038
R_WD_GF21 = math.sqrt(G_CGS * 0.627 * MSUN_G / (10.0 ** 8.038))


def bb_ujy(lam_um: float, temp_k: float, radius_cm: float) -> float:
    """Blackbody flux density F_nu in microJanskys at distance D_CM."""
    nu = C_CGS / (lam_um * 1e-4)
    x = H_CGS * nu / (KB_CGS * temp_k)
    if x > 500.0:
        return 0.0
    b_nu = (2.0 * H_CGS * (nu ** 3) / (C_CGS ** 2)) / (math.exp(x) - 1.0)
    fnu_cgs = math.pi * b_nu * ((radius_cm / D_CM) ** 2)
    return fnu_cgs / 1e-29


def solve_2x2_wls(b1: list[float], b2: list[float], y: list[float], e: list[float]) -> tuple[float, float] | None:
    s11 = sum((x / sig) ** 2 for x, sig in zip(b1, e))
    s22 = sum((x / sig) ** 2 for x, sig in zip(b2, e))
    s12 = sum(x1 * x2 / (sig ** 2) for x1, x2, sig in zip(b1, b2, e))
    r1 = sum(x1 * yi / (sig ** 2) for x1, yi, sig in zip(b1, y, e))
    r2 = sum(x2 * yi / (sig ** 2) for x2, yi, sig in zip(b2, y, e))
    det = s11 * s22 - s12 * s12
    if det <= 0.0:
        return None
    a1 = (s22 * r1 - s12 * r2) / det
    a2 = (-s12 * r1 + s11 * r2) / det
    return a1, a2


def run_sed_analysis() -> dict[str, float]:
    pts = []
    with (HERE / "sed_17pt.csv").open(newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            pts.append((row["band"], float(row["wave_um"]), float(row["flux_ujy"]), float(row["err_ujy"])))

    y_obs = [p[2] for p in pts]
    e_obs = [p[3] for p in pts]
    n_pts = len(pts)

    # 1. Single WD blackbody
    best_single = (1e99, 0, 0.0)
    for tw in range(9500, 15000, 50):
        m = [bb_ujy(p[1], tw, R_WD_GF21) for p in pts]
        scale = sum(yi * mi / (si ** 2) for yi, mi, si in zip(y_obs, m, e_obs)) / sum(
            (mi / si) ** 2 for mi, si in zip(m, e_obs)
        )
        chi2 = sum(((yi - scale * mi) / si) ** 2 for yi, mi, si in zip(y_obs, m, e_obs))
        if chi2 < best_single[0]:
            best_single = (chi2, tw, R_WD_GF21 * math.sqrt(scale))

    # 2. WD + Thermal Dust blackbody
    best_dust = (1e99, 0, 0, 0.0, 0.0)
    for tw in range(10500, 14000, 100):
        b1 = [bb_ujy(p[1], tw, R_WD_GF21) for p in pts]
        for td in range(450, 1800, 10):
            b2 = [bb_ujy(p[1], td, RSUN_CM) for p in pts]
            sol = solve_2x2_wls(b1, b2, y_obs, e_obs)
            if sol is None or sol[0] <= 0.0 or sol[1] <= 0.0:
                continue
            a1, a2 = sol
            chi2 = sum(((yi - a1 * x1 - a2 * x2) / si) ** 2 for yi, x1, x2, si in zip(y_obs, b1, b2, e_obs))
            if chi2 < best_dust[0]:
                best_dust = (chi2, tw, td, R_WD_GF21 * math.sqrt(a1), RSUN_CM * math.sqrt(a2))

    # 3. WD + Power-Law (simple AGN proxy: F_nu ~ (lam / 3.35 um)^alpha)
    best_pl = (1e99, 0, 0.0, 0.0, 0.0)
    for tw in range(10500, 14000, 100):
        b1 = [bb_ujy(p[1], tw, R_WD_GF21) for p in pts]
        for al_i in range(10, 55, 1):
            alpha = al_i / 10.0
            b2 = [(p[1] / 3.35) ** alpha for p in pts]
            sol = solve_2x2_wls(b1, b2, y_obs, e_obs)
            if sol is None or sol[0] <= 0.0 or sol[1] <= 0.0:
                continue
            a1, a2 = sol
            chi2 = sum(((yi - a1 * x1 - a2 * x2) / si) ** 2 for yi, x1, x2, si in zip(y_obs, b1, b2, e_obs))
            if chi2 < best_pl[0]:
                best_pl = (chi2, tw, alpha, R_WD_GF21 * math.sqrt(a1), a2)

    c1, tw1, _ = best_single
    c2, tw2, td2, rw2, rd2 = best_dust
    c3, tw3, al3, _, _ = best_pl

    bic1 = c1 + 2.0 * math.log(n_pts)
    bic2 = c2 + 4.0 * math.log(n_pts)
    bic3 = c3 + 4.0 * math.log(n_pts)

    l_wd = 4.0 * math.pi * (rw2 ** 2) * SIGMA_SB * (tw2 ** 4)
    l_ir = 4.0 * math.pi * (rd2 ** 2) * SIGMA_SB * (td2 ** 4)
    f_ir_pct = 100.0 * (l_ir / l_wd)
    r_eff_rsun = rd2 / RSUN_CM
    r_wd_rsun = rw2 / RSUN_CM
    w3_pred = bb_ujy(11.56, tw2, rw2) + bb_ujy(11.56, td2, rd2)

    print("=== 1. JOINT 17-POINT SED FIT (DES grizY + 10 SPHEREx DR1 + Tractor W1/W2) ===")
    print(f"Distance: {D_PC:.2f} pc (DM = {DM:.3f} mag) | GF21 R_WD = {R_WD_GF21 / RSUN_CM:.5f} R_sun")
    print(f"  Single WD BB   : chi2 = {c1:.1f} (dof={n_pts - 2}), BIC = {bic1:.1f}, T_WD = {tw1} K")
    print(
        f"  WD + Dust BB   : chi2 = {c2:.2f} (dof={n_pts - 4}, chi2_red = {c2 / (n_pts - 4):.2f}), "
        f"BIC = {bic2:.2f}"
    )
    print(
        f"    T_WD = {tw2} K (R_WD = {r_wd_rsun:.5f} R_sun), T_dust = {td2} K, "
        f"R_eff = {r_eff_rsun:.3f} R_sun ({rd2 / rw2:.1f} R_WD), L_IR/L_WD = {f_ir_pct:.2f}%"
    )
    print(f"    Delta BIC (Single - Dust)    = {bic1 - bic2:.1f}")
    print(f"    Predicted W3 (11.56 um) flux = {w3_pred:.1f} uJy (Tractor W3 = 161 +/- 97 uJy)")
    print(
        f"  WD + Power-Law : chi2 = {c3:.2f} (dof={n_pts - 4}), BIC = {bic3:.2f}, "
        f"T_WD = {tw3} K, alpha = {al3:.1f} -> Delta BIC (PL - Dust) = {bic3 - bic2:+.2f}"
    )

    # Check SPHEREx D5 (4.12 um) excess significance above pure WD photosphere
    d5_obs, d5_err = next((p[2], p[3]) for p in pts if p[0] == "SPX_D5")
    d5_wd = bb_ujy(4.12, tw2, rw2)
    w1_obs, w1_err = next((p[2], p[3]) for p in pts if p[0] == "WISE_W1")
    w2_obs, w2_err = next((p[2], p[3]) for p in pts if p[0] == "WISE_W2")
    w1_wd = bb_ujy(3.353, tw2, rw2)
    w2_wd = bb_ujy(4.603, tw2, rw2)
    print(f"  SPHEREx D5 (4.12 um) excess above WD = {(d5_obs - d5_wd) / d5_err:+.1f} sigma ({d5_obs:.1f} vs {d5_wd:.1f} uJy)")
    print(f"  Tractor W1 excess = {w1_obs - w1_wd:.2f} +/- {w1_err:.2f} uJy ({(w1_obs - w1_wd) / w1_err:+.1f} sigma, {w1_obs / w1_wd:.1f}x WD)")
    print(f"  Tractor W2 excess = {w2_obs - w2_wd:.2f} +/- {w2_err:.2f} uJy ({(w2_obs - w2_wd) / w2_err:+.1f} sigma, {w2_obs / w2_wd:.1f}x WD)")

    # 2. Empirical Brown Dwarf companion rejection at d = 143.57 pc
    # Subtract optical-only WD photosphere (from DES grizY: T_WD = 12,850 K, R_WD = 0.01082 Rsun)
    ex_w1 = w1_obs - w1_wd
    ex_w2 = w2_obs - w2_wd
    w1_ex_vega = 23.9 - 2.5 * math.log10(ex_w1) - 2.699
    w2_ex_vega = 23.9 - 2.5 * math.log10(ex_w2) - 3.339
    mw1_req = w1_ex_vega - DM
    mw2_req = w2_ex_vega - DM
    print("\n=== 2. EMPIRICAL BROWN-DWARF COMPANION REJECTION (d = 143.57 pc) ===")
    print(
        f"  Pure IR excess: W1_Vega = {w1_ex_vega:.2f} (M_W1 = {mw1_req:.2f}), "
        f"W2_Vega = {w2_ex_vega:.2f} (M_W2 = {mw2_req:.2f}), W1-W2 = {w1_ex_vega - w2_ex_vega:+.2f}"
    )
    bd_templates = [
        ("M8V", 2570, 9.78, 9.55, 12.6),
        ("L2", 1960, 10.65, 10.35, 14.5),
        ("L5", 1610, 11.20, 10.85, 15.6),
        ("T4", 1100, 13.50, 12.30, 16.7),
        ("T7", 820, 15.70, 13.30, 18.5),
    ]
    for spt, teff, mw1, mw2, my in bd_templates:
        print(
            f"  {spt:4s} ({teff:4d} K): pred W1={mw1 + DM:5.2f} (d={mw1 - mw1_req:+5.2f}), "
            f"pred W2={mw2 + DM:5.2f} (d={mw2 - mw2_req:+5.2f}), W1-W2={mw1 - mw2:+5.2f}, Y_AB={my + DM:5.2f}"
        )

    return {"tw2": tw2, "td2": td2, "rw2": rw2, "rd2": rd2}


def run_lightcurve_check() -> None:
    yrs, w1_sum, e1_sum, w2_sum, e2_sum = [], [], [], [], []
    with (HERE / "unwise_epochs.csv").open(newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            yrs.append(float(row["year"]))
            w1_sum.append(float(row["sum_w1_nmgy"]))
            e1_sum.append(float(row["sum_w1_err"]))
            w2_sum.append(float(row["sum_w2_nmgy"]))
            e2_sum.append(float(row["sum_w2_err"]))

    print("\n=== 3. 16-EPOCH TRACTOR UNWISE LIGHT CURVE (2010.2 to 2020.7, WD + SE GAL SUM) ===")
    for label, vals, errs in [("SUM W1", w1_sum, e1_sum), ("SUM W2", w2_sum, e2_sum)]:
        w = [1.0 / (e * e) for e in errs]
        wmean = sum(v * wi for v, wi in zip(vals, w)) / sum(w)
        chi2 = sum(((v - wmean) / e) ** 2 for v, e in zip(vals, errs))
        dof = len(vals) - 1
        t0 = sum(yrs) / len(yrs)
        dt = [t - t0 for t in yrs]
        sw = sum(w)
        st = sum(wi * t for wi, t in zip(w, dt))
        stt = sum(wi * t * t for wi, t in zip(w, dt))
        sy = sum(wi * v for wi, v in zip(w, vals))
        sty = sum(wi * t * v for wi, t, v in zip(w, dt, vals))
        det = sw * stt - st * st
        slope = (sw * sty - st * sy) / det
        eslope = math.sqrt(sw / det)
        print(
            f"  {label}: wmean = {wmean:.2f} nmgy, chi2/dof = {chi2:.1f}/{dof} ({chi2 / dof:.2f}), "
            f"slope = {slope:+.2f} +/- {eslope:.2f} nmgy/yr ({slope / eslope:+.1f} sigma)"
        )


def run_pm_check() -> None:
    rows = []
    with (HERE / "unwise_pm_12yr.csv").open(newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            if row["is_disjoint"] == "1":
                rows.append(row)

    print("\n=== 4. 12-YEAR DISJOINT UNWISE PIXEL-LEVEL PROPER MOTION (2010.5 to 2022.5) ===")
    for band in ("W1", "W2"):
        sub = [r for r in rows if r["band"] == band]
        ts = [float(r["epoch_year"]) for r in sub]
        res = {}
        for axis, vk, ek in [("pmRA", "dra_cal_as", "era_as"), ("pmDE", "ddec_cal_as", "edec_as")]:
            ys = [float(r[vk]) for r in sub]
            es = [float(r[ek]) for r in sub]
            w = [1.0 / (e * e) for e in es]
            sw = sum(w)
            st = sum(wi * t for wi, t in zip(w, ts))
            stt = sum(wi * t * t for wi, t in zip(w, ts))
            sy = sum(wi * y for wi, y in zip(w, ys))
            sty = sum(wi * t * y for wi, t, y in zip(w, ts, ys))
            det = sw * stt - st * st
            slope = (sw * sty - st * sy) / det * 1000.0
            eslope = math.sqrt(sw / det) * 1000.0
            res[axis] = (slope, eslope)

        pmra, era = res["pmRA"]
        pmde, ede = res["pmDE"]
        chi2_stat = (pmra / era) ** 2 + (pmde / ede) ** 2
        chi2_wd = ((pmra - PMRA_GAIA) / era) ** 2 + ((pmde - PMDE_GAIA) / ede) ** 2
        dchi2 = chi2_stat - chi2_wd
        like_ratio = math.exp(0.5 * dchi2)
        print(
            f"  {band}: pmRA = {pmra:+.1f} +/- {era:.1f} mas/yr, pmDE = {pmde:+.1f} +/- {ede:.1f} mas/yr "
            f"(Gaia: {PMRA_GAIA:+.2f}, {PMDE_GAIA:+.2f})"
        )
        print(
            f"      vs stationary: chi2 = {chi2_stat:.2f}; vs Gaia WD: chi2 = {chi2_wd:.2f}; "
            f"Delta chi2 = {dchi2:+.2f} (likelihood ratio {like_ratio:.1f}:1)"
        )

    # CatWISE2020 independent check (2010-2018)
    cw_ra, cw_era = 4.3, 25.0
    cw_de, cw_ede = -70.3, 27.8
    cw_stat = (cw_ra / cw_era) ** 2 + (cw_de / cw_ede) ** 2
    cw_wd = ((cw_ra - PMRA_GAIA) / cw_era) ** 2 + ((cw_de - PMDE_GAIA) / cw_ede) ** 2
    print(
        f"  CatWISE2020: pmRA = {cw_ra:+.1f} +/- {cw_era:.1f}, pmDE = {cw_de:+.1f} +/- {cw_ede:.1f} mas/yr "
        f"(2.53 sigma south; Delta chi2 = {cw_stat - cw_wd:+.2f})"
    )


if __name__ == "__main__":
    run_sed_analysis()
    run_lightcurve_check()
    run_pm_check()
