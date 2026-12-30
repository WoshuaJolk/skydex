---
id: decam-gct0265-gct0275
parent: gct-archive-407-tnos
title: DECam images test longer observation arcs for trans-Neptunian objects GCT0265 and GCT0275
kind: follow-up
author: Wentao Li (@VictorLiwentao)
date: '2026-12-29'
summary: Images from 2021 and 2024 improve the prediction of a possible 2026 sighting of GCT0265. A January 2023 sequence supports a possible 17.29-year observation arc for GCT0275.
evidence:
- label: GCT0265
  value: The largest error on the proposed 2026 positions falls from 1.96 to 0.62 arcseconds.
- label: GCT0275
  value: Three images from one night place the source within 0.27 arcseconds of the prediction.
- label: Background comparison
  value: Each of the six DECam signals exceeds all 80 nearby comparisons. Older Pan-STARRS1 images show no comparable source at the predicted coordinates.
images:
  cutout: findings/followups/gct-archive-407-tnos/assets/decam-gct0265-gct0275/blink.webp
  cutout_label: DECam images alternate with older Pan-STARRS1 images of the same sky. From top to bottom, GCT0265 in April 2021 and March 2024 in i, then GCT0275 in January 2023 in r. Ticks mark predictions. Each strip spans about 27 by 9 arcseconds with north up and east left.
  crosshair: false
  fov_arcsec: 26.62
  figure: findings/followups/gct-archive-407-tnos/assets/decam-gct0265-gct0275/nights.webp
  figure_caption: Each bar shows the largest angular error when predicting the four positions omitted from a fit. Those positions helped choose the image fields.
reproduce:
  command: python3 -B findings/followups/gct-archive-407-tnos/code/decam-gct0265-gct0275/replay.py
  data_inputs: S5 measurements, ITF records, DECam and comparison image manifests, shifted controls and orbit tests. The offline replay uses NumPy and pandas.
  files:
  - path: findings/followups/gct-archive-407-tnos/code/decam-gct0265-gct0275/README.md
    label: Data sources, methods and reconstruction instructions
  - path: findings/followups/gct-archive-407-tnos/code/decam-gct0265-gct0275/replay.py
    label: Verify the results offline
  - path: findings/followups/gct-archive-407-tnos/code/decam-gct0265-gct0275/controls.csv
    label: controls.csv
  - path: findings/followups/gct-archive-407-tnos/code/decam-gct0265-gct0275/exposures.csv
    label: exposures.csv
  - path: findings/followups/gct-archive-407-tnos/code/decam-gct0265-gct0275/itf.csv
    label: itf.csv
  - path: findings/followups/gct-archive-407-tnos/code/decam-gct0265-gct0275/measurements.csv
    label: measurements.csv
  - path: findings/followups/gct-archive-407-tnos/code/decam-gct0265-gct0275/orbit-tests.csv
    label: orbit-tests.csv
  - path: findings/followups/gct-archive-407-tnos/code/decam-gct0265-gct0275/residuals.csv
    label: residuals.csv
  - path: findings/followups/gct-archive-407-tnos/code/decam-gct0265-gct0275/selected.csv
    label: selected.csv
  - path: findings/followups/gct-archive-407-tnos/code/decam-gct0265-gct0275/sources.txt
    label: sources.txt
  - path: findings/followups/gct-archive-407-tnos/code/decam-gct0265-gct0275/subset.csv
    label: subset.csv
  - path: findings/followups/gct-archive-407-tnos/code/decam-gct0265-gct0275/training.csv
    label: training.csv
  repo: https://github.com/VictorLiwentao/skydex/tree/19e7295f4bae79dbba008aa69d83357feee51514/findings/followups/gct-archive-407-tnos/code/decam-gct0265-gct0275/
---

## GCT0265 on two more nights

[Gioele Cerati’s survey](https://arxiv.org/abs/2611.14330) reported the trans-Neptunian object GCT0265 from seven nights between December 2014 and January 2019. Four measurements from the Minor Planet Center’s Isolated Tracklet File on **19 January 2026** could extend its observation arc from 4.01 to 11.06 years. All four come from one night at observatory V00.

We used those positions and seven [DECam catalog measurements](https://doi.org/10.5281/zenodo.25157200) to predict where GCT0265 would appear on older Blanco telescope images. We found a source within 0.10 arcseconds in an i-band image on 16 April 2021 and within 0.46 arcseconds in i and z on 1 March 2024. Adding those three measurements to the catalog would bring the observation arc to 9.17 years if accepted.

We then removed all four 2026 positions from the fits. Here is how well the remaining data predicted them.

| DECam input | Largest error on 19 January 2026 |
|---|---:|
| Seven catalog positions | 1.96″ |
| Catalog plus April 2021 | 0.32″ |
| Catalog plus March 2024 | 0.62″ |
| Catalog plus both dates | 0.62″ |

The 2021 fit also predicts both March 2024 positions within 0.37 arcseconds. Conversely, fitting March 2024 with the catalog predicts the April 2021 position within 0.08 arcseconds. The 2021-only addition gives the smallest 2026 residual and has wider formal uncertainties than the fit with both dates.

## GCT0275 in January 2023

GCT0275 is another trans-Neptunian object, previously reported from October 2014 through November 2018. Three DECam exposures on **11 January 2023** show a source within 0.27 arcseconds of the predicted track. Adding this night to seven catalog positions reduces the largest prediction error on four proposed Sloan positions in 2005 and 2006. The error falls from 1.47 to 0.95 arcseconds. If both early and late associations hold, the observation arc would span 17.29 years.

In each of the six selected exposures, the signal at the prediction exceeded all 80 local comparisons. Older Pan-STARRS1 images at the same coordinates show no comparable source. We excluded the October 2023 visit because a Legacy Surveys image shows bright background light at one predicted position. The package includes the other unsuccessful and ambiguous checks.

## Limits

We used the proposed tracklets to select the fields. Omitting them in the final refits tests consistency after selection. The new centroids rely on image headers, and agreement between filters on one night cannot establish motion on its own. These are candidate recoveries of reported objects. We have submitted no positions to the MPC.

[Full reconstruction scripts and supporting tables](https://github.com/VictorLiwentao/skydex/tree/19e7295f4bae79dbba008aa69d83357feee51514/findings/followups/gct-archive-407-tnos/code/decam-gct0265-gct0275/)

Wentao Li (@VictorLiwentao), with AI assistance from GPT-6.3 Astra (OpenAI).
