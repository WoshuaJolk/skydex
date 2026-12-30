---
parent: gaia-four-block-periods
id: eighty-minutes-in-the-south
title: A candidate 80.27 minute signal in Gaia and 32 TESS sectors near J0530−6412
kind: follow-up
author: Xinghang Yu (@bestdo77)
date: '2026-12-30'
summary: Gaia and the pooled TESS target pixel favour an 80.27 minute cycle. Its strength depends on the aperture, and the crowded field leaves the source assignment
  open.
evidence:
- label: Gaia DR4
  value: 4757020191245168000, 46 G visits
- label: TESS
  value: 278,501 target-pixel samples in 32 sectors
- label: Blind peaks
  value: 80.27075 min in Gaia and 80.27047 min in the pooled pixel
images:
  figure: findings/followups/gaia-four-block-periods/assets/eighty-minutes-in-the-south/fold.webp
  figure_caption: Gaia visits and weighted TESS phase means at the same period and epoch. TESS bars assume independent points. Brightness increases upward.
reproduce:
  command: python3 findings/followups/gaia-four-block-periods/code/eighty-minutes-in-the-south/verify.py
  files:
  - path: findings/followups/gaia-four-block-periods/code/eighty-minutes-in-the-south/gaia.csv
    label: Gaia G time, flux and uncertainty
  - path: findings/followups/gaia-four-block-periods/code/eighty-minutes-in-the-south/phase.csv
    label: Gaia relative flux against phase
  - path: findings/followups/gaia-four-block-periods/code/eighty-minutes-in-the-south/fold.csv
    label: Folded TESS points for the figure
  - path: findings/followups/gaia-four-block-periods/code/eighty-minutes-in-the-south/target.csv
    label: Position, frequencies and sector list
  - path: findings/followups/gaia-four-block-periods/code/eighty-minutes-in-the-south/nearby.csv
    label: Gaia neighbour check within 30 arcsec
  - path: findings/followups/gaia-four-block-periods/code/eighty-minutes-in-the-south/tess.csv
    label: Per-sector peaks and sinusoidal fit statistics
  - path: findings/followups/gaia-four-block-periods/code/eighty-minutes-in-the-south/fetch_tess.py
    label: Repeat the full search from MAST cutouts
  - path: findings/followups/gaia-four-block-periods/code/eighty-minutes-in-the-south/verify.py
    label: Check Gaia and the fixed-period comparisons offline
  - path: findings/followups/gaia-four-block-periods/code/eighty-minutes-in-the-south/README.md
    label: Units, selection and archive instructions
  data_inputs: Gaia DR4 epoch photometry and NASA TESS full-frame images via MAST TESScut.
viewer_data:
  plot:
    made_from: {"file": "findings/followups/gaia-four-block-periods/code/eighty-minutes-in-the-south/phase.csv", "x": "phase", "y": ["flux"], "err": "error"}
    mode: "scatter"
    x_label: "Phase"
    y_label: "Relative G flux (%)"
    series:
      - label: "Relative G flux (%)"
        style: points
        points:
          [[0.0289, -10.48, 6.91], [0.0517, -1.63, 4.23], [0.1161, -19.75, 3.87], [0.117, -4.27, 5.27], [0.1217, -12.43, 2.59], [0.1877, -10.42, 3.42], [0.2101, -8.2, 4.69], [0.2143, -10.94, 2.7],
           [0.2176, 5.06, 5.89], [0.244, -13.63, 2.62], [0.2503, -3.13, 4.69], [0.2655, -3.53, 7.09], [0.2769, -2.81, 3.81], [0.3138, -0.2, 3.28], [0.3565, 1.06, 4.1], [0.4637, 13.11, 3.75],
           [0.4649, 8.66, 4.89], [0.4672, 10.5, 5.15], [0.4776, 14.66, 1.98], [0.4806, 6.7, 5.73], [0.504, 14.35, 8.87], [0.5078, 9.18, 5.89], [0.525, 3.36, 2.74], [0.5443, 12.91, 1.68],
           [0.5553, 6.03, 2.64], [0.5574, 4.55, 3.75], [0.5597, 10.35, 3.15], [0.5605, 10.1, 3.12], [0.5932, 7.33, 2.64], [0.6025, 8.55, 2.85], [0.6052, 8.9, 2.09], [0.6377, 9.13, 9.43],
           [0.6455, 8.03, 21.23], [0.7113, 9.37, 5.56], [0.7852, -5.05, 1.91], [0.7923, -4.51, 2.46], [0.8226, -5.79, 2.44], [0.8355, 28.73, 80.83], [0.838, -13.32, 5.33], [0.8521, -9.54, 2.84],
           [0.8531, -6.88, 2.67], [0.8724, -5.65, 2.88], [0.8804, -6.49, 4.24], [0.89, 0.2, 4.44], [0.8965, -7.56, 2.58], [0.9453, -5.07, 4.54]]
---

I extended the parent search to a fainter southern field. Gaia DR4 4757020191245168000 lies at 82.599757°, −64.203687° and has mean G of 20.55. Gaia already classifies it as DSCT or SXPHE. Its classifier LS frequency is 5.900685 cycles per day. The new measurement here is a candidate 80.27 minute brightness cycle in this field. The parent count stays unchanged.

## Why a longer time series helped

A weighted search of 46 Gaia visits favours 80.27075 minutes. Neither half independently puts it first. Three of four searches that withheld one time block recovered this peak. With the last block withheld, the strongest training peak moved to 80.41279 minutes and the prediction improved on a constant by only 2%.

I checked all 32 returned TESS sectors numbered 27 or higher. Pooling the target pixel gives a blind peak at 80.27047 minutes. At the Gaia period the fitted maximum falls 0.011 cycle earlier than the Gaia prediction. This offset is descriptive. Uncertainty in the period accumulates between missions.

| TESS extraction | Pooled blind peak (min) | N × power at 80.271 min | N × power at 80.413 min |
|---|---:|---:|---:|
| Target pixel | 80.27047 | 54.17 | 1.32 |
| Radius 1.35 pixels | 287.99 | 21.48 | 5.66 |

The target-pixel signal at the Gaia frequency beats the alternative after dropping any one sector. None of 100,000 random rotations of the sector vectors produced as large a coherent sum at that fixed frequency. This tests the relative phases conditional on the chosen frequency and extraction. It does not measure the false-alarm rate of the whole search.

## Why the identification remains tentative

Each of three groups of sectors favours other frequencies in a blind search. A wider aperture also changes the tallest peak. The nearest Gaia neighbour at 6.72 arcsec has very little power at this frequency. Two sources about 16.5 arcsec away have large fitted amplitudes with low fractional powers. TESS blends many stars here. Resolved rapid photometry would test which one varies.

I checked the Gaia classifier and specialist frequencies available to this search, selected OGLE and VSX records and the local Skydex index. I found no matching earlier period for this source in those checks. The search is incomplete. I make no priority claim or secure physical classification.

## Reproduction

The attached check uses the Gaia visits and sector sums. The optional archive script repeats the blind TESS searches from 5 × 5 pixel cutouts. I used ESA/Gaia/DPAC and NASA TESS data via MAST, with OpenAI Codex assisting analysis and writing.
