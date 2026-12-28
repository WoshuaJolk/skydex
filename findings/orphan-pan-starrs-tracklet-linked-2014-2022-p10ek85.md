---
id: orphan-pan-starrs-tracklet-linked-2014-2022-p10ek85
name: "An orphan Pan-STARRS sighting from 2014 linked to a main-belt asteroid orbit (P10eK85)"
short_description: "Orphaned 2014 Pan-STARRS sighting linked to an asteroid orbit traced through public archives to 2022"
claim: "Candidate linkage: the single-night Pan-STARRS 1 tracklet P10eK85 (2014-09-18, MPC Isolated Tracklet File) lies 0.05 to 0.35 arcsec from an orbit fitted without it to DECam and VST positions from 2017 to 2022 and 5 TESS stack detections. With it, one orbit (a 2.583 au, e 0.234, i 30.3 deg) fits 10 positions on 8 nights from 2014-09-18 to 2022-08-06 to 0.07 arcsec rms; the first sighting belongs to Pan-STARRS, and the linkage is not confirmed by the Minor Planet Center."
claim_type: link
kind: asteroid-tracklet-linkage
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
  cutout: "findings/assets/orphan-pan-starrs-tracklet-linked-2014-2022-p10ek85/cutout.webp"
  cutout_label: "DECam g, 90 s, 2018-09-16 (N up, E left)"
  crosshair: true
  fov_arcsec: 40
  survey: auto
coords:
  ra_deg: 3.23333
  dec_deg: -55.36505
  epoch_mjd: 58377.34
identifiers:
  - "P10eK85 (MPC Isolated Tracklet File, Pan-STARRS 1)"
  - "IH18A05 (our label; no MPC designation)"
summary_rows:
  - label: "Pan-STARRS tracklet"
    value: "0.05 to 0.35 arcsec from our orbit"
    dim: "orbit computed without it"
  - label: "positions"
    value: "10 on 8 nights"
    dim: "Pan-STARRS 2014, DECam 2017, 2018, 2022, VST 2018"
  - label: "time span"
    value: "7.9 years"
    dim: "four oppositions"
  - label: "fit"
    value: "0.07 arcsec rms"
    dim: "largest 0.21 arcsec"
  - label: "orbit"
    value: "a 2.583 au, e 0.234, i 30.3 deg"
    dim: "period 4.15 years"
  - label: "size"
    value: "about 0.6 to 1.4 km"
    dim: "from a rough brightness, H near 18.1"
viewer_data:
  export_pill: "Asteroid P10eK85, 2014 to 2022"
  el:
    a: 2.582521
    e: 0.233619
    i: 30.29500
    node: 50.47587
    peri: 270.10072
    M0: 17.86811
    n: 0.23748619
    epoch: 2458400.5
  obs_jd:
    - 2456919.02424
    - 2456919.03458
    - 2456919.04494
    - 2457840.76160
    - 2457841.74952
    - 2458377.84357
    - 2458380.77727
    - 2458419.69890
    - 2458449.61755
    - 2459797.60288
reproduce:
  command: "python3 findings/code/orphan-pan-starrs-tracklet-linked-2014-2022-p10ek85/recompute.py"
  files:
    - path: findings/code/orphan-pan-starrs-tracklet-linked-2014-2022-p10ek85/recompute.py
      label: "Recomputes the quoted counts, spans, scatter and orbit sizes from the tables (standard Python only)"
    - path: findings/code/orphan-pan-starrs-tracklet-linked-2014-2022-p10ek85/positions.csv
      label: "Every ground-based position: time, place on the sky, error, image name, and its distance from the orbit"
    - path: findings/code/orphan-pan-starrs-tracklet-linked-2014-2022-p10ek85/orbit.json
      label: "The orbit: elements, state vector and covariance"
    - path: findings/code/orphan-pan-starrs-tracklet-linked-2014-2022-p10ek85/tess_detections.csv
      label: "The TESS stack detections the search started from"
    - path: findings/code/orphan-pan-starrs-tracklet-linked-2014-2022-p10ek85/tracklet_vs_blind_orbit.csv
      label: "The Pan-STARRS tracklet against the orbit fitted without it"
    - path: findings/code/orphan-pan-starrs-tracklet-linked-2014-2022-p10ek85/astrometry.psv
      label: "ADES PSV astrometry of our own measurements (draft, not yet accepted by the MPC)"
    - path: findings/code/orphan-pan-starrs-tracklet-linked-2014-2022-p10ek85/wrong_motion_stacks.csv
      label: "Control for the VST detection: strongest peak in 205 stacks made on wrong motions"
    - path: findings/code/orphan-pan-starrs-tracklet-linked-2014-2022-p10ek85/refit_all.py
      label: "The orbit fit to all positions"
    - path: findings/code/orphan-pan-starrs-tracklet-linked-2014-2022-p10ek85/linkfit.py
      label: "N-body integration and least-squares fit used by it"
    - path: findings/code/orphan-pan-starrs-tracklet-linked-2014-2022-p10ek85/decam_measure.py
      label: "Gaia-based position measurement in a DECam exposure"
    - path: findings/code/orphan-pan-starrs-tracklet-linked-2014-2022-p10ek85/astrom.py
      label: "Plate solution and trail-matched centroid"
    - path: findings/code/orphan-pan-starrs-tracklet-linked-2014-2022-p10ek85/vst_stack.py
      label: "Stack on the predicted motion (VST and CFHT)"
    - path: findings/code/orphan-pan-starrs-tracklet-linked-2014-2022-p10ek85/forced.py
      label: "Search at a sharp prediction, with its chance rate"
  repo: null
  data_inputs: "TESS full-frame images (MAST), DECam InstCal images (NOIRLab Astro Data Archive), VST/OmegaCAM raw images (ESO Science Archive), Gaia DR3, DES DR2, Legacy Survey DR10, Pan-STARRS1 DR1, MPC orbit and unlinked-observation files, CADC SSOIS, JPL Horizons"
credit:
  observed_by: "Pan-STARRS 1, TESS, Blanco/DECam, VST/OmegaCAM"
  measured_by: "Matthew Adkisson"
  found_by: "First sighted by Pan-STARRS 1 on 2014-09-18 (tracklet P10eK85). Found again independently in TESS stacks, followed through the archives and linked by Matthew Adkisson"
data:
  survey: "TESS, DECam, VST, Pan-STARRS 1, Gaia"
  release: "TESS sector 2 full-frame images, DECam InstCal, Gaia DR3, MPC files of 2026-12-27"
  usage_rules: "Public data"
known_check:
  date: "2026-12-27"
  sources: ["MPCORB (file of 2026-12-27), by orbit", "JPL small-body identification service", "IMCCE SkyBoT", "MPC Isolated Tracklet File (file of 2026-12-27)", "Skydex findings (repository copy of 2026-12-27)"]
  result: "The object is in the MPC Isolated Tracklet File as the single-night Pan-STARRS 1 tracklet P10eK85 (2014-09-18), not linked to any orbit in the file of 2026-12-27. No object on this orbit is in MPCORB, the JPL identification service or SkyBoT; the nearest catalogued orbit, (91337) 1999 JG14, differs by 17 degrees in node. SkyBoT lists no known object within 3 arcmin of the 2017 and 2022 positions. Skydex: none of 14,415 posted orbits matches and no moving-object entry lies within 2 degrees. Not checked: MPChecker, unpublished survey data, and anything reported or linked after 2026-12-27."
reported_to: "Minor Planet Center Helpdesk, 2026-12-27 (request for verification as an archival submitter); positions not yet accepted"
---

## Plain-language summary
In 2014 the Pan-STARRS telescope recorded a faint moving dot on one night and nobody could tell what it was. We found an asteroid in stacked TESS space-telescope images from 2018, traced it through public telescope pictures from 2017 to 2022, and its path runs straight through that 2014 dot. So the old sighting now has an orbit: an ordinary asteroid about a kilometre across, between Mars and Jupiter.

## Introduction
The Minor Planet Center keeps millions of single-night sightings that have never been tied to an orbit. An orbit from other data that lands on one of them, without having used it, is a strong test of both.

## Methods
We stacked 27 days of TESS full-frame images (sector 2, camera 2, CCD 1, August to September 2018) along trial motions and masked known asteroids. The CADC SSOIS service listed public exposures along the orbit. In each one we kept only sources absent from deep catalogues of fixed objects (DES DR2, Legacy Survey DR10, Pan-STARRS1, Gaia DR3) and measured positions against Gaia DR3 stars. The orbit is an N-body least-squares fit (Sun and planets). With the orbit from 2017 to 2022 fixed, we then compared every tracklet of the MPC unlinked file (2004 to 2026) with the predicted position and motion at its own time.

## Results
| Night (UTC) | Telescope | Positions (bands) | How found | S/N | Largest distance from orbit (arcsec) |
|---|---|---|---|---|---|
| 2014-09-18 | Pan-STARRS 1 | 3 (i, i, i) | reported by the survey (MPC unlinked file) | not given | 0.21 |
| 2017-03-28 | Blanco 4 m / DECam | 1 (r) | forced search at the prediction | 8 | 0.04 |
| 2017-03-29 | Blanco 4 m / DECam | 1 (r) | single exposure | 7 | 0.06 |
| 2018-09-16 | Blanco 4 m / DECam | 1 (g) | single exposure | 21 | 0.02 |
| 2018-09-19 | Blanco 4 m / DECam | 1 (z) | single exposure | 16 | 0.06 |
| 2018-10-28 | Blanco 4 m / DECam | 1 (i) | single exposure | 14 | 0.03 |
| 2018-11-27 | VST 2.6 m / OmegaCAM | 1 (i) | stack of 5 exposures | 5 | 0.09 |
| 2022-08-06 | Blanco 4 m / DECam | 1 (i) | galaxy subtracted | 25 | 0.09 |

Before the tracklet was used, its three positions lay +0.05, +0.15, +0.10 arcsec east and +0.23, +0.25, +0.35 arcsec north of the predicted ones, and its motion agreed to 0.3 arcsec per hour. It is the only tracklet in the file within 0.15 degrees of the prediction at its own time. The orbit has perihelion 1.98 au, aphelion 3.19 au and period 4.15 years.

## Discussion
- **Credit:** Pan-STARRS saw it first. What is new here is the orbit and the positions from 2017, 2018 and 2022.
- **2022 position:** the object sat on the edge of a 16th-magnitude galaxy. We subtracted a deep image from other nights; 11 control points around the galaxy show no such excess.
- **2017 positions:** S/N 7 and 8 in single exposures. The 2017-03-28 one was found by looking where the orbit pointed (chance 0.2% at a random source-free place). A g exposure that night (6.3 sigma, chance 1.1%) is listed in the table file but not used.
- **VST 2018:** a five-exposure stack at 5.3 sigma, expected by chance within 10 arcsec of the prediction in 0.04% of wrong-motion stacks. It is in the fit but is too weak to report on its own.
- **Status:** not confirmed by the Minor Planet Center. A request to be verified as an archival submitter was filed on 2026-12-27.
- **Decisive test:** MPC processing of the linkage, or one new observation at a future opposition.
