---
id: dso0113-outer-kuiper-belt-tno-2013-2015
name: DSO0113
short_description: 'Icy body that stays beyond the main Kuiper belt: never closer than 46 au, out to 60 au, tilted 23°'
claim: 'Candidate outer Kuiper belt object DSO0113: a 53.0 au, e 0.133, i 23.23°, H_V about 7.3 (roughly 100-230 km), measured in 17 single archival exposures on 5 nights, 2013-05-09 to 2015-04-19 (1.9 years, two seasons). No match to a known object. The unidentified MPC tracklets K202213, S020273 and K543854 appear to be the same object. Positions submitted to the MPC (2026-12-23T10:15:07.675_0000CReQ), not yet designated.'
claim_type: link
status: candidate
kind: trans-neptunian-object
uat:
- Trans-Neptunian objects
- Kuiper belt
- Astrometry
moving: true
discoverer: Frank Liao (@AMongolNamedFrank)
discovered_date: '2026-12-22'
viewer: solar-orbit
coords:
  ra_deg: 190.924232
  dec_deg: -12.768123
  epoch_mjd: 56421.08812
identifiers:
- DSO0113 (MPC trkSub)
summary_rows:
- label: orbit
  value: a 53.0 au, e 0.133, i 23.23°
  dim: 46.0 to 60 au from the Sun, 386 years per lap, now about 48 au
- label: size
  value: roughly 100-230 km
  dim: H_V about 7.3; assumes the surface reflects 20 to 4 percent of the light
- label: brightness
  value: r 23.7, i 23.5
  dim: magnitudes in the archival images
- label: positions
  value: 17 single exposures on 5 nights, all sent to the MPC
  dim: 2013-05-09 to 2015-04-19 (1.9 years, two seasons)
viewer_data:
  export_pill: DSO0113 · a 53.0 au, e 0.133, i 23.23°
  el:
    a: 52.9912
    e: 0.13115
    i: 23.196
    node: 213.1092
    peri: 300.475
    M0: 31.615
    n: 0.00255505
    epoch: 2456421.5881201853
  obs_jd:
  - 2456421.58812
  - 2456422.63379
  - 2456458.49519
  - 2456458.49843
  - 2456458.50166
  - 2456458.50812
  - 2456458.51459
  - 2456458.53077
  - 2456458.54047
  - 2456458.55344
  - 2456458.55991
  - 2456458.56315
  - 2456458.56639
  - 2457131.63382
  - 2457131.63705
  - 2457131.6402
  - 2457131.64664
reproduce:
  command: null
  files:
  - path: findings/code/dso0113-outer-kuiper-belt-tno-2013-2015/candidate113_submit.psv
    label: ADES PSV exactly as uploaded to the MPC
  repo: null
  data_inputs: NOIRLab Astro Data Lab; Gaia DR3
credit:
  observed_by: DECam programmes 2013A-0737, 2013A-0360 and 2013B-0536 at CTIO (NOIRLab); the tracklets K202213, S020273 and K543854 were reported to the MPC by others
  measured_by: F. Liao, with Claude (Anthropic)
  found_by: F. Liao, with Claude (Anthropic)
data:
  survey: DECam (W84)
  release: NOIRLab Astro Data Lab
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
  result: No match to a known object. The unidentified MPC tracklets K202213, S020273 and K543854 appear to be the same object.
reported_to: MPC, submission 2026-12-23T10:15:07.675_0000CReQ by F. Liao; not yet designated
---

## Plain-language summary
Most Kuiper belt objects circle the Sun between about 39 and 48 au, and many of those farther out come back in close to Neptune's territory. This one does neither. It keeps its distance: never closer than 46 au, never farther than about 60 au, on a gently oval path tilted 23 degrees from the plane of the planets. Neptune, for comparison, is 30 au out (1 au is the distance from the Earth to the Sun).

A lap takes about 386 years. It was at its closest around 1979 and is now about 48 au away. It is a mid-sized body, probably 100 to 230 km across.

Orbits like this are scarce. In the MPC list of distant objects (2026-12-26), counting only those seen in at least two seasons, only eleven average 48.5 to 60 au from the Sun and never come within 44 au. Neptune hardly touches such bodies today, so how they got there is a real question.

## Introduction
Bodies past the edge of the main belt that never approach Neptune are a small group, and they test ideas about how the outer Solar System was shaped.

## Methods
The starting point was the MPC's file of unidentified observations, which holds short tracks that nobody has matched to an object. Tracks from two nights of 2013 fit one distant orbit, and that orbit led to the object in public DECam images of other nights. Every position was measured on a single exposure against Gaia DR3 stars, and where another night covers the same spot, the spot is empty. A second, independent analysis remeasured the object from the pixels before the positions went to the MPC.

## Results
Seventeen exposures on five nights in 2013 and 2015 fit one orbit with a typical miss of 0.07 arcsec. The average distance is 53.01 ± 0.12 au and the closest approach 46.0 au. Orbit: a 53.0 au, e 0.133, i 23.23°. Brightness: r 23.7, i 23.5, which at this distance gives H_V about 7.3.

## Discussion
The tracks we started from (K202213, S020273 and K543854, March and May 2013) were reported to the MPC by someone else and appear to be the same object, so credit for the discovery may go to that observer. They are not repeated in our file. Whether its orbit is tied to Neptune's by a resonance has not been tested. The positions were uploaded to the MPC by F. Liao (2026-12-23T10:15:07.675_0000CReQ); no designation yet. The orbit drawn in the viewer is a simplified fit to the same positions, for display.

## Corrections
