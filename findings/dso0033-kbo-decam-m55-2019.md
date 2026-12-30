---
id: dso0033-kbo-decam-m55-2019
name: DSO0033
short_description: "Kuiper belt object 36 to 54 au from the Sun, seen for 1 day; orbit not yet known"
claim: Candidate new trans-Neptunian object DSO0033 (H_V 7.2 to 8.2, 36 to 54 au (bound orbits)) measured in 10 single exposures on 2 nights, 2019-08-05/06 and 2019-08-06/07 UT (1.0 day); orbit open (24-hour arc). Matched to no known or posted object on 2026-12-23; positions submitted to the MPC (2026-12-18T21:17:43.827_0000CQky), not yet designated.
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
  ra_deg: 295.049387
  dec_deg: -30.730716
  epoch_mjd: 58700.9782
identifiers:
- DSO0033 (MPC trkSub)
summary_rows:
- label: orbit
  value: orbit open (24-hour arc)
  dim: 1.0 day
- label: size
  value: H_V 7.2 to 8.2
  dim: about 70-240 km for albedo 0.20-0.04 (my estimate)
- label: positions
  value: 10 single exposures on 2 nights, all sent to the MPC
  dim: 2019-08-05/06 and 2019-08-06/07 UT
- label: vetting
  value: 'independent red team: real and new, a clean two-night record'
  dim: identity checks listed under known_check
viewer_data:
  export_pill: DSO0033 · new KBO candidate · H_V 7.2 to 8.2 · 36 to 54 au (bound orbits)
  el:
    a: 39.5426
    e: 0.00034
    i: 32.7133
    node: 98.0029
    peri: 194.293
    M0: 2.4113
    n: 0.00396375
    epoch: 2458701.47901
  obs_jd:
  - 2458701.4782
  - 2458701.48548
  - 2458701.49276
  - 2458701.50006
  - 2458701.50734
  - 2458701.51463
  - 2458701.52192
  - 2458701.52919
  - 2458702.48437
  - 2458702.49165
reproduce:
  command: null
  files:
  - path: findings/code/dso0033-kbo-decam-m55-2019/candidate33_submit.psv
    label: ADES PSV exactly as uploaded to the MPC
  repo: null
  data_inputs: Legacy Surveys DR11 DECam single exposures and NOIRLab Astro Data Archive images; Gaia DR3; Pan-STARRS1 DR1 for zero points
credit:
  observed_by: DECam programme(s) 2019B-1003 at CTIO (NOIRLab); PIs in the archive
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
reported_to: MPC, submission 2026-12-18T21:17:43.827_0000CQky by F. Liao; not yet designated
---

## Plain-language summary
A Kuiper belt object somewhere between 36 and 54 au from the Sun when it was seen in 2019, and probably 70 to 240 km across. We followed it for 1 day, too short to know how close to the Sun it comes or how long a lap takes. The orbit drawn here is a placeholder.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au.

## Introduction
Many archival programmes took long sequences of one field per night. An object at 40 au moves a few arcseconds per hour, so it appears as a short straight track within a night, below the depth of single-night survey catalogues. DSO0033 was found this way and followed to other nights.

## Methods
A two-night search linked detections across the two nights of 600 s g and r exposures, then each position was measured on the single exposure against Gaia DR3, with a test that the spot is empty on the other night. An independent red team remeasured the object before the positions went to the MPC. Identity checks used MPChecker, the MPC orbit and observation files with joint orbit fits, the MPC isolated tracklet file, published 2026 catalogues (Giorgi, Huang et al., Cerati) and Skydex entries and open pull requests, rechecked on 2026-12-23.

## Results
DSO0033: 10 positions on 2 nights, 2019-08-05/06 and 2019-08-06/07 UT (1.0 day), median g 23.83, r 23.34. Orbit open (24-hour arc). Distance 36 to 54 au (bound orbits), so H_V 7.2 to 8.2. Both nights fit one orbit with rms 0.04 arcsec; within the first night it moves 3.1 arcsec/h and between the nights 3.0 arcsec/h in the same direction.

## Discussion
The arc is 24 hours, so the MPC may not designate it. Other groups have reported objects from these exposures (2019 PK99, PL99, PS99, PU99); our positions of those agree with theirs, and this one is not among them. The positions were uploaded to the MPC by F. Liao (2026-12-18T21:17:43.827_0000CQky). The orbit shown in the viewer is a near-circular barycentric orbit that fits the uploaded rows (a soft prior on e picks it from the open family), for display only.

## Corrections
- 2026-12-29: Title and plain-language summary rewritten in shorter, plainer words. The measurements and the orbit are unchanged.
