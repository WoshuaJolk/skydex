---
parent: gct-roman-xmm-lss-tnos
id: gcs0293-webb
title: "GCS0293 in Webb images of January 2026"
kind: follow-up
author: Gioele Cerati (@gioelecerati)
date: 2026-12-30
summary: "GCS0293 is in public Webb images taken 11 months before Roman saw it: 21 positions in three visits of one night. They give it an orbit: a 43.4 au, e 0.10, i 19.1°, an ordinary classical one."
images:
  figure: findings/followups/gct-roman-xmm-lss-tnos/assets/gcs0293-webb/figure.webp
  figure_caption: "Webb NIRCam, 25 January 2026, north up, east left, 1.2 arcsec wide. F140M, F162M and F182M exposures of each visit added along the predicted motion; bottom right, the 03:31 visit added without motion. Right: the 21 places and the orbit."
reproduce:
  command: null
  files:
    - path: findings/followups/gct-roman-xmm-lss-tnos/code/gcs0293-webb/GCS0293.psv
      label: "The 21 Webb and 16 Roman positions in ADES, with the place of each telescope (Roman errors are formal)"
    - path: findings/followups/gct-roman-xmm-lss-tnos/code/gcs0293-webb/webb_positions.csv
      label: "Webb positions, errors, brightness and offsets from the orbit"
  data_inputs: "JWST/NIRCam programme 7814, calibrated exposures of visits 013, 014, 016 to 019 and 022 to 024 (22 to 25 January 2026). Roman WFI programme 1400. Gaia DR3. JWST place from JPL Horizons."
evidence:
  - label: Data checked
    value: "126 calibrated exposures of 9 Webb visits, F140M, F162M and F182M"
  - label: Third visit, predicted from the other two and Roman
    value: "0.02 arcsec from the prediction, S/N 17, AB 26.9 against 27.0 in Roman F146"
  - label: False alarms
    value: "0 in 13 searches along wrong motions; 0 of 1,237 measures elsewhere in the third visit"
  - label: Chance of another object
    value: "about 2 in 10,000"
  - label: Orbit with all rows
    value: "a 43.38 ± 0.07 au, e 0.096 ± 0.007, q 39.2 ± 0.3 au, i 19.095° (barycentric)"
---

## Findings
Webb's programme 7814 photographed part of the Roman field in January 2026. I carried the orbits allowed by the 16 Roman positions of GCS0293 back to those dates. They cover a region of 129″ by 18″ (one sigma), and I searched it by adding eight visits along the motion, with thresholds fixed before the search.

One source passed, in two visits of 25 January, with the brightness that Roman saw. The orbit fitted to Roman and those two visits then predicted a third visit, taken two hours earlier. The object is there, 0.02″ from the prediction, with S/N 17.

- **Not a fixed source.** Nothing shows at zero motion, and the same sky is empty in exposures of other visits.
- **False alarms.** Thirteen searches along wrong motions gave no source that passes. In the third visit, none of 1,237 measures at other places or motions does.
- **Another object?** About 2 in 10,000, from the number of distant objects in this field and their motions.

**Webb positions, 25 January 2026.** Mid-exposure times, Gaia DR3 frame. The three visits belong to one night and span 5.1 hours. The errors are those used in the fit: they include 7 mas for the frame, common to all rows.

| UTC | Visit | Filter | RA (°) | Dec (°) | Error RA, Dec (mas) | AB |
|---|---|---|---:|---:|---|---|
| 03:30:49 | 1 | F140M | 34.2810516 | −5.2682912 | 9, 13 | 26.63 ± 0.14 |
| 03:38:41 | 1 | F140M | 34.2810654 | −5.2682385 | 9, 13 | 26.43 ± 0.12 |
| 03:46:34 | 1 | F140M | 34.2810814 | −5.2681889 | 10, 14 | 26.79 ± 0.15 |
| 03:58:54 | 1 | F162M | 34.2811050 | −5.2681086 | 9, 13 | 26.83 ± 0.15 |
| 04:06:47 | 1 | F162M | 34.2811247 | −5.2680425 | 9, 13 | 26.63 ± 0.13 |
| 04:14:39 | 1 | F162M | 34.2811369 | −5.2679951 | 9, 12 | 26.62 ± 0.12 |
| 04:34:53 | 1 | F182M | 34.2811731 | −5.2678682 | 11, 16 | 27.31 ± 0.18 |
| 05:27:56 | 2 | F140M | 34.2812838 | −5.2674996 | 11, 16 | 26.89 ± 0.19 |
| 05:35:49 | 2 | F140M | 34.2812954 | −5.2674477 | 11, 17 | 26.85 ± 0.19 |
| 05:43:41 | 2 | F140M | 34.2813130 | −5.2673913 | 12, 20 | 27.05 ± 0.23 |
| 06:03:44 | 2 | F162M | 34.2813516 | −5.2672618 | 10, 16 | 26.89 ± 0.17 |
| 06:11:36 | 2 | F162M | 34.2813694 | −5.2672062 | 10, 16 | 26.99 ± 0.18 |
| 06:23:57 | 2 | F182M | 34.2813950 | −5.2671237 | 9, 13 | 26.93 ± 0.14 |
| 06:31:50 | 2 | F182M | 34.2814062 | −5.2670745 | 13, 22 | 27.43 ± 0.24 |
| 06:39:42 | 2 | F182M | 34.2814246 | −5.2670125 | 10, 15 | 26.97 ± 0.17 |
| 07:25:59 | 3 | F140M | 34.2815187 | −5.2666934 | 11, 18 | 26.76 ± 0.18 |
| 07:33:51 | 3 | F140M | 34.2815339 | −5.2666418 | 9, 13 | 26.50 ± 0.14 |
| 07:41:44 | 3 | F140M | 34.2815520 | −5.2665828 | 11, 17 | 26.81 ± 0.19 |
| 08:09:39 | 3 | F162M | 34.2816077 | −5.2663999 | 10, 14 | 26.77 ± 0.15 |
| 08:30:03 | 3 | F182M | 34.2816470 | −5.2662617 | 9, 13 | 26.87 ± 0.13 |
| 08:37:55 | 3 | F182M | 34.2816661 | −5.2662045 | 10, 15 | 27.09 ± 0.16 |

**Roman positions.** They are in the ADES file with their formal errors, which are too small: the true scatter is typically 1.6 times larger over the 129 objects of the main page. For GCS0293 I multiplied them by 2.3.

**Orbit.** Barycentric. The Roman-only ranges assume a bound orbit like those of known distant objects, because 4.4 days do not fix one.

| | Roman, 4.4 days | Roman and Webb, 11 months |
|---|---|---|
| distance, December 2026 (au) | 39.3 (38.6 to 40.1) | 39.29 ± 0.01 |
| a (au) | 42.5 to 49.6 | 43.38 ± 0.07 |
| e | not measured | 0.096 ± 0.007 |
| q (au) | 31 to 39 | 39.2 ± 0.3 |
| i (°) | 19.2 to 19.8 | 19.095 ± 0.001 |

This is an ordinary classical orbit, with a fairly high inclination. χ² is 25.3 for 68 degrees of freedom, so the errors are on the generous side. A separate n-body fit to the same rows gives a 43.40 ± 0.11 and q 39.3 ± 0.3 au.

**Caveats.** The Webb data are one night, so the arc rests on two epochs, January and December 2026. The last Roman night weighs most: without it a is 43.7 ± 0.4 au. A new Roman visit will test the orbit.

**Credit.** Public images at MAST from the James Webb Space Telescope (programme 7814) and the Nancy Grace Roman Space Telescope (programme 1400). Wentao Li (@VictorLiwentao) had already found another Roman object, R1400-S107, in images of the same Webb programme ([follow-up in the Roman XMM-LSS entry](https://skydex.org/roman-1400-xmm-lss-tnos)); I tested my orbit code on those published positions. The measurements and checks were run with AI agents (Claude) under my direction.
