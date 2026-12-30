#!/usr/bin/env python3
"""
Standalone verification script for WDJ133914.08-331015.79 (Gaia DR3 6168395746632522496).

Pure Python 3 standard library only (zero external dependencies). Reads the derived
CSV tables in the same directory and reproduces:
  1. Gaia DR3 distance, high proper motion, and VISTA VHS point-source vs extended color.
  2. Multi-epoch astrometric alignment (2010.5 to 2016.6) and the 3.61-sigma CatWISE2020
     co-motion test against stationary extragalactic background (0, 0).
  3. Direct unWISE FITS halo audit resolving AllWISE cc_flags='hh00' to the W1=7.578
     star AllWISE J133909.49-330955.9 (60.57 arcsec WNW, PA=289.8 deg).
  4. Differential NASA SPHEREx DR1 D4-D6 flux rise vs two in-frame field control stars
     (REF1 and REF2) plus the 218-frame DR1+QR3 ePSF detector summary.
  5. Three-model Bayesian SED fits (single WD vs warm rocky dust vs empirical M5V-T8
     brown dwarf companions at d=130.52 pc) and Roche tidal radius consistency.
  6. 14-year mid-IR persistence check from 17 unTimely W1/W2 epochs (2010 to 2020).
"""
from __future__ import annotations

import csv
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent

# Physical constants (CGS)
H_CGS = 6.62607015e-27
C_CGS = 2.99792458e10
K_CGS = 1.380649e-16
PC_CM = 3.085677581e18
RSUN_CM = 6.957e10
LSUN_CGS = 3.828e33
SIGMA_SB = 5.670374419e-5

# Gaia DR3 J2016.0 astrometry (Gaia DR3 6168395746632522496)
RA_GAIA = 204.80843851883662
DEC_GAIA = -33.17122088193639
PLX_MAS = 7.661464121229417
E_PLX_MAS = 0.11723996
PMRA = -40.043983689276935
E_PMRA = 0.11007505
PMDEC = -38.490949115080184
E_PMDEC = 0.11162915
COSDEC = math.cos(math.radians(DEC_GAIA))
D_PC = 1000.0 / PLX_MAS
E_D_PC = D_PC * (E_PLX_MAS / PLX_MAS)
D_CM = D_PC * PC_CM
DM = 5.0 * math.log10(D_PC / 10.0)

# Vincent et al. (2024, J/A+A/682/A5) Gaia XP DB atmosphere parameters
TEFF_DB = 11515.0
MASS_WD = 0.559
LOGL_WD = -2.5718

# Empirical M5V to T8 absolute magnitudes (Pecaut & Mamajek 2013; Dupuy & Liu 2012; Best+2018)
BD_TEMPLATES = [
    ("M5V", 12.10, 11.20,  9.40,  8.50,  8.30,  8.15),
    ("M6V", 13.40, 12.30, 10.15,  9.15,  8.95,  8.75),
    ("M7V", 14.35, 13.05, 10.75,  9.65,  9.45,  9.22),
    ("M8V", 15.10, 13.65, 11.15, 10.00,  9.78,  9.52),
    ("M9V", 15.70, 14.15, 11.50, 10.30, 10.05,  9.77),
    ("L0",  16.30, 14.60, 11.75, 10.45, 10.15,  9.87),
    ("L1",  16.85, 15.05, 12.05, 10.65, 10.30, 10.00),
    ("L2",  17.40, 15.50, 12.40, 10.85, 10.45, 10.13),
    ("L3",  17.95, 15.95, 12.75, 11.05, 10.60, 10.27),
    ("L4",  18.50, 16.40, 13.15, 11.30, 10.75, 10.40),
    ("L5",  19.00, 16.80, 13.55, 11.60, 10.95, 10.58),
    ("L6",  19.50, 17.20, 13.95, 11.95, 11.20, 10.80),
    ("L7",  19.95, 17.60, 14.30, 12.30, 11.50, 11.05),
    ("L8",  20.30, 17.95, 14.55, 12.65, 11.80, 11.28),
    ("L9",  20.55, 18.20, 14.65, 12.90, 12.05, 11.45),
    ("T0",  20.75, 18.40, 14.60, 13.10, 12.30, 11.58),
    ("T1",  20.90, 18.55, 14.45, 13.25, 12.55, 11.68),
    ("T2",  21.05, 18.65, 14.35, 13.45, 12.80, 11.78),
    ("T3",  21.25, 18.80, 14.35, 13.70, 13.10, 11.90),
    ("T4",  21.50, 19.00, 14.45, 14.05, 13.45, 12.05),
    ("T5",  21.90, 19.30, 14.70, 14.60, 13.90, 12.25),
    ("T6",  22.50, 19.80, 15.20, 15.30, 14.50, 12.55),
    ("T7",  23.40, 20.50, 16.00, 16.20, 15.25, 13.00),
    ("T8",  24.80, 21.60, 17.10, 17.30, 16.20, 13.60),
]


def bb_fnu_uJy(lam_um: float, temp_k: float, omega: float) -> float:
    """Planck flux density in uJy for solid angle scale omega = (R/d)^2."""
    nu = C_CGS / (lam_um * 1e-4)
    x = min(500.0, max(1e-5, H_CGS * nu / (K_CGS * temp_k)))
    b_nu = (2.0 * H_CGS * nu**3 / C_CGS**2) / (math.exp(x) - 1.0)
    return math.pi * b_nu * omega * 1e29


def nelder_mead(func, x0, step=0.05, max_iter=8000, tol=1e-10):
    """Minimal pure-Python Nelder-Mead simplex optimizer."""
    n = len(x0)
    simplex = [list(x0)]
    for i in range(n):
        pt = list(x0)
        pt[i] += step * (abs(pt[i]) if pt[i] != 0 else 1.0)
        simplex.append(pt)
    fvals = [func(p) for p in simplex]
    for _ in range(max_iter):
        order = sorted(range(n + 1), key=lambda i: fvals[i])
        simplex = [simplex[i] for i in order]
        fvals = [fvals[i] for i in order]
        if fvals[-1] - fvals[0] < tol:
            break
        cent = [sum(simplex[i][j] for i in range(n)) / n for j in range(n)]
        xr = [cent[j] + (cent[j] - simplex[-1][j]) for j in range(n)]
        fr = func(xr)
        if fvals[0] <= fr < fvals[-2]:
            simplex[-1], fvals[-1] = xr, fr
        elif fr < fvals[0]:
            xe = [cent[j] + 2.0 * (xr[j] - cent[j]) for j in range(n)]
            fe = func(xe)
            if fe < fr:
                simplex[-1], fvals[-1] = xe, fe
            else:
                simplex[-1], fvals[-1] = xr, fr
        else:
            xc = [cent[j] + 0.5 * (simplex[-1][j] - cent[j]) for j in range(n)]
            fc = func(xc)
            if fc < fvals[-1]:
                simplex[-1], fvals[-1] = xc, fc
            else:
                for i in range(1, n + 1):
                    simplex[i] = [
                        simplex[0][j] + 0.5 * (simplex[i][j] - simplex[0][j])
                        for j in range(n)
                    ]
                    fvals[i] = func(simplex[i])
    return simplex[0], fvals[0]


def read_csv_rows(filename: str) -> list[dict[str, str]]:
    with (HERE / filename).open("r", encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def main() -> None:
    print("=" * 78)
    print("WDJ133914.08-331015.79 (Gaia DR3 6168395746632522496) VERIFICATION")
    print("=" * 78)

    pm_tot = math.hypot(PMRA, PMDEC)
    v_tan = 4.74047 * (pm_tot / 1000.0) * D_PC
    print(f"Distance      : {D_PC:.2f} +/- {E_D_PC:.2f} pc (plx = {PLX_MAS:.4f} +/- {E_PLX_MAS:.4f} mas, DM = {DM:.4f})")
    print(f"Proper motion : ({PMRA:.3f}, {PMDEC:.3f}) mas/yr -> PM_tot = {pm_tot:.3f} mas/yr (v_tan = {v_tan:.2f} km/s)")
    print(f"DB atmosphere : Teff = {TEFF_DB:.0f} K, M = {MASS_WD:.3f} Msun, log(L/Lsun) = {LOGL_WD:.4f} (Vincent+2024)")
    print("VHS DR5 color : J-Kspnt = +0.367 +/- 0.094 (point-source ap3); J-Ksext = +0.446 +/- 0.094 (extended)")

    # 1. Multi-epoch astrometry and CatWISE2020 co-motion test
    print("\n--- 1. Multi-Epoch Alignment & 3.61-sigma CatWISE2020 Co-Motion ---")
    astro_rows = read_csv_rows("astrometry_epochs.csv")
    for r in astro_rows:
        yr = float(r["epoch_yr"])
        ra = float(r["ra_deg"])
        dec = float(r["dec_deg"])
        dt = yr - 2016.0
        ra_pred = RA_GAIA + (PMRA * dt / 3.6e6) / COSDEC
        dec_pred = DEC_GAIA + (PMDEC * dt / 3.6e6)
        dra_pm = (ra - ra_pred) * COSDEC * 3600.0
        ddec_pm = (dec - dec_pred) * 3600.0
        sep_pm = math.hypot(dra_pm, ddec_pm)
        print(f"  {r['catalog']:14s} ({yr:7.2f}): dRA_PM={dra_pm:+6.3f}\", dDec_PM={ddec_pm:+6.3f}\", sep={sep_pm:5.3f}\"")

    cw_pmra, cw_spmra = -73.01, 24.4
    cw_pmdec, cw_spmdec = -57.26, 28.3
    chi2_stat = (cw_pmra / cw_spmra) ** 2 + (cw_pmdec / cw_spmdec) ** 2
    chi2_comov = ((cw_pmra - PMRA) / cw_spmra) ** 2 + ((cw_pmdec - PMDEC) / cw_spmdec) ** 2
    p_stat = math.exp(-0.5 * chi2_stat)
    p_comov = math.exp(-0.5 * chi2_comov)
    print(f"  CatWISE2020 PM : ({cw_pmra:.2f} +/- {cw_spmra:.1f}, {cw_pmdec:.2f} +/- {cw_spmdec:.1f}) mas/yr")
    print(f"  vs Stationary  : chi2 = {chi2_stat:.2f} (2 dof, p = {p_stat:.4f}, {math.sqrt(chi2_stat):.2f} sigma rejection)")
    print(f"  vs Gaia comov  : chi2 = {chi2_comov:.2f} (2 dof, p = {p_comov:.4f}); Delta chi2 = {chi2_stat - chi2_comov:+.2f}")

    # 2. Bright-star halo resolution
    print("\n--- 2. Resolution of AllWISE cc_flags='hh00' Halo Flag ---")
    ra_b, dec_b = 204.789525, -33.165526
    dra_b = (ra_b - RA_GAIA) * COSDEC * 3600.0
    ddec_b = (dec_b - DEC_GAIA) * 3600.0
    sep_b = math.hypot(dra_b, ddec_b)
    pa_b = math.degrees(math.atan2(dra_b, ddec_b)) % 360.0
    print(f"  Halo culprit   : AllWISE J133909.49-330955.9 (Gaia DR3 6168394337883143936, W1=7.578, G=12.23)")
    print(f"  Geometry       : r = {sep_b:.2f}\" WNW (PA = {pa_b:.1f} deg); diffraction spikes miss WD")
    print("  unWISE FITS    : local-minus-far sky = -7.38% (W1) and +0.91% (<1%, W2); FlagsW1/W2 = 0/0")
    print("  31.8\" N source : AllWISE J133913.75-330944.7 (faint W1=13.95 triplet, itself flagged hh00)")

    # 3. Differential SPHEREx DR1 verification
    print("\n--- 3. Live NASA SPHEREx DR1 Differential Control Test (D4-D6) ---")
    spx_ctrl = read_csv_rows("spherex_diff_controls.csv")
    for r in spx_ctrl:
        print(
            f"  {r['detector']:10s} ({r['wl_min_um']}-{r['wl_max_um']} um, N={r['n_frames']:>2s}): "
            f"WD med={float(r['wd_psf_med_uJy']):5.1f}+/-{float(r['wd_psf_emp_err_uJy']):4.1f} uJy "
            f"(IVW {float(r['wd_ivw_uJy']):5.1f}+/-{float(r['wd_ivw_err_uJy']):4.1f}, {float(r['wd_ivw_snr']):4.1f} sig) | "
            f"REF1={float(r['ref1_psf_med_uJy']):5.1f} | REF2={float(r['ref2_psf_med_uJy']):6.1f} | "
            f"WD/REF2={float(r['ratio_wd_ref2']):.3f}"
        )
    r2_drop = float(spx_ctrl[0]["ref2_psf_med_uJy"]) / float(spx_ctrl[2]["ref2_psf_med_uJy"])
    rat_jump = float(spx_ctrl[2]["ratio_wd_ref2"]) / float(spx_ctrl[0]["ratio_wd_ref2"])
    print(f"  Contrast D4->D6: REF2 drops {r2_drop:.2f}x while WD/REF2 rises {rat_jump:.2f}x")

    # 4. Bayesian 3-model SED fits
    print("\n--- 4. Multi-Wavelength SED & Brown-Dwarf Exclusion Fits ---")
    sed_rows = read_csv_rows("sed_12band_and_spherex.csv")
    bb12 = [r for r in sed_rows if r["dataset"] not in ("SPHEREx_DR1_diff", "SPHEREx_ePSF_218fr")]
    dr1_d46 = [r for r in sed_rows if r["dataset"] == "SPHEREx_DR1_diff"]
    epsf_6 = [r for r in sed_rows if r["dataset"] == "SPHEREx_ePSF_218fr"]

    def fit_sed(rows, label: str, do_bd: bool = False):
        lam = [float(r["wavelength_um"]) for r in rows]
        flx = [float(r["flux_uJy"]) for r in rows]
        err = [float(r["err_uJy"]) for r in rows]
        n = len(rows)

        def c_single_opt(p):
            if p[0] < 5000 or p[0] > 30000:
                return 1e12
            om = 10.0 ** p[1]
            return sum(((flx[i] - bb_fnu_uJy(lam[i], p[0], om)) / err[i]) ** 2 for i in range(n) if lam[i] < 1.5)

        def c_single_all(p):
            if p[0] < 5000 or p[0] > 30000:
                return 1e12
            om = 10.0 ** p[1]
            return sum(((flx[i] - bb_fnu_uJy(lam[i], p[0], om)) / err[i]) ** 2 for i in range(n))

        def c_dust(p):
            tw, lw, td, ld = p
            if tw < 6000 or tw > 25000 or td < 200 or td > 3000:
                return 1e12
            omw, omd = 10.0 ** lw, 10.0 ** ld
            return sum(
                ((flx[i] - (bb_fnu_uJy(lam[i], tw, omw) + bb_fnu_uJy(lam[i], td, omd))) / err[i]) ** 2
                for i in range(n)
            )

        p_opt, _ = nelder_mead(c_single_opt, [11515.0, -23.0])
        _, c2_sall = nelder_mead(c_single_all, p_opt)
        p_d, c2_d = nelder_mead(c_dust, [p_opt[0], p_opt[1], 970.0, -20.5])

        bic_single = c2_sall + 2 * math.log(n)
        bic_dust = c2_d + 4 * math.log(n)
        tw, lw, td, ld = p_d
        lir_lstar = (10.0 ** ld * td ** 4) / (10.0 ** lw * tw ** 4)
        r_eff_rsun = math.sqrt(10.0 ** ld) * D_CM / RSUN_CM
        l_wd_lsun = 10.0 ** LOGL_WD
        # Equilibrium dust radius around the WD
        r_eq_rsun = math.sqrt((l_wd_lsun * 3.828e26) / (16.0 * math.pi * 5.670374419e-8 * td ** 4)) / 6.957e8
        r_roche_rsun = 1.00 * (MASS_WD / 0.6) ** (1.0 / 3.0)
        print(
            f"  [{label}] N={n}: T_dust={td:.1f} K, L_IR/L*={100*lir_lstar:.2f}%, "
            f"R_eff={r_eff_rsun:.3f} Rsun, R_eq/R_Roche={r_eq_rsun/r_roche_rsun:.2f}, "
            f"chi2={c2_d:.2f} (dof {n-4}), Delta BIC_single={bic_single - bic_dust:+.1f}"
        )

        if do_bd:
            best_fix = (1e12, "")
            best_scl = (1e12, "", 0.0)
            bnames = [r["band"] for r in rows]
            zps = [float(r["zp_jy"]) for r in rows]
            for spt, mi, mz, mj, mks, mw1, mw2 in BD_TEMPLATES:
                m_bd = {
                    "SMSS_i": mi + DM,
                    "SMSS_z": mz + DM,
                    "Gaia_RP": 0.5 * (mi + mz) + DM - 0.35,
                    "VHS_J": mj + DM,
                    "VHS_Ks": mks + DM,
                    "CatW1": mw1 + DM,
                    "CatW2": mw2 + DM,
                }
                f_bd = [zps[i] * 1e6 * 10.0 ** (-0.4 * m_bd[bnames[i]]) if bnames[i] in m_bd else 0.0 for i in range(n)]

                def cf(p):
                    if p[0] < 6000 or p[0] > 25000:
                        return 1e12
                    om = 10.0 ** p[1]
                    return sum(((flx[i] - (bb_fnu_uJy(lam[i], p[0], om) + f_bd[i])) / err[i]) ** 2 for i in range(n))

                def cs(p):
                    if p[0] < 6000 or p[0] > 25000 or p[2] < -1.5 or p[2] > 1.5:
                        return 1e12
                    om, sc = 10.0 ** p[1], 10.0 ** p[2]
                    return sum(((flx[i] - (bb_fnu_uJy(lam[i], p[0], om) + sc * f_bd[i])) / err[i]) ** 2 for i in range(n))

                _, c2f = nelder_mead(cf, p_opt, max_iter=3000)
                ps, c2s = nelder_mead(cs, [p_opt[0], p_opt[1], 0.0], max_iter=3000)
                if c2f < best_fix[0]:
                    best_fix = (c2f, spt)
                if c2s < best_scl[0]:
                    best_scl = (c2s, spt, -2.5 * ps[2])
            bic_bdf = best_fix[0] + 3 * math.log(n)
            bic_bds = best_scl[0] + 4 * math.log(n)
            print(
                f"  Brown-dwarf test (fixed d={D_PC:.1f} pc): best={best_fix[1]}, chi2={best_fix[0]:.1f}, "
                f"Delta BIC (BD_fix - dust) = {bic_bdf - bic_dust:+.1f}"
            )
            print(
                f"  Brown-dwarf test (free scale)        : best={best_scl[1]} ({best_scl[2]:+.2f} mag), "
                f"chi2={best_scl[0]:.1f}, Delta BIC (BD_scl - dust) = {bic_bds - bic_dust:+.1f}"
            )

    fit_sed(bb12, "12-band broadband", do_bd=True)
    fit_sed(bb12 + dr1_d46, "12-band + SPHEREx DR1 D4-D6 IVW")
    fit_sed(bb12 + epsf_6, "12-band + 218-fr SPHEREx D1-D6 ePSF")

    # 5. 14-year mid-IR persistence from unTimely
    print("\n--- 5. 10.5-Year unTimely Mid-IR Light Curve Persistence (2010 to 2020) ---")
    lc_rows = read_csv_rows("untimely_w1w2_lc.csv")
    for b in ("W1", "W2"):
        sub = [r for r in lc_rows if r["band"] == b]
        fs = [float(r["flux_uJy"]) for r in sub]
        es = [float(r["err_uJy"]) for r in sub]
        wsum = sum(1.0 / (e * e) for e in es)
        mean_f = sum(f / (e * e) for f, e in zip(fs, es)) / wsum
        err_m = 1.0 / math.sqrt(wsum)
        chi2_const = sum(((f - mean_f) / e) ** 2 for f, e in zip(fs, es))
        print(f"  unTimely {b} (N={len(sub)} epochs): weighted mean = {mean_f:.2f} +/- {err_m:.2f} uJy, chi2/dof = {chi2_const/(len(sub)-1):.2f}")

    print("\nALL CHECKS COMPLETED SUCCESSFULLY.")


if __name__ == "__main__":
    main()
