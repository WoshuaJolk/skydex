---
parent: dso0004-distant-comet-candidate
id: decam-january-2022
title: DSO0004 in two more DECam images
kind: follow-up
author: Naelis (@NaelisSegal)
date: '2026-12-28'
summary: Two pictures from 23 January 2022 show a faint source within 1.4 arcseconds of the position predicted from other nights.
evidence:
- label: Night
  value: 23 January 2022 UTC
- label: Filters
  value: r and i, 50 seconds each
- label: Estimated position error
  value: 1.5 arcseconds per exposure
images:
  figure: findings/followups/dso0004-distant-comet-candidate/assets/decam-january-2022/figure.webp
  figure_caption: The two January exposures after subtraction of another night, followed by their sum. The circle marks the predicted position.
reproduce:
  command: python3 findings/followups/dso0004-distant-comet-candidate/code/decam-january-2022/check.py
  files:
  - path: findings/followups/dso0004-distant-comet-candidate/code/decam-january-2022/check.py
    label: Check the derived measurements
  - path: findings/followups/dso0004-distant-comet-candidate/code/decam-january-2022/measurements.csv
    label: Measurements used in this note
  data_inputs: DECam c4d_220123_070339 and c4d_220123_070740. Times are exposure midpoints. Coordinates in degrees.
---

## Findings

Frank Liao’s [DSO0004 entry](https://skydex.org/dso0004-distant-comet-candidate) follows the candidate comet from 2017 to 2024. We found two more pictures from near the middle of that stretch, just under four months after its estimated closest approach to the Sun.

The useful part of this check is that we could predict where to look in January 2022 without using either January picture. We fitted an orbit to the positions of the head in DECam images from 2019, 2020 and March 2024. A faint source appears in both 50-second exposures, taken about four minutes apart through different filters.

| DECam exposure | RA (degrees) | Dec (degrees) |
|---|---:|---:|
| c4d_220123_070339 | 151.883255 | −10.922788 |
| c4d_220123_070740 | 151.883379 | −10.922159 |

We estimate an uncertainty of 1.5 arcseconds per position. None of 4,000 comparison locations gave as strong a match. The two pictures are close together in time, so they mainly test the predicted position. They tell us little about the orbit on their own.

Liao already reported the 2017 and 2024 recoveries and flagged possible overlap with a nonpublic MPC submission. We couldn’t check that report, and the JPL search for other objects at the January position didn’t finish. We’re sharing the measurements so others can check the identification.

## Credits

Claude measured the public DECam images under Naelis’s direction.
