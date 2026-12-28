---
id: ttno03-trans-neptunian-object-candidate-a54-au-archive-exposures
name: "TTNO03"
short_description: "Candidate body beyond Neptune, found in TESS image stacks and seen in 16 single archive exposures from 2016 to 2018"
claim: "Candidate new trans-Neptunian object: one orbit (a 53.995 +/- 0.003 au, e 0.311, i 27.13 deg, q 37.20 au) fits 16 single archive exposures on 15 nights from 2016-02-10 to 2018-04-16 (Bok 2.3 m, Mayall 4 m, CFHT 3.6 m) to within 0.18 arcsec, plus stack detections in TESS, eight ZTF seasons (2018 to 2026) and 3 Pan-STARRS1 seasons; arc 14.0 years. No match in MPCORB, the MPC unlinked file or Skydex on 2026-12-27; held by the Minor Planet Center for validation, not confirmed."
claim_type: new discovery
kind: trans-neptunian-object-candidate
uat:
  - Trans-Neptunian objects
  - Kuiper belt
  - Astrometry
  - Orbit determination
moving: true
discoverer: "Matthew Adkisson (@matthewadkisson)"
discovered_date: "2026-12-24"
viewer: solar-orbit
images:
  cutout: "findings/assets/ttno03-trans-neptunian-object-candidate-a54-au-archive-exposures/cutout.webp"
  cutout_label: "CFHT MegaCam r, 102 s, 2017-12-25, single exposure, S/N 91 (N up, E left)"
  crosshair: true
  fov_arcsec: 40
  survey: auto
coords:
  ra_deg: 120.54554
  dec_deg: 47.26811
  epoch_mjd: 58112.5095
identifiers:
  - "TTNO03 (our label and the trkSub in the MPC submission; no MPC designation)"
summary_rows:
  - label: "orbit"
    value: "a 54.0 au, e 0.311, i 27.1 deg"
    dim: "q 37.2 au, period about 397 years"
  - label: "single exposures"
    value: "16 on 15 nights"
    dim: "Bok 2.3 m, Mayall 4 m, CFHT 3.6 m; within 0.18 arcsec of the orbit"
  - label: "stacks"
    value: "TESS, 8 ZTF seasons, 3 Pan-STARRS seasons"
    dim: "ZTF S/N 10.3 to 24.8"
  - label: "time span"
    value: "14.0 years"
    dim: "2011-12-15 to 2025-12-13"
  - label: "brightness"
    value: "V about 22.4"
    dim: "H near 6.4: roughly 160 to 350 km"
  - label: "catalogue match"
    value: "none"
    dim: "MPCORB, MPC unlinked file, Skydex"
viewer_data:
  export_pill: "TTNO03, candidate, a 54 au"
  el:
    a: 53.99537
    e: 0.31114
    i: 27.13479
    node: 1.22994
    peri: 71.09431
    M0: 21.29125
    n: 0.00248577
    epoch: 2458855.677284
  obs_jd:
    - 2455911.01116
    - 2456269.02351
    - 2456971.14025
    - 2457428.78005
    - 2457450.67701
    - 2457458.66741
    - 2457473.62074
    - 2457735.89164
    - 2457785.80013
    - 2457789.74051
    - 2457811.69117
    - 2457814.72961
    - 2457823.79347
    - 2457864.62963
    - 2458110.87585
    - 2458110.87790
    - 2458113.00953
    - 2458136.70591
    - 2458224.71058
    - 2458522.70252
    - 2458845.67648
    - 2458855.67648
    - 2458865.67648
    - 2458875.72911
    - 2459226.87958
    - 2459532.92608
    - 2459904.94242
    - 2460296.95859
    - 2460706.84145
    - 2461022.91502
reproduce:
  command: "python3 findings/code/ttno03-trans-neptunian-object-candidate-a54-au-archive-exposures/recompute.py"
  files:
    - path: findings/code/ttno03-trans-neptunian-object-candidate-a54-au-archive-exposures/recompute.py
      label: "Recomputes the quoted counts, spans, scatter and orbit sizes from the tables (standard Python only)"
    - path: findings/code/ttno03-trans-neptunian-object-candidate-a54-au-archive-exposures/positions.csv
      label: "Every position: time, place on the sky, error, S/N, and its distance from the orbit"
    - path: findings/code/ttno03-trans-neptunian-object-candidate-a54-au-archive-exposures/orbit.json
      label: "The orbit: elements, state vector and covariance"
    - path: findings/code/ttno03-trans-neptunian-object-candidate-a54-au-archive-exposures/ephemeris_2027.csv
      label: "Predicted place on the first of each month of 2027, with its uncertainty"
    - path: findings/code/ttno03-trans-neptunian-object-candidate-a54-au-archive-exposures/mpc_check_2026-12-27.json
      label: "Same-day comparison with the MPC orbit file and unlinked-observation file"
    - path: findings/code/ttno03-trans-neptunian-object-candidate-a54-au-archive-exposures/astrometry_ztf_submitted.psv
      label: "ADES file sent to the MPC on 2026-12-25: one position per ZTF season"
    - path: findings/code/ttno03-trans-neptunian-object-candidate-a54-au-archive-exposures/astrometry_archive_not_submitted.psv
      label: "ADES draft of the single-exposure and Pan-STARRS positions (not sent to the MPC)"
  repo: null
  data_inputs: "TESS full-frame images (MAST), ZTF science-minus-reference images (IRSA), Pan-STARRS1 single-epoch warp images (MAST), Bok 90Prime and Mayall Mosaic-3 images (NOIRLab Astro Data Archive), CFHT MegaCam images (CADC), Gaia DR3, JPL DE440, MPC orbit and unlinked-observation files"
credit:
  observed_by: "TESS, ZTF, Pan-STARRS1, Bok/90Prime, Mayall/Mosaic-3, CFHT/MegaCam"
  measured_by: "Matthew Adkisson"
  found_by: "Matthew Adkisson"
data:
  survey: "TESS, ZTF, Pan-STARRS1, Legacy Surveys imaging, Gaia"
  release: "Public archive data; MPC files of 2026-12-27"
  usage_rules: "Public data"
known_check:
  date: "2026-12-27"
  sources: ["MPCORB (file of 2026-12-27): every orbit propagated to 2026-12-27, and orbits in the same plane", "MPC Isolated Tracklet File (file of 2026-12-27), by position along the track", "Skydex findings (repository of 2026-12-28 06:01 UTC): every dated position and every posted orbit", "On 2026-12-25: MPCORB, the MPC daily orbit update, the MPC list of distant objects, JPL Small-Body Database, IMCCE SkyBoT", "OrbitSift released positions (arXiv:2611.14330)"]
  result: "No match. No catalogued orbit puts an object farther than 15 au within 1 degree of the predicted place on 2026-12-27. One catalogued orbit shares the plane (2022 QB265, a 27.5 au, e 0.84); it is a different orbit and was 16 degrees away on that date. Of 393,901 unlinked MPC observations in that part of the sky, the nearest to the track is 4 arcmin away. Skydex: none of 115,026 dated positions lies within 2 arcmin of the track and no posted orbit matches. Not checked: MPChecker, unpublished survey data, OrbitSift objects whose positions are held back, and anything reported after 2026-12-27."
reported_to: "Minor Planet Center: eight ZTF stack positions, submission 2026-12-25T18:35:25.301_0000CS5C (2026-12-25), under Helpdesk ticket MPCHLP-7672; held for validation (stacked detections, observatory code I41), no decision yet. The single-exposure and Pan-STARRS positions have not been sent."
---

## Plain-language summary
We added up public TESS images along possible paths and found a faint object beyond Neptune. We then found it in stacked images from two other surveys and, more importantly, as an ordinary point of light in 16 single pictures from larger telescopes taken between 2016 and 2018. One path around the Sun fits everything over 14 years. It is not in the catalogues we checked.

## Introduction
With perihelion at 37 au and aphelion near 71 au, this is an ordinary member of the scattered or detached population; its interest is that it was found in TESS stacks and then confirmed in ordinary single exposures.

## Methods
TESS: a blind shift-and-stack search of sector 20 (camera 1, CCD 1) gave a signal at S/N 9.4. ZTF: for each July-to-June season, public difference images were stacked along the orbit; a season counts as detected if its peak has S/N of at least 7 and beats the same search in 48 control boxes. The orbit from TESS and ZTF alone then predicted where to look in public archive exposures (Bok 2.3 m, Mayall 4 m, CFHT 3.6 m) and in Pan-STARRS1 single-epoch images, which were stacked by season. Single-exposure positions were measured against Gaia DR3 stars. The orbit is an N-body least-squares fit (Sun and planets).

## Results
| Data | Dates | Positions | S/N | Largest distance from orbit (arcsec) |
|---|---|---|---|---|
| Bok 2.3 m / 90Prime, single exposures | 2016-02-10 to 2018-04-16 | 7 (g, r) | 7.0 to 18.9 | 0.18 |
| Mayall 4 m / Mosaic-3, single exposures | 2016-03-03 to 2017-03-11 | 6 (z) | 6.8 to 25.0 | 0.14 |
| CFHT 3.6 m / MegaCam, single exposures | 2017-12-23 to 2017-12-25 | 3 (r) | 64.1 to 91.0 | 0.06 |
| ZTF season stacks | 2018 to 2026 | 8 (one per season) | 10.3 to 24.8 | 0.29 |
| Pan-STARRS1 season stacks | 2011 to 2014 | 3 | 6.3 to 14.6 | 0.21 |
| TESS sector 20 stack | 2019-12-28 to 2020-01-17 | 3 | 9.4 | 8 (21 arcsec pixels) |

Every single exposure and Pan-STARRS stack lay within 0.58 arcsec of the place predicted from TESS and ZTF alone (chi-square 5.0 for 38 values), before any refit. Seven ZTF seasons were tested without refitting and all passed (best controls 2.8 to 4.2); 2019-20 was used to fit the orbit and is not an independent test. The full fit has chi-square 28.4 for 54 degrees of freedom. The object was 39.3 to 40.7 au from the Sun during the ZTF seasons. Predicted place on 2027-01-01: RA 137.9616, Dec +40.3136 deg, uncertain by 0.21 arcsec.

## Discussion
- **TESS:** one sector only (S/N 9.4); sector 47 also covers the position and has not been searched.
- **Single nights:** only one night (2017-12-23) has two exposures; the other 14 have one each.
- **Left out:** one measured exposure (CFHT, 2017-12-26) is not used because a catalogued Pan-STARRS source lies 0.8 arcsec from the object.
- **Stacks:** the ZTF and Pan-STARRS positions are sums of many images and carry MPC note K; the object is too faint for single ZTF exposures.
- **Errors** are formal errors. Brightness and size are rough: V assumes a colour.
- **Same search, known objects:** it also recovered three objects that others had already reported: Skydex P9c0002 (@AppleLamps), nscn-v3-0182 (S. Usatyuk) and 2026 WM7.
- **Status:** the ZTF positions are held by the Minor Planet Center; the single-exposure positions have not been sent yet.
- **Decisive test:** MPC processing of the single-exposure positions, or one new exposure at the predicted place (see the ephemeris file).
