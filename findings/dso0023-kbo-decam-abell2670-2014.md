---
id: dso0023-kbo-decam-abell2670-2014
name: DSO0023
short_description: "Kuiper belt object probably 38 to 40 au from the Sun, seen for 2 days; orbit not yet known"
claim: Candidate new trans-Neptunian object DSO0023 (H_V about 7.8, 38 to 40 au if e < 0.25) measured in 29 single exposures on 3 nights, 2014-08-20 to 2014-08-22 (2.0 days); orbit open (2-day arc). Matched to no known or posted object on 2026-12-23; positions submitted to the MPC (2026-12-18T10:27:39.103_0000CQaj), not yet designated.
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
  ra_deg: 358.949413
  dec_deg: -10.245822
  epoch_mjd: 56889.11677
identifiers:
- DSO0023 (MPC trkSub)
summary_rows:
- label: orbit
  value: orbit open (2-day arc)
  dim: 2.0 days
- label: size
  value: H_V about 7.8
  dim: about 80-180 km for albedo 0.20-0.04 (my estimate)
- label: positions
  value: 29 single exposures on 3 nights, all sent to the MPC
  dim: 2014-08-20 to 2014-08-22
- label: vetting
  value: 'independent red team: real, holds as a three-night record'
  dim: identity checks listed under known_check
viewer_data:
  export_pill: DSO0023 · new KBO candidate · H_V about 7.8 · 38 to 40 au if e < 0.25
  el:
    a: 39.1943
    e: 0.00141
    i: 11.9712
    node: 127.5299
    peri: 221.556
    M0: 5.7483
    n: 0.0040167
    epoch: 2456889.61757
  obs_jd:
  - 2456889.61677
  - 2456889.62057
  - 2456889.62437
  - 2456889.62815
  - 2456889.63194
  - 2456889.63573
  - 2456889.63952
  - 2456889.64711
  - 2456889.65091
  - 2456889.65469
  - 2456889.6585
  - 2456889.6623
  - 2456889.6661
  - 2456890.62795
  - 2456890.63175
  - 2456890.63554
  - 2456890.63934
  - 2456890.64314
  - 2456890.64693
  - 2456890.65072
  - 2456890.65451
  - 2456890.6583
  - 2456890.66211
  - 2456890.66589
  - 2456891.60413
  - 2456891.60917
  - 2456891.61298
  - 2456891.61788
  - 2456891.62547
reproduce:
  command: null
  files:
  - path: findings/code/dso0023-kbo-decam-abell2670-2014/candidate23_submit.psv
    label: ADES PSV exactly as uploaded to the MPC
  repo: null
  data_inputs: Legacy Surveys DR11 DECam single exposures and NOIRLab Astro Data Archive images; Gaia DR3; Pan-STARRS1 DR1 for zero points
credit:
  observed_by: DECam programme(s) 2014B-0608 at CTIO (NOIRLab); PIs in the archive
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
reported_to: MPC, submission 2026-12-18T10:27:39.103_0000CQaj by F. Liao; not yet designated
---

## Plain-language summary
A Kuiper belt object probably 38 to 40 au from the Sun when it was seen in 2014, and probably 80 to 180 km across. We followed it for 2 days, too short to know how close to the Sun it comes or how long a lap takes. The orbit drawn here is a placeholder.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au.

## Introduction
Many archival programmes took long sequences of one field per night. An object at 40 au moves a few arcseconds per hour, so it appears as a short straight track within a night, below the depth of single-night survey catalogues. DSO0023 was found this way and followed to other nights.

## Methods
On each CCD we built signal-to-noise images, kept sources absent from the same spot in exposures taken 1.5 hours or more away, and linked them along straight lines at trans-Neptunian rates within a night. The track was followed to the other nights through its family of bound orbits, and every position was measured on the single exposure against Gaia DR3, with a test that the same spot is empty on other nights. An independent red team remeasured the object from the pixels before the positions went to the MPC. Identity checks used MPChecker, the MPC orbit and observation files with joint orbit fits, the MPC isolated tracklet file, published 2026 catalogues (Giorgi, Huang et al., Cerati) and Skydex entries and open pull requests, rechecked on 2026-12-23.

## Results
DSO0023: 29 positions on 3 nights, 2014-08-20 to 2014-08-22 (2.0 days), median r 23.38. Orbit open (2-day arc). Distance 38 to 40 au if e < 0.25, so H_V about 7.8. 

## Discussion
A three-night record: the distance rests on a low-eccentricity assumption, and the MPC may file it for later linking. DSO0024 was found in the same field. The positions were uploaded to the MPC by F. Liao (2026-12-18T10:27:39.103_0000CQaj). The orbit shown in the viewer is a near-circular barycentric orbit that fits the uploaded rows (a soft prior on e picks it from the open family), for display only.

## Corrections
- 2026-12-29: Title and plain-language summary rewritten in shorter, plainer words. The measurements and the orbit are unchanged.
