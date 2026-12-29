---
parent: decam-dtn0012
id: independent-blind-redetection-dtn0012
kind: follow-up
title: Independent blind DECam re-detection confirms DTN0012 on 3/3 nights (0.07-0.19")
author: Foudress (@foudress)
date: '2026-12-29'
summary: An independent local shift-and-stack pipeline blindly re-detected DTN0012
  on three overlapping DECam VR nights (2020-10-18, 2021-09-09, 2021-10-06 UTC), matching
  interpolated parent positions to 0.072"-0.192" with clean split A/B and null controls.
evidence:
- label: 2020-10-18 UTC (CCD 36)
  value: sep_interp=0.072", N=15, Z=7.14, rev=-0.9
- label: 2021-09-09 UTC (CCD 3)
  value: sep_interp=0.192", N=16, Z=5.42, rev=0.32
- label: 2021-10-06 UTC (CCD 2)
  value: sep_interp=0.146", N=16, Z=6.69, rev=-0.2
- label: Prior-art screening
  value: No duplicate submission created; published strictly as an independent follow-up
images:
  cutout: findings/followups/decam-dtn0012/assets/independent-blind-redetection-dtn0012/dtn0012_2021_10_06.png
  cutout_label: DTN0012 · 2021-10-06 UTC DECam VR CCD 2 · 16-frame star-subtracted
    stack (Z=6.69)
  fov_arcsec: 32.3
  crosshair:
  - 0.5
  - 0.5
  cutouts:
  - src: findings/followups/decam-dtn0012/assets/independent-blind-redetection-dtn0012/dtn0012_2021_10_06.png
    label: 2021-10-06 UTC · CCD 2 (N=16, Z=6.69, sep=0.146")
    crosshair:
    - 0.5
    - 0.5
  - src: findings/followups/decam-dtn0012/assets/independent-blind-redetection-dtn0012/dtn0012_2021_09_09.png
    label: 2021-09-09 UTC · CCD 3 (N=16, Z=5.42, sep=0.192")
    crosshair:
    - 0.5
    - 0.5
  - src: findings/followups/decam-dtn0012/assets/independent-blind-redetection-dtn0012/dtn0012_2020_10_18.png
    label: 2020-10-18 UTC · CCD 36 (N=15, Z=7.14, sep=0.072")
    crosshair:
    - 0.5
    - 0.5
reproduce:
  command: python3 findings/followups/decam-dtn0012/code/independent-blind-redetection-dtn0012/check.py
  files:
  - path: findings/followups/decam-dtn0012/code/independent-blind-redetection-dtn0012/measurements.json
    label: Epoch-by-epoch comparison vs DTN0012
  - path: findings/followups/decam-dtn0012/code/independent-blind-redetection-dtn0012/controls.json
    label: Split A/B, reverse-velocity, static, and witness nulls
  - path: findings/followups/decam-dtn0012/code/independent-blind-redetection-dtn0012/catalogs.json
    label: Same-day SkyBoT/sb_ident checks
  - path: findings/followups/decam-dtn0012/code/independent-blind-redetection-dtn0012/check.py
    label: Offline verification script
  - path: findings/followups/decam-dtn0012/code/independent-blind-redetection-dtn0012/README.md
    label: Reproduction notes
---

Our independent local shift-and-stack pipeline blindly re-detected **DTN0012** on all three overlapping archival DECam (`W84`) `VR` nights (`2020-10-18`, `2021-09-09`, and `2021-10-06 UTC`), confirming the published positions and sky-motion rates with a separate codebase.

| Night (UTC) | CCD | N | sep_interp (") | Z_ctr | Split A / B | Rev-vel | Static |
| :--- | ---: | ---: | ---: | ---: | :---: | ---: | ---: |
| 2020-10-18 | 36 | 15 | 0.072 | 7.14 | 4.72 / 5.13 | -0.9 | -0.11 |
| 2021-09-09 | 3 | 16 | 0.192 | 5.42 | 3.84 / 3.97 | 0.32 | -0.11 |
| 2021-10-06 | 2 | 16 | 0.146 | 6.69 | 4.43 / 4.97 | -0.2 | 0.29 |

On all three nights, alternating split-half stacks recover the moving source cleanly while reverse-velocity and static-sky stacks remain consistent with noise. Same-day (`2026-12-29 UTC`) `IMCCE SkyBoT` queries confirm zero compatible known bodies (passing MBA `(470377) 2007 TR178` on `2021-10-06` is `54.8"` away with `dv = 30.3"/h`). These three nights corroborate the real moving source and published positions in the DEEP fields; they do not independently add a new opposition beyond the parent finding.
