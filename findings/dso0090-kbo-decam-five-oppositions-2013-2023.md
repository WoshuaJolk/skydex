---
id: dso0090-kbo-decam-five-oppositions-2013-2023
name: DSO0090
short_description: "Kuiper belt object on a 274-year orbit, 40 to 44 au, tilt 26°, tracked for almost ten years"
claim: Candidate new trans-Neptunian object DSO0090 (H_V about 7.2, 43.7 au) measured in 26 single exposures on 17 nights, 2013-05-07 to 2023-01-05 (five oppositions, about 10 years); a 42.158 au, e 0.055, i 26.10 deg (N-body fit, rms 0.10 arcsec over 3,582 days with tracklet S002892). Matched to no known or posted object on 2026-12-23; positions submitted to the MPC (2026-12-19T10:07:04.198_0000CQvl), not yet designated.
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
  ra_deg: 166.798252
  dec_deg: -1.282035
  epoch_mjd: 56419.9784
identifiers:
- DSO0090 (MPC trkSub)
summary_rows:
- label: orbit
  value: a 42.158 au, e 0.055, i 26.10 deg (N-body fit, rms 0.10 arcsec over 3,582 days with tracklet S002892)
  dim: five oppositions, about 10 years
- label: size
  value: H_V about 7.2
  dim: about 110-240 km for albedo 0.20-0.04 (my estimate)
- label: positions
  value: 26 single exposures on 17 nights, all sent to the MPC
  dim: 2013-05-07 to 2023-01-05
- label: vetting
  value: 'independent red team: cleared as a five-opposition object (strongest of the HiTS finds)'
  dim: identity checks listed under known_check
viewer_data:
  export_pill: DSO0090 · new KBO candidate · H_V about 7.2 · 43.7 au
  el:
    a: 42.0107
    e: 0.05906
    i: 26.1483
    node: 336.4697
    peri: 330.843
    M0: 228.435
    n: 0.00361964
    epoch: 2456420.4792
  obs_jd:
  - 2456420.4784
  - 2456420.49902
  - 2456421.5054
  - 2456717.59176
  - 2456717.69696
  - 2456718.86487
  - 2456719.57597
  - 2456719.76801
  - 2456719.87119
  - 2456720.67072
  - 2456720.76135
  - 2456720.86529
  - 2456720.88727
  - 2456721.68471
  - 2456721.77805
  - 2456721.87254
  - 2457762.80515
  - 2457816.70724
  - 2458904.78265
  - 2458904.80819
  - 2458905.76962
  - 2458905.79517
  - 2458907.75416
  - 2458907.75692
  - 2458913.76316
  - 2459949.81503
reproduce:
  command: null
  files:
  - path: findings/code/dso0090-kbo-decam-five-oppositions-2013-2023/candidate90_submit.psv
    label: ADES PSV exactly as uploaded to the MPC
  repo: null
  data_inputs: Legacy Surveys DR11 DECam single exposures and NOIRLab Astro Data Archive images; Gaia DR3; Pan-STARRS1 DR1 for zero points
credit:
  observed_by: DECam programmes 2013A-0455, 2014A-0608 (HiTS), 2020A-0402, DECaLS and DELVE at CTIO (NOIRLab)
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
reported_to: MPC, submission 2026-12-19T10:07:04.198_0000CQvl by F. Liao; not yet designated
---

## Plain-language summary
A Kuiper belt object, probably 110 to 240 km across. It is one of our best-measured finds, with 26 images over almost ten years. It moves between about 40 and 44 au from the Sun, tilted 26°, in about 274 years.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au.

## Introduction
Many archival programmes took long sequences of one field per night. An object at 40 au moves a few arcseconds per hour, so it appears as a short straight track within a night, below the depth of single-night survey catalogues. DSO0090 was found this way and followed to other nights.

## Methods
On each CCD we built signal-to-noise images, kept sources absent from the same spot in exposures taken 1.5 hours or more away, and linked them along straight lines at trans-Neptunian rates within a night. The track was followed to the other nights through its family of bound orbits, and every position was measured on the single exposure against Gaia DR3, with a test that the same spot is empty on other nights. An independent red team remeasured the object from the pixels before the positions went to the MPC. Identity checks used MPChecker, the MPC orbit and observation files with joint orbit fits, the MPC isolated tracklet file, published 2026 catalogues (Giorgi, Huang et al., Cerati) and Skydex entries and open pull requests, rechecked on 2026-12-23.

## Results
DSO0090: 26 positions on 17 nights, 2013-05-07 to 2023-01-05 (five oppositions, about 10 years), median g 23.82, r 23.44, i 23.07. A 42.158 au, e 0.055, i 26.10 deg (N-body fit, rms 0.10 arcsec over 3,582 days with tracklet S002892). Distance 43.7 au, so H_V about 7.2. Found on five nights of HiTS 2014; its orbit passes through an unlinked MPC isolated tracklet, S002892 (2013 March 16, reported by someone else), and then predicted DECam images of 2013 May, 2017, 2020 and 2023, each place predicted before the image was looked at.

## Discussion
The MPC was asked to link S002892; credit may go to that tracklet's reporter. The 2017 and 2023 oppositions rest on single exposures (S/N 7.6, 7.1 and 5.6). The positions were uploaded to the MPC by F. Liao (2026-12-19T10:07:04.198_0000CQvl). The orbit shown in the viewer is a barycentric two-body fit to the uploaded rows, for display.

## Corrections
- 2026-12-29: Title and plain-language summary rewritten in shorter, plainer words. The measurements and the orbit are unchanged.
