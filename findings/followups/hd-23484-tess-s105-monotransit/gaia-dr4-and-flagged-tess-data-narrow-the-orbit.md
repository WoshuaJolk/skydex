---
parent: hd-23484-tess-s105-monotransit
id: gaia-dr4-and-flagged-tess-data-narrow-the-orbit
title: "Gaia DR4 astrometry, recovered TESS data, and 2027 follow-up windows for HD 23484"
kind: follow-up
author: "Wayde Lyle (@waydelyle)"
date: "2026-12-29"
summary: "No second transit found. Recovered TESS data exclude tested S105-like periods 20-67.4 d (81.0% allowed in 145-175 d). Gaia DR4 excludes >1.2 M_J at 95% orientation over 0.74-5.5 AU outside the 357-375 d parallax notch. 2027 windows: Dome C Apr-Jun and CHEOPS Sep-Dec."
images:
  figure: "findings/followups/hd-23484-tess-s105-monotransit/assets/gaia-dr4-and-flagged-tess-data-narrow-the-orbit/hd23484_followup_diagnostics.png"
  figure_caption: "HD 23484 follow-up diagnostics: (A) TESS tested-grid (P >= 20 d) allowed periods and transit-shape posterior (circular median 154.8 d); (B) S105 transit vs rejected dips, Sector 4 off-silicon check, and 365/365 flagged SAP injection recoveries; (C) Gaia DR4 astrometry and RV companion mass limits highlighting the 357-375 d annual parallax notch; (D) 2027 Dome C, mid-latitude, and CHEOPS observability windows."
reproduce:
  command: "python3 findings/followups/hd-23484-tess-s105-monotransit/code/gaia-dr4-and-flagged-tess-data-narrow-the-orbit/reproduce.py"
  files:
    - path: "findings/followups/hd-23484-tess-s105-monotransit/code/gaia-dr4-and-flagged-tess-data-narrow-the-orbit/reproduce.py"
      label: "Standalone verifier (offline check + optional --fetch archive retrieval)"
    - path: "findings/followups/hd-23484-tess-s105-monotransit/code/gaia-dr4-and-flagged-tess-data-narrow-the-orbit/gaia_dr4_mass_limits.csv"
      label: "Seeded Gaia DR4 circular companion mass limits (145-10000 d, 1-d grid across 345-385 d)"
    - path: "findings/followups/hd-23484-tess-s105-monotransit/code/gaia-dr4-and-flagged-tess-data-narrow-the-orbit/epoch_astrometry_flat.csv"
      label: "Gaia DR4 DataLink along-scan CCD epoch astrometry (784 AGIS observations, 90 transits)"
    - path: "findings/followups/hd-23484-tess-s105-monotransit/code/gaia-dr4-and-flagged-tess-data-narrow-the-orbit/gaia_dr4_epoch_rv_47.csv"
      label: "Gaia DR4 single-star epoch radial velocities (47 epochs)"
    - path: "findings/followups/hd-23484-tess-s105-monotransit/code/gaia-dr4-and-flagged-tess-data-narrow-the-orbit/feros_qc_manifest.csv"
      label: "Per-exposure QC manifest for all 208 public ESO Phase 3 FEROS spectra"
    - path: "findings/followups/hd-23484-tess-s105-monotransit/code/gaia-dr4-and-flagged-tess-data-narrow-the-orbit/feros_clean_rvs_final.csv"
      label: "131 lamp- and BERV-corrected FEROS RVs (87 Avi Agola + 44 strictly new)"
    - path: "findings/followups/hd-23484-tess-s105-monotransit/code/gaia-dr4-and-flagged-tess-data-narrow-the-orbit/coralie_38_rvs.csv"
      label: "38 public ESO CORALIE RVs (COR98, COR07, COR14)"
    - path: "findings/followups/hd-23484-tess-s105-monotransit/code/gaia-dr4-and-flagged-tess-data-narrow-the-orbit/ephemeris_2027_table.csv"
      label: "2027 Earth-arrival transit ephemeris and site visibility (266 rows; 154.8 d median anchor)"
    - path: "findings/followups/hd-23484-tess-s105-monotransit/code/gaia-dr4-and-flagged-tess-data-narrow-the-orbit/master_results.json"
      label: "Consolidated machine-readable summary of all derived metrics"
  data_inputs: "TESS SPOC light curves (S31, S97, S105, S106, S107), QLP S97 blocks 3-4, and S04 TESSCut (MAST); Gaia DR4 source, epoch astrometry, epoch RVs, and epoch photometry (ESA); public FEROS and CORALIE spectra (ESO archive)"
evidence:
  - label: "Second transit"
    value: "None found; 14 other candidate TESS dips checked and rejected"
  - label: "TESS tested-grid exclusion (P >= 20 d)"
    value: "0.00% allowed below 67.402 d for S105-like transits; 81.02% allowed in 145-175 d"
  - label: "Gaia DR4 circular mass limits (median / p95)"
    value: "0.282 / 0.353 M_J at 1000 d, 0.213 / 0.276 M_J at 1500 d, 0.473 / 1.077 M_J at 5000 d (Delta chi2 = 11.83)"
  - label: "Annual parallax resonance notch"
    value: "357-375 d (0.94-0.97 AU): p95 exceeds 1.2 M_J, reaching 1.424 M_J (profile) / 1.374 M_J (11.83) at 365 d"
  - label: "ESO FEROS + CORALIE archive"
    value: "208 public FEROS (71 new beyond Avi Agola; 44 pass QC) + 38 CORALIE; 145-175 d cap 0.250 typical / 0.487 worst M_J; 31 proprietary 2026 FEROS release in 2027"
  - label: "Transit-shape period posterior"
    value: "154.8 (+14.4/-8.8) d circular; 154.8 (+58.2/-53.3) d eccentric (90% interval 75.7-381.8 d; prior-sensitive)"
  - label: "2027 follow-up windows (145-175 d)"
    value: "Stage 1 Dome C 2027-04-18 to 06-17 (45.3% full at alt > 20 deg); Stage 2 CHEOPS 2027-09-21 to 12-12 (92.92% geometric coverage)"
viewer_data:
  plot:
    made_from: {"file": "findings/followups/hd-23484-tess-s105-monotransit/code/gaia-dr4-and-flagged-tess-data-narrow-the-orbit/gaia_dr4_mass_limits.csv", "x": "period_d", "line": ["sens1183_median_mj", "sens1183_p95_mj", "profile9_p95_mj"], "log": "xy"}
    mode: "scatter"
    x_label: "Orbital period (days)"
    y_label: "Gaia DR4 sensitivity (Delta chi2 = 11.83), median"
    x_log: true
    y_log: true
    highlight_x: [357.0, 375.0]
    series:
      - label: "Gaia DR4 sensitivity (Delta chi2 = 11.83), median"
        style: line
        points:
          [[145, 0.969], [150.1, 0.938], [160, 0.91], [160.84, 0.905], [166.49, 0.889], [172.35, 0.89], [175, 0.886], [184.68, 0.863],
           [191.17, 0.846], [197.9, 0.818], [204.85, 0.782], [212.06, 0.767], [219.51, 0.748], [227.23, 0.721], [235.22, 0.705], [243.49, 0.696],
           [250, 0.683], [260.91, 0.656], [270.09, 0.639], [279.58, 0.627], [289.41, 0.614], [300, 0.597], [310.12, 0.588], [321.03, 0.583],
           [344, 0.593], [349, 0.589], [350, 0.589], [351, 0.587], [352, 0.587], [355, 0.584], [356, 0.584], [362, 0.578],
           [363, 0.576], [364, 0.575], [365, 0.575], [365.25, 0.574], [367, 0.571], [372, 0.566], [373, 0.564], [381, 0.555],
           [382, 0.553], [385, 0.55], [388, 0.546], [400, 0.524], [415.77, 0.494], [445.53, 0.459], [477.43, 0.44], [511.6, 0.421],
           [548.22, 0.401], [587.46, 0.385], [629.51, 0.369], [674.58, 0.353], [722.86, 0.335], [774.6, 0.321], [889.47, 0.299], [953.14, 0.289],
           [1000, 0.281], [1021.36, 0.278], [1094.47, 0.265], [1256.77, 0.238], [1346.73, 0.226], [1443.13, 0.217], [1500, 0.213], [1657.12, 0.207],
           [1775.74, 0.206], [1902.85, 0.208], [2039.05, 0.212], [2185.01, 0.219], [2341.41, 0.227], [2509.01, 0.238], [2688.61, 0.25], [2881.06, 0.265],
           [3087.29, 0.282], [3308.28, 0.301], [3798.85, 0.347], [4070.77, 0.374], [4362.16, 0.404], [4674.41, 0.438], [5009, 0.474], [5751.77, 0.56],
           [6604.67, 0.664], [7077.43, 0.724], [8126.91, 0.863], [10000, 1.127]]
      - label: "Gaia DR4 sensitivity (Delta chi2 = 11.83), 95% orientation"
        style: line
        points:
          [[145, 1.191], [150.1, 1.183], [155.38, 1.16], [160, 1.114], [160.84, 1.11], [166.49, 1.092], [172.35, 1.077], [175, 1.08],
           [178.41, 1.079], [184.68, 1.058], [191.17, 1.334], [197.9, 1.078], [204.85, 0.983], [212.06, 0.949], [219.51, 0.926], [235.22, 0.87],
           [243.49, 0.851], [250, 0.843], [260.91, 0.833], [270.09, 0.804], [279.58, 0.774], [310.12, 0.727], [321.03, 0.721], [332.32, 0.726],
           [344, 0.811], [346, 0.851], [347, 0.874], [349, 0.926], [356, 1.167], [358, 1.236], [359, 1.268], [360, 1.299],
           [361, 1.325], [362, 1.346], [364, 1.372], [365.25, 1.374], [367, 1.363], [368, 1.346], [370, 1.292], [371, 1.262],
           [373, 1.192], [376, 1.089], [379, 0.987], [383, 0.876], [385, 0.827], [388, 0.767], [400, 0.662], [415.77, 0.61],
           [445.53, 0.562], [477.43, 0.547], [511.6, 0.523], [548.22, 0.498], [722.86, 0.417], [774.6, 0.401], [830.05, 0.387], [889.47, 0.376],
           [953.14, 0.363], [1000, 0.352], [1021.36, 0.348], [1094.47, 0.331], [1256.77, 0.298], [1346.73, 0.284], [1443.13, 0.277], [1500, 0.276],
           [1546.43, 0.276], [1657.12, 0.281], [1775.74, 0.29], [1902.85, 0.303], [2000, 0.315], [2185.01, 0.344], [2341.41, 0.37], [2688.61, 0.441],
           [2881.06, 0.485], [3000, 0.514], [3308.28, 0.589], [3798.85, 0.722], [4000, 0.777], [4070.77, 0.799], [4362.16, 0.884], [4674.41, 0.974],
           [5000, 1.077], [5009, 1.078], [5367.55, 1.191], [5751.77, 1.322], [6163.48, 1.46], [7584.04, 1.96], [8708.64, 2.376], [10000, 2.873]]
      - label: "Gaia DR4 residual profile (Delta chi2 = 9), 95% orientation"
        style: line
        points:
          [[145, 1.587], [150.1, 1.496], [155.38, 1.357], [160, 1.315], [166.49, 1.427], [172.35, 1.433], [175, 1.363], [178.41, 1.206],
           [184.68, 0.993], [191.17, 1.343], [197.9, 1.224], [204.85, 1.183], [212.06, 1.132], [219.51, 1.133], [227.23, 1.123], [235.22, 1.1],
           [243.49, 1.093], [250, 1.036], [252.05, 1.013], [260.91, 0.94], [270.09, 0.909], [279.58, 0.885], [289.41, 0.873], [300, 0.846],
           [310.12, 0.777], [321.03, 0.697], [332.32, 0.724], [344, 0.873], [348, 0.951], [350, 1.001], [353, 1.076], [354, 1.11],
           [356, 1.188], [358, 1.265], [360, 1.334], [361, 1.365], [362, 1.393], [363, 1.409], [364, 1.42], [366, 1.428],
           [367, 1.423], [368, 1.41], [369, 1.395], [370, 1.371], [372, 1.314], [374, 1.242], [376, 1.186], [378, 1.127],
           [379, 1.101], [383, 1.015], [385, 0.98], [388, 0.939], [400, 0.826], [445.53, 0.562], [477.43, 0.582], [500, 0.617],
           [511.6, 0.627], [548.22, 0.624], [587.46, 0.593], [629.51, 0.547], [674.58, 0.5], [722.86, 0.464], [830.05, 0.412], [889.47, 0.393],
           [1000, 0.374], [1021.36, 0.37], [1094.47, 0.355], [1172.81, 0.336], [1256.77, 0.317], [1346.73, 0.3], [1443.13, 0.29], [1500, 0.286],
           [1546.43, 0.285], [1657.12, 0.284], [1775.74, 0.287], [1902.85, 0.295], [2039.05, 0.306], [2185.01, 0.32], [2341.41, 0.339], [2509.01, 0.362],
           [2688.61, 0.391], [2881.06, 0.425], [3000, 0.449], [3087.29, 0.464], [3308.28, 0.512], [3798.85, 0.627], [4000, 0.675], [4070.77, 0.695],
           [4362.16, 0.77], [5009, 0.937], [5367.55, 1.04], [6163.48, 1.271], [6604.67, 1.402], [7077.43, 1.553], [7584.04, 1.715], [9332.01, 2.287],
           [10000, 2.51]]
---

## Findings

**No second transit has been detected, so the orbital period remains unconstrained and HD 23484 (TIC 129887847) remains a planetary candidate.** Building on Wayde Lyle's original TESS Sector 105 discovery (`T0 = 4223.88895 +/- 0.00036 BTJD`, `6003 ppm`, `T14 = 4.64 h`) and Avi Agola's archival CORALIE and FEROS radial-velocity follow-up (which established the Saturn-mass cap, simultaneous lamp drift calibration, and FEROS barycentric correction), this follow-up adds three updates: a flagged-cadence TESS window function, a Gaia DR4 epoch astrometry and radial-velocity analysis, and Earth-arrival 2027 follow-up ephemerides.

### 1. TESS period window (scoped to tested grid P >= 20 d and S105-like transits)

Standard quality-0 PDCSAP light curves discard bright-star cadences flagged for scattered light and momentum dumps. For HD 23484 (`V = 6.99`), the flagged SAP blocks remain photometrically usable: planting 365 synthetic S105-like transits across the 13 worst flagged SAP blocks yields 365/365 recoveries (minimum SNR 10.88). Adding flagged SAP plus the vetted flagged QLP Sector 97 blocks 3 and 4 (omitting unvetted QLP blocks 1 and 2) closes the residual `52.46-52.51 d` crack (`147/147` QLP block 3 injections recovered above `8.13 sigma`, minimum `9.64 sigma` across `52.46-52.51 d`).

Restricted strictly to the **tested period grid (`P >= 20 d`)** and **strictly periodic S105-like transits** (`6003 ppm` depth, `4.64 h` duration, cadence-weighted template squared energy `E_frac >= 0.35`, peak template `>= 0.5`, period excluded at completeness `>= 0.95`), `0.00%` of tested periods below `67.402 d` survive:

| Tested period range (days) | Allowed, PDCSAP only | Allowed, final (PDCSAP + flagged SAP + QLP S97 blocks 3-4) |
|---|---|---|
| 20 to 67.402 | 2.42% | **0.00%** |
| 67.402 to 118 | 49.44% | 41.54% |
| 118 to 145 | 17.44% | 2.45% |
| **145 to 175** | **83.73%** | **81.02%** |
| 175 to 300 | 58.29% | 49.40% |

The favored `145-175 d` region remains mostly open, dominated by three wide islands (`148.53-157.99 d`, `159.95-171.16 d`, and `173.28-186.72 d`, the third extending beyond `175 d`). Fourteen other candidate TESS dips were vetted and all 14 are rejected as stray light, data gaps, or PDCSAP edge artifacts (`6003 ppm` excluded at `>= 4.7 sigma` each; e.g. BTJD `4260.381` has only 9 central points and SAP depth ~98 ppm). Sector 4 provides no constraint because the star fell at raw detector column `2129.4`, `37` pixels past the last science column `2092` (median cutout flux `-0.0028 e/s`).

### 2. Gaia DR4 epoch astrometry and annual parallax resonance notch

Gaia DR4 (released 2 December 2026) provides `784` AGIS-selected along-scan (AL) CCD observations over `90` transits for `Gaia DR4 4856592239127350400`. A 5-parameter weighted least-squares fit yields `chi^2 = 1142.63` (versus catalogue `1142.37`, which also fits pseudocolour), parallax `61.78324 mas`, and proper motion `(209.02186, 289.30287) mas/yr`. Maximum-likelihood noise modeling gives excess AL scatter of `0.07145 mas` per CCD and `0.02742 mas` shared per transit (whitened GLS `chi^2 = 756.56`). A four-parameter circular orbital scan over `20-5000 d` peaks near `61.0 d` at `Delta chi^2 = 13.76` (local `p = 0.0081`), which is not significant after accounting for trial factors.

Circular companion mass upper limits are computed from a single seeded `2^17 = 131,072`-draw scrambled Sobol sample (`seed = 124`) over isotropic orientations (signed `cos i`, node, phase) with `M_star = 0.85879 M_sun`, negligible companion flux, and all five astrometric parameters (including parallax) projected out of both the whitened data and orbital templates. We report both standard conventions (which answer different questions; orientation `p95` is pointwise per period, not simultaneous across periods):
- **Sensitivity (`Delta chi^2 = 11.83`)**: two-parameter null-residual threshold `sqrt(11.83) / ||b||`.
- **Residual profile (`Delta chi^2 = 9`)**: nonnegative mass profile upper endpoint `(q + sqrt(9 + min(0, q)^2)) / ||b||`, where `q = (b . r) / ||b||`.

| Period (days) | Semi-major axis (AU) | Sensitivity (`Delta chi^2 = 11.83`) median / p95 (`M_J`) | Residual profile (`Delta chi^2 = 9`) median / p95 (`M_J`) |
|---|---|---|---|
| 365 | 0.95 | 0.575 / **1.374** | 0.526 / **1.424** |
| 1000 | 1.86 | 0.281 / 0.352 | 0.247 / 0.374 |
| 1500 | 2.44 | 0.213 / 0.276 | 0.184 / 0.286 |
| 2000 | 2.95 | 0.211 / 0.315 | 0.184 / 0.303 |
| 3000 | 3.87 | 0.275 / 0.514 | 0.240 / 0.449 |
| 5000 | 5.44 | 0.473 / 1.077 | 0.414 / 0.935 |
| 10000 | 8.63 | 1.127 / 2.873 | 0.986 / 2.510 |

**Annual parallax degeneracy disclosure:** Gaia DR4 does **not** provide an uninterrupted `1.2 M_J` exclusion across `0.74-5.5 AU`. Near `P = 1 yr`, orbital motion becomes strongly degenerate with annual parallax (at `365.25 d`, the smallest and largest projected orbital information eigenvalues are `0.47` and `12433.9`). On a daily grid, the residual-profile `p95` exceeds `1.2 M_J` across **`357-375 d`** (`0.94-0.97 AU`), peaking at `1.424 M_J` at `365 d`, and the `Delta chi^2 = 11.83` sensitivity `p95` exceeds `1.2 M_J` across **`357-372 d`**, peaking at `1.374 M_J` at `365 d`. Outside that annual notch, `95%` of circular orientations exclude companions above `1.2 M_J` across `250-5084 d` (`0.74-5.5 AU`). For eccentric orbits (`e = 0.6`), the `p95` cap relaxes modestly (e.g. `0.47 M_J` at `1000 d`, `1.97 M_J` at `5000 d`). All `47` Gaia DR4 single-star epoch RVs are consistent with a constant velocity (sample SD `162.52 m/s`, weighted constant `chi^2 = 48.81 / 46`, `p = 0.361`).

### 3. ESO FEROS archive census, WLC failure reconciliation, and RV limits

Querying ESO ObsCore confirms **`208` public Phase 3 FEROS spectra** (`137` used by Avi Agola plus **`71` strictly new** spectra beyond Avi's sample), **`38` public CORALIE spectra**, and **`31` proprietary 2026 raw FEROS science exposures** (`12` from `116.29FW.001` releasing `2027-02-06` to `2027-03-15`, and `19` from `117.2ASJ.001` releasing `2027-09-07` to `2027-12-29`). The complete per-exposure accounting for all `208` public FEROS products is published in `feros_qc_manifest.csv`:

- **WLC failure reconciliation (`8` vs `10`):** Among the `71` strictly new Phase 3 spectra, **`8`** exceed `0.02 A` on fiber 1 (`ESO PRO REC1 WLC QC FIB1 LINE RESIDRMS > 0.02 A`), all within 2024 program `112.265E.001`. **`2`** additional exposures in `112.265E.001` (`ADP.2024-11-20T12:24:38.029` and `ADP.2024-11-21T14:13:22.380`) pass fiber 1 (`0.0040 A` and `0.0104 A`) but fail fiber 2 (`WLC QC FIB2 LINE RESIDRMS = 0.0239 A` and `0.0254 A`), yielding **`10`** WLC-failed exposures in `112.265E.001` under `max(FIB1, FIB2) > 0.02 A`. Two 2018 new spectra (`0102.A-9008(A)`, `ADP.2019-01-11T11:34:15.232` and `.264`) also fail fiber 2 (`0.0215 A`), giving `12` new header-WLC rejections (plus `2` Avi-era exposures above `0.010 A`, for `14` header rejections total and `194` extracted).
- **Post-extraction QC:** Requiring centered simultaneous lamp blue-red agreement `< 80 m/s`, chunk RV error `< 20 m/s`, and a robust `4-sigma` (`>= 80 m/s`) outlier cut rejects `15` more new spectra (`7` lamp blue-red, `4` chunk error, `3` both, `1` outlier) and `48` Avi-era spectra, leaving **`44` clean strictly new FEROS RVs** (`+ 87` clean Avi-era FEROS = `131` FEROS + `38` CORALIE = `169` total RVs).
- **RV mass cap and `169.1 d` test:** Reproducing the Matern-3/2 GP analysis (`A = 18.7 m/s`, `ell = 2.6 d`, `NLL = 702.89`) directly from the attached lamp- and BERV-corrected table (`reproduce.py`) yields `145-175 d` circular 3-sigma caps of **`0.249 M_J` median / `0.487 M_J` worst** (matching Avi Agola's `0.26 / 0.52 M_J` cap). The `44` strictly new FEROS spectra alone give **`+6.16 +/- 9.81 m/s`** (`0.63 sigma`) at `169.1 d` (combined: `+9.68 +/- 3.31 m/s`, `2.93 sigma`; `14/400` wrong transit times match or exceed this). Thus the `169.1 d` feature remains a non-detection and serves only as the first priority test epoch.

### 4. Transit-shape period posterior and documented priors

Using the 20-s S105 light curve and Gaia DR4 FLAME Solution 1 (`0.8588 +/- 0.0313 M_sun`, `0.8091 +/- 0.0172 R_sun`, `rho_star = 2.286 g/cm^3`), conditioned on the final TESS window, gives a **circular-orbit median period of `154.8 (+14.4/-8.8) d`** (90% interval `116.3-182.1 d`). Using FLAME Solution 2 (`0.8707 M_sun`, `0.7975 R_sun`, `2.420 g/cm^3`) shifts the circular median to `160.4 (+17.0/-10.8) d`.

**Documented eccentric priors and sensitivity:** The eccentric posterior uses a Kipping `Beta(1.12, 3.09)` eccentricity prior, uniform argument of pericenter `omega`, periapse cut `a(1 - e) > 2.5 R_star`, period bounds `20 < P < 5000 d`, transit radius-ratio bound `k <= 0.15`, quadratic limb-darkening Gaussian priors `u1 = 0.415 +/- 0.10` and `u2 = 0.255 +/- 0.10`, and importance weights `P^-1` (occurrence) times `P^-1` (single-transit catch probability) times `1/a` (geometric transit probability) times the speed Jacobian `(1 + e sin omega)/(1 - e^2) * (P / v_tr)`. Under these priors the eccentric median is **`154.8 (+58.2/-53.3) d`** (90% interval `75.7-381.8 d`). This interval is prior-sensitive: changing the eccentricity prior (`Beta(0.867, 3.03)`) or period-weighting exponent (`-1.5` vs `-5/3` vs unweighted) shifts the median (`153-176 d`) and upper 90% tail (`339-794 d`).

## When to look in 2027

For `145-175 d`, the first repeat (`n = 1`) fell in `2026-11-24` to `2026-12-24` with no public photometry located. Two 2027 windows follow (`ephemeris_2027_table.csv` lists 266 Earth-arrival UTC rows including the updated `154.8 d` circular median anchor and the `169.1 d` RV-hint anchor):

| Window | Dates (145-175 d) | Facility & explicit visibility threshold | Coverage of surviving 145-175 d periods |
|---|---|---|---|
| Stage 1 (`n = 2`) | 2027-04-18 to 06-17 | Dome C, Antarctica (e.g. ASTEP), **star `alt > 20 deg`, Sun `< -12 deg`** | **45.3% full**, 65.6% at least half (drops to **1.7% full**, 29.2% >= half at `alt > 30 deg` / airmass `< 2`) |
| Stage 2 (`n = 3`) | 2027-09-10 to 12-09 | CHEOPS `115 deg` solar elongation (`2027-09-21 01:41` to `12-12 13:14 UTC`, `82.48 d`) | **92.92% geometric coverage** of uniformly weighted surviving centers (`90.30%` at `115.75 deg`); geometric visibility only, not scheduled coverage or detection probability (~50% per-orbit efficiency) |
| Stage 2 (`n = 3`) | 2027-09-10 to 12-09 | Mid-latitude south (La Silla, Paranal, Siding Spring, SAAO), `alt > 30 deg`, Sun `< -12 deg` | 34.9% full, 88.8% at least half (best site) |

- **Priority test period `169.1 d` (RV hint, not a detection):** Iterated geocentric Earth-arrival mid-transit times are **`2027-06-05 14:10:47 UTC`** (`n = 2`; `100%` visible from Dome C at `alt > 20 deg`, where star altitude is `23.4-26.5 deg` and Sun altitude `-29.7` to `-37.1 deg`, so `0%` meets `alt > 30 deg`) and **`2027-11-21 16:26:36 UTC`** (`n = 3`; inside CHEOPS `115 deg` window; `80%` visible from Siding Spring at `alt > 30 deg`). Period uncertainty (`168.75-169.33 d`, 1-sigma) spans `2027-06-04 21:22` to `2027-06-06 01:13 UTC` (`n = 2`) and `2027-11-20 15:14` to `2027-11-22 09:00 UTC` (`n = 3`).
- **Circular posterior median `154.8 d`:** Earth-arrival mid-transits fall at `2027-05-07 23:47:36 UTC` (`n = 2`, `30%` Dome C at `alt > 20 deg`) and `2027-10-09 18:50:38 UTC` (`n = 3`, CHEOPS window, `47%` Siding Spring).
- **Longer periods (`P > 180.5 d`):** The first repeat (`n = 1`) is still ahead on `2026-12-29`; `181-228 d` falls between `2026-12-30` and `2027-02-15`.
- **TESS future coverage:** Preliminary `tess-point` pointings show no return visit through Sector 134 (August 2028).

## Controls and proper-motion anomaly check

- **Bright-star frame spin (step that failed first):** A naive Gaia DR4 minus Hipparcos-2 comparison initially suggested a `> 3 sigma` proper-motion anomaly (`3.18` formal after spin, `1.58` with a `30 uas/yr` floor). Fitting the Gaia DR4 minus DR3 bright-star reference-frame spin on `18,798` common `G = 6-7.5` stars (`RUWE < 1.4`, iterative `180 uas/yr` clip) yields `(-30.48, -61.38, +14.93) uas/yr`, projecting to `(-30.37, +9.01) uas/yr` at HD 23484. Applied to the calibrated HGCA baseline extended with the DR3-to-DR4 position change, the residual proper-motion anomaly is `(+22.0, +34.6) uas/yr`: formal 2D Mahalanobis distance `2.23` (`p = 0.083`, `1.73` two-sided Gaussian sigma), dropping to `1.50` with an illustrative `20 uas/yr` systematic floor. There is no significant astrometric acceleration.
- **Gaia epoch photometry and stellar activity:** Two faint Gaia DR4 G-band points (`BTJD ~ 855.085` and `855.159`) alias to `168.44 d` but do not establish a transit. TESS Sector 97 Lomb-Scargle periodograms peak at `18.69-18.80 d` across SAP and PDCSAP (fewer than three cycles), supporting only a tentative `18-19 d` quasi-periodic rotational modulation.

## Limits and caveats

- HD 23484 b remains an unconfirmed candidate; nothing in this follow-up confirms a planetary origin.
- **Conditional disk tilt:** Combining a nominal `89.6 deg` transiting orbit with an assumed `82 deg` 3-sigma inclination ceiling for the Herschel debris disk gives a conditional mutual inclination of `>= 7.6 deg` (never a hard measured minimum, and unbounded above because orbital nodes are unknown).
- **External photometric archives:** Thirteen non-TESS archives were checked (`Gaia DR4 G`, `KELT-South`, `Hipparcos`, `ASAS-3`, `ASAS-SN`, `DASCH`, `SuperWASP`, `CHEOPS`, `NGTS`, `MASCARA/bRing/Evryscope`, `INTEGRAL OMC`, `ATLAS`, `AAVSO`). None of the public data retrieved can confirm or exclude a single `6003 ppm` dip (`ATLAS` requires login and `AAVSO` blocks automated queries).
- **Scheduling caveats:** ASTEP 2027 observing plans are unconfirmed, and CHEOPS achieves roughly `50%` per-orbit observing efficiency due to Earth occultations and SAA passages.

## Next steps

- Coordinate with the Dome C / ASTEP team regarding Stage 1 (`2027-04-18` to `06-17`, specifically `2027-06-05` for the `169.1 d` test epoch).
- Prepare a Stage 2 CHEOPS plus southern ground-network (Chile, Australia, South Africa) monitoring campaign for `2027-09-21` to `12-12`.
- Re-evaluate the `169.1 d` RV hint once the `31` proprietary 2026 FEROS spectra become public between February and December 2027.
