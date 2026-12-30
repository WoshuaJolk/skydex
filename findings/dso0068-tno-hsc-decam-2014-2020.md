---
id: dso0068-tno-hsc-decam-2014-2020
name: DSO0068
short_description: "Kuiper belt object on a 286-year orbit, 38 to 49 au, tilt 25°"
claim: Candidate new trans-Neptunian object DSO0068 (H_V 7.8 to 7.9, 42.6 au) measured in 14 single exposures on 7 nights, 2014-03-03 to 2020-01-30 (5.9 years (three oppositions with tracklet Gqxj1J3)); a 43.36 au, e 0.121, i 24.66 deg (all rows plus MPC tracklet Gqxj1J3). Matched to no known or posted object on 2026-12-23; positions submitted to the MPC (2026-12-19T10:15:18.653_0000CQvp), not yet designated.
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
  ra_deg: 170.065039
  dec_deg: 2.204575
  epoch_mjd: 58821.5567
identifiers:
- DSO0068 (MPC trkSub)
summary_rows:
- label: orbit
  value: a 43.36 au, e 0.121, i 24.66 deg (all rows plus MPC tracklet Gqxj1J3)
  dim: 5.9 years (three oppositions with tracklet Gqxj1J3)
- label: size
  value: H_V 7.8 to 7.9
  dim: about 80-180 km for albedo 0.20-0.04 (my estimate)
- label: positions
  value: 14 single exposures on 7 nights, all sent to the MPC
  dim: 2014-03-03 to 2020-01-30
- label: vetting
  value: 'independent red team: cleared (link sound; false-link chance about 1e-4)'
  dim: identity checks listed under known_check
viewer_data:
  export_pill: DSO0068 · new KBO candidate · H_V 7.8 to 7.9 · 42.6 au
  el:
    a: 43.4002
    e: 0.11814
    i: 24.6377
    node: 172.859
    peri: 83.353
    M0: 285.5104
    n: 0.00344721
    epoch: 2458822.0575
  obs_jd:
  - 2458822.0567
  - 2458822.0926
  - 2458851.07955
  - 2458851.10667
  - 2458852.0492
  - 2458852.07243
  - 2458852.10659
  - 2458852.11319
  - 2458868.99218
  - 2458870.99905
  - 2458879.02689
  - 2458879.08148
  - 2456719.64351
  - 2456719.73475
reproduce:
  command: null
  files:
  - path: findings/code/dso0068-tno-hsc-decam-2014-2020/candidate68_submit.psv
    label: ADES PSV exactly as uploaded to the MPC
  repo: null
  data_inputs: Legacy Surveys DR11 DECam single exposures and NOIRLab Astro Data Archive images; Gaia DR3; Pan-STARRS1 DR1 for zero points
credit:
  observed_by: HSC-SSP (Subaru Telescope, NAOJ); DECam programme 2014A-0608 (HiTS) at CTIO (NOIRLab)
  measured_by: F. Liao, with Claude (Anthropic)
  found_by: F. Liao, with Claude (Anthropic)
data:
  survey: Subaru HSC-SSP (T09) and DECam (W84)
  release: HSC-SSP PDR3; Legacy Surveys DR11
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
reported_to: MPC, submission 2026-12-19T10:15:18.653_0000CQvp by F. Liao; not yet designated
---

## Plain-language summary
A Kuiper belt object, probably 80 to 180 km across. The orbit comes from combining DECam images of 2014 with Subaru images of 2019 and 2020. It moves between 38 and 49 au from the Sun, tilted 25°, in about 286 years. Two 2017 sightings that someone else sent to the MPC are the same object, so credit may be shared.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au.

## Introduction
Many archival programmes took long sequences of one field per night. An object at 40 au moves a few arcseconds per hour, so it appears as a short straight track within a night, below the depth of single-night survey catalogues. DSO0068 was found this way and followed to other nights.

## Methods
We searched single HSC-SSP visits for slow movers, linked them across nights, and took each position from the HSC pipeline single-visit catalogue (checked against Gaia DR3). The orbit was compared with every line of the MPC isolated tracklet file and then led to DECam exposures of 2014, measured on Gaia DR3 with an empty-spot test. An independent red team checked the link, including a shifted-copy trials test, before it went to the MPC. Identity checks used MPChecker, the MPC orbit and observation files with joint orbit fits, the MPC isolated tracklet file, published 2026 catalogues (Giorgi, Huang et al., Cerati) and Skydex entries and open pull requests, rechecked on 2026-12-23.

## Results
DSO0068: 14 positions on 7 nights, 2014-03-03 to 2020-01-30 (5.9 years (three oppositions with tracklet Gqxj1J3)), median r about 24.0. A 43.36 au, e 0.121, i 24.66 deg (all rows plus MPC tracklet Gqxj1J3). Distance 42.6 au, so H_V 7.8 to 7.9. 12 HSC single visits on 6 nights (2019-12-04 to 2020-01-30) fit one orbit with rms 0.03 arcsec; that orbit passes through an unlinked MPC isolated tracklet, Gqxj1J3 (DECam, 2017 March 25 and 26, reported by someone else), and predicted two HiTS exposures of 2014 March 3 where the object lies within 1 arcsec.

## Discussion
The MPC Helpdesk was asked to link Gqxj1J3, and the discovery may be credited to whoever reported that tracklet. Its 2014 rows are faint (S/N 6.7 and 6.6). The positions were uploaded to the MPC by F. Liao (2026-12-19T10:15:18.653_0000CQvp). The orbit shown in the viewer is a barycentric two-body fit to the uploaded rows, for display.

## Corrections
- 2026-12-29: Title and plain-language summary rewritten in shorter, plainer words. The measurements and the orbit are unchanged.
