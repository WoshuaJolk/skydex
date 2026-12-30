---
id: gqrq1jp-decam-link
name: GqrQ1JP
short_description: "Classical Kuiper belt object candidate with an eight-year observation arc and an estimated 280-year orbit"
claim: "A candidate link between the 2017 DECam tracklet GqrQ1JP and detections in 2019 and 2025 gives a classical Kuiper belt orbit with semimajor axis 42.66 ± 0.01 au, eccentricity 0.038 and inclination 2.214°. The proposed link was submitted to the Minor Planet Center on 23 December 2026."
claim_type: link
status: candidate
kind: trans-neptunian-object
uat:
- Trans-Neptunian objects
- Classical Kuiper belt objects
- Astrometry
moving: true
discoverer: "First recorded in 2017 in images by the program of S. S. Sheppard (2017A-0367), reported to the MPC under F. Valdes's program code. Linked and recovered by Tim Lehmann (@TiLe08), with Gemini (Google) and Claude (Anthropic)"
discovered_date: '2026-12-23'
viewer: solar-orbit
images:
  cutouts:
  - src: findings/assets/gqrq1jp-decam-link/epoch1.webp
    label: "DECam VR · 2017-03-23 05:50 UT"
  - src: findings/assets/gqrq1jp-decam-link/epoch2.webp
    label: "DECam VR · 2019-04-02 03:48 UT"
  - src: findings/assets/gqrq1jp-decam-link/epoch3.webp
    label: "DECam i · 2025-02-20 · 19 images stacked"
  crosshair: false
  fov_arcsec: 16
coords:
  ra_deg: 191.6581582
  dec_deg: -3.5063386
  epoch_mjd: 60726.288334
identifiers:
- GqrQ1JP (MPC isolated tracklet)
summary_rows:
- label: orbit
  value: a 42.66 au, e 0.038, i 2.214 deg
  dim: "barycentric; 1-sigma 0.01 au, 0.0001, 0.0001 deg"
- label: arc
  value: one night (2017) -> 8.0 years (2017-2025)
  dim: 7 nights, 12 positions, 3 oppositions
- label: distance
  value: 43.5 au from the Sun
  dim: in March 2025
- label: brightness
  value: VR 23.9
  dim: "2017 and 2019, tied to Pan-STARRS r"
- label: chance test
  value: 0 of 700 random placements fits as well
viewer_data:
  export_pill: GqrQ1JP · Kuiper belt object · 1 night -> 8 yr arc
  el:
    a: 42.6582
    e: 0.03761
    i: 2.2139
    node: 49.0646
    peri: 264.7094
    M0: 241.2049
    n: 0.0035399
    epoch: 2460744.66625
  obs_jd:
  - 2457835.67431
  - 2457835.74308
  - 2457836.71934
  - 2458575.65850
  - 2460707.79993
  - 2460707.83155
  - 2460725.84939
  - 2460725.88349
  - 2460726.78833
  - 2460726.84956
  - 2460744.65584
  - 2460744.66545
reproduce:
  command: python3 findings/code/gqrq1jp-decam-link/refit.py
  files:
  - path: findings/code/gqrq1jp-decam-link/refit.py
    label: Orbit fit, left-out nights and chance test
  - path: findings/code/gqrq1jp-decam-link/positions.csv
    label: The twelve measured positions
  - path: findings/code/gqrq1jp-decam-link/results.json
    label: Output of the fit
  repo: null
  data_inputs: NOIRLab Astro Data Archive, DECam programs 2017A-0367, 2019A-0332 and 2024B-614257
credit:
  observed_by: "2017 and 2019: DECam programs 2017A-0367 and 2019A-0332 (PI S. S. Sheppard; T. Abbott also observed on 2017-03-23). 2017 tracklet reported to the MPC under the W84 program code of F. Valdes. 2025: DECam program 2024B-614257 (PI R. Monteiro-Oliveira, observer A. Zenteno)"
  measured_by: "Claude (Anthropic), after first measurements by Gemini (Google), working with T. Lehmann"
  found_by: "2025 images: Gemini (Google). Link to GqrQ1JP, 2019 image and orbit: Claude (Anthropic). Project: T. Lehmann"
data:
  survey: DECam (W84)
  release: NOIRLab Astro Data Archive
  usage_rules: Public archival data
known_check:
  date: '2026-12-23'
  sources:
  - MPC MPChecker (to V 26.5)
  - MPC distant-object list, including poorly observed objects
  - MPC isolated tracklet file
  - Skydex main and open pull requests
  result: "No designated object fits. GqrQ1JP is the same object, reported in 2017 and unlinked since. No Skydex entry; the nearest one (2026 DD90, about 1 degree away) is a different object on a different orbit."
reported_to: "MPC, 2026-12-23, submission 2026-12-23T17:30:12.739_0000CRhB"
---

## Plain-language summary

Seven nights of DECam observations from 2017 to 2025 may trace a single classical Kuiper belt object, GqrQ1JP. The proposed orbit has a semimajor axis of 42.66 au and takes about 280 years to complete, while the observations span eight years.

## Introduction
Many Kuiper belt objects are seen on one night and never linked to an orbit. This is a recovery, not a new discovery: the first record is tracklet GqrQ1JP, from images taken by Scott Sheppard's DECam program 2017A-0367 and reported to the Minor Planet Center under the program code of F. Valdes.

## Methods
Gemini shifted and stacked public DECam images from program 2024B-614257 and found the object on four nights in 2025. Claude fitted an orbit, matched it to GqrQ1JP, and measured every position again from the raw images against Gaia DR3 stars. Each 2025 night was split into two stacks that share no image. Position errors come from artificial sources added to the images. As a blind test, we fixed the expected path for 2019-04-02 before looking at that image.

## Results
All twelve positions from seven nights fit one orbit, each within 0.2 arcsec (chi2 8.0 for 18 degrees of freedom). In the 2019 image the object lies 0.04 arcsec from the predicted path and 10 arcsec along it, or 1.4 times the expected error. When we left out 2019 and moved the 2017 positions to 700 random places, none fitted as well. It is a low-inclination classical Kuiper belt orbit. At red magnitude 23.9, the object is roughly 100 to 180 km wide if it reflects 5 to 15% of the light.

## Discussion
The 2019 detection is a single image, so it shows no motion within the night. Random matches as good as this one turned up in 0.7 to 1.8% of trials. One half of 2025-02-01 is marginal (signal-to-noise 5.1), although the full night reaches 9. The brightness in z differs by up to 0.7 magnitudes between stacks, which could be rotation or chance. The Minor Planet Center has the measurements and decides on the link and the credit.
