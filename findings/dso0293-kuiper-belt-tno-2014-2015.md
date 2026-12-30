---
id: dso0293-kuiper-belt-tno-2014-2015
name: DSO0293
short_description: 'Kuiper belt object, 100-230 km wide, near the far end of its orbit: 41 to 50 au, tilt 4.6°'
claim: 'Candidate classical Kuiper belt object DSO0293: a 45.76 au, e 0.10, i 4.55°, H_V about 7.3 (roughly 100-230 km), measured in 9 single archival exposures on 5 nights, 2014-04-30 to 2015-04-26 (12 months, two seasons). No match to a designated object as of 2026-12-28. Positions submitted to the MPC (2026-12-28T06:31:28.379_0000CSf2), not yet designated.'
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
  ra_deg: 217.405399
  dec_deg: -17.239356
  epoch_mjd: 56777.19072
identifiers:
- DSO0293 (MPC trkSub)
summary_rows:
- label: orbit
  value: a 45.76 au, e 0.10, i 4.55°
  dim: 'from 12 months of images: a 45.6 to 45.9 au, e 0.09 to 0.12; 49.1 au from the Sun in 2014'
- label: size
  value: roughly 100-230 km
  dim: H_V about 7.3; assumes the surface reflects 20 to 4 percent of the light
- label: brightness
  value: VR 23.9
  dim: magnitudes in the archival images
- label: positions
  value: 9 single exposures on 5 nights, all sent to the MPC
  dim: 2014-04-30 to 2015-04-26 (12 months, two seasons)
viewer_data:
  export_pill: DSO0293 · a 45.76 au, e 0.10, i 4.55°
  el:
    a: 45.748
    e: 0.10377
    i: 4.5588
    node: 10.1971
    peri: 348.958
    M0: 229.8607
    n: 0.00318527
    epoch: 2456777.690718565
  obs_jd:
  - 2456777.69072
  - 2456781.62602
  - 2456781.66053
  - 2456781.69514
  - 2457052.81367
  - 2457052.81573
  - 2457137.82037
  - 2457137.85489
  - 2457138.81702
reproduce:
  command: null
  files:
  - path: findings/code/dso0293-kuiper-belt-tno-2014-2015/decam2014_dso0293_submit.psv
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
reported_to: MPC, submission 2026-12-28T06:31:28.379_0000CSf2 by F. Liao; not yet designated
---

## Plain-language summary
A Kuiper belt object, probably 100 to 230 km across. It moves between about 41 and 50 au from the Sun, tilted 4.6°, in about 310 years. It was 49 au away in 2014, near the far end of its orbit, and is coming slowly closer. We followed it for one year, which fixes the average distance to about 0.2 au.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au.

## Introduction
Objects beyond Neptune are listed one by one, and each needs positions from more than one season before its orbit is usable. This entry gives the positions, the orbit they allow and what is still open.

## Methods
The object was found by comparing nine images of the same field from 2014 April 30 to May 4 with each other, removing everything that stays in place and linking what is left into tracks. Its orbit then led to images of 2015. Every position was measured on a single exposure against Gaia DR3 stars. Exposures with a fixed source under the object were left out. A second, independent analysis remeasured the object from the pixels before the positions went to the MPC.

## Results
9 exposures on 5 nights fit one orbit. The average distance is 45.6 to 45.9 au and e is 0.09 to 0.12 (68 percent ranges). Orbit: a 45.76 au, e 0.10, i 4.55°. Brightness: VR 23.9, which at this distance gives H_V about 7.3.

## Discussion
12 months of images fix the tilt and the distance at that time well, but the shape of the orbit less well. More nights would narrow it. The size is an estimate from brightness alone. F. Liao uploaded the positions to the MPC (2026-12-28T06:31:28.379_0000CSf2); no designation yet. The orbit drawn in the viewer is a simplified fit to the same positions, for display.

## Corrections
