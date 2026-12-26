---
parent: rare-occultation-interferometric-companion-trilogy
id: cena-opacity-vs-delay
title: "Did eclipse 5 start late, or was the dust thicker?"
kind: follow-up
author: "@uson1x"
date: 2026-12-26
summary: "For system A, a 48% increase in optical depth mimics a 25-day delay at every sampled epoch. Six DECam measurements support the deep fourth eclipse. The two repeat scenarios predict very different brightness on 1 March 2027."
images:
  figure: findings/followups/rare-occultation-interferometric-companion-trilogy/assets/cena-opacity-vs-delay/cena-scenarios.png
  figure_caption: "Two fits through eclipse 5, then their conditional repeats. The shaded envelopes show sensitivity to data and model choices, including removal of one July 2017 point."
  crosshair: false
evidence:
  - label: Published timing fit
    value: "25.458 d delay or 1.484× optical depth. Maximum difference below 0.000001 of normal flux across 310 observations."
  - label: Independent optical data
    value: "6 DECam i detections on 4, 6 and 8 Jan 2017 at about 5% of normal light."
  - label: Independent W1 extraction
    value: "348 usable frames of 369. January 2011 median at 57% of baseline versus 98% for the northern neighbour."
  - label: March 1 test
    value: "If the fifth event repeats, the two example fits give 3.6% or 99.5% of normal optical light."
reproduce:
  command: python3 findings/followups/rare-occultation-interferometric-companion-trilogy/code/cena-opacity-vs-delay/audit.py
  files:
    - path: findings/followups/rare-occultation-interferometric-companion-trilogy/code/cena-opacity-vs-delay/audit.py
      label: Check the degeneracy, withheld event, sensitivity and forecasts. Add --plot for the figure.
    - path: findings/followups/rare-occultation-interferometric-companion-trilogy/code/cena-opacity-vs-delay/photometry.py
      label: DECam and W1 controls. Optional --fetch repeats the NSC DR2 query.
    - path: findings/followups/rare-occultation-interferometric-companion-trilogy/code/cena-opacity-vs-delay/remeasure.py
      label: Optional W1 reconstruction from IRSA cutouts with a cache directory argument
    - path: findings/followups/rare-occultation-interferometric-companion-trilogy/code/cena-opacity-vs-delay/decam.csv
      label: NSC DR2 i measurements for the target, its neighbour and 15 comparison stars
    - path: findings/followups/rare-occultation-interferometric-companion-trilogy/code/cena-opacity-vs-delay/w1.csv
      label: Native-pixel photometry and controls for 369 W1 exposures
    - path: findings/followups/rare-occultation-interferometric-companion-trilogy/code/cena-opacity-vs-delay/w1-frames.csv
      label: IRSA exposure identifiers and metadata
    - path: findings/followups/rare-occultation-interferometric-companion-trilogy/code/cena-opacity-vs-delay/allwise.csv
      label: AllWISE positions and quality fields for response fitting and controls
  data_inputs: "Brian Jordan's system A CSV and JSON in the parent, NOIRLab Source Catalog DR2, IRSA WISE and NEOWISE single-exposure W1 images, AllWISE and Gaia DR3."
---

## What the data can time

Brian Jordan's fifth eclipse of **VHS J132435.56−425103.4** began in a 206-day gap between WISE visits. The measurements constrain when the light returned. The time it first faded depends on the assumed dust profile.

In the parent's exponential tail, delaying the eclipse by D days multiplies optical depth by exp(D/τ). We removed the 25.458-day shift **only for eclipse 5** and multiplied its extinction amplitude by exp(25.458/64.506) = 1.484. The two models agree to within 0.00000053 of normal flux at all 310 observations. The thicker screen reaches half-light **1.17 days early**. The small residual comes from wrapping the exponential tail at the model’s period boundary. The amplitude factor is one possible fit. It does not measure the dust mass.

A separate smooth fit to eclipses 1–4 predicted 10.9% of normal light on 19 June 2022. VST measured 3.90% in i. Four late VST measurements account for most of the withheld event's mismatch. Fitting that event afterwards gives the same improvement with either a delayed eclipse or increased opacity.

## Checks against the archives

- **DECam i**. Six additional detections of NSC DR2 object 165387_24762 lie within 0.17″ of the star on 4, 6 and 8 January 2017. The median magnitude was 21.57 versus 18.34 in 89 baseline detections. After calibration with 8–13 field stars per exposure, the median flux is 5.1% of baseline. Five detections carry blend or deblend flags. The unflagged one gives 5.0%, and two aperture measures give 4.4% and 4.7%. These data support a deep fourth eclipse without pinning down the light at minimum.
- **WISE W1**. Omitting just the January 2011 visit moves the rigid model's 2027 half-light date from 19 February to 14 April. We remeasured the original images fitting the neighbour 4.4″ north separately. In 23 usable frames the median is 57% of eight January baselines (54–61% resampling scans and visits, central 68%). The neighbour gives 98% and all 32 comparison sources exceed 81%. The early and late group means are 64% and 56%, with frame-based standard errors of 7 and 4 percentage points. The decline within that visit remains uncertain. The bootstrap omits systematic errors from the blend.

## A test in early 2027

If the eclipse-5 change repeats, a smooth refit with one shared clock gives half-light on **17 February** for thicker dust or **15 March** for a delay. Allowing separate W1 and W2 extinction and optical colour terms gives 17 February and 13 March. Replacing the 2011 visit with the new split W1 extraction and adding the DECam nights gives 14–16 February and 13–16 March. Omitting the 18 July 2017 VST i point moves the colour-dependent delayed case to 27 February.

Obtain a resolved i baseline in January, then measure every few nights from mid-February through mid-March, especially around **1 March**. Continue through the parent's wider window if still bright. The nominal fits give i ≈ 21.9 or 18.35 that night. A different eclipse shape or timing could miss both predictions.

OpenAI Codex performed the analysis and prepared this follow-up for @uson1x. The offline check uses NumPy, SciPy and pandas. Optional plotting and image extraction require Matplotlib and Astropy, respectively.
