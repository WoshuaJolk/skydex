---
id: dso0091-kbo-decam-2014-subaru-2016-2019
name: DSO0091
short_description: "Kuiper belt object on a steep orbit: tilt 36°, 40 to 54 au"
claim: Candidate new trans-Neptunian object DSO0091 (H_V about 7.7, about 40.5 au) measured in 13 single exposures on 6 nights, 2014-03-01 to 2019 (three oppositions (2014, 2016, 2019)); a 47.59 au, i about 36 deg (6 DECam rows of 2014 and 7 HSC rows of 2019). Matched to no known or posted object on 2026-12-23; positions submitted to the MPC (2026-12-19T10:05:30.124_0000CQvk), not yet designated.
claim_type: new discovery
status: candidate
kind: trans-neptunian-object
uat:
- Trans-Neptunian objects
- Kuiper belt
- Astrometry
moving: true
discoverer: Frank Liao (@AMongolNamedFrank, ORCID 0009-0006-5192-8716, Independent Researcher)
discovered_date: '2026-12-19'
viewer: solar-orbit
coords:
  ra_deg: 166.040295
  dec_deg: -2.134373
  epoch_mjd: 56717.07998
identifiers:
- DSO0091 (MPC trkSub)
summary_rows:
- label: orbit
  value: a 47.59 au, i about 36 deg (6 DECam rows of 2014 and 7 HSC rows of 2019)
  dim: three oppositions (2014, 2016, 2019)
- label: size
  value: H_V about 7.7
  dim: about 90-190 km for albedo 0.20-0.04 (my estimate)
- label: positions
  value: 13 single exposures on 6 nights, all sent to the MPC
  dim: 2014-03-01 to 2019
- label: vetting
  value: 'independent red team: cleared as a three-opposition object'
  dim: identity checks listed under known_check
viewer_data:
  export_pill: DSO0091 · new KBO candidate · H_V about 7.7 · about 40.5 au
  el:
    a: 47.3496
    e: 0.14861
    i: 36.3948
    node: 177.7961
    peri: 334.381
    M0: 9.7467
    n: 0.00302503
    epoch: 2456717.58078
  obs_jd:
  - 2456717.57998
  - 2456717.68507
  - 2456717.78023
  - 2456718.85381
  - 2456719.65671
  - 2456719.74794
  - 2458544.89042
  - 2458545.00137
  - 2458545.92195
  - 2458545.93539
  - 2458572.97023
  - 2458573.01355
  - 2458573.0269
reproduce:
  command: null
  files:
  - path: findings/code/dso0091-kbo-decam-2014-subaru-2016-2019/candidate91_submit.psv
    label: ADES PSV exactly as uploaded to the MPC
  repo: null
  data_inputs: Legacy Surveys DR11 DECam single exposures and NOIRLab Astro Data Archive images; Gaia DR3; Pan-STARRS1 DR1 for zero points
credit:
  observed_by: DECam programme 2014A-0608 (HiTS) at CTIO (NOIRLab); HSC-SSP (Subaru Telescope, NAOJ)
  measured_by: F. Liao, with Claude (Anthropic)
  found_by: F. Liao, with Claude (Anthropic)
data:
  survey: DECam (W84) and Subaru HSC-SSP (T09)
  release: Legacy Surveys DR11; HSC-SSP PDR3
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
reported_to: MPC, submission 2026-12-19T10:05:30.124_0000CQvk by F. Liao; not yet designated
---

## Plain-language summary
A Kuiper belt object, probably 90 to 190 km across, on an orbit tilted 36°. Only 54 of about 3,300 known objects at similar distances are tilted 35° or more. It moves between about 40 and 54 au from the Sun in about 328 years. Someone else reported it in 2016 without an orbit, so the first sighting may be theirs.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au. Counts of known objects are from the MPC distant-object list of 2026-12-26, using only objects seen in at least two seasons that never come inside 30 au. "Similar distances" means an average distance of 36 to 50 au.

## Introduction
Many archival programmes took long sequences of one field per night. An object at 40 au moves a few arcseconds per hour, so it appears as a short straight track within a night, below the depth of single-night survey catalogues. DSO0091 was found this way and followed to other nights.

## Methods
On each CCD we built signal-to-noise images, kept sources absent from the same spot in exposures taken 1.5 hours or more away, and linked them along straight lines at trans-Neptunian rates within a night. The track was followed to the other nights through its family of bound orbits, and every position was measured on the single exposure against Gaia DR3, with a test that the same spot is empty on other nights. An independent red team remeasured the object from the pixels before the positions went to the MPC. Identity checks used MPChecker, the MPC orbit and observation files with joint orbit fits, the MPC isolated tracklet file, published 2026 catalogues (Giorgi, Huang et al., Cerati) and Skydex entries and open pull requests, rechecked on 2026-12-23.

## Results
DSO0091: 13 positions on 6 nights, 2014-03-01 to 2019 (three oppositions (2014, 2016, 2019)), median g 24.10. A 47.59 au, i about 36 deg (6 DECam rows of 2014 and 7 HSC rows of 2019). Distance about 40.5 au, so H_V about 7.7. The 2014 rows (three nights) fit an unlinked two-night Subaru tracklet in the MPC isolated tracklet file, H345983 (2016 March 7 and 9, reported by someone else); that orbit led to seven HSC-SSP detections in 2019, which fix the orbit even without the tracklet.

## Discussion
The MPC was asked to link H345983; credit may go to that tracklet's reporter. The positions were uploaded to the MPC by F. Liao (2026-12-19T10:05:30.124_0000CQvk). The orbit shown in the viewer is a barycentric two-body fit to the uploaded rows, for display.

## Corrections
- 2026-12-29: Title and plain-language summary rewritten in shorter, plainer words. The measurements and the orbit are unchanged.
