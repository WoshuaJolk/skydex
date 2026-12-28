---
id: 210p-christensen-jwst-spherex-gaseous-water
name: "Gaseous Water Fluorescence (2.64-2.71 um) in Comet 210P/Christensen Across JWST NIRSpec IFU and SPHEREx DR1"
short_description: "Gaseous H2O fluorescence (2.64-2.71 um) in comet 210P/Christensen across JWST PID 12499 & SPHEREx DR1 (A·E2 [PHYS])"
subtitle: "A·E2 [PHYS] (JWST 5/5 dithers 29.5 uJy, HITRAN r=0.987 + SPHEREx 1,231 uJy 19.1x MAD; 0.78 arcsec offset & MIRI null) · Astra R6"
claim: "Archival JWST Cycle 4 DD PID 12499 NIRSpec IFU cubes (2026-02-17 UTC, r_h=1.608 au, Delta=1.247 au; observers Qicheng Zhang, Matthew M. Knight, Quanzhi Ye) reveal structured gaseous H2O rovibrational fluorescence at 2.64-2.71 um on the moving source associated with Jupiter-family comet 210P/Christensen, accompanied by a two-channel spectrophotometric excess in SPHEREx DR1 L2 5.80 days earlier (2026-02-12 UTC; explicitly crediting Mathur 2026, Zenodo 25165860, whose lane_samples published the raw r=2 px fluxes for those same four exposures while comet_bands.csv flagged both 210P visits h2o_det=False due to coverage/star-cut criteria). In JWST S3D (0.30 arcsec aperture centered on the continuum peak), all 5/5 dithers are positive (mean 29.50 +/- 2.66 uJy, median 29.97 uJy, empirical r=0.9649 vs 22P/Kopff, signed 2.60-2.76 um flux 1.0154 +/- 0.0723e-18 W/m^2), matching a quadrupole-separated HITRAN H2-16O non-LTE cascade at r=0.9870 (30 K, R=100; leave-band-out RMSE 3.075/4.200 vs continuum-only 5.569/18.493 uJy; empirical two-Gaussian rival disclosed without chemical ID). Forensics pass 10/10 raw split-ramp slopes (0.191-0.213 DN/s), 20/20 opposite dithers, DQ=0 + prior-position exclusion (29.71 uJy), 1.13% 3-solar-analog spread, 0/729 shifted-wavelength nulls (0/3,645 indiv), and 0/140 false positives / 140/140 40-uJy correlated sky-blank recoveries. In SPHEREx DR1 (0693_1..4D4 at 2.574, 2.644, 2.715, 2.789 um from WCS-WAVE, audited <= 1.513 nm vs CWAVE/CBAND), r=2 px fluxes (404.3, 1539.7, 1783.3, 457.5 uJy) yield 1,230.6 uJy mean excess (19.12x all-field scaled MAD, 1,108.8 uJy weaker band, 0/255 blank-sky two-band exceedances, 1/262 all-field two-band, IPAC split masks 1,253.0 uJy, D1 null +15.3 uJy; bit 19 retained on 9/13 water-disk pixels). Honest limits: an unexplained 0.779 arcsec absolute JWST-vs-Horizons K252/19 offset persists (relative motion matches to <= 0.032 arcsec and gas-continuum centroids to <= 0.045 arcsec, while forced ephemeris apertures give 2.34-4.39 uJy); 4.26 um CO2 is an empirical non-detection (-0.80 uJy S3D vs 22P +5.14; no population depletion or Q(CO2)/Q(H2O) claim); MIRI LRS 6.3 um is unconfirmed (+10.64 uJy quadratic = 1.36% continuum, flipping sign linear -48.66 to cubic +1.95 uJy); no calibrated 5-sigma, production rate, or continuous-activity claim is made. Certified across 6 rounds by GPT-6.3 Astra (max) R6 (A · E2 · [PHYS], VERDICT: ASTRA_CERTIFIED_P2_EUREKA)."
claim_type: characterization
status: candidate
known_host: true
kind: cometary-infrared-spectroscopy
uat:
  - "Comets"
  - "Jupiter-family comets"
  - "Coma"
  - "Infrared spectroscopy"
  - "Water vapor"
moving: true
discoverer: "David Jiménez Alba (@Belzedar94)"
discovered_date: "2026-12-28"
viewer: figure
reproduce:
  repo: "https://github.com/Belzedar94/210p-christensen-jwst-spherex-gaseous-water"
coords:
  ra_deg: 238.38294
  dec_deg: -7.13202
  epoch_mjd: 61088.936079
identifiers:
  - "210P/Christensen"
  - "JPL SPK 1000440"
  - "C/2003 K2"
  - "P/2008 X4"
  - "JWST PID 12499"
  - "SPHEREx DR1 (0693_1..4D4)"
images:
  figure: findings/assets/210p-christensen-jwst-spherex-gaseous-water/fig1_jwst_210p_h2o_spectrum_and_hitran_model.webp
  crosshair: false
  scale_label: "JWST NIRSpec IFU (PID 12499) Gaseous H2O Rovibrational Band (2.64-2.71 um) in Comet 210P/Christensen vs HITRAN Non-LTE Cascade"
  cutout_label: "JWST H2O Spectrum & HITRAN Fit, Detector Ramp & Null Forensics, Independent SPHEREx DR1 Epoch, and CO2 / MIRI LRS Limits"
  cutouts:
    - src: findings/assets/210p-christensen-jwst-spherex-gaseous-water/fig1_jwst_210p_h2o_spectrum_and_hitran_model.webp
      label: "Fig 1: JWST NIRSpec IFU 2.485-2.880 um spectrum of 210P/Christensen (5/5 dithers, 29.50 +/- 2.66 uJy) vs 22P/Kopff (r=0.965) and HITRAN H2-16O non-LTE cascade (r=0.987, 30 K, R=100)"
    - src: findings/assets/210p-christensen-jwst-spherex-gaseous-water/fig2_jwst_forensics_dithers_ramps_and_nulls.webp
      label: "Fig 2: 10/10 raw UNCAL split-ramp slopes (0.191-0.213 DN/s), 20/20 opposite-dither contrasts, 0/729 coverage-propagated shifted nulls, and 140/140 40-uJy correlated sky-blank recoveries"
    - src: findings/assets/210p-christensen-jwst-spherex-gaseous-water/fig3_spherex_dr1_independent_confirmation.webp
      label: "Fig 3: Independent SPHEREx DR1 L2 epoch (2026-02-12, 5.80 d earlier): 1,230.6 uJy mean excess (19.12x all-field MAD, 1,108.8 uJy weaker band, 0/255 blank-sky two-band exceedances, D1 null)"
    - src: findings/assets/210p-christensen-jwst-spherex-gaseous-water/fig4_co2_depletion_mbc_context_and_miri_limit.webp
      label: "Fig 4: Empirical 4.26 um CO2 non-detection (-0.80 uJy S3D vs 22P/Kopff +5.14), MBC/JFC context (238P, 358P, 133P), and unconfirmed sign-reversing MIRI LRS 6.3 um continuum audit"
summary_rows:
  - label: certified grade
    value: "A · E2 · [PHYS] (Astra R6)"
    dim: "JWST H2O ID + controlled SPHEREx association (0.779 arcsec offset, empirical CO2 null & MIRI unconfirmed)"
  - label: jwst nirspec ifu
    value: "29.50 +/- 2.66 uJy · r=0.987"
    dim: "5/5 dithers (1.015e-18 W/m^2); 10/10 raw half-ramps; 0/729 shifted nulls; 140/140 sky-blank injections"
  - label: spherex dr1 l2
    value: "1,230.6 uJy · 19.12x MAD"
    dim: "5.80 d earlier (weaker band 1,108.8 uJy, 0/255 blanks, D1 null +15.3 uJy; Mathur+2026 raw fluxes credited)"
  - label: astra r6 seal
    value: "CERTIFIED (28/28 · 108 files)"
    dim: "6-round GPT-6.3 Astra (max) audit: 2x cold Win32 jobs (334.9/334.7 MiB, 29/29 identical), 4,060 sweeps"
---

## Executive Summary

- **For astronomers:** Archival **JWST Cycle 4 DD `PID 12499`** NIRSpec IFU cubes (`2026-02-17 UTC`, `r_h = 1.608 au`, `Delta = 1.247 au`; observers Qicheng Zhang, Matthew M. Knight, Quanzhi Ye) reveal a spatially concentrated, structured **`2.64-2.71 um`** emission band attributable to **gaseous `H2O` rovibrational fluorescence** on the moving source associated with Jupiter-family comet **`210P/Christensen`**, supported `5.80` days earlier (`2026-02-12 UTC`, `r_h = 1.533 au`, `Delta = 1.244 au`) by a two-channel spectrophotometric excess in **SPHEREx DR1 L2** (`0693_1..4D4`). We explicitly credit **Mathur (2026, `10.5281/zenodo.25165860`)**, whose automated `comet_bands.csv` flagged both `210P` visits `h2o_det=False`, `h2o_secure=False`, `h2o_testable_nostarcut=False` due to coverage/star-cut rules while `lane_samples` already published the raw `r = 2 px` fluxes (`465.35, 1645.80, 1924.48, 549.45 uJy`) for those four exposures; our contribution is specifically the **JWST molecular `H2O` identification, controlled re-extraction, and cross-observatory association**. In JWST S3D (`0.30"` aperture on continuum peak), all **`5/5` dithers** are positive (`29.50 +/- 2.66 uJy`, median `29.97 uJy`, empirical `r = 0.9649` vs `22P/Kopff`, signed `2.60-2.76 um` flux `1.0154 +/- 0.0723 x 10^-18 W m^-2`), matching a quadrupole-separated HITRAN `H2-16O` non-LTE cascade at **`r = 0.9870` (`30 K, R = 100`)** (with empirical two-Gaussian shape rival and leave-band-out RMSE `3.075/4.200` vs `5.569/18.493 uJy` disclosed). Detector and null checks pass `10/10` raw split-ramp slopes (`0.191-0.213 DN/s`), `20/20` opposite dithers, `DQ=0` + prior-position masking (`29.71 uJy`), `1.13%` 3-solar-analog spread, `0/729` shifted nulls (`0/3,645` indiv), and `0/140` false positives / `140/140` `40 uJy` correlated sky-blank recoveries. SPHEREx DR1 yields `1,230.6 uJy` mean excess (`19.12x` all-field scaled MAD, `1,108.8 uJy` weaker band, `0/255` blank-sky two-band exceedances, `1/262` all-field two-band, IPAC split masks `1,253.0 uJy`, D1 null `+15.3 uJy`, `WCS-WAVE` audited within `1.513 nm` vs `CWAVE`/`CBAND`, retaining `bit 19` on `9/13` coma pixels). Key disclosed limits: an unexplained **`0.779"` absolute JWST-vs-Horizons `K252/19` offset** (measured motion matches predicted track to `<= 0.032"` and gas/continuum centroids to `<= 0.045"`, while forced ephemeris apertures give only `2.34-4.39 uJy`), empirical `4.26 um` `CO2` non-detection (`-0.80 uJy` S3D vs `22P` `+5.14`, single comparator only), unconfirmed sign-reversing **MIRI LRS `6.3 um`** (`+10.64 uJy` quadratic = `1.36%` continuum), conditional `t_4 = 24.82` (no calibrated 5-sigma claim), and no production rate or continuous-activity proof. Audited across 6 rounds and certified by **`GPT-6.3 Astra (max)` R6 (`A · E2 · [PHYS]`, `VERDICT: ASTRA_CERTIFIED_P2_EUREKA`)**.
- **Plain-language summary:** Two space telescopes looked at comet `210P/Christensen` six days apart in February 2026. James Webb's infrared spectrograph captured the sharp two-peaked fingerprint of glowing water vapor near `2.64` and `2.71` microns across every single exposure, while NASA's SPHEREx mission had independently recorded a strong brightness spike in the exact same two water channels six days earlier. Webb sees no matching `4.26`-micron carbon-dioxide spike relative to comet `22P/Kopff`, and a mid-infrared check at `6.3` microns remains inconclusive. Because the comet sits `0.78` arcseconds from its predicted ephemeris position in Webb's frame (even though it moves at the exact expected rate), tying the field to background stars remains an important follow-up check.

## Key Certified Multi-Observatory Measurements (`GPT-6.3 Astra max` R6)

| Diagnostic | Observatory / Date | Measurement | Controls & Honest Bounds |
|---|---|---|---|
| **JWST S3D `H2O` (`2.64-2.71 um`)** | JWST NIRSpec (`2026-02-17`) | `29.50 +/- 2.66 uJy` (`5/5` dithers) | Signed flux `1.0154 +/- 0.0723e-18 W/m^2`; `DQ=0` mask `29.71 uJy` |
| **HITRAN Non-LTE Cascade** | `101,638` lines (`8,690` keys) | `r = 0.9870` (`30 K, R = 100`) | `R`/`P` branches match; 2-Gaussian shape rival & non-unique `T/R` disclosed |
| **Detector & Null Forensics** | `UNCAL` / `S3D` / `obs-001` | `10/10` ramps (`0.191-0.213 DN/s`) | `20/20` opp. dithers; `0/729` shifted nulls; `140/140` `40 uJy` blanks |
| **SPHEREx DR1 `D4` (`0693_1..4D4`)** | SPHEREx (`2026-02-12`, `-5.80 d`) | `1,230.6 uJy` (`19.12x` all-field MAD) | Weaker band `1,108.8 uJy`; `0/255` blanks; D1 null `+15.3 uJy`; `bit 19` kept |
| **Astrometry & Motion** | JWST vs Horizons `K252/19` | `0.779"` absolute offset (unexplained) | Track matches to `<= 0.032"`; gas-cont `<= 0.045"`; forced ephem `2.34-4.39 uJy` |
| **`CO2` (`4.26 um`) & MIRI (`6.3 um`)** | JWST NIRSpec & MIRI (`Feb 17-18`) | `CO2 = -0.80 uJy` / MIRI `+10.64 uJy` | Empirical `CO2` non-det vs `22P` (`+5.14`); MIRI unconfirmed (sign reversal) |

## Prior Work, Provenance & Offline Reproducibility

- **Observational Credits & Prior Art:** JWST DD `PID 12499` (Qicheng Zhang, Matthew M. Knight, Quanzhi Ye); Mathur (2026, `10.5281/zenodo.25165860`, raw `lane_samples` explicitly credited); `22P/Kopff`, `238P/Read`, `358P/PANSTARRS` (`10.3847/PSJ/ad9199`), `133P/Elst-Pizarro` (`10.3847/PSJ/ae64e9`), Combi et al. (2019, 2021), and `IAUC 8136, 8145, 9005, 9010`.
- **Permanent Zenodo Archive (`v1.0.0`, `28`-payload sealed `bundle_p2_210p_v6/` + verbatim `ASTRA_AUDIT_R1-R6.md`):** [10.5281/zenodo.25704684](https://doi.org/10.5281/zenodo.25704684)
- **Reproducible GitHub Release (`v1.0.0`, manifest SHA-256 `45ba3aaeb97f25e5ba00a205a6269933f894938d2bff6fe982dc9fb140451fd0`):** [https://github.com/Belzedar94/210p-christensen-jwst-spherex-gaseous-water/releases/tag/v1.0.0](https://github.com/Belzedar94/210p-christensen-jwst-spherex-gaseous-water/releases/tag/v1.0.0)
