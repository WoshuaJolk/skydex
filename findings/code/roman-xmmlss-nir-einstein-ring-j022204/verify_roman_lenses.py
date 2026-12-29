#!/usr/bin/env python3
"""
Standalone pure-stdlib verification script for NASA Roman WFI XMM-LSS strong
gravitational lens candidates J022204.34-034019.4 (Grade A NIR Einstein ring)
and J022230.30-031508.6 (Grade B+/A- double-image candidate).

Verifies:
  1. PSF-matched 5-band Roman WFI photometry, color offsets, and surface
     brightness conservation separating the SW blue interloper from the red ring.
  2. FlatLambdaCDM cosmology (Planck18 H0=67.66, Om0=0.310), Cappellari+2006
     aperture-corrected DESI velocity dispersion sigma_e2, predicted SIS
     Einstein radius theta_E at z_s = 1.0 and 1.5, and enclosed Einstein mass.
  3. SIE+shear versus competing non-lens BIC comparisons and blind North-only
     counter-arc prediction accuracy (0.14 arcsec = 2.6 Roman pixels).
  4. Consistency of the interactive chart CSV (roman_sed_chart.csv) with the
     master component photometry table.
  5. Gate 1 and Gate 2 archive novelty receipts.
"""
from __future__ import annotations

import csv
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent
C_KMS = 299792.458
G_PC = 4.30091e-3  # pc (km/s)^2 / Msun
RAD_TO_ARCSEC = 206264.806247


def read_csv(name: str) -> list[dict[str, str]]:
    with (HERE / name).open(newline="", encoding="utf-8") as fp:
        return list(csv.DictReader(fp))


def comoving_distance_mpc(z: float, h0: float = 67.66, om0: float = 0.310, n: int = 2000) -> float:
    """Simpson integration of flat LambdaCDM line-of-sight comoving distance."""
    if z <= 0.0:
        return 0.0
    if n % 2 == 1:
        n += 1
    dz = z / n
    ol0 = 1.0 - om0
    s = 0.0
    for i in range(n + 1):
        zi = i * dz
        ez = math.sqrt(om0 * (1.0 + zi) ** 3 + ol0)
        w = 1.0 if i in (0, n) else (4.0 if i % 2 == 1 else 2.0)
        s += w / ez
    return (C_KMS / h0) * (dz / 3.0) * s


def ang_diam_dist_mpc(z1: float, z2: float, h0: float = 67.66, om0: float = 0.310) -> float:
    """Angular diameter distance D_A(z1, z2) in a flat LambdaCDM universe."""
    dc1 = comoving_distance_mpc(z1, h0, om0)
    dc2 = comoving_distance_mpc(z2, h0, om0)
    return (dc2 - dc1) / (1.0 + z2)


def main() -> int:
    lenses = {r["audit_id"]: r for r in read_csv("lens_candidates_summary.csv")}
    phot = {(r["target"], r["component"]): r for r in read_csv("roman_photometry_components.csv")}
    chart_rows = read_csv("roman_sed_chart.csv")
    novelty = read_csv("novelty_receipts.csv")

    print("=== 1. J022204.34-034019.4 (GRADE A NIR EINSTEIN RING) COLOR & SB CHECKS ===")
    t142 = lenses["T142"]
    p_def = phot[("J022204.34-034019.4", "Deflector_core")]
    p_n = phot[("J022204.34-034019.4", "North_red_arc")]
    p_s = phot[("J022204.34-034019.4", "South_red_arc")]
    p_sw = phot[("J022204.34-034019.4", "SW_blue_knot")]

    col_n_213 = float(p_n["F087_F213"])
    col_def_213 = float(p_def["F087_F213"])
    col_sw_213 = float(p_sw["F087_F213"])
    d_ring_def = col_n_213 - col_def_213
    d_ring_sw = col_n_213 - col_sw_213
    d_ns_146_213 = abs(float(p_s["F146_F213"]) - float(p_n["F146_F213"]))
    d_sb_sw_n = float(p_n["SB_F146_mag_arcsec2"]) - float(p_sw["SB_F146_mag_arcsec2"])

    assert abs(d_ring_def - 1.09) < 0.02, f"Unexpected ring-deflector color offset: {d_ring_def}"
    assert abs(d_ring_sw - 1.39) < 0.02, f"Unexpected ring-SW knot color offset: {d_ring_sw}"
    assert d_ns_146_213 < 0.02, f"North/South F146-F213 mismatch: {d_ns_146_213}"
    assert abs(d_sb_sw_n - 1.05) < 0.02, f"Unexpected SW knot SB excess: {d_sb_sw_n}"
    print(f"  N_arc - Deflector (F087-F213): +{d_ring_def:.2f} mag (rules out z=0.279 stellar ring)")
    print(f"  N_arc - SW_knot   (F087-F213): +{d_ring_sw:.2f} mag (separates blue interloper)")
    print(f"  |S_arc - N_arc|   (F146-F213): {d_ns_146_213:.3f} mag (+1.04 vs +1.03 mag)")
    print(f"  SW_knot peak SB excess (F146): {d_sb_sw_n:.2f} mag/arcsec^2 brighter than N_arc")

    print("\n=== 2. J022204 DESI DR1 VDISP -> SIS EINSTEIN RADIUS & MASS ===")
    zl = float(t142["z_l"])
    vdisp = float(t142["vdisp_kms"])
    re_arcsec = float(t142["ls_re_arcsec"])
    r_fiber = 0.75  # DESI fiber radius in arcsec
    sigma_e2 = vdisp * (r_fiber / (re_arcsec / 2.0)) ** 0.066  # Cappellari+2006
    theta_e_obs = float(t142["sie_theta_e_arcsec"])
    dl_mpc = ang_diam_dist_mpc(0.0, zl)
    kpc_per_arcsec = dl_mpc * 1000.0 / RAD_TO_ARCSEC
    re_kpc = re_arcsec * kpc_per_arcsec

    for zs, expected_te in [(1.0, 1.51), (1.5, 1.69)]:
        ds_mpc = ang_diam_dist_mpc(0.0, zs)
        dls_mpc = ang_diam_dist_mpc(zl, zs)
        te_sis = 4.0 * math.pi * (sigma_e2 / C_KMS) ** 2 * (dls_mpc / ds_mpc) * RAD_TO_ARCSEC
        te_rad = theta_e_obs / RAD_TO_ARCSEC
        m_ein = (C_KMS**2 / (4.0 * G_PC)) * (dl_mpc * 1e6 * ds_mpc / dls_mpc) * te_rad**2
        assert abs(te_sis - expected_te) < 0.02, f"SIS theta_E mismatch at z_s={zs}: {te_sis}"
        print(
            f"  z_s={zs:.1f}: sigma_e2={sigma_e2:.1f} km/s -> SIS theta_E={te_sis:.3f}\" "
            f"(obs {theta_e_obs:.3f}\"), M_E={m_ein/1e11:.2f}e11 Msun"
        )
    print(f"  Deflector r_e={re_arcsec:.3f}\" = {re_kpc:.2f} kpc (Planck18; 14.96 kpc at H0=70)")

    print("\n=== 3. LENS MODELING, BLIND TEST & BIC RECEIPTS ===")
    n_pix1 = int(t142["sie_n_pix"])
    chi2_sie1 = float(t142["sie_chi2"])
    rchi2_sie1 = chi2_sie1 / (n_pix1 - 14)
    dbic1 = float(t142["delta_bic_competing_minus_sie"])
    blind_off = float(t142["blind_pred_offset_arcsec"])
    assert abs(rchi2_sie1 - float(t142["sie_rchi2"])) < 0.02
    assert dbic1 > 10600.0
    assert blind_off < 0.15
    print(
        f"  T142: SIE+shear rchi2={rchi2_sie1:.2f} vs non-lens ring rchi2={t142['competing_rchi2']}, "
        f"Delta BIC=+{dbic1:.1f}; blind N->S offset={blind_off:.3f}\" ({blind_off/0.055:.1f} px)"
    )

    t1588 = lenses["T1588"]
    n_pix2 = int(t1588["sie_n_pix"])
    chi2_sie2 = float(t1588["sie_chi2"])
    rchi2_sie2 = chi2_sie2 / (n_pix2 - 14)
    dbic2 = float(t1588["delta_bic_competing_minus_sie"])
    assert abs(rchi2_sie2 - float(t1588["sie_rchi2"])) < 0.02
    assert dbic2 < -2000.0  # Honest caveat: 14p unlensed 2-comp pair yields lower BIC
    p2_sw = phot[("J022230.30-031508.6", "SW_arc_asym")]
    p2_ne = phot[("J022230.30-031508.6", "NE_img_asym")]
    p2_df = phot[("J022230.30-031508.6", "Deflector_core")]
    assert float(p2_ne["F146_SNR"]) > 140.0
    print(
        f"  T1588: NE 180-deg asym F146 S/N=+{p2_ne['F146_SNR']}, "
        f"F087-F146 NE={p2_ne['F087_F146']} vs SW={p2_sw['F087_F146']} (deflector {p2_df['F087_F146']})"
    )
    print(
        f"  T1588: Global SIE theta_E={t1588['sie_theta_e_arcsec']}\", rchi2={rchi2_sie2:.2f} "
        f"(honest caveat: 2-comp non-lens rchi2={t1588['competing_rchi2']}, Delta BIC={dbic2:+.1f})"
    )

    print("\n=== 4. INTERACTIVE CHART CSV CONSISTENCY ===")
    assert len(chart_rows) == 28, f"Expected 28 SED rows (4x5 + 2x4), got {len(chart_rows)}"
    by_comp: dict[str, dict[str, dict[str, str]]] = {}
    for row in chart_rows:
        by_comp.setdefault(row["component"], {})[row["band"]] = row
    for comp, bands in by_comp.items():
        m146 = float(bands["F146"]["ab_mag"])
        for b, r in bands.items():
            expected_fr = 10.0 ** (-0.4 * (float(r["ab_mag"]) - m146))
            got_fr = float(r["flux_ratio_f146"])
            assert abs(expected_fr - got_fr) < 3e-3, f"Chart flux ratio mismatch for {comp} {b}"
    print(f"  Verified {len(chart_rows)} rows across {len(by_comp)} SED series in roman_sed_chart.csv")

    print("\n=== 5. GATE 1 & GATE 2 NOVELTY RECEIPTS ===")
    clear_cnt = sum(1 for r in novelty if r["t142_status"] == "CLEAR" and r["t1588_status"] == "CLEAR")
    unavail_cnt = sum(1 for r in novelty if r["t142_status"] == "UNAVAILABLE")
    assert clear_cnt == 10 and unavail_cnt == 1, f"Unexpected novelty counts: clear={clear_cnt}, unavail={unavail_cnt}"
    print(f"  Verified {clear_cnt} CLEAR archives + {unavail_cnt} transparently disclosed upstream outage")
    print("\nALL VERIFICATION CHECKS PASSED.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
