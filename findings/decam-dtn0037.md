---
id: decam-dtn0037
name: DTN0037
short_description: "Distant object candidate beyond Neptune, about 30-52 km, seen in 4 seasons of archival DECam images"
subtitle: "TNO candidate · a = 44.8 AU · e = 0.133 · i = 2.1 deg · DECam 2019-2022"
claim: "Trans-Neptunian object candidate (DTN0037), by its orbit a classical Kuiper belt object, found by an AI-run shift-and-stack search of public CTIO DECam (W84) images and measured on 5 nights from 2019 to 2022. One orbit fits all 12 reported positions: a = 44.8 AU, e = 0.133, i = 2.1 deg (barycentric), H_V ~ 10.3 (roughly 30-52 km for albedo 0.15 to 0.05)."
claim_type: new candidate
status: reported
kind: trans-neptunian-object
moving: true
discoverer: "Danielius Stasiulis (@xndanius)"
discovered_date: "2026-12-29"
viewer: solar-orbit
coords:
  ra_deg: 352.9199721
  dec_deg: -5.3823138
  epoch_mjd: 58725.23619
identifiers:
  - DTN0037
  - "MPC submission 2026-12-30T16:59:22.267_0000CTJu"
images:
  crosshair: false
  cutouts:
    - src: findings/assets/decam-dtn0037/stack_20190829.webp
      label: "night of 2019-08-29 · VR · 99 exposures added along the motion · S/N 9.5 in the circle"
    - src: findings/assets/decam-dtn0037/stack_20190927.webp
      label: "night of 2019-09-27 · VR · 97 exposures added along the motion · S/N 7.3 in the circle"
    - src: findings/assets/decam-dtn0037/stack_20211006.webp
      label: "night of 2021-10-06 · VR · 97 exposures added along the motion · S/N 8.0 in the circle"
    - src: findings/assets/decam-dtn0037/stack_20220823.webp
      label: "night of 2022-08-23 · VR · 115 exposures added along the motion · S/N 7.8 in the circle"
    - src: findings/assets/decam-dtn0037/empty_20190927_20211001.webp
      label: "place of 2019-09-27 seen on 2021-10-01 · VR · 80 exposures, treated the same way · S/N -0.8 in the middle, the object would have about 8.7"
    - src: findings/assets/decam-dtn0037/empty_20220823_20230916.webp
      label: "place of 2022-08-23 seen on 2023-09-16 · g+i+r · 176 exposures, treated the same way · S/N -1.8 in the middle, the object would have about 4.8"
  cutout_label: "CTIO DECam (W84) archival images · everything that stands still taken away, then the exposures of one night added along the motion of the object · red circle marks the place on the orbit · dates are local dates in Chile"
summary_rows:
  - label: orbit
    value: "a 44.8 AU · e 0.133 · i 2.1 deg"
    dim: "q 38.9 AU · Q 50.8 AU · P ~ 300 yr · classical Kuiper belt object"
  - label: data
    value: "5 nights, 2019, 2020, 2021, 2022"
    dim: "12 positions reported to the MPC · residuals rms 0.24\", max 0.56\""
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
  export_pill: "a = 44.8 AU · e = 0.133 · i = 2.1 deg · H_V ~ 10.3"
  el:
    a: 44.8440
    e: 0.13318
    i: 2.0842
    node: 79.2731
    peri: 225.2881
    M0: 37.5916
    n: 0.003284323
    epoch: 2459173.25705
  obs_jd:
    - 2458725.736188
    - 2458725.782701
    - 2458725.843103
    - 2458754.566859
    - 2458754.616759
    - 2459138.565076
    - 2459138.647808
    - 2459494.543961
    - 2459494.593736
    - 2459494.640184
    - 2459815.743375
    - 2459815.795191
  nights:
    - [2458725.736188, 0, W84]
    - [2458725.782701, 0, W84]
    - [2458725.843103, 0, W84]
    - [2458754.566859, 0, W84]
    - [2458754.616759, 0, W84]
    - [2459138.565076, 0, W84]
    - [2459138.647808, 0, W84]
    - [2459494.543961, 0, W84]
    - [2459494.593736, 0, W84]
    - [2459494.640184, 0, W84]
    - [2459815.743375, 0, W84]
    - [2459815.795191, 0, W84]
reproduce:
  command: null
  files:
    - path: findings/code/decam-dtn0037/astrometry.psv
      label: "ADES PSV astrometry as reported to the MPC (12 DECam positions)"
    - path: findings/code/decam-dtn0037/orbit.json
      label: "Fitted barycentric state vector and covariance"
  data_inputs: "DECam InstCal images from the NOIRLab Astro Data Archive: programs 2019A-0337"
credit:
  observed_by: "CTIO 4-m Blanco DECam: DEEP program 2019A-0337 (PI D. Trilling)"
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
- **Seen on 5 reported nights** in 4 seasons (2019, 2020, 2021 and 2022). Signal of the whole night divided by the noise: 10.9 (2019-08-29), 9.4 (2019-09-27), 8.7 (2020-10-15), 10.0 (2021-10-06), 9.2 (2022-08-23).
- **One orbit fits all 12 positions:** chi2 14.08 for 18 degrees of freedom, typical miss 0.24", largest 0.56". A second orbit program gives a = 44.84 AU, e = 0.133, i = 2.08 deg.
- **Two measuring programs.** Every reported position comes from its own group of exposures, and that group has a signal of at least 4 times the noise in both programs.
- **Empty when the object is elsewhere.** Two pictures show the same place on another night, treated the same way. Nothing stands in the circle.
- **It moves like a body beyond Neptune:** 2.6 to 3.2 arcsec per hour on these nights. Main-belt asteroids here move 20 to 35.
- **Weak point.** The object is also seen in October 2025 (S/N 7.1 and 6.2 for whole nights), but too faintly to give two good positions a night, so those nights are not reported. On 2019-09-27 a dark patch left by a star lies close by; the largest miss is on that night.
- Both measuring programs use the same DECam images.

Each season left out in turn and predicted from the others:

| Season left out | Distance of the sightings from the prediction | Rise of chi2 when the season is put back |
|---|---|---|
| 2019 | 33.69" | 10.6 for 10 numbers |
| 2020 | 0.18" | 2.4 for 4 numbers |
| 2021 | 0.04" | 2.2 for 6 numbers |
| 2022 | 0.17" | 2.3 for 4 numbers |

A large distance means that the other seasons alone leave the place loosely known. The test is the rise of chi2: for the right object it stays near the number of measured values.

## Measured
Positions as reported to the MPC. Times are UTC, one day later than the Chilean evening dates used above. Errors are 1 sigma in arcsec. Magnitudes (VR) are given for nights in the VR filter.

| UTC | RA (deg) | Dec (deg) | rmsRA (") | rmsDec (") | VR mag |
|---|---|---|---|---|---|
| 2019-08-30T05:40:06.660Z | 352.9199721 | -5.3823138 | 0.152 | 0.144 | 26.10 |
| 2019-08-30T06:47:05.343Z | 352.9191558 | -5.3827067 | 0.148 | 0.150 | 26.53 |
| 2019-08-30T08:14:04.070Z | 352.9179348 | -5.3831283 | 0.117 | 0.129 | 26.25 |
| 2019-09-28T01:36:16.586Z | 352.3742698 | -5.6153736 | 0.361 | 0.317 | 25.62 |
| 2019-09-28T02:48:07.952Z | 352.3733434 | -5.6156263 | 0.356 | 0.361 | 25.94 |
| 2020-10-16T01:33:42.599Z | 353.4324810 | -5.1525483 | 0.177 | 0.160 | 26.16 |
| 2020-10-16T03:32:50.608Z | 353.4310949 | -5.1530246 | 0.152 | 0.189 | 26.09 |
| 2021-10-07T01:03:18.220Z | 354.9668246 | -4.4938033 | 0.185 | 0.207 | 26.05 |
| 2021-10-07T02:14:58.793Z | 354.9658224 | -4.4941862 | 0.228 | 0.215 | 26.10 |
| 2021-10-07T03:21:51.881Z | 354.9649981 | -4.4945098 | 0.189 | 0.195 | 26.24 |
| 2022-08-24T05:50:27.632Z | 357.1473227 | -3.5463749 | 0.170 | 0.173 | 26.09 |
| 2022-08-24T07:05:04.499Z | 357.1465315 | -3.5468176 | 0.192 | 0.191 | 25.99 |

## Inferred
- **Orbit** (barycentric): a = 44.844 +/- 0.006 AU, e = 0.1332, i = 2.084 deg, perihelion 38.9 AU, aphelion 50.8 AU, period about 300 years. The MPC will refit it.
- **Class:** classical Kuiper belt object, from a, e and i. In our calculation over one million years it does not lock into a resonance with Neptune.
- **Size:** H_V ~ 10.3 (measured in VR, with V - VR = 0.25 assumed, no phase correction). That is roughly 30-52 km for albedo 0.15 to 0.05.

## Confidence
Our own AI estimate: checked to depth 6 of 10, strength of the evidence 8 of 10. We found no earlier report in the lists named above, but several teams hold objects from the same images without public positions.

## Open questions
- The MPC has not yet designated the object. It holds reports of archival data until the submitter is verified.
- A further season, or a large telescope, would confirm it independently.

This research uses DECam data distributed by the Astro Data Archive at NSF NOIRLab.
