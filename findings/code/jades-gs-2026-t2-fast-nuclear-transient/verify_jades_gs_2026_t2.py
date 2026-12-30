#!/usr/bin/env python3
"""
Standalone verification script for JADES-GS-2026-T2 (RA 53.188671, Dec -27.812552).
Uses only Python standard library to verify multi-epoch photometry, 6-band SW+LW
outburst significance, 45.83 d fade bounds, dual-redshift rest-frame timescales
(JADES DR2 103607 z_phot = 2.47; CANDELS J033245.27-274844.9 z_phot = 1.855),
and near-nuclear host offsets from the attached archival measurement tables.
"""
import csv
import math
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent


def load_csv(name: str) -> list[dict[str, str]]:
    with (HERE / name).open("r", encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def ujy_to_ab(flux_ujy: float) -> float:
    return -2.5 * math.log10(flux_ujy * 1e-6) + 8.90


def main() -> int:
    sed_rows = load_csv("jades_gs_2026_t2_sixband_sed.csv")
    diff_rows = load_csv("jades_gs_2026_t2_epoch_diffs.csv")
    lc_rows = load_csv("jades_gs_2026_t2_lightcurve.csv")

    print("=== JADES-GS-2026-T2 Archival Public-Data Verification ===")
    print("Target: RA = 53.188671 deg, Dec = -27.812552 deg (GOODS-S / JADES)")
    print("Data credit: Public JWST GO 12577 JETS (PI Eiichi Egami) + GO 8060 / 1180 / 5324 / 6541")
    print()

    # 1. Verify 6-band SW+LW outburst detections
    assert len(sed_rows) == 6, f"Expected 6 SED bands, got {len(sed_rows)}"
    print("1. Six-Band SW+LW Outburst Difference Photometry (2026-10-09/10 minus 2025-10-06):")
    strong_offsets = []
    for r in sed_rows:
        f = float(r["diff_flux_uJy"])
        e = float(r["diff_err_uJy"])
        snr = f / e
        ab = ujy_to_ab(f)
        off = float(r["host_offset_mas"])
        assert snr > 6.0, f"Low S/N in {r['filter']}: {snr}"
        assert abs(ab - float(r["ab_mag"])) < 0.01
        if r["filter"] in ("F200W", "F277W", "F356W"):
            strong_offsets.append(off)
        print(
            f"   {r['filter']:5s} ({float(r['pivot_um']):.3f} um): "
            f"{f:.4f} +/- {e:.4f} uJy (PSF S/N = {snr:5.1f}, AB = {ab:.2f}, offset = {off:.1f} mas)"
        )

    # 2. Verify 45.83 d fade interval and dual-redshift rest-frame timescales
    by_key = {(r["test"], r["filter"]): r for r in diff_rows}
    out_200 = by_key[("outburst", "F200W")]
    ret_200 = by_key[("baseline_return", "F200W")]
    dir_200 = by_key[("direct_fade", "F200W")]
    out_356 = by_key[("outburst", "F356W")]
    ret_356 = by_key[("baseline_return", "F356W")]

    mjd_out = float(out_200["mjd2"])
    mjd_ret = float(ret_200["mjd2"])
    dt_obs = mjd_ret - mjd_out
    assert abs(dt_obs - 45.8276) < 0.01, f"Unexpected fade baseline: {dt_obs}"
    dt_rest_jades = dt_obs / (1.0 + 2.47)
    dt_rest_candels = dt_obs / (1.0 + 1.855)

    # Aperture 3-sigma fade bounds (measured residual and conservative zero-clamped floor)
    df_out = float(out_200["dflux_ap_uJy"])
    df_ret = float(ret_200["dflux_ap_uJy"])
    err_ret = float(ret_200["err_ap_uJy"])
    ul_ap_measured = df_ret + 3.0 * err_ret
    ul_ap_clamped = 3.0 * err_ret
    fade_ap_measured = 2.5 * math.log10(df_out / ul_ap_measured)
    fade_ap_clamped = 2.5 * math.log10(df_out / ul_ap_clamped)

    assert abs(fade_ap_measured - 1.924) < 0.01
    assert abs(fade_ap_clamped - 1.575) < 0.01
    assert abs(float(ret_200["snr_ap"])) < 1.5
    assert abs(float(ret_356["snr_ap"])) < 1.5

    print()
    print("2. Fade Interval & Clean-Room Difference Checks:")
    print(f"   F200W outburst MJD: {mjd_out:.4f} (2026-10-09)")
    print(f"   F200W post-fade MJD: {mjd_ret:.4f} (2026-11-24)")
    print(f"   Observed fade span: {dt_obs:.2f} d")
    print(f"   Rest-frame span: {dt_rest_jades:.1f} d (JADES DR2 103607, z_phot = 2.47) | {dt_rest_candels:.1f} d (CANDELS, z_phot = 1.855)")
    print(f"   F200W outburst (ap): +{df_out:.4f} +/- {float(out_200['err_ap_uJy']):.4f} uJy (S/N = +{float(out_200['snr_ap']):.1f}, matched = +{float(out_200['snr_matched']):.1f})")
    print(f"   F200W direct Oct->Nov fade (ap): {float(dir_200['dflux_ap_uJy']):+.4f} +/- {float(dir_200['err_ap_uJy']):.4f} uJy (S/N = {float(dir_200['snr_ap']):.1f}, matched = {float(dir_200['snr_matched']):.1f})")
    print(f"   F200W Nov 2026 vs Nov 2025 residual: {df_ret:+.4f} +/- {err_ret:.4f} uJy (S/N = {float(ret_200['snr_ap']):.2f}, matched = {float(ret_200['snr_matched']):.2f})")
    print(f"   F200W 3-sigma aperture fade: > {fade_ap_measured:.2f} mag (conservative 0-clamped floor: > {fade_ap_clamped:.2f} mag)")
    print(f"   F356W outburst (ap): +{float(out_356['dflux_ap_uJy']):.4f} uJy (S/N = +{float(out_356['snr_ap']):.1f}); Nov 2026 residual S/N = {float(ret_356['snr_ap']):.2f}")

    # 3. Verify quiescent baseline consistency across 2022-2026 (excluding Oct 2026 outburst)
    f200_base = [
        float(r["flux_uJy"]) for r in lc_rows
        if r["filter"] == "F200W" and r["obs_id"] != "jw12577-o001"
    ]
    f200_out_lc = [
        float(r["flux_uJy"]) for r in lc_rows
        if r["filter"] == "F200W" and r["obs_id"] == "jw12577-o001"
    ][0]
    mean_base = sum(f200_base) / len(f200_base)
    std_base = math.sqrt(sum((x - mean_base) ** 2 for x in f200_base) / len(f200_base))
    assert std_base < 0.002, f"Baseline F200W scatter too large: {std_base}"
    assert f200_out_lc - mean_base > 0.025

    print()
    print("3. Multi-Epoch Baseline Stability & Host Geometry:")
    print(f"   F200W quiescent visits (n={len(f200_base)}, 2022-2026 incl. Nov 2026): mean = {mean_base:.4f} uJy, std = {std_base:.4f} uJy")
    print(f"   F200W Oct 2026 total aperture flux: {f200_out_lc:.4f} uJy (excess +{f200_out_lc - mean_base:.4f} uJy)")
    print(f"   Strong-band PSF host offsets (F200W/F277W/F356W): {min(strong_offsets):.1f} to {max(strong_offsets):.1f} mas (28 to 46 mas across SW+LW verifiers)")
    print()
    print("ALL VERIFICATION CHECKS PASSED.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
