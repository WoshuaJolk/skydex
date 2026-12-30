---
id: dso0118-tilted-large-tno-2013-2017
name: DSO0118
short_description: "Large Kuiper belt object, 240-530 km wide, 36.9 to 68.5 au, tilt 32°"
claim: 'Candidate high-inclination scattered trans-Neptunian object DSO0118: a 52.7 au, e 0.300, i 32.1°, H_V about 5.5 (roughly 240-530 km), measured in 15 single archival exposures on 5 nights, 2013-05-04 to 2017-05-05 (4.0 years, three seasons). No match to a known or posted object as of 2026-12-26. Positions submitted to the MPC (2026-12-26T11:22:02.188_0000CSDk), not yet designated.'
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
  ra_deg: 246.877495
  dec_deg: -35.435222
  epoch_mjd: 56416.38512
identifiers:
- DSO0118 (MPC trkSub)
summary_rows:
- label: orbit
  value: a 52.7 au, e 0.300, i 32.1°
  dim: 36.9 to 68.5 au from the Sun, 382 years per lap, now about 41 au and approaching
- label: size
  value: roughly 240-530 km
  dim: H_V about 5.5; assumes the surface reflects 20 to 4 percent of the light
- label: brightness
  value: g 22.4, r 21.5, i 21.0, z 20.8
  dim: magnitudes in the archival images
- label: positions
  value: 15 single exposures on 5 nights, all sent to the MPC
  dim: 2013-05-04 to 2017-05-05 (4.0 years, three seasons)
viewer_data:
  export_pill: DSO0118 · a 52.7 au, e 0.300, i 32.1°
  el:
    a: 52.6986
    e: 0.29963
    i: 32.1325
    node: 48.1591
    peri: 279.073
    M0: 316.9802
    n: 0.00257635
    epoch: 2456416.8851213427
  obs_jd:
  - 2456416.88512
  - 2456416.8866
  - 2456416.88809
  - 2457069.84391
  - 2457069.84597
  - 2457863.76571
  - 2457863.76639
  - 2457877.8003
  - 2457877.80136
  - 2457877.80203
  - 2457877.80311
  - 2457878.86728
  - 2457878.86835
  - 2457878.86903
  - 2457878.86971
reproduce:
  command: null
  files:
  - path: findings/code/dso0118-tilted-large-tno-2013-2017/c118_2013_2017_submit.psv
    label: ADES PSV exactly as uploaded to the MPC
  repo: null
  data_inputs: NOIRLab Astro Data Lab; DECaPS2; Gaia DR3
credit:
  observed_by: DECam programmes 2013A-0327, 2015A-0371 and 2016B-0279 (DECaPS2) at CTIO (NOIRLab)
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
reported_to: MPC, submission 2026-12-26T11:22:02.188_0000CSDk by F. Liao; not yet designated
---

## Plain-language summary
A reddish object, probably 240 to 530 km across, on a steep orbit. Only 32 known objects are at least this bright for their distance, tilted more than 30° and never closer than 30 au. It moves between 36.9 and 68.5 au from the Sun, tilted 32°, in about 382 years. It is about 41 au away now and will be closest around 2059.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au. Counts of known objects are from the MPC distant-object list of 2026-12-26, using only objects seen in at least two seasons.

## Introduction
The Kuiper belt has a flat, calm part and a "hot" part with tilted, stretched orbits. The large members of the hot part are easiest to study, and the Milky Way still hides some.

## Methods
It was found in the catalogue of the DECaPS2 survey of the Galactic plane, as pairs of one-night-only detections that fit a distant orbit. Every orbit allowed by the 2017 nights was then checked against older public DECam images. Every position was measured on a single exposure against Gaia DR3 stars. A second, independent analysis remeasured the object from the pixels before the positions went to the MPC.

## Results
The object is there in 2015, and the 2015 and 2017 positions then pointed to it in 2013 images. All 15 exposures fit one orbit with a typical miss of 0.03 arcsec. It has the same brightness and red colour in every year. Orbit: a 52.7 au, e 0.300, i 32.1°. Brightness: g 22.4, r 21.5, i 21.0, z 20.8, which at this distance gives H_V about 5.5.

## Discussion
Leaving out any one of 2013 or 2015, the rest predicts that year within its error. In 2017 May two faint stars sit close to the object, so those four positions carry larger errors. The size is an estimate from brightness alone. The positions were uploaded to the MPC by F. Liao (2026-12-26T11:22:02.188_0000CSDk); no designation yet. The orbit drawn in the viewer is a simplified fit to the same positions, for display.

## Corrections
- 2026-12-29: Title and plain-language summary rewritten in shorter, plainer words. The measurements and the orbit are unchanged.
