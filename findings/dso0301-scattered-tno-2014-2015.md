---
id: dso0301-scattered-tno-2014-2015
name: DSO0301
short_description: 'Small object at the near end of a long orbit: about 32 to 72 au, tilt 3.8°, 380 years per lap'
claim: 'Candidate scattered trans-Neptunian object DSO0301: a 52.4 au, e 0.38, i 3.84°, H_V about 8.9 (roughly 50-110 km), measured in 8 single archival exposures on 5 nights, 2014-04-30 to 2015-04-26 (12 months, two seasons). No match to a designated object as of 2026-12-28. Positions submitted to the MPC (2026-12-28T07:30:14.100_0000CSfr), not yet designated.'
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
  ra_deg: 211.805598
  dec_deg: -14.254387
  epoch_mjd: 56777.09399
identifiers:
- DSO0301 (MPC trkSub)
summary_rows:
- label: orbit
  value: a 52.4 au, e 0.38, i 3.84°
  dim: 'from 12 months of images: a 51.8 to 53.4 au, e 0.37 to 0.40; 33.2 au from the Sun in 2014'
- label: size
  value: roughly 50-110 km
  dim: H_V about 8.9; assumes the surface reflects 20 to 4 percent of the light
- label: brightness
  value: VR 23.8
  dim: magnitudes in the archival images
- label: positions
  value: 8 single exposures on 5 nights, all sent to the MPC
  dim: 2014-04-30 to 2015-04-26 (12 months, two seasons)
viewer_data:
  export_pill: DSO0301 · a 52.4 au, e 0.38, i 3.84°
  el:
    a: 52.351
    e: 0.37975
    i: 3.8393
    node: 15.5029
    peri: 222.849
    M0: 350.0168
    n: 0.00260206
    epoch: 2456777.593985926
  obs_jd:
  - 2456777.59399
  - 2456778.51238
  - 2456778.54679
  - 2456781.52968
  - 2456781.5992
  - 2457137.66343
  - 2457137.69793
  - 2457138.6935
reproduce:
  command: null
  files:
  - path: findings/code/dso0301-scattered-tno-2014-2015/decam2014_dso0301_submit.psv
    label: ADES PSV exactly as uploaded to the MPC
  repo: null
  data_inputs: NOIRLab Astro Data Lab; Gaia DR3
credit:
  observed_by: DECam programmes 2014A-0283 and 2015A-0610 at CTIO (NOIRLab)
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
reported_to: MPC, submission 2026-12-28T07:30:14.100_0000CSfr by F. Liao; not yet designated
---

## Plain-language summary
A small object, probably 50 to 110 km across, on a long oval orbit. It moves from 32.5 au, just outside Neptune’s orbit, out to about 72 au, tilted 3.8°, in about 380 years. It is at its closest point now, give or take three years. For most of its lap it would be too faint to see in images like these. We followed it for one year, which fixes the average distance to about 1 au.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au.

## Introduction
Objects beyond Neptune are listed one by one, and each needs positions from more than one season before its orbit is usable. This entry gives the positions, the orbit they allow and what is still open.

## Methods
The object was found by comparing nine images of the same field from 2014 April 30 to May 4 with each other, removing everything that stays in place and linking what is left into tracks. Its orbit then led to images of 2015. Every position was measured on a single exposure against Gaia DR3 stars. Exposures with a fixed source under the object were left out. A second, independent analysis remeasured the object from the pixels before the positions went to the MPC.

## Results
8 exposures on 5 nights fit one orbit. The average distance is 51.8 to 53.4 au and e is 0.37 to 0.40 (68 percent ranges). Orbit: a 52.4 au, e 0.38, i 3.84°. Brightness: VR 23.8, which at this distance gives H_V about 8.9.

## Discussion
12 months of images fix the tilt and the distance at that time well, but the shape of the orbit less well. More nights would narrow it. The size is an estimate from brightness alone. F. Liao uploaded the positions to the MPC (2026-12-28T07:30:14.100_0000CSfr); no designation yet. The orbit drawn in the viewer is a simplified fit to the same positions, for display.

## Corrections
