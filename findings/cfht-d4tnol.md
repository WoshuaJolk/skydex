---
id: cfht-d4tnol
name: D4TNOL
short_description: "Distant object candidate beyond Neptune, about 48-84 km, seen in two seasons of archival CFHT images"
subtitle: "TNO candidate · a = 46.2 AU · e = 0.19 · i = 7.6 deg · CFHT MegaCam 2005-2006"
claim: "Trans-Neptunian object candidate (D4TNOL), by its orbit a Kuiper belt object, found by an AI-run shift-and-stack search of public CFHT MegaCam images (T14) and measured on 13 nights in 2005 and 2006. One orbit fits all 24 reported positions: a = 46.2 AU, e = 0.19, i = 7.6 deg (barycentric), H_V ~ 9.3 (roughly 48-84 km for albedo 0.15 to 0.05)."
claim_type: new candidate
status: reported
kind: trans-neptunian-object
uat:
  - Trans-Neptunian objects
  - Kuiper belt
moving: true
discoverer: "Danielius Stasiulis (@xndanius)"
discovered_date: "2026-12-31"
viewer: solar-orbit
coords:
  ra_deg: 333.985494
  dec_deg: -17.244370
  epoch_mjd: 53529.59184
identifiers:
  - D4TNOL
  - "MPC submission 2026-12-31T12:52:49.786_0000CTYz"
images:
  crosshair: false
  cutouts:
    - src: findings/assets/cfht-d4tnol/20050609.webp
      label: "2005-06-09 · r+i · exposures added along the motion · S/N 7.4 · second season, at the place of the final orbit"
    - src: findings/assets/cfht-d4tnol/20050726.webp
      label: "2005-07-26 · r+i · exposures added along the motion · S/N 6.9 · second season, at the place of the final orbit"
    - src: findings/assets/cfht-d4tnol/20061011.webp
      label: "2006-10-11 · r+i · exposures added along the motion · S/N 5.1 · place predicted from the other nights of 2006"
    - src: findings/assets/cfht-d4tnol/20061027.webp
      label: "2006-10-27 · r+i · exposures added along the motion · S/N 6.9 · place predicted from the other nights of 2006"
  cutout_label: "CFHT MegaCam archival images, 12 arcsec wide, north up · dark is bright · everything that stands still taken away, the exposures of one night added along the motion and smoothed to the size of a star · two short lines point at the place given by the orbit"
summary_rows:
  - label: orbit
    value: "a 46.2 AU · e 0.19 · i 7.6 deg"
    dim: "q 37.6 AU · Q 54.8 AU · P ~ 314 yr · Kuiper belt object"
  - label: data
    value: "13 nights, 2005 and 2006"
    dim: "24 positions reported to the MPC · residuals rms 0.22\", max 0.42\""
  - label: brightness
    value: "r 24.6 · H_V ~ 9.3"
    dim: "roughly 48-84 km for albedo 0.15 to 0.05"
  - label: known check
    value: "no match in the lists we could read"
    dim: "2026-12-31 · some teams' lists have no public positions"
  - label: reported
    value: "sent to the MPC, 2026-12-31, held until the MPC verifies the submitter of archival data"
    dim: "submission 2026-12-31T12:52:49.786_0000CTYz"
viewer_data:
  export_pill: "a = 46.2 AU · e = 0.19 · i = 7.6 deg · H_V ~ 9.3"
  el:
    a: 46.2057
    e: 0.18640
    i: 7.5564
    node: 20.6083
    peri: 267.8296
    M0: 28.9053
    n: 0.003140214
    epoch: 2454031.75865
  obs_jd:
    - 2453530.091845
    - 2453531.055252
    - 2453531.093491
    - 2453536.041109
    - 2453536.055221
    - 2453536.063309
    - 2453555.052962
    - 2453555.080278
    - 2453559.038353
    - 2453559.067712
    - 2453565.022787
    - 2453565.072913
    - 2453565.984034
    - 2453566.067318
    - 2453578.070413
    - 2453578.108609
    - 2453578.988229
    - 2453582.962620
    - 2453582.985789
    - 2454019.752186
    - 2454031.734958
    - 2454031.769770
    - 2454035.714319
    - 2454035.737324
  nights:
    - [2453530.091845, 0, T14]
    - [2453531.055252, 0, T14]
    - [2453531.093491, 0, T14]
    - [2453536.041109, 0, T14]
    - [2453536.055221, 0, T14]
    - [2453536.063309, 0, T14]
    - [2453555.052962, 0, T14]
    - [2453555.080278, 0, T14]
    - [2453559.038353, 0, T14]
    - [2453559.067712, 0, T14]
    - [2453565.022787, 0, T14]
    - [2453565.072913, 0, T14]
    - [2453565.984034, 0, T14]
    - [2453566.067318, 0, T14]
    - [2453578.070413, 0, T14]
    - [2453578.108609, 0, T14]
    - [2453578.988229, 0, T14]
    - [2453582.962620, 0, T14]
    - [2453582.985789, 0, T14]
    - [2454019.752186, 0, T14]
    - [2454031.734958, 0, T14]
    - [2454031.769770, 0, T14]
    - [2454035.714319, 0, T14]
    - [2454035.737324, 0, T14]
reproduce:
  command: null
  files:
    - path: findings/code/cfht-d4tnol/astrometry.psv
      label: "ADES PSV astrometry as reported to the MPC (24 CFHT positions)"
    - path: findings/code/cfht-d4tnol/orbit.json
      label: "Fitted barycentric state vector and covariance"
  data_inputs: "CFHT MegaCam images of field D4 from the Canadian Astronomy Data Centre (CADC)"
credit:
  observed_by: "CFHT Legacy Survey, deep field D4 (CFHT QSO Team)"
  measured_by: "Danielius Stasiulis with Claude (Anthropic)"
  found_by: "Danielius Stasiulis with Claude (Anthropic)"
data:
  survey: "CFHT MegaCam, CFHT Legacy Survey field D4 (T14)"
  release: "Public archive, CADC"
  usage_rules: "Public archival data"
known_check:
  date: "2026-12-31"
  sources:
    - "MPC list of distant orbits, 31 Dec 2026 (10,438 orbits), by orbit and by place"
    - "MPC Isolated Tracklet File, 30 Dec 2026 (2.0 million rows in this part of the sky)"
    - "Skydex, 2026-12-31: every public position table in this part of the sky; the nearest body (DSO0719) never comes closer than 11 arcmin"
    - "Giorgi 2026 (Zenodo 25157200, 2,230 bodies), by orbit; 29 of them have no orbit in the table"
    - "Huang (lists on Skydex and of 4 Dec 2026, 1,237 rows, some bodies listed twice), by orbit and place; the nearest is 1.4 degrees away with another orbit; 15 rows have no full orbit"
    - "Cerati (arXiv:2611.14330 v6), by place; it holds no positions of 2005 or 2006, so this is only a weak check"
  result: "We found no earlier report. Not read, because the positions are not public: about 110 objects of Cerati, 34 of Brian Jordan, 23 of Yoran Scholiers and 36 of Yevhenii Tarnopolskyi. Cerati also searched CFHT images, so one of these lists may already hold this object."
reported_to: "IAU Minor Planet Center, 2026-12-31, submission 2026-12-31T12:52:49.786_0000CTYz, held until the MPC verifies the submitter of archival data"
---

## Evidence
- **How it was found.** A shift-and-stack search (run by Claude, Anthropic, under my direction) adds the exposures of one night along many possible motions and lists what stands out. Sightings of different nights are then joined into one orbit.
- **Measured on 13 nights** in 2005 and 2006.
- **One orbit fits all 24 positions:** chi2 42.1 for 42 degrees of freedom (the errors were widened by 38 percent), typical miss 0.22", largest 0.42".
- **It is there in a second season that the search never used.** The four nights of 2006 left only a narrow strip of possible places in June and July 2005. A separate measuring program added the images of 2005 along that strip and found the light in it: joint signal 17.3, on ten nights at 3.6 times the noise or more. None of 100 equal searches with the nights shifted reached it; the strongest gave 7.5.
- **It moves like a body beyond Neptune:** 0.6 to 2.9 arcsec per hour on these nights.
- **Weak points.** The images of 2006 cover only 16 days. On one of those nights, 2006-10-15, our own program sees only 2.0 times the noise, less than expected, so that night is not used.
- All images come from one telescope.

Each season left out in turn and predicted from the other:

| Season left out | Distance of the sightings from the prediction | Rise of chi2 when the season is put back |
|---|---|---|
| 2005 | 22.8" | 35.6 for 38 numbers |
| 2006 | 28.7" | 10.4 for 10 numbers |

A large distance means that one season alone leaves the place a year later loosely known. The test is the rise of chi2: for the right object it stays near the number of measured values.

## Measured
Positions as reported to the MPC (UTC). Errors are 1 sigma in arcsec. Sr and Si are the r and i filters; no filter means both together. The magnitudes may be off by 0.1 to 0.3.

| UTC | RA (deg) | Dec (deg) | rmsRA (") | rmsDec (") | mag | band |
|---|---|---|---|---|---|---|
| 2005-06-08T14:12:15.4Z | 333.985494 | -17.244370 | 0.173 | 0.173 | 24.9 | Sr |
| 2005-06-09T13:19:33.8Z | 333.982862 | -17.247538 | 0.125 | 0.125 | 24.5 | Si |
| 2005-06-09T14:14:37.6Z | 333.982736 | -17.247681 | 0.111 | 0.111 | 25.0 | Sr |
| 2005-06-14T12:59:11.8Z | 333.963862 | -17.265724 | 0.131 | 0.131 | 24.5 | Si |
| 2005-06-14T13:19:31.1Z | 333.963750 | -17.265916 | 0.132 | 0.132 | 24.9 | Sr |
| 2005-06-14T13:31:09.9Z | 333.963690 | -17.265895 | 0.107 | 0.107 | 24.8 | Sr |
| 2005-07-03T13:16:15.9Z | 333.805126 | -17.362177 | 0.105 | 0.105 | 24.6 | Si |
| 2005-07-03T13:55:36.0Z | 333.804792 | -17.362318 | 0.122 | 0.122 | 24.8 | Sr |
| 2005-07-07T12:55:13.7Z | 333.755889 | -17.386943 | 0.120 | 0.120 | 24.8 | Si |
| 2005-07-07T13:37:30.3Z | 333.755421 | -17.387126 | 0.140 | 0.140 | 24.8 | Sr |
| 2005-07-13T12:32:48.8Z | 333.672595 | -17.426359 | 0.205 | 0.205 | 24.5 | Si |
| 2005-07-13T13:44:59.7Z | 333.671914 | -17.426852 | 0.176 | 0.176 | 24.5 | Sr |
| 2005-07-14T11:37:00.5Z | 333.658439 | -17.433053 | 0.176 | 0.176 | 24.2 | Si |
| 2005-07-14T13:36:56.3Z | 333.657068 | -17.433584 | 0.146 | 0.146 | 24.7 | Sr |
| 2005-07-26T13:41:23.7Z | 333.458032 | -17.519690 | 0.107 | 0.107 | 24.6 | Si |
| 2005-07-26T14:36:23.8Z | 333.457401 | -17.519921 | 0.157 | 0.157 | 24.3 | Sr |
| 2005-07-27T11:43:03.0Z | 333.441473 | -17.526486 | 0.233 | 0.233 | 24.8 | Sr |
| 2005-07-31T11:06:10.4Z | 333.367888 | -17.556193 | 0.134 | 0.134 | 24.7 | Si |
| 2005-07-31T11:39:32.2Z | 333.367352 | -17.556422 | 0.158 | 0.158 | 24.5 | Sr |
| 2006-10-11T06:03:08.9Z | 333.540153 | -17.275195 | 0.100 | 0.100 | 24.7 | Si |
| 2006-10-23T05:38:20.4Z | 333.409377 | -17.290518 | 0.209 | 0.209 | 24.4 | Si |
| 2006-10-23T06:28:28.1Z | 333.409016 | -17.290714 | 0.168 | 0.168 | 24.5 | Sr |
| 2006-10-27T05:08:37.2Z | 333.377491 | -17.290731 | 0.120 | 0.120 | 24.4 | Si |
| 2006-10-27T05:41:44.8Z | 333.377305 | -17.290731 | 0.111 | 0.111 | 24.3 | Sr |

## Inferred
- **Orbit** (barycentric): a = 46.21 +/- 0.09 AU, e = 0.1864 +/- 0.0045, i = 7.56 deg, perihelion 37.6 AU, aphelion 54.8 AU, period about 314 years. The MPC will refit it.
- **Class:** Kuiper belt object, from a, e and i. We have not tested whether a resonance with Neptune holds it.
- **Size:** H_V ~ 9.3 (measured in r, with V - r = 0.5 assumed, no phase correction). That is roughly 48-84 km for albedo 0.15 to 0.05.

## Confidence
Our own AI estimate: checked to depth 6 of 10, strength of the evidence 9 of 10. We found no earlier report in the lists named above, but several teams hold objects without public positions.

## Open questions
- The MPC has not yet designated the object. It holds reports of archival data until the submitter is verified.
- The images are from 2005 and 2006. A later sighting would make the orbit much better.

Based on observations obtained with MegaPrime/MegaCam, a joint project of CFHT and CEA/DAPNIA, at the Canada-France-Hawaii Telescope (CFHT), which is operated by the National Research Council (NRC) of Canada, the Institut National des Sciences de l'Univers of the Centre National de la Recherche Scientifique (CNRS) of France, and the University of Hawaii. This work uses data products of the Canadian Astronomy Data Centre as part of the CFHT Legacy Survey.
