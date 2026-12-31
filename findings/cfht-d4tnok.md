---
id: cfht-d4tnok
name: D4TNOK
short_description: "Distant object candidate beyond Neptune, about 41-71 km, seen in two seasons of archival CFHT images"
subtitle: "TNO candidate · a = 46.1 AU · e = 0.19 · i = 6.0 deg · CFHT MegaCam 2005-2006"
claim: "Trans-Neptunian object candidate (D4TNOK), by its orbit a Kuiper belt object, found by an AI-run shift-and-stack search of public CFHT MegaCam images (T14) and measured on 12 nights in 2005 and 2006. One orbit fits all 19 reported positions: a = 46.1 AU, e = 0.19, i = 6.0 deg (barycentric), H_V ~ 9.6 (roughly 41-71 km for albedo 0.15 to 0.05)."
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
  ra_deg: 333.830044
  dec_deg: -17.241057
  epoch_mjd: 53530.59349
identifiers:
  - D4TNOK
  - "MPC submission 2026-12-31T12:52:48.726_0000CTYy"
images:
  crosshair: false
  cutouts:
    - src: findings/assets/cfht-d4tnok/20050630.webp
      label: "2005-06-30 · r · exposures added along the motion · S/N 6.4 · second season, at the place of the final orbit"
    - src: findings/assets/cfht-d4tnok/20050703.webp
      label: "2005-07-03 · r+i · exposures added along the motion · S/N 7.2 · second season, at the place of the final orbit"
    - src: findings/assets/cfht-d4tnok/20060918.webp
      label: "2006-09-18 · r+i · exposures added along the motion · S/N 9.5 · place predicted from the other nights of 2006"
    - src: findings/assets/cfht-d4tnok/20060922.webp
      label: "2006-09-22 · r+i · exposures added along the motion · S/N 5.5 · place predicted from the other nights of 2006"
  cutout_label: "CFHT MegaCam archival images, 12 arcsec wide, north up · dark is bright · everything that stands still taken away, the exposures of one night added along the motion and smoothed to the size of a star · two short lines point at the place given by the orbit"
summary_rows:
  - label: orbit
    value: "a 46.1 AU · e 0.19 · i 6.0 deg"
    dim: "q 37.5 AU · Q 54.8 AU · P ~ 313 yr · Kuiper belt object"
  - label: data
    value: "12 nights, 2005 and 2006"
    dim: "19 positions reported to the MPC · residuals rms 0.16\", max 0.42\""
  - label: brightness
    value: "r 24.8 · H_V ~ 9.6"
    dim: "roughly 41-71 km for albedo 0.15 to 0.05"
  - label: known check
    value: "no match in the lists we could read"
    dim: "2026-12-31 · some teams' lists have no public positions"
  - label: reported
    value: "sent to the MPC, 2026-12-31, held until the MPC verifies the submitter of archival data"
    dim: "submission 2026-12-31T12:52:48.726_0000CTYy"
viewer_data:
  export_pill: "a = 46.1 AU · e = 0.19 · i = 6.0 deg · H_V ~ 9.6"
  el:
    a: 46.1449
    e: 0.18649
    i: 5.9843
    node: 65.3582
    peri: 274.3582
    M0: 353.6995
    n: 0.003146425
    epoch: 2454019.77392
  obs_jd:
    - 2453531.093491
    - 2453552.080406
    - 2453552.088617
    - 2453555.052962
    - 2453555.080278
    - 2453559.018417
    - 2453559.038353
    - 2453559.067712
    - 2453565.072913
    - 2453566.071431
    - 2453992.857900
    - 2453996.834976
    - 2453996.854000
    - 2453996.862108
    - 2453996.866184
    - 2454000.819985
    - 2454019.786399
    - 2454023.745330
    - 2454035.729148
  nights:
    - [2453531.093491, 0, T14]
    - [2453552.080406, 0, T14]
    - [2453552.088617, 0, T14]
    - [2453555.052962, 0, T14]
    - [2453555.080278, 0, T14]
    - [2453559.018417, 0, T14]
    - [2453559.038353, 0, T14]
    - [2453559.067712, 0, T14]
    - [2453565.072913, 0, T14]
    - [2453566.071431, 0, T14]
    - [2453992.857900, 0, T14]
    - [2453996.834976, 0, T14]
    - [2453996.854000, 0, T14]
    - [2453996.862108, 0, T14]
    - [2453996.866184, 0, T14]
    - [2454000.819985, 0, T14]
    - [2454019.786399, 0, T14]
    - [2454023.745330, 0, T14]
    - [2454035.729148, 0, T14]
reproduce:
  command: null
  files:
    - path: findings/code/cfht-d4tnok/astrometry.psv
      label: "ADES PSV astrometry as reported to the MPC (19 CFHT positions)"
    - path: findings/code/cfht-d4tnok/orbit.json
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
    - "Skydex, 2026-12-31: every public position table in this part of the sky; the nearest body (DSO0719) never comes closer than 3.2 arcmin"
    - "Giorgi 2026 (Zenodo 25157200, 2,230 bodies), by orbit; 29 of them have no orbit in the table"
    - "Huang (lists on Skydex and of 4 Dec 2026, 1,237 rows, some bodies listed twice), by orbit and place; the nearest is 2.7 degrees away with another orbit; 15 rows have no full orbit"
    - "Cerati (arXiv:2611.14330 v6), by place; it holds no positions of 2005 or 2006, so this is only a weak check"
  result: "We found no earlier report. Not read, because the positions are not public: about 110 objects of Cerati, 34 of Brian Jordan, 23 of Yoran Scholiers and 36 of Yevhenii Tarnopolskyi. Cerati also searched CFHT images, so one of these lists may already hold this object."
reported_to: "IAU Minor Planet Center, 2026-12-31, submission 2026-12-31T12:52:48.726_0000CTYy, held until the MPC verifies the submitter of archival data"
---

## Evidence
- **How it was found.** A shift-and-stack search (run by Claude, Anthropic, under my direction) adds the exposures of one night along many possible motions and lists what stands out. Sightings of different nights are then joined into one orbit.
- **Measured on 12 nights** in 2005 and 2006.
- **One orbit fits all 19 positions:** chi2 32.0 for 32 degrees of freedom (the errors were widened by 32 percent), typical miss 0.16", largest 0.42".
- **It is there in a second season that the search never used.** The nights of 2006 left only a thin line of possible places in June and July 2005. A separate measuring program added the images of seven nights of 2005 along that line and found the light on it: joint signal 12.9. None of 200 equal searches with the nights shifted reached it; the strongest gave 6.2.
- **It moves like a body beyond Neptune:** 0.7 to 3.0 arcsec per hour on these nights.
- **Weak points.** Two nights are left out: on 2005-06-29 a brighter fixed source lies at the place, and on 2006-10-23 the images are smeared and the light stands 0.9 arcsec off. On 2006-10-27 the signal is only 2.8 times the noise.
- All images come from one telescope.

Each season left out in turn and predicted from the other:

| Season left out | Distance of the sightings from the prediction | Rise of chi2 when the season is put back |
|---|---|---|
| 2005 | 71.7" | 22.5 for 20 numbers |
| 2006 | 20.9" | 22.8 for 18 numbers |

A large distance means that one season alone leaves the place a year later loosely known. The test is the rise of chi2: for the right object it stays near the number of measured values.

## Measured
Positions as reported to the MPC (UTC). Errors are 1 sigma in arcsec. Sr and Si are the r and i filters; no filter means both together. The magnitudes may be off by 0.1 to 0.3.

| UTC | RA (deg) | Dec (deg) | rmsRA (") | rmsDec (") | mag | band |
|---|---|---|---|---|---|---|
| 2005-06-09T14:14:37.6Z | 333.830044 | -17.241057 | 0.115 | 0.115 | 25.1 | Sr |
| 2005-06-30T13:55:47.1Z | 333.686494 | -17.348406 | 0.123 | 0.123 | 24.7 | Sr |
| 2005-06-30T14:07:36.5Z | 333.686403 | -17.348436 | 0.116 | 0.116 | 24.8 | Sr |
| 2005-07-03T13:16:15.9Z | 333.652814 | -17.367543 | 0.110 | 0.110 | 25.0 | Si |
| 2005-07-03T13:55:36.0Z | 333.652398 | -17.367764 | 0.111 | 0.111 | 24.8 | Sr |
| 2005-07-07T12:26:31.2Z | 333.603137 | -17.394388 | 0.114 | 0.114 | 24.9 | Si |
| 2005-07-07T12:55:13.7Z | 333.602888 | -17.394551 | 0.128 | 0.128 | 24.8 | Si |
| 2005-07-07T13:37:30.3Z | 333.602486 | -17.394674 | 0.139 | 0.139 | 24.8 | Sr |
| 2005-07-13T13:44:59.7Z | 333.517619 | -17.437784 | 0.234 | 0.234 | 24.9 | Sr |
| 2005-07-14T13:42:51.6Z | 333.502466 | -17.445242 | 0.182 | 0.182 | 25.0 | Sr |
| 2006-09-14T08:35:22.6Z | 333.991454 | -17.311089 | 0.110 | 0.110 | 25.1 | Sr |
| 2006-09-18T08:02:21.9Z | 333.913823 | -17.334802 | 0.104 | 0.104 | 24.8 | Si |
| 2006-09-18T08:29:45.6Z | 333.913431 | -17.334940 | 0.088 | 0.088 | 24.6 | Sr |
| 2006-09-18T08:41:26.1Z | 333.913308 | -17.334953 | 0.092 | 0.092 | 24.8 | Sr |
| 2006-09-18T08:47:18.3Z | 333.913187 | -17.334982 | 0.108 | 0.108 | 24.6 | Sr |
| 2006-09-22T07:40:46.7Z | 333.838920 | -17.356746 | 0.095 | 0.095 | 25.1 | Sr |
| 2006-10-11T06:52:24.9Z | 333.536358 | -17.431709 | 0.116 | 0.116 | 24.6 | Sr |
| 2006-10-15T05:53:16.5Z | 333.486988 | -17.440739 | 0.136 | 0.136 | 24.9 | Sr |
| 2006-10-27T05:29:58.4Z | 333.372613 | -17.452242 | 0.169 | 0.169 | - | - |

## Inferred
- **Orbit** (barycentric): a = 46.14 +/- 0.02 AU, e = 0.1865 +/- 0.0008, i = 5.98 deg, perihelion 37.5 AU, aphelion 54.8 AU, period about 313 years. The MPC will refit it.
- **Class:** Kuiper belt object, from a, e and i. We have not tested whether a resonance with Neptune holds it.
- **Size:** H_V ~ 9.6 (measured in r, with V - r = 0.5 assumed, no phase correction). That is roughly 41-71 km for albedo 0.15 to 0.05.

## Confidence
Our own AI estimate: checked to depth 6 of 10, strength of the evidence 9 of 10. We found no earlier report in the lists named above, but several teams hold objects without public positions.

## Open questions
- The MPC has not yet designated the object. It holds reports of archival data until the submitter is verified.
- The images are from 2005 and 2006. A later sighting would make the orbit much better.

Based on observations obtained with MegaPrime/MegaCam, a joint project of CFHT and CEA/DAPNIA, at the Canada-France-Hawaii Telescope (CFHT), which is operated by the National Research Council (NRC) of Canada, the Institut National des Sciences de l'Univers of the Centre National de la Recherche Scientifique (CNRS) of France, and the University of Hawaii. This work uses data products of the Canadian Astronomy Data Centre as part of the CFHT Legacy Survey.
