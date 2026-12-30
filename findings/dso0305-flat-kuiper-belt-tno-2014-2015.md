---
id: dso0305-flat-kuiper-belt-tno-2014-2015
name: DSO0305
short_description: 'Small Kuiper belt object on a flat orbit: about 39 to 51 au, tilt 2.2°, 302 years per lap'
claim: 'Candidate Kuiper belt object DSO0305: a 45.0 au, e 0.14, i 2.21°, H_V about 8.3 (roughly 70-150 km), measured in 10 single archival exposures on 4 nights, 2014-04-30 to 2015-04-26 (12 months, two seasons). No match to a designated object as of 2026-12-28. Positions submitted to the MPC (2026-12-28T05:47:42.082_0000CSeR), not yet designated.'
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
  ra_deg: 209.544084
  dec_deg: -13.221523
  epoch_mjd: 56777.04043
identifiers:
- DSO0305 (MPC trkSub)
summary_rows:
- label: orbit
  value: a 45.0 au, e 0.14, i 2.21°
  dim: 'from 12 months of images: a 44.6 to 46.3 au, e 0.10 to 0.22; 40.4 au from the Sun in 2015'
- label: size
  value: roughly 70-150 km
  dim: H_V about 8.3; assumes the surface reflects 20 to 4 percent of the light
- label: brightness
  value: VR 24.1
  dim: magnitudes in the archival images
- label: positions
  value: 10 single exposures on 4 nights, all sent to the MPC
  dim: 2014-04-30 to 2015-04-26 (12 months, two seasons)
viewer_data:
  export_pill: DSO0305 · a 45.0 au, e 0.14, i 2.21°
  el:
    a: 44.8055
    e: 0.13769
    i: 2.2117
    node: 3.7748
    peri: 159.983
    M0: 37.5087
    n: 0.0032863
    epoch: 2456777.540428056
  obs_jd:
  - 2456777.54043
  - 2456777.57489
  - 2456778.56254
  - 2457137.64441
  - 2457137.6788
  - 2457137.71324
  - 2457137.74771
  - 2457138.67444
  - 2457138.70893
  - 2457138.74358
reproduce:
  command: null
  files:
  - path: findings/code/dso0305-flat-kuiper-belt-tno-2014-2015/decam2014_dso0305_submit.psv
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
reported_to: MPC, submission 2026-12-28T05:47:42.082_0000CSeR by F. Liao; not yet designated
---

## Plain-language summary
A small Kuiper belt object, probably 70 to 150 km across, on a flat orbit (tilt 2.2°). It moves between about 39 and 51 au from the Sun in about 302 years, and it was 40.4 au away in 2015. We followed it for one year, so these limits can still change by 2 to 4 au. The tilt is well known.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au.

## Introduction
Objects beyond Neptune are listed one by one, and each needs positions from more than one season before its orbit is usable. This entry gives the positions, the orbit they allow and what is still open.

## Methods
The object was found by comparing the images of 2015 April 25 and 26 with each other, removing everything that stays in place and linking what is left into tracks. Its orbit then led to images of 2014. Every position was measured on a single exposure against Gaia DR3 stars. Exposures with a fixed source under the object were left out. A second, independent analysis remeasured the object from the pixels before the positions went to the MPC.

## Results
10 exposures on 4 nights fit one orbit. The average distance is 44.6 to 46.3 au and e is 0.10 to 0.22 (68 percent ranges). Orbit: a 45.0 au, e 0.14, i 2.21°. Brightness: VR 24.1, which at this distance gives H_V about 8.3.

## Discussion
12 months of images fix the tilt and the distance at that time well, but the shape of the orbit less well. More nights would narrow it. The size is an estimate from brightness alone. F. Liao uploaded the positions to the MPC (2026-12-28T05:47:42.082_0000CSeR); no designation yet. The orbit drawn in the viewer is a simplified fit to the same positions, for display.

## Corrections
