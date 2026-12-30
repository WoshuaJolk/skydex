---
id: cfht-d4tnog
name: D4TNOG
short_description: "Distant object candidate beyond Neptune, about 42-73 km, seen in two seasons of archival CFHT images"
subtitle: "TNO candidate · a = 46.6 AU · e = 0.12 · i = 5.8 deg · CFHT MegaCam 2004-2005"
claim: "Trans-Neptunian object candidate (D4TNOG), by its orbit a hot classical Kuiper belt object, found by an AI-run shift-and-stack search of public CFHT MegaCam images (T14) and measured on 8 nights in 2004 and 2005. One orbit fits all 18 reported positions: a = 46.6 AU, e = 0.12, i = 5.8 deg (barycentric), H_V ~ 9.5 (roughly 42-73 km for albedo 0.15 to 0.05)."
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
  ra_deg: 333.612742
  dec_deg: -17.246871
  epoch_mjd: 53198.50644
identifiers:
  - D4TNOG
  - "MPC submission 2026-12-30T17:30:48.049_0000CTK1"
images:
  crosshair: false
  cutouts:
    - src: findings/assets/cfht-d4tnog/20040712.webp
      label: "2004-07-12 · r+i · exposures added along the motion · S/N 6.2 · night used for the orbit"
    - src: findings/assets/cfht-d4tnog/20050929.webp
      label: "2005-09-29 · r+i · exposures added along the motion · S/N 4.1 · night not used for the orbit, place predicted"
    - src: findings/assets/cfht-d4tnog/20050926.webp
      label: "2005-09-26 · r · exposures added along the motion · S/N 2.8 · night used for the orbit"
    - src: findings/assets/cfht-d4tnog/20051011.webp
      label: "2005-10-11 · r · exposures added along the motion · S/N 2.6 · night used for the orbit"
  cutout_label: "CFHT MegaCam archival images, 12 arcsec wide · dark is bright · everything that stands still taken away, then the exposures of one night added along the motion · two short lines point at the place on the orbit"
summary_rows:
  - label: orbit
    value: "a 46.6 AU · e 0.12 · i 5.8 deg"
    dim: "q 41.2 AU · Q 52.0 AU · P ~ 318 yr · hot classical Kuiper belt object"
  - label: data
    value: "8 nights, 2004 and 2005"
    dim: "18 positions reported to the MPC · residuals rms 0.23\", max 0.55\""
  - label: brightness
    value: "r 25.3 · H_V ~ 9.5"
    dim: "roughly 42-73 km for albedo 0.15 to 0.05"
  - label: known check
    value: "no match in the lists we could read"
    dim: "2026-12-30 · some teams' lists have no public positions"
  - label: reported
    value: "sent to the MPC, 2026-12-30, held until the MPC verifies the submitter of archival data"
    dim: "submission 2026-12-30T17:30:48.049_0000CTK1"
viewer_data:
  export_pill: "a = 46.6 AU · e = 0.12 · i = 5.8 deg · H_V ~ 9.5"
  el:
    a: 46.6167
    e: 0.11520
    i: 5.8378
    node: 63.9309
    peri: 219.9188
    M0: 37.2854
    n: 0.003098783
    epoch: 2453639.79459
  obs_jd:
    - 2453199.006444
    - 2453199.030059
    - 2453203.994052
    - 2453204.018082
    - 2453204.046134
    - 2453210.045340
    - 2453210.068247
    - 2453639.793843
    - 2453639.848140
    - 2453647.820611
    - 2453647.873932
    - 2453648.759208
    - 2453648.767310
    - 2453651.757279
    - 2453651.780468
    - 2453654.754245
    - 2453654.771333
    - 2453654.779534
  nights:
    - [2453199.006444, 0, T14]
    - [2453199.030059, 0, T14]
    - [2453203.994052, 0, T14]
    - [2453204.018082, 0, T14]
    - [2453204.046134, 0, T14]
    - [2453210.045340, 0, T14]
    - [2453210.068247, 0, T14]
    - [2453639.793843, 0, T14]
    - [2453639.848140, 0, T14]
    - [2453647.820611, 0, T14]
    - [2453647.873932, 0, T14]
    - [2453648.759208, 0, T14]
    - [2453648.767310, 0, T14]
    - [2453651.757279, 0, T14]
    - [2453651.780468, 0, T14]
    - [2453654.754245, 0, T14]
    - [2453654.771333, 0, T14]
    - [2453654.779534, 0, T14]
reproduce:
  command: null
  files:
    - path: findings/code/cfht-d4tnog/astrometry.psv
      label: "ADES PSV astrometry as reported to the MPC (18 CFHT positions)"
    - path: findings/code/cfht-d4tnog/orbit.json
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
- **Seen on 8 reported nights** in 2004 and 2005.
- **One orbit fits all 18 positions:** chi2 24.8 for 30 degrees of freedom, typical miss 0.23", largest 0.55". Three separately written orbit programs agree.
- **It is there on nights that the orbit never used.** The orbit gave the place, and a separate measuring program read the light exactly there: 2 nights, joint signal 5.5. We had asked for 5 before looking. Shifted copies of the same track, 46 for each object, never passed 3.3.
- **It moves like a body beyond Neptune:** 1.7 to 2.5 arcsec per hour on these nights.
- **Weak point.** It rests on the fewest nights of the seven: 8 reported ones and 2 others.
- All images come from one telescope.

Each season left out in turn and predicted from the other:

| Season left out | Distance of the sightings from the prediction | Rise of chi2 when the season is put back |
|---|---|---|
| 2004 | 295.1" | 5.0 for 14 numbers |
| 2005 | 193.3" | 22.5 for 22 numbers |

A large distance means that one season alone leaves the place a year later loosely known. The test is the rise of chi2: for the right object it stays near the number of measured values.

## Measured
Positions as reported to the MPC (UTC). Errors are 1 sigma in arcsec. Sr and Si are the r and i filters. The magnitudes may be 0.1 to 0.3 too bright.

| UTC | RA (deg) | Dec (deg) | rmsRA (") | rmsDec (") | mag | band |
|---|---|---|---|---|---|---|
| 2004-07-12T12:09:16.8Z | 333.612742 | -17.246871 | 0.161 | 0.161 | 25.2 | Si |
| 2004-07-12T12:43:17.1Z | 333.612402 | -17.247017 | 0.149 | 0.149 | 25.5 | Sr |
| 2004-07-17T11:51:26.1Z | 333.542474 | -17.280338 | 0.185 | 0.185 | 25.0 | Si |
| 2004-07-17T12:26:02.3Z | 333.542111 | -17.280503 | 0.179 | 0.179 | 25.2 | Si |
| 2004-07-17T13:06:26.0Z | 333.541615 | -17.280704 | 0.138 | 0.138 | 25.5 | Sr |
| 2004-07-23T13:05:17.4Z | 333.449262 | -17.322649 | 0.228 | 0.228 | 24.8 | Si |
| 2004-07-23T13:38:16.5Z | 333.448885 | -17.322756 | 0.192 | 0.192 | 25.0 | Sr |
| 2005-09-26T07:03:08.0Z | 333.631457 | -17.260241 | 0.176 | 0.176 | 25.0 | Si |
| 2005-09-26T08:21:19.3Z | 333.630604 | -17.260376 | 0.188 | 0.188 | 25.2 | Sr |
| 2005-10-04T07:41:40.8Z | 333.512536 | -17.290908 | 0.109 | 0.109 | 25.1 | Si |
| 2005-10-04T08:58:27.7Z | 333.511620 | -17.291132 | 0.208 | 0.208 | 25.7 | Si |
| 2005-10-05T06:13:15.6Z | 333.499666 | -17.293965 | 0.160 | 0.160 | 25.3 | Sr |
| 2005-10-05T06:24:55.6Z | 333.499556 | -17.293948 | 0.140 | 0.140 | 25.2 | Sr |
| 2005-10-08T06:10:28.9Z | 333.460218 | -17.302961 | 0.141 | 0.141 | 24.9 | Si |
| 2005-10-08T06:43:52.4Z | 333.459964 | -17.303014 | 0.187 | 0.187 | 25.6 | Sr |
| 2005-10-11T06:06:06.8Z | 333.423238 | -17.310749 | 0.258 | 0.258 | 25.0 | Si |
| 2005-10-11T06:30:43.2Z | 333.423075 | -17.310726 | 0.235 | 0.235 | 25.2 | Sr |
| 2005-10-11T06:42:31.7Z | 333.422795 | -17.310721 | 0.220 | 0.220 | 24.8 | Sr |

## Inferred
- **Orbit** (barycentric): a = 46.62 +/- 0.10 AU, e = 0.115 +/- 0.009, i = 5.84 deg, perihelion 41.2 AU, aphelion 52.0 AU, period about 318 years. The MPC will refit it.
- **Class:** hot classical Kuiper belt object, from a, e and i. We have not tested whether a resonance with Neptune holds it.
- **Size:** H_V ~ 9.5 (measured in r, with V - r = 0.5 assumed, no phase correction). That is roughly 42-73 km for albedo 0.15 to 0.05.

## Confidence
Our own AI estimate: checked to depth 6 of 10, strength of the evidence 8 of 10. We found no earlier report in the lists named above, but several teams hold objects without public positions.

## Open questions
- The MPC has not yet designated the object. It holds reports of archival data until the submitter is verified.
- The images are from 2004 to 2005. A later sighting would make the orbit much better.

Based on observations obtained with MegaPrime/MegaCam, a joint project of CFHT and CEA/DAPNIA, at the Canada-France-Hawaii Telescope (CFHT), which is operated by the National Research Council (NRC) of Canada, the Institut National des Sciences de l'Univers of the Centre National de la Recherche Scientifique (CNRS) of France, and the University of Hawaii. This work uses data products of the Canadian Astronomy Data Centre as part of the CFHT Legacy Survey.
