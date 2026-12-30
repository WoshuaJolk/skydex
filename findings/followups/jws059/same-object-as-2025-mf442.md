---
parent: jws059
id: same-object-as-2025-mf442
title: "JWS059 matches 2025 MF442 across two seasons of Rubin observations"
kind: follow-up
author: "Erich Hixson (@gostorm21)"
date: "2026-12-29"
summary: "All 12 Rubin detections from 2025 match observations of 2025 MF442. Adding any one of the original authors’ three July 2026 detections to the MPC data predicts the other two within 0.39″. The combined observations span 388 days."
evidence:
  - label: Data checked
    value: "13 MPC observations, the 15 JWS059 positions, 57 alerts in the three relevant Rubin visits and nine image cutouts from Fink"
  - label: 2025 identification
    value: "12 of 12 times agree within 1 ms. Five Rubin source IDs match exactly. The largest separation is 0.190″."
  - label: 2026 prediction test
    value: "Six predictions missed by 0.13–0.39″ under equal weights per observation. Equal weights per 2025 night give a maximum of 0.60″."
  - label: Local comparison
    value: "Of 54 other alerts tested as the first 2026 point, the closest prediction to any alert in either other visit was 12.6″."
  - label: Combined orbit
    value: "16 distinct observations over 388 days. Barycentric semimajor axis 43.4 ± 0.6 au, eccentricity 0.233 ± 0.033, inclination 15.680 ± 0.003°. Formal errors."
reproduce:
  command: python3 findings/followups/jws059/code/same-object-as-2025-mf442/orbit.py && python3 findings/followups/jws059/code/same-object-as-2025-mf442/pixels.py
  files:
    - path: findings/followups/jws059/code/same-object-as-2025-mf442/README.md
      label: "Data sources, orbit model, tests and limitations"
    - path: findings/followups/jws059/code/same-object-as-2025-mf442/orbit.py
      label: "Exposure matches, orbital fits, omitted-night tests and local controls"
    - path: findings/followups/jws059/code/same-object-as-2025-mf442/pixels.py
      label: "Point-source fits to Rubin cutouts and figure generation"
    - path: findings/followups/jws059/code/same-object-as-2025-mf442/mpc.csv
      label: "2025 MF442 observations from the Minor Planet Center"
    - path: findings/followups/jws059/code/same-object-as-2025-mf442/parent.csv
      label: "Time, source and position fields from the original JWS059 table"
    - path: findings/followups/jws059/code/same-object-as-2025-mf442/alerts.csv
      label: "Fink alerts in three search regions, including six rows from a fourth visit"
    - path: findings/followups/jws059/code/same-object-as-2025-mf442/orbit_results.json
      label: "Exposure offsets, orbital elements, residuals and prediction tests"
    - path: findings/followups/jws059/code/same-object-as-2025-mf442/image_results.json
      label: "Photometry, template checks and sensitivity to a masked pixel"
  data_inputs: "MPC get-obs and get-orb for 2025 MF442, the original JWS059 table, Rubin alerts and cutouts via Fink, and JPL DE440s. The three input tables are frozen as of 29 December 2026."
images:
  figure: findings/followups/jws059/assets/same-object-as-2025-mf442/figure.webp
  figure_caption: "Each row on the left uses one July night to predict the other two. On the right, circles mark the source in Rubin images from the same three visits. The middle column shows the reference sky. Cutouts from NSF–DOE Vera C. Rubin Observatory via Fink."
---

## Findings

Joshua Wolk, Will DePue and Luke Farritor linked JWS059 across two Rubin observing seasons. **Their 388-day track belongs to 2025 MF442.** The original [Skydex entry](https://github.com/macrogrants/skydex/pull/1340) reported no known match on 13 December. Three days later, the Minor Planet Center (MPC) listed 2025 MF442 as K25Mi2F in [MPEC 2026-Y09](https://www.minorplanetcenter.net/mpec/K26/K26Y09.html).

**The same exposures.** All 12 observations from 2025 in the authors’ table match MPC times within a millisecond and positions within 0.19 arcseconds. Five have identical Rubin source IDs. The others use different catalog entries from the same exposures. The MPC lists one additional observation on 23 July 2025.

**Can the short orbit predict July 2026?** The published MPC orbit misses the three July positions by about 127″. With only 32 days of observations, the uncertainty a year later is several arcminutes. A much sharper test is to add just one July position to the 13 MPC measurements and predict the other two.

| July 2026 position used | Miss on July 9 | Miss on July 13 | Miss on July 14 |
|---|---:|---:|---:|
| July 9 | — | 0.13″ | 0.39″ |
| July 13 | 0.13″ | — | 0.27″ |
| July 14 | 0.38″ | 0.27″ | — |

Giving each 2025 night equal total weight increases the largest miss to 0.60″. Repeating the original test with each of the 54 other alerts within 5′ in those three visits gave no match closer than 12.6″ on another night. This tests nearby alternatives after the track was known. It cannot give a survey-wide false-alarm rate.

**What the images show.** A point source appears on all three nights in both the science and difference images. At the reported positions, the difference-image signal-to-noise ratios are 8.9, 7.2 and 10.8. All three stay above 6 after masking the brightest central pixel. The reference images show no comparable source.

**What changes.** Counting each exposure once gives 16 positions and a fit with 0.23″ RMS positional error. The orbit agrees with the original two-season solution. As of 29 December the [public orbit record](https://ssd-api.jpl.nasa.gov/sbdb.api?sstr=2025%20MF442) still ends on 23 July 2025. The longer arc is a proposed extension. All the evidence comes from Rubin, and the three 2026 points fall outside the original signed 2025 subset.

Erich Hixson used Claude and Codex for the catalog comparison, orbit fits and image checks.
