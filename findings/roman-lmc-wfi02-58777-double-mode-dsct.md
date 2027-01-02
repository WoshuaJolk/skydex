---
id: roman-lmc-wfi02-58777-double-mode-dsct
name: "Roman J052056.19-693138.1 (WFI02-58777): double-mode δ Scuti candidate toward the LMC"
short_description: "A faint star toward the Large Magellanic Cloud pulses with two rhythms at once"
claim: "Roman Program 1006 observed Roman J052056.19-693138.1 on 2026-11-09 and 10, eight days before the night on which scope-ml/roman tagged it as a possible multi-mode δ Scuti candidate. Those earlier data recover the 1.56 h pulsation by themselves and measure a second period near 1.22 h (P1/P0 = 0.781 ± 0.002); both periods appear again in Program 1018."
claim_type: precovery
kind: variable-star
uat:
  - Delta Scuti variable stars
  - Double-mode variable stars
  - Large Magellanic Cloud
  - Asteroseismology
moving: false

discoverer: "bingbangboom-lab (@bingbangboom-lab)"
github: [bingbangboom-lab]
discovered_date: "2027-01-01"

viewer: data-plot

images:
  cutout: "findings/assets/roman-lmc-wfi02-58777-double-mode-dsct/cutout.webp"
  cutout_label: "Roman WFI F146, 2026-11-17, median of 4 exposures"
  crosshair: true
  fov_arcsec: 4.4

coords:
  ra_deg: 80.23413605
  dec_deg: -69.52726387
  epoch_mjd: 61361.82

identifiers:
  - "Roman J052056.19-693138.1"
  - "WFI02-58777"

summary_rows:
  - label: "Main period P0"
    value: "1.5606 h"
    dim: "±0.0002 h for the best alias, white noise assumed"
  - label: "Second period P1"
    value: "1.220 or 1.212 h"
    dim: "two aliases, Δχ² = 1.5"
  - label: "Period ratio P1/P0"
    value: "0.782 or 0.777"
  - label: "F146 brightness"
    value: "21.57 AB mag"

viewer_data:
  plot:
    made_from: {"file": "findings/code/roman-lmc-wfi02-58777-double-mode-dsct/chart_data.csv", "x": "hours", "y": ["rel_flux_pct"], "line": ["model_pct"], "err": "err_pct"}
    mode: "scatter"
    x_label: "Hours since the first exposure on 2026-11-17"
    y_label: "Brightness change (%)"
    series:
      - label: "Measured (F146)"
        style: points
        points:
          [[0, -2.31, 1.98], [0.064, -1.08, 1.98], [0.096, 1.81, 1.98], [0.127, 3.51, 1.98], [0.159, 3.05, 1.98], [0.191, 3.53, 1.98], [0.223, 3.77, 1.98], [0.254, 4.17, 1.98],
           [0.287, 4.05, 1.98], [0.318, 4.48, 1.98], [0.35, -0.09, 1.98], [0.382, 5.37, 1.98], [0.414, 4.83, 1.98], [0.477, 1.55, 1.98], [0.509, 3.07, 1.98], [0.572, 1.46, 1.98],
           [0.604, 2.21, 1.98], [0.636, 1.06, 1.98], [0.667, 2.56, 1.98], [0.7, 0.37, 1.98], [0.731, -0.54, 1.98], [0.763, 0.56, 1.98], [0.795, -1.78, 1.98], [0.827, 0.26, 1.98],
           [0.859, -5.74, 1.98], [0.89, -1.16, 1.98], [0.923, 1.01, 1.98], [0.987, -4.38, 1.98], [1.018, -1.66, 1.98], [1.051, -2.51, 1.98], [1.083, -4.7, 1.98], [1.115, -6.13, 1.98],
           [1.146, -5.09, 1.98], [1.178, -4.05, 1.98], [1.209, -5.88, 1.98], [1.241, -6.85, 1.98], [1.273, -7.76, 1.98], [1.304, -7.92, 1.98], [1.336, -6.33, 1.98], [1.368, -5.75, 1.98],
           [1.4, -8.01, 1.98], [1.432, -7.1, 1.98], [1.464, -5.92, 1.98], [1.496, -6.38, 1.98], [1.528, -7.01, 1.98], [1.559, -6.29, 1.98], [1.591, -4.71, 1.98], [1.623, -2.87, 1.98],
           [1.656, -2.95, 1.98], [1.687, 0.2, 1.98], [1.719, 5.89, 1.98], [1.751, 6.9, 1.98], [1.782, 10.09, 1.98], [1.814, 11.35, 1.98], [1.846, 11.82, 1.98], [1.878, 13.48, 1.98],
           [1.941, 12.31, 1.98], [1.972, 9.54, 1.98], [2.005, 9.85, 1.98], [2.037, 9.72, 1.98], [2.07, 7.95, 1.98], [2.101, 7.13, 1.98], [2.133, 5.47, 1.98], [2.165, 4.31, 1.98],
           [2.198, 4.98, 1.98], [2.23, 2.68, 1.98], [2.262, 2.29, 1.98], [2.294, 4.25, 1.98], [2.358, -0.1, 1.98], [2.39, 1.02, 1.98], [2.422, -1.28, 1.98], [2.454, -3.15, 1.98],
           [2.485, 0.29, 1.98], [2.518, -2.23, 1.98], [2.55, -4.02, 1.98], [2.583, -3.05, 1.98], [2.615, -3.17, 1.98], [2.647, -4.64, 1.98], [2.679, -6.47, 1.98], [2.712, -5.32, 1.98],
           [2.743, -6.45, 1.98], [2.776, -5.14, 1.98], [2.808, -7.54, 1.98], [2.841, -6.88, 1.98], [2.873, -7.36, 1.98], [2.937, -8.23, 1.98], [2.97, -5.38, 1.98], [3.002, -5.48, 1.98],
           [3.034, -5.91, 1.98], [3.068, -1.97, 1.98], [3.1, -1.56, 1.98], [3.132, 4.27, 1.98], [3.164, 7.83, 1.98], [3.197, 16.94, 1.98], [3.228, 22.32, 1.98], [3.26, 21.94, 1.98],
           [3.292, 22.6, 1.98], [3.325, 21.82, 1.98], [3.356, 18.59, 1.98], [3.388, 17.96, 1.98], [3.419, 16.67, 1.98], [3.451, 13.54, 1.98], [3.483, 12.1, 1.98], [3.514, 11.27, 1.98],
           [3.546, 9.66, 1.98], [3.577, 6, 1.98], [3.61, 7.05, 1.98], [3.643, 3.39, 1.98], [3.675, 4.14, 1.98], [3.707, 2.15, 1.98], [3.739, 1.37, 1.98], [3.771, 0.08, 1.98],
           [3.804, -0.21, 1.98], [3.836, 1.31, 1.98], [3.868, -2.8, 1.98], [3.9, 2.05, 1.98], [3.933, -0.79, 1.98], [3.964, -1.38, 1.98], [3.996, -2.24, 1.98], [4.028, -5.23, 1.98],
           [4.061, -3.24, 1.98], [4.093, -5.2, 1.98], [4.125, -4.55, 1.98], [4.157, -4.41, 1.98], [4.189, -3.75, 1.98], [4.22, -5.02, 1.98], [4.252, -7.12, 1.98], [4.284, -8.17, 1.98],
           [4.316, -5.63, 1.98], [4.347, -7.88, 1.98], [4.38, -6.68, 1.98], [4.412, -7.3, 1.98], [4.445, -6.58, 1.98], [4.476, -6.5, 1.98], [4.508, -3.07, 1.98], [4.54, -6, 1.98],
           [4.573, -2.29, 1.98], [4.604, 0.96, 1.98], [4.637, 0.62, 1.98], [4.669, 1.44, 1.98], [4.701, 4.52, 1.98], [4.732, 6.15, 1.98], [4.763, 5.5, 1.98], [4.795, 6.51, 1.98],
           [4.826, 6.59, 1.98], [4.858, 5.72, 1.98], [4.892, 7.65, 1.98], [4.924, 7.85, 1.98], [4.955, 7.18, 1.98], [4.987, 5.97, 1.98], [5.018, 4.42, 1.98], [5.05, 4.04, 1.98],
           [5.081, -1.83, 1.98], [5.112, 4.33, 1.98], [5.144, 3.52, 1.98], [5.176, 0.49, 1.98], [5.21, 1.8, 1.98], [5.242, 2.71, 1.98], [5.274, 1.3, 1.98], [5.305, 1.19, 1.98],
           [5.337, 1.53, 1.98], [5.369, -0.82, 1.98], [5.402, -0.29, 1.98], [5.434, -0.46, 1.98], [5.466, -0.67, 1.98], [5.498, -1.6, 1.98], [5.53, -0.08, 1.98], [5.562, -1.44, 1.98],
           [5.595, -3.35, 1.98], [5.627, -4.73, 1.98], [5.693, -3.02, 1.98], [5.725, -2.95, 1.98], [5.757, -2.73, 1.98], [5.788, -3.15, 1.98], [5.821, -4.29, 1.98], [5.853, -5.93, 1.98],
           [5.916, -5.29, 1.98], [5.948, -6, 1.98], [5.98, -6.57, 1.98], [6.012, -7.25, 1.98], [6.044, -7.54, 1.98], [6.076, -5.99, 1.98], [6.11, -7.87, 1.98], [6.142, -5.26, 1.98],
           [6.176, -5.68, 1.98], [6.208, -2.47, 1.98], [6.24, -2.33, 1.98], [6.272, -3.04, 1.98], [6.304, -3.02, 1.98], [6.336, -1.13, 1.98], [6.369, 0.92, 1.98], [6.402, 2.09, 1.98],
           [6.435, 2.49, 1.98], [6.467, 2.37, 1.98], [6.499, 6.38, 1.98], [6.53, 7.52, 1.98], [6.562, 9.2, 1.98], [6.593, 5.74, 1.98], [6.625, 7.68, 1.98], [6.658, 8.34, 1.98],
           [6.69, 9.48, 1.98], [6.721, 8.18, 1.98], [6.754, 5.86, 1.98], [6.785, 5.3, 1.98], [6.82, 4.81, 1.98], [6.852, 4.84, 1.98]]
      - label: "Two-mode model"
        style: line
        points:
          [[0, -0.48], [0.064, 0.52], [0.096, 0.98], [0.159, 1.84], [0.223, 2.65], [0.254, 3.02], [0.287, 3.36], [0.318, 3.65],
           [0.35, 3.87], [0.382, 4.02], [0.414, 4.08], [0.477, 3.89], [0.509, 3.63], [0.572, 2.82], [0.604, 2.28], [0.636, 1.71],
           [0.7, 0.5], [0.731, -0.06], [0.763, -0.58], [0.795, -1.02], [0.827, -1.41], [0.859, -1.7], [0.89, -1.94], [0.923, -2.13],
           [0.987, -2.47], [1.018, -2.68], [1.051, -2.96], [1.083, -3.33], [1.115, -3.8], [1.146, -4.37], [1.178, -5.04], [1.209, -5.79],
           [1.273, -7.35], [1.304, -8.06], [1.336, -8.65], [1.368, -9.06], [1.4, -9.21], [1.432, -9.05], [1.464, -8.55], [1.496, -7.67],
           [1.528, -6.45], [1.559, -4.89], [1.591, -3.03], [1.623, -0.95], [1.656, 1.42], [1.687, 3.73], [1.719, 5.99], [1.751, 8.12],
           [1.782, 10.02], [1.814, 11.6], [1.846, 12.83], [1.878, 13.59], [1.941, 13.78], [1.972, 13.25], [2.005, 12.32], [2.037, 11.09],
           [2.07, 9.64], [2.133, 6.57], [2.165, 5.05], [2.198, 3.66], [2.23, 2.48], [2.262, 1.55], [2.294, 0.84], [2.358, 0.07],
           [2.39, -0.07], [2.454, -0.21], [2.485, -0.33], [2.518, -0.58], [2.55, -1], [2.583, -1.61], [2.615, -2.42], [2.647, -3.38],
           [2.679, -4.5], [2.743, -6.81], [2.776, -7.85], [2.808, -8.68], [2.841, -9.2], [2.873, -9.32], [2.937, -8.19], [2.97, -6.88],
           [3.002, -5.11], [3.034, -2.91], [3.068, -0.32], [3.1, 2.42], [3.132, 5.17], [3.164, 7.96], [3.197, 10.57], [3.228, 12.81],
           [3.26, 14.67], [3.292, 16.09], [3.325, 16.97], [3.356, 17.27], [3.388, 17.04], [3.419, 16.31], [3.451, 15.15], [3.483, 13.64],
           [3.514, 11.88], [3.546, 9.98], [3.577, 8.03], [3.61, 6.1], [3.643, 4.27], [3.675, 2.75], [3.707, 1.46], [3.739, 0.49],
           [3.771, -0.23], [3.804, -0.69], [3.836, -0.94], [3.868, -1.03], [3.933, -1.06], [3.964, -1.11], [3.996, -1.26], [4.028, -1.54],
           [4.061, -1.98], [4.093, -2.56], [4.125, -3.27], [4.189, -4.82], [4.22, -5.58], [4.252, -6.23], [4.284, -6.74], [4.316, -7.01],
           [4.347, -7.02], [4.38, -6.74], [4.412, -6.15], [4.445, -5.26], [4.476, -4.13], [4.508, -2.8], [4.54, -1.28], [4.604, 1.88],
           [4.637, 3.41], [4.669, 4.8], [4.701, 5.96], [4.732, 6.85], [4.763, 7.51], [4.795, 7.89], [4.826, 7.99], [4.858, 7.83],
           [4.892, 7.4], [4.924, 6.82], [4.955, 6.09], [4.987, 5.28], [5.05, 3.59], [5.081, 2.81], [5.112, 2.07], [5.144, 1.42],
           [5.176, 0.86], [5.21, 0.38], [5.242, 0], [5.274, -0.3], [5.305, -0.54], [5.402, -1.18], [5.466, -1.66], [5.53, -2.25],
           [5.627, -3.27], [5.693, -3.93], [5.725, -4.23], [5.788, -4.73], [5.853, -5.16], [5.916, -5.52], [5.948, -5.68], [5.98, -5.81],
           [6.012, -5.92], [6.044, -5.98], [6.076, -5.98], [6.11, -5.88], [6.142, -5.69], [6.176, -5.33], [6.208, -4.85], [6.24, -4.22],
           [6.272, -3.43], [6.304, -2.47], [6.336, -1.36], [6.369, -0.15], [6.467, 3.78], [6.499, 4.94], [6.53, 5.98], [6.562, 6.83],
           [6.593, 7.47], [6.625, 7.86], [6.658, 8], [6.69, 7.86], [6.721, 7.47], [6.754, 6.85], [6.785, 6.08], [6.82, 5.1],
           [6.852, 4.1]]
reproduce:
  command: "python3 -I findings/code/roman-lmc-wfi02-58777-double-mode-dsct/analyze.py"
  files:
    - path: findings/code/roman-lmc-wfi02-58777-double-mode-dsct/chart_data.csv
      label: The numbers in the chart
    - path: findings/code/roman-lmc-wfi02-58777-double-mode-dsct/analyze.py
      label: "Repeats the fits and controls from the attached tables and checks them against measurements.json"
    - path: findings/code/roman-lmc-wfi02-58777-double-mode-dsct/lightcurves_p1006_p1008_p1018.csv
      label: "Archive-extracted light curves (BJD_TDB) with source file, fit flag and rejection reason"
    - path: findings/code/roman-lmc-wfi02-58777-double-mode-dsct/multiband_sed_p1006.csv
      label: "Median brightness in seven filters"
    - path: findings/code/roman-lmc-wfi02-58777-double-mode-dsct/comparison_stars_p1018.csv
      label: "Ten comparison stars and the nearby RR Lyrae star"
    - path: findings/code/roman-lmc-wfi02-58777-double-mode-dsct/l2_pixels.csv
      label: "Level-2 pixels around the target in four exposures"
    - path: findings/code/roman-lmc-wfi02-58777-double-mode-dsct/l2_frames.csv
      label: "Target position and orientation in those exposures"
    - path: findings/code/roman-lmc-wfi02-58777-double-mode-dsct/measurements.json
      label: "All results, including the alias list and null tests"
    - path: findings/code/roman-lmc-wfi02-58777-double-mode-dsct/archive_provenance.json
      label: "Archive files, selection rules, comparison stars and timing"
    - path: findings/code/roman-lmc-wfi02-58777-double-mode-dsct/make_cutout.py
      label: "Draws the cutout from the four attached exposures"
  repo: null
  data_inputs: "The attached tables were extracted from the public Roman WFI commissioning archive at MAST/STScI: Level-4 single-exposure source catalogues and calibrated Level-2 images of Programs 1006, 1008 and 1018. The scripts start from these tables, not from the archive; archive_provenance.json lists the exact files and selection rules. Times: BJD_TDB with the barycentric correction for the center of the Earth (Roman at L2 differs by at most about 5 s, 6e-5 d). Program 1006 times are time_first + 33.2 s, half of the 66.4 s exposure; F146 exposures in that program last 60.1 s (half is 30.04 s), so those times are about 3.2 s late."

credit:
  observed_by: "NASA/STScI Nancy Grace Roman Space Telescope commissioning team (Programs 1006, 1008 and 1018)"
  measured_by: "bingbangboom-lab (@bingbangboom-lab)"
  found_by: "Prior single-epoch candidate tag: scope-ml/roman (2026-12-11); precovery & two-mode analysis: bingbangboom-lab (@bingbangboom-lab)"

data:
  survey: "Nancy Grace Roman Space Telescope WFI"
  release: "MAST/STScI public commissioning archive (Programs 1006, 1008 and 1018)"
  usage_rules: "Public, non-embargoed NASA/STScI archive data."

known_check:
  date: "2027-01-01"
  sources:
    - "OGLE-IV LMC variables (125,570 stars, 15,256 of them δ Scuti)"
    - "VSX (12,202 entries in the field) and Gaia DR4"
    - "SIMBAD (Cape Town mirror, 5 arcsec)"
    - "scope-ml/roman (GitHub, 2026-12-11)"
    - "vishnu597/roman-wfi-lmc-timeseries-variables (Hugging Face)"
    - "nichher/roman-lmc-eclipses (Zenodo 10.5281/zenodo.25522370)"
    - "Cao et al. 2026 RLMCV, arXiv, OpenAlex and Skydex (4,290+ findings)"
  result: "Prior candidate identification: the unpublished scope-ml/roman table by Michael Coughlin (eyelabels/m_eye_labels.csv, 2026-12-11) lists this star as Roman-J052056.19-693138.1, 'Delta Scu 0.5', medium confidence, 1.569 h, pulse height 0.05 to 0.22 mag, 'possibly multi-mode; delta Scuti candidate; Nov 17 only'. It gives no second period and no earlier epoch. No match in a published variable-star catalogue: Gaia DR4 has no source within 1.33 arcsec, and the nearest OGLE entry is the unrelated star OGLE-LMC-RRLYR-12244, 1.53 arcsec away. The two other public Roman variable lists have nothing within 32 arcsec. On 2027-01-01 the main SIMBAD TAP service returned HTTP 404 and the Harvard mirror timed out, which we do not count as a non-match; the Cape Town mirror answered and lists only the RR Lyrae star within 5 arcsec."

reported_to: "not yet"
---

## Plain-language summary
A faint star toward the Large Magellanic Cloud, a small galaxy next to our own, swells and shrinks with two rhythms at once. The rhythms drift in and out of step, so some of its pulses are about four times taller than others, and we found both rhythms in Roman images taken eight days before the night on which it was first noticed.

## Introduction
The ratio of two pulsation periods constrains the structure of a δ Scuti star. Michael Coughlin's public `scope-ml/roman` table first tagged this star on 2026-12-11 as a δ Scuti candidate (1.569 h, "possibly multi-mode") from one night, 2026-11-17. We add earlier detections from Program 1006 (2026-11-09 and 10), a measured second period and the color behavior.

## Methods
We fitted 206 F146 points from Program 1018 (6.9 h) and 207 points in seven filters from Program 1006, first separately and then together, with errors scaled to the observed scatter. Of 252 Program 1006 detections we kept those with at least 10 comparison stars whose scatter was below 25%; the other 45, mostly in F062, are attached and flagged. Controls were 10 nearby stars of similar brightness, 200 random frequency pairs (an exploratory check with the main modes held fixed), a restricted two-harmonic test at twice the period (not a physical eclipsing-binary model) and Level-2 pixel differences.

## Results
Each program finds both modes by itself. The joint fit also prefers the combination frequencies f0+f1 and f1−f0 (Δχ² = 274; the best of 200 random pairs gives 141), which supports a common pulsating source rather than a blend. Extra harmonics at twice the period improve the single-mode fit by only Δχ² = 18, against 654 for two modes.

| Data | P0 (h) | P1 (h) | P1/P0 |
|---|---|---|---|
| Program 1006 | 1.5619 ± 0.0025 | 1.2194 ± 0.0030 | 0.7807 ± 0.0021 |
| Program 1006, no quality cut (246 points) | 1.5603 ± 0.0027 | 1.2150 ± 0.0029 | 0.7787 ± 0.0022 |
| Program 1018 | 1.5596 ± 0.0048 | 1.2057 ± 0.0057 | 0.7731 ± 0.0031 |
| Joint, best alias | 1.5606 | 1.2201 | 0.7818 |
| Joint, second alias (Δχ² = 1.5) | 1.5606 | 1.2122 | 0.7767 |

The main mode's half-amplitude is 24 ± 4% in F062, 8.1 ± 1.8% in F087 and 7.5 ± 0.3% in F146, as expected for temperature changes. Assuming the LMC distance (49.59 kpc), the seven-filter brightness gives 6.6–7.1 kK and 1.9–2.0 solar radii for A_V = 0.35–0.55, consistent with the instability strip.

In one peak and trough pair with no flagged core pixels, the varying light lies 12.0 ± 7.9 mas (0.11 pixel) from the star. Averaging two pairs gives 2.4 ± 5.4 mas (0.02 pixel), but three core pixels there carry DQ = 4 (`JUMP_DET`), which we counted and did not mask; masking them gives 16.8 ± 6.5 mas (0.15 pixel). The RR Lyrae star 1.5″ away is uncorrelated (r = 0.004).

## Discussion
The gap between programs leaves two values of P1 that fit almost equally well, and the preferred one changes if the quality cut is dropped (Δχ² = 7.6 the other way). P0 is the same in every case, and its next alias is at Δχ² = 26. Quoted errors assume white noise and a chosen alias: the Program 1018 residuals are correlated from point to point (lag-1 coefficient 0.513), which rescaling does not remove and which could widen them by about 1.8 times. The pixel errors are approximate formal scatters on resampled pixels that ignore resampling covariance and registration errors, not full astrometric uncertainties.

Program 1008 does not match the prediction. Its 9 points with a steady zero point give −0.05 ± 0.16 (best alias) or −0.05 ± 0.29 (second alias) of the predicted amplitude, and all 12 give 1.50 ± 0.33. We left it out because it has only four points per filter and its zero point shifts by up to 1.356 times within one filter. A delay between optical and infrared pulses is not significant (Δχ² = 1.8), and the model underestimates the tallest peak. LMC membership is assumed, not measured. A future run of several hours, timed so that the two P1 values predict clearly different phases, could separate them.
