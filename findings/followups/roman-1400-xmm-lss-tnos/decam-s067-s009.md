---
parent: roman-1400-xmm-lss-tnos
id: decam-s067-s009
title: "DECam images back to 2013 show S067 and fix its orbit; S009 is not found"
kind: follow-up
author: James Guillochon (@guillochon)
date: 2026-12-29
summary: "Stacked public DECam images show S067 in 2024 and, where that orbit predicts, in 2015-18 and 2013-14. Its arc grows from 4.6 days to 13 years; semi-major axis 41.56 au, perihelion 36.9 au. S009 is not found, but this search was too shallow to rule it out."
images:
  figure: findings/followups/roman-1400-xmm-lss-tnos/assets/decam-s067-s009/s067.webp
  figure_caption: "DECam images stacked along the path of S067: 2024 (g, r, i) and 2013-18 (g, r, i, z). Second and fourth panels: the same path shifted by 20 arcsec. Each panel is 12 arcsec wide; north is up, east is left. The path is the final fit to all these images."
evidence:
  - label: S067, search of 2024 images
    value: "score 8.28; best of 40 searches on shifted sky 8.16"
  - label: S067, unused images of 2015-18
    value: "score 7.66 in 21 images; best of 1,000 searches on shifted sky 5.71"
  - label: S067, unused images of 2013-14
    value: "score 4.4 at the predicted place, 16 of 17 images positive; 7 of 1,756 shifted positions as high"
  - label: S067 orbit (barycentric)
    value: "a 41.565 ± 0.003 au, e 0.113, i 18.19°, perihelion 36.87 au, now at 41.24 au (formal errors)"
  - label: S009
    value: "not found: score 7.70, best control 7.60, and too weak in g; 0 of 200 planted objects of its expected brightness recovered"
reproduce:
  command: python3 findings/followups/roman-1400-xmm-lss-tnos/code/decam-s067-s009/verify.py
  files:
    - path: findings/followups/roman-1400-xmm-lss-tnos/code/decam-s067-s009/verify.py
      label: Recomputes S067's scores and orbit (Python 3, no packages, offline)
    - path: findings/followups/roman-1400-xmm-lss-tnos/code/decam-s067-s009/README.md
      label: What each table and script is
    - path: findings/followups/roman-1400-xmm-lss-tnos/code/decam-s067-s009/images.csv
      label: Images covering S067, with position and signal-to-noise there
    - path: findings/followups/roman-1400-xmm-lss-tnos/code/decam-s067-s009/orbit.csv
      label: State vector and orbital elements of S067
    - path: findings/followups/roman-1400-xmm-lss-tnos/code/decam-s067-s009/controls.csv
      label: Control searches and planted objects for S067 and S009
    - path: findings/followups/roman-1400-xmm-lss-tnos/code/decam-s067-s009/rule.md
      label: Decision rule, with later changes
  data_inputs: "Public DECam images (NOIRLab Astro Data Archive), including the Dark Energy Survey; Gaia DR3; Legacy Surveys DR10; JPL Horizons vectors; Roman positions from this finding and its follow-up longer-roman-arcs"
---

## Findings

S067 is in public DECam images as far back as 2013. S009 is not found. The method is the one used for [S140, S068 and S117](https://skydex.org/roman-1400-xmm-lss-tnos#followup-decam-s140-s068-s117): images too faint one by one are added along the paths the Roman positions allow.

![Stacked DECam images of S067.](findings/followups/roman-1400-xmm-lss-tnos/assets/decam-s067-s009/s067.webp)

### S067

- **Search.** The later Roman positions by @lbillings-pixel narrow the distance about fivefold. The best path in 2024 images barely beat the controls, 8.28 against 8.16. That alone proves little.
- **First test, 2015-18.** I froze that orbit and followed it back to 21 Dark Energy Survey images. The forecast was uncertain by about 20 arcsec, so I searched that strip, and did the same on 1,000 shifted skies. S067 scores 7.66; the best shifted sky gives 5.71. With S067 masked, the best score is 3.3.
- **Second test, 2013-14.** The refitted orbit predicts the place in 17 more images to about 0.3 arcsec. The score there is 4.4. The peak, 6.2, is 0.6 arcsec away, about twice the forecast error.
- **One orbit fits everything**, with χ² of 7 for 24 degrees of freedom on the Roman positions. Its r magnitude is about 24.5. With an assumed albedo of 4 to 15 per cent it is roughly 60 to 115 km across.
- **Known objects.** No object in the Minor Planet Center's distant-object orbits comes within 20 arcmin on the four dates checked. Its file of unlinked detections has none within 60 arcsec of the path. This is not a full check of all known objects.

### S009

S009 has only its first six Roman positions, so its allowed paths in 2024 spread over more than a degree. The best path scores 7.70 against 7.60 for the best control. It has too little signal in g by my rule, and fits the Roman positions badly. I count it as noise.

This says little about S009 itself. Only about half of its allowed paths have enough images. The search recovers 17 of 200 planted objects at r of 23.6, and none at 24.4, about its expected brightness. More Roman positions would help most.

### Changes to the rule

The rule was written before the search. I chose the 2015-18 and 2013-14 images after the 2024 result, but fixed each test before downloading them. I changed the catalogue used to mask fixed sources, because the first one was offline, before seeing any test result.

The tables give stacked signal, not positions in single images, so they cannot be sent to the Minor Planet Center as astrometry. Nothing was sent. Claude did the analysis and drafted this text.
