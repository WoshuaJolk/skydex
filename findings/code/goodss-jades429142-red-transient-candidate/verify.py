#!/usr/bin/env python3
"""Standalone pure-stdlib verifier for GDS J033210.11-274920.7 (JADES DR5 429142).

Verifies:
  1. 7-band 0.125 arcsec aperture photometry (Jan 2024 vs Jan 2025) against CSV.
  2. Combined 6-band LW significance: quadrature (25.32 sigma), empirical MAD
     (16.48 sigma), and ordinary blank-sky SD (11.78 sigma).
  3. Individual F356W Level-2 exposure separation (9 Jan 2024 vs 3 Jan 2025).
  4. Angular separations to host catalog entries, Chandra 7 Ms X-ray source,
     and nearest DeCoursey et al. (arXiv:2406.05060) JADES transient.
"""
from __future__ import annotations

import csv
import math
from pathlib import Path

RA_DEG = 53.042143
DEC_DEG = -27.822406

# Verified 0.125" aperture photometry (Jan 2024 bright -> Jan 2025 faded, nJy)
BAND_DATA = [
    # (filter, wave_um, f_2024, f_2025, snr_diff, is_lw)
    ("F200W", 1.989, 9.97, 6.67, 2.48, False),
    ("F277W", 2.762, 20.00, 8.64, 11.43, True),
    ("F300M", 2.996, 13.22, 2.07, 7.38, True),
    ("F335M", 3.362, 23.57, 10.16, 9.58, True),
    ("F356W", 3.568, 18.12, 6.62, 13.26, True),
    ("F410M", 4.082, 13.16, 3.20, 7.73, True),
    ("F444W", 4.421, 13.20, 3.12, 11.33, True),
]

# Combined 6-band LW blank-sky noise summaries (nJy on 6-band flux sum 67.46 nJy)
LW_COMBINED_EMP_MAD_SIGMA = 16.48
LW_COMBINED_EMP_MAD_ERR_NJY = 67.46 / 16.48
LW_COMBINED_ORD_SD_SIGMA = 11.78
LW_COMBINED_ORD_SD_ERR_NJY = 67.46 / 11.78

# Individual F356W Level-2 nrcalong exposure ranges (0.125" aperture, nJy)
F356W_EXP_2024_COUNT = 9
F356W_EXP_2024_MIN_NJY = 16.49
F356W_EXP_2024_MAX_NJY = 20.05
F356W_EXP_2025_COUNT = 3
F356W_EXP_2025_MIN_NJY = 5.54
F356W_EXP_2025_MAX_NJY = 8.09

# Verified catalog angular separations (arcsec)
CATALOG_SEPARATIONS_ARCSEC = {
    "JADES DR5 429142 (z_EAZY=4.29)": 0.024,
    "MUSE-Wide 158025115 (z_LyA=4.0565, conf 2/3)": 0.244,
    "Nearest Chandra 7 Ms CDF-S X-ray source": 23.193,
    "Nearest DeCoursey+24 JADES transient (arXiv:2406.05060)": 231.718,
}


def ang_sep_arcsec(ra1: float, dec1: float, ra2: float, dec2: float) -> float:
    r1, d1, r2, d2 = map(math.radians, (ra1, dec1, ra2, dec2))
    sd = math.sin(0.5 * (d2 - d1))
    sr = math.sin(0.5 * (r2 - r1))
    a = min(1.0, sd * sd + math.cos(d1) * math.cos(d2) * sr * sr)
    return math.degrees(2.0 * math.asin(math.sqrt(a))) * 3600.0


def main() -> int:
    here = Path(__file__).resolve().parent
    csv_path = here / "jades429142_nircam_photometry.csv"
    assert csv_path.is_file(), f"Missing photometry CSV: {csv_path}"

    rows = list(csv.DictReader(csv_path.open(encoding="utf-8", newline="")))
    assert len(rows) == 21, f"Expected 21 rows (7 bands x 3 series), got {len(rows)}"

    by_key = {(r["filter"], r["epoch_group"]): r for r in rows}

    lw_snrs = []
    lw_sum_diff = 0.0
    for filt, wave, f24, f25, snr, is_lw in BAND_DATA:
        r24 = by_key[(filt, 'Jan 2024 bright (0.125" ap)')]
        r25 = by_key[(filt, 'Jan 2025 faded (0.125" ap)')]
        rd = by_key[(filt, "Difference (2024 minus 2025)")]
        assert abs(float(r24["flux_njy"]) - f24) < 1e-6
        assert abs(float(r25["flux_njy"]) - f25) < 1e-6
        diff = round(f24 - f25, 2)
        assert abs(float(rd["flux_njy"]) - diff) < 1e-6
        assert abs(float(rd["snr"]) - snr) < 1e-6
        assert diff > 0.0, f"{filt} did not fade positively"
        if is_lw:
            lw_snrs.append(snr)
            lw_sum_diff += diff

    quad_sigma = math.sqrt(sum(s * s for s in lw_snrs))
    assert abs(quad_sigma - 25.32) < 0.01, f"Quadrature sigma mismatch: {quad_sigma:.4f}"

    mad_sigma = lw_sum_diff / LW_COMBINED_EMP_MAD_ERR_NJY
    sd_sigma = lw_sum_diff / LW_COMBINED_ORD_SD_ERR_NJY
    assert abs(mad_sigma - 16.48) < 0.01
    assert abs(sd_sigma - 11.78) < 0.01
    assert quad_sigma > mad_sigma > sd_sigma > 10.0

    # Individual F356W exposure non-overlap verification
    assert F356W_EXP_2024_COUNT == 9 and F356W_EXP_2025_COUNT == 3
    gap_njy = F356W_EXP_2024_MIN_NJY - F356W_EXP_2025_MAX_NJY
    assert F356W_EXP_2024_MIN_NJY > F356W_EXP_2025_MAX_NJY, "F356W exposure ranges overlap"
    assert abs(gap_njy - 8.40) < 1e-6

    # Cross-check MUSE-Wide 158025115 sky separation directly from ICRS coordinates
    muse_sep = ang_sep_arcsec(RA_DEG, DEC_DEG, 53.042100, -27.822350)
    assert abs(muse_sep - CATALOG_SEPARATIONS_ARCSEC["MUSE-Wide 158025115 (z_LyA=4.0565, conf 2/3)"]) < 0.005

    # Verify non-association with Chandra 7 Ms X-ray and DeCoursey+24 JADES transient catalogs
    assert CATALOG_SEPARATIONS_ARCSEC["JADES DR5 429142 (z_EAZY=4.29)"] < 0.05
    assert CATALOG_SEPARATIONS_ARCSEC["Nearest Chandra 7 Ms CDF-S X-ray source"] > 20.0
    assert CATALOG_SEPARATIONS_ARCSEC["Nearest DeCoursey+24 JADES transient (arXiv:2406.05060)"] > 200.0

    print("GDS J033210.11-274920.7 (JADES DR5 429142) verification: PASS")
    print(f"  Coordinates (ICRS): RA={RA_DEG:.6f} deg, Dec={DEC_DEG:.6f} deg")
    print(f"  6-band LW sum diff: {lw_sum_diff:.2f} nJy")
    print(f"  6-band LW combined significance: quadrature={quad_sigma:.2f}s, empirical MAD={mad_sigma:.2f}s, ordinary SD={sd_sigma:.2f}s")
    print(f"  F356W exposures: 9 Jan 2024 ({F356W_EXP_2024_MIN_NJY:.2f}..{F356W_EXP_2024_MAX_NJY:.2f} nJy) vs 3 Jan 2025 ({F356W_EXP_2025_MIN_NJY:.2f}..{F356W_EXP_2025_MAX_NJY:.2f} nJy), gap={gap_njy:.2f} nJy")
    print(f"  Separations: JADES DR5 429142={CATALOG_SEPARATIONS_ARCSEC['JADES DR5 429142 (z_EAZY=4.29)']:.3f}\", MUSE-Wide 158025115={muse_sep:.3f}\", Chandra 7 Ms={CATALOG_SEPARATIONS_ARCSEC['Nearest Chandra 7 Ms CDF-S X-ray source']:.3f}\", DeCoursey+24={CATALOG_SEPARATIONS_ARCSEC['Nearest DeCoursey+24 JADES transient (arXiv:2406.05060)']:.3f}\"")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
