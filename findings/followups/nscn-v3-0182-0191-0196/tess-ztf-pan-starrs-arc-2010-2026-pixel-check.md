---
parent: nscn-v3-0182-0191-0196
id: tess-ztf-pan-starrs-arc-2010-2026-pixel-check
title: "nsb0182: catalogue nights confirmed on the images, one new DECam night, arc extended to 2010-2026"
kind: follow-up
author: "Matthew Adkisson (@matthewadkisson)"
date: 2026-12-28
summary: "Same object as my TTNO06 (found separately in TESS). Both catalogue nights of the earlier follow-up are confirmed on the images. Adds a DECam night (2018-09-02), 4 Pan-STARRS stacks (2010-2014) and 9 ZTF season stacks to 2026-09. Arc now 15.9 years."
reproduce:
  command: "python3 findings/followups/nscn-v3-0182-0191-0196/code/tess-ztf-pan-starrs-arc-2010-2026-pixel-check/recompute.py"
  files:
    - path: findings/followups/nscn-v3-0182-0191-0196/code/tess-ztf-pan-starrs-arc-2010-2026-pixel-check/recompute.py
      label: "Recomputes the quoted counts, spans and offsets from the tables (standard Python only)"
    - path: findings/followups/nscn-v3-0182-0191-0196/code/tess-ztf-pan-starrs-arc-2010-2026-pixel-check/positions.csv
      label: "My positions: time, place, error, S/N, distance from my orbit and from the orbit fitted to the page rows only"
    - path: findings/followups/nscn-v3-0182-0191-0196/code/tess-ztf-pan-starrs-arc-2010-2026-pixel-check/page_positions.csv
      label: "The positions already on the page, with their distance from my orbit"
    - path: findings/followups/nscn-v3-0182-0191-0196/code/tess-ztf-pan-starrs-arc-2010-2026-pixel-check/orbit.json
      label: "My orbit (state, covariance, elements) and the orbit I fitted to the page rows only"
    - path: findings/followups/nscn-v3-0182-0191-0196/code/tess-ztf-pan-starrs-arc-2010-2026-pixel-check/astrometry_ztf_stacks.psv
      label: "ADES-format file of my ZTF positions: one per season stack"
    - path: findings/followups/nscn-v3-0182-0191-0196/code/tess-ztf-pan-starrs-arc-2010-2026-pixel-check/astrometry_archive.psv
      label: "ADES-format file of my single-exposure and Pan-STARRS positions"
  data_inputs: "Public images: NOIRLab Astro Data Archive (DECam), CADC (CFHT MegaCam), Pan-STARRS1 single-epoch images (MAST), ZTF difference images (IRSA), TESS full-frame images (MAST). Gaia DR3 reference stars. JPL DE440."
plot:
  mode: timeseries
  x_label: "Year"
  y_label: "Distance from the orbit fitted to the page positions only (arcsec)"
  y_ref: 0
  series:
    - label: "Pan-STARRS season stacks"
      color: "#b45309"
      style: points
      points:
        - [2010.788, 0.69, 0.20]
        - [2011.689, 0.39, 0.20]
        - [2012.836, 0.55, 0.21]
        - [2014.510, 0.26, 0.20]
    - label: "Single exposures"
      color: "#1d4ed8"
      style: points
      points:
        - [2018.564, 0.05, 0.19]
        - [2018.670, 0.12, 0.09]
    - label: "ZTF season stacks"
      color: "#6b7280"
      style: points
      points:
        - [2018.679, 0.07, 0.30]
        - [2019.659, 0.05, 0.30]
        - [2020.792, 0.16, 0.30]
        - [2021.680, 0.12, 0.30]
        - [2022.717, 0.14, 0.30]
        - [2023.798, 0.10, 0.30]
        - [2024.677, 0.03, 0.30]
        - [2025.797, 0.15, 0.30]
        - [2026.701, 0.23, 0.30]
images:
  cutouts:
    - src: findings/followups/nscn-v3-0182-0191-0196/assets/tess-ztf-pan-starrs-arc-2010-2026-pixel-check/decam_z_2018-09-02.webp
      label: "DECam z, 2018-09-02, single 80 s exposure, S/N 9.2: a night not on the page (the night before the 2018-09-03 exposure)"
      crosshair: [0.5, 0.5]
  fov_arcsec: 40
  scale_label: "40 arcsec, north up, east left"
evidence:
  - label: "Catalogue nights checked on the images"
    value: "Both nsb0182 nights of the nsc-decam-catalogue-precovery follow-up show the object in the DECam images: 2014-08-11 z (S/N 5.5) and 2018-07-25 g (S/N 11.2). My positions differ from the catalogue ones by 0.02 and 0.08 arcsec"
  - label: "New DECam exposures"
    value: "2018-09-02 z (S/N 9.2, a new night) and 2018-07-25 09:23 UTC z (S/N 5.7, a second exposure on a night already listed); 0.11 arcsec or less from the orbit fitted to the 11 page positions only"
  - label: "Pan-STARRS1 stacks"
    value: "4 season stacks, mean dates 2010-10-15 to 2014-07-05 (S/N 12.2, 8.8, 7.6, 11.2). They sit 0.26 to 0.69 arcsec west of the page-only orbit, where its 1-sigma is 0.10 to 0.35 arcsec: up to 1.8 sigma with the 0.2 arcsec stack error included, all four on the same side"
  - label: "ZTF season stacks"
    value: "9 seasons, 2018-19 to 2026-27 (S/N 14.6 to 22.6), within 0.19 arcsec of the page-only orbit; the last two are after the final night on the page (2024-12-09)"
  - label: "TESS"
    value: "Sector 43 (2021-09 to 2021-10), camera 1 CCD 2, shift-and-stack S/N 8.7: weak alone, it is what led me to the object"
  - label: "Orbit from my positions only"
    value: "Barycentric a 46.4050 +/- 0.0019 au, e 0.16520, i 26.3135 deg, q 38.739 au; arc 2010-10-15 to 2026-09-13 (15.9 years). The page gives 46.40, 0.165, 26.31 and 38.74. My orbit is not tighter than the page one: my position errors are larger"
  - label: "Page positions against my orbit"
    value: "All 11 page positions and both catalogue positions lie within 0.15 arcsec of the orbit fitted to my positions only"
  - label: "Where I differ"
    value: "On the two trailed CFHT exposures of 2018-01-16 my positions are 0.31 and 0.45 arcsec east of the page ones. The page ones are better (0.03 arcsec errors); I gave mine 0.26 arcsec. On the other 9 shared exposures we agree within 0.10 arcsec"
---
## Findings

- **Same object, found separately.** My blind shift-and-stack search of TESS full-frame images found a weak candidate in sector 43 (S/N 8.7), which I followed through nine ZTF seasons under the working name TTNO06. It is nsb0182 (nscn-v3-0182). This page was posted on 2026-12-14, before I had made anything public, so the discovery credit belongs to the page's author. This note only adds data. It says nothing about nscn-v3-0191 or nscn-v3-0196.
- **The two catalogue nights are real.** The earlier follow-up on this page added 2014-08-11 and 2018-07-25 from source catalogues and asked for them to be confirmed. I measured both on the DECam images: the object is there at S/N 5.5 (z, 2014) and 11.2 (g, 2018), 0.02 and 0.08 arcsec from the catalogue positions. The 2014 one is faint and would not stand alone.
- **One more DECam night.** The object is in a z exposure of 2018-09-02 (S/N 9.2), the night before one already on the page, and in a second exposure of 2018-07-25 (z, S/N 5.7). Both are within 0.11 arcsec of an orbit fitted to the 11 page positions only.
- **Pan-STARRS back to 2010.** Stacks of Pan-STARRS1 single-epoch images along the orbit show the object in four seasons, with mean dates from 2010-10-15 to 2014-07-05 (S/N 7.6 to 12.2). They sit 0.26 to 0.69 arcsec west of the page-only orbit, all four on the same side and up to 1.8 sigma once the stack error is included. I read that as agreement with a mild pull, not a conflict, but it is the least comfortable number here.
- **ZTF to September 2026.** Nine season stacks of ZTF difference images, 2018-19 to 2026-27 (S/N 14.6 to 22.6), follow the page-only orbit within 0.19 arcsec. Two of them are later than the last night on the page, so the arc now runs from 2010-10-15 to 2026-09-13, 15.9 years.
- **Orbits agree.** My positions alone give barycentric a = 46.4050 +/- 0.0019 au, e = 0.16520, i = 26.3135 deg, q = 38.739 au. The 11 page positions alone, in the same fit, give a = 46.4032 +/- 0.0010 au, e = 0.16526, i = 26.3135 deg.

## Method

- Single exposures: in each calibrated archive image I looked within 1.5 arcsec of the place my orbit predicted, took the brightest point of the smoothed image and measured a Gaussian-weighted centroid. The image frame was first shifted onto Gaia DR3 stars on the same detector. Errors are 0.05 arcsec and 0.6 x seeing / S/N, added in quadrature.
- Pan-STARRS and ZTF: public images shifted along the orbit and added by season, one position per season; no image is in more than one stack. Pan-STARRS positions carry a fixed 0.2 arcsec error.
- Orbits: my own N-body integrator (Sun, Jupiter to Neptune, DE440), barycentric. The same code fitted both my positions and the page's.
- Every position, its error and its distance from both orbits is in `positions.csv`; the page's and the earlier follow-up's positions against my orbit are in `page_positions.csv`.

## Caveats

- Eleven of my single-exposure positions are the same exposures as on the page, measured again. They are a check on the page, not new data.
- On the two CFHT exposures of 2018-01-16 the telescope was following an asteroid, so the object is trailed. My positions there are 0.31 and 0.45 arcsec east of the page's; trust the page's.
- 8 more exposures cover the predicted place but are left out of my fit and are not offered as detections: two of 2018-10-06 and one of 2017-11-11 with a catalogued source 1.1 to 1.3 arcsec away, one u-band exposure with no calibration, and four below S/N 5. They are listed in `positions.csv` with the reason.
- The Pan-STARRS and ZTF positions are stacks, each made with the orbit; none is a single detection. The 2012-13 Pan-STARRS stack has only four images.
- My orbit is not more precise than the page's.
