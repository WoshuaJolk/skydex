---
parent: short-cycles-in-three-red-stars
id: tess-breaks-the-daily-alias
title: TESS favours 61.47 minutes over the daily alias in J1322−2119
kind: follow-up
author: Xinghang Yu (@bestdo77)
date: '2026-12-30'
summary: Two TESS sectors independently put the strongest peak near the Gaia period of 61.47 minutes. The competing 64.22 minute ZTF r peak has little power in either
  sector.
evidence:
- label: Gaia DR4
  value: 6196344370137398656, 72 G visits
- label: TESS single pixel
  value: 3,461 points in sector 37 and 9,690 in sector 64
- label: Blind peaks
  value: 61.4703 and 61.4716 minutes
images:
  figure: findings/followups/short-cycles-in-three-red-stars/assets/tess-breaks-the-daily-alias/fold.webp
  figure_caption: Gaia visits and weighted TESS phase means at the same period and epoch. TESS bars assume independent points. Brightness increases upward.
reproduce:
  command: python3 findings/followups/short-cycles-in-three-red-stars/code/tess-breaks-the-daily-alias/verify.py
  files:
  - path: findings/followups/short-cycles-in-three-red-stars/code/tess-breaks-the-daily-alias/gaia.csv
    label: Gaia G time, flux and uncertainty
  - path: findings/followups/short-cycles-in-three-red-stars/code/tess-breaks-the-daily-alias/phase.csv
    label: Gaia relative flux against phase
  - path: findings/followups/short-cycles-in-three-red-stars/code/tess-breaks-the-daily-alias/fold.csv
    label: Folded TESS points for the figure
  - path: findings/followups/short-cycles-in-three-red-stars/code/tess-breaks-the-daily-alias/target.csv
    label: Position, frequencies and sector list
  - path: findings/followups/short-cycles-in-three-red-stars/code/tess-breaks-the-daily-alias/nearby.csv
    label: Gaia neighbour check within 30 arcsec
  - path: findings/followups/short-cycles-in-three-red-stars/code/tess-breaks-the-daily-alias/tess.csv
    label: Per-sector peaks and sinusoidal fit statistics
  - path: findings/followups/short-cycles-in-three-red-stars/code/tess-breaks-the-daily-alias/fetch_tess.py
    label: Repeat the full search from MAST cutouts
  - path: findings/followups/short-cycles-in-three-red-stars/code/tess-breaks-the-daily-alias/verify.py
    label: Check Gaia and the fixed-period comparisons offline
  - path: findings/followups/short-cycles-in-three-red-stars/code/tess-breaks-the-daily-alias/README.md
    label: Units, selection and archive instructions
  data_inputs: Gaia DR4 epoch photometry and NASA TESS full-frame images via MAST TESScut.
viewer_data:
  plot:
    made_from: {"file": "findings/followups/short-cycles-in-three-red-stars/code/tess-breaks-the-daily-alias/phase.csv", "x": "phase", "y": ["flux"], "err": "error"}
    mode: "scatter"
    x_label: "Phase"
    y_label: "Relative G flux (%)"
    series:
      - label: "Relative G flux (%)"
        style: points
        points:
          [[0.0018, -8.06, 1.27], [0.027, -8.64, 0.77], [0.0448, -12.07, 1.29], [0.0822, -16.47, 2.1], [0.0853, -10.73, 1.06], [0.0855, -14.31, 1.05], [0.1122, -16.13, 0.77], [0.1268, -10.38, 2.19],
           [0.1409, -18.44, 1.05], [0.1721, -19.39, 2.38], [0.1771, -16.99, 1.93], [0.189, -30.27, 1.89], [0.2004, -20.78, 1.18], [0.2254, -34.93, 3.84], [0.2335, -23.55, 1.13], [0.2392, -17.04, 0.85],
           [0.2526, -20.56, 1.4], [0.2539, -31.07, 1.65], [0.2659, -24.56, 1.48], [0.3288, -10.27, 2.14], [0.3297, -13.85, 1.57], [0.3396, -15.82, 2.48], [0.3486, -15.09, 1.7], [0.3521, -5.96, 1.02],
           [0.3526, -18.12, 3.39], [0.3654, -12.35, 1.25], [0.3924, -8.27, 2.4], [0.4488, -5.44, 1.73], [0.4667, -3.7, 1.16], [0.4668, -2.22, 1.3], [0.4802, -2.43, 1.93], [0.4917, 1.53, 1.43],
           [0.5015, 1.05, 1.7], [0.5065, 3.16, 4.38], [0.5321, 4.14, 1.79], [0.5481, 2.27, 1.65], [0.5698, 7.9, 1.46], [0.5851, 5.15, 4.88], [0.5864, 7.64, 2.04], [0.5922, 10.75, 1.39],
           [0.606, 11.74, 1.14], [0.6315, 8.55, 0.62], [0.6564, 6.11, 1.41], [0.6772, 16.09, 1.98], [0.6931, 20.62, 2.13], [0.7061, 8.6, 4.13], [0.7103, 11.55, 1.9], [0.7135, 15.21, 1.09],
           [0.7334, 13.31, 1.38], [0.7356, 11.42, 0.73], [0.7466, 14.63, 2.26], [0.7786, 13.19, 1.44], [0.7835, 8.58, 0.87], [0.8101, 11.91, 3.04], [0.8137, 10.57, 2.14], [0.8201, 13.1, 1.32],
           [0.8322, 10.23, 1.57], [0.8338, 10.08, 2.14], [0.8362, 10.37, 1.48], [0.8526, 10.58, 0.97], [0.8737, 8.02, 1.33], [0.8742, 7.68, 1.05], [0.892, 5.61, 2], [0.9062, 7.27, 2.5],
           [0.9229, 4.85, 2.87], [0.9268, 6.21, 2.06], [0.9586, 16.19, 1.79], [0.9677, -2.51, 1.73], [0.9732, -4.62, 1.42], [0.9755, -1.05, 1.08], [0.9796, -2.15, 1.08], [0.9871, -4.8, 0.68]]
---

The parent report left J1322−2119 as a comparison because Gaia and ZTF r gave different answers. Their two frequencies differ by 1.00276 cycles per day, at a strong peak in the ZTF sampling window. I used NASA TESS to choose between them. This updates the existing comparison without adding a new object to the original three.

## What breaks the tie

I searched each sector separately, without fixing the period to either candidate. Both put the tallest peak near 61.47 minutes. Power here is the fraction of variance explained by a sinusoid with a floating mean in the target pixel.

| Sector | Blind peak (min) | Power at 61.469 min | Power at 64.218 min |
|---|---:|---:|---:|
| 37 | 61.4703 | 0.20734 | 0.000024 |
| 64 | 61.4716 | 0.09582 | 0.000005 |

A wider aperture returns 61.4718 and 61.4666 minutes. Across the long gap between sectors, even the two strongest local solutions near 61.47 minutes can be hard to distinguish. The pooled pixel search slightly prefers 61.4726 minutes, while the pooled aperture prefers 61.4691. The data distinguish the two daily alternatives much better than they determine the last digits.

## What remains open

A brighter star lies 10.85 arcsec away. Its 72 Gaia G visits have power 0.045 at the target frequency, compared with 0.923 for the target. A second neighbour at 19.45 arcsec gives 0.003. TESS blends this field. Gaia classifies the target as ECL. The repeated brightness cycle could be half an orbital period. I make no orbital or first-discovery claim.

## Reproduction

The attached check uses the Gaia visits and sector sums. The optional archive script repeats the blind TESS searches from 5 × 5 pixel cutouts. I used ESA/Gaia/DPAC and NASA TESS data via MAST, with OpenAI Codex assisting analysis and writing.
