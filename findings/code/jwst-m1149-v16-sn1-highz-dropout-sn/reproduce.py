#!/usr/bin/env python3
"""Pure-stdlib offline verifier for jwst-m1149-v16-sn1-highz-dropout-sn (M1149-V16-SN1).

Verifies all derived photometry, 21 raw Stage-2 *_cal.fits dither measurements
(15/15 positive in 2023 GTO-1199 -> 0/6 in 2025 GTO-4552), 13-day astrometric
stability, simultaneous F150W dropout break, 2023->2025 disappearance significance,
and 8-band SED chi^2 fits directly from the attached CSV and JSON receipts.
"""
from __future__ import annotations

import csv
import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent


def read_csv_rows(name: str) -> list[dict[str, str]]:
    with (HERE / name).open(encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh))


def main() -> int:
    results = json.loads((HERE / "results.json").read_text(encoding="utf-8"))
    phot = read_csv_rows("photometry.csv")
    sed = read_csv_rows("sed_plot.csv")
    s2 = read_csv_rows("stage2_dithers.csv")
    ast = read_csv_rows("astrometry_13d.csv")

    assert len(phot) == 11, f"Expected 11 photometric bands, got {len(phot)}"
    by_band = {r["band"]: r for r in phot}

    # 1. Verify simultaneous 2023-05-28 F150W dropout vs F356W detection
    f150 = float(by_band["F150W"]["flux_r125_nJy"])
    s150 = float(by_band["F150W"]["sigma_r125_nJy"])
    f356 = float(by_band["F356W"]["flux_r125_nJy"])
    s356 = float(by_band["F356W"]["sigma_r125_nJy"])
    snr_150 = f150 / s150
    snr_356 = f356 / s356
    m150_2sig = -2.5 * math.log10(2.0 * s150 / 3631e9)
    m356 = -2.5 * math.log10(f356 / 3631e9)
    brk_2sig = m150_2sig - m356
    assert abs(snr_150 - 0.83) < 0.02, f"F150W SNR mismatch: {snr_150:.2f}"
    assert abs(snr_356 - 14.23) < 0.10, f"F356W SNR mismatch: {snr_356:.2f}"
    assert brk_2sig > 1.35, f"Simultaneous break too small: {brk_2sig:.2f}"

    # 2. Verify 2023 -> 2025 disappearance (F356W vs F360M and 4-band LW mean)
    f360 = float(by_band["F360M"]["flux_r125_nJy"])
    s360 = float(by_band["F360M"]["sigma_r125_nJy"])
    df_36 = f356 - f360
    sig_36 = math.hypot(s356, s360)
    snr_drop = df_36 / sig_36
    m360_2sig = -2.5 * math.log10(2.0 * s360 / 3631e9)
    fade_2sig = m360_2sig - m356
    assert abs(df_36 - results["photometry_summary"]["delta_F356W_F360M_nJy"]) < 0.02
    assert snr_drop > 5.8, f"Expected >5.8 sigma drop in F356W-F360M, got {snr_drop:.2f}"
    assert fade_2sig > 1.15, f"Expected >1.15 mag 2-sigma fade, got {fade_2sig:.2f}"

    # Weighted 2023 LW continuum (F277W, F356W, F410M, F444W)
    lw_bands = ["F277W", "F356W", "F410M", "F444W"]
    w_sum = sum(1.0 / float(by_band[b]["sigma_r125_nJy"]) ** 2 for b in lw_bands)
    lw_mean = sum(
        float(by_band[b]["flux_r125_nJy"]) / float(by_band[b]["sigma_r125_nJy"]) ** 2
        for b in lw_bands
    ) / w_sum
    lw_sig = 1.0 / math.sqrt(w_sum)
    assert abs(lw_mean - results["photometry_summary"]["lw_2023_weighted_mean_nJy"]) < 0.05

    # 3. Verify all 21 Stage-2 *_cal.fits dithers
    assert len(s2) == 21, f"Expected 21 Stage-2 dithers, got {len(s2)}"
    d23 = [r for r in s2 if r["epoch"] == "2023_peak"]
    d25 = [r for r in s2 if r["epoch"] == "2025_vanished"]
    assert len(d23) == 15 and len(d25) == 6
    n_pos_23 = sum(1 for r in d23 if float(r["flux_015_nJy"]) > 0 and float(r["snr"]) >= 2.0)
    n_pos_25 = sum(1 for r in d25 if float(r["snr"]) >= 2.0)
    n_dq32772 = sum(1 for r in s2 if r["any_dq_32772_3x3"].lower() == "true")
    n_dq419_core = sum(
        1 for r in d23
        if r["band"] in ("F200W", "F277W", "F356W", "F410M") and r["any_dq_4194308_3x3"].lower() == "true"
    )
    assert n_pos_23 == 15, f"Expected 15/15 positive 2023 dithers, got {n_pos_23}/15"
    assert n_pos_25 == 0, f"Expected 0/6 positive 2025 dithers, got {n_pos_25}/6"
    assert n_dq32772 == 0, f"Expected 0 DQ=32772 dithers, got {n_dq32772}"
    assert n_dq419_core == 0, f"Expected 0 DQ=4194308 in F200W-F410M, got {n_dq419_core}"

    # Verify non-zero detector dither shift in every band
    bands_s2 = sorted({r["band"] for r in s2})
    for b in bands_s2:
        xs = [float(r["det_x_px"]) for r in s2 if r["band"] == b]
        ys = [float(r["det_y_px"]) for r in s2 if r["band"] == b]
        span = math.hypot(max(xs) - min(xs), max(ys) - min(ys))
        assert span > 10.0, f"Band {b} dither shift too small: {span:.1f} px"

    # 4. Verify 13-day astrometric stability (rules out Solar System bodies)
    assert len(ast) == 5
    max_shift = max(float(r["total_shift_mas"]) for r in ast)
    assert max_shift <= 30.0, f"13-day motion exceeds 30 mas: {max_shift:.1f} mas"

    # 5. Recompute 8-band 2023 SED chi^2 directly from sed_plot.csv (with 5% systematic floor)
    sed_23 = [r for r in sed if r["flux_2023_nJy"].strip() != ""]
    assert len(sed_23) == 8
    chi2_sn = 0.0
    chi2_lya = 0.0
    for r in sed_23:
        f = float(r["flux_2023_nJy"])
        s = float(r["sigma_nJy"])
        s_eff = math.hypot(s, 0.05 * max(f, 0.0))
        chi2_sn += ((f - float(r["model_sn_z640_nJy"])) / s_eff) ** 2
        chi2_lya += ((f - float(r["model_lya_z151_nJy"])) / s_eff) ** 2
    assert abs(chi2_sn - results["sed_models_8band_2023"]["uv_blanketed_sn_best"]["chi2"]) < 0.08
    assert abs(chi2_lya - results["sed_models_8band_2023"]["z_gt_10_lya_break_transient"]["chi2"]) < 0.08

    print("PASS: M1149-V16-SN1 offline verification succeeded.")
    print(f"  2023 LW plateau (4-band ivar mean): {lw_mean:.2f} +/- {lw_sig:.2f} nJy ({lw_mean/lw_sig:.1f} sigma)")
    print(f"  Simultaneous 2023-05-28 F150W dropout: F150W={f150:+.2f}+/-{s150:.2f} ({snr_150:+.2f}s) vs F356W={f356:.2f}+/-{s356:.2f} ({snr_356:.2f}s) -> F150W-F356W > {brk_2sig:.2f} mag (2s)")
    print(f"  2023->2025 disappearance (F356W-F360M): dF = +{df_36:.2f} +/- {sig_36:.2f} nJy (+{snr_drop:.2f}s), fade > {fade_2sig:.2f} mag (2s), host > {m360_2sig:.2f} AB (2s)")
    print(f"  Stage-2 *_cal.fits dithers: {n_pos_23}/15 positive in 2023 -> {n_pos_25}/6 in 2025 (DQ=4194308: {n_dq419_core}/12 F200W-F410M; DQ=32772: {n_dq32772}/21)")
    print(f"  13-day astrometric stability: max shift = {max_shift:.1f} mas across 5 bands / 3 dates")
    print(f"  8-band SED chi^2: UV-blanketed SN (z=6.40) = {chi2_sn:.2f} | LyA-break transient (z=15.1) = {chi2_lya:.2f}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
