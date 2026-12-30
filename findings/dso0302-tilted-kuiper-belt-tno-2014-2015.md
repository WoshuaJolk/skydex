---
id: dso0302-tilted-kuiper-belt-tno-2014-2015
name: DSO0302
short_description: Small Kuiper belt object, about 38 to 44 au, tilt 19°; known from six images so far
claim: 'Candidate high-inclination Kuiper belt object DSO0302: a 40.6 au, e 0.07, i 18.65°, H_V about 8.7 (roughly 50-120 km), measured in 6 single archival exposures on 4 nights, 2014-04-30 to 2015-04-26 (12 months, two seasons). No match to a designated object as of 2026-12-28. Positions submitted to the MPC (2026-12-28T07:22:42.474_0000CSfk), not yet designated.'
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
  ra_deg: 212.492748
  dec_deg: -14.78904
  epoch_mjd: 56777.06713
identifiers:
- DSO0302 (MPC trkSub)
summary_rows:
- label: orbit
  value: a 40.6 au, e 0.07, i 18.65°
  dim: 'from 12 months of images: a 40.5 to 41.7 au, e 0.04 to 0.18; 39.1 au from the Sun in 2014'
- label: size
  value: roughly 50-120 km
  dim: H_V about 8.7; assumes the surface reflects 20 to 4 percent of the light
- label: brightness
  value: VR 24.3
  dim: magnitudes in the archival images
- label: positions
  value: 6 single exposures on 4 nights, all sent to the MPC
  dim: 2014-04-30 to 2015-04-26 (12 months, two seasons)
viewer_data:
  export_pill: DSO0302 · a 40.6 au, e 0.07, i 18.65°
  el:
    a: 40.5414
    e: 0.06822
    i: 18.6545
    node: 30.8705
    peri: 121.662
    M0: 56.3475
    n: 0.00381818
    epoch: 2456777.5671340744
  obs_jd:
  - 2456777.56713
  - 2456777.60163
  - 2456778.58924
  - 2457137.69793
  - 2457138.6935
  - 2457138.72803
reproduce:
  command: null
  files:
  - path: findings/code/dso0302-tilted-kuiper-belt-tno-2014-2015/decam2014_dso0302_submit.psv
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
reported_to: MPC, submission 2026-12-28T07:22:42.474_0000CSfk by F. Liao; not yet designated
---

## Plain-language summary
A small Kuiper belt object, probably 50 to 120 km across, on an orbit tilted 19°. It moves between about 38 and 44 au from the Sun in about 259 years, and it was 39 au away in 2014. This is one of our thinner cases: only three images in each of two years were good enough to use. The orbit could still be more oval, with a closest point down to about 34 au.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au.

## Introduction
Objects beyond Neptune are listed one by one, and each needs positions from more than one season before its orbit is usable. This entry gives the positions, the orbit they allow and what is still open.

## Methods
The object was found by comparing nine images of the same field from 2014 April 30 to May 4 with each other, removing everything that stays in place and linking what is left into tracks. Its orbit then led to images of 2015. Every position was measured on a single exposure against Gaia DR3 stars. Exposures with a fixed source under the object were left out. A second, independent analysis remeasured the object from the pixels before the positions went to the MPC.

## Results
6 exposures on 4 nights fit one orbit. Eight more images were too faint or too crowded to use; added together at the predicted places they show the object at 8.6 times the noise. In two of the eight it is fainter than expected, and a changing brightness may explain that. The average distance is 40.5 to 41.7 au and e is 0.04 to 0.18 (68 percent ranges). Orbit: a 40.6 au, e 0.07, i 18.65°. Brightness: VR 24.3, which at this distance gives H_V about 8.7.

## Discussion
12 months of images fix the tilt and the distance at that time well, but the shape of the orbit less well. More nights would narrow it. The size is an estimate from brightness alone. F. Liao uploaded the positions to the MPC (2026-12-28T07:22:42.474_0000CSfk); no designation yet. The orbit drawn in the viewer is a simplified fit to the same positions, for display.

## Corrections
