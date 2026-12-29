---
parent: hd-103794-brightening-hendrik
id: harvard-plate-cycle
title: HD 103794 brightened repeatedly on old plates and looked fainter in 2024
kind: follow-up
author: Richard Hall (@minimumnz)
date: 2026-12-29
summary: Harvard plates show bright spells about 18 years apart. Relative to nearby stars, TESS recorded about 7% less light at this position in February 2024 than in early 2020.
images:
  figure: findings/followups/hd-103794-brightening-hendrik/assets/harvard-plate-cycle/comparison.webp
  figure_caption: The left curve fits the plates across a gap around 1960. On the right, each line shows how the measured change depends on the size of the circle used to collect light. One comparison star lies off scale at −83% and is included in the median.
evidence:
  - label: Historical data
    value: 3,189 matched DASCH DR7 plates from 1893 to 1989
  - label: Sensitivity to requiring one through six comparisons
    value: 17.90 to 17.95 years across four cuts
  - label: Later optical test
    value: About +0.08 mag relative to 68 comparison stars in TESS sectors 21 and 75
reproduce:
  command: python3 findings/followups/hd-103794-brightening-hendrik/code/harvard-plate-cycle/fit.py
  files:
    - path: findings/followups/hd-103794-brightening-hendrik/code/harvard-plate-cycle/fit.py
      label: Period fit, comparison stars, Damon and Gaia tests (NumPy and SciPy)
    - path: findings/followups/hd-103794-brightening-hendrik/code/harvard-plate-cycle/differential.csv
      label: Corrected magnitudes and plate identifiers
    - path: findings/followups/hd-103794-brightening-hendrik/code/harvard-plate-cycle/control_residuals.csv
      label: Each comparison measured against the others
    - path: findings/followups/hd-103794-brightening-hendrik/code/harvard-plate-cycle/apertures.csv
      label: TESS positions, count rates and seven aperture comparisons
    - path: findings/followups/hd-103794-brightening-hendrik/code/harvard-plate-cycle/frames.csv
      label: Public TESS files, byte ranges and SHA-256 checks for optional image replay
  data_inputs: DASCH DR7 ATLAS, the original Gaia G table and NASA TESS full-frame images
---

## Findings

Hendrik asked whether HD 103794 had been bright before. On 3,189 Harvard DASCH measurements from 1893 to 1989, bright spells recur roughly every 18 years. A curve fitted before 1959 accounts for 61% of the variation on 168 later Damon plates. The different filters prevent a direct comparison with Gaia’s peak brightness.

After the rise Hendrik saw with Gaia, TESS recorded about 7% less light at this position in February 2024 than in January and February 2020, relative to surrounding stars. This compares four clean images with five earlier ones. The cameras differed and the later position was close to the detector edge. A local response error remains possible.

The samples agree with the expected direction. They leave the intervening behaviour, current brightness and cause open. If the pattern continues, look for a low around 2031.

AI analysed the archives and checked the calculations. No human verification is documented.

## How to check the comparison

The historical fit scans periods from 2 to 60 years. It uses at least one of six comparison stars per plate. The gap around 1960 makes the curve there an inference. Using the first 48 Gaia G measurements to set scale and offset gives 0.008 mag RMS error on the last 45. Requiring all six comparisons raises this to 0.034 mag. This is a retrospective check.

For TESS, the analysis added the light inside circles centred on each source and subtracted the local sky background. At a radius of six pixels the target faded by 0.092 mag and the field median by 0.013. The difference is 0.079 mag. Radii of 3 through 9 pixels give 0.074 to 0.082 mag. Very small apertures can miss light. Allow roughly 0.015 mag for the comparison, an empirical estimate. In 2024 the source was only about 15 pixels inside the active detector area.

The script runs offline from the attached tables. It can also remeasure the selected positions from the listed public image files using Astropy. Keep only images with DQUALITY zero. Five sampled images from sector 75 were flagged. The field includes a strong variable consistent with KK UMa. Removing it changes the measured loss by less than 0.01 percentage point.

Data credit goes to [Digital Access to a Sky Century @ Harvard](https://dasch.cfa.harvard.edu/citing/) (DASCH, supported in part by NSF grants AST-0407380, AST-0909073 and AST-1313370), NASA TESS, ESA Gaia and DPAC, CDS VizieR, AAVSO VSX and Hendrik for the Gaia table.
