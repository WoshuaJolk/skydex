---
parent: harvard-plate-colours
id: tycho-scan-audit
title: "Bright star pairs extend the scan check to 172 Harvard plates"
kind: follow-up
author: "@citizenlee"
date: 2027-01-02
summary: "Of 329 open cases, 171 scans support Chen’s broad colour estimate. IR 7251 points the other way. The tests use the same glass and leave the actual filters unresolved. Eight inscriptions clearly conflict with archive IDs."
evidence:
  - label: Provisional and disputed
    value: "99 of 166 and 73 of 163 retained"
  - label: Combined scan response
    value: "66 blue-like and 106 favouring longer wavelengths"
  - label: Previously inconclusive Gaia comparison
    value: "81 retained, including IR 7251"
  - label: Control plates
    value: "91 of 122 comparison and 47 of 56 corrected pass the pair test"
  - label: Historical filter
    value: "Unresolved in every case"
reproduce:
  command: python3 findings/followups/harvard-plate-colours/code/tycho-scan-audit/extend.py
  data_inputs: "StarGlass default 16x mosaics and plate photos, PHaEDRA, Tycho-2 via HEASARC and Chen’s published tables, checked 2027-01-02. See README.md for the full pixel rerun."
  files:
    - path: findings/followups/harvard-plate-colours/code/tycho-scan-audit/audit.py
      label: Offline checks and per-plate decisions
    - path: findings/followups/harvard-plate-colours/code/tycho-scan-audit/response.py
      label: Aperture and matched-pair photometry
    - path: findings/followups/harvard-plate-colours/code/tycho-scan-audit/repeat.py
      label: Public scan retrieval and measurement verification
    - path: findings/followups/harvard-plate-colours/code/tycho-scan-audit/targets.csv
      label: All 329 cases and exclusion reasons
    - path: findings/followups/harvard-plate-colours/code/tycho-scan-audit/controls.csv
      label: Comparison outcomes
    - path: findings/followups/harvard-plate-colours/code/tycho-scan-audit/measurements.csv
      label: Spatial, aperture and shifted-position tests
    - path: findings/followups/harvard-plate-colours/code/tycho-scan-audit/inputs.csv
      label: Sample, dates and scan checksums
    - path: findings/followups/harvard-plate-colours/code/tycho-scan-audit/notebooks.csv
      label: PHaEDRA page index
    - path: findings/followups/harvard-plate-colours/code/tycho-scan-audit/glass.csv
      label: Glass inscriptions and source photographs
    - path: findings/followups/harvard-plate-colours/code/tycho-scan-audit/response-chart.csv
      label: Chart values by plate
    - path: findings/followups/harvard-plate-colours/code/tycho-scan-audit/README.md
      label: Methods, limitations and instructions
    - path: findings/followups/harvard-plate-colours/code/tycho-scan-audit/combined.csv
      label: Combined decisions for every plate and control
    - path: findings/followups/harvard-plate-colours/code/tycho-scan-audit/contrasts.csv
      label: Bright pair and alternative peak measurements
    - path: findings/followups/harvard-plate-colours/code/tycho-scan-audit/contrast.py
      label: Measure the additional star pairs on cached scans
    - path: findings/followups/harvard-plate-colours/code/tycho-scan-audit/extend.py
      label: Check both analyses and rebuild the combined ledger
    - path: findings/followups/harvard-plate-colours/code/tycho-scan-audit/contrast-chart.csv
      label: Shifted and real positions for 317 plates
viewer_data:
  plot:
    made_from: {"file": "findings/followups/harvard-plate-colours/code/tycho-scan-audit/contrast-chart.csv", "x": "shift_pct", "y": ["small_pct"], "by": "plot_group"}
    mode: "scatter"
    x_label: "Blue wins at offset (%)"
    y_label: "Blue wins at stars (%)"
    series:
      - label: "Initial"
        style: points
        points:
          [[52.08, 70.83], [53.69, 91.95], [64.29, 14.29], [42.5, 92.5], [48.99, 11.29], [51.32, 13.49], [46.62, 79.32], [49.39, 73.03],
           [48.63, 14.11], [54.14, 16.46], [49.14, 16.79], [46.78, 8.19], [44.12, 6.47], [52.53, 11.11], [56.98, 100], [45.9, 95],
           [51.3, 95.46], [49.37, 84.92], [50.11, 76.86], [51.12, 73.51], [51.17, 70.06], [49.27, 83.09], [55.21, 75.35], [46.05, 26.97],
           [49.1, 15.48], [49.58, 19.23], [49.37, 85.28], [50.47, 20.66], [46, 20.8], [57.5, 13.75], [48.2, 14.36], [49.71, 13.14],
           [48.53, 17.26], [48.57, 15.64], [50.53, 18.21], [50.23, 18.02], [54.36, 20.13], [48.61, 23.31], [53.84, 18.83], [47.5, 81.58],
           [46.54, 15.74], [51.68, 13.09], [48.74, 16.62], [49.67, 77.27], [44, 80], [50, 76], [49.38, 79.58], [53.75, 80],
           [51.15, 76.05], [49.81, 76.19], [51.48, 68.12], [47.12, 70.44], [58.06, 95.16], [46.63, 11.22], [49.02, 13.03], [51.26, 12.14],
           [49.44, 11.87], [49.53, 15.31], [45.48, 87.74], [52.34, 17.71], [48.15, 77.64], [47.14, 82.14], [51.1, 8.65], [48.88, 9.7],
           [49.71, 8.71], [46.1, 9.89], [50.85, 10.07], [49.05, 10.96], [52.5, 6.95], [56.63, 78.14], [44.37, 85.21], [43.01, 89.25],
           [48.81, 89.29], [57.14, 4.08], [47.75, 91.89], [46.11, 3.63], [47.33, 4.41], [44.15, 89.74], [48.65, 97.3], [53.93, 92.98],
           [48.02, 11.58], [47.66, 5.47], [47.7, 86.47], [50.75, 86.14], [50.08, 84.33], [52.65, 78.5], [50.58, 83.7], [52.26, 75.87],
           [50.12, 73.63], [45.23, 76.56], [51.4, 77.86], [49.03, 69.03], [48.17, 72.2], [47.74, 73.76], [52.38, 86.36], [50.96, 66.35],
           [47.84, 79.73]]
      - label: "Additional"
        style: points
        points:
          [[46.51, 21.91], [55.88, 16.91], [54.69, 21.09], [47.63, 17.29], [48.94, 36.54], [47.37, 26.38], [48.51, 37.79], [49, 21.5],
           [50.69, 40.96], [50.09, 11.04], [50.13, 26.57], [49.97, 39.21], [48.76, 38.6], [49.88, 24.38], [52.38, 79.36], [42.06, 80.95],
           [52.38, 80.95], [48.39, 77.42], [51.64, 85.25], [50.55, 41.6], [47.09, 25.86], [49.96, 19.9], [50.45, 21.13], [51.8, 14.71],
           [51.43, 37.59], [50.31, 68.23], [48.41, 78.9], [51.04, 26.36], [49.9, 65.19], [56.58, 30.4], [47.29, 25.3], [51.59, 26.98],
           [47.91, 20.34], [51.78, 17.66], [50.95, 15.76], [48.48, 15.31], [49.86, 25.44], [53.6, 27.82], [51.89, 24.06], [51.96, 29.46],
           [50.59, 20.83], [48.7, 80.78], [49.51, 73.05], [51.86, 26.36], [52.52, 71.22], [49.46, 28.18], [51.93, 58.94], [51.9, 38.25],
           [50.63, 32.34], [49.29, 12.28], [49.13, 14.68], [49.7, 15.19], [49.06, 70.86], [48.37, 12.55], [49.69, 24.35], [50.49, 32.66],
           [52.15, 27.23], [47.65, 27.62], [51.68, 28.38], [48.94, 16.08], [45.16, 25.64], [48.9, 22.39], [56.98, 29.07], [51, 10.24],
           [49.69, 10.57], [50.11, 23.3], [51.52, 12.88], [50.87, 30.06], [50.51, 13.05], [50.41, 11.17], [47.04, 69.26], [52.01, 27.33],
           [47.65, 29.69]]
      - label: "Open"
        style: points
        points:
          [[43.24, 21.62], [52.82, 48.04], [50.72, 40.72], [49.96, 49.71], [51.43, 35.79], [50.48, 39.97], [53.62, 50.99], [45.25, 41.69],
           [49.51, 60.78], [60.66, 75.41], [44.35, 74.19], [45.9, 75.41], [51.14, 49.89], [48.66, 45.77], [50.22, 46.29], [51.92, 45.39],
           [48.63, 40.62], [56.82, 25], [45.99, 55.47], [51.04, 48.96], [51.03, 50.46], [48.59, 51.19], [45.27, 36.49], [51.18, 49.93],
           [53.5, 58.5], [52.62, 44.91], [50.91, 70.91], [46.51, 52.57], [44.81, 45.36], [49.79, 35.21], [48.33, 47.83], [45.94, 51.82],
           [50, 50], [46.13, 43.84], [54.35, 31.52], [48.39, 58.06], [57.89, 66.32], [52.58, 31.96], [48.93, 35.9], [49.61, 32.54],
           [49.1, 33.44], [47.68, 46.06], [51.23, 48.03], [50.37, 43.56], [49.68, 39.79], [50.44, 42.48], [51.22, 40.08], [48.09, 41.71],
           [52.14, 46.52], [51.41, 47.78], [48.84, 74.42], [57.14, 41.56], [40, 35.56], [49.68, 52.75], [61.36, 45.45], [52.56, 32.05],
           [50.81, 56.45], [58.33, 29.44], [50.33, 44.37], [49.89, 47.82], [51.29, 51.43], [48.72, 51.28], [48.22, 48.87]]
      - label: "Held out"
        style: points
        points:
          [[50.34, 31.46], [50.95, 84.91], [53.11, 31.7], [50.79, 77.78], [46.75, 76.62], [47.97, 8.94], [52.56, 22.87], [55.29, 21.18],
           [39.09, 10.3], [49.82, 12.23], [59.09, 18.18], [44.39, 15.37], [51.67, 16.67], [47.62, 9.52], [61.49, 8.05], [48.06, 14.81],
           [40, 20], [53.33, 91.11], [53.77, 91.19], [55.63, 5.63], [43.47, 89.77], [57.14, 2.86], [49.63, 93.33], [51.62, 17.97],
           [47.71, 16.91], [50.81, 17.29], [47.33, 24.05], [55.71, 26.91], [51.59, 33.64], [53.89, 62.6], [43.86, 76.9], [45.65, 77.6],
           [52.3, 90.23], [51.13, 75.11], [56.06, 27.52], [50.11, 31.82], [49.52, 29.46], [47.27, 94.55], [49.01, 84.11], [50, 88.03],
           [50.19, 4.66], [49.85, 22.88], [52.2, 24.44], [48.74, 89.04], [52.59, 13.15], [51.44, 17.96], [46.23, 78.43], [50.97, 35.81],
           [52.08, 24.31], [53.79, 29.14], [50.23, 22.87], [55.56, 28.28], [50, 26.04], [49.78, 27.17], [54.41, 16.18], [49.56, 68.34],
           [53.71, 8.31], [50, 2.94], [49.45, 1.1], [46.79, 7.64], [48.09, 80.47], [45, 78.29], [45.34, 76.7], [50.43, 76.84],
           [45.35, 70.93], [50.23, 82.16], [51.65, 72.6], [52.67, 82.4], [49.54, 70.67], [48.09, 74.64], [51.67, 78.23], [52.17, 71.68],
           [48.46, 75], [50.28, 83.17], [51.35, 79.81], [50.8, 82.13], [50.68, 88.33], [57.37, 93.55], [48.03, 74.34], [51.31, 71.37],
           [50.83, 70.42], [44.97, 90.15], [47.38, 75.41], [49.1, 31.44]]
---

## What the scans show

Of 329 open cases, 171 scans support Elijah Chen’s proposed broad colour response and one points the other way. The remaining 157 stay open. None of these measurements identifies the physical filter.

## Two tests on the glass

I first ranked stars on Harvard’s binned scans against mixtures of [Tycho-2](https://heasarc.gsfc.nasa.gov/W3Browse/star-catalog/tycho2.html) blue and visual brightness. Spatial, aperture and identity checks retained 99. None of 325 shifted-position tests reached the original correlation threshold.

The additional test compares bright pairs where one star is brighter in blue and the other in visual light. The chart shows the percentage won by the bluer star at shifted positions and at the stars themselves. It includes 317 plates with at least 30 pairs.

## Results and limits

The pair test recovered 96 of the first 99 directions and added 73 after checking plate identity, date, exposure count and Gaia conflicts. All 138 passing comparison scans agreed with their reference groups. The tests share data and I chose the new thresholds after examining controls.

| Group | First test | Added | Still open |
|---|---:|---:|---:|
| Provisional | 53 | 46 | 67 |
| Disputed | 46 | 27 | 90 |

A separate peak measurement agreed for all 73 additions. On stars unused in the colour pairs it agreed for 68. The five weak reversals were KB 1148, KD 398, MF 32714, AC 19355 and AC 36974. Eleven additions lack a passing control in their series.

[IR 7251](https://starglass.cfa.harvard.edu/plate/ir7251) is the exception to Chen’s direction. Bluer stars won just 16% of 989 pairs, favouring longer wavelengths in line with the L2 jacket. On IR 7252 they won 18% of 902, but Gaia favours blue, so I kept it open. Both contrasts weaken for fainter pairs.

[MC 11037](https://starglass.cfa.harvard.edu/plate/mc11037) favours blue despite a YELLOW stamp in [Hannah S. Locke’s notebook](https://static.adsabs.harvard.edu/static/phaedra/phaedra1024/0001024.103.jpg). Of nine suspect jackets, the glass photos show eight clear ID conflicts and one tentative one. Check the observing logs and archive associations before relabelling plates.

Codex performed the analysis for @citizenlee. A separate Codex reviewer checked the matches, exposure exclusions and peak measurements.

## Corrections

- 2027-01-02 — Extended the original 99-plate result with bright pairs, replaced the chart and added the combined ledger. Original measurements and decisions remain attached.
