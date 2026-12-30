---
id: cfht-d4tnof
name: D4TNOF
short_description: "Distant object candidate beyond Neptune, about 41-70 km, seen in two seasons of archival CFHT images"
subtitle: "TNO candidate · a = 43.5 AU · e = 0.18 · i = 6.6 deg · CFHT MegaCam 2004-2005"
claim: "Trans-Neptunian object candidate (D4TNOF), by its orbit a Kuiper belt object near the 7:4 resonance with Neptune, found by an AI-run shift-and-stack search of public CFHT MegaCam images (T14) and measured on 10 nights in 2004 and 2005. One orbit fits all 23 reported positions: a = 43.5 AU, e = 0.18, i = 6.6 deg (barycentric), H_V ~ 9.6 (roughly 41-70 km for albedo 0.15 to 0.05)."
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
  ra_deg: 333.581470
  dec_deg: -18.130759
  epoch_mjd: 53195.51291
identifiers:
  - D4TNOF
  - "MPC submission 2026-12-30T17:30:48.049_0000CTK1"
images:
  crosshair: false
  cutouts:
    - src: findings/assets/cfht-d4tnof/20040617.webp
      label: "2004-06-17 · r · exposures added along the motion · S/N 4.9 · night not used for the orbit, place predicted"
    - src: findings/assets/cfht-d4tnof/20040624.webp
      label: "2004-06-24 · r+i · exposures added along the motion · S/N 7.7 · night not used for the orbit, place predicted"
    - src: findings/assets/cfht-d4tnof/20040709.webp
      label: "2004-07-09 · r · exposures added along the motion · S/N 4.7 · night used for the orbit"
    - src: findings/assets/cfht-d4tnof/20050929.webp
      label: "2005-09-29 · r+i · exposures added along the motion · S/N 3.7 · night not used for the orbit, place predicted"
  cutout_label: "CFHT MegaCam archival images, 12 arcsec wide · dark is bright · everything that stands still taken away, then the exposures of one night added along the motion · two short lines point at the place on the orbit"
summary_rows:
  - label: orbit
    value: "a 43.5 AU · e 0.18 · i 6.6 deg"
    dim: "q 35.6 AU · Q 51.5 AU · P ~ 287 yr · Kuiper belt object near the 7:4 resonance with Neptune"
  - label: data
    value: "10 nights, 2004 and 2005"
    dim: "23 positions reported to the MPC · residuals rms 0.17\", max 0.33\""
  - label: brightness
    value: "r 25.3 · H_V ~ 9.6"
    dim: "roughly 41-70 km for albedo 0.15 to 0.05"
  - label: known check
    value: "no match in the lists we could read"
    dim: "2026-12-30 · some teams' lists have no public positions"
  - label: reported
    value: "sent to the MPC, 2026-12-30, held until the MPC verifies the submitter of archival data"
    dim: "submission 2026-12-30T17:30:48.049_0000CTK1"
viewer_data:
  export_pill: "a = 43.5 AU · e = 0.18 · i = 6.6 deg · H_V ~ 9.6"
  el:
    a: 43.5310
    e: 0.18259
    i: 6.6466
    node: 52.3319
    peri: 186.1615
    M0: 70.1107
    n: 0.003434040
    epoch: 2453592.90565
  obs_jd:
    - 2453196.012906
    - 2453196.057222
    - 2453199.006444
    - 2453199.030059
    - 2453204.008513
    - 2453204.046134
    - 2453592.904909
    - 2453592.917363
    - 2453594.904022
    - 2453594.938478
    - 2453613.831520
    - 2453613.881088
    - 2453613.908297
    - 2453617.858053
    - 2453617.884534
    - 2453617.905803
    - 2453622.842571
    - 2453622.887781
    - 2453624.819657
    - 2453624.839454
    - 2453624.864069
    - 2453639.793843
    - 2453639.848140
  nights:
    - [2453196.012906, 0, T14]
    - [2453196.057222, 0, T14]
    - [2453199.006444, 0, T14]
    - [2453199.030059, 0, T14]
    - [2453204.008513, 0, T14]
    - [2453204.046134, 0, T14]
    - [2453592.904909, 0, T14]
    - [2453592.917363, 0, T14]
    - [2453594.904022, 0, T14]
    - [2453594.938478, 0, T14]
    - [2453613.831520, 0, T14]
    - [2453613.881088, 0, T14]
    - [2453613.908297, 0, T14]
    - [2453617.858053, 0, T14]
    - [2453617.884534, 0, T14]
    - [2453617.905803, 0, T14]
    - [2453622.842571, 0, T14]
    - [2453622.887781, 0, T14]
    - [2453624.819657, 0, T14]
    - [2453624.839454, 0, T14]
    - [2453624.864069, 0, T14]
    - [2453639.793843, 0, T14]
    - [2453639.848140, 0, T14]
reproduce:
  command: null
  files:
    - path: findings/code/cfht-d4tnof/astrometry.psv
      label: "ADES PSV astrometry as reported to the MPC (23 CFHT positions)"
    - path: findings/code/cfht-d4tnof/orbit.json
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
- **Seen on 10 reported nights** in 2004 and 2005.
- **One orbit fits all 23 positions:** chi2 27.6 for 40 degrees of freedom, typical miss 0.17", largest 0.33". Three separately written orbit programs agree.
- **It is there on nights that the orbit never used.** The orbit gave the place, and a separate measuring program read the light exactly there: 7 nights, joint signal 10.2. We had asked for 5 before looking. Shifted copies of the same track, 46 for each object, never passed 3.3.
- **It moves like a body beyond Neptune:** 2.1 to 3.0 arcsec per hour on these nights.
- **Weak point.** The size of the orbit is known only to 0.2 AU. On two nights of November 2006 it gave less light than expected.
- All images come from one telescope.

Each season left out in turn and predicted from the other:

| Season left out | Distance of the sightings from the prediction | Rise of chi2 when the season is put back |
|---|---|---|
| 2004 | 35.1" | 5.6 for 12 numbers |
| 2005 | 152.0" | 23.6 for 34 numbers |

A large distance means that one season alone leaves the place a year later loosely known. The test is the rise of chi2: for the right object it stays near the number of measured values.

## Measured
Positions as reported to the MPC (UTC). Errors are 1 sigma in arcsec. Sr and Si are the r and i filters. The magnitudes may be 0.1 to 0.3 too bright.

| UTC | RA (deg) | Dec (deg) | rmsRA (") | rmsDec (") | mag | band |
|---|---|---|---|---|---|---|
| 2004-07-09T12:18:35.1Z | 333.581470 | -18.130759 | 0.103 | 0.103 | 25.0 | Si |
| 2004-07-09T13:22:24.0Z | 333.580827 | -18.131099 | 0.145 | 0.145 | 25.4 | Sr |
| 2004-07-12T12:09:16.8Z | 333.541117 | -18.150983 | 0.114 | 0.114 | 24.9 | Si |
| 2004-07-12T12:43:17.1Z | 333.540837 | -18.151187 | 0.132 | 0.132 | 25.7 | Sr |
| 2004-07-17T12:12:15.5Z | 333.468544 | -18.185889 | 0.189 | 0.189 | 25.0 | Si |
| 2004-07-17T13:06:26.0Z | 333.467931 | -18.186192 | 0.197 | 0.197 | 25.4 | Sr |
| 2005-08-10T09:43:04.1Z | 334.369259 | -17.859611 | 0.152 | 0.152 | 25.2 | Sr |
| 2005-08-10T10:01:00.2Z | 334.369098 | -17.859604 | 0.131 | 0.131 | 24.8 | Sr |
| 2005-08-12T09:41:47.5Z | 334.331437 | -17.874520 | 0.188 | 0.188 | 24.9 | Si |
| 2005-08-12T10:31:24.5Z | 334.330647 | -17.874775 | 0.180 | 0.180 | 25.2 | Sr |
| 2005-08-31T07:57:23.3Z | 333.962396 | -18.009079 | 0.119 | 0.119 | 24.4 | Si |
| 2005-08-31T09:08:46.0Z | 333.961381 | -18.009386 | 0.142 | 0.142 | 24.6 | Si |
| 2005-08-31T09:47:56.9Z | 333.960810 | -18.009546 | 0.216 | 0.216 | 25.4 | Sr |
| 2005-09-04T08:35:35.8Z | 333.884182 | -18.035149 | 0.098 | 0.098 | 25.2 | Si |
| 2005-09-04T09:13:43.7Z | 333.883621 | -18.035327 | 0.231 | 0.231 | 25.4 | Si |
| 2005-09-04T09:44:21.4Z | 333.883217 | -18.035473 | 0.128 | 0.128 | 25.6 | Sr |
| 2005-09-09T08:13:18.1Z | 333.788935 | -18.065642 | 0.154 | 0.154 | 25.1 | Si |
| 2005-09-09T09:18:24.3Z | 333.788107 | -18.065892 | 0.257 | 0.257 | 25.4 | Sr |
| 2005-09-11T07:40:18.4Z | 333.751950 | -18.077186 | 0.122 | 0.122 | 24.7 | Si |
| 2005-09-11T08:08:48.8Z | 333.751597 | -18.077155 | 0.287 | 0.287 | 24.9 | Si |
| 2005-09-11T08:44:15.6Z | 333.751108 | -18.077381 | 0.163 | 0.163 | 25.3 | Sr |
| 2005-09-26T07:03:08.0Z | 333.490496 | -18.151119 | 0.151 | 0.151 | 24.8 | Si |
| 2005-09-26T08:21:19.3Z | 333.489532 | -18.151271 | 0.275 | 0.275 | 25.4 | Sr |

## Inferred
- **Orbit** (barycentric): a = 43.53 +/- 0.22 AU, e = 0.183 +/- 0.014, i = 6.65 deg, perihelion 35.6 AU, aphelion 51.5 AU, period about 287 years. The MPC will refit it.
- **Class:** Kuiper belt object near the 7:4 resonance with Neptune, from a, e and i. We have not tested whether a resonance with Neptune holds it.
- **Size:** H_V ~ 9.6 (measured in r, with V - r = 0.5 assumed, no phase correction). That is roughly 41-70 km for albedo 0.15 to 0.05.

## Confidence
Our own AI estimate: checked to depth 6 of 10, strength of the evidence 9 of 10. We found no earlier report in the lists named above, but several teams hold objects without public positions.

## Open questions
- The MPC has not yet designated the object. It holds reports of archival data until the submitter is verified.
- The images are from 2004 to 2005. A later sighting would make the orbit much better.

Based on observations obtained with MegaPrime/MegaCam, a joint project of CFHT and CEA/DAPNIA, at the Canada-France-Hawaii Telescope (CFHT), which is operated by the National Research Council (NRC) of Canada, the Institut National des Sciences de l'Univers of the Centre National de la Recherche Scientifique (CNRS) of France, and the University of Hawaii. This work uses data products of the Canadian Astronomy Data Centre as part of the CFHT Legacy Survey.
