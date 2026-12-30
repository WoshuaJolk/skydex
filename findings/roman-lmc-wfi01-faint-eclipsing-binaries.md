---
id: roman-lmc-wfi01-faint-eclipsing-binaries
name: "Roman J052226.96-692915.0"
batch_count: 18
short_description: "18 faint stars toward the Large Magellanic Cloud that look like eclipsing pairs, seen in three Roman visits"
claim: "Eighteen stars of F146 22.1-24.1 AB toward the Large Magellanic Cloud bar dim by 18-42% every 5.0-14.5 hours like eclipsing or contact binaries, and repeat in three Roman visits over 20.5 days. None is in the variable star lists we compared, or in our earlier entry roman-lmc-nineteen-variable-stars. These are candidates, from light curves alone."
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
    - src: findings/assets/roman-lmc-wfi01-faint-eclipsing-binaries/j052226_ref.webp
      label: "Roman J052226.96-692915.0 · average F146 image (AB 22.44)"
      crosshair: [0.5, 0.5]
    - src: findings/assets/roman-lmc-wfi01-faint-eclipsing-binaries/j052226_diff.webp
      label: "Roman J052226.96-692915.0 · light missing at minimum (26% dip)"
      crosshair: [0.5, 0.5]
    - src: findings/assets/roman-lmc-wfi01-faint-eclipsing-binaries/j052141_ref.webp
      label: "Roman J052141.51-693120.8 · average F146 image (AB 22.64)"
      crosshair: [0.5, 0.5]
    - src: findings/assets/roman-lmc-wfi01-faint-eclipsing-binaries/j052141_diff.webp
      label: "Roman J052141.51-693120.8 · light missing at minimum (31% dip)"
      crosshair: [0.5, 0.5]
    - src: findings/assets/roman-lmc-wfi01-faint-eclipsing-binaries/j052200k_ref.webp
      label: "Roman J052200.59-693149.9 · average F146 image (AB 24.11)"
      crosshair: [0.5, 0.5]
    - src: findings/assets/roman-lmc-wfi01-faint-eclipsing-binaries/j052200k_diff.webp
      label: "Roman J052200.59-693149.9 · light missing at minimum (40% dip)"
      crosshair: [0.5, 0.5]
  fov_arcsec: 2.75
  figure: findings/assets/roman-lmc-wfi01-faint-eclipsing-binaries/figure.webp
  figure_caption: "All 18 light curves, folded at the period in the table. Blue: 29-30 November 2026, the images the search used. Orange: 17 November. Green: 9-10 November, on other detectors. The deepest minimum is at phase 0.25."
coords:
  ra_deg: 80.612353
  dec_deg: -69.487492
  epoch_mjd: 61373.92
identifiers:
  - "Roman J052226.96-692915.0"
  - "Roman J052121.31-693046.8"
  - "Roman J052141.51-693120.8"
  - "Roman J052134.11-692749.5"
  - "Roman J052149.69-692658.6"
  - "Roman J052233.47-692820.4"
  - "Roman J052203.01-692648.1"
  - "Roman J052152.65-693201.6"
  - "Roman J052145.24-692730.2"
  - "Roman J052156.14-692632.5"
  - "Roman J052139.15-693254.8"
  - "Roman J052200.59-693149.9"
  - "Roman J052202.20-692634.1"
  - "Roman J052219.23-692756.1"
  - "Roman J052231.14-692851.5"
  - "Roman J052205.00-692627.5"
  - "Roman J052152.54-693147.8"
  - "Roman J052217.92-693210.6"
summary_rows:
  - label: brightness
    value: "F146 22.14-24.11 AB (median 22.96)"
    dim: "outside eclipse"
  - label: periods
    value: "0.207-0.604 days (5.0-14.5 hours)"
    dim: "a few may be twice as long, see Discussion"
  - label: seen again
    value: "18 of 18, on 17 and on 9-10 November"
    dim: "3 roll angles, 3-7 detectors per star; median correlation 0.96 and 0.97"
  - label: ordinary stars
    value: "0 of 199 and 0 of 271 pass the same tests"
    dim: "9-10 November and 17 November"
  - label: position of the change
    value: "0.01-0.25 pixel from the star (median 0.11)"
  - label: nearest listed variable
    value: "2.21-10.32 arcsec (median 6.09)"
    dim: "9.76 arcsec or more from our earlier entry"
reproduce:
  command: python3 findings/code/roman-lmc-wfi01-faint-eclipsing-binaries/verify.py
  files:
    - path: findings/code/roman-lmc-wfi01-faint-eclipsing-binaries/verify.py
      label: Tests each star on the two visits that the period search did not use, and the ordinary stars
    - path: findings/code/roman-lmc-wfi01-faint-eclipsing-binaries/targets.csv
      label: Positions, magnitudes in 8 filters, periods, depths and test results of the 18 stars
    - path: findings/code/roman-lmc-wfi01-faint-eclipsing-binaries/lead_lightcurve.csv
      label: Folded F146 light curve of Roman J052226.96-692915.0
    - path: findings/code/roman-lmc-wfi01-faint-eclipsing-binaries/three_visit_photometry.csv
      label: F146 measurements of all 18 stars in the three visits
    - path: findings/code/roman-lmc-wfi01-faint-eclipsing-binaries/quiet_controls.csv
      label: Test results of 199 and 271 ordinary stars
    - path: findings/code/roman-lmc-wfi01-faint-eclipsing-binaries/known_check_summary.csv
      label: Every list compared, with the nearest match
  repo: https://github.com/pie-tras/astro-research
  data_inputs: "Public Roman WFI commissioning images (level 2) of programs 1018 and 1006, and level 4 catalogues for calibration, from MAST and AWS Open Data"
credit:
  observed_by: "NASA Nancy Grace Roman Space Telescope, Wide Field Instrument, programs 1018 and 1006"
  measured_by: "@pie-tras with Gemini (Google), on public Roman level 2 images"
  found_by: "@pie-tras with Gemini (Google); periods and list comparison checked with Claude (Anthropic). Earlier variable star searches in this field: Wang et al. (2025, JWST), the Hubble Catalog of Variables, @pmcao and colleagues, Prashanth BN, Nicholas Hernandez, @vishnu597, scope-ml/roman, @palvimaki, @rubind and N. M. Kamat"
data:
  survey: Roman WFI commissioning programs 1018 and 1006, Large Magellanic Cloud bar
  release: "Public commissioning products at MAST and AWS Open Data, 9-30 November 2026"
  usage_rules: Public data without exclusive access
known_check:
  date: "2026-12-30"
  sources:
    - "OGLE-III and OGLE-IV, VMC DR7, MACHO, EROS-2, Gaia DR3 variables, AAVSO VSX, SIMBAD and NED"
    - "Gaia DR4 (part of the field only; these stars are too faint for Gaia)"
    - "JWST periodic variables (Wang et al. 2025, ApJS 279, 56)"
    - "Hubble Catalog of Variables (Bonanos et al. 2019, A&A 630, A92)"
    - "Skydex, all entries on 2026-12-30 02:01 UTC, with our own"
    - "Zenodo: Cao et al. 25146633, 25148215; Prashanth BN 25740149, 25736734, 25735643, 25694611, 25692374, 25651786; N. Hernandez 25522371; N. M. Kamat 25114896"
    - "Hugging Face: vishnu597/roman-wfi-lmc-timeseries-variables. GitHub: scope-ml/roman (positions only), pmcao/illinisky, Aeterna-Data-AI-ML-Research/aeterna-sky-monitor"
  result: "No listed variable within 2.2 arcsec of any of the 18 stars. A nineteenth star, Roman J052143.62-692845.6, was removed because the Hubble Catalog of Variables lists it as a candidate (MatchID 28834872, 0.02 arcsec away). Not compared: the 1,266 new variables from DECam (arXiv:2304.08133), whose table we could not reach."
reported_to: "not yet"
viewer_data:
  plot:
    made_from: {"file": "findings/code/roman-lmc-wfi01-faint-eclipsing-binaries/lead_lightcurve.csv", "x": "phase", "y": ["rel_flux_pct"], "err": "rel_err_pct", "by": "visit"}
    mode: "scatter"
    x_label: "Phase (period 0.60428 d, deepest minimum at 0.25)"
    y_label: "Change in F146 brightness (%)"
    series:
      - label: "Nov 17 (P1018, +13 deg)"
        style: points
        points:
          [[0.2144, -19.59, 1.97], [0.2188, -22.61, 1.91], [0.2232, -27.22, 1.92], [0.2276, -24.63, 1.93], [0.232, -26.19, 2.05], [0.2364, -21.8, 1.81], [0.2407, -25.11, 1.98], [0.2451, -26.03, 2.07],
           [0.2495, -22.36, 1.89], [0.2539, -24.94, 1.85], [0.2583, -24.45, 2.01], [0.2626, -27.11, 1.95], [0.267, -25.49, 1.96], [0.2714, -25.77, 1.91], [0.2758, -29.48, 2.09], [0.2802, -22.83, 1.87],
           [0.2847, -24.98, 2.08], [0.2891, -21.66, 1.89], [0.2935, -22.38, 2.09], [0.2978, -17.64, 1.91], [0.3022, -18.25, 2], [0.3065, -19.08, 2.04], [0.3109, -16.52, 2.01], [0.3154, -16.33, 2.11],
           [0.3198, -15.86, 1.92], [0.3241, -12.93, 2.2], [0.3285, -11.03, 2.07], [0.333, -7.27, 2.01], [0.3373, -5.24, 2.06], [0.3417, -7.25, 1.85], [0.3461, -4.82, 2.07], [0.3504, -4.96, 1.94],
           [0.3593, -7.42, 2.11], [0.3637, -7.97, 1.98], [0.3726, -5.98, 2.03], [0.3858, -3.17, 1.95], [0.3991, -4.1, 1.95], [0.4125, -5.08, 2.02], [0.4258, -4.68, 2.16], [0.4392, -3.49, 1.94],
           [0.4524, -3.01, 1.83], [0.4655, -5.94, 2.13], [0.4744, -6.08, 2.12], [0.4789, -4.53, 2.24], [0.4878, -3.84, 2.1], [0.4921, -1.2, 2.06], [0.5011, -2.35, 1.99], [0.5054, 1.55, 1.93],
           [0.5142, -1.77, 1.96], [0.5186, -2.24, 2.15], [0.5319, -2.88, 2.02], [0.5363, -5.34, 2.07], [0.5407, -4.68, 1.98], [0.545, -0.72, 1.91], [0.5494, -3.57, 2.08], [0.5583, -5.53, 2.18],
           [0.5626, -4.09, 1.95], [0.5669, -4.13, 2.09], [0.5713, -6.81, 2.12], [0.5758, -3.35, 2.01], [0.5846, -1.71, 1.98], [0.5891, -1.92, 2.1], [0.5979, -3.64, 1.92], [0.6024, -2.59, 2.04],
           [0.6114, -3.58, 2.03], [0.6157, -6.77, 1.95], [0.6202, -8.53, 2.06], [0.6246, -4.39, 1.95], [0.6379, -4.44, 2.04], [0.6425, -3.86, 2], [0.6469, -5.58, 1.82], [0.6513, -6.96, 2.05],
           [0.6603, -5.12, 2.26], [0.6647, -4.8, 2.04], [0.6691, -6.47, 2.03], [0.6734, -8.32, 2.01], [0.6779, -6.68, 1.93], [0.6868, -9.48, 1.96]]
      - label: "Nov 29-30 (P1018, wfi01)"
        style: points
        points:
          [[0.0005, -4.08, 2], [0.0037, -4.65, 1.98], [0.0097, -2.43, 1.99], [0.0126, -6.2, 2.03], [0.0191, -0.99, 2.06], [0.0215, 1.2, 2.06], [0.0282, -5.12, 1.99], [0.0371, -7.16, 2],
           [0.0461, -1.04, 2.04], [0.0551, 0.63, 2.02], [0.064, -4.47, 2], [0.073, 0.7, 2.02], [0.082, -5.66, 2], [0.0911, -5.44, 1.98], [0.1002, -8.07, 2.01], [0.1094, -7.79, 1.99],
           [0.1184, -8.79, 1.96], [0.1273, -3.49, 2.03], [0.1362, -5.62, 2], [0.1453, -2.5, 1.98], [0.1545, -1.68, 2], [0.1637, -5.65, 2.01], [0.1725, -9.15, 1.95], [0.1816, -12.42, 1.96],
           [0.1909, -13.73, 1.95], [0.1999, -24.76, 1.92], [0.209, -23.45, 1.94], [0.2183, -22.14, 1.97], [0.2274, -23.87, 1.9], [0.2366, -24.12, 1.86], [0.2455, -25.69, 1.91], [0.2544, -20.64, 1.88],
           [0.2634, -25.73, 1.92], [0.2723, -24.15, 1.92], [0.2815, -27.78, 1.88], [0.2906, -26.92, 1.94], [0.2999, -21.18, 1.95], [0.3088, -15.77, 1.94], [0.318, -14.55, 1.98], [0.3268, -12.65, 1.96],
           [0.3357, -12, 1.99], [0.3447, -5.48, 2.01], [0.3534, -6.27, 1.99], [0.3627, -7.26, 1.99], [0.3717, -4.43, 2.04], [0.3808, -5.15, 1.99], [0.3898, -7.01, 2], [0.3988, -5.98, 1.97],
           [0.4079, -4.08, 2.01], [0.4171, -4.89, 2.01], [0.4263, -4.84, 2.01], [0.4352, -3.37, 2], [0.4444, -10.06, 1.98], [0.4533, -2.04, 2.03], [0.4621, 2.92, 2.08], [0.4712, 2.63, 2.01],
           [0.4802, 4.91, 2.03], [0.4891, 0.93, 2.04], [0.4979, -1.08, 1.97], [0.507, -2.12, 2.04], [0.516, 1.25, 2.04], [0.5251, -2.65, 2.01], [0.5348, -2.74, 2.03], [0.5442, -4.67, 2.05],
           [0.553, -3.84, 1.99], [0.5621, -2.03, 2.01], [0.566, -3.85, 2.05], [0.5712, -4.58, 2.03], [0.575, -5.72, 2.01], [0.58, -4.22, 2.01], [0.5839, -6.38, 1.99], [0.5891, -5.29, 2.01],
           [0.5928, -5.93, 2.01], [0.5979, -5.91, 2.02], [0.6022, -8.13, 1.97], [0.6071, -5.12, 2.03], [0.6111, -5.27, 2.03], [0.6159, -4.93, 2.03], [0.6203, -3.51, 2.03], [0.6251, -10.11, 2.02],
           [0.6293, -8.12, 1.98], [0.634, -6.62, 1.99], [0.6384, -8.7, 2.02], [0.6431, -7.62, 1.98], [0.6478, -7.65, 2.02], [0.652, -8.33, 1.99], [0.6568, -6.92, 1.98], [0.6612, -4.03, 2],
           [0.666, -8.04, 1.98], [0.67, -11.16, 2], [0.6749, -7.54, 2], [0.679, -5.89, 2], [0.6837, -10.83, 1.98], [0.6878, -16.62, 1.93], [0.6927, -14.03, 1.98], [0.697, -15.86, 1.96],
           [0.702, -12.34, 2.24], [0.7063, -18.93, 1.96], [0.711, -13.35, 1.94], [0.7151, -17.12, 1.95], [0.72, -15.43, 2], [0.724, -8.34, 1.97], [0.7289, -16.94, 1.97], [0.7332, -17.77, 1.97],
           [0.7379, -15.66, 1.94], [0.7421, -12.3, 1.94], [0.747, -13.33, 1.96], [0.751, -12.31, 1.97], [0.756, -15.05, 1.98], [0.7603, -15.93, 1.99], [0.7648, -12, 1.91], [0.7691, -20.13, 1.94],
           [0.7738, -14.26, 1.96], [0.778, -14.31, 1.98], [0.7831, -16.19, 1.95], [0.7872, -15.11, 1.96], [0.7919, -21.49, 1.96], [0.7964, -14.11, 1.96], [0.8007, -11.5, 2], [0.8056, -13.74, 1.97],
           [0.8098, -15.07, 1.99], [0.8145, -9.39, 1.99], [0.8187, -11.94, 1.95], [0.8237, -12.72, 1.96], [0.828, -12.02, 2.01], [0.8329, -8.12, 2.05], [0.8372, -3.63, 2.01], [0.8422, -7.3, 2.02],
           [0.8462, -2.34, 2], [0.8511, -8.37, 1.97], [0.855, -9.39, 1.98], [0.8601, -8.04, 1.99], [0.8639, -4.55, 2.04], [0.8691, -8.05, 2.02], [0.873, -9.81, 1.99], [0.8779, -5.73, 1.98],
           [0.882, -5.89, 1.99], [0.8868, -9.52, 2], [0.8913, -3.14, 2.03], [0.8958, -5.22, 2], [0.9004, -5.39, 1.98], [0.9049, -3.63, 2], [0.9096, -5.62, 2.04], [0.9139, -9.42, 2.02],
           [0.9188, -4.41, 2.01], [0.9229, -6.45, 2], [0.9279, -3.18, 2.96], [0.9319, -5.56, 2], [0.9369, -4.66, 2.04], [0.9407, -3.66, 2], [0.9461, -7.66, 2], [0.95, 1, 2.03],
           [0.9551, -6.96, 2], [0.9589, -1.32, 1.99], [0.9641, -4.72, 2.03], [0.9678, 0.41, 2.02], [0.9731, -5.18, 2.02], [0.9767, -2.49, 2.03], [0.9822, -4.98, 1.96], [0.9856, -5.37, 1.98],
           [0.991, 2.12, 2.04], [0.9946, -3.67, 2.04]]
      - label: "Nov 9-10 (P1006, 4 detectors)"
        style: points
        points:
          [[0.1908, -14.69, 1.97], [0.1974, -18.58, 2.08], [0.2169, -25.81, 2.06], [0.2406, -30.19, 2.01], [0.247, -27.76, 2.13], [0.3493, -6.13, 1.89], [0.3555, -5.81, 2.32], [0.3598, -7.09, 2.24],
           [0.3894, -4.53, 2], [0.4294, -7.35, 2.12]]
---

## Plain-language summary
Eighteen faint stars toward the Large Magellanic Cloud dim by 18 to 42 percent every 5 to 14.5 hours. They look like close pairs of stars that pass in front of each other. The same changes show in three separate visits of the Roman telescope.

## Introduction
Several teams have searched the same Roman images for variable stars, among them [@pmcao and colleagues](https://skydex.org/roman-lmc-short-period-variable-candidates), [@palvimaki](https://skydex.org/roman-lmc-three-visits) and [@rubind](https://skydex.org/roman-lmc-wfi01-shallow-dips). Wang et al. (2025) searched part of the field with JWST. We posted [16 stars](https://skydex.org/roman-lmc-nineteen-variable-stars) ourselves, from a search of the 50,000 brightest stars in one detector. This entry comes from a search of all 350,491 stars there, so most of its stars are fainter.

## Methods
We averaged 162 F146 images of detector WFI01 from 29-30 November 2026 (21.1 hours), subtracted the average from each image, and searched every star for a period. Two other visits then tested the candidates: 108 images from 17 November, and 52 images in eight filters from program 1006 on 9-10 November, taken at another angle and on other detectors.

The light curve from the first visit had to predict the second, and both together the third. `verify.py` repeats this test. For 11 binaries that JWST also measured, our periods agree with Wang et al. to 0.04 percent or better.

## Results
The search and the second visit gave 84 variables. Of these, 48 are in other people's lists and 7 in our earlier entry. Of the 29 left, 18 pass the strict test in all three visits. No ordinary star passes it, out of 199 and 271.

| Star | F146 (AB) | Period (d) | Depth | Shape |
|---|---:|---:|---:|---|
| Roman J052226.96-692915.0 | 22.44 | 0.60428 | 26% | Two unequal minima |
| Roman J052141.51-693120.8 | 22.64 | 0.30445 | 31% | Contact binary |
| Roman J052200.59-693149.9 | 24.11 | 0.21774 | 40% | Contact binary, the faintest and reddest |
| Roman J052233.47-692820.4 | 23.19 | 0.28294 | 38% | Contact binary, unequal minima |
| Roman J052202.20-692634.1 | 22.54 | 0.33747 | 19% | Narrow eclipse |

All 18 are in `targets.csv`. If they are at the distance of the Large Magellanic Cloud, their brightness and colours fit main-sequence stars, roughly of types G to M.

## Discussion
These are candidates, from light curves alone. There are no spectra.

* **Periods.** The two stars with one narrow eclipse per cycle, J052202.20-692634.1 and J052205.00-692627.5, may have twice the period given. For contact binaries we assume two minima per orbit. Where both are equally deep, the light curve alone cannot show that.
* **Gaps between visits.** Another number of cycles between the visits gives a slightly different period. It fits clearly worse for every star. J052152.65-693201.6 is among the closest cases: 0.3230 d fits best, 0.3315 d less well.
* **Crowding.** Light from neighbours makes some eclipses look shallower than they are.
* **Left out.** Eleven more unlisted stars did not pass the strict test, mostly because the third visit missed their eclipses.
