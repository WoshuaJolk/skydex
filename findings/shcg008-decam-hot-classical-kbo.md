---
id: shcg008-decam-hot-classical-kbo
name: "SHCG008 (~150–330 km hot classical KBO candidate)"
short_description: "Hot classical KBO candidate in public DECam images, followed over ten years, 2014 to 2024"
claim: "SHCG008 is a candidate hot classical Kuiper belt object, found in no catalogue we searched, with barycentric a = 38.169 ± 0.001 au, e = 0.057, i = 27.8°, q = 36.0 au and H_V of about 6.5. We measured it in 36 public DECam exposures on 14 nights in seven oppositions, from 2014 to 2024, and they fit one orbit with 0.10″ RMS per axis."
claim_type: new discovery
status: candidate
kind: trans-neptunian-object
uat:
  - "Trans-Neptunian objects"
  - "Classical Kuiper belt objects"
  - "Orbit determination"
moving: true
discoverer: "Ba Cong Vu (@souhhcong)"
discovered_date: "2026-12-27"
viewer: solar-orbit
coords:
  ra_deg: 236.397027
  dec_deg: -35.617215
  epoch_mjd: 60340.378305
identifiers:
  - "SHCG008"
images:
  crosshair: false
  fov_arcsec: 16
  scale_label: '16″ × 16″, north up, east left'
  cutouts:
    - src: findings/assets/shcg008-decam-hot-classical-kbo/2014-05-02.webp
      label: "2014-05-02 · DECam VR, 40 s · S/N 25"
      crosshair: [0.5, 0.5]
    - src: findings/assets/shcg008-decam-hot-classical-kbo/2014-05-02-empty.webp
      label: "Same place four nights earlier (2014-04-28, VR) · empty"
      crosshair: [0.5, 0.5]
    - src: findings/assets/shcg008-decam-hot-classical-kbo/2017-04-07.webp
      label: "2017-04-07 · DECam r, 90 s · S/N 18"
      crosshair: [0.5, 0.5]
    - src: findings/assets/shcg008-decam-hot-classical-kbo/2021-03-23.webp
      label: "2021-03-23 · DECam i, 90 s · S/N 14 · the source to its right is fixed"
      crosshair: [0.5, 0.5]
    - src: findings/assets/shcg008-decam-hot-classical-kbo/2021-03-23-empty.webp
      label: "Same place eight nights earlier (2021-03-15, i) · empty"
      crosshair: [0.5, 0.5]
summary_rows:
  - label: "Class"
    value: "hot classical (candidate)"
    dim: "stable, with no lasting resonance, in all 41 test orbits over 10 Myr"
  - label: "Orbit"
    value: "a 38.169 ± 0.001 au · e 0.057 · i 27.81°"
    dim: "barycentric · formal 1σ error"
  - label: "Perihelion and aphelion"
    value: "q 36.00 au · Q 40.34 au"
    dim: "38.6 au from the Sun in January 2024"
  - label: "Orbital period"
    value: "236 years"
    dim: "barycentric"
  - label: "Observation arc"
    value: "9.8 years, April 2014 to January 2024"
    dim: "36 DECam positions on 14 nights in 7 oppositions"
  - label: "Brightness and size"
    value: "VR 22.33, g 23.0, r 22.2 · H_V about 6.5"
    dim: "estimated 150 to 330 km across, for albedos of 0.20 to 0.04"
viewer_data:
  export_pill: "Candidate · hot classical KBO · a 38.17 au · i 27.81° · DECam 2014–2024"
  el:
    a: 38.169354
    e: 0.056931
    i: 27.8068
    node: 29.0398
    peri: 319.5618
    M0: 261.7708
    n: 0.0041824
    epoch: 2460340.879106
  obs_jd:
    - 2456775.710614
    - 2456775.714063
    - 2456775.717418
    - 2456775.720746
    - 2456775.724162
    - 2456776.711713
    - 2456776.714929
    - 2456776.718151
    - 2456776.724476
    - 2456779.778386
    - 2456779.781609
    - 2456779.784742
    - 2456779.787907
    - 2456779.791106
    - 2457162.455325
    - 2457162.458499
    - 2457162.461677
    - 2457162.464840
    - 2457162.468012
    - 2457163.457778
    - 2457163.460951
    - 2457163.464142
    - 2457163.470498
    - 2457849.650606
    - 2457850.711375
    - 2457850.846567
    - 2457850.847760
    - 2458260.672807
    - 2458324.632852
    - 2459288.769901
    - 2459296.769747
    - 2460141.475050
    - 2460337.867434
    - 2460337.868884
    - 2460340.876902
    - 2460340.878305
reproduce:
  command: "python3 findings/code/shcg008-decam-hot-classical-kbo/verify.py"
  files:
    - path: findings/code/shcg008-decam-hot-classical-kbo/verify.py
      label: "Checks that the page, tables, residuals and night counts agree"
    - path: findings/code/shcg008-decam-hot-classical-kbo/shcg008_w84.psv
      label: "ADES positions sent to the MPC: the 22 of 2014, 2017 and 2024"
    - path: findings/code/shcg008-decam-hot-classical-kbo/positions.csv
      label: "All 37 measured exposures, with residuals and the one left out"
    - path: findings/code/shcg008-decam-hot-classical-kbo/orbit_and_checks.json
      label: "Orbits, prediction tests, brightness, known-object check"
    - path: findings/code/shcg008-decam-hot-classical-kbo/dynamics.csv
      label: "10 Myr integrations of the test orbits"
    - path: findings/code/shcg008-decam-hot-classical-kbo/notes.md
      label: "Detailed checks, failed tests and left-out data"
    - path: findings/code/shcg008-decam-hot-classical-kbo/acknowledgements.md
      label: "Acknowledgements"
  repo: null
  data_inputs: "Public DECam InstCal images from the NOIRLab Astro Data Archive, named in positions.csv. NOIRLab Source Catalog DR2. Gaia DR3."
credit:
  observed_by: "Blanco 4-m / DECam. Programme 2013B-0536 (PI L. Allen; L. Allen, D. James, D. Trilling, J. Rajagopal, T. Axelrod, D. Herrera), 2017A-0388, 2018A-0386 (PI A. Zenteno; with D. Hernandez), 2019A-0305 (PI A. Drlica-Wagner; T. Li, C. De Bom, J. Carballo, N. Sherman, C. Y. Tan) and 2023B-735801 (PIs Palmese and Wang; A. Zenteno and others)."
  measured_by: "Ba Cong Vu, with AI assistance"
  found_by: "Ba Cong Vu, with AI assistance"
data:
  survey: "DECam public archive (W84), NOIRLab Source Catalog DR2"
  release: "Public images of 2014 to 2024"
  usage_rules: "Public data. See acknowledgements.md."
known_check:
  date: "2026-12-27"
  sources:
    - "MPC orbit catalogue (MPCORB), 26 December 2026"
    - "MPC file of unlinked observations, 27 December 2026"
    - "SkyDex main, 27 December 2026"
    - "Giorgi et al. catalogue of 2,230 distant objects"
    - "IMCCE SkyBoT, one date, 27 December 2026"
  result: "No match. The nearest unlinked observation is 4′ from the orbit, the nearest dated SkyDex position 86′. SkyBoT lists only inner solar system asteroids near the place of 31 January 2024, the nearest 4.6′ away."
reported_to: "Minor Planet Center, 27 December 2026, submission 2026-12-27T08:10:17.880_0000CSQX (the 22 positions of 2014, 2017 and 2024). Received, not reviewed."
---

## Plain-language summary
SHCG008 is a candidate Kuiper belt object (KBO), an icy body probably 150 to 330 km across, about 39 times farther from the Sun than Earth. Its orbit is almost circular but tilted by 27.8°, which puts it in the hot classical population.

## Introduction
We searched for bright KBOs in the southern sky by linking catalogued DECam detections in 937 fields of about one square degree at Dec −64° to −20°.

## Methods
The search gave one unknown link of five nights, of which three nights in 2014 were real and two were strays. That alone proves little, because the same search on scrambled data gave 5.5 five-night links on average. We confirmed the three nights on images, extended the orbit to May 2015, then searched April 2017 and the years 2018 to 2025 with rules written before those images were downloaded. To find the dynamical class, we integrated the fitted orbit and 40 others drawn from its errors for 10 Myr with the giant planets.

## Results
April 2017 and 2018 passed their tests: none of 1,500 searches at shifted places scored as high as the object. It is also in every clean image of 2021, 2023 and 2024, seven in all, within about 0.4″ of the place that the positions of 2014 to 2018 predict. In 2021 and 2024 those places are empty on the other nights. If any one year is left out, the others predict it to 0.3″ or better.

No test orbit enters a resonance with Neptune, although a lies within 0.03 au of the 10:7 resonance, and i stays between 25° and 29°.

The size is not measured. It follows from H_V for assumed albedos of 0.20 to 0.04.

## Discussion
SHCG008 stays a candidate until someone independent confirms it. Some of our tests failed or had to be corrected:

- **2014:** the first image check skipped pixels the archive marks as transient. We corrected it after seeing the images, and tested the correction on 206 other sources.
- **2021 and 2024:** both searches missed their limit, because we expected the object about 0.5 mag too bright. We did not repeat them.
- **2025:** the search passed on a galaxy and the glare of a star, which cover the place. We use nothing from that year.

The file for the MPC has the positions of 2014, 2017 and 2024. It leaves out May 2015, which was not an independent test, and the years with only one exposure per night. On 15 May 2027 at 04:00 UTC the object should be at RA 239.99°, Dec −38.81°, within 1″.
