---
id: ttno04-neptune-crossing-object-candidate-a63-au-archive-exposures
name: "TTNO04"
short_description: "Candidate distant body that comes inside Neptune's orbit, seen in image stacks and in 4 single archive exposures"
claim: "Candidate new trans-Neptunian object: one orbit (a 62.798 +/- 0.010 au, e 0.565, i 38.49 deg, q 27.31 au) fits 4 single archive exposures on 4 nights from 2015-11-22 to 2018-01-13 (Mayall 4 m, Bok 2.3 m) to within 0.05 arcsec, plus stack detections in TESS, eight ZTF seasons (2018 to 2026) and 2 Pan-STARRS1 seasons; arc 14.2 years. No match in MPCORB, the MPC unlinked file or Skydex on 2026-12-27; held by the Minor Planet Center for validation, not confirmed."
claim_type: new discovery
kind: trans-neptunian-object-candidate
uat:
  - Trans-Neptunian objects
  - Scattered disk objects
  - Astrometry
  - Orbit determination
moving: true
discoverer: "Matthew Adkisson (@matthewadkisson)"
discovered_date: "2026-12-24"
viewer: solar-orbit
images:
  cutout: "findings/assets/ttno04-neptune-crossing-object-candidate-a63-au-archive-exposures/cutout.webp"
  cutout_label: "Mayall Mosaic-3 z, 140 s, 2015-11-22, single exposure, S/N 14 (N up, E left)"
  crosshair: true
  fov_arcsec: 40
  survey: auto
coords:
  ra_deg: 91.33069
  dec_deg: 56.31567
  epoch_mjd: 57348.3258
identifiers:
  - "TTNO04 (our label and the trkSub in the MPC submission; no MPC designation)"
summary_rows:
  - label: "orbit"
    value: "a 62.8 au, e 0.565, i 38.5 deg"
    dim: "q 27.3 au, period about 497 years"
  - label: "single exposures"
    value: "4 on 4 nights"
    dim: "Mayall 4 m, Bok 2.3 m; within 0.05 arcsec of the orbit"
  - label: "stacks"
    value: "TESS, 8 ZTF seasons, 2 Pan-STARRS seasons"
    dim: "ZTF S/N 9.4 to 18.8"
  - label: "time span"
    value: "14.2 years"
    dim: "2011-09-14 to 2025-11-13"
  - label: "brightness"
    value: "V about 22.4"
    dim: "H near 8.0: roughly 70 to 160 km"
  - label: "catalogue match"
    value: "none"
    dim: "MPCORB, MPC unlinked file, Skydex"
viewer_data:
  export_pill: "TTNO04, candidate, a 63 au"
  el:
    a: 62.79843
    e: 0.56506
    i: 38.49030
    node: 321.52707
    peri: 163.98603
    M0: 354.76072
    n: 0.00198185
    epoch: 2459949.747891
  obs_jd:
    - 2455819.05772
    - 2456662.82030
    - 2457348.82585
    - 2457349.82419
    - 2458084.81148
    - 2458131.75151
    - 2458429.90503
    - 2458862.77531
    - 2459222.80429
    - 2459520.91284
    - 2459583.37231
    - 2459593.37231
    - 2459603.37231
    - 2459881.95060
    - 2459939.74709
    - 2459949.74709
    - 2459959.74709
    - 2460315.84589
    - 2460674.89862
    - 2460993.03121
reproduce:
  command: "python3 findings/code/ttno04-neptune-crossing-object-candidate-a63-au-archive-exposures/recompute.py"
  files:
    - path: findings/code/ttno04-neptune-crossing-object-candidate-a63-au-archive-exposures/recompute.py
      label: "Recomputes the quoted counts, spans, scatter and orbit sizes from the tables (standard Python only)"
    - path: findings/code/ttno04-neptune-crossing-object-candidate-a63-au-archive-exposures/positions.csv
      label: "Every position: time, place on the sky, error, S/N, and its distance from the orbit"
    - path: findings/code/ttno04-neptune-crossing-object-candidate-a63-au-archive-exposures/orbit.json
      label: "The orbit: elements, state vector and covariance"
    - path: findings/code/ttno04-neptune-crossing-object-candidate-a63-au-archive-exposures/ephemeris_2027.csv
      label: "Predicted place on the first of each month of 2027, with its uncertainty"
    - path: findings/code/ttno04-neptune-crossing-object-candidate-a63-au-archive-exposures/mpc_check_2026-12-27.json
      label: "Same-day comparison with the MPC orbit file and unlinked-observation file"
    - path: findings/code/ttno04-neptune-crossing-object-candidate-a63-au-archive-exposures/astrometry_ztf_submitted.psv
      label: "ADES file sent to the MPC on 2026-12-25: one position per ZTF season"
    - path: findings/code/ttno04-neptune-crossing-object-candidate-a63-au-archive-exposures/astrometry_archive_not_submitted.psv
      label: "ADES draft of the single-exposure and Pan-STARRS positions (not sent to the MPC)"
  repo: null
  data_inputs: "TESS full-frame images (MAST), ZTF science-minus-reference images (IRSA), Pan-STARRS1 single-epoch warp images (MAST), Bok 90Prime and Mayall Mosaic-3 images (NOIRLab Astro Data Archive), CFHT MegaCam images (CADC), Gaia DR3, JPL DE440, MPC orbit and unlinked-observation files"
credit:
  observed_by: "TESS, ZTF, Pan-STARRS1, Bok/90Prime, Mayall/Mosaic-3"
  measured_by: "Matthew Adkisson"
  found_by: "Matthew Adkisson"
data:
  survey: "TESS, ZTF, Pan-STARRS1, Legacy Surveys imaging, Gaia"
  release: "Public archive data; MPC files of 2026-12-27"
  usage_rules: "Public data"
known_check:
  date: "2026-12-27"
  sources: ["MPCORB (file of 2026-12-27): every orbit propagated to 2026-12-27, and orbits in the same plane", "MPC Isolated Tracklet File (file of 2026-12-27), by position along the track", "Skydex findings (repository of 2026-12-28 06:01 UTC): every dated position and every posted orbit", "On 2026-12-25: MPCORB, the MPC daily orbit update, the MPC list of distant objects, JPL Small-Body Database, IMCCE SkyBoT", "OrbitSift released positions (arXiv:2611.14330)"]
  result: "No match. No catalogued orbit puts an object farther than 15 au within 1 degree of the predicted place on 2026-12-27. None shares the orbit plane (inclination within 0.5 deg, node within 2 deg). Of 393,901 unlinked MPC observations in that part of the sky, the nearest to the track is 6 arcmin away. Skydex: none of 115,026 dated positions lies within 2 arcmin of the track and no posted orbit matches. Not checked: MPChecker, unpublished survey data, OrbitSift objects whose positions are held back, and anything reported after 2026-12-27."
reported_to: "Minor Planet Center: eight ZTF stack positions, submission 2026-12-25T18:27:37.015_0000CS54 (2026-12-25), under Helpdesk ticket MPCHLP-7672; held for validation (stacked detections, observatory code I41), no decision yet. The single-exposure and Pan-STARRS positions have not been sent."
---

## Plain-language summary
We added up public TESS images along possible paths and found a faint object beyond Neptune. We then found it in stacked images from two other surveys and, more importantly, as an ordinary point of light in 4 single pictures from larger telescopes taken between 2015 and 2018. One path around the Sun fits everything over 14 years. It is not in the catalogues we checked.

## Introduction
Its perihelion (27.3 au) lies inside Neptune's orbit while its aphelion is near 98 au, so the orbit is Neptune-crossing and probably unstable over long times. It reaches perihelion around 2030.

## Methods
TESS: two weak signals from blind shift-and-stack searches, S/N 7.7 in sector 47 and 8.1 in sector 60. The first is below our own threshold of 7.95; they were followed up because one bound orbit fits both. ZTF: for each July-to-June season, public difference images were stacked along the orbit; a season counts as detected if its peak has S/N of at least 7 and beats the same search in 48 control boxes. The orbit from TESS and ZTF alone then predicted where to look in public archive exposures (Mayall 4 m, Bok 2.3 m) and in Pan-STARRS1 single-epoch images, which were stacked by season. Single-exposure positions were measured against Gaia DR3 stars. The orbit is an N-body least-squares fit (Sun and planets).

## Results
| Data | Dates | Positions | S/N | Largest distance from orbit (arcsec) |
|---|---|---|---|---|
| Mayall 4 m / Mosaic-3, single exposures | 2015-11-22 to 2015-11-23 | 2 (z) | 7.9 to 14.0 | 0.05 |
| Bok 2.3 m / 90Prime, single exposures | 2017-11-27 to 2018-01-13 | 2 (g, r) | 10.6 to 11.3 | 0.05 |
| ZTF season stacks | 2018 to 2026 | 8 (one per season) | 9.4 to 18.8 | 0.20 |
| Pan-STARRS1 season stacks | 2011 to 2014 | 2 | 7.4 to 7.9 | 0.09 |
| TESS sector 47 stack | 2022-01-03 to 2022-01-23 | 3 | 7.7 | 13 (21 arcsec pixels) |
| TESS sector 60 stack | 2022-12-26 to 2023-01-15 | 3 | 8.1 | 14 (21 arcsec pixels) |

Every single exposure and Pan-STARRS stack lay within 0.34 arcsec of the place predicted from TESS and ZTF alone (chi-square 2.6 for 12 values), before any refit. Seven ZTF seasons were tested without refitting and all passed (best controls 3.0 to 5.2); 2021-22 was used to fit the orbit and is not an independent test. The full fit has chi-square 16.1 for 34 degrees of freedom. The object was 27.6 to 29.2 au from the Sun during the ZTF seasons. Predicted place on 2027-01-01: RA 127.8409, Dec +35.9423 deg, uncertain by 0.22 arcsec.

## Discussion
- **TESS:** neither signal is convincing alone, and one is below our own threshold.
- **Few single exposures:** four, at S/N 8 to 14, two of them on consecutive nights in 2015. The rest of the arc rests on stacks.
- **Left out:** one measured exposure (Bok, 2016-01-04) is not used because a catalogued Pan-STARRS source lies 1.3 arcsec from the object.
- **Stacks:** the ZTF and Pan-STARRS positions are sums of many images and carry MPC note K; the object is too faint for single ZTF exposures.
- **Errors** are formal errors. Brightness and size are rough: V assumes a colour.
- **Same search, known objects:** it also recovered three objects that others had already reported: Skydex P9c0002 (@AppleLamps), nscn-v3-0182 (S. Usatyuk) and 2026 WM7.
- **Status:** the ZTF positions are held by the Minor Planet Center; the single-exposure positions have not been sent yet.
- **Decisive test:** MPC processing of the single-exposure positions, or one new exposure at the predicted place (see the ephemeris file).
