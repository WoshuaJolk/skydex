---
id: dso0017-kbo-decam-m83-2019
name: DSO0017
short_description: "Kuiper belt object about 46 au from the Sun, tilt 18°, seen for 34 days; orbit not yet known"
claim: Candidate new trans-Neptunian object DSO0017 (H_V about 8.1, about 45.7 au) measured in 33 single exposures on 5 nights, 2019-04-06 to 2019-05-10 (34 days); distance about 45.7 au, i 17.7 deg and node 315.4 deg fixed; a and e open. Matched to no known or posted object on 2026-12-23; positions submitted to the MPC (2026-12-18T09:58:34.740_0000CQaC), not yet designated.
claim_type: new discovery
status: candidate
kind: trans-neptunian-object
uat:
- Trans-Neptunian objects
- Kuiper belt
- Astrometry
moving: true
discoverer: Frank Liao (@AMongolNamedFrank, ORCID 0009-0006-5192-8716, Independent Researcher)
discovered_date: '2026-12-18'
viewer: solar-orbit
coords:
  ra_deg: 204.759715
  dec_deg: -29.320038
  epoch_mjd: 58579.05106
identifiers:
- DSO0017 (MPC trkSub)
summary_rows:
- label: orbit
  value: distance about 45.7 au, i 17.7 deg and node 315.4 deg fixed; a and e open
  dim: 34 days
- label: size
  value: H_V about 8.1
  dim: about 70-160 km for albedo 0.20-0.04 (my estimate)
- label: positions
  value: 33 single exposures on 5 nights, all sent to the MPC
  dim: 2019-04-06 to 2019-05-10
- label: vetting
  value: 'independent red team: holds with caveats (short arc, faint)'
  dim: identity checks listed under known_check
viewer_data:
  export_pill: DSO0017 · new KBO candidate · H_V about 8.1 · about 45.7 au
  el:
    a: 52.0817
    e: 0.12428
    i: 17.7001
    node: 315.3263
    peri: 238.425
    M0: 15.6638
    n: 0.00262227
    epoch: 2458579.55187
  obs_jd:
  - 2458579.55106
  - 2458579.72482
  - 2458579.72804
  - 2458579.80373
  - 2458580.58428
  - 2458580.5875
  - 2458580.68158
  - 2458580.68804
  - 2458581.64536
  - 2458581.74024
  - 2458581.74346
  - 2458581.7467
  - 2458581.82511
  - 2458581.82832
  - 2458581.83154
  - 2458612.55998
  - 2458612.56321
  - 2458612.56645
  - 2458612.57935
  - 2458612.58258
  - 2458612.58581
  - 2458612.58903
  - 2458612.64622
  - 2458612.70583
  - 2458612.70906
  - 2458612.71228
  - 2458612.79425
  - 2458612.79747
  - 2458613.57959
  - 2458613.59893
  - 2458613.60538
  - 2458613.72066
  - 2458613.72388
reproduce:
  command: null
  files:
  - path: findings/code/dso0017-kbo-decam-m83-2019/candidate17_submit.psv
    label: ADES PSV exactly as uploaded to the MPC
  repo: null
  data_inputs: Legacy Surveys DR11 DECam single exposures and NOIRLab Astro Data Archive images; Gaia DR3; Pan-STARRS1 DR1 for zero points
credit:
  observed_by: DECam programme(s) 2017A-0281 at CTIO (NOIRLab); PIs in the archive
  measured_by: F. Liao, with Claude (Anthropic)
  found_by: F. Liao, with Claude (Anthropic)
data:
  survey: DECam (W84)
  release: Legacy Surveys DR11; NOIRLab Astro Data Archive
  usage_rules: Public archival data
known_check:
  date: '2026-12-23'
  sources:
  - MPChecker
  - MPC Distant.txt and MPC observations of single-opposition objects (joint orbit fits)
  - MPC isolated tracklet file
  - JPL sb_ident
  - Huang et al. DECam candidate list
  - Giorgi 2026 NSC DR2 + HSC linking catalogue (Zenodo 10.5281/zenodo.25157200)
  - Cerati GCT catalogue and Rubin DECam precoveries
  - Skydex main and open pull requests (position match, rechecked 2026-12-23)
  result: No match.
reported_to: MPC, submission 2026-12-18T09:58:34.740_0000CQaC by F. Liao; not yet designated
---

## Plain-language summary
A Kuiper belt object about 46 au from the Sun when it was seen in 2019, probably 70 to 160 km across. Its orbit is tilted 18°. We followed it for 34 days, too short to know how close to the Sun it comes or how long a lap takes. The orbit drawn here is a placeholder.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au.

## Introduction
Many archival programmes took long sequences of one field per night. An object at 40 au moves a few arcseconds per hour, so it appears as a short straight track within a night, below the depth of single-night survey catalogues. DSO0017 was found this way and followed to other nights.

## Methods
On each CCD we built signal-to-noise images, kept sources absent from the same spot in exposures taken 1.5 hours or more away, and linked them along straight lines at trans-Neptunian rates within a night. The track was followed to the other nights through its family of bound orbits, and every position was measured on the single exposure against Gaia DR3, with a test that the same spot is empty on other nights. An independent red team remeasured the object from the pixels before the positions went to the MPC. Identity checks used MPChecker, the MPC orbit and observation files with joint orbit fits, the MPC isolated tracklet file, published 2026 catalogues (Giorgi, Huang et al., Cerati) and Skydex entries and open pull requests, rechecked on 2026-12-23.

## Results
DSO0017: 33 positions on 5 nights, 2019-04-06 to 2019-05-10 (34 days), median r 24.43, z 23.57. Distance about 45.7 au, i 17.7 deg and node 315.4 deg fixed; a and e open. Distance about 45.7 au, so H_V about 8.1. The 34-day arc fixes the distance and the orbit plane; a and e stay open.

## Discussion
The arc is one apparition and the object is faint, so the MPC may hold it until more data exist. Another Skydex entry lists a mover in the same field one year earlier (SFJC0026, 2018 May); our orbit family misses those positions by more than 1.7 deg even at 3 sigma, and no bound orbit fits both sets, so they are different objects. The positions were uploaded to the MPC by F. Liao (2026-12-18T09:58:34.740_0000CQaC). The orbit shown in the viewer is a near-circular barycentric orbit that fits the uploaded rows (a soft prior on e picks it from the open family), for display only.

## Corrections
- 2026-12-29: Title and plain-language summary rewritten in shorter, plainer words. The measurements and the orbit are unchanged.
