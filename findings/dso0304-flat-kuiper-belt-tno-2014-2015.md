---
id: dso0304-flat-kuiper-belt-tno-2014-2015
name: DSO0304
short_description: 'Small Kuiper belt object on a very flat orbit: about 40 to 49 au, tilt 1.6°, 295 years per lap'
claim: 'Candidate low-inclination classical Kuiper belt object DSO0304: a 44.3 au, e 0.09, i 1.59°, H_V about 8.3 (roughly 70-150 km), measured in 8 single archival exposures on 4 nights, 2014-04-30 to 2015-04-26 (12 months, two seasons). No match to a designated object as of 2026-12-28. Positions submitted to the MPC (2026-12-28T07:28:01.870_0000CSfo), not yet designated.'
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
  ra_deg: 212.895468
  dec_deg: -13.124495
  epoch_mjd: 56777.0633
identifiers:
- DSO0304 (MPC trkSub)
summary_rows:
- label: orbit
  value: a 44.3 au, e 0.09, i 1.59°
  dim: 'from 12 months of images: a 43.9 to 45.4 au, e 0.04 to 0.18; 43.0 au from the Sun in 2014'
- label: size
  value: roughly 70-150 km
  dim: H_V about 8.3; assumes the surface reflects 20 to 4 percent of the light
- label: brightness
  value: VR 24.3
  dim: magnitudes in the archival images
- label: positions
  value: 8 single exposures on 4 nights, all sent to the MPC
  dim: 2014-04-30 to 2015-04-26 (12 months, two seasons)
viewer_data:
  export_pill: DSO0304 · a 44.3 au, e 0.09, i 1.59°
  el:
    a: 44.1897
    e: 0.08258
    i: 1.5923
    node: 39.3951
    peri: 100.374
    M0: 66.4648
    n: 0.00335523
    epoch: 2456777.5633030557
  obs_jd:
  - 2456777.5633
  - 2456777.59778
  - 2456781.60301
  - 2457137.66723
  - 2457137.70173
  - 2457137.7361
  - 2457138.69736
  - 2457138.73184
reproduce:
  command: null
  files:
  - path: findings/code/dso0304-flat-kuiper-belt-tno-2014-2015/decam2014_dso0304_submit.psv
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
reported_to: MPC, submission 2026-12-28T07:28:01.870_0000CSfo by F. Liao; not yet designated
---

## Plain-language summary
A small Kuiper belt object, probably 70 to 150 km across, on a very flat orbit (tilt 1.6°). It moves between about 40 and 49 au from the Sun in about 295 years, and it was 43 au away in 2014. It may belong to the “cold classical” group, whose flat and nearly circular orbits have changed little since the Solar System formed. One year of images is too short to tell how circular this orbit is.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au.

## Introduction
Objects beyond Neptune are listed one by one, and each needs positions from more than one season before its orbit is usable. This entry gives the positions, the orbit they allow and what is still open.

## Methods
The object was found by comparing nine images of the same field from 2014 April 30 to May 4 with each other, removing everything that stays in place and linking what is left into tracks. Its orbit then led to images of 2015. Every position was measured on a single exposure against Gaia DR3 stars. Exposures with a fixed source under the object were left out. A second, independent analysis remeasured the object from the pixels before the positions went to the MPC.

## Results
8 exposures on 4 nights fit one orbit. Three more images of 2014 May 1 show it at the predicted place, too faint to use. The average distance is 43.9 to 45.4 au and e is 0.04 to 0.18 (68 percent ranges). Orbit: a 44.3 au, e 0.09, i 1.59°. Brightness: VR 24.3, which at this distance gives H_V about 8.3.

## Discussion
12 months of images fix the tilt and the distance at that time well, but the shape of the orbit less well. More nights would narrow it. The size is an estimate from brightness alone. F. Liao uploaded the positions to the MPC (2026-12-28T07:28:01.870_0000CSfo); no designation yet. The orbit drawn in the viewer is a simplified fit to the same positions, for display.

## Corrections
