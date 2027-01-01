---
id: shcg009-subaru-decam-detached-tno
name: "SHCG009 (detached TNO candidate)"
short_description: "Detached TNO candidate 86 au away, spotted by COIAS volunteers in 2019 and found again in 2020 and 2022"
claim: "SHCG009, spotted by COIAS volunteers, is a candidate detached trans-Neptunian object with barycentric a = 61.36 ± 0.03 au, e = 0.406, i = 11.9°, q = 36.4 au and H_r ≈ 6.2, seen 86.2 au from the Sun in March 2022. New detections in Subaru images of 2020 and DECam images of 2022 extend its observation arc from 3 months to 3.2 years: 17 positions on 7 nights fit one orbit with 0.15″ RMS per axis."
claim_type: recovery
status: candidate
kind: trans-neptunian-object
uat:
  - "Trans-Neptunian objects"
  - "Detached objects"
  - "Orbit determination"
moving: true
discoverer: "Ba Cong Vu (@souhhcong) (detections of 2020 and 2022, orbit), COIAS volunteers (first measurements), dkbk (@dkbk) (link of the two tracklets)"
discovered_date: "2027-01-01"
viewer: solar-orbit
coords:
  ra_deg: 145.780782
  dec_deg: 3.075502
  epoch_mjd: 59648.206013
identifiers: ["SHCG009", "H263040", "H482707"]
images:
  crosshair: false
  fov_arcsec: 10
  cutout_label: "Matched-filter S/N maps centred on the measured place, north up, east left. Black −3, white +9."
  cutouts:
    - src: findings/assets/shcg009-subaru-decam-detached-tno/2019-01-08.webp
      label: "2019-01-08 · Subaru HSC i, 3 images added · S/N 17 · 10″ wide"
      crosshair: [0.5, 0.5]
    - src: findings/assets/shcg009-subaru-decam-detached-tno/2019-01-08-empty.webp
      label: "Same place four nights earlier (2019-01-04, i, 2 images) · empty"
      crosshair: [0.5, 0.5]
    - src: findings/assets/shcg009-subaru-decam-detached-tno/2020-01-01.webp
      label: "2020-01-01 · Subaru HSC i · S/N 6.2 · bright star at upper left"
      crosshair: [0.5, 0.5]
    - src: findings/assets/shcg009-subaru-decam-detached-tno/2020-02-25.webp
      label: "2020-02-25 · Subaru HSC r · S/N 5.3"
      crosshair: [0.5, 0.5]
    - src: findings/assets/shcg009-subaru-decam-detached-tno/2022-03-10.webp
      label: "2022-03-10 · DECam N708, 2 images added · S/N 5.0"
      crosshair: [0.5, 0.5]
    - src: findings/assets/shcg009-subaru-decam-detached-tno/2022-03-10-empty.webp
      label: "Same place one night earlier (2022-03-09, N708) · empty"
      crosshair: [0.5, 0.5]
summary_rows:
  - label: "Class"
    value: "detached (candidate)"
    dim: "no scattering and no lasting resonance in 41 test orbits over 10 Myr"
  - label: "Orbit"
    value: "a 61.36 ± 0.03 au · e 0.406 · i 11.94°"
    dim: "barycentric · formal 1σ errors"
  - label: "Perihelion and aphelion"
    value: "q 36.44 ± 0.01 au · Q 86.29 ± 0.05 au"
    dim: "86.2 au from the Sun in March 2022, close to aphelion"
  - label: "Orbital period"
    value: "480 years"
    dim: "barycentric"
  - label: "Observation arc"
    value: "3.2 years, January 2019 to March 2022"
    dim: "17 positions on 7 nights in 3 oppositions: 8 new, 9 by COIAS volunteers"
  - label: "Brightness and size"
    value: "g 25.9, r 25.5, i 25.1 · H_r ≈ 6.2"
    dim: "estimated 150 to 350 km across, for albedos of 0.20 to 0.04 and V − r = 0.25; H has no phase correction"
viewer_data:
  export_pill: "Candidate · detached TNO · a 61.36 au · i 11.94° · Subaru and DECam 2019–2022"
  el:
    a: 61.36468
    e: 0.406225
    i: 11.9439
    node: 271.4586
    peri: 59.1770
    M0: 171.7974
    n: 0.00205176
    epoch: 2458618.183768
  obs_jd:
    - 2458487.937940
    - 2458488.046087
    - 2458490.057140
    - 2458490.078500
    - 2458490.099690
    - 2458490.101790
    - 2458490.121230
    - 2458491.983492
    - 2458491.986172
    - 2458492.010549
    - 2458550.775000
    - 2458550.798090
    - 2458550.838200
    - 2458550.840300
    - 2458849.959517
    - 2458904.784337
    - 2459648.706013
reproduce:
  command: "python3 findings/code/shcg009-subaru-decam-detached-tno/verify.py"
  files:
    - path: findings/code/shcg009-subaru-decam-detached-tno/verify.py
      label: "Checks that the page, tables, residuals and night counts agree"
    - path: findings/code/shcg009-subaru-decam-detached-tno/positions.csv
      label: "All positions, with errors, residuals, image names and the ones left out"
    - path: findings/code/shcg009-subaru-decam-detached-tno/shcg009.psv
      label: "ADES file exactly as sent to the MPC: the 8 new positions"
    - path: findings/code/shcg009-subaru-decam-detached-tno/orbit_and_checks.json
      label: "Orbit, tests, brightness and known-object check"
    - path: findings/code/shcg009-subaru-decam-detached-tno/dynamics.csv
      label: "10 Myr integrations of the test orbits"
    - path: findings/code/shcg009-subaru-decam-detached-tno/notes.md
      label: "Detailed checks, weak points and left-out data"
    - path: findings/code/shcg009-subaru-decam-detached-tno/acknowledgements.md
      label: "Acknowledgements"
  repo: null
  data_inputs: "Public images from HSC-SSP, SMOKA and the NOIRLab Astro Data Archive, named in positions.csv. MPC Isolated Tracklet File of 27 December 2026. Gaia DR3."
credit:
  observed_by: "Subaru/HSC (HSC-SSP Wide, including programmes o19426 and o20406) and Blanco 4-m/DECam (Merian survey, programme 2020B-0288, proposers Leauthaud and Greene, observers Kado-Fong and Huang)"
  measured_by: "COIAS volunteers (9 positions of 6 January and 8 March 2019). Ba Cong Vu (8 positions of 2019, 2020 and 2022), with AI assistance."
  found_by: "COIAS volunteers reported the two tracklets. dkbk linked them, with six places on three other nights, in a public list of 30 June 2026. Ba Cong Vu found the object in the images of 2020 and 2022, with AI assistance."
data:
  survey: "HSC-SSP, SMOKA, NOIRLab Astro Data Archive"
  release: "Public images, 2019 to 2022"
  usage_rules: "Public data. See acknowledgements.md."
known_check:
  date: "2027-01-01"
  sources:
    - "MPC orbit catalogue (MPCORB), 27 December 2026"
    - "MPC Isolated Tracklet File, 27 December 2026"
    - "MPChecker, 12 dates, 1 January 2027"
    - "IMCCE SkyBoT, 10 of 12 dates, 1 January 2027 (no answer for 4 January 2019 and 25 February 2020)"
    - "SkyDex main, 1 January 2027, 14:42 UTC"
  result: "No known object matches. The nearest distant object, 2024 WE113, is 4–5′ away in March 2022 and moves differently. The two COIAS tracklets are unlinked at the MPC."
reported_to: "Minor Planet Center, 1 January 2027, submission 2027-01-01T15:13:10.613_0000CU6s (the 8 new positions). Received, not reviewed."
---

## Plain-language summary
SHCG009 is a candidate icy body, probably 150 to 350 km across, that was 86 times farther from the Sun than Earth in 2022. It takes about 480 years to go round the Sun and stays clear of Neptune, which makes it a "detached" object.

## Introduction
COIAS volunteers measured this object in Subaru images on two nights in 2019. [dkbk](https://github.com/dkbk/misc_coias) linked those tracklets and added six places on three other nights, and our work starts from that list. Three months of data left the semi-major axis uncertain by several au.

## Methods
We predicted the object's place in Subaru images of January and February 2020, then in DECam images of March 2022. For each year we locked the rules before reading that place, allowed one test, and repeated the search at 2,000 random places. To find the class, we integrated the fit and 40 orbits drawn from its full covariance for 10 Myr with the giant planets.

## Results
| Season | S/N, all images together | Random places as strong | Simulated objects found | Flux / expected |
|---|---:|---:|---:|---:|
| January–February 2020, Subaru | 7.9 | 0 of 2,000 | 83% | 1.12 |
| March 2022, DECam | 7.2 | 0 of 2,000 | 27% | 1.57 |

Both tests passed. In all 41 test orbits a changes by less than 1 au, q stays between 36.0 and 36.9 au, and no resonance with Neptune lasts.

## Discussion
SHCG009 stays a candidate until someone independent confirms it. Its weak points:

- **Single positions:** each night of 2020 and 2022 gives one position. The last 2.0 years of the arc rest on 10 March 2022, S/N 5.0 from two added images.
- **2022 is brighter than expected:** 1.57 times, against 1.12 times in 2020. That test finds only 27% of simulated objects of the expected brightness. The place is 0.6″ from the prediction, whose error is 0.4″.
- **The class is close to a border:** q is below the 38 to 40 au that some authors ask of detached objects.

We left out 12 December 2018, a single position that fits the orbit, and seven nights of 2020 and 2022 that were too faint or hidden by a star. The decisive test is a new image: on 15 February 2027 at 12:00 UTC the object should be at RA 147.578°, Dec +2.215°, within about 3″ (1σ), at r ≈ 25.5.

## Corrections
- 2027-01-01: added the Minor Planet Center submission ID. No position or orbit has changed.
