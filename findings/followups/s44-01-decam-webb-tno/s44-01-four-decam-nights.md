---
parent: s44-01-decam-webb-tno
id: s44-01-four-decam-nights
title: S44-01 shows a signal on June 20 but falls short in a four-night DECam test
kind: follow-up
author: Wentao Li (@VictorLiwentao)
date: '2026-12-27'
summary: All 16 June 20 exposures show excess light at the predicted position of the trans-Neptunian candidate S44-01. Across four nights, 15 of 697 shifted paths scored at least as high. The 834-day observation arc remains provisional.
images:
  cutout: findings/followups/s44-01-decam-webb-tno/assets/s44-01-four-decam-nights/june20.webp
  crosshair: false
  fov_arcsec: 8.125
  cutout_label: June 20, 2026 UTC. Each frame averages four DECam r-band difference images aligned on the prediction. The marks follow the expected position. North is up and east is left. Blanco program 2025B-560332.
  figure: findings/followups/s44-01-decam-webb-tno/assets/s44-01-four-decam-nights/test.webp
  figure_caption: Stacks from all four nights and the two tests against shifted paths. The primary score falls below its required 99th percentile. All four fields use the same brightness scale.
evidence:
- label: Additional exposures
  value: 48 images from four nights within the proposed observation arc.
- label: Primary test
  value: 5.32 against a 99th percentile of 6.37 across 697 comparison paths.
- label: June 20 motion
  value: Average scores of 3.00 along the orbit, 0.82 at a fixed position and 0.15 along the reverse path.
- label: Webb association
  value: 118 of 415 paired controls matched or exceeded the gain from including Webb in the June 20 D01 test.
reproduce:
  command: python3 -B findings/followups/s44-01-decam-webb-tno/code/s44-01-four-decam-nights/replay.py
  files:
  - path: findings/followups/s44-01-decam-webb-tno/code/s44-01-four-decam-nights/README.md
    label: Design, observing credits, results and full reproduction
  - path: findings/followups/s44-01-decam-webb-tno/code/s44-01-four-decam-nights/blind.csv
    label: Frozen predictions, exposures and reference groups
  - path: findings/followups/s44-01-decam-webb-tno/code/s44-01-four-decam-nights/plan.txt
    label: Local decision rule and sample hash
  - path: findings/followups/s44-01-decam-webb-tno/code/s44-01-four-decam-nights/supplementary.txt
    label: Timing and scope of secondary tests
  - path: findings/followups/s44-01-decam-webb-tno/code/s44-01-four-decam-nights/manifest.jsonl
    label: NOIRLab download URLs and detector file hashes
  - path: findings/followups/s44-01-decam-webb-tno/code/s44-01-four-decam-nights/used.csv
    label: Template choices, target scores and forecast offsets
  - path: findings/followups/s44-01-decam-webb-tno/code/s44-01-four-decam-nights/first-central.csv
    label: Primary target and control measurements
  - path: findings/followups/s44-01-decam-webb-tno/code/s44-01-four-decam-nights/first-filter.csv
    label: Matched-filter measurements
  - path: findings/followups/s44-01-decam-webb-tno/code/s44-01-four-decam-nights/second-central.csv
    label: Alternate template central measurements
  - path: findings/followups/s44-01-decam-webb-tno/code/s44-01-four-decam-nights/second-filter.csv
    label: Alternate template filtered measurements
  - path: findings/followups/s44-01-decam-webb-tno/code/s44-01-four-decam-nights/diagnostics.csv
    label: Sky offsets, motion tests and paired forecast scores
  - path: findings/followups/s44-01-decam-webb-tno/code/s44-01-four-decam-nights/s44-distance.csv
    label: Original photometry, phase angles and distances
  - path: findings/followups/s44-01-decam-webb-tno/code/s44-01-four-decam-nights/dyn0.25-10000000.csv
    label: Ten million years with a 0.25-year step
  - path: findings/followups/s44-01-decam-webb-tno/code/s44-01-four-decam-nights/dyn0.5-10000000.csv
    label: Ten million years with a 0.5-year step
  - path: findings/followups/s44-01-decam-webb-tno/code/s44-01-four-decam-nights/replay.py
    label: Offline score replay and physical checks
  - path: findings/followups/s44-01-decam-webb-tno/code/s44-01-four-decam-nights/figures.py
    label: Render both panels from DECam measurements
  - path: findings/followups/s44-01-decam-webb-tno/code/s44-01-four-decam-nights/export.py
    label: Export the control grids
  - path: findings/followups/s44-01-decam-webb-tno/code/s44-01-four-decam-nights/rebuild.py
    label: Rebuild photometry from the 58 detector files
  - path: findings/followups/s44-01-decam-webb-tno/code/s44-01-four-decam-nights/dynamics.py
    label: Photometric distances and orbital integrations
  data_inputs: Public Blanco DECam r-band images from NOIRLab program 2025B-560332, the parent DECam and Webb orbit, and JPL DE440s. The offline checks use NumPy and pandas.
---

**The clearest signal came on June 20, 2026.** All 16 exposures across two DECam pointings showed excess light at the predicted position of S44-01 over 6.42 hours. The signal was stronger along the proposed orbit than at a fixed sky position or along the reversed path. I chose these comparisons after inspecting part of the first pointing.

**The full test missed its primary threshold.** Before measuring the target, I fixed the positions from the [original 44-position orbit](https://skydex.org/s44-01-decam-webb-tno) and the decision rule. I averaged the measurements within each night and added the four nightly means.

| UTC date | Exposures | Central score | Matched filter |
| --- | ---: | ---: | ---: |
| March 9 | 8 | 0.53 | 1.27 |
| April 11 | 8 | −0.03 | −0.08 |
| June 19 | 16 | 1.82 | 1.00 |
| June 20 | 16 | 3.00 | 2.82 |

The secondary filter passed its threshold. The central score fell below the required 99th percentile even after I changed the reference images. The shifted paths share pixels, so their ranks cannot give a discovery probability.

**The Webb identification remains uncertain.** The ground-only orbit predicted light just 0.56″ away on June 20. The reserved D01 images showed light at both predictions. I added no astrometry to the original fit.

The earlier photometry implies an absolute r magnitude near 6.42 under the phase law in the methods. Assumed geometric albedos of 0.25 to 0.04 give diameters of 128–321 km. The size and shape remain unmeasured.

Follow-up by Wentao Li, with AI assistance from GPT-6.3 Astra (OpenAI).
