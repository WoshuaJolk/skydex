---
id: decam-dtn0036
name: DTN0036
short_description: "Distant object candidate beyond Neptune, about 26-45 km, seen in 5 seasons of archival DECam images"
subtitle: "TNO candidate · a = 36.4 AU · e = 0.072 · i = 2.1 deg · DECam 2019-2025"
claim: "Trans-Neptunian object candidate (DTN0036), by its orbit a Kuiper belt object near the 4:3 resonance with Neptune, found by an AI-run shift-and-stack search of public CTIO DECam (W84) images and measured on 5 nights from 2019 to 2025. One orbit fits all 14 reported positions: a = 36.4 AU, e = 0.072, i = 2.1 deg (barycentric), H_V ~ 10.6 (roughly 26-45 km for albedo 0.15 to 0.05)."
claim_type: new candidate
status: reported
kind: trans-neptunian-object
moving: true
discoverer: "Danielius Stasiulis (@xndanius)"
discovered_date: "2026-12-29"
viewer: solar-orbit
coords:
  ra_deg: 353.0273353
  dec_deg: -5.3766708
  epoch_mjd: 58754.06514
identifiers:
  - DTN0036
  - "MPC submission 2026-12-30T16:59:22.267_0000CTJu"
images:
  crosshair: false
  cutouts:
    - src: findings/assets/decam-dtn0036/stack_20201017.webp
      label: "night of 2020-10-17 · VR · 96 exposures added along the motion · S/N 8.3 in the circle"
    - src: findings/assets/decam-dtn0036/stack_20211005.webp
      label: "night of 2021-10-05 · VR · 97 exposures added along the motion · S/N 8.2 in the circle"
    - src: findings/assets/decam-dtn0036/stack_20220823.webp
      label: "night of 2022-08-23 · VR · 115 exposures added along the motion · S/N 10.4 in the circle"
    - src: findings/assets/decam-dtn0036/stack_20251013.webp
      label: "night of 2025-10-13 · VR · 159 exposures added along the motion · S/N 7.9 in the circle"
    - src: findings/assets/decam-dtn0036/empty_20190927_20190829.webp
      label: "place of 2019-09-27 seen on 2019-08-29 · VR · 99 exposures, treated the same way · S/N -0.6 in the middle, the object would have about 13.7"
    - src: findings/assets/decam-dtn0036/empty_20201017_20190829.webp
      label: "place of 2020-10-17 seen on 2019-08-29 · VR · 98 exposures, treated the same way · S/N 0.6 in the middle, the object would have about 12.0"
  cutout_label: "CTIO DECam (W84) archival images · everything that stands still taken away, then the exposures of one night added along the motion of the object · red circle marks the place on the orbit · dates are local dates in Chile"
summary_rows:
  - label: orbit
    value: "a 36.4 AU · e 0.072 · i 2.1 deg"
    dim: "q 33.8 AU · Q 39.0 AU · P ~ 220 yr · Kuiper belt object near the 4:3 resonance with Neptune"
  - label: data
    value: "5 nights, 2019, 2020, 2021, 2022, 2025"
    dim: "14 positions reported to the MPC · residuals rms 0.17\", max 0.31\""
  - label: brightness
    value: "H_V ~ 10.6"
    dim: "roughly 26-45 km for albedo 0.15 to 0.05"
  - label: known check
    value: "no match in the lists we could read"
    dim: "2026-12-30 · some teams' lists have no public positions"
  - label: reported
    value: "sent to the MPC, 2026-12-30, held until the MPC verifies the submitter of archival data"
    dim: "submission 2026-12-30T16:59:22.267_0000CTJu"
viewer_data:
  export_pill: "a = 36.4 AU · e = 0.072 · i = 2.1 deg · H_V ~ 10.6"
  el:
    a: 36.4303
    e: 0.07169
    i: 2.1199
    node: 85.2708
    peri: 138.0870
    M0: 125.3344
    n: 0.004485485
    epoch: 2459538.50545
  obs_jd:
    - 2458754.565137
    - 2458754.616759
    - 2458754.658181
    - 2459140.539260
    - 2459140.592804
    - 2459140.649812
    - 2459493.536706
    - 2459493.591731
    - 2459493.643397
    - 2459815.745093
    - 2459815.798610
    - 2459815.869194
    - 2460962.568436
    - 2460962.689981
  nights:
    - [2458754.565137, 0, W84]
    - [2458754.616759, 0, W84]
    - [2458754.658181, 0, W84]
    - [2459140.539260, 0, W84]
    - [2459140.592804, 0, W84]
    - [2459140.649812, 0, W84]
    - [2459493.536706, 0, W84]
    - [2459493.591731, 0, W84]
    - [2459493.643397, 0, W84]
    - [2459815.745093, 0, W84]
    - [2459815.798610, 0, W84]
    - [2459815.869194, 0, W84]
    - [2460962.568436, 0, W84]
    - [2460962.689981, 0, W84]
reproduce:
  command: null
  files:
    - path: findings/code/decam-dtn0036/astrometry.psv
      label: "ADES PSV astrometry as reported to the MPC (14 DECam positions)"
    - path: findings/code/decam-dtn0036/orbit.json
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
- **Seen on 5 reported nights** in 5 seasons (2019, 2020, 2021, 2022 and 2025). Signal of the whole night divided by the noise: 9.5 (2019-09-27), 9.8 (2020-10-17), 9.5 (2021-10-05), 11.7 (2022-08-23), 8.8 (2025-10-13).
- **One orbit fits all 14 positions:** chi2 11.0 for 22 degrees of freedom, typical miss 0.17", largest 0.31". A second orbit program gives a = 36.43 AU, e = 0.072, i = 2.12 deg.
- **Two measuring programs.** Every reported position comes from its own group of exposures, and that group has a signal of at least 4 times the noise in both programs.
- **Empty when the object is elsewhere.** Two pictures show the same place on another night, treated the same way. Nothing stands in the circle.
- **It moves like a body beyond Neptune:** 2.8 to 3.3 arcsec per hour on these nights. Main-belt asteroids here move 20 to 35.
- **Weak point.** One telescope only. Its orbit lies close to the 4:3 resonance with Neptune. In our calculation over one million years it wanders around that resonance; whether it is held there is not settled.
- Both measuring programs use the same DECam images.

Each season left out in turn and predicted from the others:

| Season left out | Distance of the sightings from the prediction | Rise of chi2 when the season is put back |
|---|---|---|
| 2019 | 0.06" | 0.7 for 6 numbers |
| 2020 | 0.02" | 5.7 for 6 numbers |
| 2021 | 0.12" | 2.0 for 6 numbers |
| 2022 | 0.13" | 3.3 for 6 numbers |
| 2025 | 1.19" | 1.2 for 4 numbers |

A large distance means that the other seasons alone leave the place loosely known. The test is the rise of chi2: for the right object it stays near the number of measured values.

## Measured
Positions as reported to the MPC. Times are UTC, one day later than the Chilean evening dates used above. Errors are 1 sigma in arcsec. Magnitudes (VR) are given for nights in the VR filter.

| UTC | RA (deg) | Dec (deg) | rmsRA (") | rmsDec (") | VR mag |
|---|---|---|---|---|---|
| 2019-09-28T01:33:47.802Z | 353.0273353 | -5.3766708 | 0.347 | 0.411 | 26.21 |
| 2019-09-28T02:48:07.952Z | 353.0263074 | -5.3771956 | 0.368 | 0.426 | 26.08 |
| 2019-09-28T03:47:46.833Z | 353.0254976 | -5.3774348 | 0.349 | 0.386 | 25.72 |
| 2020-10-18T00:56:32.093Z | 354.0666530 | -4.9254989 | 0.169 | 0.172 | 26.26 |
| 2020-10-18T02:13:38.303Z | 354.0656760 | -4.9258880 | 0.174 | 0.186 | 26.28 |
| 2020-10-18T03:35:43.730Z | 354.0646323 | -4.9261610 | 0.163 | 0.171 | 26.09 |
| 2021-10-06T00:52:51.356Z | 355.7099231 | -4.2257997 | 0.204 | 0.203 | 26.16 |
| 2021-10-06T02:12:05.568Z | 355.7088326 | -4.2262253 | 0.170 | 0.192 | 26.19 |
| 2021-10-06T03:26:29.465Z | 355.7078591 | -4.2266016 | 0.158 | 0.178 | 26.01 |
| 2022-08-24T05:52:56.057Z | 357.9758799 | -3.2437717 | 0.125 | 0.136 | 26.05 |
| 2022-08-24T07:09:59.947Z | 357.9748746 | -3.2442067 | 0.128 | 0.134 | 25.87 |
| 2022-08-24T08:51:38.328Z | 357.9736238 | -3.2447321 | 0.141 | 0.124 | 26.27 |
| 2025-10-14T01:38:32.828Z | 1.1805390 | -1.8454855 | 0.234 | 0.205 | 26.33 |
| 2025-10-14T04:33:34.373Z | 1.1781910 | -1.8463732 | 0.203 | 0.210 | 26.27 |

## Inferred
- **Orbit** (barycentric): a = 36.430 +/- 0.005 AU, e = 0.0717, i = 2.120 deg, perihelion 33.8 AU, aphelion 39.0 AU, period about 220 years. The MPC will refit it.
- **Class:** Kuiper belt object near the 4:3 resonance with Neptune, from a, e and i.
- **Size:** H_V ~ 10.6 (measured in VR, with V - VR = 0.25 assumed, no phase correction). That is roughly 26-45 km for albedo 0.15 to 0.05.

## Confidence
Our own AI estimate: checked to depth 6 of 10, strength of the evidence 8 of 10. We found no earlier report in the lists named above, but several teams hold objects from the same images without public positions.

## Open questions
- The MPC has not yet designated the object. It holds reports of archival data until the submitter is verified.
- A further season, or a large telescope, would confirm it independently.

This research uses DECam data distributed by the Astro Data Archive at NSF NOIRLab.
