---
id: jpb25-webb-three-visit-distance
name: Three Webb positions put a likely match to JPB25 near 45 au
short_description: The trans-Neptunian candidate’s six-day path bends more than expected at the published distances of 54.7–279.4 au.
claim: Three detections consistent with JPB25 favor a barycentric distance of 45.02 ± 0.17 au if they trace one object. Their identification still needs a direct comparison with the discovery astrometry.
claim_type: remeasurement
kind: trans-Neptunian-object-candidate
uat:
- Trans-Neptunian objects
- Astrometry
moving: true
discoverer: Wentao Li (@VictorLiwentao), Samir Mohammad (@eidolon3), Mithil Salunkhe (@mithils3)
github:
- VictorLiwentao
- eidolon3
- mithils3
discovered_date: '2026-12-27'
viewer: figure
coords:
  ra_deg: 209.32639545
  dec_deg: -10.92747127
  epoch_mjd: 59979.130213
identifiers:
- JPB25
summary_rows:
- label: Conditional distance
  value: 45.02 ± 0.17 au
  dim: From the Solar System barycenter at MJD 59974 TDB, assuming zero radial velocity and 3.8 mas registration noise per axis
- label: Time between the last two visits
  value: 11 h 08 min
  dim: The two 4 February positions differ by 3.23″
- label: Prediction at 54.7 au
  value: 0.32″ from the middle detection
  dim: About ten short-wave NIRCam pixels, fitting the first and last positions
images:
  cutout: findings/assets/jpb25-webb-three-visit-distance/motion.webp
  cutout_label: Webb NIRCam F150W2, 4 February 2023. Each frame combines two exposures on the same sky grid. Gold marks the candidate. North points up and slightly right. NASA, ESA, CSA and the GO 1568 team.
  fov_arcsec: 4.62
  crosshair: false
  scale_label: 1″
  figure: findings/assets/jpb25-webb-three-visit-distance/distance.webp
  figure_caption: For each trial distance, a path through visits A and C predicts where to measure the light in B. The peak near 45 au uses the same data as the position fit. The blue band shows the interval reported by Eduardo et al.
credit:
  observed_by: NASA, ESA and CSA James Webb Space Telescope, NIRCam GO 1568, PI David Trilling. Data from MAST at STScI.
  measured_by: Wentao Li, Samir Mohammad and Mithil Salunkhe remeasured public NIRCam images using JPL ephemerides.
  found_by: Marielle R. Eduardo et al. discovered and reported JPB25. Distance reanalysis by Wentao Li, Samir Mohammad and Mithil Salunkhe, with AI assistance from GPT-6.3 Astra (OpenAI).
data:
  survey: JWST GO 1568
  release: Public NIRCam F150W2 imaging from January and February 2023. MAST dataset 10.17909/ekq3-rz42.
  usage_rules: Derived measurements and filtered cutouts from public NASA, ESA and CSA Webb observations. See README for STScI credits, data acknowledgments and processing details.
known_check:
  date: '2026-12-27'
  sources:
  - arXiv
  - MAST
  - DataCite
  result: The intended match is JPB25 from Eduardo et al. (2026), Table 1 and Appendix B. The timing and orbital constraints agree closely. We could verify the auxiliary dataset metadata but could not retrieve the original position table for comparison. No new body, priority or official orbit revision is claimed.
reported_to: not yet
reproduce:
  command: python3 -B findings/code/jpb25-webb-three-visit-distance/replay.py
  data_inputs: Offline with NumPy, SciPy and pandas. The README gives optional MAST downloads, calibration and plotting commands.
  files:
  - path: findings/code/jpb25-webb-three-visit-distance/README.md
    label: README.md
  - path: findings/code/jpb25-webb-three-visit-distance/aperture.csv
    label: aperture.csv
  - path: findings/code/jpb25-webb-three-visit-distance/archive.py
    label: archive.py
  - path: findings/code/jpb25-webb-three-visit-distance/aux-exposures.csv
    label: aux-exposures.csv
  - path: findings/code/jpb25-webb-three-visit-distance/aux-products.csv
    label: aux-products.csv
  - path: findings/code/jpb25-webb-three-visit-distance/auxiliary.csv
    label: auxiliary.csv
  - path: findings/code/jpb25-webb-three-visit-distance/covariance.json
    label: covariance.json
  - path: findings/code/jpb25-webb-three-visit-distance/exposures.json
    label: exposures.json
  - path: findings/code/jpb25-webb-three-visit-distance/geometry.py
    label: geometry.py
  - path: findings/code/jpb25-webb-three-visit-distance/grid.csv
    label: grid.csv
  - path: findings/code/jpb25-webb-three-visit-distance/integrations.csv
    label: integrations.csv
  - path: findings/code/jpb25-webb-three-visit-distance/intervals.py
    label: intervals.py
  - path: findings/code/jpb25-webb-three-visit-distance/jan-check.csv
    label: jan-check.csv
  - path: findings/code/jpb25-webb-three-visit-distance/jan-control--1.csv
    label: jan-control--1.csv
  - path: findings/code/jpb25-webb-three-visit-distance/jan-control-0.csv
    label: jan-control-0.csv
  - path: findings/code/jpb25-webb-three-visit-distance/jan-control-1.csv
    label: jan-control-1.csv
  - path: findings/code/jpb25-webb-three-visit-distance/jan-fixed.csv
    label: jan-fixed.csv
  - path: findings/code/jpb25-webb-three-visit-distance/locus.csv
    label: locus.csv
  - path: findings/code/jpb25-webb-three-visit-distance/motion.csv
    label: motion.csv
  - path: findings/code/jpb25-webb-three-visit-distance/motion.py
    label: motion.py
  - path: findings/code/jpb25-webb-three-visit-distance/offsets.csv
    label: offsets.csv
  - path: findings/code/jpb25-webb-three-visit-distance/pairs0.csv
    label: pairs0.csv
  - path: findings/code/jpb25-webb-three-visit-distance/pairs1.csv
    label: pairs1.csv
  - path: findings/code/jpb25-webb-three-visit-distance/pairs2.csv
    label: pairs2.csv
  - path: findings/code/jpb25-webb-three-visit-distance/photometry.py
    label: photometry.py
  - path: findings/code/jpb25-webb-three-visit-distance/pixels0.csv
    label: pixels0.csv
  - path: findings/code/jpb25-webb-three-visit-distance/pixels1.csv
    label: pixels1.csv
  - path: findings/code/jpb25-webb-three-visit-distance/pixels2.csv
    label: pixels2.csv
  - path: findings/code/jpb25-webb-three-visit-distance/pixels3.csv
    label: pixels3.csv
  - path: findings/code/jpb25-webb-three-visit-distance/pixels4.csv
    label: pixels4.csv
  - path: findings/code/jpb25-webb-three-visit-distance/pixels5.csv
    label: pixels5.csv
  - path: findings/code/jpb25-webb-three-visit-distance/planets.csv
    label: planets.csv
  - path: findings/code/jpb25-webb-three-visit-distance/products.csv
    label: products.csv
  - path: findings/code/jpb25-webb-three-visit-distance/profiles.csv
    label: profiles.csv
  - path: findings/code/jpb25-webb-three-visit-distance/rates.csv
    label: rates.csv
  - path: findings/code/jpb25-webb-three-visit-distance/render.py
    label: render.py
  - path: findings/code/jpb25-webb-three-visit-distance/replay.py
    label: replay.py
  - path: findings/code/jpb25-webb-three-visit-distance/selection.py
    label: selection.py
  - path: findings/code/jpb25-webb-three-visit-distance/sensitivity.py
    label: sensitivity.py
  - path: findings/code/jpb25-webb-three-visit-distance/shifts.csv
    label: shifts.csv
  - path: findings/code/jpb25-webb-three-visit-distance/sky1.csv
    label: sky1.csv
  - path: findings/code/jpb25-webb-three-visit-distance/sky2.csv
    label: sky2.csv
  - path: findings/code/jpb25-webb-three-visit-distance/triples.csv
    label: triples.csv
  - path: findings/code/jpb25-webb-three-visit-distance/variants.csv
    label: variants.csv
  - path: findings/code/jpb25-webb-three-visit-distance/visits.csv
    label: visits.csv
  - path: findings/code/jpb25-webb-three-visit-distance/webb.csv
    label: webb.csv
  - path: findings/code/jpb25-webb-three-visit-distance/within.csv
    label: within.csv
  - path: findings/assets/jpb25-webb-three-visit-distance/distance.webp
    label: distance.webp
  - path: findings/assets/jpb25-webb-three-visit-distance/motion.webp
    label: motion.webp
---

## Plain-language summary

A faint source appears to speed up against the background stars as the James Webb Space Telescope changes its viewpoint. If three detections belong together, that change places the object about 45 times as far from the Solar System’s center of mass as Earth is from the Sun.

## Introduction

[Eduardo et al. (2026)](https://arxiv.org/abs/2609.09044) reported JPB25 as a possible trans-Neptunian object at 54.7–279.4 astronomical units (au) and questioned the link between detections. Their Table 1 lists two survey epochs but three observation times, including two visits 11 hours apart on 4 February 2023.

## Methods

We searched [Webb program 1568](https://doi.org/10.17909/ekq3-rz42) at those times and fitted a moving point source to six integrations per visit. We used Webb’s position and light travel time to predict the middle position B from the first and last positions A and C at each trial distance. B also helped select the candidate, so this test reuses the discovery data.

## Results

The 6.09-day observation arc gives **45.02 ± 0.17 au** from the Solar System barycenter, assuming zero radial velocity and 3.8 milliarcseconds of registration uncertainty per coordinate. A 30-milliarcsecond assumption raises the distance error to 1.02 au. At 54.7 au even the closest prediction across the sampled bound radial speeds misses B by 0.32″.

| Visit | UTC midpoint | Detector | Signal-to-noise |
| --- | --- | --- | ---: |
| A | 29 Jan 12:08 | B1 | 7.3 |
| B | 4 Feb 03:07 | B2 | 12.4 |
| C | 4 Feb 14:15 | B1 | 9.0 |

## Discussion

A and C closely reproduce the orbital limits in Table 1, although 28 of 256 shifted catalogs give comparably ranked links. The source moves within B and C. Within A a stationary source fits just as well, and the north component of the measured motion differs from the prediction by 3.1 formal standard errors. We excluded 24 January, when a separate search found no signal at the fixed prediction and an ambiguous nearby peak. A direct comparison with the [discovery team’s astrometry](https://doi.org/10.11570/26.0008) is needed before assigning this distance to JPB25.
