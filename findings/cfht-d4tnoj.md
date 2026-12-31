---
id: cfht-d4tnoj
name: D4TNOJ
short_description: "Distant object candidate beyond Neptune, about 47-81 km, seen in two seasons of archival CFHT images"
subtitle: "TNO candidate · a = 45.7 AU · e = 0.13 · i = 17.4 deg · CFHT MegaCam 2006-2007"
claim: "Trans-Neptunian object candidate (D4TNOJ), by its orbit a hot classical Kuiper belt object, found by an AI-run shift-and-stack search of public CFHT MegaCam images (T14) and measured on 15 nights in 2006 and 2007. One orbit fits all 25 reported positions: a = 45.7 AU, e = 0.13, i = 17.4 deg (barycentric), H_V ~ 9.3 (roughly 47-81 km for albedo 0.15 to 0.05)."
claim_type: new candidate
status: reported
kind: trans-neptunian-object
uat:
  - Trans-Neptunian objects
  - Kuiper belt
moving: true
discoverer: "Danielius Stasiulis (@xndanius)"
discovered_date: "2026-12-30"
viewer: solar-orbit
coords:
  ra_deg: 334.191617
  dec_deg: -17.555103
  epoch_mjd: 53935.51258
identifiers:
  - D4TNOJ
  - "MPC submission 2026-12-31T09:29:31.309_0000CTUa"
images:
  crosshair: false
  cutouts:
    - src: findings/assets/cfht-d4tnoj/20060723.webp
      label: "2006-07-23 · r+i · exposures added along the motion · S/N 5.8 · place predicted from the other nights"
    - src: findings/assets/cfht-d4tnoj/20060820.webp
      label: "2006-08-20 · r+i · exposures added along the motion · S/N 7.6 · place predicted from the other nights"
    - src: findings/assets/cfht-d4tnoj/20060901.webp
      label: "2006-09-01 · r+i · exposures added along the motion · S/N 8.1 · place predicted from the other nights"
    - src: findings/assets/cfht-d4tnoj/20071109.webp
      label: "2007-11-09 · r · exposures added along the motion · S/N 6.1 · place predicted along the thin line that 2006 allows"
  cutout_label: "CFHT MegaCam archival images, 12 arcsec wide, north up · dark is bright · everything that stands still taken away, the exposures of one night added along the motion and smoothed to the size of a star · two short lines point at the predicted place"
summary_rows:
  - label: orbit
    value: "a 45.7 AU · e 0.13 · i 17.4 deg"
    dim: "q 39.9 AU · Q 51.4 AU · P ~ 308 yr · hot classical Kuiper belt object"
  - label: data
    value: "15 nights, 2006 and 2007"
    dim: "25 positions reported to the MPC · residuals rms 0.13\", max 0.22\""
  - label: brightness
    value: "r 25.0 · H_V ~ 9.3"
    dim: "roughly 47-81 km for albedo 0.15 to 0.05"
  - label: known check
    value: "no match in the lists we could read"
    dim: "2026-12-31 · some teams' lists have no public positions"
  - label: reported
    value: "sent to the MPC, 2026-12-31, held until the MPC verifies the submitter of archival data"
    dim: "submission 2026-12-31T09:29:31.309_0000CTUa"
viewer_data:
  export_pill: "a = 45.7 AU · e = 0.13 · i = 17.4 deg · H_V ~ 9.3"
  el:
    a: 45.6709
    e: 0.12647
    i: 17.3840
    node: 128.4069
    peri: 145.0137
    M0: 45.0947
    n: 0.003195540
    epoch: 2453963.91376
  obs_jd:
    - 2453936.012584
    - 2453940.002337
    - 2453943.926853
    - 2453943.946644
    - 2453944.000616
    - 2453946.965582
    - 2453946.977862
    - 2453963.899259
    - 2453963.937602
    - 2453967.891581
    - 2453967.914608
    - 2453970.869227
    - 2453970.888987
    - 2453970.909936
    - 2453975.918337
    - 2453979.895201
    - 2453979.907426
    - 2454389.746875
    - 2454392.817985
    - 2454392.839727
    - 2454407.784591
    - 2454413.803330
    - 2454413.807365
    - 2454417.746293
    - 2454419.758110
  nights:
    - [2453936.012584, 0, T14]
    - [2453940.002337, 0, T14]
    - [2453943.926853, 0, T14]
    - [2453943.946644, 0, T14]
    - [2453944.000616, 0, T14]
    - [2453946.965582, 0, T14]
    - [2453946.977862, 0, T14]
    - [2453963.899259, 0, T14]
    - [2453963.937602, 0, T14]
    - [2453967.891581, 0, T14]
    - [2453967.914608, 0, T14]
    - [2453970.869227, 0, T14]
    - [2453970.888987, 0, T14]
    - [2453970.909936, 0, T14]
    - [2453975.918337, 0, T14]
    - [2453979.895201, 0, T14]
    - [2453979.907426, 0, T14]
    - [2454389.746875, 0, T14]
    - [2454392.817985, 0, T14]
    - [2454392.839727, 0, T14]
    - [2454407.784591, 0, T14]
    - [2454413.803330, 0, T14]
    - [2454413.807365, 0, T14]
    - [2454417.746293, 0, T14]
    - [2454419.758110, 0, T14]
reproduce:
  command: null
  files:
    - path: findings/code/cfht-d4tnoj/astrometry.psv
      label: "ADES PSV astrometry as reported to the MPC (25 CFHT positions)"
    - path: findings/code/cfht-d4tnoj/orbit.json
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
    - "MPC list of distant orbits, 30 Dec 2026 (10,438 orbits), by orbit and by place"
    - "MPC Isolated Tracklet File, 30 Dec 2026 (2.0 million rows in this part of the sky)"
    - "Skydex, 2026-12-31: every public position table in this part of the sky; the nearest body (DSO0716) never comes closer than 14 arcmin"
    - "Giorgi 2026 (Zenodo 25157200, 2,230 bodies), by orbit; 29 of them have no orbit in the table"
    - "Huang et al. and Cerati (arXiv:2611.14330 v6), by place"
  result: "We found no earlier report. Not read, because the positions are not public: about 110 objects of Cerati, 34 of Brian Jordan, 23 of Yoran Scholiers and 36 of Yevhenii Tarnopolskyi. Cerati also searched CFHT images, so one of these lists may already hold this object."
reported_to: "IAU Minor Planet Center, 2026-12-31, submission 2026-12-31T09:29:31.309_0000CTUa, held until the MPC verifies the submitter of archival data"
---

## Evidence
- **How it was found.** A shift-and-stack search (run by Claude, Anthropic, under my direction) adds the exposures of one night along many possible motions and lists what stands out. Sightings of different nights are then joined into one orbit.
- **Seen on 15 nights** in 2006 and 2007.
- **One orbit fits all 25 positions:** chi2 43.9 for 44 degrees of freedom (the errors were widened by 9 percent), typical miss 0.13", largest 0.22".
- **It is there in a second season that the search never used.** The nights of 2006 left only a thin line of possible places in October and November 2007. A separate measuring program added the images of six nights of 2007 along that line and found the light on it: joint signal 8.8. None of 940 equal searches nearby reached it; the strongest gave 3.9.
- **It moves like a body beyond Neptune:** 0.3 to 3.0 arcsec per hour on these nights.
- **Weak point.** It is faint on every single night of 2007, 3 to 6 times the noise. Only the nights together make the second season certain.
- All images come from one telescope.

Each season left out in turn and predicted from the other:

| Season left out | Distance of the sightings from the prediction | Rise of chi2 when the season is put back |
|---|---|---|
| 2006 | 18.1" | 36.7 for 34 numbers |
| 2007 | 49.2" | 13.1 for 16 numbers |

A large distance means that one season alone leaves the place a year later loosely known. The test is the rise of chi2: for the right object it stays near the number of measured values.

## Measured
Positions as reported to the MPC (UTC). Errors are 1 sigma in arcsec. Sr and Si are the r and i filters; no filter means both together. The magnitudes may be 0.1 to 0.3 too bright.

| UTC | RA (deg) | Dec (deg) | rmsRA (") | rmsDec (") | mag | band |
|---|---|---|---|---|---|---|
| 2006-07-19T12:18:07.3Z | 334.191617 | -17.555103 | 0.136 | 0.136 | - | - |
| 2006-07-23T12:03:21.9Z | 334.130648 | -17.587890 | 0.090 | 0.090 | 25.0 | Sr |
| 2006-07-27T10:14:40.1Z | 334.067274 | -17.620704 | 0.090 | 0.090 | 25.0 | Si |
| 2006-07-27T10:43:10.0Z | 334.067014 | -17.620829 | 0.083 | 0.083 | 24.6 | Si |
| 2006-07-27T12:00:53.2Z | 334.066072 | -17.621348 | 0.126 | 0.126 | 25.2 | Sr |
| 2006-07-30T11:10:26.3Z | 334.016179 | -17.646398 | 0.100 | 0.100 | 25.2 | Sr |
| 2006-07-30T11:28:07.3Z | 334.016006 | -17.646492 | 0.089 | 0.089 | 25.2 | Sr |
| 2006-08-16T09:34:56.0Z | 333.707792 | -17.790307 | 0.091 | 0.091 | 24.8 | Si |
| 2006-08-16T10:30:08.8Z | 333.707029 | -17.790624 | 0.100 | 0.100 | 24.9 | Sr |
| 2006-08-20T09:23:52.6Z | 333.631277 | -17.823540 | 0.075 | 0.075 | 24.6 | Si |
| 2006-08-20T09:57:02.1Z | 333.630786 | -17.823708 | 0.080 | 0.080 | 25.0 | Sr |
| 2006-08-23T08:51:41.2Z | 333.573790 | -17.847896 | 0.077 | 0.077 | 24.6 | Si |
| 2006-08-23T09:20:08.5Z | 333.573419 | -17.848106 | 0.100 | 0.100 | 24.9 | Si |
| 2006-08-23T09:50:18.5Z | 333.572948 | -17.848232 | 0.111 | 0.111 | 25.5 | Sr |
| 2006-08-28T10:02:24.3Z | 333.476193 | -17.888276 | 0.080 | 0.080 | 24.9 | Sr |
| 2006-09-01T09:29:05.4Z | 333.399791 | -17.919045 | 0.083 | 0.083 | 24.9 | Sr |
| 2006-09-01T09:46:41.6Z | 333.399581 | -17.919169 | 0.083 | 0.083 | 24.8 | Sr |
| 2007-10-16T05:55:30.0Z | 334.152069 | -18.041218 | 0.118 | 0.118 | 25.4 | Sr |
| 2007-10-19T07:37:53.9Z | 334.120731 | -18.048445 | 0.098 | 0.098 | 24.8 | Sr |
| 2007-10-19T08:09:12.4Z | 334.120468 | -18.048512 | 0.128 | 0.128 | 25.3 | Sr |
| 2007-11-03T06:49:48.7Z | 334.014700 | -18.063431 | 0.116 | 0.116 | 25.1 | Sr |
| 2007-11-09T07:16:47.7Z | 333.995385 | -18.059661 | 0.093 | 0.093 | 24.7 | Sr |
| 2007-11-09T07:22:36.3Z | 333.995389 | -18.059726 | 0.115 | 0.115 | 25.1 | Sr |
| 2007-11-13T05:54:39.7Z | 333.990522 | -18.054174 | 0.139 | 0.139 | 25.5 | Sr |
| 2007-11-15T06:11:40.7Z | 333.990413 | -18.050456 | 0.146 | 0.146 | 25.4 | Sr |

## Inferred
- **Orbit** (barycentric): a = 45.67 +/- 0.06 AU, e = 0.126 +/- 0.005, i = 17.38 deg, perihelion 39.9 AU, aphelion 51.4 AU, period about 308 years. The MPC will refit it.
- **Class:** hot classical Kuiper belt object, from a, e and i. We have not tested whether a resonance with Neptune holds it.
- **Size:** H_V ~ 9.3 (measured in r, with V - r = 0.5 assumed, no phase correction). That is roughly 47-81 km for albedo 0.15 to 0.05.

## Confidence
Our own AI estimate: checked to depth 6 of 10, strength of the evidence 9 of 10. We found no earlier report in the lists named above, but several teams hold objects without public positions.

## Open questions
- The MPC has not yet designated the object. It holds reports of archival data until the submitter is verified.
- The images are from 2006 and 2007. A later sighting would make the orbit much better.

Based on observations obtained with MegaPrime/MegaCam, a joint project of CFHT and CEA/DAPNIA, at the Canada-France-Hawaii Telescope (CFHT), which is operated by the National Research Council (NRC) of Canada, the Institut National des Sciences de l'Univers of the Centre National de la Recherche Scientifique (CNRS) of France, and the University of Hawaii. This work uses data products of the Canadian Astronomy Data Centre as part of the CFHT Legacy Survey.
