---
parent: five-eclipse-period-checks
id: one-box-or-two-j0209
title: Six deep Gaia visits favour a longer eclipse spacing in J0209−4515
kind: follow-up
author: Xinghang Yu (@bestdo77)
date: '2026-12-30'
summary: A box search favours 833.4 minutes in this extra Gaia eclipse candidate. Omitting the earliest quarter brings back the 416.7-minute alternative.
evidence:
- label: Series
  value: 95 Gaia G visits
- label: Longer spacing
  value: 3 of 4 training subsets
images:
  figure: findings/followups/five-eclipse-period-checks/assets/one-box-or-two-j0209/fold.webp
  figure_caption: The same 95 measurements folded at two box solutions. Orange marks the primary box, blue the interval half a cycle away. Larger
    magnitudes are fainter.
reproduce:
  command: python3 findings/followups/five-eclipse-period-checks/code/one-box-or-two-j0209/verify.py
  files:
  - path: findings/followups/five-eclipse-period-checks/code/one-box-or-two-j0209/verify.py
    label: Repeat both local fits and optionally the blind scans
  - path: findings/followups/five-eclipse-period-checks/code/one-box-or-two-j0209/visits.csv
    label: Time since first visit in days, centered G and uncertainty in magnitudes
  data_inputs: ESA Gaia DR4 epoch G photometry.
---

## A separate test of the half-period ambiguity

I applied the question in the parent entry to one additional field, Gaia DR4 4943983618029870208 (J0209−4515). It appears as C038 in my earlier working list. Gaia already labels the star ECL and its frequency features favour about 416.69 minutes. I report a comparison of spacings. The orbital period remains open.

A single sinusoid favours the shorter cycle. I therefore fitted a box to the 95 G visits over 1,961 days. Six of the visits are at least 0.43 mag fainter than the median. All six fall in the same box at 833.39362 minutes. Their weighted mean is 0.544 mag below median brightness. Only two visits sample the matching interval half a cycle away, averaging 0.075 mag below median brightness. This sparse coverage cannot establish a secondary eclipse.

## How sensitive is the answer to the visits?

I ran Astropy BoxLeastSquares on negative median-subtracted magnitudes with inverse variance weights. I used 240,001 frequencies from 1 to 4 cycles per day, trial durations from 15 to 90 minutes in 5-minute steps and an oversampling factor of 10. The best box has a depth of 0.543 mag and a likelihood score of 241.35. The best score within one inverse baseline of twice the earlier trial frequency (833.405678 minutes for the long cycle) is 160.57 at 416.69832 minutes. Neither score is a calibrated significance. Nearby periods and different box widths can select exactly the same six points.

| Excluded visits in time order (starting at 0) | Strongest spacing in the rest (min) |
| --- | ---: |
| 0 to 23 | 416.691 |
| 24 to 47 | 833.394 |
| 48 to 71 | 833.406 |
| 72 to 94 | 833.394 |

These overlapping subsets measure sensitivity to sampling. Independent timings at successive predicted dips would test whether every other dip is absent or much shallower. Other aliases, blending and instrumental effects remain possible. My local Skydex checks were incomplete and I make no discovery priority claim.

The default script repeats both local fits. Add --blind for the entire grid and all four omissions. The file contains derived ESA Gaia / DPAC G photometry with flux signal-to-noise above three. I used Python, NumPy, Astropy and OpenAI Codex for analysis and preparation.
