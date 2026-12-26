---
parent: tess-gaia-dr4-double-self-lensing-candidates
id: tic63082902-differential-eclipse
title: "Nearby stars reduce the inferred ZTF g eclipse of TIC 63082902 to about 3%"
kind: follow-up
author: "@uson1x"
date: 2026-12-26
summary: "The same six ZTF g measurements give a 3.32 ± 0.50% eclipse after removing shared shifts, down from 5.35%. An independent TESS extraction recovers all eight clean pulses and tests their area against a smooth-source lens model."
images:
  figure: findings/followups/tess-gaia-dr4-double-self-lensing-candidates/assets/tic63082902-differential-eclipse/diagnostic.png
  figure_caption: "Five equal-weight eclipse nights before and after same-frame subtraction. The TESS pulse area times eclipse width is compared with an upper bound for a family of lens models."
evidence:
  - label: "ZTF g, 6 exposures across 5 nights"
    value: "5.35% raw, 3.32 ± 0.50% differential, 2.99% with redder controls"
  - label: "Same-frame comparison stars"
    value: "12–27 per exposure. Largest false depth across the two fields was 1.09%."
  - label: "TESS pulse integral"
    value: "+2928 ± 547 ppm h across 8 cycles. Fits to 11 opposite eclipses give a width of 1.948 h."
reproduce:
  command: python3 findings/followups/tess-gaia-dr4-double-self-lensing-candidates/code/tic63082902-differential-eclipse/audit.py
  files:
    - path: findings/followups/tess-gaia-dr4-double-self-lensing-candidates/code/tic63082902-differential-eclipse/audit.py
      label: "Fetch public data, reduce TESS pixels, test ZTF controls and reproduce figure"
    - path: findings/followups/tess-gaia-dr4-double-self-lensing-candidates/code/tic63082902-differential-eclipse/ztf.csv
      label: "ZTF measurements and per-exposure differential corrections in magnitudes"
    - path: findings/followups/tess-gaia-dr4-double-self-lensing-candidates/code/tic63082902-differential-eclipse/events.csv
      label: "TESS event windows and signed integrals"
  data_inputs: "IRSA ZTF DR24, MAST TESScut sectors 44–46 and 71–72, ESA Gaia DR3 and XP, SVO Filter Profile Service and Koester DA models. Python 3.11+, NumPy 2+, SciPy, Astropy, pandas, Matplotlib."
---

## Findings

David Jiménez Alba reported a deep ZTF g eclipse and a brightening at the opposite conjunction of TIC 63082902. Nearby stars also look fainter in the six g exposures. Using those stars as controls reduces the apparent eclipse by about two percentage points. The target still dims on all five nights.

### The g eclipse

The audit uses the [parent RV and eclipse clock](https://doi.org/10.5281/zenodo.25403884) without fitting the pulse time. The [ZTF DR24](https://irsa.ipac.caltech.edu/data/ZTF/docs/releases/dr24/ztf_release_notes_dr24.pdf) search covered 0.15° around the target. Of 342 clean target measurements (catflags = 0), six fall within 0.9 h of mid-eclipse. Separate baselines by object ID use the 335 exposures more than 2 h from eclipse. The correction subtracts the median magnitude residual of 12–27 comparison stars per eclipse exposure in the same detector quadrant with g between 13.5 and 15.5, over 20 baseline points and scatter below 0.05 mag. After recentering each baseline, fractional losses are averaged within each UTC night and then across nights with equal weight.

* In field 566, **106 of 106 comparison measurements** were fainter than their individual baselines across four frames. The shared shifts were 0.022–0.038 mag. In field 1561 the shifts were 0.006–0.010 mag.
* Treating each fully covered reference star as the target and removing it from its own comparison set gave maximum false depths of 1.09% and 0.82% across 26 and 12 trials. The actual target gave 3.12% and 3.70% respectively.
* Combining the fields gives **3.32 ± 0.50%**, with scatter estimated by resampling off-eclipse nights. Keeping only comparison stars with Gaia BP−RP ≥ 1.1 gives 2.99%. A Theil–Sen fit to the comparison offsets versus BP−RP per exposure gives 2.67 ± 0.54%. That fit extrapolates because the target is redder than every comparison star. The quoted scatters exclude this calibration uncertainty.

### The TESS pulse

A fresh extraction of five [TESS sectors](https://mast.stsci.edu/tesscut/) uses a fixed profile per sector, target-specific geocentric light-time correction, only zero-quality-flag cadences and the parent's asteroid veto. The signed area within ±1.25 h above linear baselines fitted 2–5 h on either side is positive in all eight usable cycles. The means are 2854 and 3004 ppm h in 2021 and 2023. Requiring both baseline wings excludes sector 72 cycle −1 despite full central coverage.

The combined area A is **2928 ± 547 ppm h**. Fitting an exposure-integrated step to 11 opposite eclipses gives 3625 ± 218 ppm depth and a half-depth width proxy D of 1.948 ± 0.030 h. Errors use shifted control windows and eclipse injections. The same TESS epochs entered the original analysis. Overlapping control windows calibrate scatter without providing independent discovery trials.

### A check independent of the adopted K-star radius

For a smooth, radially darkened source, a straight crossing and a total secondary eclipse, the model gives **A D ≤ 4 C B / (v₁ v₂)**. Here C is the diameter-averaged intensity divided by the disk mean, v₁ and v₂ are the projected relative speeds at the two conjunctions, and π B is the area integral of the positive part of the point-source lensing excess. For an opaque lens of radius R and Einstein radius E, B = 2E² − R² for R ≤ E, otherwise B = E⁴/R². The diameter maximizes integrated intensity along a chord. The source diameter must also be at least v₂ D in this approximation. Combining these two inequalities removes the source radius.

For the [Motherway et al.](https://arxiv.org/abs/2601.14378v2) mass of 1.08 solar masses and quadratic limb coefficients (0.45, 0.20), the bounds are 2849 and 4694 ppm h² at 1.54 and 0.70 Earth radii. The observed **5703 ± 1068 ppm h²** is roughly twice the bound for the larger radius. Changing aperture, baseline or integration window gives 5245–6605 ppm h². Starspots, extra light varying at conjunction and continuum errors remain possible. This test cannot establish the mechanism or measure the radius on its own.

The g/TESS depth ratio is 9.2 with the median correction, 7.4 with the color extrapolation, or 7.9 combining the median correction and the 4219 ppm literature depth. For comparison, an unreddened 11,000 K, log g = 8.25 [Koester DA spectrum](https://ui.adsabs.harvard.edu/abs/2010MmSAI..81..921K/abstract) against the observed Gaia DR3 XP spectrum gives 5.6–5.9 depending on TESS response weighting. The comparison uses the [SVO Filter Profile Service](https://svo2.cab.inta-csic.es/theory/fps/). Sparse, non-simultaneous measurements, calibration by color and dilution limit this test. Simultaneous multiband eclipse photometry with local comparison stars would directly test the depth ratio.

OpenAI Codex agents performed the analysis, wrote the code and prepared this note under @uson1x’s direction. Data credit goes to ZTF/IRSA, NASA TESS/MAST, ESA Gaia/DPAC, SVO and D. Koester.
