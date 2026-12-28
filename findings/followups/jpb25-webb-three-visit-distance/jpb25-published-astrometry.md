---
parent: jpb25-webb-three-visit-distance
id: jpb25-published-astrometry
title: JPB25’s Webb positions favor 45 au, but the first track runs the opposite way
kind: follow-up
author: Wentao Li (@VictorLiwentao)
date: '2026-12-27'
summary: The discovery catalog identifies all three detections of the trans-Neptunian candidate JPB25. If they belong to one body, the positions imply 45.12 au. The measured motion on 29 January points west while the fit predicts east.
images:
  cutout: findings/followups/jpb25-webb-three-visit-distance/assets/jpb25-published-astrometry/motion.webp
  crosshair: false
  fov_arcsec: 4.62
  cutout_label: Visits B and C from the original Webb NIRCam F150W2 analysis on 4 February 2023. Gold marks the candidate. North is up and slightly right. NASA, ESA, CSA and the GO 1568 team.
  figure: findings/followups/jpb25-webb-three-visit-distance/assets/jpb25-published-astrometry/rates.webp
  figure_caption: Eastward motion measured within each visit and predicted from the three positions. Each discrepancy is in units of the published rate error alone. The prediction and the rate use the same images.
evidence:
- label: Track identification
  value: The largest position difference after one common translation is 3.01 milliarcseconds.
- label: Conditional barycentric distance
  value: 45.12 ± 0.35 au at MJD 59974 TDB for zero radial speed and a 10 milliarcsecond registration error per axis per visit.
- label: First visit
  value: The measured eastward rate was −0.097 ± 0.036 arcsec per hour. The fit predicts +0.051.
- label: Joint fit
  value: Adding the rates gives χ² of 35.4 on 7 degrees of freedom at the original 3.8 milliarcsecond error floor.
reproduce:
  command: python3 -B findings/followups/jpb25-webb-three-visit-distance/code/jpb25-published-astrometry/replay_release.py
  files:
  - path: findings/followups/jpb25-webb-three-visit-distance/code/jpb25-published-astrometry/RELEASE.md
    label: Methods, sources, reproduction and limitations
  - path: findings/followups/jpb25-webb-three-visit-distance/code/jpb25-published-astrometry/replay_release.py
    label: Check the numerical results offline and optionally plot the rates
  - path: findings/followups/jpb25-webb-three-visit-distance/code/jpb25-published-astrometry/release.py
    label: Fetch and verify the discovery team's four source files
  - path: findings/followups/jpb25-webb-three-visit-distance/code/jpb25-published-astrometry/registration.csv
    label: Differences between the published and remeasured positions
  - path: findings/followups/jpb25-webb-three-visit-distance/code/jpb25-published-astrometry/JPB25-position_rate.csv
    label: Measured and predicted rates of motion
  - path: findings/followups/jpb25-webb-three-visit-distance/code/jpb25-published-astrometry/JPB25-radial.csv
    label: Radial speed tests and middle visit prediction errors
  - path: findings/followups/jpb25-webb-three-visit-distance/code/jpb25-published-astrometry/JPB25-stress.csv
    label: Sensitivity to timing, position and rate errors
  - path: findings/followups/jpb25-webb-three-visit-distance/code/jpb25-published-astrometry/published-tracks.csv
    label: Positions, rates and covariances for 116 tracks
  - path: findings/followups/jpb25-webb-three-visit-distance/code/jpb25-published-astrometry/published-integrations.csv
    label: Integration times and locations on the detectors
  - path: findings/followups/jpb25-webb-three-visit-distance/code/jpb25-published-astrometry/pair-models.csv
    label: Published two-track models and identifiers
  - path: findings/followups/jpb25-webb-three-visit-distance/code/jpb25-published-astrometry/control-split.csv
    label: Distance checks for 24 control objects
  - path: findings/followups/jpb25-webb-three-visit-distance/code/jpb25-published-astrometry/hst-coverage.csv
    label: Hubble archive footprints and observer locations
  - path: findings/followups/jpb25-webb-three-visit-distance/code/jpb25-published-astrometry/JPB25-endpoints.csv
    label: JPB25-endpoints.csv
  - path: findings/followups/jpb25-webb-three-visit-distance/code/jpb25-published-astrometry/JPB25-threshold.csv
    label: JPB25-threshold.csv
  - path: findings/followups/jpb25-webb-three-visit-distance/code/jpb25-published-astrometry/JPB26-endpoints.csv
    label: JPB26-endpoints.csv
  - path: findings/followups/jpb25-webb-three-visit-distance/code/jpb25-published-astrometry/JPB26-position_rate.csv
    label: JPB26-position_rate.csv
  - path: findings/followups/jpb25-webb-three-visit-distance/code/jpb25-published-astrometry/JPB26-radial.csv
    label: JPB26-radial.csv
  - path: findings/followups/jpb25-webb-three-visit-distance/code/jpb25-published-astrometry/JPB26-stress.csv
    label: JPB26-stress.csv
  - path: findings/followups/jpb25-webb-three-visit-distance/code/jpb25-published-astrometry/JPB26-threshold.csv
    label: JPB26-threshold.csv
  - path: findings/followups/jpb25-webb-three-visit-distance/code/jpb25-published-astrometry/calibrate.py
    label: calibrate.py
  - path: findings/followups/jpb25-webb-three-visit-distance/code/jpb25-published-astrometry/calibration.csv
    label: calibration.csv
  - path: findings/followups/jpb25-webb-three-visit-distance/code/jpb25-published-astrometry/comparison.py
    label: comparison.py
  - path: findings/followups/jpb25-webb-three-visit-distance/code/jpb25-published-astrometry/controls.py
    label: controls.py
  - path: findings/followups/jpb25-webb-three-visit-distance/code/jpb25-published-astrometry/covariance.json
    label: covariance.json
  - path: findings/followups/jpb25-webb-three-visit-distance/code/jpb25-published-astrometry/detectors.csv
    label: detectors.csv
  - path: findings/followups/jpb25-webb-three-visit-distance/code/jpb25-published-astrometry/duplicate.csv
    label: duplicate.csv
  - path: findings/followups/jpb25-webb-three-visit-distance/code/jpb25-published-astrometry/exposures.json
    label: exposures.json
  - path: findings/followups/jpb25-webb-three-visit-distance/code/jpb25-published-astrometry/geometry.py
    label: geometry.py
  - path: findings/followups/jpb25-webb-three-visit-distance/code/jpb25-published-astrometry/hst-nearest.csv
    label: hst-nearest.csv
  - path: findings/followups/jpb25-webb-three-visit-distance/code/jpb25-published-astrometry/hst_overlap.py
    label: hst_overlap.py
  - path: findings/followups/jpb25-webb-three-visit-distance/code/jpb25-published-astrometry/linkage.csv
    label: linkage.csv
  - path: findings/followups/jpb25-webb-three-visit-distance/code/jpb25-published-astrometry/linkage.py
    label: linkage.py
  - path: findings/followups/jpb25-webb-three-visit-distance/code/jpb25-published-astrometry/origins.csv
    label: origins.csv
  - path: findings/followups/jpb25-webb-three-visit-distance/code/jpb25-published-astrometry/pairfit.csv
    label: pairfit.csv
  - path: findings/followups/jpb25-webb-three-visit-distance/code/jpb25-published-astrometry/planets.csv
    label: planets.csv
  - path: findings/followups/jpb25-webb-three-visit-distance/code/jpb25-published-astrometry/triplet-models.csv
    label: triplet-models.csv
  - path: findings/followups/jpb25-webb-three-visit-distance/code/jpb25-published-astrometry/visits.csv
    label: visits.csv
  - path: findings/followups/jpb25-webb-three-visit-distance/code/jpb25-published-astrometry/webb.csv
    label: webb.csv
  data_inputs: Public CADC release 10.11570/26.0008, JWST GO 1568, JPL Horizons and DE440s, ESA Hubble archive. Offline replay requires NumPy, SciPy and pandas.
---

**The three detections match the discovery catalog.** The [original analysis by Wentao Li, Samir Mohammad and Mithil Salunkhe](https://skydex.org/jpb25-webb-three-visit-distance) left that identification open. I checked the track identifiers in [Eduardo et al.’s public FITS tables](https://doi.org/10.11570/26.0008). After correcting for small differences in midpoint times and subtracting one common sky offset, the positions agree to within 3.01 milliarcseconds. Both reductions use the same Webb images.

**Did one object produce all three tracks?** The first visit raises doubts. On 29 January 2023, the published rate points west while a trajectory through the three positions predicts east. The difference is 4.14 times the quoted rate error. Centroid errors, underestimated uncertainties or a mistaken association could explain the discrepancy. The two visits on 4 February agree on the direction of east–west motion.

| Visit | Published track | Measured eastward rate (″/h) | Predicted (″/h) |
| --- | --- | ---: | ---: |
| A | `052_02011_nrcb1` | −0.097 ± 0.036 | +0.051 |
| B | `115_03006_nrcb2` | −0.204 ± 0.021 | −0.254 |
| C | `084_03011_nrcb1` | −0.234 ± 0.034 | −0.279 |

[Eduardo et al.](https://arxiv.org/abs/2609.09044) report a two-track distance interval starting at 54.67 au. At that distance, paths through A and C miss B by at least 0.315″ across the sampled bound radial speeds. Fitting all three positions over the 6.09-day arc gives 45.096–45.145 au as radial speed varies. The formal distance error grows from 0.16 to 0.35 to 1.02 au as the assumed registration error increases from 3.8 to 10 to 30 milliarcseconds. These errors exclude the uncertainty in the association itself.

The same calculation recovered all 24 primary control distances to within 0.01 au. A search of 776 Hubble archive records found no overlapping exposure at the tested predictions. **The 45 au estimate remains conditional on the linkage.** An independent position on another night would test it.

Follow-up by Wentao Li, with AI assistance from GPT-6.3 Astra (OpenAI).
