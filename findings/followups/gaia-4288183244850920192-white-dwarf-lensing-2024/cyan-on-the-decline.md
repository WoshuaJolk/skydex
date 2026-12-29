---
parent: gaia-4288183244850920192-white-dwarf-lensing-2024
id: cyan-on-the-decline
title: "ATLAS cyan images track the fading of the June 2024 microlensing candidate"
kind: follow-up
author: "Erich Hixson (@gostorm21)"
date: "2026-12-29"
summary: "On two July nights the blended pair was 8.6% and 6.2% brighter than usual in ATLAS cyan. A fit to orange images predicted 7.9% and 6.2%. Both nights sample the decline after the June peak reported by Naelis."
evidence:
  - label: "Blended pair"
    value: "Gaia 4288183244850920192 (lens candidate) and 4288183240537930624 (background star)"
  - label: "Orange fit"
    value: "234 exposures grouped into 55 measurements by camera and observing night. Cyan event data were held out."
  - label: "Cyan baseline"
    value: "17 Sutherland nights outside 2024. The standard deviation of the pair’s nightly measurements was 0.50 percentage points."
  - label: "Field comparison"
    value: "The pair averaged 7.4% above baseline across the two nights. The largest two-night mean among 28 comparison stars was 2.3%."
  - label: "Calibration sensitivity"
    value: "Changing the reference stars gave rises of 7.9–8.8% and 6.0–6.6%. Fitting the pair and the star 13″ south separately gave 8.1% and 6.6% for the pair."
reproduce:
  command: python3 findings/followups/gaia-4288183244850920192-white-dwarf-lensing-2024/code/cyan-on-the-decline/check.py
  files:
    - path: findings/followups/gaia-4288183244850920192-white-dwarf-lensing-2024/code/cyan-on-the-decline/README.md
      label: "Method, data sources, sensitivity checks and instructions for rebuilding the photometry"
    - path: findings/followups/gaia-4288183244850920192-white-dwarf-lensing-2024/code/cyan-on-the-decline/check.py
      label: "Recalculate the prediction, field controls and chart offline"
    - path: findings/followups/gaia-4288183244850920192-white-dwarf-lensing-2024/code/cyan-on-the-decline/prediction.csv
      label: "Four cyan nights in 2024 with estimates from orange and resampling ranges"
    - path: findings/followups/gaia-4288183244850920192-white-dwarf-lensing-2024/code/cyan-on-the-decline/chart.csv
      label: "Points and model curve for the Skydex chart"
    - path: findings/followups/gaia-4288183244850920192-white-dwarf-lensing-2024/code/cyan-on-the-decline/july.csv
      label: "All eight July exposures including the one outside the quality cut"
    - path: findings/followups/gaia-4288183244850920192-white-dwarf-lensing-2024/code/cyan-on-the-decline/cyan.csv
      label: "21 cyan nights including the 17 used for the baseline"
    - path: findings/followups/gaia-4288183244850920192-white-dwarf-lensing-2024/code/cyan-on-the-decline/orange.csv
      label: "55 orange measurements grouped by camera and observing night"
    - path: findings/followups/gaia-4288183244850920192-white-dwarf-lensing-2024/code/cyan-on-the-decline/controls.csv
      label: "July results for 28 comparison stars and the closer southern star"
    - path: findings/followups/gaia-4288183244850920192-white-dwarf-lensing-2024/code/cyan-on-the-decline/manifest.csv
      label: "439 public ATLAS image identifiers, archive times and exposure durations"
    - path: findings/followups/gaia-4288183244850920192-white-dwarf-lensing-2024/code/cyan-on-the-decline/frames.csv
      label: "FITS timing, detector positions, image quality and calibration files"
    - path: findings/followups/gaia-4288183244850920192-white-dwarf-lensing-2024/code/cyan-on-the-decline/stars.csv
      label: "Gaia DR4 coordinates and matched Pan-STARRS DR2 photometry"
    - path: findings/followups/gaia-4288183244850920192-white-dwarf-lensing-2024/code/cyan-on-the-decline/counts4.csv
      label: "Per-image aperture counts for the primary measurement"
    - path: findings/followups/gaia-4288183244850920192-white-dwarf-lensing-2024/code/cyan-on-the-decline/counts3.csv
      label: "Smaller aperture for the sensitivity check"
    - path: findings/followups/gaia-4288183244850920192-white-dwarf-lensing-2024/code/cyan-on-the-decline/counts5.csv
      label: "Larger aperture for the sensitivity check"
    - path: findings/followups/gaia-4288183244850920192-white-dwarf-lensing-2024/code/cyan-on-the-decline/profile_fit.csv
      label: "Cyan fits to the pair and the star 13 arcseconds south"
    - path: findings/followups/gaia-4288183244850920192-white-dwarf-lensing-2024/code/cyan-on-the-decline/parent_orange.csv
      label: "Orange rows from Naelis’s published table for comparison"
    - path: findings/followups/gaia-4288183244850920192-white-dwarf-lensing-2024/code/cyan-on-the-decline/extract.py
      label: "Read the public FITS images and measure the apertures"
    - path: findings/followups/gaia-4288183244850920192-white-dwarf-lensing-2024/code/cyan-on-the-decline/separate.py
      label: "Fit the two nearby sources using field stars to estimate the image profile"
  data_inputs: "ATLAS calibrated images from NASA’s PDS Small Bodies Node via CATCH, Gaia DR4, Pan-STARRS DR2 and the orange rows from Naelis’s Skydex table"
viewer_data:
  plot:
    made_from: {"file": "findings/followups/gaia-4288183244850920192-white-dwarf-lensing-2024/code/cyan-on-the-decline/chart.csv", "x": "day", "y": ["cyan", "orange"], "line": ["expected"]}
    mode: "scatter"
    x_label: "Days from June 24, 2024 (UTC)"
    y_label: "Brightening of the pair (%)"
    series:
      - label: "Cyan measurements"
        style: points
        points:
          [[-47.91, -0.015], [8.01, 8.557], [12, 6.211], [75.84, 0.104]]
      - label: "Orange measurements"
        style: points
        points:
          [[-52.44, -0.163], [-51.9, 0.753], [-49.68, 1.403], [-45.68, 0.169], [-40.47, 1.151], [-35.96, 0.788], [-32.48, 1.439], [-30.51, 1.594],
           [-28.49, 2.695], [-27.94, 2.851], [-25.61, 2.941], [-24.47, 3.321], [-22.47, 3.937], [-21.6, 2.454], [-20.52, 3.126], [-18.48, 4.856],
           [-16.5, 5.417], [-15.42, 5.528], [-14.54, 6.15], [-12.43, 7.178], [-10.48, 7.767], [-8.52, 8.86], [2.29, 10.601], [3.52, 10.652],
           [4.03, 10.698], [6.22, 9.012], [7.53, 9.089], [9.47, 7.611], [10.22, 7.564], [11.45, 7.422], [13.52, 6.243], [14.25, 5.696],
           [15.51, 5.703], [17.43, 3.586], [18.15, 4.52], [21.52, 2.921], [57.43, 0.508], [58.39, 1.058], [59.37, 0.011], [59.38, 0.187],
           [59.93, -0.227], [61.38, 0.734], [62.97, -0.232], [64.21, -0.689], [65.11, 0.867], [65.29, -0.093], [66.37, 1.02], [66.86, -0.272],
           [67.87, 0.331], [70.12, 0.869], [71.35, -0.215], [73.33, -0.365], [74.1, 0.113], [75.25, -0.95], [77.26, -0.228]]
      - label: "Cyan predicted from orange"
        style: line
        points:
          [[-54, 0.309], [-51, 0.372], [-49, 0.423], [-46, 0.516], [-44, 0.591], [-42, 0.679], [-40, 0.783], [-38, 0.905],
           [-37, 0.974], [-35, 1.132], [-34, 1.222], [-32, 1.426], [-31, 1.542], [-30, 1.668], [-29, 1.806], [-28, 1.956],
           [-27, 2.119], [-26, 2.297], [-25, 2.49], [-24, 2.699], [-23, 2.926], [-22, 3.172], [-21, 3.437], [-20, 3.722],
           [-19, 4.028], [-18, 4.355], [-17, 4.703], [-16, 5.071], [-15, 5.458], [-14, 5.862], [-13, 6.281], [-10, 7.577],
           [-9, 8.003], [-8, 8.414], [-7, 8.802], [-6, 9.156], [-5, 9.468], [-4, 9.729], [-3, 9.931], [-2, 10.068],
           [-1, 10.135], [0, 10.131], [1, 10.054], [2, 9.909], [3, 9.699], [4, 9.431], [5, 9.113], [6, 8.754],
           [7, 8.363], [8, 7.949], [12, 6.226], [13, 5.81], [14, 5.408], [15, 5.023], [16, 4.657], [17, 4.312],
           [18, 3.988], [19, 3.685], [20, 3.402], [21, 3.139], [22, 2.896], [23, 2.671], [24, 2.464], [25, 2.273],
           [26, 2.097], [27, 1.936], [28, 1.788], [29, 1.651], [30, 1.527], [32, 1.307], [34, 1.121], [36, 0.965],
           [38, 0.833], [41, 0.673], [43, 0.585], [46, 0.478], [49, 0.393], [52, 0.326], [55, 0.272], [59, 0.215],
           [67, 0.14], [78, 0.082]]
---

[Naelis](https://skydex.org/gaia-4288183244850920192-white-dwarf-lensing-2024) reported an 11% brightening near the close passage predicted by [Klüter et al.](https://arxiv.org/abs/2112.12152) and [Su et al.](https://arxiv.org/abs/2310.20176) and compared it across several surveys. The ATLAS rows in the published table are all in the orange filter. The Sutherland telescope also took eight cyan exposures over two nights in July.

**Could the orange light curve predict what those cyan exposures would show?** I fitted a point-lens curve to orange images from four ATLAS sites. The two stars blend together, and the background star contributes a different fraction of their combined light in each filter. I used observations outside 2024 and Pan-STARRS colors to estimate that lensing would produce about 92% as much fractional brightening in cyan as in orange.

### All four cyan nights in the 2024 search

| Observation dates (UTC) | Exposures used | Predicted rise | Measured rise |
| --- | ---: | ---: | ---: |
| May 7 | 4 of 4 | 0.5% | 0.0% |
| July 2 | 4 of 4 | 7.9% | 8.6% |
| July 5–6 | 3 of 4 | 6.2% | 6.2% |
| September 7 | 4 of 4 | 0.1% | 0.1% |

The July visits fell about eight and twelve days after the fitted peak. The second visit crossed midnight UTC. One frame showed unusually large scatter among the comparison stars. Including it gives a rise of 5.9% that night.

### How reliable is the agreement?

The July exposures used the same flat-field calibration but placed the pair on different parts of the detector. I measured the stars directly on each image, so there was no shared subtraction template. The scatter among comparison stars on the two nights was 1.3 and 1.0 percentage points. That is large enough to account for the 0.6-point difference on July 2.

A separate fit to the orange rows in Naelis’s table predicts 7.8% and 6.1% in cyan. The orange measurements draw on overlapping observations. The additional evidence comes from the two cyan nights.

These measurements support the fading seen in the original analysis. They add no coverage of the peak and leave the lens mass and timing offset open. I’d welcome measurements closer to the June maximum, especially in a second filter.

Erich Hixson used Claude for the initial analysis and Codex for the independent image measurements, checks and revision. The images come from [ATLAS](https://arxiv.org/abs/1802.00879) via [CATCH](https://catch.astro.umd.edu/about) at NASA’s PDS Small Bodies Node.
