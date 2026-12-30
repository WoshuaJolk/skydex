---
id: roman-lmc-wfi13-wfi04-faint-eclipsing-binaries
name: "Roman J052145.72-694500.6"
batch_count: 42
short_description: "42 faint stars in two more Roman detectors toward the LMC that look like eclipsing pairs, seen in three visits"
claim: "Forty-two stars of F146 21.60-24.83 AB on Roman detectors WFI13 (21) and WFI04 (21) toward the Large Magellanic Cloud bar dim by 18-63% every 4.9-17.0 hours like eclipsing or contact binaries, and repeat in three Roman visits over 20.5 days. None matches a star in the 23 variable star lists we compared, or in our earlier WFI01 entries. These are candidates, from light curves alone."
claim_type: candidate-detection
kind: eclipsing-binary
uat:
  - Eclipsing binary stars
  - Large Magellanic Cloud
  - Contact binary stars
  - Detached binary stars
  - Infrared astronomy
moving: false
discoverer: "@pie-tras with Gemini (Google)"
discovered_date: "2026-12-30"
viewer: data-plot
images:
  cutouts:
    - src: findings/assets/roman-lmc-wfi13-wfi04-faint-eclipsing-binaries/j052145_ref.webp
      label: "Roman J052145.72-694500.6 · average F146 image (WFI13, AB 23.01)"
      crosshair: [0.5, 0.5]
    - src: findings/assets/roman-lmc-wfi13-wfi04-faint-eclipsing-binaries/j052145_diff.webp
      label: "Roman J052145.72-694500.6 · light missing at minimum (37% dip)"
      crosshair: [0.5, 0.5]
    - src: findings/assets/roman-lmc-wfi13-wfi04-faint-eclipsing-binaries/j052240_ref.webp
      label: "Roman J052240.12-692338.7 · average F146 image (WFI04, AB 22.93)"
      crosshair: [0.5, 0.5]
    - src: findings/assets/roman-lmc-wfi13-wfi04-faint-eclipsing-binaries/j052240_diff.webp
      label: "Roman J052240.12-692338.7 · light missing at minimum (34% dip)"
      crosshair: [0.5, 0.5]
    - src: findings/assets/roman-lmc-wfi13-wfi04-faint-eclipsing-binaries/j052255_ref.webp
      label: "Roman J052255.57-692135.0 · average F146 image (WFI04, AB 24.83)"
      crosshair: [0.5, 0.5]
    - src: findings/assets/roman-lmc-wfi13-wfi04-faint-eclipsing-binaries/j052255_diff.webp
      label: "Roman J052255.57-692135.0 · light missing at minimum (60% dip)"
      crosshair: [0.5, 0.5]
  fov_arcsec: 2.75
  figure: findings/assets/roman-lmc-wfi13-wfi04-faint-eclipsing-binaries/figure.webp
  figure_caption: "All 42 folded F146 light curves (deepest minimum at phase 0.25), and period against brightness. Blue: 29-30 November 2026. Orange: 17 November. Green: 9-10 November (Program 1006, at -25 deg roll on rotated or different detectors)."
coords:
  ra_deg: 80.440501
  dec_deg: -69.750176
  epoch_mjd: 61373.97
identifiers:
  - "Roman J052145.72-694500.6"
  - "Roman J052240.12-692338.7"
  - "Roman J052255.57-692135.0"
  - "Roman J052225.44-692242.0"
  - "Roman J052252.04-691941.0"
  - "Roman J052100.63-694449.4"
  - "Roman J052258.09-692254.5"
  - "Roman J052102.38-694331.4"
  - "Roman J052230.84-692528.6"
  - "Roman J052251.55-692201.0"
  - "Roman J052209.58-692102.0"
  - "Roman J052056.33-694435.3"
  - "Roman J052223.35-691834.5"
  - "Roman J052231.96-692414.2"
  - "Roman J052224.85-692044.2"
  - "Roman J052103.12-694333.5"
  - "Roman J052057.71-694246.5"
  - "Roman J052251.01-692143.1"
  - "Roman J052128.32-694426.9"
  - "Roman J052223.55-692257.7"
  - "Roman J052302.48-692116.0"
  - "Roman J052134.89-694523.6"
  - "Roman J052053.53-694355.7"
  - "Roman J052104.77-694504.6"
  - "Roman J052058.71-694321.2"
  - "Roman J052043.82-694529.8"
  - "Roman J052218.87-692441.0"
  - "Roman J052154.93-694541.7"
  - "Roman J052203.15-694340.3"
  - "Roman J052208.87-692527.6"
  - "Roman J052248.38-691954.0"
  - "Roman J052230.62-692424.8"
  - "Roman J052046.95-694709.7"
  - "Roman J052053.43-694328.0"
  - "Roman J052142.46-694449.3"
  - "Roman J052103.32-694627.2"
  - "Roman J052233.15-692536.3"
  - "Roman J052304.37-692223.3"
  - "Roman J052125.69-694639.9"
  - "Roman J052042.81-694723.0"
  - "Roman J052143.08-694255.9"
  - "Roman J052242.62-692138.6"
summary_rows:
  - label: brightness
    value: "F146 21.60-24.83 AB (median 23.20)"
    dim: "outside eclipse, L4-calibrated"
  - label: periods
    value: "0.2036-0.7080 days (4.89-16.99 hours)"
    dim: "five narrow detached systems may be twice as long, see Discussion"
  - label: seen again
    value: "42 of 42, on 17 and on 9-10 November"
    dim: "3 roll angles, 2-3 detectors per star across WFI01/04/13/14/15; median r = 0.959 and 0.933"
  - label: ordinary stars
    value: "0 of 518 and 0 of 453 pass the same tests"
    dim: "9-10 November (max dchi2 26.67) and 17 November (max dchi2 18.68)"
  - label: position of the change
    value: "0.01-0.23 pixel from the star (median 0.10)"
    dim: "0 dipoles across all 42 difference images"
  - label: nearest listed variable
    value: "0.96-5.49 arcsec (median 1.98)"
    dim: "nearest are brighter Gaia DR4 variables; 1.86 arcsec or more in the variable star lists other than Gaia DR4"
reproduce:
  command: python3 findings/code/roman-lmc-wfi13-wfi04-faint-eclipsing-binaries/verify.py
  files:
    - path: findings/code/roman-lmc-wfi13-wfi04-faint-eclipsing-binaries/verify.py
      label: Recomputes out-of-sample tests on the two visits not used in discovery, plus 971 ordinary control stars
    - path: findings/code/roman-lmc-wfi13-wfi04-faint-eclipsing-binaries/targets.csv
      label: Positions, 8-filter AB magnitudes, periods, depths, centroid offsets and test results of the 42 stars
    - path: findings/code/roman-lmc-wfi13-wfi04-faint-eclipsing-binaries/lead_lightcurve.csv
      label: Folded F146 light curve of Roman J052145.72-694500.6
    - path: findings/code/roman-lmc-wfi13-wfi04-faint-eclipsing-binaries/three_visit_photometry.csv
      label: F146 measurements of all 42 stars in the three visits
    - path: findings/code/roman-lmc-wfi13-wfi04-faint-eclipsing-binaries/quiet_controls.csv
      label: Test results of 453 Nov 17 and 518 Program 1006 ordinary control stars
    - path: findings/code/roman-lmc-wfi13-wfi04-faint-eclipsing-binaries/known_check_summary.csv
      label: All 23 catalogues and public lists compared, with nearest separation
  repo: https://github.com/pie-tras/astro-research
  data_inputs: "Public Roman WFI commissioning images (level 2) of programs 1018 and 1006, and level 4 catalogues for calibration, from MAST and AWS Open Data"
credit:
  observed_by: "NASA Nancy Grace Roman Space Telescope, Wide Field Instrument, programs 1018 and 1006"
  measured_by: "@pie-tras with Gemini (Google), on public Roman level 2 images"
  found_by: "@pie-tras with Gemini (Google). Earlier variable star searches in this field: OGLE, ESO VMC, Gaia, MACHO, EROS-2, the Hubble Catalog of Variables, Wang et al. (2025, JWST), @pmcao and colleagues, Prashanth BN, Nicholas Hernandez, @vishnu597, scope-ml/roman, @palvimaki, @rubind and N. M. Kamat"
data:
  survey: Roman WFI commissioning programs 1018 and 1006, Large Magellanic Cloud bar (detectors WFI13 and WFI04)
  release: "Public commissioning products at MAST and AWS Open Data, 9-30 November 2026"
  usage_rules: Public data without exclusive access
known_check:
  date: "2026-12-30"
  sources:
    - "OGLE-III and OGLE-IV, VMC DR7, MACHO, EROS-2, ASAS-SN, Gaia DR3 variables, AAVSO VSX, SIMBAD and NED"
    - "Gaia DR4 TAP (all 25,007 VARIABLE sources across WFI13 and WFI04; 5 brighter matches removed)"
    - "JWST periodic variables (Wang et al. 2025, ApJS 279, 56) and Hubble Catalog of Variables (Bonanos et al. 2019, A&A 630, A92, tableb2)"
    - "Skydex, all entries through 2026-12-30 05:39 UTC (including our own WFI01 entries and PR #5511)"
    - "Zenodo: Cao et al. 25146633, 25148215; Prashanth BN 25740149, 25736734, 25735643, 25694611, 25692374, 25651786, 25661008; N. Hernandez 25522371 (both tables, 1 match removed); N. M. Kamat 25114896; Gaia DR4 observing list 25637048"
    - "DECam LMC variables (Franco et al. 2023, New Astronomy 103, 102043, arXiv:2304.08133), 1,266 stars from VizieR J/other/NewA/103.J2043"
    - "Hugging Face: vishnu597/roman-wfi-lmc-timeseries-variables (unvetted, 6 matches removed). GitHub: scope-ml/roman (13,295 positions checked in memory only, unvetted, 7 matches removed), pmcao/illinisky, Aeterna-Data-AI-ML-Research/aeterna-sky-monitor"
  result: "None of the 42 stars matches a listed variable. The nearest are different, brighter Gaia DR4 variables, 0.96 arcsec away or more (median 1.98); the light change is within 0.23 pixel (0.03 arcsec) of our star each time. In the variable star lists other than Gaia DR4 the nearest is 1.86 arcsec away. The DECam list has stars around WFI04 but none near the south and west of WFI13, so it may not cover all of WFI13. One more star that passed every test, J052235.78-692008.6, was removed because N. Hernandez had listed it (RLMC-3742)."
reported_to: "not yet"
viewer_data:
  plot:
    made_from: {"file": "findings/code/roman-lmc-wfi13-wfi04-faint-eclipsing-binaries/lead_lightcurve.csv", "x": "phase", "y": ["rel_flux_pct"], "err": "rel_err_pct", "by": "visit"}
    mode: "scatter"
    x_label: "Phase (period 0.270728 d, deepest minimum at 0.25)"
    y_label: "Change in F146 brightness (%)"
    series:
      - label: "Nov 17 (P1018, +13 deg)"
        style: points
        points:
          [[0.0251, 1.44, 2.31], [0.0544, -1.99, 2.29], [0.0839, -5.87, 2.14], [0.1135, -10.32, 2.19], [0.1430, -14.24, 2.09], [0.1727, -22.52, 2.09], [0.2026, -29.35, 2.13], [0.2324, -34.88, 2.04],
           [0.2622, -38.06, 2.26], [0.2916, -30.70, 2.04], [0.3209, -20.95, 2.11], [0.3508, -13.39, 2.16], [0.3803, -10.25, 2.19], [0.4100, -4.78, 2.25], [0.4395, -2.73, 2.21], [0.4692, 4.14, 2.23],
           [0.4985, 0.44, 2.23], [0.5280, -2.48, 2.24], [0.5570, -3.08, 2.27], [0.5867, -5.80, 2.29], [0.6164, -10.70, 2.21], [0.6465, -17.62, 2.09], [0.6759, -25.35, 2.17], [0.7058, -30.89, 1.99],
           [0.7356, -33.80, 2.03], [0.7605, -31.15, 2.06], [0.7655, -35.44, 2.03], [0.7898, -30.68, 2.07], [0.7950, -30.12, 2.12], [0.8192, -25.47, 2.16], [0.8485, -13.68, 2.04], [0.8779, -9.57, 2.16],
           [0.9074, -8.22, 2.15], [0.9369, -5.00, 2.26], [0.9661, -1.33, 2.20], [0.9957, 2.85, 2.23]]
      - label: "Nov 29-30 (P1018, wfi13)"
        style: points
        points:
          [[0.0051, 3.89, 2.69], [0.0141, -1.24, 2.62], [0.0142, -6.70, 2.60], [0.0347, -1.88, 2.66], [0.0348, -5.23, 2.66], [0.0452, -0.60, 2.63], [0.0547, -4.02, 2.66], [0.0549, -1.75, 2.66],
           [0.0655, -1.44, 2.65], [0.0748, -8.33, 2.62], [0.0750, 2.40, 2.62], [0.0950, -7.44, 2.65], [0.0951, -5.61, 2.62], [0.1066, -5.87, 2.65], [0.1146, -15.25, 2.58], [0.1265, -9.80, 2.62],
           [0.1344, -22.25, 2.51], [0.1350, -7.30, 2.56], [0.1546, -16.39, 2.63], [0.1561, -17.57, 2.57], [0.1669, -22.50, 2.52], [0.1749, -25.69, 2.58], [0.1863, -29.30, 2.57], [0.1865, -26.03, 2.57],
           [0.1950, -31.72, 2.51], [0.1977, -24.91, 2.51], [0.2065, -37.43, 2.50], [0.2151, -39.48, 2.49], [0.2181, -36.14, 2.45], [0.2264, -30.77, 2.43], [0.2270, -24.97, 2.44], [0.2351, -38.61, 2.45],
           [0.2378, -38.60, 2.43], [0.2462, -40.33, 2.49], [0.2468, -36.27, 2.48], [0.2549, -27.76, 2.44], [0.2579, -36.01, 2.47], [0.2671, -47.56, 2.45], [0.2755, -37.79, 2.48], [0.2779, -43.32, 2.46],
           [0.2868, -25.02, 2.50], [0.2871, -32.82, 2.45], [0.3069, -18.97, 2.51], [0.3076, -36.90, 2.51], [0.3153, -18.41, 2.55], [0.3181, -29.29, 2.52], [0.3277, -24.76, 2.60], [0.3351, -21.87, 2.58],
           [0.3381, -18.42, 2.59], [0.3480, -17.77, 2.57], [0.3487, -15.60, 2.58], [0.3690, -12.37, 2.60], [0.3697, -14.71, 2.64], [0.3750, -4.87, 2.59], [0.3787, -15.53, 2.62], [0.3890, -0.60, 2.62],
           [0.3894, -9.64, 2.61], [0.3954, -2.83, 2.67], [0.3993, -7.45, 2.67], [0.4096, -14.00, 2.57], [0.4097, -0.68, 2.58], [0.4153, 3.28, 2.66], [0.4295, -2.84, 2.66], [0.4300, -2.85, 2.70],
           [0.4352, 5.73, 2.65], [0.4391, -0.18, 2.67], [0.4492, -2.47, 2.68], [0.4496, -1.94, 2.68], [0.4591, -4.89, 2.66], [0.4692, -7.79, 2.63], [0.4700, 2.40, 2.65], [0.4897, -4.41, 2.66],
           [0.4899, 6.07, 3.01], [0.5000, 6.86, 2.65], [0.5100, -4.13, 2.67], [0.5100, -2.15, 2.68], [0.5204, 0.73, 2.73], [0.5298, -6.09, 2.62], [0.5301, 0.86, 2.65], [0.5499, 3.58, 2.67],
           [0.5504, 3.93, 2.69], [0.5605, -2.24, 2.62], [0.5703, 1.94, 2.64], [0.5812, -2.46, 2.65], [0.5905, 4.86, 2.61], [0.5906, -17.29, 2.58], [0.6103, -11.92, 2.66], [0.6105, -2.98, 2.64],
           [0.6215, -12.63, 2.58], [0.6309, -19.28, 2.61], [0.6424, -20.12, 2.59], [0.6502, -7.86, 2.56], [0.6505, -26.15, 2.53], [0.6706, -20.62, 2.55], [0.6709, -24.24, 2.60], [0.6831, -8.26, 2.44],
           [0.6902, -30.53, 2.52], [0.6905, -23.45, 2.55], [0.7031, -33.47, 2.51], [0.7103, -28.72, 2.54], [0.7109, -32.83, 2.46], [0.7306, -38.02, 2.54], [0.7316, -34.05, 2.49], [0.7431, -34.15, 2.48],
           [0.7503, -28.18, 2.47], [0.7628, -28.89, 2.49], [0.7711, -29.93, 2.47], [0.7712, -31.81, 2.47], [0.7917, -35.31, 2.52], [0.7917, -29.85, 2.53], [0.8037, -24.82, 2.46], [0.8118, -32.67, 2.56],
           [0.8245, -21.54, 2.56], [0.8315, -11.62, 2.54], [0.8315, -21.12, 2.56], [0.8514, -16.53, 2.60], [0.8521, -12.52, 2.62], [0.8648, -14.49, 2.60], [0.8717, -15.89, 2.59], [0.8719, -10.11, 2.61],
           [0.8845, -13.43, 2.64], [0.8916, -16.94, 2.59], [0.8917, -3.12, 2.60], [0.9122, -7.49, 2.67], [0.9124, -1.25, 2.68], [0.9244, -2.59, 2.67], [0.9326, 9.32, 2.67], [0.9327, -5.95, 2.63],
           [0.9439, -2.52, 2.66], [0.9532, 5.41, 2.63], [0.9532, -6.19, 3.08], [0.9730, -6.42, 2.70], [0.9738, 2.31, 2.65], [0.9848, -0.64, 2.68], [0.9936, -6.33, 2.64], [0.9941, 0.36, 2.64]]
      - label: "Nov 9-10 (P1006, wfi14/wfi15)"
        style: points
        points:
          [[0.1060, -8.07, 2.45], [0.1203, -11.22, 2.50], [0.1343, -7.76, 2.42], [0.1624, -23.85, 2.30], [0.1764, -21.51, 2.44], [0.1905, -28.27, 2.49], [0.2050, -32.23, 2.34], [0.2327, -38.04, 2.27],
           [0.2470, -38.55, 2.26], [0.9814, -0.13, 2.51]]
---

## Plain-language summary
Forty-two faint stars in two more detectors of the Roman Space Telescope toward the Large Magellanic Cloud dim by 18 to 63 percent every 4.9 to 17.0 hours. They behave like close pairs of stars that eclipse each other, and every one repeats across three separate Roman visits spanning 20.5 days.

## Introduction
In [our earlier entry](https://skydex.org/roman-lmc-wfi01-faint-eclipsing-binaries), searching all 350,491 stars on Roman detector WFI01 turned up 18 faint three-visit eclipsing binary candidates down to F146 24.1 AB. A survey of all 18 detectors in commissioning program 1018 showed that detectors **WFI13** (closest to the Large Magellanic Cloud bar centre, 0.19 deg away) and **WFI04** combine over 71 percent three-visit overlap with program 1006, eight-filter coverage, and zero overlap with the Hubble Catalog of Variables, JWST Wang et al. (2025), or [@palvimaki's three-visit list](https://skydex.org/roman-lmc-three-visits). Here we extend our full-star image-subtraction search to all **674,494** stars across WFI13 (346,897) and WFI04 (327,597).

## Methods
On each detector we averaged 162 F146 images from 29-30 November 2026 (21.1 hours) using our updated pixel-phase subtraction model (which removes dither-pattern baseline steps during eclipses), subtracted the average from each image, and searched every star with fast Lomb-Scargle and box-folding periodograms. Two independent visits then tested every candidate: 72 images on WFI13/WFI14 and 36 on WFI04 from 17 November (+13 deg roll, 12.1 days earlier), and 106 eight-filter images (`F062` to `F213`) from program 1006 on 9-10 November (-25 deg roll, 20.5 days earlier, on WFI14/WFI15 for WFI13 targets and WFI01/WFI04 for WFI04 targets), calibrated to Roman level 4 PSF fluxes to 0.8-1.9 percent per band.

The light curve from 29-30 November had to predict 17 November out of sample (`r >= 0.85`, `dchi2 >= 75`), and both together had to predict 9-10 November F146 (`r >= 0.75`, `dchi2 >= 28`, with period alias gap `>= 30` and difference-image centroid offset `<= 0.25` pixel). `verify.py` repeats this exact test. Across known OGLE-IV variables recovered in all three visits in the same runs, our periods agree with 10-year OGLE-IV values to 0.005-0.025 percent median error.

## Results
The three-visit search returned 95 gold candidates before external vetting (36 on WFI13, 59 on WFI04). Cross-matching against 23 catalogues and public lists removed 29 matches (5 in Skydex, 5 in Prashanth BN Zenodo lists, 5 brighter stars flagged `VARIABLE` in Gaia DR4, 1 in Nicholas Hernandez's Zenodo tables, 6 in `vishnu597` [unvetted], and 7 positional overlaps with `scope-ml/roman` [unvetted]), leaving 66 unlisted stars. Visual inspection of their phase folds and difference images rejected 1 noisy edge stamp, leaving 65 candidates, of which **42** (21 on WFI13, 21 on WFI04) pass the limits above. None of 453 ordinary stars on 17 November and none of 518 in program 1006 pass them. The program 1006 limit (`dchi2 >= 28`) is just above the highest ordinary star (26.67), so stars near it are the least certain.

| Star | Detector | F146 (AB) | Period (d) | Depth | Shape |
|---|---|---:|---:|---:|---|
| Roman J052145.72-694500.6 | WFI13 | 23.01 | 0.27073 | 37% | Contact/semi-detached, unequal minima (37% and 31%) |
| Roman J052240.12-692338.7 | WFI04 | 22.93 | 0.31163 | 34% | Contact binary, strongest third-visit signal |
| Roman J052255.57-692135.0 | WFI04 | 24.83 | 0.20355 | 60% | Contact binary, faintest and reddest (4.89 h) |
| Roman J052056.33-694435.3 | WFI13 | 23.67 | 0.26885 | 63% | Deep unequal-minima binary (63% and 52%) |
| Roman J052225.44-692242.0 | WFI04 | 22.87 | 0.60231 | 37% | Narrow detached eclipse |
| Roman J052104.77-694504.6 | WFI13 | 23.39 | 0.40869 | 43% | Detached/Beta Lyrae, unequal minima (43% and 27%) |

All 42 stars are listed in `targets.csv`. Thirty-three have both F062 and F158 colours from program 1006 (`F062 - F158` from -0.64 to +1.22), but from 1 to 3 images each at an unknown point of the cycle, so we do not use them to say what kind of stars these are. The faintest star, `Roman J052255.57-692135.0` (`F146 = 24.83` AB, `60%` deep), also has the shortest period (`4.89` hours) and the reddest colour.

## Discussion
These are candidates, from light curves and photometry alone. There are no spectra. Smooth, equal waves can also come from pulsation or from spots on a rotating star.

* **Periods.** Five stars with one narrow detached eclipse per cycle (J052225.44-692242.0, J052252.04-691941.0, J052230.84-692528.6, J052203.15-694340.3, J052242.62-692138.6) may have twice the quoted period if their primary and secondary eclipses are equally deep. For contact binaries with nearly equal minima we adopt two eclipses per orbit; several systems (`Roman J052145.72-694500.6`, `Roman J052056.33-694435.3`, `Roman J052104.77-694504.6`, `Roman J052248.38-691954.0`) show clearly unequal primary and secondary eclipses that fix the orbital period directly.
* **Cycle-count aliases.** Every star beats the next-best 20.5-day cycle-count alias by at least `dchi2 = 37.3` (median `124.3`). `Roman J052230.62-692424.8` is the closest case (`dchi2 = 37.3`).
* **Single-epoch colours and crowding.** Because program 1006 took only 1-3 exposures per non-F146 filter, individual `F062 - F158` colours are not phase-corrected for eclipse state and can shift by tenths of a magnitude when an exposure falls near minimum. Crowding from nearby LMC bar stars can also dilute apparent eclipse depths.
* **Held back.** Twenty-three additional visually verified three-visit unlisted candidates are saved in the companion repository (`findings/roman_lmc_wfi13_wfi04_three_visit.csv`) and held back from this batch because program 1006 had weaker eclipse phase coverage (`dchi2 < 28`), a closer alias gap, or `DIFF` offset between 0.27 and 0.40 pixel.
