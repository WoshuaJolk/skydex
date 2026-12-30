---
id: cfht-d4tnoe
name: D4TNOE
short_description: "Distant object candidate beyond Neptune, about 38-67 km, seen in two seasons of archival CFHT images"
subtitle: "TNO candidate · a = 43.6 AU · e = 0.20 · i = 7.2 deg · CFHT MegaCam 2004-2005"
claim: "Trans-Neptunian object candidate (D4TNOE), by its orbit a Kuiper belt object near the 7:4 resonance with Neptune, found by an AI-run shift-and-stack search of public CFHT MegaCam images (T14) and measured on 11 nights in 2004 and 2005. One orbit fits all 23 reported positions: a = 43.6 AU, e = 0.20, i = 7.2 deg (barycentric), H_V ~ 9.8 (roughly 38-67 km for albedo 0.15 to 0.05)."
claim_type: new candidate
status: reported
kind: trans-neptunian-object
uat:
  - Trans-Neptunian objects
  - Kuiper belt
moving: true
discoverer: "Danielius Stasiulis (@xndanius)"
discovered_date: "2026-12-24"
viewer: solar-orbit
coords:
  ra_deg: 333.739948
  dec_deg: -17.935852
  epoch_mjd: 53195.51985
identifiers:
  - D4TNOE
  - "MPC submission 2026-12-30T17:30:48.049_0000CTK1"
images:
  crosshair: false
  cutouts:
    - src: findings/assets/cfht-d4tnoe/20040624.webp
      label: "2004-06-24 · r · exposures added along the motion · S/N 4.7 · night not used for the orbit, place predicted"
    - src: findings/assets/cfht-d4tnoe/20040723.webp
      label: "2004-07-23 · r · exposures added along the motion · S/N 4.4 · night used for the orbit"
    - src: findings/assets/cfht-d4tnoe/20050827.webp
      label: "2005-08-27 · r · exposures added along the motion · S/N 3.6 · night used for the orbit"
    - src: findings/assets/cfht-d4tnoe/20051027.webp
      label: "2005-10-27 · r+i · exposures added along the motion · S/N 3.8 · night not used for the orbit, place predicted"
  cutout_label: "CFHT MegaCam archival images, 12 arcsec wide · dark is bright · everything that stands still taken away, then the exposures of one night added along the motion · two short lines point at the place on the orbit"
summary_rows:
  - label: orbit
    value: "a 43.6 AU · e 0.20 · i 7.2 deg"
    dim: "q 35.1 AU · Q 52.1 AU · P ~ 288 yr · Kuiper belt object near the 7:4 resonance with Neptune"
  - label: data
    value: "11 nights, 2004 and 2005"
    dim: "23 positions reported to the MPC · residuals rms 0.18\", max 0.38\""
  - label: brightness
    value: "r 25.3 · H_V ~ 9.8"
    dim: "roughly 38-67 km for albedo 0.15 to 0.05"
  - label: known check
    value: "no match in the lists we could read"
    dim: "2026-12-30 · some teams' lists have no public positions"
  - label: reported
    value: "sent to the MPC, 2026-12-30, held until the MPC verifies the submitter of archival data"
    dim: "submission 2026-12-30T17:30:48.049_0000CTK1"
viewer_data:
  export_pill: "a = 43.6 AU · e = 0.20 · i = 7.2 deg · H_V ~ 9.8"
  el:
    a: 43.5849
    e: 0.19564
    i: 7.2060
    node: 84.2189
    peri: 324.0901
    M0: 302.9080
    n: 0.003427667
    epoch: 2453609.86696
  obs_jd:
    - 2453196.019851
    - 2453196.057222
    - 2453199.006444
    - 2453199.030059
    - 2453210.045340
    - 2453210.068247
    - 2453609.866215
    - 2453609.900535
    - 2453613.831520
    - 2453613.881088
    - 2453613.900197
    - 2453617.871260
    - 2453617.905803
    - 2453622.842571
    - 2453622.887781
    - 2453647.820611
    - 2453647.873932
    - 2453648.759208
    - 2453648.767310
    - 2453651.752509
    - 2453651.776380
    - 2453654.727764
    - 2453654.754245
  nights:
    - [2453196.019851, 0, T14]
    - [2453196.057222, 0, T14]
    - [2453199.006444, 0, T14]
    - [2453199.030059, 0, T14]
    - [2453210.045340, 0, T14]
    - [2453210.068247, 0, T14]
    - [2453609.866215, 0, T14]
    - [2453609.900535, 0, T14]
    - [2453613.831520, 0, T14]
    - [2453613.881088, 0, T14]
    - [2453613.900197, 0, T14]
    - [2453617.871260, 0, T14]
    - [2453617.905803, 0, T14]
    - [2453622.842571, 0, T14]
    - [2453622.887781, 0, T14]
    - [2453647.820611, 0, T14]
    - [2453647.873932, 0, T14]
    - [2453648.759208, 0, T14]
    - [2453648.767310, 0, T14]
    - [2453651.752509, 0, T14]
    - [2453651.776380, 0, T14]
    - [2453654.727764, 0, T14]
    - [2453654.754245, 0, T14]
reproduce:
  command: null
  files:
    - path: findings/code/cfht-d4tnoe/astrometry.psv
      label: "ADES PSV astrometry as reported to the MPC (23 CFHT positions)"
    - path: findings/code/cfht-d4tnoe/orbit.json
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
  date: "2026-12-30"
  sources:
    - "MPC list of distant orbits, 30 Dec 2026 (10,438 orbits), by orbit and by place in 2004 and 2005"
    - "MPC Isolated Tracklet File, 30 Dec 2026, along the orbit from 2003 on (2.0 million rows in this part of the sky)"
    - "Skydex, 30 Dec 2026: every distant orbit and every public position table"
    - "Huang et al. and Cerati (arXiv:2611.14330 v6), by place; Giorgi 2026, last compared on 25 to 26 Dec 2026"
  result: "We found no earlier report. Not read, because the positions are not public: about 110 objects of Cerati, 34 of Brian Jordan, 23 of Yoran Scholiers and 36 of Yevhenii Tarnopolskyi. Cerati also searched CFHT images, so one of these lists may already hold this object."
reported_to: "IAU Minor Planet Center, 2026-12-30, submission 2026-12-30T17:30:48.049_0000CTK1, held until the MPC verifies the submitter of archival data"
---

## Evidence
- **How it was found.** A shift-and-stack search (run by Claude, Anthropic, under my direction) adds the exposures of one night along many possible motions and lists what stands out. Sightings of different nights are then joined into one orbit.
- **Seen on 11 reported nights** in 2004 and 2005.
- **One orbit fits all 23 positions:** chi2 22.8 for 40 degrees of freedom, typical miss 0.18", largest 0.38". Three separately written orbit programs agree.
- **It is there on nights that the orbit never used.** The orbit gave the place, and a separate measuring program read the light exactly there: 9 nights, joint signal 8.8. We had asked for 5 before looking. Shifted copies of the same track, 46 for each object, never passed 3.3.
- **It moves like a body beyond Neptune:** 1.8 to 3.1 arcsec per hour on these nights.
- **Weak point.** It is faint on every single night, 1.5 to 4.7 times the noise. Only the nights together make it certain.
- All images come from one telescope.

Each season left out in turn and predicted from the other:

| Season left out | Distance of the sightings from the prediction | Rise of chi2 when the season is put back |
|---|---|---|
| 2004 | 47.1" | 9.5 for 12 numbers |
| 2005 | 398.2" | 16.6 for 34 numbers |

A large distance means that one season alone leaves the place a year later loosely known. The test is the rise of chi2: for the right object it stays near the number of measured values.

## Measured
Positions as reported to the MPC (UTC). Errors are 1 sigma in arcsec. Sr and Si are the r and i filters. The magnitudes may be 0.1 to 0.3 too bright.

| UTC | RA (deg) | Dec (deg) | rmsRA (") | rmsDec (") | mag | band |
|---|---|---|---|---|---|---|
| 2004-07-09T12:28:35.1Z | 333.739948 | -17.935852 | 0.114 | 0.114 | 25.3 | Si |
| 2004-07-09T13:22:24.0Z | 333.739488 | -17.936131 | 0.143 | 0.143 | 25.8 | Sr |
| 2004-07-12T12:09:16.8Z | 333.699204 | -17.957251 | 0.151 | 0.151 | 25.2 | Si |
| 2004-07-12T12:43:17.1Z | 333.698891 | -17.957433 | 0.113 | 0.113 | 25.4 | Sr |
| 2004-07-23T13:05:17.4Z | 333.528037 | -18.040641 | 0.145 | 0.145 | 25.2 | Si |
| 2004-07-23T13:38:16.5Z | 333.527617 | -18.040711 | 0.103 | 0.103 | 25.1 | Sr |
| 2005-08-27T08:47:21.0Z | 334.325599 | -17.859516 | 0.168 | 0.168 | 25.5 | Si |
| 2005-08-27T09:36:46.2Z | 334.324904 | -17.859823 | 0.231 | 0.231 | 25.6 | Sr |
| 2005-08-31T07:57:23.3Z | 334.245265 | -17.888545 | 0.133 | 0.133 | 24.8 | Si |
| 2005-08-31T09:08:46.0Z | 334.244238 | -17.888829 | 0.147 | 0.147 | 25.0 | Si |
| 2005-08-31T09:36:17.0Z | 334.243880 | -17.889022 | 0.267 | 0.267 | 25.6 | Sr |
| 2005-09-04T08:54:36.9Z | 334.164036 | -17.916913 | 0.135 | 0.135 | 25.5 | Si |
| 2005-09-04T09:44:21.4Z | 334.163281 | -17.917148 | 0.118 | 0.118 | 25.3 | Sr |
| 2005-09-09T08:13:18.1Z | 334.065804 | -17.949967 | 0.188 | 0.188 | 25.2 | Si |
| 2005-09-09T09:18:24.3Z | 334.064884 | -17.950314 | 0.198 | 0.198 | 25.5 | Sr |
| 2005-10-04T07:41:40.8Z | 333.630384 | -18.075895 | 0.115 | 0.115 | 25.0 | Si |
| 2005-10-04T08:58:27.7Z | 333.629691 | -18.076083 | 0.314 | 0.314 | 25.4 | Si |
| 2005-10-05T06:13:15.6Z | 333.616769 | -18.079044 | 0.138 | 0.138 | 25.2 | Sr |
| 2005-10-05T06:24:55.6Z | 333.616727 | -18.079185 | 0.198 | 0.198 | 25.4 | Sr |
| 2005-10-08T06:03:36.8Z | 333.575020 | -18.088336 | 0.306 | 0.306 | 25.4 | Si |
| 2005-10-08T06:37:59.2Z | 333.574672 | -18.088457 | 0.117 | 0.117 | 25.1 | Sr |
| 2005-10-11T05:27:58.8Z | 333.536154 | -18.096355 | 0.263 | 0.263 | 25.1 | Si |
| 2005-10-11T06:06:06.8Z | 333.535923 | -18.096362 | 0.298 | 0.298 | 24.9 | Si |

## Inferred
- **Orbit** (barycentric): a = 43.58 +/- 0.09 AU, e = 0.196 +/- 0.005, i = 7.21 deg, perihelion 35.1 AU, aphelion 52.1 AU, period about 288 years. The MPC will refit it.
- **Class:** Kuiper belt object near the 7:4 resonance with Neptune, from a, e and i. We have not tested whether a resonance with Neptune holds it.
- **Size:** H_V ~ 9.8 (measured in r, with V - r = 0.5 assumed, no phase correction). That is roughly 38-67 km for albedo 0.15 to 0.05.

## Confidence
Our own AI estimate: checked to depth 6 of 10, strength of the evidence 8 of 10. We found no earlier report in the lists named above, but several teams hold objects without public positions.

## Open questions
- The MPC has not yet designated the object. It holds reports of archival data until the submitter is verified.
- The images are from 2004 to 2005. A later sighting would make the orbit much better.

Based on observations obtained with MegaPrime/MegaCam, a joint project of CFHT and CEA/DAPNIA, at the Canada-France-Hawaii Telescope (CFHT), which is operated by the National Research Council (NRC) of Canada, the Institut National des Sciences de l'Univers of the Centre National de la Recherche Scientifique (CNRS) of France, and the University of Hawaii. This work uses data products of the Canadian Astronomy Data Centre as part of the CFHT Legacy Survey.
