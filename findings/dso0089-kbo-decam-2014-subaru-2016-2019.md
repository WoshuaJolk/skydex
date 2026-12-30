---
id: dso0089-kbo-decam-2014-subaru-2016-2019
name: DSO0089
short_description: "Kuiper belt object on a nearly circular orbit about 47 au from the Sun, tilt 6°"
claim: Candidate new trans-Neptunian object DSO0089 (H_V 6.8 to 7.0, about 47.8 au) measured in 9 single exposures on 5 nights, 2014-03-01 to 2019 (one HSC row) (three oppositions with tracklet H345989); a about 47.1 au, i about 6.1 deg (with MPC tracklet H345989). Matched to no known or posted object on 2026-12-23; positions submitted to the MPC (2026-12-19T10:19:17.446_0000CQvr), not yet designated.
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
  ra_deg: 167.039173
  dec_deg: -0.619315
  epoch_mjd: 56717.28965
identifiers:
- DSO0089 (MPC trkSub)
summary_rows:
- label: orbit
  value: a about 47.1 au, i about 6.1 deg (with MPC tracklet H345989)
  dim: three oppositions with tracklet H345989
- label: size
  value: H_V 6.8 to 7.0
  dim: about 120-290 km for albedo 0.20-0.04 (my estimate)
- label: positions
  value: 9 single exposures on 5 nights, all sent to the MPC
  dim: 2014-03-01 to 2019 (one HSC row)
- label: vetting
  value: 'independent red team: cleared as a three-opposition object'
  dim: identity checks listed under known_check
viewer_data:
  export_pill: DSO0089 · new KBO candidate · H_V 6.8 to 7.0 · about 47.8 au
  el:
    a: 47.0046
    e: 0.0159
    i: 6.0936
    node: 234.2081
    peri: 128.017
    M0: 165.3608
    n: 0.0030584
    epoch: 2456717.79045
  obs_jd:
  - 2456717.78965
  - 2456719.66552
  - 2456719.76583
  - 2456719.86898
  - 2456720.66852
  - 2456720.75917
  - 2456720.86296
  - 2456721.67731
  - 2458572.99752
reproduce:
  command: null
  files:
  - path: findings/code/dso0089-kbo-decam-2014-subaru-2016-2019/candidate89_submit.psv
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
reported_to: MPC, submission 2026-12-19T10:19:17.446_0000CQvr by F. Liao; not yet designated
---

## Plain-language summary
A Kuiper belt object, probably 120 to 290 km across, near the outer edge of the main belt. Its orbit is nearly circular at about 47 au from the Sun, tilted 6°, and takes about 323 years. The orbit depends on two 2016 sightings that someone else reported, and our own 2014 detections are faint. It is the least certain of our multi-year finds.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au.

## Introduction
Many archival programmes took long sequences of one field per night. An object at 40 au moves a few arcseconds per hour, so it appears as a short straight track within a night, below the depth of single-night survey catalogues. DSO0089 was found this way and followed to other nights.

## Methods
On each CCD we built signal-to-noise images, kept sources absent from the same spot in exposures taken 1.5 hours or more away, and linked them along straight lines at trans-Neptunian rates within a night. The track was followed to the other nights through its family of bound orbits, and every position was measured on the single exposure against Gaia DR3, with a test that the same spot is empty on other nights. An independent red team remeasured the object from the pixels before the positions went to the MPC. Identity checks used MPChecker, the MPC orbit and observation files with joint orbit fits, the MPC isolated tracklet file, published 2026 catalogues (Giorgi, Huang et al., Cerati) and Skydex entries and open pull requests, rechecked on 2026-12-23.

## Results
DSO0089: 9 positions on 5 nights, 2014-03-01 to 2019 (one HSC row) (three oppositions with tracklet H345989), median g 23.97. A about 47.1 au, i about 6.1 deg (with MPC tracklet H345989). Distance about 47.8 au, so H_V 6.8 to 7.0. The 2014 rows (four nights, S/N 5.3 to 6.7) fit an unlinked two-night Subaru tracklet in the MPC isolated tracklet file, H345989 (2016 March 7 and 9, reported by someone else), and that orbit predicted one HSC-SSP detection in 2019.

## Discussion
The orbit rests on tracklet H345989; without it the 2019 row leaves the orbit open. The MPC was asked to link it, and credit may go to that tracklet's reporter. This is the weakest of our multi-opposition records (faint 2014 rows). The positions were uploaded to the MPC by F. Liao (2026-12-19T10:19:17.446_0000CQvr). The orbit shown in the viewer is a near-circular barycentric orbit that fits the uploaded rows (a soft prior on e picks it from the open family), for display only.

## Corrections
- 2026-12-29: Title and plain-language summary rewritten in shorter, plainer words. The measurements and the orbit are unchanged.
