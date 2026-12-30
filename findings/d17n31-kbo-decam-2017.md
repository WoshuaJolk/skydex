---
id: d17n31-kbo-decam-2017
name: D17N31
short_description: "Kuiper belt object on a 305-year orbit, 37 to 54 au, tilt 31° (orbit by Cerati)"
claim: Candidate new trans-Neptunian object D17N31 (H_V 6.9 to 7.3, 41 to 45 au) measured in 19 single exposures on 4 nights, 2017-08-27 to 2017-08-31 (4.1 days); orbit open. Matched to no known or posted object on 2026-12-23; positions submitted to the MPC (2026-12-18T10:52:09.329_0000CQbF), not yet designated.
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
  ra_deg: 315.224782
  dec_deg: -38.917257
  epoch_mjd: 57992.04464
identifiers:
- D17N31 (MPC trkSub)
summary_rows:
- label: orbit
  value: orbit open
  dim: 4.1 days
- label: size
  value: H_V 6.9 to 7.3
  dim: about 100-280 km for albedo 0.20-0.04 (my estimate)
- label: positions
  value: 19 single exposures on 4 nights, all sent to the MPC
  dim: 2017-08-27 to 2017-08-31
- label: vetting
  value: 'independent red team: holds'
  dim: identity checks listed under known_check
viewer_data:
  export_pill: D17N31 · new KBO candidate · H_V 6.9 to 7.3 · 41 to 45 au
  el:
    a: 44.4755
    e: 0.01504
    i: 31.0712
    node: 88.383
    peri: 218.993
    M0: 3.8211
    n: 0.00332294
    epoch: 2457992.54544
  obs_jd:
  - 2457992.54464
  - 2457992.58411
  - 2457992.63149
  - 2457992.67931
  - 2457992.72355
  - 2457993.53069
  - 2457993.57138
  - 2457993.61789
  - 2457993.66264
  - 2457993.70386
  - 2457993.7433
  - 2457994.54572
  - 2457994.58523
  - 2457994.62615
  - 2457994.66642
  - 2457994.70602
  - 2457996.53158
  - 2457996.57135
  - 2457996.61106
reproduce:
  command: null
  files:
  - path: findings/code/d17n31-kbo-decam-2017/decam2017_batch_submit.psv
    label: ADES PSV exactly as uploaded to the MPC (decam2017 batch (D17N31, D17S13, D17N11); this object is trkSub D17N31)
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
A Kuiper belt object, probably 100 to 280 km across. We followed it for 4 days in 2017, too short for an orbit of our own. G. Cerati’s catalogue lists the same object as GCT0650 and gives a two-year orbit: 36.7 to 54.0 au from the Sun, tilted 31°, about 305 years per lap. The orbit drawn here is a placeholder from our 4 days.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au.

## Introduction
Many archival programmes took long sequences of one field per night. An object at 40 au moves a few arcseconds per hour, so it appears as a short straight track within a night, below the depth of single-night survey catalogues. D17N31 was found this way and followed to other nights.

## Methods
On each CCD we built signal-to-noise images, kept sources absent from the same spot in exposures taken 1.5 hours or more away, and linked them along straight lines at trans-Neptunian rates within a night. The track was followed to the other nights through its family of bound orbits, and every position was measured on the single exposure against Gaia DR3, with a test that the same spot is empty on other nights. An independent red team remeasured the object from the pixels before the positions went to the MPC. Identity checks used MPChecker, the MPC orbit and observation files with joint orbit fits, the MPC isolated tracklet file, published 2026 catalogues (Giorgi, Huang et al., Cerati) and Skydex entries and open pull requests, rechecked on 2026-12-23.

## Results
D17N31: 19 positions on 4 nights, 2017-08-27 to 2017-08-31 (4.1 days). Orbit open. Distance 41 to 45 au, so H_V 6.9 to 7.3. 

## Discussion
Giorgi (2026) lists some of these detections inside an unnamed link (NSC0418) without claiming an object. A later check found the object on three more nights (2017 June and July), which extend the arc to 88 days (a about 45.6 au, i about 31 deg); those rows are a separate follow-up and not in this file. The positions were uploaded to the MPC by F. Liao (2026-12-18T10:52:09.329_0000CQbF) in the decam2017 batch (D17N31, D17S13, D17N11). The orbit shown in the viewer is a near-circular barycentric orbit that fits the uploaded rows (a soft prior on e picks it from the open family), for display only.

## Corrections
- 2026-12-29: Title and plain-language summary rewritten in shorter, plainer words. The measurements and the orbit are unchanged. Added the orbit that G. Cerati published for the same object (GCT0650).
