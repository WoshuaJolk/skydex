---
id: decam-dtn0038
name: DTN0038
short_description: "Distant object candidate beyond Neptune, about 30-52 km, seen in 5 seasons of archival DECam images"
subtitle: "TNO candidate · a = 44.2 AU · e = 0.069 · i = 1.9 deg · DECam 2019-2025"
claim: "Trans-Neptunian object candidate (DTN0038), by its orbit a cold classical Kuiper belt object, found by an AI-run shift-and-stack search of public CTIO DECam (W84) images and measured on 5 nights from 2019 to 2025. One orbit fits all 11 reported positions: a = 44.2 AU, e = 0.069, i = 1.9 deg (barycentric), H_V ~ 10.3 (roughly 30-52 km for albedo 0.15 to 0.05)."
claim_type: new candidate
status: reported
kind: trans-neptunian-object
moving: true
discoverer: "Danielius Stasiulis (@xndanius)"
discovered_date: "2026-12-24"
viewer: solar-orbit
coords:
  ra_deg: 352.7078915
  dec_deg: -4.4470766
  epoch_mjd: 58755.05810
identifiers:
  - DTN0038
  - "MPC submission 2026-12-30T16:59:22.267_0000CTJu"
images:
  crosshair: false
  cutouts:
    - src: findings/assets/decam-dtn0038/stack_20190928.webp
      label: "night of 2019-09-28 · VR · 96 exposures added along the motion · S/N 9.7 in the circle"
    - src: findings/assets/decam-dtn0038/stack_20211003.webp
      label: "night of 2021-10-03 · VR · 100 exposures added along the motion · S/N 6.6 in the circle"
    - src: findings/assets/decam-dtn0038/stack_20220823.webp
      label: "night of 2022-08-23 · VR · 115 exposures added along the motion · S/N 8.7 in the circle"
    - src: findings/assets/decam-dtn0038/stack_20251011.webp
      label: "night of 2025-10-11 · VR · 167 exposures added along the motion · S/N 7.5 in the circle"
    - src: findings/assets/decam-dtn0038/empty_20190928_20201016.webp
      label: "place of 2019-09-28 seen on 2020-10-16 · VR · 96 exposures, treated the same way · S/N -0.2 in the middle, the object would have about 8.8"
    - src: findings/assets/decam-dtn0038/empty_20220823_20230916.webp
      label: "place of 2022-08-23 seen on 2023-09-16 · g+i+r · 175 exposures, treated the same way · S/N 0.8 in the middle, the object would have about 5.0"
  cutout_label: "CTIO DECam (W84) archival images · everything that stands still taken away, then the exposures of one night added along the motion of the object · red circle marks the place on the orbit · dates are local dates in Chile"
summary_rows:
  - label: orbit
    value: "a 44.2 AU · e 0.069 · i 1.9 deg"
    dim: "q 41.2 AU · Q 47.3 AU · P ~ 294 yr · cold classical Kuiper belt object"
  - label: data
    value: "5 nights, 2019, 2020, 2021, 2022, 2025"
    dim: "11 positions reported to the MPC · residuals rms 0.16\", max 0.22\""
  - label: brightness
    value: "H_V ~ 10.3"
    dim: "roughly 30-52 km for albedo 0.15 to 0.05"
  - label: known check
    value: "no match in the lists we could read"
    dim: "2026-12-30 · some teams' lists have no public positions"
  - label: reported
    value: "sent to the MPC, 2026-12-30, held until the MPC verifies the submitter of archival data"
    dim: "submission 2026-12-30T16:59:22.267_0000CTJu"
viewer_data:
  export_pill: "a = 44.2 AU · e = 0.069 · i = 1.9 deg · H_V ~ 10.3"
  el:
    a: 44.2336
    e: 0.06890
    i: 1.8592
    node: 30.6532
    peri: 278.6838
    M0: 40.0691
    n: 0.003352541
    epoch: 2459553.09904
  obs_jd:
    - 2458755.558100
    - 2458755.611555
    - 2458755.656360
    - 2459140.553020
    - 2459140.634302
    - 2459491.552907
    - 2459491.637924
    - 2459815.743375
    - 2459815.869194
    - 2460960.576091
    - 2460960.687765
  nights:
    - [2458755.558100, 0, W84]
    - [2458755.611555, 0, W84]
    - [2458755.656360, 0, W84]
    - [2459140.553020, 0, W84]
    - [2459140.634302, 0, W84]
    - [2459491.552907, 0, W84]
    - [2459491.637924, 0, W84]
    - [2459815.743375, 0, W84]
    - [2459815.869194, 0, W84]
    - [2460960.576091, 0, W84]
    - [2460960.687765, 0, W84]
reproduce:
  command: null
  files:
    - path: findings/code/decam-dtn0038/astrometry.psv
      label: "ADES PSV astrometry as reported to the MPC (11 DECam positions)"
    - path: findings/code/decam-dtn0038/orbit.json
      label: "Fitted barycentric state vector and covariance"
  data_inputs: "DECam InstCal images from the NOIRLab Astro Data Archive: programs 2019A-0337, 2025B-213846"
credit:
  observed_by: "CTIO 4-m Blanco DECam: DEEP program 2019A-0337 (PI D. Trilling) and 2025B-213846 (PI Pandey)"
  measured_by: "Danielius Stasiulis with Claude (Anthropic)"
  found_by: "Danielius Stasiulis with Claude (Anthropic)"
data:
  survey: "CTIO 4-m Blanco DECam (W84)"
  release: "DECam InstCal via the NOIRLab Astro Data Archive"
  usage_rules: "Public archival data"
known_check:
  date: "2026-12-30"
  sources:
    - "MPC list of distant orbits, 30 Dec 2026 (10,438 orbits), by orbit and by place in 2022 and 2025"
    - "MPC Isolated Tracklet File, 30 Dec 2026, along the orbit from 2010 on (744,919 rows in this part of the sky)"
    - "Skydex, 30 Dec 2026: every distant orbit and every public position file, moved to the same dates"
    - "Huang et al. (Hugging Face, huangzs/decam-tno-candidates, 510 candidates and 346 bodies from Rubin data), Giorgi 2026 and Cerati (arXiv:2611.14330 v6), by place"
  result: "We found no earlier report. Not read, because the positions are not public: about 110 objects of Cerati, 34 of Brian Jordan, 23 of Yoran Scholiers, 36 of Yevhenii Tarnopolskyi, and the unpublished objects of the DEEP team, whose images these mostly are. One of those teams may already hold this object."
reported_to: "IAU Minor Planet Center, 2026-12-30, submission 2026-12-30T16:59:22.267_0000CTJu, held until the MPC verifies the submitter of archival data"
---

## Evidence
- **How it was found.** A shift-and-stack search (run by Claude, Anthropic, under my direction) adds the exposures of one night along many possible motions and lists what stands out. A linking program then joins sightings of different nights into one orbit. A second, separately written linking program found the same object.
- **Seen on 5 reported nights** in 5 seasons (2019, 2020, 2021, 2022 and 2025). Signal of the whole night divided by the noise: 11.2 (2019-09-28), 7.9 (2020-10-17), 7.6 (2021-10-03), 10.5 (2022-08-23), 8.6 (2025-10-11).
- **One orbit fits all 11 positions:** chi2 7.73 for 16 degrees of freedom, typical miss 0.16", largest 0.22". A second orbit program gives a = 44.23 AU, e = 0.069, i = 1.86 deg.
- **Two measuring programs.** Every reported position comes from its own group of exposures, and that group has a signal of at least 4 times the noise in both programs.
- **Empty when the object is elsewhere.** Two pictures show the same place on another night, treated the same way. Nothing stands in the circle.
- **It moves like a body beyond Neptune:** 2.5 to 3.0 arcsec per hour on these nights. Main-belt asteroids here move 20 to 35.
- **Weak point.** It is faint on every night (S/N 7.6 to 11.2 for whole nights). Without 2025 the other years predict its place only to several arcseconds.
- Both measuring programs use the same DECam images.

Each season left out in turn and predicted from the others:

| Season left out | Distance of the sightings from the prediction | Rise of chi2 when the season is put back |
|---|---|---|
| 2019 | 0.47" | 4.3 for 6 numbers |
| 2020 | 0.17" | 1.7 for 4 numbers |
| 2021 | 0.17" | 1.6 for 4 numbers |
| 2022 | 0.43" | 2.1 for 4 numbers |
| 2025 | 7.39" | 1.6 for 4 numbers |

A large distance means that the other seasons alone leave the place loosely known. The test is the rise of chi2: for the right object it stays near the number of measured values.

## Measured
Positions as reported to the MPC. Times are UTC, one day later than the Chilean evening dates used above. Errors are 1 sigma in arcsec. Magnitudes (VR) are given for nights in the VR filter.

| UTC | RA (deg) | Dec (deg) | rmsRA (") | rmsDec (") | VR mag |
|---|---|---|---|---|---|
| 2019-09-29T01:23:39.863Z | 352.7078915 | -4.4470766 | 0.183 | 0.221 | 26.15 |
| 2019-09-29T02:40:38.383Z | 352.7069557 | -4.4473777 | 0.192 | 0.190 | 25.82 |
| 2019-09-29T03:45:09.494Z | 352.7061771 | -4.4477265 | 0.200 | 0.188 | 26.16 |
| 2020-10-18T01:16:20.956Z | 353.6457776 | -4.0001454 | 0.151 | 0.182 | 26.47 |
| 2020-10-18T03:13:23.723Z | 353.6444864 | -4.0005981 | 0.154 | 0.183 | 26.63 |
| 2021-10-04T01:16:11.150Z | 355.1473047 | -3.3197213 | 0.156 | 0.179 | 26.59 |
| 2021-10-04T03:18:36.611Z | 355.1457446 | -3.3203798 | 0.146 | 0.168 | 26.47 |
| 2022-08-24T05:50:27.632Z | 357.1466575 | -2.4195150 | 0.155 | 0.165 | 25.96 |
| 2022-08-24T08:51:38.328Z | 357.1445507 | -2.4203481 | 0.136 | 0.145 | 25.95 |
| 2025-10-12T01:49:34.299Z | 0.0318192 | -1.0418326 | 0.273 | 0.284 | 26.31 |
| 2025-10-12T04:30:22.904Z | 0.0297734 | -1.0426166 | 0.239 | 0.253 | 26.01 |

## Inferred
- **Orbit** (barycentric): a = 44.234 +/- 0.007 AU, e = 0.0689, i = 1.859 deg, perihelion 41.2 AU, aphelion 47.3 AU, period about 294 years. The MPC will refit it.
- **Class:** cold classical Kuiper belt object, from a, e and i. In our calculation over one million years it does not lock into a resonance with Neptune.
- **Size:** H_V ~ 10.3 (measured in VR, with V - VR = 0.25 assumed, no phase correction). That is roughly 30-52 km for albedo 0.15 to 0.05.

## Confidence
Our own AI estimate: checked to depth 6 of 10, strength of the evidence 8 of 10. We found no earlier report in the lists named above, but several teams hold objects from the same images without public positions.

## Open questions
- The MPC has not yet designated the object. It holds reports of archival data until the submitter is verified.
- A further season, or a large telescope, would confirm it independently.

This research uses DECam data distributed by the Astro Data Archive at NSF NOIRLab.
