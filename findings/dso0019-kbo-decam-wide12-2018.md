---
id: dso0019-kbo-decam-wide12-2018
name: DSO0019
short_description: "Kuiper belt object 43 to 57 au from the Sun, seen for 5 days; orbit not yet known"
claim: Candidate new trans-Neptunian object DSO0019 (H_V 6.0 to 7.5, 43 to 57 au (bound orbits)) measured in 24 single exposures on 6 nights, 2018-03-06 to 2018-03-11 (4.9 days); orbit open (5-day arc). Matched to no known or posted object on 2026-12-23; positions submitted to the MPC (2026-12-18T10:14:00.183_0000CQaW), not yet designated.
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
  ra_deg: 180.892118
  dec_deg: -0.76863
  epoch_mjd: 58183.39075
identifiers:
- DSO0019 (MPC trkSub)
summary_rows:
- label: orbit
  value: orbit open (5-day arc)
  dim: 4.9 days
- label: size
  value: H_V 6.0 to 7.5
  dim: about 90-420 km for albedo 0.20-0.04 (my estimate)
- label: positions
  value: 24 single exposures on 6 nights, all sent to the MPC
  dim: 2018-03-06 to 2018-03-11
- label: vetting
  value: 'independent red team: holds'
  dim: identity checks listed under known_check
viewer_data:
  export_pill: DSO0019 · new KBO candidate · H_V 6.0 to 7.5 · 43 to 57 au (bound orbits)
  el:
    a: 46.5488
    e: 0.00345
    i: 31.5233
    node: 0.2266
    peri: 192.708
    M0: 348.0315
    n: 0.00310343
    epoch: 2458183.89155
  obs_jd:
  - 2458183.89075
  - 2458184.60556
  - 2458184.61408
  - 2458184.61788
  - 2458184.62169
  - 2458185.79278
  - 2458186.60981
  - 2458186.61361
  - 2458186.61742
  - 2458187.60235
  - 2458187.60616
  - 2458187.60997
  - 2458187.62142
  - 2458187.62521
  - 2458187.62902
  - 2458187.79085
  - 2458187.79466
  - 2458188.60408
  - 2458188.61168
  - 2458188.61548
  - 2458188.6231
  - 2458188.63072
  - 2458188.63452
  - 2458188.79263
reproduce:
  command: null
  files:
  - path: findings/code/dso0019-kbo-decam-wide12-2018/candidate19_submit.psv
    label: ADES PSV exactly as uploaded to the MPC
  repo: null
  data_inputs: Legacy Surveys DR11 DECam single exposures and NOIRLab Astro Data Archive images; Gaia DR3; Pan-STARRS1 DR1 for zero points
credit:
  observed_by: DECam programme(s) 2018A-0371 at CTIO (NOIRLab); PIs in the archive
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
reported_to: MPC, submission 2026-12-18T10:14:00.183_0000CQaW by F. Liao; not yet designated
---

## Plain-language summary
A Kuiper belt object somewhere between 43 and 57 au from the Sun when it was seen in 2018, and probably 90 to 420 km across. We followed it for 5 days, too short to know how close to the Sun it comes or how long a lap takes. The orbit drawn here is a placeholder.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au.

## Introduction
Many archival programmes took long sequences of one field per night. An object at 40 au moves a few arcseconds per hour, so it appears as a short straight track within a night, below the depth of single-night survey catalogues. DSO0019 was found this way and followed to other nights.

## Methods
On each CCD we built signal-to-noise images, kept sources absent from the same spot in exposures taken 1.5 hours or more away, and linked them along straight lines at trans-Neptunian rates within a night. The track was followed to the other nights through its family of bound orbits, and every position was measured on the single exposure against Gaia DR3, with a test that the same spot is empty on other nights. An independent red team remeasured the object from the pixels before the positions went to the MPC. Identity checks used MPChecker, the MPC orbit and observation files with joint orbit fits, the MPC isolated tracklet file, published 2026 catalogues (Giorgi, Huang et al., Cerati) and Skydex entries and open pull requests, rechecked on 2026-12-23.

## Results
DSO0019: 24 positions on 6 nights, 2018-03-06 to 2018-03-11 (4.9 days), median z 22.77. Orbit open (5-day arc). Distance 43 to 57 au (bound orbits), so H_V 6.0 to 7.5. 

## Discussion
With a 5-day arc only the sky motion is measured; distance and size are ranges. Another Skydex entry lists 2026 DD90 and 2026 DE65 in nearby sky in other years; joint orbit fits with their positions find no bound solution, so they are different objects. The positions were uploaded to the MPC by F. Liao (2026-12-18T10:14:00.183_0000CQaW). The orbit shown in the viewer is a near-circular barycentric orbit that fits the uploaded rows (a soft prior on e picks it from the open family), for display only.

## Corrections
- 2026-12-29: Title and plain-language summary rewritten in shorter, plainer words. The measurements and the orbit are unchanged.
