---
id: cfht-d4tnoh
name: D4TNOH
short_description: "Distant object candidate beyond Neptune, about 63-109 km, seen in two seasons of archival CFHT images"
subtitle: "TNO candidate · a = 43.2 AU · e = 0.11 · i = 13.7 deg · CFHT MegaCam 2004-2005"
claim: "Trans-Neptunian object candidate (D4TNOH), by its orbit a hot classical Kuiper belt object, found by an AI-run shift-and-stack search of public CFHT MegaCam images (T14) and measured on 8 nights in 2004 and 2005. One orbit fits all 21 reported positions: a = 43.2 AU, e = 0.11, i = 13.7 deg (barycentric), H_V ~ 8.7 (roughly 63-109 km for albedo 0.15 to 0.05)."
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
  ra_deg: 334.387299
  dec_deg: -17.439695
  epoch_mjd: 53203.49405
identifiers:
  - D4TNOH
  - "MPC submission 2026-12-30T17:30:48.049_0000CTK1"
images:
  crosshair: false
  cutouts:
    - src: findings/assets/cfht-d4tnoh/20040910.webp
      label: "2004-09-10 · r+i · exposures added along the motion · S/N 5.6 · night not used for the orbit, place predicted"
    - src: findings/assets/cfht-d4tnoh/20040914.webp
      label: "2004-09-14 · r+i · exposures added along the motion · S/N 5.9 · night not used for the orbit, place predicted"
    - src: findings/assets/cfht-d4tnoh/20051031.webp
      label: "2005-10-31 · r+i · exposures added along the motion · S/N 7.0 · night not used for the orbit, place predicted"
  cutout_label: "CFHT MegaCam archival images, 12 arcsec wide · dark is bright · everything that stands still taken away, then the exposures of one night added along the motion · two short lines point at the place on the orbit"
summary_rows:
  - label: orbit
    value: "a 43.2 AU · e 0.11 · i 13.7 deg"
    dim: "q 38.4 AU · Q 48.0 AU · P ~ 284 yr · hot classical Kuiper belt object"
  - label: data
    value: "8 nights, 2004 and 2005"
    dim: "21 positions reported to the MPC · residuals rms 0.20\", max 0.66\""
  - label: brightness
    value: "r 25.0 · H_V ~ 8.7"
    dim: "roughly 63-109 km for albedo 0.15 to 0.05"
  - label: known check
    value: "no match in the lists we could read"
    dim: "2026-12-30 · some teams' lists have no public positions"
  - label: reported
    value: "sent to the MPC, 2026-12-30, held until the MPC verifies the submitter of archival data"
    dim: "submission 2026-12-30T17:30:48.049_0000CTK1"
viewer_data:
  export_pill: "a = 43.2 AU · e = 0.11 · i = 13.7 deg · H_V ~ 8.7"
  el:
    a: 43.2311
    e: 0.11105
    i: 13.6721
    node: 356.0489
    peri: 158.4472
    M0: 174.1815
    n: 0.003469829
    epoch: 2453639.79459
  obs_jd:
    - 2453203.994052
    - 2453204.046134
    - 2453231.970163
    - 2453232.009297
    - 2453234.962944
    - 2453234.976215
    - 2453234.989435
    - 2453235.006330
    - 2453235.019149
    - 2453639.793843
    - 2453639.848140
    - 2453642.747194
    - 2453642.772182
    - 2453642.780361
    - 2453647.814008
    - 2453647.840532
    - 2453647.867302
    - 2453648.759208
    - 2453648.767310
    - 2453654.741046
    - 2453654.775432
  nights:
    - [2453203.994052, 0, T14]
    - [2453204.046134, 0, T14]
    - [2453231.970163, 0, T14]
    - [2453232.009297, 0, T14]
    - [2453234.962944, 0, T14]
    - [2453234.976215, 0, T14]
    - [2453234.989435, 0, T14]
    - [2453235.006330, 0, T14]
    - [2453235.019149, 0, T14]
    - [2453639.793843, 0, T14]
    - [2453639.848140, 0, T14]
    - [2453642.747194, 0, T14]
    - [2453642.772182, 0, T14]
    - [2453642.780361, 0, T14]
    - [2453647.814008, 0, T14]
    - [2453647.840532, 0, T14]
    - [2453647.867302, 0, T14]
    - [2453648.759208, 0, T14]
    - [2453648.767310, 0, T14]
    - [2453654.741046, 0, T14]
    - [2453654.775432, 0, T14]
reproduce:
  command: null
  files:
    - path: findings/code/cfht-d4tnoh/astrometry.psv
      label: "ADES PSV astrometry as reported to the MPC (21 CFHT positions)"
    - path: findings/code/cfht-d4tnoh/orbit.json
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
- **One orbit fits all 21 positions:** chi2 23.9 for 36 degrees of freedom, typical miss 0.20", largest 0.66". Three separately written orbit programs agree.
- **It is there on nights that the orbit never used.** The orbit gave the place, and a separate measuring program read the light exactly there: 8 nights, joint signal 12.9. We had asked for 5 before looking. Shifted copies of the same track, 46 for each object, never passed 3.3.
- **It moves like a body beyond Neptune:** 1.7 to 2.7 arcsec per hour on these nights.
- **Weak point.** On 7 November 2005 it gave less light than expected (1.7 times the noise, 5.2 expected), and on 23 October 2005 more than expected; other light helps there. Its brightness may change.
- All images come from one telescope.

Each season left out in turn and predicted from the other:

| Season left out | Distance of the sightings from the prediction | Rise of chi2 when the season is put back |
|---|---|---|
| 2004 | 292.5" | 7.5 for 18 numbers |
| 2005 | 324.5" | 19.2 for 24 numbers |

A large distance means that one season alone leaves the place a year later loosely known. The test is the rise of chi2: for the right object it stays near the number of measured values.

## Measured
Positions as reported to the MPC (UTC). Errors are 1 sigma in arcsec. Sr and Si are the r and i filters. The magnitudes may be 0.1 to 0.3 too bright.

| UTC | RA (deg) | Dec (deg) | rmsRA (") | rmsDec (") | mag | band |
|---|---|---|---|---|---|---|
| 2004-07-17T11:51:26.1Z | 334.387299 | -17.439695 | 0.160 | 0.160 | 24.4 | Si |
| 2004-07-17T13:06:26.0Z | 334.386570 | -17.439974 | 0.170 | 0.170 | 25.3 | Sr |
| 2004-08-14T11:17:02.1Z | 333.942549 | -17.609423 | 0.163 | 0.163 | 24.7 | Si |
| 2004-08-14T12:13:23.3Z | 333.941791 | -17.609626 | 0.119 | 0.119 | 24.8 | Sr |
| 2004-08-17T11:06:38.4Z | 333.889783 | -17.627532 | 0.089 | 0.089 | 24.9 | Si |
| 2004-08-17T11:25:45.0Z | 333.889563 | -17.627641 | 0.112 | 0.112 | 24.9 | Si |
| 2004-08-17T11:44:47.2Z | 333.889343 | -17.627708 | 0.107 | 0.107 | 24.8 | Si |
| 2004-08-17T12:09:06.9Z | 333.889004 | -17.627811 | 0.084 | 0.084 | 24.9 | Sr |
| 2004-08-17T12:27:34.5Z | 333.888765 | -17.627851 | 0.096 | 0.096 | 24.8 | Sr |
| 2005-09-26T07:03:08.0Z | 334.128169 | -17.253180 | 0.161 | 0.161 | 24.9 | Si |
| 2005-09-26T08:21:19.3Z | 334.127422 | -17.253311 | 0.203 | 0.203 | 25.1 | Sr |
| 2005-09-29T05:55:57.6Z | 334.085388 | -17.262953 | 0.106 | 0.106 | 24.6 | Si |
| 2005-09-29T06:31:56.5Z | 334.085046 | -17.262999 | 0.177 | 0.177 | 24.9 | Sr |
| 2005-09-29T06:43:43.2Z | 334.084931 | -17.262987 | 0.162 | 0.162 | 24.7 | Sr |
| 2005-10-04T07:32:10.3Z | 334.015942 | -17.277462 | 0.168 | 0.168 | 24.9 | Si |
| 2005-10-04T08:10:22.0Z | 334.015618 | -17.277582 | 0.123 | 0.123 | 24.8 | Si |
| 2005-10-04T08:48:54.9Z | 334.015221 | -17.277578 | 0.141 | 0.141 | 24.5 | Si |
| 2005-10-05T06:13:15.6Z | 334.003653 | -17.279882 | 0.139 | 0.139 | 25.3 | Sr |
| 2005-10-05T06:24:55.6Z | 334.003547 | -17.279850 | 0.126 | 0.126 | 24.8 | Sr |
| 2005-10-11T05:47:06.4Z | 333.930791 | -17.292625 | 0.190 | 0.190 | 24.7 | Si |
| 2005-10-11T06:36:37.3Z | 333.930149 | -17.292754 | 0.309 | 0.309 | 25.2 | Sr |

## Inferred
- **Orbit** (barycentric): a = 43.23 +/- 0.02 AU, e = 0.111 +/- 0.001, i = 13.67 deg, perihelion 38.4 AU, aphelion 48.0 AU, period about 284 years. The MPC will refit it.
- **Class:** hot classical Kuiper belt object, from a, e and i. We have not tested whether a resonance with Neptune holds it.
- **Size:** H_V ~ 8.7 (measured in r, with V - r = 0.5 assumed, no phase correction). That is roughly 63-109 km for albedo 0.15 to 0.05.

## Confidence
Our own AI estimate: checked to depth 6 of 10, strength of the evidence 9 of 10. We found no earlier report in the lists named above, but several teams hold objects without public positions.

## Open questions
- The MPC has not yet designated the object. It holds reports of archival data until the submitter is verified.
- The images are from 2004 to 2005. A later sighting would make the orbit much better.

Based on observations obtained with MegaPrime/MegaCam, a joint project of CFHT and CEA/DAPNIA, at the Canada-France-Hawaii Telescope (CFHT), which is operated by the National Research Council (NRC) of Canada, the Institut National des Sciences de l'Univers of the Centre National de la Recherche Scientifique (CNRS) of France, and the University of Hawaii. This work uses data products of the Canadian Astronomy Data Centre as part of the CFHT Legacy Survey.
