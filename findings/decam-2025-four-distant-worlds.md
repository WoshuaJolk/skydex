---
id: decam-2025-four-distant-worlds
name: Four trans-Neptunian objects in DECam images
batch_count: 4
short_description: "Two Kuiper belt object candidates, one in Neptune’s 2:1 resonance, and two recoveries"
claim: "TNO-CAND-22 has an 11-year observation arc and a semimajor axis of 47.63 au consistent with a twotino orbit, while TNO-CAND-21 has a 37-day arc and remains unclassified. DECam recoveries extend the observation arcs of 2015 FJ401 and 2019 CZ30 to 10.0 and 6.1 years respectively."
claim_type: "discovery candidates and recoveries"
status: candidate
kind: trans-neptunian-object
uat:
- Trans-Neptunian objects
- Classical Kuiper belt objects
- Twotinos
- Orbit determination
moving: true
discoverer: "Tim Lehmann (@TiLe08), with Gemini (Google) and Claude (Anthropic). 2015 FJ401 and 2019 CZ30 were first seen by earlier observers on Mauna Kea, see credit"
discovered_date: '2026-12-26'
viewer: solar-orbit
images:
  cutouts:
  - src: findings/assets/decam-2025-four-distant-worlds/cand21.webp
    label: "TNO-CAND-21 · DECam i · 2025-02-20 · 42 images stacked"
  - src: findings/assets/decam-2025-four-distant-worlds/cand22.webp
    label: "TNO-CAND-22 · DECam i · 2025-02-20 · 37 images stacked"
  - src: findings/assets/decam-2025-four-distant-worlds/cand22_2017.webp
    label: "TNO-CAND-22 · DECam VR · 2017-03-26 · single image"
  - src: findings/assets/decam-2025-four-distant-worlds/fj401.webp
    label: "2015 FJ401 · DECam i · 2025-02-20 · 34 images stacked"
  - src: findings/assets/decam-2025-four-distant-worlds/cz30.webp
    label: "2019 CZ30 · DECam i · 2025-02-20 · 31 images stacked"
  crosshair: false
  fov_arcsec: 20
coords:
  ra_deg: 192.194569
  dec_deg: -2.463642
  epoch_mjd: 60726.350790
identifiers:
- TNO-CAND-21 (our label)
- TNO-CAND-22 (our label)
- 2015 FJ401
- GqrQ1K4 (MPC isolated tracklet, now linked to 2015 FJ401)
- 2019 CZ30
summary_rows:
- label: TNO-CAND-22 (possibly new)
  value: "twotino (2:1 resonance): a 47.63 au, e 0.141, i 11.9 deg"
  dim: "50.4 au from the Sun; i mag 23.8; observation arc 11.0 years, 10 nights"
- label: TNO-CAND-21 (possibly new)
  value: "not classified: a 43-47 au (68%), i 22.6 deg"
  dim: "39.7 au from the Sun; i mag 23.6; observation arc 37 days, 4 nights"
- label: 2015 FJ401 (recovery)
  value: "cold classical: a 42.68 au, e 0.035, i 1.6 deg"
  dim: "43.4 au from the Sun; i mag 23.5; observation arc 10.0 years, 12 nights"
- label: 2019 CZ30 (recovery)
  value: "near the 5:3 resonance: a 42.26 au, e 0.109, i 14.6 deg"
  dim: "39.1 au from the Sun; i mag 24.0; observation arc 6.1 years, 7 nights"
viewer_data:
  export_pill: Two candidates and two recoveries beyond Neptune
  orbits_file: findings/code/decam-2025-four-distant-worlds/orbits.csv
reproduce:
  command: python3 findings/code/decam-2025-four-distant-worlds/refit.py
  files:
  - path: findings/code/decam-2025-four-distant-worlds/refit.py
    label: Orbit fits, scan of a and e, left-out nights and years, blind prediction and chance test
  - path: findings/code/decam-2025-four-distant-worlds/positions.csv
    label: Our 49 measured positions and the 24 published ones used
  - path: findings/code/decam-2025-four-distant-worlds/orbits.csv
    label: The four orbits with 68% ranges
  - path: findings/code/decam-2025-four-distant-worlds/results.json
    label: Output of the fits and tests
  - path: findings/code/decam-2025-four-distant-worlds/resonance.py
    label: 10-million-year integrations of TNO-CAND-22, 2015 FJ401 and 2019 CZ30
  - path: findings/code/decam-2025-four-distant-worlds/resonance.json
    label: Resonance angles in eight runs per object
  - path: findings/code/decam-2025-four-distant-worlds/NOTES.md
    label: Weak detections, dropped images, controls and searches that found nothing
  repo: null
  data_inputs: NOIRLab Astro Data Archive, DECam programs 2024B-614257, 2014A-0415, 2016A-0397, 2017A-0367, 2019A-0332 and 2020A-0353; MPC observations of 2015 FJ401 and 2019 CZ30
credit:
  observed_by: "2025: DECam program 2024B-614257 (PI R. Monteiro-Oliveira, observer A. Zenteno). 2017 and 2019: DECam programs 2017A-0367 and 2019A-0332 (PI S. S. Sheppard; T. Abbott also observed on 2017-03-23). Older images of TNO-CAND-22: 2014A-0415 (A. von der Linden, A. Wright), 2016A-0397 (A. Wright), 2017A-0367 (S. S. Sheppard) and 2020A-0353 (T. Puzia). First sightings: 2015 FJ401 on Mauna Kea in March 2015 (MPC codes T09, Subaru, and 568); 2019 CZ30 with Subaru (T09) in February 2019. Tracklet GqrQ1K4 was reported to the MPC under the W84 program code of F. Valdes"
  measured_by: "Claude (Anthropic), after first measurements by Gemini (Google), working with T. Lehmann"
  found_by: "2025 images, and the 2017 and 2019 images of 2015 FJ401: Gemini (Google). Older images of TNO-CAND-22, matches to 2015 FJ401 and 2019 CZ30, and orbits: Claude (Anthropic). Project: T. Lehmann"
data:
  survey: DECam (W84)
  release: NOIRLab Astro Data Archive
  usage_rules: Public archival data
known_check:
  date: '2026-12-26'
  sources:
  - MPC distant-object list (10,387 objects), with joint orbit fits to the poorly tracked ones near each path
  - MPC isolated tracklet file
  - Skydex main, its orbit tables, and the 80 newest pull requests
  result: "TNO-CAND-12 and TNO-CAND-5 from our search turned out to be 2019 CZ30 and 2015 FJ401. TNO-CAND-21 and 22 match nothing: the best joint fits to known objects have chi2 above 86,000. With the 2014-2025 orbit of TNO-CAND-22, no poorly tracked object in a similar orbital plane was seen within 30 arcmin of its path, and no slow unlinked tracklet within 7 arcmin. Objects found by others but not yet published can't be checked."
reported_to: "not yet"
---

## Plain-language summary

DECam images show two Kuiper belt candidates and extend the known orbits of 2015 FJ401 and 2019 CZ30. An 11-year observation arc places TNO-CAND-22 in Neptune’s 2:1 resonance, meaning it completes one orbit for every two of Neptune, while TNO-CAND-21 has only 37 days of observations.

## Introduction
Resonant TNOs record how Neptune moved outward early on, and twotinos are among the less common kinds. Many TNOs are effectively lost because a short observation arc leaves the orbit uncertain. 2015 FJ401 had an arc of 11 days and an MPC semimajor axis of 81.1 au, and 2019 CZ30 had 59 days and 52.5 au.

## Methods
Gemini shifted and stacked images from DECam program 2024B-614257. Claude remeasured every position from the raw images, with each 2025 night split into two independent stacks. We searched older DECam images for TNO-CAND-22, and fitted all positions together with published ones of poorly tracked TNOs nearby.

## Results
All four objects appear in both halves of all four 2025 nights.

| Object | Class | a (au) | e | i (deg) | Sun distance 2025 (au) | Observation arc | Nights |
|---|---|---|---|---|---|---|---|
| TNO-CAND-22 | twotino (2:1) | 47.628 ± 0.004 | 0.1411 | 11.872 | 50.41 | 11.0 years | 10 |
| TNO-CAND-21 | not classified | 43-47 | 0.08-0.30 | 22.57 ± 0.10 | 39.68 ± 0.02 | 37 days | 4 |
| 2015 FJ401 | cold classical | 42.682 ± 0.004 | 0.0351 | 1.561 | 43.35 | 10.0 years | 12 |
| 2019 CZ30 | near 5:3 | 42.260 ± 0.004 | 0.1090 | 14.595 | 39.05 | 6.1 years | 7 |

Ranges are 68%. TNO-CAND-22 appears in images from 2014, 2016, 2017 and 2020, each time within about 0.4 arcsec of the position predicted from the other years. Its 2:1 resonance angle librates between 63 and 118 degrees in all eight 10-million-year integrations.

The 2017-2025 orbit of 2015 FJ401 predicts its 2015 positions to within 0.3 arcsec. For 2019 CZ30, none of 300 random shifts of the 2025 positions came close to fitting.

## Discussion
TNO-CAND-21's distance and inclination are solid, but its semimajor axis is not (43 to 53 au at 95%). We didn't find it in older images covering part of its possible path. New images in spring 2027 would settle its orbit.

2019 CZ30 sits at the edge of the 5:3 resonance. In most runs the resonance angle mainly swings around 180 degrees, but it never stays bounded, so we don't call it resonant.

Most older positions of TNO-CAND-22 come from single exposures, and 2017 rests on one. Either candidate could still match an unpublished discovery. We don't give sizes, because the reflectivities are unknown.

## Corrections
- 2026-12-26: TNO-CAND-22's observation arc is now 11.0 years (before: 37 days, a 47-50 au). TNO-CAND-21's ranges now come from a direct scan.
