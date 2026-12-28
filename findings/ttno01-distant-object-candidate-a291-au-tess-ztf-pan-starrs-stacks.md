---
id: ttno01-distant-object-candidate-a291-au-tess-ztf-pan-starrs-stacks
name: "TTNO01"
short_description: "Candidate body beyond Neptune on a long, steeply tilted orbit, seen only in stacked TESS, ZTF and Pan-STARRS images"
claim: "Candidate trans-Neptunian object: one orbit (a 291.3 +/- 0.6 au, q 32.06 au, e 0.890, i 46.89 deg) fits shift-and-stack detections in three TESS sectors, eight ZTF seasons (2018 to 2026) and three Pan-STARRS1 seasons (2011 to 2014), chi-square 25.3 for 66 degrees of freedom. It has not been seen in any single exposure. No match in MPCORB, the MPC unlinked file or Skydex on 2026-12-27; held by the Minor Planet Center for validation, not confirmed."
claim_type: candidate
kind: trans-neptunian-object-candidate
uat:
  - Trans-Neptunian objects
  - Scattered disk objects
  - Astrometry
  - Orbit determination
moving: true
discoverer: "Matthew Adkisson (@matthewadkisson)"
discovered_date: "2026-12-22"
viewer: solar-orbit
images:
  cutout: "findings/assets/ttno01-distant-object-candidate-a291-au-tess-ztf-pan-starrs-stacks/cutout.webp"
  cutout_label: "Pan-STARRS1 2009 to 2014, 59 single-epoch images stacked along the path predicted from TESS and ZTF only; S/N map, peak 11.3 (N up, E left)"
  crosshair: true
  fov_arcsec: 40.25
  survey: auto
coords:
  ra_deg: 95.84928
  dec_deg: 47.51299
  epoch_mjd: 60238.4479
identifiers:
  - "TTNO01 (our label and the trkSub in the MPC submission; no MPC designation)"
summary_rows:
  - label: "orbit"
    value: "a 291 au, q 32.1 au, i 46.9 deg"
    dim: "e 0.890; period about 4967 years"
  - label: "detections"
    value: "image stacks only"
    dim: "3 TESS sectors, 8 ZTF seasons, 3 Pan-STARRS seasons"
  - label: "time span"
    value: "14.1 years"
    dim: "2011-12-16 to 2026-01-17"
  - label: "fit"
    value: "chi-square 25.3 for 66"
    dim: "ZTF within 0.8 arcsec, Pan-STARRS within 0.2"
  - label: "brightness"
    value: "V about 22"
    dim: "H near 6.0: roughly 190 to 420 km"
  - label: "single exposures"
    value: "none"
    dim: "too faint for the surveys searched"
  - label: "catalogue match"
    value: "none"
    dim: "MPCORB, MPC unlinked file, Skydex"
viewer_data:
  export_pill: "TTNO01, candidate, a 291 au"
  el:
    a: 291.25688
    e: 0.88991
    i: 46.88738
    node: 68.33223
    peri: 85.24138
    M0: 358.44439
    n: 0.00019842
    epoch: 2460299.238
  obs_jd:
    - 2455911.81079
    - 2456283.89664
    - 2456673.87771
    - 2458378.01162
    - 2458476.80370
    - 2458585.65157
    - 2458760.95556
    - 2458812.85434
    - 2458818.62964
    - 2458828.62964
    - 2458838.62964
    - 2458867.69631
    - 2459099.93072
    - 2459274.65498
    - 2459345.65472
    - 2459423.99288
    - 2459471.96581
    - 2459536.86940
    - 2459797.98425
    - 2459880.90581
    - 2459939.74708
    - 2459949.74708
    - 2459959.74708
    - 2460036.68228
    - 2460163.98368
    - 2460238.94792
    - 2460289.23705
    - 2460299.23705
    - 2460309.23705
    - 2460441.66498
    - 2460534.99263
    - 2460663.91100
    - 2460795.67661
    - 2460939.89370
    - 2460999.92440
    - 2461057.84063
reproduce:
  command: "python3 findings/code/ttno01-distant-object-candidate-a291-au-tess-ztf-pan-starrs-stacks/recompute.py"
  files:
    - path: findings/code/ttno01-distant-object-candidate-a291-au-tess-ztf-pan-starrs-stacks/recompute.py
      label: "Recomputes the quoted counts, spans, scatter and orbit sizes from the tables (standard Python only)"
    - path: findings/code/ttno01-distant-object-candidate-a291-au-tess-ztf-pan-starrs-stacks/positions.csv
      label: "Every position: time, place on the sky, error, S/N, and its distance from the orbit"
    - path: findings/code/ttno01-distant-object-candidate-a291-au-tess-ztf-pan-starrs-stacks/orbit.json
      label: "The orbit: elements, state vector and covariance"
    - path: findings/code/ttno01-distant-object-candidate-a291-au-tess-ztf-pan-starrs-stacks/ephemeris_2027.csv
      label: "Predicted place on the first of each month of 2027, with its uncertainty"
    - path: findings/code/ttno01-distant-object-candidate-a291-au-tess-ztf-pan-starrs-stacks/mpc_check_2026-12-27.json
      label: "Same-day comparison with the MPC orbit file and unlinked-observation file"
    - path: findings/code/ttno01-distant-object-candidate-a291-au-tess-ztf-pan-starrs-stacks/astrometry_ztf_submitted.psv
      label: "ADES file sent to the MPC on 2026-12-23: one position per ZTF season, made before the later fix"
    - path: findings/code/ttno01-distant-object-candidate-a291-au-tess-ztf-pan-starrs-stacks/astrometry_panstarrs_not_submitted.psv
      label: "ADES draft of the three Pan-STARRS stack positions (not sent to the MPC)"
  repo: null
  data_inputs: "TESS full-frame images (MAST), ZTF science-minus-reference images (IRSA), Pan-STARRS1 single-epoch warp images (MAST), Bok 90Prime and Mayall Mosaic-3 images (NOIRLab Astro Data Archive), CFHT MegaCam images (CADC), Gaia DR3, JPL DE440, MPC orbit and unlinked-observation files"
credit:
  observed_by: "TESS, ZTF, Pan-STARRS1"
  measured_by: "Matthew Adkisson"
  found_by: "Matthew Adkisson"
data:
  survey: "TESS, ZTF, Pan-STARRS1, Legacy Surveys imaging, Gaia"
  release: "Public archive data; MPC files of 2026-12-27"
  usage_rules: "Public data"
known_check:
  date: "2026-12-27"
  sources: ["MPCORB (file of 2026-12-27): every orbit propagated to 2026-12-27, and orbits in the same plane", "MPC Isolated Tracklet File (file of 2026-12-27), by position along the track", "Skydex findings (repository of 2026-12-28 06:01 UTC): every dated position and every posted orbit", "On 2026-12-25: MPCORB, the MPC daily orbit update, the MPC list of distant objects, JPL Small-Body Database, IMCCE SkyBoT", "OrbitSift released positions (arXiv:2611.14330)"]
  result: "No match. No catalogued orbit puts an object farther than 15 au within 1 degree of the predicted place on 2026-12-27, and none shares the orbit plane (inclination within 0.5 deg, node within 2 deg). Of 393,901 unlinked MPC observations in that part of the sky, the nearest to the track is 18 arcmin away. Skydex: none of 115,026 dated positions lies within 2 arcmin of the track and none of 10,674 posted orbits with a node shares the plane. Not checked: MPChecker, unpublished survey data, the 110 OrbitSift objects whose positions are held back in part or in full, and anything reported after 2026-12-27."
reported_to: "Minor Planet Center: eight ZTF stack positions, submission 2026-12-23T11:16:55.504_0000CRee (2026-12-23), and Helpdesk ticket MPCHLP-7672; held for validation (stacked detections, observatory code I41), no decision yet. The Pan-STARRS positions have not been sent."
---

## Plain-language summary
We added up many public images along possible paths and found a faint object far beyond Neptune. It shows up in stacked images from three telescopes (TESS, ZTF and Pan-STARRS) taken between 2011 and 2025, and one path around the Sun fits all of them. The path is unusual: very elongated (about 32 to 550 times the Earth-Sun distance) and tilted 47 degrees. Nobody has yet seen the object in a single picture, so it remains a candidate.

## Introduction
Objects with perihelion near Neptune and semi-major axes of hundreds of au are rare and matter for models of the outer Solar System. This one comes from a blind shift-and-stack search of TESS full-frame images.

## Methods
TESS: a blind search of sector 73 gave the first signal. Bound orbits through it predicted where to look in sectors 60 and 19, and the test for each was written down before that sector was searched. ZTF: for each July-to-June season, public difference images were stacked along the orbit family; a season counts as detected if its peak has S/N of at least 7 and beats the same search in 48 control boxes. Pan-STARRS1: 59 single-epoch images from 2009 to 2014 were stacked along the path predicted from TESS and ZTF only, with stars masked. The orbit is an N-body least-squares fit (Sun and planets); a second integrator reproduces its residuals.

## Results
| Data | Dates | Images (nights) | S/N | Best control | Largest distance from orbit (arcsec) |
|---|---|---|---|---|---|
| TESS sector 19 | 2019-12-01 to 2019-12-21 | one sector | 8.1 | 5.19 | 10 (21 arcsec pixels) |
| TESS sector 60 | 2022-12-26 to 2023-01-15 | one sector | 8.6 | 6.0 | 8 (21 arcsec pixels) |
| TESS sector 73 | 2023-12-10 to 2023-12-30 | one sector | 9.5 | blind search | 24 (21 arcsec pixels) |
| ZTF 2018-19 | 2018-09-16 to 2019-04-12 | 185 (89) | 15.5 | 5.5 | 0.8 |
| ZTF 2019-20 (not counted) | 2019-10-04 to 2020-01-19 | 341 (87) | 14.7 | 6.2 | 0.7 |
| ZTF 2020-21 | 2020-09-07 to 2021-05-11 | 329 (120) | 19.3 | 6.0 | 0.8 |
| ZTF 2021-22 | 2021-07-28 to 2021-11-18 | 97 (38) | 16.2 | 6.1 | 0.5 |
| ZTF 2022-23 | 2022-08-06 to 2023-04-02 | 124 (65) | 17.3 | 6.5 | 0.7 |
| ZTF 2023-24 | 2023-08-07 to 2024-05-11 | 167 (77) | 20.2 | 5.8 | 0.6 |
| ZTF 2024-25 | 2024-08-12 to 2025-04-30 | 137 (75) | 15.2 | 6.6 | 0.6 |
| ZTF 2025-26 (not counted) | 2025-09-21 to 2026-01-17 | 73 (45) | 14.3 | 5.7 | 0.6 |
| Pan-STARRS1 2011.7-2012.1 | mid 2011-12-16 | 12 (7) | 8.4 | - | 0.1 |
| Pan-STARRS1 2012.7-2013.1 | mid 2012-12-22 | 19 (10) | 8.9 | - | 0.1 |
| Pan-STARRS1 2013.9-2014.7 | mid 2014-01-16 | 8 (4) | 6.3 | - | 0.2 |

All six counted ZTF seasons pass (S/N 15.2 to 20.2; best controls 5.5 to 6.6), and each season still shows the object in both halves of its nights. The Pan-STARRS stack on the predicted path peaks at S/N 11.3, 3.2 arcsec from the prediction, whose own uncertainty was about 3 arcsec; nothing else in the 70 arcsec map exceeds 4.8. Restacked along the refitted orbit the peak is 15.7. Perihelion is at 32.06 au, near the year 2045; the object is now 37.3 au from the Sun. Predicted place on 2027-01-01: RA 101.4232, Dec +51.7712 deg, uncertain by 0.5 arcsec.

## Discussion
- **Stacks only:** every detection is a sum of many images. No single exposure shows the object, so nobody can check it the usual way yet.
- **A blind ZTF test failed:** a separate search of whole ZTF fields, with its rule fixed beforehand, found the object in only one of four seasons (2023-24, S/N 12.9). The other seasons had blank image patches or too few images.
- **Two ZTF seasons are not counted:** 2019-20 was the first season tried and the rule was changed after it; in 2025-26 the search box had to be moved after the first run.
- **Earlier images:** the two 2010 Pan-STARRS groups (S/N 4.8 and 5.4) are too weak to use. Two CFHT exposures of 2002 show nothing significant.
- **Submitted file:** the ZTF positions sent to the MPC were made before a fix that moved two of them by 1.1 and 0.4 arcsec (quoted errors 1.0).
- **Errors** are formal errors.
- **Same search, known objects:** it also recovered Skydex P9c0002 (@AppleLamps), nscn-v3-0182 (S. Usatyuk) and 2026 WM7, all reported by others first.
- **Decisive test:** one deep exposure at the predicted place (see the ephemeris file), V about 22.
