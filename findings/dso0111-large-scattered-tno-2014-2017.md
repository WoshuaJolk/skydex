---
id: dso0111-large-scattered-tno-2014-2017
name: DSO0111
short_description: "Large object beyond Neptune, 350-840 km wide, on a 382-year orbit from 39 to 67 au"
claim: 'Candidate large scattered trans-Neptunian object DSO0111: a 52.63 au, e 0.265, i 14.17°, H_V 4.5 to 4.65 (roughly 350-840 km), measured in 11 single archival exposures on 5 nights, 2014-06-27 to 2017-04-30 (2.8 years, three seasons). No match to a known or posted object as of 2026-12-26. Positions submitted to the MPC (2026-12-26T11:21:08.111_0000CSDj), not yet designated.'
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
  ra_deg: 261.452535
  dec_deg: -36.640041
  epoch_mjd: 56835.10269
identifiers:
- DSO0111 (MPC trkSub)
summary_rows:
- label: orbit
  value: a 52.63 au, e 0.265, i 14.17°
  dim: 38.7 to 66.6 au from the Sun, 382 years per lap, now about 60 au and approaching
- label: size
  value: roughly 350-840 km
  dim: H_V 4.5 to 4.65; assumes the surface reflects 20 to 4 percent of the light
- label: brightness
  value: V about 22.6
  dim: magnitudes in the archival images
- label: positions
  value: 11 single exposures on 5 nights, all sent to the MPC
  dim: 2014-06-27 to 2017-04-30 (2.8 years, three seasons)
viewer_data:
  export_pill: DSO0111 · a 52.63 au, e 0.265, i 14.17°
  el:
    a: 52.7842
    e: 0.26402
    i: 14.1809
    node: 15.0354
    peri: 31.894
    M0: 238.252
    n: 0.00257009
    epoch: 2456835.6026919447
  obs_jd:
  - 2456835.60269
  - 2456835.78141
  - 2456837.61681
  - 2457085.8956
  - 2457085.8968
  - 2457085.898
  - 2457085.8992
  - 2457872.79791
  - 2457872.79897
  - 2457873.83728
  - 2457873.83834
reproduce:
  command: null
  files:
  - path: findings/code/dso0111-large-scattered-tno-2014-2017/candidate111_submit.psv
    label: ADES PSV exactly as uploaded to the MPC
  repo: null
  data_inputs: NOIRLab Astro Data Lab; DECaPS2; Gaia DR3
credit:
  observed_by: DECam programmes 2014A-0327 and 2015A-0371 (PI Rest) and 2016B-0279 (PI Finkbeiner, DECaPS2) at CTIO (NOIRLab)
  measured_by: F. Liao, with Claude (Anthropic)
  found_by: F. Liao, with Claude (Anthropic)
data:
  survey: DECam (W84)
  release: NOIRLab Astro Data Lab; DECaPS2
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
reported_to: MPC, submission 2026-12-26T11:21:08.111_0000CSDj by F. Liao; not yet designated
---

## Plain-language summary
A large object beyond Neptune, probably 350 to 840 km across. Fewer than 100 of the 8,758 objects in the MPC distant list are as bright for their distance. It moves between 38.7 and 66.6 au from the Sun, tilted 14°, in about 382 years. It is about 60 au away now and will be closest around 2144.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au. Counts of known objects are from the MPC distant-object list of 2026-12-26.

## Introduction
Most surveys for distant bodies avoid the Milky Way because of its star density, so bright objects can still hide there.

## Methods
It was found by searching public DECam images of the Galactic plane for slow movers. In the crowded 2015 and 2017 images, exposures of other nights were subtracted first, so that the fixed stars vanish and only what moved or changed is left. Every position was measured on a single exposure against Gaia DR3 stars. A second, independent analysis remeasured the object from the pixels before the positions went to the MPC.

## Results
Eleven exposures on five nights in three seasons fit one orbit with a typical miss of 0.05 arcsec. Three separate brightness calibrations give H_V between 4.5 and 4.65, each uncertain by about 0.15. Orbit: a 52.63 au, e 0.265, i 14.17°. Brightness: V about 22.6, which at this distance gives H_V 4.5 to 4.65.

## Discussion
The weak points: the brightness is measured in a crowded, dusty field, and a faint red catalogue star lies 0.09 arcsec from the 2015 position (tests on the images argue against that star being what we see). The size assumes the surface reflects 4 to 20 percent of the light. A new image would settle the orbit; the place in 2027 is predicted to about 10 arcsec. The positions were uploaded to the MPC by F. Liao (2026-12-26T11:21:08.111_0000CSDj); no designation yet. The orbit drawn in the viewer is a simplified fit to the same positions, for display.

## Corrections
- 2026-12-29: Title and plain-language summary rewritten in shorter, plainer words. The measurements and the orbit are unchanged.
