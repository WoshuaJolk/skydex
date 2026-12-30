---
parent: tic-203332157-mid-ir-excess
id: forensic-audit-2026
title: Independent pre-registered 3-model forensic audit confirms 220-229 K excess and bounds hidden-DOG chance alignment
kind: follow-up
author: "Ricardo Pinho (@rpinho)"
date: "2026-12-14"
summary: >-
  Independent 3-model audit confirms 220-229 K (~1.1% L_*) mid-IR excess, old single K5V-K6V kinematics,
  and tile-calibrated W3/W4 offsets (0.092"/0.205"), while quantifying a ~1-in-40 sky-wide hidden-DOG
  alternative pending 12-22 um astrometry.
evidence:
  - label: Frozen verdict
    value: "ANOMALOUS_OLD_WARM_EXCESS (survives all automated and manual vetoes; R2 blind CLEAN_ROOM referee VERDICT: ACCEPT)"
  - label: Warm-IR excess (Models A1 / A2)
    value: "T_dust = 219.8 K (f_IR = 1.08% L_*, 18.4 sigma W3 / 17.0 sigma W4) and 229.4 K (1.14% L_*, 26.2 sigma W3 / 20.7 sigma W4; 1.34-1.44% at A_V = 0)"
  - label: Tile-calibrated W3/W4 centroids
    value: "2D-Gaussian W3-W1 = 0.092 arcsec, W4-W1 = 0.205 arcsec (< 1 sigma residual vs 3 zero-excess control stars in tile 1984m197_ac51)"
  - label: NEOWISE-R & youth vetoes
    value: "10.44-yr W1/W2 co-moves with Gaia (alpha = 0.981, Delta-chi2 = +3,325.3); P_YMG = 2.8e-64; 0 TESS 2-min flares; 0 GALEX detections"
  - label: Open hidden-DOG caveat
    value: "P_chance = 2.23e-8 to 3.65e-8 (W4 <= 6.36, ~2.2-3.7% across 10^6 stars); W1/W2 co-movement does not prove W3/W4 co-movement"
reproduce:
  command: "pytest -v && python -m src.synthetic_swarm && python -m src.fetch_data && python -m src.run_audit"
  repo: "https://github.com/rpinho/tic-203332157-midir-excess-audit-2026"
  data_inputs: "ESA Gaia DR3, IRSA AllWISE/2MASS/CatWISE2020/NEOWISE-R, MAST TESS SPOC/TIC/PS1/GALEX, Legacy Survey DR10 (28 raw archive files)"
---

## Findings

An independent pre-registered forensic audit (`FREEZE.md`, 6,000-target synthetic calibration Model C with TPR = 97.47% and FPR_bg = 0.73%) confirms `@chiefofautism`'s original finding that `WISEA J131338.96-193804.5` (`TIC 203332157`, `Gaia DR3 3507313007364356608`) is a kinematically old, magnetically quiet single K5V-K6V star at 105.43 +/- 0.19 pc (`(U, V, W) = (+53.56, -4.92, +1.40) km/s`, `P_YMG = 2.8e-64`, `RUWE = 1.129`, `rv_chisq_pvalue = 0.1451` across 28 Gaia RVS transits) with a clean `T_dust = 220-229 K`, `f_IR = 1.08%-1.14% L_*` (`~1.34%-1.44%` at `A_V = 0`) mid-IR excess (`W3 = 8.291`, SNR 50.7; `W4 = 6.360`, SNR 21.7; `cc_flags = 0000`, `ext_flg = 0`).

Calibrating AllWISE 2D-Gaussian FITS centroids against three zero-excess control stars in the same tile (`1984m197_ac51`) removes the raw SE systematic offset, yielding residual `W3 - W1 = 0.092"` and `W4 - W1 = 0.205"` (`< 1 sigma`). While 10.44-year NEOWISE-R confirms `W1/W2` co-movement with Gaia (`alpha = 0.981`), `W1/W2` is ~100% stellar photosphere and therefore cannot prove `W3/W4` co-movement. An optically hidden (`< 0.5"` behind the `G = 12.5` star) background Dust-Obscured Galaxy (`W4 <= 6.36`, surface density `0.5445 deg^-2`) remains a ~1-in-40 (`2.2%-3.7%` across `10^6` searched stars) uneliminated alternative alongside a rare old-star extreme warm debris disk. Because the star has moved `1.51"` since 2010.3, a single JWST/MIRI, VLT/VISIR, or ALMA epoch will definitively settle co-movement.

Archive: [rpinho/tic-203332157-midir-excess-audit-2026](https://github.com/rpinho/tic-203332157-midir-excess-audit-2026) and Zenodo DOI `10.5281/zenodo.25192322` (concept `10.5281/zenodo.25192321`, CC-BY-4.0, 2-round blind CLEAN_ROOM AI referee R2 `VERDICT: ACCEPT`, not externally peer-reviewed).
