---
id: dso0115-red-stretched-orbit-tno-2013-2015
name: DSO0115
short_description: 'Small, very red Kuiper belt object that may move in step with Neptune: one lap for every two of the planet'
claim: 'Candidate Kuiper belt object near the 2:1 resonance with Neptune DSO0115: a 47.68 au, e 0.271, i 12.25°, H_V about 8.5 (roughly 60-130 km), measured in 22 single archival exposures on 5 nights, 2013-02-07 to 2015-04-19 (2.2 years, two seasons). No match to a known object. The unidentified MPC tracklet F3TJ1JG (= K543811) appears to be the same object. Positions submitted to the MPC (2026-12-23T10:15:52.717_0000CReR), not yet designated.'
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
  ra_deg: 192.427981
  dec_deg: -12.31429
  epoch_mjd: 56330.37593
identifiers:
- DSO0115 (MPC trkSub)
summary_rows:
- label: orbit
  value: a 47.68 au, e 0.271, i 12.25°
  dim: 34.7 to 60.6 au from the Sun, 329 years per lap, now about 41 au
- label: size
  value: roughly 60-130 km
  dim: H_V about 8.5; assumes the surface reflects 20 to 4 percent of the light
- label: brightness
  value: g 24.95, r 23.94, i 23.7
  dim: magnitudes in the archival images
- label: positions
  value: 22 single exposures on 5 nights, all sent to the MPC
  dim: 2013-02-07 to 2015-04-19 (2.2 years, two seasons)
viewer_data:
  export_pill: DSO0115 · a 47.68 au, e 0.271, i 12.25°
  el:
    a: 47.6151
    e: 0.26944
    i: 12.2331
    node: 225.814
    peri: 274.547
    M0: 31.904
    n: 0.00299976
    epoch: 2456330.875929213
  obs_jd:
  - 2456330.87593
  - 2456330.88343
  - 2456448.52151
  - 2456448.52473
  - 2456448.53141
  - 2456449.50313
  - 2456449.50634
  - 2456449.50958
  - 2456449.51282
  - 2456449.51606
  - 2456458.52103
  - 2456458.52426
  - 2456458.53077
  - 2456458.534
  - 2456458.53724
  - 2456458.54372
  - 2456458.55021
  - 2456458.55991
  - 2457131.63382
  - 2457131.6402
  - 2457131.64342
  - 2457131.64664
reproduce:
  command: null
  files:
  - path: findings/code/dso0115-red-stretched-orbit-tno-2013-2015/candidate115_submit.psv
    label: ADES PSV exactly as uploaded to the MPC
  repo: null
  data_inputs: NOIRLab Astro Data Lab; Gaia DR3
credit:
  observed_by: DECam programmes 2013A-0360, 2013A-0529 and 2013B-0536 at CTIO (NOIRLab); the tracklet F3TJ1JG (= K543811) was reported to the MPC by others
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
  result: No match to a known object. The unidentified MPC tracklet F3TJ1JG (= K543811) appears to be the same object.
reported_to: MPC, submission 2026-12-23T10:15:52.717_0000CReR by F. Liao; not yet designated
---

## Plain-language summary
This is a small, strongly red icy body, probably 60 to 130 km across. Its orbit takes about 329 years, almost exactly twice as long as Neptune's 165. Objects in that rhythm can be locked to the planet: they meet it at the same points again and again and are kept safe from close passes. These "two-to-one" bodies are thought to have been swept up as Neptune moved outward long ago.

We cannot say yet that this one is truly locked. Its average distance, 47.7 au, is right where the lock works (47.8 au), but that needs a longer look at its motion.

Its path is clearly stretched, from 34.7 au, not far outside Neptune, to about 60.6 au, and tilted 12 degrees from the plane of the planets. Neptune, for comparison, is 30 au out (1 au is the distance from the Earth to the Sun). It passed its closest point around 1984 and is now about 41 au away, moving out.

## Introduction
Counting the bodies locked in step with Neptune, and their colours, is one of the ways to work out how far and how fast the planet once moved.

## Methods
The starting point was one short track in the MPC's file of unidentified observations (three images of 2013 May 8). Every orbit it allows was followed to other nights in public DECam images, where faint exposures were added up along the expected motion. Every position was measured on a single exposure against Gaia DR3 stars, and where another night covers the same spot, the spot is empty. A second, independent analysis remeasured the object from the pixels before the positions went to the MPC.

## Results
Twenty-two exposures on five nights fit one orbit with a typical miss of 0.08 arcsec. The average distance is 47.68 ± 0.11 au. It is red (g minus r is about 1.0). Orbit: a 47.68 au, e 0.271, i 12.25°. Brightness: g 24.95, r 23.94, i 23.7, which at this distance gives H_V about 8.5.

## Discussion
The track we started from (F3TJ1JG, also listed as K543811) was reported to the MPC by someone else, so credit for the discovery may go to that observer. It is not repeated in our file. The object is faint, about 6 to 9 times the noise in most single images. No resonance simulation was run. The positions were uploaded to the MPC by F. Liao (2026-12-23T10:15:52.717_0000CReR); no designation yet. The orbit drawn in the viewer is a simplified fit to the same positions, for display.

## Corrections
