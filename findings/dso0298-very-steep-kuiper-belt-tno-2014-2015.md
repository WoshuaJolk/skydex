---
id: dso0298-very-steep-kuiper-belt-tno-2014-2015
name: DSO0298
short_description: 'Small Kuiper belt object with one of the steepest known orbits: tilt 48°, about 34 to 46 au'
claim: 'Candidate very high-inclination Kuiper belt object DSO0298: a 40.1 au, e 0.15, i 48.17°, H_V about 8.6 (roughly 60-130 km), measured in 7 single archival exposures on 5 nights, 2014-04-30 to 2015-04-26 (12 months, two seasons). No match to a designated object as of 2026-12-28. Positions submitted to the MPC (2026-12-28T07:13:23.289_0000CSfe), not yet designated.'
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
  ra_deg: 211.995943
  dec_deg: -15.039887
  epoch_mjd: 56777.03266
identifiers:
- DSO0298 (MPC trkSub)
summary_rows:
- label: orbit
  value: a 40.1 au, e 0.15, i 48.17°
  dim: 'from 12 months of images: a 39.5 to 40.9 au, e 0.09 to 0.20; 37.8 au from the Sun in 2014'
- label: size
  value: roughly 60-130 km
  dim: H_V about 8.6; assumes the surface reflects 20 to 4 percent of the light
- label: brightness
  value: VR 24.0
  dim: magnitudes in the archival images
- label: positions
  value: 7 single exposures on 5 nights, all sent to the MPC
  dim: 2014-04-30 to 2015-04-26 (12 months, two seasons)
viewer_data:
  export_pill: DSO0298 · a 40.1 au, e 0.15, i 48.17°
  el:
    a: 40.0243
    e: 0.14291
    i: 48.1684
    node: 33.3599
    peri: 107.738
    M0: 59.5223
    n: 0.00389241
    epoch: 2456777.532661852
  obs_jd:
  - 2456777.53266
  - 2456777.56713
  - 2456778.51999
  - 2456778.58924
  - 2456781.57247
  - 2457137.69027
  - 2457138.72037
reproduce:
  command: null
  files:
  - path: findings/code/dso0298-very-steep-kuiper-belt-tno-2014-2015/decam2014_dso0298_submit.psv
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
reported_to: MPC, submission 2026-12-28T07:13:23.289_0000CSfe by F. Liao; not yet designated
---

## Plain-language summary
A small Kuiper belt object, probably 60 to 130 km across, on an orbit tilted 48°. Only five known objects with an average distance of 36 to 50 au that never come inside 30 au are tilted more than that. It moves between about 34 and 46 au from the Sun in about 254 years. We followed it for one year. The tilt is well known, but the near and far limits can still change by 2 to 3 au.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au. Counts of known objects are from the MPC distant-object list of 2026-12-26, using only objects seen in at least two seasons.

## Introduction
Neptune’s gravity can tilt orbits, but models struggle to tilt many of them this far. Each measured case helps to say how common they are.

## Methods
The object was found by comparing nine images of the same field from 2014 April 30 to May 4 with each other, removing everything that stays in place and linking what is left into tracks. Its orbit then led to images of 2015. Every position was measured on a single exposure against Gaia DR3 stars. Exposures with a fixed source under the object were left out. A second, independent analysis remeasured the object from the pixels before the positions went to the MPC.

## Results
7 exposures on 5 nights fit one orbit. All six images of 2015 April 25 and 26 show it; two of them were good enough to use. The average distance is 39.5 to 40.9 au and e is 0.09 to 0.20 (68 percent ranges). Orbit: a 40.1 au, e 0.15, i 48.17°. Brightness: VR 24.0, which at this distance gives H_V about 8.6.

## Discussion
12 months of images fix the tilt and the distance at that time well, but the shape of the orbit less well. More nights would narrow it. The size is an estimate from brightness alone. F. Liao uploaded the positions to the MPC (2026-12-28T07:13:23.289_0000CSfe); no designation yet. The orbit drawn in the viewer is a simplified fit to the same positions, for display.

## Corrections
