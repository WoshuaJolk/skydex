---
id: dso0296-kuiper-belt-tno-2014-2015
name: DSO0296
short_description: Kuiper belt object on a 295-year orbit, about 38 to 50 au, tilt 6.9°
claim: 'Candidate classical Kuiper belt object DSO0296: a 44.3 au, e 0.14, i 6.88°, H_V about 7.9 (roughly 80-170 km), measured in 12 single archival exposures on 6 nights, 2014-04-30 to 2015-04-26 (12 months, two seasons). No match to a designated object as of 2026-12-28. Positions submitted to the MPC (2026-12-28T07:06:12.519_0000CSfY), not yet designated.'
claim_type: new discovery
status: candidate
kind: trans-neptunian-object
uat:
- Trans-Neptunian objects
- Kuiper belt
- Astrometry
moving: true
discoverer: Frank Liao (@AMongolNamedFrank, ORCID 0009-0006-5192-8716, Independent Researcher)
discovered_date: '2026-12-24'
viewer: solar-orbit
coords:
  ra_deg: 211.179195
  dec_deg: -16.137865
  epoch_mjd: 56777.09016
identifiers:
- DSO0296 (MPC trkSub)
summary_rows:
- label: orbit
  value: a 44.3 au, e 0.14, i 6.88°
  dim: 'from 12 months of images: a 44.1 to 44.6 au, e 0.11 to 0.16; 46.2 au from the Sun in 2014'
- label: size
  value: roughly 80-170 km
  dim: H_V about 7.9; assumes the surface reflects 20 to 4 percent of the light
- label: brightness
  value: VR 24.2
  dim: magnitudes in the archival images
- label: positions
  value: 12 single exposures on 6 nights, all sent to the MPC
  dim: 2014-04-30 to 2015-04-26 (12 months, two seasons)
viewer_data:
  export_pill: DSO0296 · a 44.3 au, e 0.14, i 6.88°
  el:
    a: 44.2644
    e: 0.13397
    i: 6.8855
    node: 7.053
    peri: 91.993
    M0: 101.4177
    n: 0.00334675
    epoch: 2456777.590164167
  obs_jd:
  - 2456777.59016
  - 2456778.50857
  - 2456778.54293
  - 2456778.57779
  - 2456781.52486
  - 2456781.561
  - 2457052.80531
  - 2457137.65581
  - 2457137.69027
  - 2457137.72465
  - 2457138.72037
  - 2457138.75501
reproduce:
  command: null
  files:
  - path: findings/code/dso0296-kuiper-belt-tno-2014-2015/decam2014_dso0296_submit.psv
    label: ADES PSV exactly as uploaded to the MPC
  repo: null
  data_inputs: NOIRLab Astro Data Lab; Gaia DR3
credit:
  observed_by: DECam programmes 2014A-0283, 2014B-0375 and 2015A-0610 at CTIO (NOIRLab)
  measured_by: F. Liao, with Claude (Anthropic)
  found_by: F. Liao, with Claude (Anthropic)
data:
  survey: DECam (W84)
  release: NOIRLab Astro Data Lab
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
reported_to: MPC, submission 2026-12-28T07:06:12.519_0000CSfY by F. Liao; not yet designated
---

## Plain-language summary
A Kuiper belt object, probably 80 to 170 km across. It moves between about 38 and 50 au from the Sun, tilted 6.9°, in about 295 years. It was 46.2 au away in 2014 and is moving outward. We followed it for one year, on six nights, so the near and far limits can still change by about 1 to 2 au.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au.

## Introduction
Objects beyond Neptune are listed one by one, and each needs positions from more than one season before its orbit is usable. This entry gives the positions, the orbit they allow and what is still open.

## Methods
The object was found by comparing nine images of the same field from 2014 April 30 to May 4 with each other, removing everything that stays in place and linking what is left into tracks. Its orbit then led to images of 2015. Every position was measured on a single exposure against Gaia DR3 stars. Exposures with a fixed source under the object were left out. A second, independent analysis remeasured the object from the pixels before the positions went to the MPC.

## Results
12 exposures on 6 nights fit one orbit. The average distance is 44.1 to 44.6 au and e is 0.11 to 0.16 (68 percent ranges). Orbit: a 44.3 au, e 0.14, i 6.88°. Brightness: VR 24.2, which at this distance gives H_V about 7.9.

## Discussion
12 months of images fix the tilt and the distance at that time well, but the shape of the orbit less well. More nights would narrow it. The size is an estimate from brightness alone. F. Liao uploaded the positions to the MPC (2026-12-28T07:06:12.519_0000CSfY); no designation yet. The orbit drawn in the viewer is a simplified fit to the same positions, for display.

## Corrections
