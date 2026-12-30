---
id: decam-dtn0034
name: DTN0034
short_description: "Distant object candidate beyond Neptune, about 38-65 km, seen in 5 seasons of archival DECam images"
subtitle: "TNO candidate · a = 44.1 AU · e = 0.088 · i = 12.5 deg · DECam 2019-2025"
claim: "Trans-Neptunian object candidate (DTN0034), by its orbit a hot classical Kuiper belt object, found by an AI-run shift-and-stack search of public CTIO DECam (W84) images and measured on 9 nights from 2019 to 2025. One orbit fits all 25 reported positions: a = 44.1 AU, e = 0.088, i = 12.5 deg (barycentric), H_V ~ 9.8 (roughly 38-65 km for albedo 0.15 to 0.05)."
claim_type: new candidate
status: reported
kind: trans-neptunian-object
moving: true
discoverer: "Danielius Stasiulis (@xndanius)"
discovered_date: "2026-12-26"
viewer: solar-orbit
coords:
  ra_deg: 353.5256933
  dec_deg: -6.0230392
  epoch_mjd: 58725.23619
identifiers:
  - DTN0034
  - "MPC submission 2026-12-30T16:59:22.267_0000CTJu"
images:
  crosshair: false
  cutouts:
    - src: findings/assets/decam-dtn0034/stack_20190829.webp
      label: "night of 2019-08-29 · VR · 99 exposures added along the motion · S/N 18.7 in the circle"
    - src: findings/assets/decam-dtn0034/stack_20201015.webp
      label: "night of 2020-10-15 · VR · 101 exposures added along the motion · S/N 9.7 in the circle"
    - src: findings/assets/decam-dtn0034/stack_20211005.webp
      label: "night of 2021-10-05 · VR · 97 exposures added along the motion · S/N 10.9 in the circle"
    - src: findings/assets/decam-dtn0034/stack_20220823.webp
      label: "night of 2022-08-23 · VR · 115 exposures added along the motion · S/N 13.9 in the circle"
    - src: findings/assets/decam-dtn0034/empty_20201015_20190829.webp
      label: "place of 2020-10-15 seen on 2019-08-29 · VR · 99 exposures, treated the same way · S/N 0.1 in the middle, the object would have about 19.8"
    - src: findings/assets/decam-dtn0034/empty_20220823_20230916.webp
      label: "place of 2022-08-23 seen on 2023-09-16 · g+i+r · 176 exposures, treated the same way · S/N -1.4 in the middle, the object would have about 8.4"
  cutout_label: "CTIO DECam (W84) archival images · everything that stands still taken away, then the exposures of one night added along the motion of the object · red circle marks the place on the orbit · dates are local dates in Chile"
summary_rows:
  - label: orbit
    value: "a 44.1 AU · e 0.088 · i 12.5 deg"
    dim: "q 40.2 AU · Q 48.0 AU · P ~ 293 yr · hot classical Kuiper belt object"
  - label: data
    value: "9 nights, 2019, 2020, 2021, 2022, 2025"
    dim: "25 positions reported to the MPC · residuals rms 0.15\", max 0.33\""
  - label: brightness
    value: "H_V ~ 9.8"
    dim: "roughly 38-65 km for albedo 0.15 to 0.05"
  - label: known check
    value: "no match in the lists we could read"
    dim: "2026-12-30 · some teams' lists have no public positions"
  - label: reported
    value: "sent to the MPC, 2026-12-30, held until the MPC verifies the submitter of archival data"
    dim: "submission 2026-12-30T16:59:22.267_0000CTJu"
viewer_data:
  export_pill: "a = 44.1 AU · e = 0.088 · i = 12.5 deg · H_V ~ 9.8"
  el:
    a: 44.1175
    e: 0.08802
    i: 12.4936
    node: 4.4911
    peri: 34.3503
    M0: 322.1225
    n: 0.003365792
    epoch: 2459559.58151
  obs_jd:
    - 2458725.736188
    - 2458725.782701
    - 2458725.841357
    - 2458754.563411
    - 2458754.616759
    - 2458754.658181
    - 2459138.553077
    - 2459138.611640
    - 2459138.658125
    - 2459144.543871
    - 2459144.597744
    - 2459144.647659
    - 2459466.609213
    - 2459466.662675
    - 2459493.536706
    - 2459493.593454
    - 2459493.645121
    - 2459815.743375
    - 2459815.796909
    - 2459815.869194
    - 2460962.553063
    - 2460962.621537
    - 2460962.715734
    - 2460974.648991
    - 2460974.710998
  nights:
    - [2458725.736188, 0, W84]
    - [2458725.782701, 0, W84]
    - [2458725.841357, 0, W84]
    - [2458754.563411, 0, W84]
    - [2458754.616759, 0, W84]
    - [2458754.658181, 0, W84]
    - [2459138.553077, 0, W84]
    - [2459138.611640, 0, W84]
    - [2459138.658125, 0, W84]
    - [2459144.543871, 0, W84]
    - [2459144.597744, 0, W84]
    - [2459144.647659, 0, W84]
    - [2459466.609213, 0, W84]
    - [2459466.662675, 0, W84]
    - [2459493.536706, 0, W84]
    - [2459493.593454, 0, W84]
    - [2459493.645121, 0, W84]
    - [2459815.743375, 0, W84]
    - [2459815.796909, 0, W84]
    - [2459815.869194, 0, W84]
    - [2460962.553063, 0, W84]
    - [2460962.621537, 0, W84]
    - [2460962.715734, 0, W84]
    - [2460974.648991, 0, W84]
    - [2460974.710998, 0, W84]
reproduce:
  command: null
  files:
    - path: findings/code/decam-dtn0034/astrometry.psv
      label: "ADES PSV astrometry as reported to the MPC (25 DECam positions)"
    - path: findings/code/decam-dtn0034/orbit.json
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
- **Seen on 9 reported nights** in 5 seasons (2019, 2020, 2021, 2022 and 2025). Signal of the whole night divided by the noise: 22.2 (2019-08-29), 11.3 (2019-09-27), 12.0 (2020-10-15), 14.4 (2020-10-21), 9.1 (2021-09-08), 13.5 (2021-10-05), 16.5 (2022-08-23), 13.8 (2025-10-13), 11.2 (2025-10-25).
- **One orbit fits all 25 positions:** chi2 30.0 for 44 degrees of freedom, typical miss 0.15", largest 0.33". A second orbit program gives a = 44.12 AU, e = 0.088, i = 12.49 deg.
- **Two measuring programs.** Every reported position comes from its own group of exposures, and that group has a signal of at least 4 times the noise in both programs.
- **Empty when the object is elsewhere.** Two pictures show the same place on another night, treated the same way. Nothing stands in the circle.
- **It moves like a body beyond Neptune:** 2.4 to 3.2 arcsec per hour on these nights. Main-belt asteroids here move 20 to 35.
- **Second telescope, support only.** In public pictures of the VLT Survey Telescope (program 114.27TW.001) of October 2024 there is light at the predicted place (S/N 3.9). About 1 empty place in 600 is as bright, so this supports the find and does not prove it.
- Both measuring programs use the same DECam images.

Each season left out in turn and predicted from the others:

| Season left out | Distance of the sightings from the prediction | Rise of chi2 when the season is put back |
|---|---|---|
| 2019 | 0.52" | 4.7 for 12 numbers |
| 2020 | 0.21" | 13.2 for 12 numbers |
| 2021 | 0.10" | 7.9 for 10 numbers |
| 2022 | 0.13" | 3.9 for 6 numbers |
| 2025 | 0.35" | 8.8 for 10 numbers |

A large distance means that the other seasons alone leave the place loosely known. The test is the rise of chi2: for the right object it stays near the number of measured values.

## Measured
Positions as reported to the MPC. Times are UTC, one day later than the Chilean evening dates used above. Errors are 1 sigma in arcsec. Magnitudes (VR) are given for nights in the VR filter.

| UTC | RA (deg) | Dec (deg) | rmsRA (") | rmsDec (") | VR mag |
|---|---|---|---|---|---|
| 2019-08-30T05:40:06.660Z | 353.5256933 | -6.0230392 | 0.072 | 0.076 | 25.43 |
| 2019-08-30T06:47:05.343Z | 353.5248196 | -6.0233826 | 0.063 | 0.074 | 25.54 |
| 2019-08-30T08:11:33.277Z | 353.5237323 | -6.0238196 | 0.064 | 0.068 | 25.76 |
| 2019-09-28T01:31:18.723Z | 352.9784720 | -6.2316000 | 0.244 | 0.262 | 25.53 |
| 2019-09-28T02:48:07.952Z | 352.9774433 | -6.2319786 | 0.244 | 0.240 | 25.70 |
| 2019-09-28T03:47:46.833Z | 352.9766424 | -6.2322395 | 0.269 | 0.256 | 26.29 |
| 2020-10-16T01:16:25.811Z | 353.8189679 | -5.5171547 | 0.131 | 0.156 | 26.18 |
| 2020-10-16T02:40:45.690Z | 353.8179657 | -5.5175000 | 0.138 | 0.145 | 25.74 |
| 2020-10-16T03:47:41.958Z | 353.8172507 | -5.5177165 | 0.137 | 0.166 | 25.52 |
| 2020-10-22T01:03:10.445Z | 353.7254841 | -5.5477266 | 0.117 | 0.114 | 25.85 |
| 2020-10-22T02:20:45.124Z | 353.7246110 | -5.5479420 | 0.108 | 0.117 | 25.41 |
| 2020-10-22T03:32:37.708Z | 353.7238440 | -5.5481820 | 0.109 | 0.119 | 25.82 |
| 2021-09-09T02:37:16.011Z | 355.6792442 | -4.4283069 | 0.156 | 0.169 | 25.73 |
| 2021-09-09T03:54:15.125Z | 355.6782109 | -4.4287606 | 0.162 | 0.152 | 25.74 |
| 2021-10-06T00:52:51.356Z | 355.1688576 | -4.6204429 | 0.141 | 0.169 | 25.49 |
| 2021-10-06T02:14:34.459Z | 355.1678195 | -4.6208561 | 0.127 | 0.131 | 26.02 |
| 2021-10-06T03:28:58.439Z | 355.1668534 | -4.6211798 | 0.139 | 0.141 | 25.63 |
| 2022-08-24T05:50:27.632Z | 357.1462235 | -3.4705805 | 0.104 | 0.106 | 25.34 |
| 2022-08-24T07:07:32.937Z | 357.1452749 | -3.4709734 | 0.110 | 0.102 | 25.91 |
| 2022-08-24T08:51:38.328Z | 357.1440258 | -3.4714559 | 0.103 | 0.110 | 25.69 |
| 2025-10-14T01:16:24.606Z | 359.7286401 | -1.2908907 | 0.184 | 0.195 | 25.78 |
| 2025-10-14T02:55:00.766Z | 359.7274177 | -1.2913470 | 0.165 | 0.213 | 25.66 |
| 2025-10-14T05:10:39.421Z | 359.7256962 | -1.2919088 | 0.132 | 0.187 | 25.73 |
| 2025-10-26T03:34:32.840Z | 359.5257536 | -1.3646321 | 0.093 | 0.099 | - |
| 2025-10-26T05:03:50.222Z | 359.5247920 | -1.3649108 | 0.094 | 0.104 | - |

## Inferred
- **Orbit** (barycentric): a = 44.117 +/- 0.002 AU, e = 0.0880, i = 12.494 deg, perihelion 40.2 AU, aphelion 48.0 AU, period about 293 years. The MPC will refit it.
- **Class:** hot classical Kuiper belt object, from a, e and i. In our calculation over one million years it does not lock into a resonance with Neptune.
- **Size:** H_V ~ 9.8 (measured in VR, with V - VR = 0.25 assumed, no phase correction). That is roughly 38-65 km for albedo 0.15 to 0.05.

## Confidence
Our own AI estimate: checked to depth 6 of 10, strength of the evidence 9 of 10. We found no earlier report in the lists named above, but several teams hold objects from the same images without public positions.

## Open questions
- The MPC has not yet designated the object. It holds reports of archival data until the submitter is verified.
- A further season, or a large telescope, would confirm it independently.

This research uses DECam data distributed by the Astro Data Archive at NSF NOIRLab.
