---
id: s44-01-occultation-check
parent: s44-01-decam-webb-tno
title: One Webb observing date changes 13 possible stellar occultations by S44-01
kind: follow-up
author: Wentao Li (@VictorLiwentao)
date: '2026-12-29'
summary: The joint DECam and Webb orbit of trans-Neptunian candidate S44-01 predicts 13 possible nighttime occultations in 2027 and 2028. Omitting the four Webb exposures moves all 13 nominal shadow paths off Earth.
evidence:
- label: Observations
  value: 40 DECam positions on 30 dates and four Webb positions on 14 September 2026.
- label: Selected encounters
  value: 13 of 44 close approaches satisfy the visibility and intersection tests.
- label: Ground-date checks
  value: 11 of the 13 still intersect Earth in every one of 30 ground-date omissions.
- label: 6 May 2027
  value: Formal uncertainty across the shadow path is 583 km. Larger measurement errors raise it to 1,087 km.
images:
  cutout: findings/followups/s44-01-decam-webb-tno/assets/s44-01-occultation-check/webb.webp
  cutout_label: From the original S44-01 report. Orange ticks follow the source in four Webb NIRCam F212N exposures spanning 22.9 minutes on 14 September 2026. North is up and east is left. Dark patches are masked pixels.
  crosshair: false
  fov_arcsec: 1.6
  figure: findings/followups/s44-01-decam-webb-tno/assets/s44-01-occultation-check/uncertainty.webp
  figure_caption: Each row compares the same encounter with and without Webb. The bars show modeled changes in the orbital uncertainty for 6 May 2027. All three proposed April positions are hypothetical.
reproduce:
  command: python3 -B findings/followups/s44-01-decam-webb-tno/code/s44-01-occultation-check/replay.py
  data_inputs: Parent DECam and Webb astrometry, Gaia DR3 cone-search records and covariances, orbit refits, observation windows and conditional forecasts. The offline replay needs NumPy and pandas.
  files:
  - path: findings/followups/s44-01-decam-webb-tno/code/s44-01-occultation-check/README.md
    label: Data sources, methods and reconstruction instructions
  - path: findings/followups/s44-01-decam-webb-tno/code/s44-01-occultation-check/replay.py
    label: Verify the results offline
  - path: findings/followups/s44-01-decam-webb-tno/code/s44-01-occultation-check/astrometry.csv
    label: astrometry.csv
  - path: findings/followups/s44-01-decam-webb-tno/code/s44-01-occultation-check/forecast.csv
    label: Nominal and alternative closest approaches
  - path: findings/followups/s44-01-decam-webb-tno/code/s44-01-occultation-check/leaveout.csv
    label: Sensitivity to dropping individual dates
  - path: findings/followups/s44-01-decam-webb-tno/code/s44-01-occultation-check/multisite.csv
    label: Forecasts for two observing sites
  - path: findings/followups/s44-01-decam-webb-tno/code/s44-01-occultation-check/passages.csv
    label: passages.csv
  - path: findings/followups/s44-01-decam-webb-tno/code/s44-01-occultation-check/projection.csv
    label: Gaia covariance projected across each path
  - path: findings/followups/s44-01-decam-webb-tno/code/s44-01-occultation-check/space.csv
    label: space.csv
  repo: https://github.com/VictorLiwentao/skydex/tree/19e7295f4bae79dbba008aa69d83357feee51514/findings/followups/s44-01-decam-webb-tno/code/s44-01-occultation-check/
---

## Which observations matter most?

S44-01 is a candidate trans-Neptunian object. A stellar occultation would allow observers along its shadow path to measure its size. The [original report](https://skydex.org/s44-01-decam-webb-tno) by Wentao Li, Samir Mohammad and Mithil Salunkhe linked 40 Blanco/DECam positions to four Webb exposures from 14 September 2026.

We searched along that orbit for possible occultations in 2027 and 2028. Of 44 close approaches to Gaia DR3 stars passing our screen, 22 nominal shadow axes intersect Earth. Thirteen pass our nighttime and altitude cuts at the computed intersection.

| Orbit test | Earth intersections among the 13 |
|---|---|
| DECam and Webb | 13 |
| Larger assumed positional errors | 13 |
| Removing each ground date in turn | 11 survive all 30 omissions. Two survive 28. |
| Removing the Webb date | 0 |

The events were selected using the joint orbit. The ground-only orbit could yield other events. All four Webb exposures share a single observing date, so a common positional error could affect the whole forecast.

## The 6 May 2027 alignment

The smallest formal orbital uncertainty in the selected sample is for **Gaia DR3 4062475051288440960** (G = 15.22), near 20:36 UTC. The predicted shadow axis passes 0.55 Earth radii from the center of Earth. The ground-only solution gives 2.52 radii. At the joint solution, the orbital uncertainty across the path is about 583 km and the timing uncertainty is about 13 minutes, both at one standard deviation. Increasing the assumed errors raises the orbital uncertainty to 1,087 km.

The star’s formal transverse uncertainty is about 18 km using the full Gaia covariance. Gaia reports multiple peaks in 11% of the image windows. A blend could introduce additional error.

## How much would new positions help?

We tested hypothetical observations at Subaru on 14 April and Cerro Tololo on 17 and 30 April 2027. At 50 milliarcseconds per coordinate, the modeled orbital uncertainty falls to 427 km with independent errors or 455 km with 0.5 correlation across visits. The exercise assumes the current orbit is locally accurate. No new observations were used.

The first priority is to recover S44-01 and check for a systematic offset. The forecasts cannot establish a local observing site or confirm an occultation.

[Full reconstruction scripts and supporting tables](https://github.com/VictorLiwentao/skydex/tree/19e7295f4bae79dbba008aa69d83357feee51514/findings/followups/s44-01-decam-webb-tno/code/s44-01-occultation-check/)

Wentao Li (@VictorLiwentao), with AI assistance from GPT-6.3 Astra (OpenAI).
