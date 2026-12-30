---
id: d17s13-kbo-decam-2017
name: D17S13
short_description: "Kuiper belt object 33 to 44 au from the Sun, seen for 2 days; orbit not yet known"
claim: Candidate new trans-Neptunian object D17S13 (H_V 7.5 to 8.8, 33 to 44 au) measured in 15 single exposures on 3 nights, 2017-08-27 to 2017-08-29 (2.2 days); orbit open. Matched to no known or posted object on 2026-12-23; positions submitted to the MPC (2026-12-18T10:52:09.329_0000CQbF), not yet designated.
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
  ra_deg: 311.357191
  dec_deg: -35.788367
  epoch_mjd: 57992.07672
identifiers:
- D17S13 (MPC trkSub)
summary_rows:
- label: orbit
  value: orbit open
  dim: 2.2 days
- label: size
  value: H_V 7.5 to 8.8
  dim: about 50-210 km for albedo 0.20-0.04 (my estimate)
- label: positions
  value: 15 single exposures on 3 nights, all sent to the MPC
  dim: 2017-08-27 to 2017-08-29
- label: vetting
  value: 'independent red team: holds with caveats (3 nights)'
  dim: identity checks listed under known_check
viewer_data:
  export_pill: D17S13 · new KBO candidate · H_V 7.5 to 8.8 · 33 to 44 au
  el:
    a: 36.594
    e: 0.00157
    i: 20.5311
    node: 358.2364
    peri: 294.114
    M0: 10.7735
    n: 0.00445235
    epoch: 2457992.57752
  obs_jd:
  - 2457992.57672
  - 2457992.62152
  - 2457992.67193
  - 2457992.71616
  - 2457993.52331
  - 2457993.5639
  - 2457993.60801
  - 2457993.65474
  - 2457993.69646
  - 2457993.73591
  - 2457994.53834
  - 2457994.57774
  - 2457994.65904
  - 2457994.69863
  - 2457994.73815
reproduce:
  command: null
  files:
  - path: findings/code/d17s13-kbo-decam-2017/decam2017_batch_submit.psv
    label: ADES PSV exactly as uploaded to the MPC (decam2017 batch (D17N31, D17S13, D17N11); this object is trkSub D17S13)
  repo: null
  data_inputs: Legacy Surveys DR11 DECam single exposures and NOIRLab Astro Data Archive images; Gaia DR3; Pan-STARRS1 DR1 for zero points
credit:
  observed_by: DECam programme(s) 2017B-0907, 2017B-0253 at CTIO (NOIRLab); PIs in the archive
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
reported_to: MPC, submission 2026-12-18T10:52:09.329_0000CQbF by F. Liao (decam2017 batch (D17N31, D17S13, D17N11)); not yet designated
---

## Plain-language summary
A Kuiper belt object somewhere between 33 and 44 au from the Sun when it was seen in 2017, and probably 50 to 210 km across. We followed it for 2 days, too short to know how close to the Sun it comes or how long a lap takes. The orbit drawn here is a placeholder.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au.

## Introduction
Many archival programmes took long sequences of one field per night. An object at 40 au moves a few arcseconds per hour, so it appears as a short straight track within a night, below the depth of single-night survey catalogues. D17S13 was found this way and followed to other nights.

## Methods
On each CCD we built signal-to-noise images, kept sources absent from the same spot in exposures taken 1.5 hours or more away, and linked them along straight lines at trans-Neptunian rates within a night. The track was followed to the other nights through its family of bound orbits, and every position was measured on the single exposure against Gaia DR3, with a test that the same spot is empty on other nights. An independent red team remeasured the object from the pixels before the positions went to the MPC. Identity checks used MPChecker, the MPC orbit and observation files with joint orbit fits, the MPC isolated tracklet file, published 2026 catalogues (Giorgi, Huang et al., Cerati) and Skydex entries and open pull requests, rechecked on 2026-12-23.

## Results
D17S13: 15 positions on 3 nights, 2017-08-27 to 2017-08-29 (2.2 days). Orbit open. Distance 33 to 44 au, so H_V 7.5 to 8.8. 

## Discussion
A three-night record; the MPC may file it for later linking. The positions were uploaded to the MPC by F. Liao (2026-12-18T10:52:09.329_0000CQbF) in the decam2017 batch (D17N31, D17S13, D17N11). The orbit shown in the viewer is a near-circular barycentric orbit that fits the uploaded rows (a soft prior on e picks it from the open family), for display only.

## Corrections
- 2026-12-29: Title and plain-language summary rewritten in shorter, plainer words. The measurements and the orbit are unchanged.
