---
id: decam-dtn0035
name: DTN0035
short_description: "Distant object candidate beyond Neptune, about 47-82 km, seen in 5 seasons of archival DECam images"
subtitle: "TNO candidate · a = 43.3 AU · e = 0.062 · i = 1.7 deg · DECam 2020-2025"
claim: "Trans-Neptunian object candidate (DTN0035), by its orbit a cold classical Kuiper belt object, found by an AI-run shift-and-stack search of public CTIO DECam (W84) images and measured on 6 nights from 2020 to 2025. One orbit fits all 18 reported positions: a = 43.3 AU, e = 0.062, i = 1.7 deg (barycentric), H_V ~ 9.3 (roughly 47-82 km for albedo 0.15 to 0.05)."
claim_type: new candidate
status: reported
kind: trans-neptunian-object
moving: true
discoverer: "Danielius Stasiulis (@xndanius)"
discovered_date: "2026-12-25"
viewer: solar-orbit
coords:
  ra_deg: 353.0899004
  dec_deg: -4.6806496
  epoch_mjd: 59138.04792
identifiers:
  - DTN0035
  - "MPC submission 2026-12-30T16:59:22.267_0000CTJu"
images:
  crosshair: false
  cutouts:
    - src: findings/assets/decam-dtn0035/stack_20201015.webp
      label: "night of 2020-10-15 · VR · 100 exposures added along the motion · S/N 17.5 in the circle"
    - src: findings/assets/decam-dtn0035/stack_20211006.webp
      label: "night of 2021-10-06 · VR · 97 exposures added along the motion · S/N 18.4 in the circle"
    - src: findings/assets/decam-dtn0035/stack_20220823.webp
      label: "night of 2022-08-23 · VR · 115 exposures added along the motion · S/N 22.9 in the circle"
    - src: findings/assets/decam-dtn0035/stack_20251013.webp
      label: "night of 2025-10-13 · VR · 159 exposures added along the motion · S/N 22.9 in the circle"
    - src: findings/assets/decam-dtn0035/empty_20201015_20190829.webp
      label: "place of 2020-10-15 seen on 2019-08-29 · VR · 99 exposures, treated the same way · S/N -0.1 in the middle, the object would have about 37.1"
    - src: findings/assets/decam-dtn0035/empty_20220823_20230916.webp
      label: "place of 2022-08-23 seen on 2023-09-16 · g+i+r · 176 exposures, treated the same way · S/N 0.9 in the middle, the object would have about 14.1"
  cutout_label: "CTIO DECam (W84) archival images · everything that stands still taken away, then the exposures of one night added along the motion of the object · red circle marks the place on the orbit · dates are local dates in Chile"
summary_rows:
  - label: orbit
    value: "a 43.3 AU · e 0.062 · i 1.7 deg"
    dim: "q 40.6 AU · Q 46.0 AU · P ~ 284 yr · cold classical Kuiper belt object"
  - label: data
    value: "6 nights, 2020, 2021, 2022, 2023, 2025"
    dim: "18 positions reported to the MPC · residuals rms 0.13\", max 0.31\""
  - label: brightness
    value: "H_V ~ 9.3"
    dim: "roughly 47-82 km for albedo 0.15 to 0.05"
  - label: known check
    value: "no match in the lists we could read"
    dim: "2026-12-30 · some teams' lists have no public positions"
  - label: reported
    value: "sent to the MPC, 2026-12-30, held until the MPC verifies the submitter of archival data"
    dim: "submission 2026-12-30T16:59:22.267_0000CTJu"
viewer_data:
  export_pill: "a = 43.3 AU · e = 0.062 · i = 1.7 deg · H_V ~ 9.3"
  el:
    a: 43.2559
    e: 0.06235
    i: 1.6501
    node: 105.0704
    peri: 237.9664
    M0: 11.2663
    n: 0.003466853
    epoch: 2459969.99853
  obs_jd:
    - 2459138.547924
    - 2459138.608182
    - 2459138.658125
    - 2459494.540519
    - 2459494.588603
    - 2459494.640184
    - 2459815.743375
    - 2459815.798610
    - 2459815.869194
    - 2460203.603475
    - 2460203.664180
    - 2460203.711552
    - 2460204.608592
    - 2460204.704203
    - 2460204.792335
    - 2460962.549635
    - 2460962.616369
    - 2460962.714027
  nights:
    - [2459138.547924, 0, W84]
    - [2459138.608182, 0, W84]
    - [2459138.658125, 0, W84]
    - [2459494.540519, 0, W84]
    - [2459494.588603, 0, W84]
    - [2459494.640184, 0, W84]
    - [2459815.743375, 0, W84]
    - [2459815.798610, 0, W84]
    - [2459815.869194, 0, W84]
    - [2460203.603475, 0, W84]
    - [2460203.664180, 0, W84]
    - [2460203.711552, 0, W84]
    - [2460204.608592, 0, W84]
    - [2460204.704203, 0, W84]
    - [2460204.792335, 0, W84]
    - [2460962.549635, 0, W84]
    - [2460962.616369, 0, W84]
    - [2460962.714027, 0, W84]
reproduce:
  command: null
  files:
    - path: findings/code/decam-dtn0035/astrometry.psv
      label: "ADES PSV astrometry as reported to the MPC (18 DECam positions)"
    - path: findings/code/decam-dtn0035/orbit.json
      label: "Fitted barycentric state vector and covariance"
  data_inputs: "DECam InstCal images from the NOIRLab Astro Data Archive: programs 2019A-0337, 2022B-563562, 2025B-213846"
credit:
  observed_by: "CTIO 4-m Blanco DECam: DEEP program 2019A-0337 (PI D. Trilling) and 2022B-563562 (PI Pena) and 2025B-213846 (PI Pandey)"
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
- **Seen on 6 reported nights** in 5 seasons (2020, 2021, 2022, 2023 and 2025). Signal of the whole night divided by the noise: 21.9 (2020-10-15), 22.5 (2021-10-06), 27.7 (2022-08-23), 16.1 (2023-09-15), 18.4 (2023-09-16), 24.6 (2025-10-13).
- **One orbit fits all 18 positions:** chi2 37.11 for 30 degrees of freedom, typical miss 0.13", largest 0.31". A second orbit program gives a = 43.26 AU, e = 0.062, i = 1.65 deg.
- **Two measuring programs.** Every reported position comes from its own group of exposures, and that group has a signal of at least 4 times the noise in both programs.
- **Empty when the object is elsewhere.** Two pictures show the same place on another night, treated the same way. Nothing stands in the circle.
- **It moves like a body beyond Neptune:** 2.6 to 3.2 arcsec per hour on these nights. Main-belt asteroids here move 20 to 35.
- **Second telescope.** In public pictures of the VLT Survey Telescope (program 114.27TW.001) light stands 0.23 arcsec from the predicted place in October 2024 (S/N 6.2), and again in November 2024 (S/N 4.7, 0.6 arcsec from it). These places are not in the report.
- Both measuring programs use the same DECam images.

Each season left out in turn and predicted from the others:

| Season left out | Distance of the sightings from the prediction | Rise of chi2 when the season is put back |
|---|---|---|
| 2020 | 0.35" | 8.4 for 6 numbers |
| 2021 | 0.22" | 15.4 for 6 numbers |
| 2022 | 0.39" | 9.1 for 6 numbers |
| 2023 | 0.22" | 23.7 for 12 numbers |
| 2025 | 0.65" | 15.6 for 6 numbers |

A large distance means that the other seasons alone leave the place loosely known. The test is the rise of chi2: for the right object it stays near the number of measured values.

## Measured
Positions as reported to the MPC. Times are UTC, one day later than the Chilean evening dates used above. Errors are 1 sigma in arcsec. Magnitudes (VR) are given for nights in the VR filter.

| UTC | RA (deg) | Dec (deg) | rmsRA (") | rmsDec (") | VR mag |
|---|---|---|---|---|---|
| 2020-10-16T01:09:00.675Z | 353.0899004 | -4.6806496 | 0.080 | 0.089 | 24.99 |
| 2020-10-16T02:35:46.950Z | 353.0889118 | -4.6810202 | 0.080 | 0.084 | 25.19 |
| 2020-10-16T03:47:41.958Z | 353.0881026 | -4.6813256 | 0.089 | 0.095 | 24.95 |
| 2021-10-07T00:58:20.866Z | 354.6071892 | -4.0491289 | 0.073 | 0.072 | 25.05 |
| 2021-10-07T02:07:35.320Z | 354.6063233 | -4.0495415 | 0.073 | 0.073 | 25.11 |
| 2021-10-07T03:21:51.881Z | 354.6053747 | -4.0499298 | 0.066 | 0.071 | 25.46 |
| 2022-08-24T05:50:27.632Z | 356.7793190 | -3.1254175 | 0.080 | 0.089 | 25.18 |
| 2022-08-24T07:09:59.947Z | 356.7783816 | -3.1258380 | 0.078 | 0.081 | 25.09 |
| 2022-08-24T08:51:38.328Z | 356.7771540 | -3.1263401 | 0.080 | 0.083 | 24.94 |
| 2023-09-16T02:29:00.265Z | 357.7287438 | -2.7343597 | 0.126 | 0.126 | - |
| 2023-09-16T03:56:25.163Z | 357.7275687 | -2.7349222 | 0.128 | 0.152 | - |
| 2023-09-16T05:04:38.088Z | 357.7266927 | -2.7353134 | 0.159 | 0.159 | - |
| 2023-09-17T02:36:22.379Z | 357.7097383 | -2.7427613 | 0.078 | 0.087 | - |
| 2023-09-17T04:54:03.131Z | 357.7078422 | -2.7435096 | 0.083 | 0.089 | - |
| 2023-09-17T07:00:57.706Z | 357.7061341 | -2.7442865 | 0.088 | 0.088 | - |
| 2025-10-14T01:11:28.460Z | 359.9070078 | -1.8152002 | 0.101 | 0.122 | 25.28 |
| 2025-10-14T02:47:34.311Z | 359.9058687 | -1.8156789 | 0.098 | 0.095 | 24.98 |
| 2025-10-14T05:08:11.974Z | 359.9041152 | -1.8164143 | 0.089 | 0.093 | 25.03 |

## Inferred
- **Orbit** (barycentric): a = 43.256 +/- 0.004 AU, e = 0.0623, i = 1.650 deg, perihelion 40.6 AU, aphelion 46.0 AU, period about 284 years. The MPC will refit it.
- **Class:** cold classical Kuiper belt object, from a, e and i. In our calculation over one million years it does not lock into a resonance with Neptune.
- **Size:** H_V ~ 9.3 (measured in VR, with V - VR = 0.25 assumed, no phase correction). That is roughly 47-82 km for albedo 0.15 to 0.05.

## Confidence
Our own AI estimate: checked to depth 6 of 10, strength of the evidence 9 of 10. We found no earlier report in the lists named above, but several teams hold objects from the same images without public positions.

## Open questions
- The MPC has not yet designated the object. It holds reports of archival data until the submitter is verified.
- A further season, or a large telescope, would confirm it independently.

This research uses DECam data distributed by the Astro Data Archive at NSF NOIRLab.
