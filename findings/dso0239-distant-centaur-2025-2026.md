---
id: dso0239-distant-centaur-2025-2026
name: DSO0239
short_description: 'Centaur that always stays beyond 20 au: 20.7 to 31.5 au, tilt 12.5°, 133 years per lap'
claim: 'Candidate Centaur DSO0239: a 26.06 au, e 0.207, i 12.55°, H_V about 9.1 (roughly 40-100 km), measured in 22 single archival exposures on 6 nights, 2025-01-20 to 2026-11-20 (1.8 years, three seasons). No match to a designated object as of 2026-12-28. Positions submitted to the MPC (2026-12-28T07:45:39.250_0000CSgB), not yet designated.'
claim_type: new discovery
status: candidate
kind: centaur
uat:
- Centaur group
- Astrometry
moving: true
discoverer: Frank Liao (@AMongolNamedFrank, ORCID 0009-0006-5192-8716, Independent Researcher)
discovered_date: '2026-12-24'
viewer: solar-orbit
coords:
  ra_deg: 113.20394
  dec_deg: 34.759575
  epoch_mjd: 60695.36303
identifiers:
- DSO0239 (MPC trkSub)
images:
  cutouts:
  - src: findings/assets/dso0239-distant-centaur-2025-2026/2025-01-20.webp
    label: Bok, no filter · 2025-01-20 · 37 arcsec wide
  - src: findings/assets/dso0239-distant-centaur-2025-2026/2025-02-22.webp
    label: Bok, no filter · 2025-02-22 · 37 arcsec wide
  - src: findings/assets/dso0239-distant-centaur-2025-2026/2026-11-20.webp
    label: Bok, no filter · 2026-11-20 · 37 arcsec wide
summary_rows:
- label: orbit
  value: a 26.06 au, e 0.207, i 12.55°
  dim: 20.7 to 31.5 au from the Sun, 133 years per lap, now 20.9 au
- label: size
  value: roughly 40-100 km
  dim: H_V about 9.1; assumes the surface reflects 20 to 4 percent of the light
- label: brightness
  value: r 22.2
  dim: magnitudes in the archival images
- label: positions
  value: 22 single exposures on 6 nights, all sent to the MPC
  dim: 2025-01-20 to 2026-11-20 (1.8 years, three seasons)
viewer_data:
  export_pill: DSO0239 · a 26.06 au, e 0.207, i 12.55°
  el:
    a: 26.0598
    e: 0.20722
    i: 12.5454
    node: 32.0165
    peri: 66.186
    M0: 7.7366
    n: 0.00740879
    epoch: 2460695.863025278
  obs_jd:
  - 2460695.86303
  - 2460695.86865
  - 2460695.87429
  - 2460695.87991
  - 2460728.7203
  - 2460728.72592
  - 2460728.73154
  - 2460728.73716
  - 2460755.61374
  - 2460755.62496
  - 2460755.63057
  - 2460789.65449
  - 2460789.67134
  - 2461094.77028
  - 2461094.78144
  - 2461364.93106
  - 2461364.93168
  - 2461364.93667
  - 2461364.93729
  - 2461364.94288
  - 2461364.94784
  - 2461364.94846
reproduce:
  command: null
  files:
  - path: findings/code/dso0239-distant-centaur-2025-2026/candidate239_submit.psv
    label: ADES PSV exactly as uploaded to the MPC
  repo: null
  data_inputs: NASA PDS Small Bodies Node; Gaia DR3
credit:
  observed_by: 'Catalina Sky Survey Bok NEO Survey (Bok 2.3 m). Used as a check only: ZTF'
  measured_by: F. Liao, with Claude (Anthropic)
  found_by: F. Liao, with Claude (Anthropic)
data:
  survey: Bok (V00)
  release: NASA PDS Small Bodies Node
  usage_rules: Public archival data
known_check:
  date: '2026-12-28'
  sources:
  - MPChecker (when the find was made)
  - MPC distant-object list
  - MPC published observations, including objects without an orbit (rechecked 2026-12-28)
  - MPC isolated tracklet file
  - Giorgi 2026 NSC DR2 + HSC linking catalogue (Zenodo 10.5281/zenodo.25157200)
  - Huang et al. DECam candidate list
  - Cerati GCT catalogue
  - Skydex main and all pull requests (positions and orbits, rechecked 2026-12-28)
  result: No match.
reported_to: MPC, submission 2026-12-28T07:45:39.250_0000CSgB by F. Liao; not yet designated
---

## Plain-language summary
A Centaur, an object that moves among the giant planets, probably 40 to 100 km across. It moves between 20.7 and 31.5 au from the Sun, tilted 12.5°, in about 133 years. It never comes inside Uranus’s orbit, and at its farthest it is just outside Neptune’s. Only 21 known Centaurs always stay beyond 20 au. It was closest in 2022 and is 20.9 au away now.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au. Counts of known objects are from the MPC distant-object list of 2026-12-26, using only objects seen in at least two seasons. Centaurs are counted here as objects with an average distance below 29.5 au and a closest point beyond Jupiter.

## Introduction
Centaurs move between the giant planets on orbits that do not last. Well-measured ones show where they come from.

## Methods
The object was found in the public source lists of the Bok NEO Survey (Catalina Sky Survey) by looking for slow movers within one visit and then for the same object on other nights. Every position was measured on a single exposure against Gaia DR3 stars, and the same spots are empty on other nights. As a separate test, images of the Zwicky Transient Facility (ZTF) were added up along the orbit: they show the object at the predicted place in four seasons. A second, independent analysis remeasured the object from the pixels before the positions went to the MPC.

## Results
Twenty-two exposures on six nights fit one orbit; the largest miss is 0.34 arcsec. The orbit from the first five nights predicted the sixth, nine months later, to 3.7 arcsec, within the expected error. Orbit: a 26.06 au, e 0.207, i 12.55°. Brightness: r 22.2, which at this distance gives H_V about 9.1.

## Discussion
The average distance is known to about 0.002 au. The size is an estimate from brightness alone. F. Liao uploaded the positions to the MPC (2026-12-28T07:45:39.250_0000CSgB); no designation yet. The orbit drawn in the viewer is a simplified fit to the same positions, for display.

## Corrections
