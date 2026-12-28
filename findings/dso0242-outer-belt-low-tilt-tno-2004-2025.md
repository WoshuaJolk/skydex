---
id: dso0242-outer-belt-low-tilt-tno-2004-2025
name: DSO0242
short_description: 'Rare calm orbit beyond the edge of the main Kuiper belt: 45 to 56 au, tilt under 5°, seen over 21 years'
claim: 'Candidate low-inclination object beyond the main Kuiper belt DSO0242: a 50.36 au, e 0.106, i 4.86°, H_V about 5.6 (roughly 230-500 km), measured in 7 single archival exposures on 3 nights, 2004-12-15 to 2025-12-21 (21.0 years, three seasons). No match to a known object. The unidentified MPC tracklet AC0180 (CFHT, 2004-12-15) belongs to it. Positions submitted to the MPC (2026-12-26T11:26:05.087_0000CSDl), not yet designated.'
claim_type: new discovery
status: candidate
kind: trans-neptunian-object
uat:
- Trans-Neptunian objects
- Kuiper belt
- Astrometry
moving: true
discoverer: Frank Liao (@AMongolNamedFrank)
discovered_date: '2026-12-24'
viewer: solar-orbit
coords:
  ra_deg: 76.399598
  dec_deg: 24.691762
  epoch_mjd: 53354.47101
identifiers:
- DSO0242 (MPC trkSub)
images:
  cutouts:
  - src: findings/assets/dso0242-outer-belt-low-tilt-tno-2004-2025/2004-12-15.webp
    label: CFHT g · 2004-12-15 · 16 arcsec wide
  - src: findings/assets/dso0242-outer-belt-low-tilt-tno-2004-2025/2013-03-09.webp
    label: DECam r · 2013-03-09 · 16 arcsec wide
  - src: findings/assets/dso0242-outer-belt-low-tilt-tno-2004-2025/2025-12-21.webp
    label: Bok, no filter · 2025-12-21 · 28 arcsec wide
summary_rows:
- label: orbit
  value: a 50.36 au, e 0.106, i 4.86°
  dim: 45.0 to 55.7 au from the Sun, 357 years per lap, now 47 au
- label: size
  value: roughly 230-500 km
  dim: H_V about 5.6; assumes the surface reflects 20 to 4 percent of the light
- label: brightness
  value: g 22.7, r 21.9
  dim: magnitudes in the archival images
- label: positions
  value: 7 single exposures on 3 nights, all sent to the MPC
  dim: 2004-12-15 to 2025-12-21 (21.0 years, three seasons)
viewer_data:
  export_pill: DSO0242 · a 50.36 au, e 0.106, i 4.86°
  el:
    a: 50.3383
    e: 0.10562
    i: 4.8645
    node: 56.1908
    peri: 349.463
    M0: 26.1629
    n: 0.00275967
    epoch: 2453354.9710090742
  obs_jd:
  - 2453354.97101
  - 2456360.5166
  - 2456360.51868
  - 2461030.8333
  - 2461030.83953
  - 2461030.84573
  - 2461030.8528
reproduce:
  command: null
  files:
  - path: findings/code/dso0242-outer-belt-low-tilt-tno-2004-2025/candidate242_submit.psv
    label: ADES PSV exactly as uploaded to the MPC
  repo: null
  data_inputs: CADC archive; NOIRLab Astro Data Archive; NASA PDS Small Bodies Node; Gaia DR3
credit:
  observed_by: 'CFHT MegaPrime (CFHTLS Very Wide, run 04BL06); DECam programme 2013A-0327 at CTIO (NOIRLab); Catalina Sky Survey Bok NEO Survey (Kitt Peak). Used for confirmation only: ZTF'
  measured_by: F. Liao, with Claude (Anthropic)
  found_by: F. Liao, with Claude (Anthropic)
data:
  survey: CFHT (568), DECam (W84), Bok (V00)
  release: CADC archive; NOIRLab Astro Data Archive; NASA PDS Small Bodies Node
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
  result: No match to a known object. The unidentified MPC tracklet AC0180 (CFHT, 2004-12-15) belongs to it.
reported_to: MPC, submission 2026-12-26T11:26:05.087_0000CSDl by F. Liao; not yet designated
---

## Plain-language summary
The main Kuiper belt thins out sharply near 48 au, and why it stops there is an open question. This object lives mostly past that edge, on a calm path: nearly circular, almost flat (tilt under 5 degrees) and never closer to the Sun than 45 au.

It goes around once every 357 years between 45.0 and 55.7 au and is 47 au away now, slowly moving out. Neptune, for comparison, is 30 au out (1 au is the distance from the Earth to the Sun). It is also fairly large, probably 230 to 500 km across, and reddish.

Such orbits are almost unknown. In the MPC list of distant objects (2026-12-26), counting only those seen in at least two seasons, only one object, 2014 UT228, has a similar combination (average distance 48.5 to 55 au, never closer than 44 au, tilt under 8 degrees), and it is much fainter. Objects that stay this far out are never disturbed much by Neptune, so they may be close to where they formed.

## Introduction
Whether the Kuiper belt really ends near 48 au, or only thins out, depends on the few objects known on quiet orbits beyond it.

## Methods
It was found in the public catalogues of the Bok NEO Survey (2025), confirmed in stacks of Zwicky Transient Facility images from six seasons, and then traced back to single images from DECam (2013) and CFHT (2004). Every position was measured on a single exposure against Gaia DR3 stars, and where another night covers the same spot, the spot is empty. A second, independent analysis remeasured the object from the pixels before the positions went to the MPC.

## Results
Seven exposures from three telescopes, 21 years from first to last, fit one orbit. The misses are at most 0.03 arcsec for CFHT and DECam and 0.14 arcsec for Bok. Orbit: a 50.36 au, e 0.106, i 4.86°. Brightness: g 22.7, r 21.9, which at this distance gives H_V about 5.6.

## Discussion
The three-image tracklet AC0180 in the MPC's file of unidentified observations (CFHT, 2004-12-15, reported by someone else) is the same object, so credit for the first sighting may go to its reporter. Only three nights are in the file; the ZTF stacks support the link between them but are not included. The orbit is uncertain by about 0.08 au in a. The positions were uploaded to the MPC by F. Liao (2026-12-26T11:26:05.087_0000CSDl); no designation yet. The orbit drawn in the viewer is a simplified fit to the same positions, for display.

## Corrections
