---
id: dso0013-kbo-decam-hits-2014
name: DSO0013
short_description: "Kuiper belt object 35 to 53 au from the Sun, seen for 2 days; orbit not yet known"
claim: Candidate new trans-Neptunian object DSO0013 (H_V 6.3 to 8.1, 35 to 53 au) measured in 8 single exposures on 3 nights, 2014-03-01 to 2014-03-03 (2.3 days); orbit open. Matched to no known or posted object on 2026-12-23; positions submitted to the MPC (2026-12-18T10:53:03.721_0000CQbH), not yet designated.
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
  ra_deg: 150.668433
  dec_deg: -2.458502
  epoch_mjd: 56717.02084
identifiers:
- DSO0013 (MPC trkSub)
summary_rows:
- label: orbit
  value: orbit open
  dim: 2.3 days
- label: size
  value: H_V 6.3 to 8.1
  dim: about 70-370 km for albedo 0.20-0.04 (my estimate)
- label: positions
  value: 8 single exposures on 3 nights, all sent to the MPC
  dim: 2014-03-01 to 2014-03-03
- label: vetting
  value: 'independent red team: holds with caveats (3 nights)'
  dim: identity checks listed under known_check
viewer_data:
  export_pill: DSO0013 · new KBO candidate · H_V 6.3 to 8.1 · 35 to 53 au
  el:
    a: 38.1252
    e: 0.00148
    i: 19.7722
    node: 293.108
    peri: 5.45
    M0: 217.0696
    n: 0.00418684
    epoch: 2456717.52164
  obs_jd:
  - 2456717.52084
  - 2456717.62814
  - 2456717.72366
  - 2456718.70536
  - 2456718.79856
  - 2456719.60393
  - 2456719.69525
  - 2456719.79592
reproduce:
  command: null
  files:
  - path: findings/code/dso0013-kbo-decam-hits-2014/hits2014_batch_submit.psv
    label: ADES PSV exactly as uploaded to the MPC (HiTS batch (DSO0008, 0009, 0010, 0012, 0013); this object is trkSub DSO0013)
  repo: null
  data_inputs: Legacy Surveys DR11 DECam single exposures and NOIRLab Astro Data Archive images; Gaia DR3; Pan-STARRS1 DR1 for zero points
credit:
  observed_by: DECam programme(s) 2014A-0608 at CTIO (NOIRLab); PIs in the archive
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
reported_to: MPC, submission 2026-12-18T10:53:03.721_0000CQbH by F. Liao (HiTS batch (DSO0008, 0009, 0010, 0012, 0013)); not yet designated
---

## Plain-language summary
A Kuiper belt object somewhere between 35 and 53 au from the Sun when it was seen in 2014, and probably 70 to 370 km across. We followed it for 2 days, too short to know how close to the Sun it comes or how long a lap takes. The orbit drawn here is a placeholder.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au.

## Introduction
Many archival programmes took long sequences of one field per night. An object at 40 au moves a few arcseconds per hour, so it appears as a short straight track within a night, below the depth of single-night survey catalogues. DSO0013 was found this way and followed to other nights.

## Methods
On each CCD we built signal-to-noise images, kept sources absent from the same spot in exposures taken 1.5 hours or more away, and linked them along straight lines at trans-Neptunian rates within a night. The track was followed to the other nights through its family of bound orbits, and every position was measured on the single exposure against Gaia DR3, with a test that the same spot is empty on other nights. An independent red team remeasured the object from the pixels before the positions went to the MPC. Identity checks used MPChecker, the MPC orbit and observation files with joint orbit fits, the MPC isolated tracklet file, published 2026 catalogues (Giorgi, Huang et al., Cerati) and Skydex entries and open pull requests, rechecked on 2026-12-23.

## Results
DSO0013: 8 positions on 3 nights, 2014-03-01 to 2014-03-03 (2.3 days), median g 23.92. Orbit open. Distance 35 to 53 au, so H_V 6.3 to 8.1. 

## Discussion
A three-night record; the MPC may file it for later linking. The positions were uploaded to the MPC by F. Liao (2026-12-18T10:53:03.721_0000CQbH) in the HiTS batch (DSO0008, 0009, 0010, 0012, 0013). The orbit shown in the viewer is a near-circular barycentric orbit that fits the uploaded rows (a soft prior on e picks it from the open family), for display only.

## Corrections
- 2026-12-29: Title and plain-language summary rewritten in shorter, plainer words. The measurements and the orbit are unchanged.
