---
id: dso0004-distant-comet-candidate
name: DSO0004
short_description: "Possible comet active 18 au from the Sun, where water ice stays frozen"
claim: 'Candidate distant comet DSO0004: a diffuse moving source with a short tail, on a near-parabolic orbit with q about 17.9 au (e about 1.000, i 55.1 deg, perihelion 2021-09-30), seen in TESS stacks of 2019, 2021 and 2023 and in 12 DECam single exposures of 2017 to 2024. Independent red team (2026-12-17, before the 2017 and 2024 images): about 85% likely a real comet. No known comet or object matches.'
claim_type: new discovery
status: candidate
kind: comet
uat:
- Comets
- Long period comets
- Astrometry
moving: true
discoverer: Frank Liao (@AMongolNamedFrank, ORCID 0009-0006-5192-8716, Independent Researcher)
discovered_date: '2026-12-17'
viewer: solar-orbit
coords:
  ra_deg: 132.078096
  dec_deg: -20.520793
  epoch_mjd: 58528.14181
images:
  cutouts:
  - src: findings/assets/dso0004-distant-comet-candidate/cutout-2019-02-14.webp
    label: DECam · 2019-02-14 · i · 90 s (N up, E left)
  - src: findings/assets/dso0004-distant-comet-candidate/cutout-2019-02-24.webp
    label: DECam · 2019-02-24 · r · 30 s (N up, E left)
  - src: findings/assets/dso0004-distant-comet-candidate/cutout-2020-02-01.webp
    label: DECam · 2020-02-01 · g · 90 s (N up, E left)
  fov_arcsec: 50
identifiers:
- DSO0004 (MPC trkSub)
summary_rows:
- label: orbit
  value: q 17.89 au, e 1.0001 +- 0.0010, i 55.10 deg
  dim: barycentric two-body fit, 24 TESS + 4 DECam head positions; perihelion 2021-09-30
- label: activity
  value: coma and short tail to the W/NW, no point-like nucleus
  dim: DECam 2019-02-14 i, 2019-02-24 r, 2020-02-01 g, each 9 sigma
- label: positions sent
  value: 12 DECam single exposures + 24 TESS stack positions
  dim: DECam 2017 (3), 2019-2020 (3) and 2024 (6); TESS (C57) rows may need MPC SARC approval
- label: red team
  value: holds with caveats (about 85% real comet)
  dim: independent fit and pixel check, 2026-12-17
viewer_data:
  export_pill: DSO0004 · candidate comet active at 18 au · q 17.9 au
  dots:
  - - 132.0781
    - -20.52079
    - 18.0
  - - 131.70038
    - -20.20733
    - 18.0
  - - 139.01791
    - -17.73498
    - 18.0
  - - 132.47588
    - -20.77573
    - 18.0
  - - 132.38264
    - -20.72211
    - 18.0
  - - 132.28733
    - -20.66541
    - 18.0
  - - 132.19101
    - -20.60358
    - 18.0
  - - 132.08665
    - -20.53148
    - 18.0
  - - 131.8359
    - -20.32959
    - 18.0
  - - 131.70888
    - -20.21751
    - 18.0
  - - 131.62144
    - -20.1339
    - 18.0
  - - 144.93612
    - -14.09326
    - 18.0
  - - 144.84365
    - -14.03058
    - 18.0
  - - 144.74926
    - -13.96434
    - 18.0
  - - 144.65202
    - -13.89651
    - 18.0
  - - 144.48979
    - -13.76966
    - 18.0
  - - 144.27607
    - -13.58298
    - 18.0
  - - 144.18564
    - -13.50347
    - 18.0
  - - 144.09528
    - -13.41828
    - 18.0
  - - 157.11609
    - -6.72261
    - 18.0
  - - 156.9674
    - -6.60824
    - 18.0
  - - 156.8035
    - -6.49063
    - 18.0
  - - 156.61944
    - -6.33214
    - 18.0
  - - 156.47199
    - -6.20514
    - 18.0
  - - 156.31636
    - -6.07815
    - 18.0
  - - 163.65534
    - -4.00253
    - 18.0
  - - 163.95875
    - -4.05199
    - 18.0
  default_r_au: 18.0
reproduce:
  command: null
  files:
  - path: findings/code/dso0004-distant-comet-candidate/DSO0004_submitted_W84_C57.psv
    label: ADES PSV exactly as sent to the MPC (3 DECam single exposures, 24 TESS stack positions)
  repo: null
  data_inputs: TESS full-frame images (sectors 8, 35, 62, 72, MAST); Legacy Surveys DR11 DECam single exposures; ZTF season stacks (IRSA)
credit:
  observed_by: TESS; DECam archival programmes at CTIO (NOIRLab); ZTF
  measured_by: F. Liao, with Claude (Anthropic)
  found_by: 'F. Liao, with Claude (Anthropic): TESS shift-and-stack search'
data:
  survey: TESS (C57), DECam (W84), ZTF
  release: TESS FFIs (MAST); Legacy Surveys DR11
  usage_rules: Public archival data
known_check:
  date: '2026-12-23'
  sources:
  - MPC CometEls.txt
  - MPC Distant.txt
  - MPChecker
  - MPC isolated tracklet file
  - JPL SBDB and sb_ident
  - SkyBoT
  - Skydex main and open pull requests
  result: No match. The largest q among known comets on 2026-12-17 was 14.1 au (C/2025 D1).
reported_to: 'MPC, submitted 2026-12-17 by F. Liao (submission ID 2026-12-17T06:22:21.430_0000CQCW); nine more DECam positions of 2017 and 2024 submitted 2026-12-28 (2026-12-28T07:55:49.203_0000CSgJ); CBAT notified 2026-12-17 and 80-column astrometry sent on request; not yet designated'
---

## Plain-language summary
A fuzzy object with a short tail, seen about 18 au from the Sun. Water ice does not evaporate that far out, so if this is a comet, something else drives it, such as carbon monoxide. The orbit is close to a parabola, tilted 55°, and was closest to the Sun at 17.9 au in September 2021. That would be among the most distant closest approaches known for a comet. We rated it about 85 percent likely to be a real comet before we added nine more images from 2017 and 2024, which show the same object.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au.

## Introduction
Comets active beyond 15 au are rare and tell us which ices drive activity far from the Sun. The largest perihelion among known comets is about 14 au.

## Methods
A TESS shift-and-stack search found a moving source in sector 8 (2019, 39.8 sigma), and its orbit predicted detections in sectors 35, 62 and 72. Difference imaging of DECam single exposures at the predicted places shows a diffuse source with a tail to the west in three frames (2019-02-14 i, 2019-02-24 r, 2020-02-01 g, about 9 sigma each), absent at other dates. An independent red team refitted TESS and DECam separately: a TESS-only orbit predicts all DECam heads with one common offset of about 11 arcsec (the TESS photocentre sits on the tail side).

## Results
A barycentric two-body fit to 24 TESS and 4 DECam head positions gives q 17.89 au, e 1.0001 +- 0.0010, i 55.10 deg, node 170.84, argument of perihelion 333.2, perihelion 2021-09-30 (chi2 49.5 for 56 residuals). DECam alone gives a distance of 17.5 au. Afrho is about 1000-1600 cm.

Nine more DECam images, three of January 2017 and six of 2024-03-05, show the same object. All 12 DECam positions fit one orbit to 0.4 arcsec, and the orbit hardly changes. In both years the source is wider than the stars. Each 2024 image is weak by itself, but the six positions move in a line at the speed the orbit predicts.

![DECam, January 20 to 22, 2017. Left: the image. Middle: the same sky on other nights. Right: left minus middle. The circle marks the comet candidate. The time is that of the left image.](findings/assets/dso0004-distant-comet-candidate/decam-2017.webp)

![DECam, February 14 and 24, 2019, and February 1, 2020. Top: the image, dark on light. Bottom: images from other dates subtracted. The red marks point at the object. The arrows show the direction away from the Sun and the direction it came from (-v).](findings/assets/dso0004-distant-comet-candidate/decam-2019-2020.webp)

![DECam, March 5, 2024, first three images, taken within about six minutes. Right: images from other nights subtracted. The circle marks the comet candidate.](findings/assets/dso0004-distant-comet-candidate/decam-2024-first.webp)

![DECam, March 5, 2024, last three images. The lower two were taken 72 minutes after the top one, and the object has moved to the northwest. Right: images from other nights subtracted. The circle marks the comet candidate.](findings/assets/dso0004-distant-comet-candidate/decam-2024-both.webp)

## Discussion
The red team rates it about 85% likely a real comet. That rating is from before the 2017 and 2024 images were added. Caveats: every detection is diffuse, so the astrometry is of a coma centre; the link to TESS rests on stacked positions and a fitted offset; it faded by about 1.2 mag from 2019 to late 2023 even though perihelion was in 2021. The MPC marks the 12 DECam positions as near-duplicates of another report. That report is not public, and we do not know whose it is. The decisive test is a deep image near RA 179.713, Dec +5.854 (2026-12-21, 1 sigma about 7 by 2 arcsec). Viewer dots are the observed positions placed at 18 au.

## Corrections
- 2026-12-28: Added DECam images and nine positions of 2017 and 2024. They show that the TESS offset is not constant: it grows from about 11 arcsec in 2019 to about 31 arcsec in late 2023. The predicted position for 2026-12-21 given here before was about 50 arcsec off and has been replaced.
- 2026-12-29: Title and plain-language summary rewritten in shorter, plainer words. The measurements and the orbit are unchanged.
