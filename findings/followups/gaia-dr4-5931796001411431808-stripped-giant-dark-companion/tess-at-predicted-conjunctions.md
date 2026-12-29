---
parent: gaia-dr4-5931796001411431808-stripped-giant-dark-companion
id: tess-at-predicted-conjunctions
title: "TESS sees the dip again at predicted conjunctions of Gaia DR4 5931796001411431808"
kind: follow-up
author: "Erich Hixson (@gostorm21)"
date: "2026-12-29"
summary: "TESS shows a dip in six windows predicted from Joshua Wolk’s Gaia orbit between 2019 and 2026. Five cover the center. The signal survives tests against two bright variables, but a star 2.47″ away remains unresolved."
evidence:
  - label: "Target"
    value: "Gaia DR4 5931796001411431808 · TIC 1224551460 · ASAS-SN Sky Patrol V3 135436549"
  - label: "Gaia recheck"
    value: "5.2% dip relative to the fitted mean G flux in 102 epochs. All 110 usable epochs give 5.1%. The 27 unflagged velocities give K₁ = 84.2 ± 3.7 km/s for a circular orbit."
  - label: "TESS at the predicted times"
    value: "Median fitted loss of 43.3 electrons/s across six sectors, 42.3 when fitting three bright neighbors jointly and 39.0 using the central ±6 hours without a dip template."
  - label: "Other orbital phases"
    value: "Largest median loss of 15.5 electrons/s in 255 shifts with coverage cuts and 17.6 across all 865 shifts at least 1.5 days from the prediction."
  - label: "ASAS-SN"
    value: "55 measurements in 21 windows. The median residual across windows was −6.8% of the normalized flux. Sixteen of 19 windows outside the TESS cycles were below baseline."
reproduce:
  command: python3 findings/followups/gaia-dr4-5931796001411431808-stripped-giant-dark-companion/code/tess-at-predicted-conjunctions/check.py
  files:
    - path: findings/followups/gaia-dr4-5931796001411431808-stripped-giant-dark-companion/code/tess-at-predicted-conjunctions/README.md
      label: "Methods, source identifiers, limitations and archive rebuild"
    - path: findings/followups/gaia-dr4-5931796001411431808-stripped-giant-dark-companion/code/tess-at-predicted-conjunctions/check.py
      label: "Recalculate the reported tests and chart from the included tables"
    - path: findings/followups/gaia-dr4-5931796001411431808-stripped-giant-dark-companion/code/tess-at-predicted-conjunctions/windows.csv
      label: "TESS signal, sampling and position in each sector"
    - path: findings/followups/gaia-dr4-5931796001411431808-stripped-giant-dark-companion/code/tess-at-predicted-conjunctions/profile.csv
      label: "Three-hour flux residuals and contributing sectors"
    - path: findings/followups/gaia-dr4-5931796001411431808-stripped-giant-dark-companion/code/tess-at-predicted-conjunctions/maps.csv
      label: "Pixel measurements and predicted source patterns"
    - path: findings/followups/gaia-dr4-5931796001411431808-stripped-giant-dark-companion/code/tess-at-predicted-conjunctions/series.csv
      label: "Half-hour TESS residuals and projected template"
    - path: findings/followups/gaia-dr4-5931796001411431808-stripped-giant-dark-companion/code/tess-at-predicted-conjunctions/phases.csv
      label: "Shared phase shifts across six sectors"
    - path: findings/followups/gaia-dr4-5931796001411431808-stripped-giant-dark-companion/code/tess-at-predicted-conjunctions/timing.csv
      label: "Timing scan around each predicted event"
    - path: findings/followups/gaia-dr4-5931796001411431808-stripped-giant-dark-companion/code/tess-at-predicted-conjunctions/sensitivity.csv
      label: "Alternative background, orbital and binary models"
    - path: findings/followups/gaia-dr4-5931796001411431808-stripped-giant-dark-companion/code/tess-at-predicted-conjunctions/controls.csv
      label: "Five nearby comparison stars"
    - path: findings/followups/gaia-dr4-5931796001411431808-stripped-giant-dark-companion/code/tess-at-predicted-conjunctions/injections.csv
      label: "Injected signals and measured recovery"
    - path: findings/followups/gaia-dr4-5931796001411431808-stripped-giant-dark-companion/code/tess-at-predicted-conjunctions/local.csv
      label: "Local aperture measurements with alternative baselines"
    - path: findings/followups/gaia-dr4-5931796001411431808-stripped-giant-dark-companion/code/tess-at-predicted-conjunctions/gaia.csv
      label: "Gaia DR4 G photometry of the target and five neighbors"
    - path: findings/followups/gaia-dr4-5931796001411431808-stripped-giant-dark-companion/code/tess-at-predicted-conjunctions/rv.csv
      label: "Gaia DR4 velocities with validity flag set, including one flagged outlier"
    - path: findings/followups/gaia-dr4-5931796001411431808-stripped-giant-dark-companion/code/tess-at-predicted-conjunctions/ground.csv
      label: "ASAS-SN target flux, comparison ensemble and residuals"
    - path: findings/followups/gaia-dr4-5931796001411431808-stripped-giant-dark-companion/code/tess-at-predicted-conjunctions/ground_tests.csv
      label: "ASAS-SN field controls and alternate fits"
    - path: findings/followups/gaia-dr4-5931796001411431808-stripped-giant-dark-companion/code/tess-at-predicted-conjunctions/ground_phases.csv
      label: "ASAS-SN phase shifts with the baseline refitted"
    - path: findings/followups/gaia-dr4-5931796001411431808-stripped-giant-dark-companion/code/tess-at-predicted-conjunctions/fetch.py
      label: "Retrieve TESS, Gaia DR4 and ASAS-SN survey files"
    - path: findings/followups/gaia-dr4-5931796001411431808-stripped-giant-dark-companion/code/tess-at-predicted-conjunctions/cut.py
      label: "Filter TESS images and bin cadences"
    - path: findings/followups/gaia-dr4-5931796001411431808-stripped-giant-dark-companion/code/tess-at-predicted-conjunctions/cal.py
      label: "Retrieve detector response models from MAST"
    - path: findings/followups/gaia-dr4-5931796001411431808-stripped-giant-dark-companion/code/tess-at-predicted-conjunctions/pixels.py
      label: "Fit the TESS light curves and difference images"
    - path: findings/followups/gaia-dr4-5931796001411431808-stripped-giant-dark-companion/code/tess-at-predicted-conjunctions/local.py
      label: "Check local aperture trends"
    - path: findings/followups/gaia-dr4-5931796001411431808-stripped-giant-dark-companion/code/tess-at-predicted-conjunctions/gaia.py
      label: "Prepare Gaia measurements and convert times"
    - path: findings/followups/gaia-dr4-5931796001411431808-stripped-giant-dark-companion/code/tess-at-predicted-conjunctions/sky.py
      label: "Fit ASAS-SN baselines and compare cycles"
  data_inputs: "TESS full-frame images via TESScut and detector response models from MAST, Gaia DR4 epoch photometry and radial velocities, ASAS-SN Sky Patrol V3"
viewer_data:
  plot:
    made_from: {"file": "findings/followups/gaia-dr4-5931796001411431808-stripped-giant-dark-companion/code/tess-at-predicted-conjunctions/profile.csv", "x": "hour", "y": ["all_sectors", "without_12_66"]}
    mode: "scatter"
    x_label: "Hours from predicted eclipse"
    y_label: "Flux residual (electrons/s)"
    series:
      - label: "All available sectors"
        style: points
        points:
          [[-36, 1.12], [-33, 3.15], [-30, -1.81], [-27, 6.34], [-24, -3.58], [-21, -0.86], [-18, 0.58], [-15, 2.65],
           [-12, -8.16], [-9, -16.54], [-6, -31.38], [-3, -39.4], [0, -43.59], [3, -42.98], [6, -31.66], [9, -17.16],
           [12, -7.09], [15, -1.1], [18, -1.18], [21, 2.62], [24, 1.06], [27, -1.22], [30, 2.29], [33, -2.61],
           [36, -3.32]]
      - label: "Excluding sectors 12 and 66"
        style: points
        points:
          [[-36, 1.31], [-33, 3.15], [-30, -5.99], [-27, 6.34], [-24, -5.49], [-21, -4.55], [-18, 2.55], [-15, -5.11],
           [-12, -8.93], [-9, -19.69], [-6, -31.38], [-3, -37.66], [0, -43.22], [3, -44.6], [6, -37.79], [9, -26.73],
           [12, -7.09], [15, -1.5], [18, -2.4], [21, 2.62], [24, 3.47], [27, -1.16], [30, -0.11], [33, -1.63],
           [36, -1.37]]
---

[Joshua Wolk’s Gaia analysis](https://skydex.org/gaia-dr4-5931796001411431808-stripped-giant-dark-companion#followup-roche-flux-and-astrometry-deep-audit) found a dip when the giant should pass in front of its companion. Most of the measurements near the bottom came from July 2015. **Does the dip return when the orbit predicts it should?**

I kept Wolk’s prediction fixed at BJD 2457613.6696 + 22.22255 × E, where E counts orbits. I measured the change in each TESS pixel after masking the nearby binary’s eclipses and fitting the broad orbital variation and instrumental trends. I fitted the depth separately in each sector. The median loss is roughly 5% of the flux expected from the target’s catalog brightness. Crowding makes that percentage approximate.

| TESS sector | Predicted date | Fitted loss (electrons/s) |
| --- | --- | ---: |
| 12 | 2019 June 1 | 31.5 |
| 39 | 2021 June 3 | 42.2 |
| 66 | 2023 June 7 | 44.8 |
| 93 | 2025 June 9 | 44.5 |
| 102 | 2026 April 16 | 49.2 |
| 103 | 2026 May 8 | 31.9 |

### How much depends on the fit?

For the chart, I left out the central ±0.85 days when fitting the baseline and took a median across sectors in each three-hour bin. No eclipse shape was imposed. The center is 43.6 electrons/s below baseline. Sector 12 misses that bin because the nearby binary was also in eclipse. Dropping both Sector 12 and Sector 66, where an earlier extraction gave a large position offset, leaves a deficit of 43.2 electrons/s.

Shifting the prediction through the orbit gave smaller dips throughout the comparison range. Those windows overlap, so their count gives no formal false-alarm probability.

### Which star dimmed?

In every sector the difference image fits the target better than either the eclipsing binary 26″ away or V518 Nor 38″ away. Measuring the binary’s own eclipses puts them back at the binary. TESS cannot distinguish the target from a fainter star 2.47″ away. In five Gaia observations near the July 2015 minimum, the target’s median G magnitude was fainter by about 0.068 mag relative to observations 0.60–1.05 days from the predicted center. The corresponding difference for the faint star was 0.005 mag.

ASAS-SN offers mixed support. Seventeen of 21 sampled windows fell below baseline. On 7 June 2023, however, three exposures about 5½ hours after the predicted center were brighter than expected while TESS still showed a dip.

The recurrence strengthens Wolk’s eclipse interpretation. If the giant is blocking light, its source could be a star or material around a compact object. Resolved photometry through a full event would test the blend, and spectra at opposite orbital quadratures could reveal a second set of lines.

Erich Hixson used Claude for the initial analysis and Codex for the independent extraction, ASAS-SN checks and revision.

ASAS-SN Sky Patrol V3 (Shappee et al., in preparation, release 85548276addd484b), [Kochanek et al. 2017](https://doi.org/10.1088/1538-3873/aa80d9) and [Shappee et al. 2014](https://doi.org/10.1088/0004-637X/788/1/48).
