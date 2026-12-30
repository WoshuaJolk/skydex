---
id: dso0087-kbo-decam-hits-2014
name: DSO0087
short_description: "Kuiper belt object 32 to 48 au from the Sun, seen for 4 days; orbit not yet known"
claim: Candidate new trans-Neptunian object DSO0087 (H_V 6.5 to 8.3, 32 to 48 au (bound orbits)) measured in 18 single exposures on 5 nights, 2014-03-01 to 2014-03-05 (4 days); orbit open (4-day arc). Matched to no known or posted object on 2026-12-23; positions submitted to the MPC (2026-12-19T10:24:54.615_0000CQvu), not yet designated.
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
  ra_deg: 170.668217
  dec_deg: -2.063698
  epoch_mjd: 56717.20405
identifiers:
- DSO0087 (MPC trkSub)
summary_rows:
- label: orbit
  value: orbit open (4-day arc)
  dim: 4 days
- label: size
  value: H_V 6.5 to 8.3
  dim: about 70-330 km for albedo 0.20-0.04 (my estimate)
- label: positions
  value: 18 single exposures on 5 nights, all sent to the MPC
  dim: 2014-03-01 to 2014-03-05
- label: vetting
  value: 'independent red team: real, holds on five nights'
  dim: identity checks listed under known_check
viewer_data:
  export_pill: DSO0087 · new KBO candidate · H_V 6.5 to 8.3 · 32 to 48 au (bound orbits)
  el:
    a: 33.4869
    e: 0.01127
    i: 9.9879
    node: 204.6013
    peri: 165.487
    M0: 160.9962
    n: 0.00508617
    epoch: 2456717.70485
  obs_jd:
  - 2456717.70405
  - 2456717.7991
  - 2456717.88938
  - 2456718.59273
  - 2456718.68507
  - 2456718.77557
  - 2456719.58253
  - 2456719.87789
  - 2456720.58372
  - 2456720.67731
  - 2456720.76791
  - 2456720.87188
  - 2456720.89386
  - 2456720.89604
  - 2456721.58138
  - 2456721.69133
  - 2456721.78463
  - 2456721.87916
reproduce:
  command: null
  files:
  - path: findings/code/dso0087-kbo-decam-hits-2014/candidate87_submit.psv
    label: ADES PSV exactly as uploaded to the MPC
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
reported_to: MPC, submission 2026-12-19T10:24:54.615_0000CQvu by F. Liao; not yet designated
---

## Plain-language summary
A Kuiper belt object somewhere between 32 and 48 au from the Sun when it was seen in 2014, and probably 70 to 330 km across. We followed it for 4 days, too short to know how close to the Sun it comes or how long a lap takes. The orbit drawn here is a placeholder.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au.

## Introduction
Many archival programmes took long sequences of one field per night. An object at 40 au moves a few arcseconds per hour, so it appears as a short straight track within a night, below the depth of single-night survey catalogues. DSO0087 was found this way and followed to other nights.

## Methods
On each CCD we built signal-to-noise images, kept sources absent from the same spot in exposures taken 1.5 hours or more away, and linked them along straight lines at trans-Neptunian rates within a night. The track was followed to the other nights through its family of bound orbits, and every position was measured on the single exposure against Gaia DR3, with a test that the same spot is empty on other nights. An independent red team remeasured the object from the pixels before the positions went to the MPC. Identity checks used MPChecker, the MPC orbit and observation files with joint orbit fits, the MPC isolated tracklet file, published 2026 catalogues (Giorgi, Huang et al., Cerati) and Skydex entries and open pull requests, rechecked on 2026-12-23.

## Results
DSO0087: 18 positions on 5 nights, 2014-03-01 to 2014-03-05 (4 days), median g 23.71. Orbit open (4-day arc). Distance 32 to 48 au (bound orbits), so H_V 6.5 to 8.3. Found in a rerun of the HiTS fields with a corrected detection cut (2026-12-19).

## Discussion
A five-night record of one apparition; the MPC may file it for later linking. Giorgi (2026) lists seven of these detections inside an unnamed five-year link (NSC0632); our image test of that link's other years shows it is false, and those years are not this object. The positions were uploaded to the MPC by F. Liao (2026-12-19T10:24:54.615_0000CQvu). The orbit shown in the viewer is a near-circular barycentric orbit that fits the uploaded rows (a soft prior on e picks it from the open family), for display only.

## Corrections
- 2026-12-29: Title and plain-language summary rewritten in shorter, plainer words. The measurements and the orbit are unchanged.
