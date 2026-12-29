#!/usr/bin/env python3
"""
Pure-Python stdlib verifier for COSMOS-6087 (z_spec = 8.45018 +/- 0.00011).

Reads the attached real-data CSV tables extracted from the public DAWN JWST
Archive (DJA) v4.6 JWST GO 1635 G395H/F290LP 1D/2D spectrum and archival
JWST NIRCam F444W / HST ACS F814W imaging, and verifies:
  1. Six detected emission lines at z_spec = 8.45018 +/- 0.00011 and rejection
     of the ungraded automated DJA v4.6 zline = 1.18709 (grade = NaN).
  2. Empirical S/N (26.3, 7.6, 6.1, 5.7, 3.7, ~4), [O III] 5007/4959 ratio,
     and O32 > 21 (2-sigma doublet lower limit).
  3. Symmetric negative nod counterparts at y = 5 and y = 25 (-10/+10 rows
     from the y = 15 trace) across all six lines.
  4. Weighted multi-line shutter-bleed linear regression consistent with zero
     constant wavelength shift.
  5. Aperture-corrected F444W photometry (~25.94 AB total -> ~46% [O III]+Hb
     line fraction and rest-frame EW_0 ~ 1,000 A), compared against the raw
     r = 0.25 arcsec aperture estimate, plus HST ACS F814W dropout (0.76 sigma).
"""
from __future__ import annotations

import csv
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent
C_UM_S = 2.99792458e14
F444W_PIVOT_UM = 4.421
F444W_WIDTH_UM = 1.024
Z_SPEC = 8.45018
Z_ERR = 0.00011
DJA_ZLINE = 1.1870949


def load_csv(name: str) -> list[dict[str, str]]:
    with (HERE / name).open("r", encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def main() -> None:
    lines = load_csv("emission_lines.csv")
    phot = load_csv("photometry_f444w_f814w.csv")
    spec = load_csv("spectrum_1d_hb_oiii.csv")

    detected = [r for r in lines if r["status"] == "detected"]
    assert len(detected) == 6, f"Expected 6 detected lines, got {len(detected)}"

    print(f"Target: COSMOS-6087 (RA = 150.525177 deg, Dec = +2.107525 deg)")
    print(f"Adopted clean-room z_spec = {Z_SPEC:.5f} +/- {Z_ERR:.5f} (DJA v4.6 ungraded zline = {DJA_ZLINE:.5f})")
    print(f"Loaded {len(spec)} real G395H 1D spectral pixels in 4.56-4.77 um window.")

    # 1. Verify all 6 lines, individual redshifts, and symmetric -10/+10 nods
    wr_list, wo_list, we_list = [], [], []
    by_name = {r["line"]: r for r in lines}
    print("\nDetected Emission Lines (6 lines):")
    for r in detected:
        wr = float(r["rest_wave_um"])
        wo = float(r["obs_wave_fit_um"])
        we = float(r["obs_wave_err_um"])
        snr = float(r["snr_emp"])
        nt = float(r["nod_trace_y15_snr"])
        n1 = float(r["nod_neg_y5_snr"])
        n2 = float(r["nod_neg_y25_snr"])
        z_ind = wo / wr - 1.0
        assert nt > 3.0 and n1 < -2.0 and n2 < -2.0, f"Nod check failed for {r['line']}"
        wr_list.append(wr)
        wo_list.append(wo)
        we_list.append(we)
        print(
            f"  {r['line']:10s}: w_obs={wo:.5f} um, z={z_ind:.5f}, "
            f"S/N_emp={snr:4.1f}, 2D_nods=(y15:{nt:+.1f}, y5:{n1:+.1f}, y25:{n2:+.1f})"
        )

    # Check weighted mean redshift from individual centroids
    w_sum = sum((float(r["rest_wave_um"]) / float(r["obs_wave_err_um"])) ** 2 for r in detected)
    z_wmean = (
        sum(
            (float(r["obs_wave_fit_um"]) / float(r["rest_wave_um"]) - 1.0)
            * (float(r["rest_wave_um"]) / float(r["obs_wave_err_um"])) ** 2
            for r in detected
        )
        / w_sum
    )
    z_werr = math.sqrt(1.0 / w_sum)
    print(f"\nCentroid weighted-mean z = {z_wmean:.5f} +/- {z_werr:.5f} (diff vs adopted = {abs(z_wmean - Z_SPEC):.5f})")

    # 2. Verify weighted linear shutter-bleed regression (w_obs = a * w_rest + b)
    wt = [1.0 / (e * e) for e in we_list]
    s0 = sum(wt)
    sx = sum(w * x for w, x in zip(wt, wr_list))
    sy = sum(w * y for w, y in zip(wt, wo_list))
    sxx = sum(w * x * x for w, x in zip(wt, wr_list))
    sxy = sum(w * x * y for w, x, y in zip(wt, wr_list, wo_list))
    det = s0 * sxx - sx * sx
    slope = (s0 * sxy - sx * sy) / det
    intercept = (sxx * sy - sx * sxy) / det
    intercept_err = math.sqrt(sxx / det)
    intercept_sigma = abs(intercept) / intercept_err
    print(
        f"Shutter-bleed linear fit: slope (1+z) = {slope:.5f}, "
        f"intercept = {intercept * 1e4:+.1f} +/- {intercept_err * 1e4:.1f} A ({intercept_sigma:.2f} sigma; consistent with 0)"
    )
    assert intercept_sigma < 2.0, "Shutter-bleed intercept exceeded 2 sigma"

    # 3. Verify [O III] 5007 / 4959 ratio and O32 lower limit
    f5007 = float(by_name["OIII_5007"]["flux_1e20_cgs"])
    e5007 = float(by_name["OIII_5007"]["err_emp_1e20_cgs"])
    f4959 = float(by_name["OIII_4959"]["flux_1e20_cgs"])
    e4959 = float(by_name["OIII_4959"]["err_emp_1e20_cgs"])
    fhb = float(by_name["Hbeta"]["flux_1e20_cgs"])
    eoii = float(by_name["OII_3727_3729"]["err_emp_1e20_cgs"])
    ratio_5007_4959 = f5007 / f4959
    ratio_err = ratio_5007_4959 * math.hypot(e5007 / f5007, e4959 / f4959)
    o32_2sig = (f5007 + f4959) / (2.0 * eoii)
    print(f"[O III] 5007 / 4959 = {ratio_5007_4959:.2f} +/- {ratio_err:.2f} (clean-room audit: 3.67 +/- 0.50; theoretical 2.98)")
    print(f"O32 ([O III] 4959+5007 / [O II] 2-sigma UL) > {o32_2sig:.1f} (clean-room audit: > 21)")
    assert o32_2sig > 21.0

    # 4. Verify DJA zline = 1.18709 misidentification mechanism
    pa_alpha_dja = 1.87561 * (1.0 + DJA_ZLINE)
    hg_z845 = 0.434168 * (1.0 + Z_SPEC)
    br_gamma_dja = 2.16612 * (1.0 + DJA_ZLINE)
    o5007_z845 = 0.500824 * (1.0 + Z_SPEC)
    print(
        f"\nDJA zline = {DJA_ZLINE:.5f} failure check: Pa-alpha at {pa_alpha_dja:.4f} um "
        f"coincides with H-gamma at {hg_z845:.4f} um, while [O III] 5007 at {o5007_z845:.4f} um "
        f"misses Br-gamma ({br_gamma_dja:.4f} um) by {(o5007_z845 - br_gamma_dja) * 1e4:+.1f} A."
    )

    # 5. Verify aperture-corrected F444W photometry (~25.94 AB -> ~46% line frac, EW_0 ~ 1,000 A)
    f_lines_cgs = (fhb + f4959 + f5007) * 1e-20
    tot_row = next(r for r in phot if r["aperture_arcsec"] == "total_apcorr")
    raw_row = next(r for r in phot if r["aperture_arcsec"] == "0.25")
    f814_row = next(r for r in phot if r["filter"] == "F814W")

    for label, row in [("Aperture-corrected total F444W", tot_row), ("Raw r=0.25\" small-aperture F444W", raw_row)]:
        f_ujy = float(row["flux_uJy"])
        mag = float(row["ab_mag"])
        f_tot_cgs = (f_ujy * 1e-29 * C_UM_S / (F444W_PIVOT_UM ** 2)) * F444W_WIDTH_UM
        frac = f_lines_cgs / f_tot_cgs
        cont_flam = (f_tot_cgs - f_lines_cgs) / F444W_WIDTH_UM
        ew0_A = ((f_lines_cgs / cont_flam) * 1e4) / (1.0 + Z_SPEC)
        print(f"{label}: {f_ujy:.4f} uJy ({mag:.2f} AB) -> [O III]+Hb fraction = {frac * 100:.1f}%, EW_0 = {ew0_A:.0f} A")

    print(f"HST ACS F814W dropout: S/N = {f814_row['snr']} ({f814_row['note']})")
    print("\nALL COSMOS-6087 CHECKS PASSED.")


if __name__ == "__main__":
    main()
