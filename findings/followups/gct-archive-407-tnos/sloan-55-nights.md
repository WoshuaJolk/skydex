---
id: sloan-55-nights
parent: gct-archive-407-tnos
title: Sloan images trace trans-Neptunian objects GCT0290 and GCT0275 back to 2005
kind: follow-up
author: Wentao Li (@VictorLiwentao)
date: '2026-12-29'
summary: Light follows both predicted paths in 148 Sloan exposures on 55 nights. If accepted, the observations would extend each observation arc to about 13 years. A stricter Pan-STARRS1 check also supports GCT0290.
evidence:
- label: GCT0290
  value: All 41 additional Sloan nights show a positive excess after comparing the same sky on other dates.
- label: GCT0275
  value: All 33 additional Sloan nights show a positive excess. Nineteen dates also covered GCT0290.
- label: Independent telescope
  value: With same-sky references, the Pan-STARRS1 signal exceeds every shifted comparison for GCT0290. The result for GCT0275 is inconclusive.
images:
  cutout: findings/followups/gct-archive-407-tnos/assets/sloan-55-nights/blink.webp
  cutout_label: Sloan r and i images stacked along the predicted motion alternate with the same coordinates on other dates. GCT0290 above, GCT0275 below. Each panel spans 32 by 16 arcseconds with north up and east left. The display omits two GCT0290 dates with bright reference sources.
  crosshair: false
  fov_arcsec: 32.0
  figure: findings/followups/gct-archive-407-tnos/assets/sloan-55-nights/nights.webp
  figure_caption: Each point combines two exposures after comparison with the same sky on other dates. The shaded interval contains the central 95% of shifted responses. The plot includes all 55 dates.
reproduce:
  command: python3 -B findings/followups/gct-archive-407-tnos/code/sloan-55-nights/replay.py
  data_inputs: Sloan and Pan-STARRS1 measurements, shifted controls, ITF links, S5 orbit inputs, a Sloan image manifest and the pinned reconstruction code. The offline replay uses NumPy and pandas.
  files:
  - path: findings/followups/gct-archive-407-tnos/code/sloan-55-nights/README.md
    label: Data sources, methods and reconstruction instructions
  - path: findings/followups/gct-archive-407-tnos/code/sloan-55-nights/replay.py
    label: Verify the results offline
  - path: findings/followups/gct-archive-407-tnos/code/sloan-55-nights/diff-results.csv
    label: diff-results.csv
  - path: findings/followups/gct-archive-407-tnos/code/sloan-55-nights/diff0.csv
    label: diff0.csv
  - path: findings/followups/gct-archive-407-tnos/code/sloan-55-nights/diff1.csv
    label: diff1.csv
  - path: findings/followups/gct-archive-407-tnos/code/sloan-55-nights/diff2.csv
    label: diff2.csv
  - path: findings/followups/gct-archive-407-tnos/code/sloan-55-nights/diff3.csv
    label: diff3.csv
  - path: findings/followups/gct-archive-407-tnos/code/sloan-55-nights/diff4.csv
    label: diff4.csv
  - path: findings/followups/gct-archive-407-tnos/code/sloan-55-nights/direct-results.csv
    label: direct-results.csv
  - path: findings/followups/gct-archive-407-tnos/code/sloan-55-nights/direct0.csv
    label: direct0.csv
  - path: findings/followups/gct-archive-407-tnos/code/sloan-55-nights/direct1.csv
    label: direct1.csv
  - path: findings/followups/gct-archive-407-tnos/code/sloan-55-nights/direct2.csv
    label: direct2.csv
  - path: findings/followups/gct-archive-407-tnos/code/sloan-55-nights/direct3.csv
    label: direct3.csv
  - path: findings/followups/gct-archive-407-tnos/code/sloan-55-nights/direct4.csv
    label: direct4.csv
  - path: findings/followups/gct-archive-407-tnos/code/sloan-55-nights/fits.csv
    label: fits.csv
  - path: findings/followups/gct-archive-407-tnos/code/sloan-55-nights/independent.csv
    label: Predictions after fitting a single Sloan season
  - path: findings/followups/gct-archive-407-tnos/code/sloan-55-nights/night-bands.csv
    label: Nightly responses and empirical control ranges
  - path: findings/followups/gct-archive-407-tnos/code/sloan-55-nights/paired.csv
    label: Sloan positions and two-filter measurements
  - path: findings/followups/gct-archive-407-tnos/code/sloan-55-nights/ps/final.csv
    label: ps/final.csv
  - path: findings/followups/gct-archive-407-tnos/code/sloan-55-nights/ps/joint.csv
    label: ps/joint.csv
  - path: findings/followups/gct-archive-407-tnos/code/sloan-55-nights/ps/prior.csv
    label: ps/prior.csv
  - path: findings/followups/gct-archive-407-tnos/code/sloan-55-nights/ps/reference-grid.csv
    label: ps/reference-grid.csv
  - path: findings/followups/gct-archive-407-tnos/code/sloan-55-nights/ps/result.csv
    label: Pan-STARRS measurements at both predicted paths
  - path: findings/followups/gct-archive-407-tnos/code/sloan-55-nights/ps/summary.csv
    label: ps/summary.csv
  - path: findings/followups/gct-archive-407-tnos/code/sloan-55-nights/ref-score.csv
    label: ref-score.csv
  - path: findings/followups/gct-archive-407-tnos/code/sloan-55-nights/residuals.csv
    label: residuals.csv
  - path: findings/followups/gct-archive-407-tnos/code/sloan-55-nights/sdss-files.csv
    label: Original Sloan URLs and checksums
  - path: findings/followups/gct-archive-407-tnos/code/sloan-55-nights/signed.csv
    label: signed.csv
  - path: findings/followups/gct-archive-407-tnos/code/sloan-55-nights/splits.csv
    label: splits.csv
  - path: findings/followups/gct-archive-407-tnos/code/sloan-55-nights/subset.csv
    label: subset.csv
  - path: findings/followups/gct-archive-407-tnos/code/sloan-55-nights/training.csv
    label: training.csv
  repo: https://github.com/VictorLiwentao/skydex/tree/19e7295f4bae79dbba008aa69d83357feee51514/findings/followups/gct-archive-407-tnos/code/sloan-55-nights/
---

## Two trans-Neptunian objects in 2005

Gioele Cerati reported **GCT0290**, a scattered-disk candidate, and **GCT0275**, a possible member of Neptune’s 7:4 resonance, in the [GCT survey](https://arxiv.org/abs/2611.14330). His published observations begin in June 2015 and October 2014 respectively. We found light following both predicted paths in Sloan Digital Sky Survey images from 2005, 2006 and 2007.

We started with six and seven later DECam positions from [Federico M. Giorgi’s catalog](https://doi.org/10.5281/zenodo.25157200). We linked them to three and two nights of short observation sequences in the Minor Planet Center’s Isolated Tracklet File. The initial prediction for GCT0290 missed by up to 10.7 arcseconds along the elongated uncertainty region. Fitting one early season predicted the other within 0.31 arcseconds for GCT0290 and 0.53 arcseconds for GCT0275.

## Testing images outside those five nights

We used Sloan’s original camera calibrations to locate **148 additional r and i images on 55 distinct dates**. Nineteen dates covered both objects. Each measurement compares the predicted position with 1,023 nearby positions. We also checked the same sky coordinates on three dates when the object should have been elsewhere.

| Object | Additional nights | Positive after sky comparison | Track score | Strongest absolute control |
|---|---:|---:|---:|---:|
| GCT0290 | 41 | 41 | 18.06 | 3.41 |
| GCT0275 | 33 | 33 | 15.49 | 3.49 |

A positive night means the two filters together gave an excess. Only two of the additional GCT0275 nights and none of the GCT0290 nights passed our stricter single-night cut. The signal emerges most clearly when we combine dates. The scores use the empirical scatter of correlated controls. They have no direct conversion to discovery probabilities.

Two GCT0290 nights showed bright sources at the same coordinates on other dates. Removing both gave 39 positive nights out of 39 and a score of 17.66. For each object, the signal also ranked first in each filter separately and after dropping any one additional night.

We repeated the orbit search without fitting the early catalog positions. Starting from DECam alone, we used the images of one additional Sloan season to select a path and tested it in the other two. All six combinations beat their shifted controls. This check used the previously selected fields.

## A second archive

Pan-STARRS1 gave a positive response on 10 of 11 dates for each object. The 25 usable images of GCT0290 gave a score of 6.76 versus 3.61 for the strongest shifted comparison. Its DECam-only path scored 0.07. For GCT0275 the two paths were much closer and scored 4.69 and 4.28. The Pan-STARRS1 g-band result for GCT0275 was weak.

The stricter comparison with the same sky on other dates separated the two cases. **GCT0290** still beat every control, scoring 4.30 against 3.17 on 11 dates. **GCT0275** had usable references for only 17 of 22 images. Six of eight dates remained positive, but the score of 2.52 fell below the strongest comparison at 3.31. Pan-STARRS1 alone therefore leaves GCT0275 inconclusive.

The known FMG1007 linkage passed the Sloan control test. A separate candidate, GCT0232, showed a signal in four 2007 Sloan visits but failed the original 2006 image test. The supplement includes three additional Pan-STARRS1 checks of paths fitted with possible 2026 tracklets. Earlier light on those paths cannot establish the 2026 associations.

## What the observations establish

The images strongly support both early identifications. If accepted, the 2005 observations would bring each **observation arc to about 13 years**. The original published arcs were 3.32 and 4.09 years. A separate DECam follow-up tests a possible January 2023 extension for GCT0275. A separate astrometric reduction is needed before assigning precise endpoints. We have submitted no astrometry to the MPC. The two objects were previously reported, and we make no claim of first discovery, diameter or dwarf planet status.

[Full reconstruction scripts and supporting tables](https://github.com/VictorLiwentao/skydex/tree/19e7295f4bae79dbba008aa69d83357feee51514/findings/followups/gct-archive-407-tnos/code/sloan-55-nights/)

Wentao Li (@VictorLiwentao), with AI assistance from GPT-6.3 Astra (OpenAI).
