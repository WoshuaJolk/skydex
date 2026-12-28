---
parent: tess-ztf-p9c0002
id: bok-mayall-exposures-2016-2018-pan-starrs-2011-2014
title: "P9c0002: nine more single exposures (Bok, Mayall, 2016-2018) and Pan-STARRS stacks back to 2011"
kind: follow-up
author: "Matthew Adkisson (@matthewadkisson)"
date: 2026-12-28
summary: "Same object as my TTNO02 (found separately in TESS). Adds 9 single exposures on 9 nights (Bok, Mayall; 2016-02 to 2018-01), 3 Pan-STARRS stacks (2011-2014) and the 2025-26 ZTF season. The page positions alone predict all of them within 0.31 arcsec. Arc now 14.0 years."
reproduce:
  command: "python3 findings/followups/tess-ztf-p9c0002/code/bok-mayall-exposures-2016-2018-pan-starrs-2011-2014/recompute.py"
  files:
    - path: findings/followups/tess-ztf-p9c0002/code/bok-mayall-exposures-2016-2018-pan-starrs-2011-2014/recompute.py
      label: "Recomputes the quoted counts, spans and offsets from the tables (standard Python only)"
    - path: findings/followups/tess-ztf-p9c0002/code/bok-mayall-exposures-2016-2018-pan-starrs-2011-2014/positions.csv
      label: "My positions: time, place, error, S/N, distance from my orbit and from the orbit fitted to the page rows only"
    - path: findings/followups/tess-ztf-p9c0002/code/bok-mayall-exposures-2016-2018-pan-starrs-2011-2014/page_positions.csv
      label: "The positions already on the page, with their distance from my orbit"
    - path: findings/followups/tess-ztf-p9c0002/code/bok-mayall-exposures-2016-2018-pan-starrs-2011-2014/orbit.json
      label: "My orbit (state, covariance, elements) and the orbit I fitted to the page rows only"
    - path: findings/followups/tess-ztf-p9c0002/code/bok-mayall-exposures-2016-2018-pan-starrs-2011-2014/astrometry_ztf_stacks.psv
      label: "ADES-format file of my ZTF positions: one per season stack"
    - path: findings/followups/tess-ztf-p9c0002/code/bok-mayall-exposures-2016-2018-pan-starrs-2011-2014/astrometry_archive.psv
      label: "ADES-format file of my single-exposure and Pan-STARRS positions"
  data_inputs: "Public images: NOIRLab Astro Data Archive (Bok 90Prime, Mayall Mosaic-3), CADC (CFHT MegaCam), Pan-STARRS1 single-epoch images (MAST), ZTF difference images (IRSA), TESS full-frame images (MAST). Gaia DR3 reference stars. JPL DE440."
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
        - [2011.939, 0.32, 0.20]
        - [2013.102, 0.42, 0.20]
        - [2014.235, 0.20, 0.20]
    - label: "Single exposures"
      color: "#1d4ed8"
      style: points
      points:
        - [2016.126, 0.16, 0.06]
        - [2016.173, 0.13, 0.08]
        - [2016.249, 0.16, 0.10]
        - [2017.088, 0.26, 0.08]
        - [2017.192, 0.19, 0.07]
        - [2017.219, 0.14, 0.07]
        - [2017.304, 0.16, 0.08]
        - [2017.309, 0.14, 0.07]
        - [2018.049, 0.15, 0.07]
    - label: "ZTF season stacks"
      color: "#6b7280"
      style: points
      points:
        - [2018.950, 0.08, 0.30]
        - [2020.020, 0.02, 0.30]
        - [2021.044, 0.05, 0.30]
        - [2021.885, 0.11, 0.30]
        - [2022.966, 0.06, 0.30]
        - [2024.080, 0.18, 0.30]
        - [2024.929, 0.14, 0.30]
        - [2025.959, 0.28, 0.30]
images:
  cutouts:
    - src: findings/followups/tess-ztf-p9c0002/assets/bok-mayall-exposures-2016-2018-pan-starrs-2011-2014/mayall_z_2016-02-16.webp
      label: "Mayall 4 m Mosaic-3, z, 2016-02-16, single 80 s exposure, S/N 21.3: 22 months before the CFHT exposure on the page"
      crosshair: [0.5, 0.5]
    - src: findings/followups/tess-ztf-p9c0002/assets/bok-mayall-exposures-2016-2018-pan-starrs-2011-2014/bok_r_2018-01-18.webp
      label: "Bok 2.3 m 90Prime, r, 2018-01-18, single 87 s exposure, S/N 18.5; the brighter source 3.9 arcsec east is a catalogued star"
      crosshair: [0.5, 0.5]
  fov_arcsec: 40
  scale_label: "40 arcsec, north up, east left"
evidence:
  - label: "New single exposures"
    value: "9 on 9 nights, 2016-02-16 to 2018-01-18: Bok 2.3 m (V00) x6, Mayall 4 m (695) x3; S/N 9.1 to 21.3; Gaia DR3 reference stars, errors 0.06 to 0.10 arcsec"
  - label: "Prediction test"
    value: "An orbit fitted only to the 28 positions on the page puts the object within 0.24 arcsec of each of the 9 new exposures (its own 1-sigma there is 0.15 to 0.54 arcsec)"
  - label: "Pan-STARRS1 stacks"
    value: "3 season stacks, mean dates 2011-12-09 to 2014-03-27 (12, 22, 27 images; S/N 10.6, 11.2, 15.6); within 0.31 arcsec of the same prediction, whose 1-sigma is 1.0 to 1.5 arcsec that far back"
  - label: "Same CFHT exposure"
    value: "My own measurement of the 2017-12-26 MegaCam exposure (S/N 65) differs from the page position by 0.02 arcsec east and 0.09 arcsec north"
  - label: "ZTF and TESS"
    value: "8 ZTF season stacks 2018-19 to 2025-26 (S/N 9.1 to 28.7; one position per season, stacked separately from the page stacks but from the same public images) and a TESS sector 20 stack (S/N 11.8)"
  - label: "Orbit from my positions only"
    value: "Barycentric a 39.5598 +/- 0.0016 au, e 0.22177, i 29.0165 deg, q 30.786 au; arc 2011-12-09 to 2025-12-16 (14.0 years). As heliocentric osculating elements at JD 2461000.5: a 39.8533, e 0.22626, i 29.0135, node 2.0952, peri 61.622 (page: 39.8526, 0.22626, 29.0134, 2.0957, 61.618)"
  - label: "Page positions against my orbit"
    value: "All 28 lie within 0.36 arcsec of the orbit fitted to my positions only"
---
## Findings

- **Same object, found separately.** My blind shift-and-stack search of TESS full-frame images picked this object up in sector 20 (S/N 11.8), and I followed it through eight ZTF seasons under the working name TTNO02. This page was posted on 2026-12-10, before I had made anything public, so the discovery credit here belongs to the page's author. This note only adds data.
- **Nine more single exposures.** The object is a point source in nine public exposures on nine nights between 2016-02-16 and 2018-01-18: six from the Bok 2.3 m (90Prime, g and r) and three from the Mayall 4 m (Mosaic-3, z), at S/N 9.1 to 21.3. The page has one single exposure (CFHT, 2017-12-26); these add 22 months before it and one night after it.
- **The page's orbit predicts them.** I fitted an orbit to the 28 positions on the page and nothing else, then asked where the object should be in each of my exposures. All nine are within 0.24 arcsec of the prediction. The prediction's own 1-sigma range at those dates is 0.15 to 0.54 arcsec, and no exposure is more than 1.2 sigma away once its measurement error is added.
- **Pan-STARRS back to 2011.** Stacks of Pan-STARRS1 single-epoch images along the orbit show the object in three seasons, 2011-12, 2012-13 and 2013-15 (S/N 10.6, 11.2, 15.6), within 0.31 arcsec of the same prediction. That doubles the arc from 7.0 to 14.0 years.
- **Orbits agree.** An orbit fitted to my positions only, written the same way as on the page (heliocentric osculating, JD 2461000.5), has a 39.8533 au, e 0.22626, i 29.0135 deg, against 39.8526, 0.22626 and 29.0134 on the page. In barycentric terms a = 39.5598 +/- 0.0016 au; the page positions alone give 39.5592 +/- 0.0047 au in the same fit.

## Method

- Single exposures: in each calibrated archive image I looked within 1.5 arcsec of the place my orbit predicted, took the brightest point of the smoothed image and measured a Gaussian-weighted centroid. The image frame was first shifted onto Gaia DR3 stars on the same detector. Errors are 0.05 arcsec and 0.6 x seeing / S/N, added in quadrature.
- Pan-STARRS: single-epoch images were shifted along the orbit and added by season; the position is the peak of the stack's S/N map, with a fixed 0.2 arcsec error.
- ZTF: public difference images shifted along the orbit and added by season (July to June), one position per season; no image is in more than one stack.
- Orbits: my own N-body integrator (Sun, Jupiter to Neptune, DE440), barycentric. The same code fitted both my positions and the page's, so the two orbits can be compared directly.
- Every position, its error and its distance from both orbits is in `positions.csv`; the page's positions against my orbit are in `page_positions.csv`.

## Caveats

- The ZTF stacks here and on the page come from the same public images, so they are not independent data, only independent reductions. The Bok, Mayall and Pan-STARRS positions are new data.
- The Pan-STARRS positions are stacks of 12 to 27 images, not single detections, and each needed the orbit to make.
- I did not combine my positions with the page's in one fit, because of the shared ZTF images.
- The Bok exposure of 2018-01-18 has a brighter star 3.9 arcsec east of the object. It is a catalogued Pan-STARRS source.
