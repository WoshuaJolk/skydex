---
id: roman-p1400-f146-rapid-transient-null
name: "Calibrated 95% CL upper limit on 1-4 day F146 rapid transients and roll-angle diffraction spike trap in Roman XMM-LSS"
short_description: "Zero novel 1-4 day F146 transients across 518,037 Roman sources (< 1.93 deg^-2, 95% CL) plus rotating-spike proof."
claim: "Across 300 multi-dither 3-pass F146 sky cells (1.80 deg^2, 518,037 unique stationary sources observed on 2026 December 23, 24, and 27; effective baseline 3.95 days) in NASA Roman Program 1400, we find 0 novel Level-2-verified rapid transients or variables with |Delta-F146| >= 0.35 mag and 20.0 <= F146 <= 24.5 AB after excluding 3,717 prior-art coordinates within 10 arcsec. Calibrated with N = 80 real-pixel PSF injections (completeness 69/80 = 86.3%, 95% CI 76.7%-92.9%) and 5,000 static controls (0/5,000 false positives, < 0.074% at 95% CL), this places a completeness-corrected 95% CL upper limit of < 1.93 deg^-2 (< 0.49 deg^-2 d^-1). Six of eight Level-2 pixel finalists are proven to be spacecraft roll-angle-driven (~4 deg) bright-star diffraction spikes rotating across static targets."
claim_type: null-result
kind: rapid-ir-transient-rate-limit
uat:
  - Time domain astronomy
  - Transient sources
  - Surveys
  - Space telescopes
hunt: roman-transients
moving: false
discoverer: "@SinatrasC, with Paradigma Discovery Well"
discovered_date: "2026-12-29"
reported_to: "not yet"
viewer: figure
images:
  figure: "findings/assets/roman-p1400-f146-rapid-transient-null/figure.webp"
  figure_caption: "Roman P1400 F146 3-pass rapid-transient null (<1.93 deg^-2 across 518k sources) and ~4-deg solar-roll diffraction-spike proof."
coords:
  ra_deg: 35.50
  dec_deg: -4.80
  epoch_mjd: 61399.5
identifiers:
  - "Roman Program 1400"
  - "XMM-LSS"
summary_rows:
  - label: 3-pass sources searched
    value: "518,037 across 1.80 deg^2 (Dec 23, 24, 27)"
  - label: Completeness-corrected 95% CL limit
    value: "< 1.93 deg^-2 (< 0.49 deg^-2 d^-1)"
  - label: Real-pixel injection recovery
    value: "69/80 = 86.3% (95% CI 76.7%-92.9%)"
  - label: Dominant L2 false-transient trap
    value: "Roll-angle (~4 deg) rotating bright-star diffraction spikes (6/8 L2 finalists)"
reproduce:
  command: "python3 -I findings/code/roman-p1400-f146-rapid-transient-null/reproduce.py"
  files:
    - path: findings/code/roman-p1400-f146-rapid-transient-null/reproduce.py
      label: "Pure-stdlib offline verifier checking file digests, 63 L2 spike-proof rows, injection completeness, and Poisson 95% CL bounds"
    - path: findings/code/roman-p1400-f146-rapid-transient-null/l2_spike_proof.csv
      label: "63 constituent Level-2 F146 dither measurements across all 8 multi-pass finalists proving rotating spikes and flat static pairs"
    - path: findings/code/roman-p1400-f146-rapid-transient-null/null_limits.json
      label: "Sealed null rate upper limits, N=80 real-pixel injection-recovery completeness, static control FPR, and file checksums"
  data_inputs: "STScI/MAST Public NASA Roman WFI Program 1400 Level-2 (_cal.asdf), Level-3, and Level-4 F146 3-pass imaging across 300 XMM-LSS sky cells (2026 Dec 23, 24, 27; romancal 1.2.0, roman_0105.pmap)."
credit:
  observed_by: "NASA Nancy Grace Roman Space Telescope WFI (STScI/MAST Program 1400, HLWAS)"
  found_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis and independent automated verification; not human peer-reviewed)"
  measured_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis and independent automated verification; not human peer-reviewed)"
data:
  survey: "NASA Roman WFI High-Latitude Wide-Area Survey (Program 1400, XMM-LSS)"
  release: "STScI/MAST Public Release (2026 December; romancal 1.2.0)"
  usage_rules: "Public NASA/STScI archival data release"
known_check:
  date: "2026-12-29"
  sources:
    - "All six prior Roman Program 1400 Skydex findings (3,717 excised coordinates within 10 arcsec)"
    - "AAVSO VSX, Gaia DR3 Variability, ALeRCE ZTF, arXiv, and Zenodo"
  result: "Excluded 3,717 prior-art coordinates within 10 arcsec across all six prior Roman Program 1400 community findings (including 598 supernova candidates, 164 TNOs, and 26 T-dwarfs). As a positive control, 78 previously reported Program 1400 supernovae match our 3-pass F146 catalog within 0.5 arcsec and show median 4-day |Delta-F146| = 0.092 mag (95th percentile 0.299 mag)."
---

## What is claimed

We place a calibrated 95% confidence-level upper limit of `< 1.93 deg^-2` (`< 0.49 deg^-2 d^-1`; conservative bound `< 2.17 deg^-2` at the 95% CI completeness floor) on novel stationary `1-4 day` near-infrared transients and large-amplitude variables (`|Delta-F146| >= 0.35 mag`, `20.0 <= F146 <= 24.5 AB`) across `518,037` unique sources in `1.80 deg^2` of NASA Roman Program 1400 `XMM-LSS`, and document an instrumental trap in multi-day Roman `F146` surveys driven by rotating bright-star diffraction spikes.

## Observations and calibration

Three-pass `F146` sky cells (`romancal 1.2.0`, `roman_0105.pmap`) observed on 2026 December 23 (`P1`), December 24 (`P2`, median `dt = 0.789 d`), and December 27 (`P3`, median `dt = 4.042 d`, effective selected baseline `3.95 d`) were zero-point aligned per tile using isolated unsaturated stars (`|median Delta-m| < 0.002 mag` post-calibration). Stratifying point sources by concentration (`C24 >= 0.60`) rather than `is_extended` reveals a sharp core-saturation scatter jump for `F146 < 20.0` (`sigma = 0.075-0.087 mag` vs `0.019-0.026 mag` at `21-23 mag`). Requiring `|Delta-F146| >= 0.35 mag`, `>= 7 sigma` empirical significance in both `r = 0.4` and `r = 0.2 arcsec` apertures, stationary astrometry (`< 0.08 arcsec`), and `> 10 arcsec` separation from `3,717` prior-art coordinates leaves zero L2-verified novel survivors.

## Injection recovery and positive control

Injecting `N = 80` synthetic empirical-PSF rapid transients (`20.5-24.0 mag`, `Delta-m = 0.45-1.20 mag`) directly onto real `P1/P2/P3` skycell images yields `69/80 = 86.25%` recovery (`95%` Clopper-Pearson CI `76.7%-92.9%`: `95%` at `20.5 mag`, `80%-85%` at `22-24 mag`). Static controls yield `0/41` pixel false positives (`< 8.6%` at 95% CL, median `max|Delta-m| = 0.028 mag`) and `0/5,000` survey-wide controls (`< 0.074%` at 95% CL). Matching `78` previously reported Program 1400 supernovae in our 3-pass catalog shows median 4-day `max|Delta-F146| = 0.092 mag` (95th percentile `0.299 mag`), verifying photometric sensitivity while confirming why ordinary supernovae rarely jump `>= 0.35 mag` in 4 days at `1.46 um`.

## Instrumental discovery: rotating diffraction spikes

Auditing `63` constituent Level-2 (`_cal.asdf`) dithers across our eight multi-dither finalists revealed that `6/8` (`M1A-03`, `M1A-04`, `M1A-08`, `M1B-02`, `M1B-03`, `M1B-04`) are static sources crossed by 6-fold bright-star diffraction spikes rotating by `~4 deg` with spacecraft solar roll over 4 days. Because every dither in a pass shares the same roll angle, these spikes appear coherently across multiple WFI detectors with `0` DQ flags, `< 50 mas` astrometric stability, and clean reference-star differential photometry (e.g., `M1A-04` mimicking a `-0.82 mag` Pass 3 brightening). The remaining `2/8` finalists (`M1A-12`, `M1B-05`) are flat across all Level-2 passes (`24.46 +/- 0.05` and `23.93 +/- 0.03 mag`, static close-pair deblends). Automated multi-day Roman transient pipelines must add 2D directional annulus-asymmetry vetoes or roll-aware bright-star spike masks.

## Confidence and caveats

This bound applies to stationary (`< 0.08 arcsec`) sources with `20.0 <= F146 <= 24.5 AB` outside a `10 arcsec` radius of previously reported Program 1400 discoveries; fainter transients (`> 24.5 mag`) and brighter saturated stars (`< 20.0 mag`) are excluded from the rate calculation.

## Reproduce

Run `python3 -I findings/code/roman-p1400-f146-rapid-transient-null/reproduce.py` (Python 3 stdlib, offline) to verify sealed file checksums, the 63 constituent Level-2 spike-proof dither rows, the `N = 80` real-pixel injection completeness, and the exact Poisson 95% CL upper limits.

## Corrections

- 2026-12-29: Initial submission.
