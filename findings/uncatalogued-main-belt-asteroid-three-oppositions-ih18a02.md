---
id: uncatalogued-main-belt-asteroid-three-oppositions-ih18a02
name: "An uncatalogued main-belt asteroid followed through three oppositions (IH18A02)"
short_description: "Kilometre-sized asteroid found in TESS image stacks and traced through public archives from 2014 to 2021"
claim: "Candidate new main-belt asteroid: one orbit (a 2.355 au, e 0.249, i 23.9 deg) fits 17 positions on 9 nights from 2014-07-27 to 2021-06-02 in CFHT, VST and DECam archive images to 0.05 arcsec rms, plus 8 TESS stack detections. No object on this orbit is in MPCORB, the JPL identification service, SkyBoT or the MPC unlinked file (files of 2026-12-27); not confirmed by the Minor Planet Center."
claim_type: new discovery
kind: main-belt-asteroid
uat:
  - Asteroids
  - Main belt asteroids
  - Astrometry
  - Orbit determination
moving: true
discoverer: "Matthew Adkisson (@matthewadkisson)"
discovered_date: "2026-12-27"
viewer: solar-orbit
images:
  cutout: "findings/assets/uncatalogued-main-belt-asteroid-three-oppositions-ih18a02/cutout.webp"
  cutout_label: "DECam r, 90 s, 2018-09-14 (N up, E left)"
  crosshair: true
  fov_arcsec: 40
  survey: auto
coords:
  ra_deg: 1.45860
  dec_deg: -49.67691
  epoch_mjd: 58375.27
identifiers:
  - "IH18A02 (our label; no MPC designation)"
summary_rows:
  - label: "positions"
    value: "17 on 9 nights"
    dim: "CFHT 2014, VST and DECam 2018, DECam 2021"
  - label: "time span"
    value: "6.8 years"
    dim: "three oppositions"
  - label: "fit"
    value: "0.05 arcsec rms"
    dim: "largest 0.14 arcsec"
  - label: "orbit"
    value: "a 2.355 au, e 0.249, i 23.9 deg"
    dim: "period 3.61 years"
  - label: "size"
    value: "about 0.5 to 1.0 km"
    dim: "from a rough brightness, H near 18.8"
  - label: "catalogue match"
    value: "none"
    dim: "MPCORB, JPL, SkyBoT, MPC unlinked file"
viewer_data:
  export_pill: "Asteroid IH18A02, 2014 to 2021"
  el:
    a: 2.355268
    e: 0.248570
    i: 23.92618
    node: 101.85183
    peri: 251.53625
    M0: 3.12828
    n: 0.27267396
    epoch: 2458400.5
  obs_jd:
    - 2456865.81175
    - 2458306.84106
    - 2458306.85042
    - 2458306.85510
    - 2458306.85986
    - 2458375.76726
    - 2458375.76862
    - 2458375.76999
    - 2458380.74580
    - 2458410.64010
    - 2458431.68840
    - 2458431.68977
    - 2458437.54977
    - 2458450.64577
    - 2458450.64715
    - 2459367.66845
    - 2459367.66936
reproduce:
  command: "python3 findings/code/uncatalogued-main-belt-asteroid-three-oppositions-ih18a02/recompute.py"
  files:
    - path: findings/code/uncatalogued-main-belt-asteroid-three-oppositions-ih18a02/recompute.py
      label: "Recomputes the quoted counts, spans, scatter and orbit sizes from the tables (standard Python only)"
    - path: findings/code/uncatalogued-main-belt-asteroid-three-oppositions-ih18a02/positions.csv
      label: "Every ground-based position: time, place on the sky, error, image name, and its distance from the orbit"
    - path: findings/code/uncatalogued-main-belt-asteroid-three-oppositions-ih18a02/orbit.json
      label: "The orbit: elements, state vector and covariance"
    - path: findings/code/uncatalogued-main-belt-asteroid-three-oppositions-ih18a02/tess_detections.csv
      label: "The TESS stack detections the search started from"
    - path: findings/code/uncatalogued-main-belt-asteroid-three-oppositions-ih18a02/astrometry.psv
      label: "ADES PSV astrometry of our own measurements (draft, not yet accepted by the MPC)"
    - path: findings/code/uncatalogued-main-belt-asteroid-three-oppositions-ih18a02/wrong_motion_stacks.csv
      label: "Control for the VST detection: strongest peak in 205 stacks made on wrong motions"
    - path: findings/code/uncatalogued-main-belt-asteroid-three-oppositions-ih18a02/refit_all.py
      label: "The orbit fit to all positions"
    - path: findings/code/uncatalogued-main-belt-asteroid-three-oppositions-ih18a02/linkfit.py
      label: "N-body integration and least-squares fit used by it"
    - path: findings/code/uncatalogued-main-belt-asteroid-three-oppositions-ih18a02/decam_measure.py
      label: "Gaia-based position measurement in a DECam exposure"
    - path: findings/code/uncatalogued-main-belt-asteroid-three-oppositions-ih18a02/astrom.py
      label: "Plate solution and trail-matched centroid"
    - path: findings/code/uncatalogued-main-belt-asteroid-three-oppositions-ih18a02/vst_stack.py
      label: "Stack on the predicted motion (VST and CFHT)"
    - path: findings/code/uncatalogued-main-belt-asteroid-three-oppositions-ih18a02/forced.py
      label: "Search at a sharp prediction, with its chance rate"
  repo: null
  data_inputs: "TESS full-frame images (MAST), DECam InstCal images (NOIRLab Astro Data Archive), VST/OmegaCAM raw images (ESO Science Archive), CFHT/MegaCam images (CADC), Gaia DR3, DES DR2, Legacy Survey DR10, Pan-STARRS1 DR1, MPC orbit and unlinked-observation files, CADC SSOIS, JPL Horizons"
credit:
  observed_by: "TESS, CFHT/MegaCam, VST/OmegaCAM, Blanco/DECam"
  measured_by: "Matthew Adkisson"
  found_by: "Matthew Adkisson"
data:
  survey: "TESS, DECam, VST, CFHT, Gaia"
  release: "TESS sector 2 full-frame images, DECam InstCal, Gaia DR3, MPC files of 2026-12-27"
  usage_rules: "Public data"
known_check:
  date: "2026-12-27"
  sources: ["MPCORB (file of 2026-12-27), by orbit", "JPL small-body identification service", "IMCCE SkyBoT", "MPC Isolated Tracklet File (file of 2026-12-27)", "Skydex findings (repository copy of 2026-12-27)"]
  result: "No match. The four catalogued orbits that look most similar (2019 ND87, 2014 RB95, 2021 UE123, 2022 SU267) miss the TESS positions by 289 to 9180 arcsec in full orbit fits. Nine multi-opposition orbits of similar shape are 15 to 152 degrees away along the orbit. SkyBoT lists no known object within 3 arcmin of any position outside the 2018 season except (400195) 2006 YL8, 161 arcsec from the 2014 position. No tracklet in the MPC unlinked file matches the orbit in position and motion. Skydex: none of 14,415 posted orbits matches and no moving-object entry lies within 2 degrees. Not checked: MPChecker, unpublished survey data, and anything reported after 2026-12-27."
reported_to: "Minor Planet Center Helpdesk, 2026-12-27 (request for verification as an archival submitter); positions not yet accepted"
---

## Plain-language summary
We found a faint moving dot in stacked images from the TESS space telescope, then found the same object in ordinary telescope pictures taken in 2014, 2018 and 2021 that are open to the public. All of those sightings fit one path around the Sun, between Mars and Jupiter. It is an ordinary small asteroid, about a kilometre across, that does not appear in the catalogues we checked.

## Introduction
TESS images are too coarse (21 arcsec pixels) to give positions that anyone can check, so a moving object found there needs sharper pictures before it counts as real.

## Methods
We stacked 27 days of TESS full-frame images (sector 2, camera 2, CCD 1, August to September 2018) along trial motions; in the two clean stretches all 80 planted fakes were recovered at magnitude 20.0 and 42 of 80 at 20.5. Known asteroids were masked from MPC orbits. The CADC SSOIS service listed public exposures along the orbit. In each one we kept only sources absent from deep catalogues of fixed objects (DES DR2, Legacy Survey DR10, Pan-STARRS1, Gaia DR3) and measured positions against Gaia DR3 stars with proper motions applied. The orbit is an N-body least-squares fit (Sun and planets).

## Results
| Night (UTC) | Telescope | Positions (bands) | How found | S/N | Largest distance from orbit (arcsec) |
|---|---|---|---|---|---|
| 2014-07-27 | CFHT 3.6 m / MegaCam | 1 (r) | stack of 3 exposures | 15 | 0.07 |
| 2018-07-07 | VST 2.6 m / OmegaCAM | 4 (r, r, r, r) | single exposure | 8 to 15 | 0.14 |
| 2018-09-14 | Blanco 4 m / DECam | 3 (r, i, g) | single exposure | 37 to 52 | 0.02 |
| 2018-09-19 | Blanco 4 m / DECam | 1 (z) | single exposure | 9 | 0.06 |
| 2018-10-19 | Blanco 4 m / DECam | 1 (z) | single exposure | 10 | 0.03 |
| 2018-11-09 | Blanco 4 m / DECam | 2 (r, g) | single exposure | 12 to 18 | 0.04 |
| 2018-11-15 | Blanco 4 m / DECam | 1 (i) | single exposure | 9 | 0.06 |
| 2018-11-28 | Blanco 4 m / DECam | 2 (r, g) | single exposure | 13 to 16 | 0.09 |
| 2021-06-02 | Blanco 4 m / DECam | 2 (r, g) | forced search at the prediction | 8 to 9 | 0.07 |

The VST stack on the predicted motion peaks at 22.9 sigma, 0.6 arcsec from the prediction; none of 205 stacks on wrong motions exceeds 10.7. The 2014 CFHT source is 14.7 sigma in a three-exposure stack, with nothing at that place in deeper Legacy Survey images taken on other nights. The 2021 detections are 8.7 and 7.6 sigma within 0.4 arcsec of the prediction; at 4000 random places free of catalogued sources the chance of each is 0.4%. The orbit has perihelion 1.77 au, aphelion 2.94 au and period 3.61 years.

## Discussion
- **2014 position:** the object moved only 1.1 arcsec between the three CFHT exposures, so no single exposure shows it clearly (S/N 2 to 6). The position comes from their stack.
- **2021 positions:** both are faint and were found by looking where the orbit pointed. Three days earlier the object passed within 0.1 arcsec of a 20th-magnitude star and cannot be measured.
- **Brightness:** H near 18.8 rests on TESS and uncalibrated archive magnitudes; treat the size as rough.
- **Status:** not confirmed by the Minor Planet Center. A request to be verified as an archival submitter was filed on 2026-12-27.
- **Decisive test:** MPC processing of the positions, or one new observation at a future opposition.
