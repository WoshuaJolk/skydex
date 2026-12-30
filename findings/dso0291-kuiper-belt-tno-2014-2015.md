---
id: dso0291-kuiper-belt-tno-2014-2015
name: DSO0291
short_description: 'Small Kuiper belt object near its closest point to the Sun: 40 to 52 au, tilt 6.0°, 315 years per lap'
claim: 'Candidate classical Kuiper belt object DSO0291: a 46.28 au, e 0.131, i 6.00°, H_V about 8.2 (roughly 70-150 km), measured in 10 single archival exposures on 5 nights, 2014-04-30 to 2015-06-21 (14 months, two seasons). No match to a designated object as of 2026-12-28. The MPC marks all 10 positions as near-duplicates of another report. Positions submitted to the MPC (2026-12-28T07:25:30.268_0000CSfn), not yet designated.'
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
  ra_deg: 218.256489
  dec_deg: -16.402573
  epoch_mjd: 56777.16008
identifiers:
- DSO0291 (MPC trkSub)
summary_rows:
- label: orbit
  value: a 46.28 au, e 0.131, i 6.00°
  dim: 'from 14 months of images: a 46.2 to 46.4 au, e 0.124 to 0.139; 40.9 au from the Sun in 2014'
- label: size
  value: roughly 70-150 km
  dim: H_V about 8.2; assumes the surface reflects 20 to 4 percent of the light
- label: brightness
  value: VR 24.1
  dim: magnitudes in the archival images
- label: positions
  value: 10 single exposures on 5 nights, all sent to the MPC
  dim: 2014-04-30 to 2015-06-21 (14 months, two seasons)
viewer_data:
  export_pill: DSO0291 · a 46.28 au, e 0.131, i 6.00°
  el:
    a: 46.264
    e: 0.13162
    i: 6.0078
    node: 28.8625
    peri: 225.178
    M0: 334.651
    n: 0.00313213
    epoch: 2456777.660079676
  obs_jd:
  - 2456777.66008
  - 2456777.69457
  - 2456778.61227
  - 2456778.68207
  - 2456781.69895
  - 2457138.80082
  - 2457138.87062
  - 2457194.48211
  - 2457194.51695
  - 2457194.55248
reproduce:
  command: null
  files:
  - path: findings/code/dso0291-kuiper-belt-tno-2014-2015/decam2014_dso0291_submit.psv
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
  result: No match. The MPC marks all 10 positions as near-duplicates, which usually means that someone else has already reported the same images. That other report is not public.
reported_to: MPC, submission 2026-12-28T07:25:30.268_0000CSfn by F. Liao; not yet designated
---

## Plain-language summary
A small Kuiper belt object, probably 70 to 150 km across. It moves between about 40 and 52 au from the Sun, tilted 6.0°, in about 315 years. It is about 40 au away now and will be closest around 2036. Someone else may have reported the same images before us: the MPC marks our positions as near-duplicates of another report.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au.

## Introduction
Objects beyond Neptune are listed one by one, and each needs positions from more than one season before its orbit is usable. This entry gives the positions, the orbit they allow and what is still open.

## Methods
The object was found by comparing nine images of the same field from 2014 April 30 to May 4 with each other, removing everything that stays in place and linking what is left into tracks. Its orbit then led to images of 2015. Every position was measured on a single exposure against Gaia DR3 stars. Exposures with a fixed source under the object were left out. A second, independent analysis remeasured the object from the pixels before the positions went to the MPC.

## Results
10 exposures on 5 nights fit one orbit. The average distance is 46.2 to 46.4 au and e is 0.124 to 0.139 (68 percent ranges). Orbit: a 46.28 au, e 0.131, i 6.00°. Brightness: VR 24.1, which at this distance gives H_V about 8.2.

## Discussion
14 months of images fix the tilt and the distance at that time well, but the shape of the orbit less well. More nights would narrow it. The size is an estimate from brightness alone. The MPC marks all 10 positions as near-duplicates, which usually means that someone else has already reported the same images. That other report is not public. F. Liao uploaded the positions to the MPC (2026-12-28T07:25:30.268_0000CSfn); no designation yet. The orbit drawn in the viewer is a simplified fit to the same positions, for display.

## Corrections
