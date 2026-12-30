---
id: dso0120-large-cold-classical-tno-2011-2017
name: DSO0120
short_description: "Large cold classical Kuiper belt object, 180-400 km wide, 41 to 46 au, tilt 1.4°"
claim: 'Candidate cold classical Kuiper belt object DSO0120: a 43.42 au, e 0.055, i 1.36°, H_V about 6.1 (roughly 180-400 km), measured in 23 single archival exposures on 9 nights, 2011-05-30 to 2017-04-30 (5.9 years, four seasons). No match to a known or posted object as of 2026-12-26. Positions submitted to the MPC (2026-12-26T11:34:48.359_0000CSDq), not yet designated.'
claim_type: new discovery
status: candidate
kind: trans-neptunian-object
uat:
- Trans-Neptunian objects
- Kuiper belt
- Astrometry
moving: true
discoverer: Frank Liao (@AMongolNamedFrank, ORCID 0009-0006-5192-8716, Independent Researcher)
discovered_date: '2026-12-23'
viewer: solar-orbit
coords:
  ra_deg: 257.595704
  dec_deg: -23.288318
  epoch_mjd: 55711.45026
identifiers:
- DSO0120 (MPC trkSub)
summary_rows:
- label: orbit
  value: a 43.42 au, e 0.055, i 1.36°
  dim: 41.0 to 45.8 au from the Sun, 286 years per lap, now about 41 au
- label: size
  value: roughly 180-400 km
  dim: H_V about 6.1; assumes the surface reflects 20 to 4 percent of the light
- label: brightness
  value: g 22.8, r 21.85, i 21.5, z 21.1
  dim: magnitudes in the archival images
- label: positions
  value: 23 single exposures on 9 nights, all sent to the MPC
  dim: 2011-05-30 to 2017-04-30 (5.9 years, four seasons)
viewer_data:
  export_pill: DSO0120 · a 43.42 au, e 0.055, i 1.36°
  el:
    a: 43.4222
    e: 0.05528
    i: 1.3588
    node: 64.3397
    peri: 186.164
    M0: 7.0358
    n: 0.00344458
    epoch: 2455711.9502637037
  obs_jd:
  - 2455711.95026
  - 2455711.96457
  - 2456059.99607
  - 2456060.00673
  - 2456361.87822
  - 2456361.87913
  - 2456361.88005
  - 2456361.88096
  - 2456361.88187
  - 2456361.88279
  - 2456471.85392
  - 2456516.77635
  - 2457864.89107
  - 2457864.89173
  - 2457871.8839
  - 2457871.88496
  - 2457872.89151
  - 2457872.89257
  - 2457872.91245
  - 2457872.91312
  - 2457873.88686
  - 2457873.88792
  - 2457873.92165
reproduce:
  command: null
  files:
  - path: findings/code/dso0120-large-cold-classical-tno-2011-2017/c120_2011_2017_submit.psv
    label: ADES PSV exactly as uploaded to the MPC
  repo: null
  data_inputs: NOIRLab Astro Data Lab; Pan-STARRS1 DR2 (MAST); Gaia DR3
credit:
  observed_by: DECam programmes 2013A-0327 and 2016B-0279 (DECaPS2) at CTIO (NOIRLab); Pan-STARRS1 3pi survey (F51)
  measured_by: F. Liao, with Claude (Anthropic)
  found_by: F. Liao, with Claude (Anthropic)
data:
  survey: DECam (W84) and Pan-STARRS1 (F51)
  release: NOIRLab Astro Data Lab; Pan-STARRS1 DR2 (MAST)
  usage_rules: Public archival data
known_check:
  date: '2026-12-26'
  sources:
  - MPChecker (when the find was made)
  - MPC distant-object list of 2026-12-26 (10,387 orbits), each orbit compared at its own date
  - MPC observations of single-opposition objects (joint orbit fits)
  - MPC isolated tracklet file
  - Giorgi 2026 NSC DR2 + HSC linking catalogue (Zenodo 10.5281/zenodo.25157200)
  - Huang et al. DECam candidate list
  - Cerati GCT catalogue
  - Skydex main and all pull requests (positions and orbits, rechecked 2026-12-26)
  result: No match.
reported_to: MPC, submission 2026-12-26T11:34:48.359_0000CSDq by F. Liao; not yet designated
---

## Plain-language summary
A “cold classical” Kuiper belt object: its flat, nearly circular orbit has probably changed little since the Solar System formed. It is large for this group, probably 180 to 400 km across. Only about 4 percent of its known members are as bright or brighter for their distance. It moves between 41.0 and 45.8 au from the Sun, tilted 1.4°, in about 286 years.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au. Counts of known objects are from the MPC distant-object list of 2026-12-26, using only objects seen in at least two seasons.

## Introduction
Cold classical objects are thought to have formed where they are now, so the largest of them show how big bodies could grow that far out.

## Methods
It was found in the DECaPS2 survey of the Galactic plane (2017) and followed to DECam images of 2013 and Pan-STARRS1 images of 2011 to 2013. The fields are crowded, so images of other nights were subtracted first to remove the stars. Every position was measured on a single exposure against Gaia DR3 stars. A second, independent analysis remeasured the object from the pixels before the positions went to the MPC.

## Results
Twenty-three exposures on nine nights in four seasons fit one orbit with a typical miss of 0.09 arcsec. It is red (g minus r is 0.95). Orbit: a 43.42 au, e 0.055, i 1.36°. Brightness: g 22.8, r 21.85, i 21.5, z 21.1, which at this distance gives H_V about 6.1.

## Discussion
The six Pan-STARRS1 positions are faint (4 to 6 times the noise each) and were accepted because the orbit from the other images predicts them. Without them the average distance is less certain (43.4 to 46.5 au). The size is an estimate from brightness alone. The positions were uploaded to the MPC by F. Liao (2026-12-26T11:34:48.359_0000CSDq); no designation yet. The orbit drawn in the viewer is a simplified fit to the same positions, for display.

## Corrections
- 2026-12-29: Title and plain-language summary rewritten in shorter, plainer words. The measurements and the orbit are unchanged.
