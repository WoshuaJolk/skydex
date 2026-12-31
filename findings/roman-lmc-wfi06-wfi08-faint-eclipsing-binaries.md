---
id: roman-lmc-wfi06-wfi08-faint-eclipsing-binaries
name: "Roman J052204.74-691053.9"
batch_count: 40
short_description: "40 more faint stars toward the LMC that look like eclipsing pairs, seen by Roman on three dates"
claim: "Forty stars of F146 22.6-24.9 AB on Roman detectors WFI06 (20) and WFI08 (20) toward the Large Magellanic Cloud dim by 16-55% like eclipsing or contact binaries with orbits of 5.1-11.6 hours, and repeat in three Roman visits over 20.5 days. None matches a star in the variable star lists we compared. These are candidates, from light curves alone."
claim_type: candidate-detection
kind: eclipsing-binary
uat:
  - Eclipsing binary stars
  - Large Magellanic Cloud
  - Contact binary stars
  - Detached binary stars
  - Infrared astronomy
moving: false
discoverer: "@pie-tras with Gemini (Google) and Claude (Anthropic)"
discovered_date: "2026-12-31"
viewer: data-plot
images:
  cutouts:
    - src: findings/assets/roman-lmc-wfi06-wfi08-faint-eclipsing-binaries/j052204_ref.webp
      label: "Roman J052204.74-691053.9 · average F146 image (WFI08, about AB 22.6)"
      crosshair: [0.5, 0.5]
    - src: findings/assets/roman-lmc-wfi06-wfi08-faint-eclipsing-binaries/j052204_diff.webp
      label: "Roman J052204.74-691053.9 · light missing during the dip (27% deep)"
      crosshair: [0.5, 0.5]
    - src: findings/assets/roman-lmc-wfi06-wfi08-faint-eclipsing-binaries/j051956_ref.webp
      label: "Roman J051956.02-691853.0 · average F146 image (WFI06, about AB 23.2)"
      crosshair: [0.5, 0.5]
    - src: findings/assets/roman-lmc-wfi06-wfi08-faint-eclipsing-binaries/j051956_diff.webp
      label: "Roman J051956.02-691853.0 · light missing during the dip (47% deep)"
      crosshair: [0.5, 0.5]
    - src: findings/assets/roman-lmc-wfi06-wfi08-faint-eclipsing-binaries/j052210_ref.webp
      label: "Roman J052210.83-691547.0 · average F146 image (WFI08, about AB 24.9)"
      crosshair: [0.5, 0.5]
    - src: findings/assets/roman-lmc-wfi06-wfi08-faint-eclipsing-binaries/j052210_diff.webp
      label: "Roman J052210.83-691547.0 · light missing during the dip (55% deep)"
      crosshair: [0.5, 0.5]
  fov_arcsec: 2.0
  figure: findings/assets/roman-lmc-wfi06-wfi08-faint-eclipsing-binaries/figure.webp
  figure_caption: "All 40 folded F146 light curves, deepest dip at phase 0.25. Colors: the three visits."
coords:
  ra_deg: 80.519732
  dec_deg: -69.181651
  epoch_mjd: 61373.97
identifiers:
  - "Roman J052204.74-691053.9"
  - "Roman J051931.32-691834.3"
  - "Roman J051933.55-692038.4"
  - "Roman J052207.66-691452.6"
  - "Roman J052128.69-691454.3"
  - "Roman J052145.96-691502.4"
  - "Roman J051947.15-691905.0"
  - "Roman J052132.28-691501.0"
  - "Roman J051945.20-691910.9"
  - "Roman J051935.91-691730.0"
  - "Roman J051947.91-692153.3"
  - "Roman J051945.68-691732.3"
  - "Roman J052144.75-691121.5"
  - "Roman J051914.07-691934.5"
  - "Roman J051956.02-691853.0"
  - "Roman J051906.07-692041.4"
  - "Roman J052138.62-691325.8"
  - "Roman J052138.55-691210.6"
  - "Roman J052210.83-691547.0"
  - "Roman J051919.45-692007.2"
  - "Roman J052159.88-691337.1"
  - "Roman J052205.81-691232.6"
  - "Roman J051905.40-691830.8"
  - "Roman J052144.63-691525.3"
  - "Roman J051951.76-692014.5"
  - "Roman J051902.03-691835.5"
  - "Roman J052155.98-691027.9"
  - "Roman J052153.56-691431.2"
  - "Roman J051937.44-691729.9"
  - "Roman J051946.83-691738.7"
  - "Roman J051908.00-691930.7"
  - "Roman J052215.99-691115.1"
  - "Roman J052146.17-691548.2"
  - "Roman J052205.97-691252.0"
  - "Roman J051926.89-692032.0"
  - "Roman J052208.77-691320.9"
  - "Roman J051858.95-691908.9"
  - "Roman J051953.87-691743.4"
  - "Roman J052140.32-691209.2"
  - "Roman J052142.18-691229.9"
summary_rows:
  - label: brightness
    value: "F146 22.6-24.9 AB (median 23.7)"
    dim: "from our average images; can be a few tenths too faint beyond 23"
  - label: periods
    value: "0.212-0.485 days (5.1-11.6 hours)"
    dim: "for 32 stars with dips that look alike we assume two dips per orbit"
  - label: seen again
    value: "40 of 40, on 17 and on 9-10 November"
    dim: "median r = 0.958 and 0.930; 43-60 images per star on 9-10 November"
  - label: ordinary stars
    value: "0 of 240 tests pass"
    dim: "228 stars of like brightness on 9-10 November, with more freedom in period"
  - label: position of the change
    value: "0.03-0.30 pixel from the star (median 0.12)"
    dim: "one pixel is 0.11 arcsec"
  - label: nearest listed variable
    value: "0.71-4.69 arcsec (median 2.3)"
    dim: "all Gaia DR4 variables; 1.98 arcsec or more in the other lists"
reproduce:
  command: python3 findings/code/roman-lmc-wfi06-wfi08-faint-eclipsing-binaries/verify.py
  files:
    - path: findings/code/roman-lmc-wfi06-wfi08-faint-eclipsing-binaries/lead_lightcurve.csv
      label: The numbers in the chart
    - path: findings/code/roman-lmc-wfi06-wfi08-faint-eclipsing-binaries/verify.py
      label: Repeats the three-visit test on all 40 stars, and on ordinary stars
    - path: findings/code/roman-lmc-wfi06-wfi08-faint-eclipsing-binaries/targets.csv
      label: Positions, brightness, periods, depths and test results of the 40 stars
    - path: findings/code/roman-lmc-wfi06-wfi08-faint-eclipsing-binaries/photometry.csv
      label: F146 measurements of the 40 stars in the three visits
    - path: findings/code/roman-lmc-wfi06-wfi08-faint-eclipsing-binaries/quiet_stars.csv
      label: F146 measurements of 228 ordinary stars on 9-10 November
    - path: findings/code/roman-lmc-wfi06-wfi08-faint-eclipsing-binaries/known_check_summary.csv
      label: The lists compared, with dates and search radius
  repo: https://github.com/pie-tras/astro-research
  data_inputs: "Public Roman WFI commissioning images (level 2) of programs 1018 and 1006, from MAST and AWS Open Data"
credit:
  observed_by: "NASA Nancy Grace Roman Space Telescope, Wide Field Instrument, programs 1018 and 1006"
  measured_by: "@pie-tras with Gemini (Google) and Claude (Anthropic), on public Roman level 2 images"
  found_by: "@pie-tras with Gemini (Google); third-visit test by Claude (Anthropic). Earlier variable star searches in this field: OGLE, ESO VMC, Gaia, MACHO, EROS-2, @pmcao and colleagues, Prashanth BN, Nicholas Hernandez, @vishnu597 and scope-ml/roman"
data:
  survey: Roman WFI commissioning programs 1018 and 1006, Large Magellanic Cloud (detectors WFI06 and WFI08)
  release: "Public commissioning products at MAST and AWS Open Data, 9-30 November 2026"
  usage_rules: Public data without exclusive access
known_check:
  date: "2026-12-31"
  sources:
    - "OGLE-III and OGLE-IV, VMC DR7, MACHO, EROS-2, ASAS-SN, Gaia DR3 variables, AAVSO VSX, SIMBAD, NED and the Hubble Catalog of Variables (30 December)"
    - "Gaia DR4, 37,029 sources flagged VARIABLE (31 December)"
    - "DECam LMC variables (Franco et al. 2023, arXiv:2304.08133), 1,266 stars"
    - "Skydex, all entries and follow-ups through 2026-12-31 05:14 UTC"
    - "Zenodo: Cao et al. 25146633, 25148215; Prashanth BN 25740149, 25736734, 25735643, 25661008 and earlier; N. Hernandez 25522371 (both tables)"
    - "GitHub: scope-ml/roman, pmcao/illinisky, Aeterna-Data-AI-ML-Research/aeterna-sky-monitor. Hugging Face: vishnu597/roman-wfi-lmc-timeseries-variables (unvetted)"
  result: "None of the 40 stars matches a listed variable. The nearest are other stars that Gaia DR4 flags as variable, 0.71 arcsec away or more; the light change is within 0.30 pixel (0.03 arcsec) of our star each time. In the other lists the nearest is 1.98 arcsec away."
reported_to: "not yet"
viewer_data:
  plot:
    made_from: {"file": "findings/code/roman-lmc-wfi06-wfi08-faint-eclipsing-binaries/lead_lightcurve.csv", "x": "phase", "y": ["change_pct"], "err": "error_pct", "by": "visit"}
    mode: "scatter"
    x_label: "Phase (period 0.439663 d, deepest dip at 0.25)"
    y_label: "Change in F146 brightness (%)"
    series:
      - label: "Nov 17"
        style: points
        points:
          [[0.004, 7.14, 1.75], [0.016, 7.59, 1.75], [0.028, 6.78, 1.75], [0.0521, 8.49, 1.75], [0.0643, 4.56, 1.75], [0.0884, 7.72, 1.75], [0.1005, 2.65, 1.75], [0.1127, 3.52, 1.75],
           [0.1249, 3.68, 1.75], [0.137, 4.94, 1.75], [0.1492, 1.84, 1.75], [0.1614, -1.52, 1.75], [0.1737, -5.63, 1.75], [0.186, -6.63, 1.75], [0.1983, -12.76, 1.75], [0.2104, -18.43, 1.75],
           [0.2224, -19.24, 1.75], [0.2344, -23.88, 1.75], [0.2466, -24.29, 1.75], [0.2588, -24.84, 1.75], [0.2711, -23.11, 1.75], [0.2832, -15.75, 1.75], [0.2953, -14.38, 1.75], [0.3074, -10.06, 1.75],
           [0.3196, -9.7, 1.75], [0.3317, -1.84, 1.75], [0.3439, -1.12, 1.75], [0.3558, 1.52, 1.75], [0.368, 1.48, 1.75], [0.3798, 5.96, 1.75], [0.3921, 3.68, 1.75], [0.4041, 5.92, 1.75],
           [0.4164, 4.58, 1.75], [0.4286, 7.91, 1.75], [0.4531, 7.89, 1.75], [0.4651, 6.81, 1.75], [0.4897, 3.92, 1.75], [0.5019, 7.1, 1.75], [0.5142, 8.66, 1.75], [0.5262, 6.51, 1.75],
           [0.5384, 7.57, 1.75], [0.8954, 10.25, 1.75], [0.9074, 8.85, 1.75], [0.9195, 6.27, 1.75], [0.9315, 6.06, 1.75], [0.9436, 7.21, 1.75], [0.9556, 5.17, 1.75], [0.9677, 8.06, 1.75],
           [0.9797, 6.44, 1.75], [0.9919, 8.47, 1.75]]
      - label: "Nov 29-30"
        style: points
        points:
          [[0.0045, 2.58, 2.08], [0.0116, 3.69, 2.08], [0.0167, 6.26, 2.08], [0.0242, 8.48, 2.08], [0.0288, 2.69, 2.08], [0.0367, 6.27, 2.08], [0.0412, 11.5, 2.08], [0.0494, 4.77, 2.08],
           [0.0539, 5.55, 2.08], [0.0617, 3.49, 2.08], [0.0663, 2.07, 2.08], [0.0743, 7.26, 2.08], [0.0787, 6.83, 2.08], [0.0866, 3.81, 2.08], [0.0908, 5.49, 2.08], [0.0987, 4.41, 2.08],
           [0.1033, 2.58, 2.08], [0.1111, 4, 2.08], [0.1158, 1.97, 2.08], [0.1235, 5.17, 2.08], [0.1282, 3.26, 2.08], [0.1358, 0.71, 2.08], [0.1403, -1.22, 2.08], [0.1478, 1.96, 2.08],
           [0.1526, -1.5, 2.08], [0.1603, -1.79, 2.08], [0.1654, -5.92, 2.08], [0.1727, -3.36, 2.08], [0.1775, -7.16, 2.08], [0.1853, -6.67, 2.08], [0.1896, -10.35, 2.08], [0.1985, -12.53, 2.08],
           [0.2022, -11.49, 2.08], [0.2114, -14.02, 2.08], [0.2143, -14.35, 2.08], [0.2236, -16.46, 2.08], [0.2271, -16, 2.08], [0.236, -18.3, 2.08], [0.2398, -20.43, 2.08], [0.2486, -20.09, 2.08],
           [0.2521, -24.23, 2.08], [0.2606, -22.69, 2.08], [0.2643, -17.76, 2.08], [0.2732, -18.85, 2.08], [0.2765, -15.1, 2.08], [0.2853, -14.9, 2.08], [0.289, -16.57, 2.08], [0.2979, -14.71, 2.08],
           [0.3013, -12.1, 2.08], [0.31, -7.07, 2.08], [0.3141, -5.08, 2.08], [0.3227, -2.86, 2.08], [0.3266, -3.1, 2.08], [0.3349, -0.73, 2.08], [0.3392, -1.28, 2.08], [0.3474, -1.58, 2.08],
           [0.3519, 3.72, 2.08], [0.3596, 4.65, 2.08], [0.3644, 2.46, 2.08], [0.3723, 3.29, 2.08], [0.3767, 4.15, 2.08], [0.3843, -0.3, 2.08], [0.3894, 4.4, 2.08], [0.3967, 5.94, 2.08],
           [0.4018, 6.13, 2.08], [0.4088, 2.77, 2.08], [0.4142, 5.6, 2.08], [0.4215, 4.98, 2.08], [0.4266, 6.56, 2.08], [0.4343, 5.8, 2.08], [0.439, 1.49, 2.08], [0.4463, 3.38, 2.08],
           [0.4511, 3.5, 2.08], [0.4586, 5.52, 2.08], [0.4642, 6.69, 2.08], [0.4713, 5.87, 2.08], [0.4768, 6.13, 2.08], [0.4834, 2.18, 2.08], [0.4898, 5.24, 2.08], [0.4958, 6.13, 2.08],
           [0.5023, 5.88, 2.08], [0.5085, 5.64, 2.08], [0.5145, 8.13, 2.08], [0.5206, 6.22, 2.08], [0.5268, 6.79, 2.08], [0.5329, 7.17, 2.08], [0.5392, 7.49, 2.08], [0.5455, 8.8, 2.08],
           [0.5514, 3.01, 2.08], [0.5581, 6.61, 2.08], [0.5639, 3.97, 2.08], [0.5707, 9.96, 2.08], [0.5762, 7.81, 2.08], [0.5829, 8.34, 2.08], [0.5888, 5.55, 2.08], [0.5956, 4.49, 2.08],
           [0.6012, 4.72, 2.08], [0.6083, 4.46, 2.08], [0.6139, 4.27, 2.08], [0.621, 6.8, 2.08], [0.6263, 6.81, 2.08], [0.6332, 2.65, 2.08], [0.6384, 3.75, 2.08], [0.6456, 2.69, 2.08],
           [0.6508, 2.75, 2.08], [0.658, 3.54, 2.08], [0.6632, 0.1, 2.08], [0.6701, 2.99, 2.08], [0.6759, -1.06, 2.08], [0.6823, -4.53, 2.08], [0.6885, -2.3, 2.08], [0.6948, -3.8, 2.08],
           [0.7006, -3.84, 2.08], [0.7072, -6.31, 2.08], [0.7131, -8.12, 2.08], [0.7196, -8.66, 2.08], [0.7259, -9.84, 2.08], [0.732, -9.32, 2.08], [0.7382, -7.49, 2.08], [0.7443, -8.93, 2.08],
           [0.7507, -12.62, 2.08], [0.7565, -7.54, 2.08], [0.7636, -9.51, 2.08], [0.7692, -6.91, 2.08], [0.776, -6.35, 2.08], [0.7814, -9.38, 2.08], [0.7886, -7.63, 2.08], [0.7937, -8.5, 2.08],
           [0.801, -7.02, 2.08], [0.8059, -5.37, 2.08], [0.8131, 2.36, 2.08], [0.8181, -4.52, 2.08], [0.8256, -0.26, 2.08], [0.8305, -2.2, 2.08], [0.8377, -0.76, 2.08], [0.843, -0.4, 2.08],
           [0.8505, -1.07, 2.08], [0.8552, 2.5, 2.08], [0.8629, 9.49, 2.08], [0.8669, 5.19, 2.08], [0.8675, 3.85, 2.08], [0.8757, 5.64, 2.08], [0.8794, 6.14, 2.08], [0.8879, 2.46, 2.08],
           [0.8917, 8.71, 2.08], [0.9005, 4.14, 2.08], [0.9038, 8.96, 2.08], [0.9127, 2.77, 2.08], [0.9167, 7.33, 2.08], [0.9248, 6.9, 2.08], [0.9291, 10.28, 2.08], [0.9372, 4.07, 2.08],
           [0.9417, 8.74, 2.08], [0.9493, 7.94, 2.08], [0.9541, 5.65, 2.08], [0.962, 12, 2.08], [0.9666, 7.17, 2.08], [0.9745, 6.2, 2.08], [0.9795, 9.43, 2.08], [0.9869, 2.31, 2.08],
           [0.9918, 8.48, 2.08], [0.9993, 8.05, 2.08]]
      - label: "Nov 9-10"
        style: points
        points:
          [[0.1988, -12.85, 2.65], [0.2018, -14.14, 2.65], [0.2047, -15.65, 2.65], [0.2076, -13.54, 2.65], [0.2105, -16.39, 2.65], [0.219, -17.55, 2.65], [0.2219, -22.5, 2.65], [0.2248, -18.02, 2.65],
           [0.2395, -27.27, 2.65], [0.2425, -24.75, 2.65], [0.2454, -24.57, 2.65], [0.2539, -23.03, 2.65], [0.2569, -26.2, 2.65], [0.2598, -25.23, 2.65], [0.2627, -22.76, 2.65], [0.2656, -21.32, 2.65],
           [0.2742, -21.19, 2.65], [0.277, -22.67, 2.65], [0.2829, -18.75, 2.65], [0.2857, -18.59, 2.65], [0.2916, -16.96, 2.65], [0.2944, -15.17, 2.65], [0.2974, -13.55, 2.65], [0.3002, -14.03, 2.65],
           [0.303, -14.27, 2.65], [0.306, -8.13, 2.65], [0.312, -5.01, 2.65], [0.3148, -7.35, 2.65], [0.3177, -9.2, 2.65], [0.3206, -5.39, 2.65], [0.3234, -5.39, 2.65], [0.3314, 0.09, 2.65],
           [0.332, -0.52, 2.65], [0.3344, -1.5, 2.65], [0.3349, -1.17, 2.65], [0.3374, -1.57, 2.65], [0.3378, -1.64, 2.65], [0.3433, 5.6, 2.65], [0.3463, 1.69, 2.65], [0.3493, 2.53, 2.65],
           [0.3523, 1.42, 2.65], [0.361, 2.82, 2.65], [0.367, 6.65, 2.65], [0.37, 7.84, 2.65], [0.373, 3.79, 2.65], [0.376, 7.24, 2.65], [0.379, 6.26, 2.65], [0.3819, 7.27, 2.65],
           [0.3909, 6.58, 2.65], [0.3939, 7.4, 2.65], [0.3969, 8.47, 2.65], [0.3998, 5.93, 2.65], [0.4028, 8.67, 2.65]]
---

## Plain-language summary
Forty faint stars toward the Large Magellanic Cloud, a small neighbor of the Milky Way, dim by 16 to 55 percent again and again, like close pairs of stars that eclipse each other every few hours. Each one did so on three separate dates in November 2026.

## Introduction
This continues our searches of detectors [WFI01](https://skydex.org/roman-lmc-wfi01-faint-eclipsing-binaries) and [WFI13 and WFI04](https://skydex.org/roman-lmc-wfi13-wfi04-faint-eclipsing-binaries) with two more detectors, WFI06 and WFI08, and 591,293 more stars.

## Methods
We subtracted the average of 162 F146 images of 29-30 November (21.1 hours, program 1018) from each image and searched every star for repeating dips. The images of 17 November were measured directly, because the field turns during that visit. This gave 68 unlisted candidates with periods fitted to both dates.

The third visit, 288 F146 images of program 1006 on 9-10 November, played no part in finding them. The first two dates fixed the shape and depth, and left a short list of possible periods. The third visit chose among those, with only the average level free. A star passes with `r >= 0.85` on 17 November, `r >= 0.75` and a chi-squared gain of 28 or more on 9-10 November, a next-best period worse by 30 or more, and a light change centered within 0.35 pixel. Two aperture sizes had to agree. `verify.py` repeats the light curve tests.

## Results
**Forty of the 68 pass**, 20 on each detector. None of 240 tests on ordinary stars does, although those could use any period that the first two dates allow. For three of the 40, the third visit picked another of the possible periods than the first two dates had preferred.

| Star | Detector | F146 (AB) | Period (d) | Depth | Shape |
|---|---|---:|---:|---:|---|
| Roman J052204.74-691053.9 | WFI08 | 22.6 | 0.43966 | 27% | Two unequal dips, strongest third-visit signal |
| Roman J051956.02-691853.0 | WFI06 | 23.2 | 0.25999 | 47% | One narrow dip, flat in between |
| Roman J052210.83-691547.0 | WFI08 | 24.9 | 0.21238 | 55% | Two like dips, faintest and shortest period |
| Roman J051931.32-691834.3 | WFI06 | 23.1 | 0.33495 | 40% | Two like dips |
| Roman J051953.87-691743.4 | WFI06 | 23.2 | 0.48487 | 24% | Two unequal dips, longest period |

All 40 are in `targets.csv`.

## Discussion
These are candidates, from light curves alone. There are no spectra. Smooth, equal waves can also come from pulsation or from spots on a rotating star.

* **Periods.** In 32 stars the dips look alike, and we assume two per orbit, as in contact binaries. If there is only one, the period is half as long. Six stars have two unequal dips. Two have a single narrow dip (J051956.02-691853.0 and J051914.07-691934.5), and their orbits may be twice as long.
* **Weakest cases.** J051953.87-691743.4 and J052140.32-691209.2 just pass on 9-10 November (`r` of 0.75 and 0.76). The next-best period is closest for J051926.89-692032.0 (chi-squared worse by 71).
* **Crowding.** Light from neighbors can make dips look shallower than they are.
* **Held back.** The other 28 are not in this entry. Some had no dip during the third visit, some sit beside bright stars, and in two the changing star is a close neighbor.
