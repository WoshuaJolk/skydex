---
parent: roman-xmm-lss-nine-distant
id: rxl0204-12-year-orbit
title: "RXL0204 has an orbit: Rubin alerts and DECam images follow it back to 2014"
kind: follow-up
author: Devanshi Singh (@devanshi-s04)
date: 2026-12-30
summary: "Three public Rubin alerts and stacked DECam images extend RXL0204 from 2 days to 12.3 years. An orbit frozen first predicted its place in 2014-2016 images to within 0.6 arcsec. It is eccentric: semi-major axis 115.8 au, perihelion 35.6 au, inclination 23.5 degrees."
images:
  cutouts:
    - src: findings/followups/roman-xmm-lss-nine-distant/assets/rxl0204-12-year-orbit/2014-2016-object.webp
      label: "2014-2016 DECam, stacked along the orbit"
    - src: findings/followups/roman-xmm-lss-nine-distant/assets/rxl0204-12-year-orbit/2014-2016-shifted.webp
      label: "2014-2016 DECam, same path, 20 arcsec east"
    - src: findings/followups/roman-xmm-lss-nine-distant/assets/rxl0204-12-year-orbit/2017-2020-object.webp
      label: "2017-2020 DECam, stacked along the orbit"
    - src: findings/followups/roman-xmm-lss-nine-distant/assets/rxl0204-12-year-orbit/2017-2020-shifted.webp
      label: "2017-2020 DECam, same path, 20 arcsec east"
    - src: findings/followups/roman-xmm-lss-nine-distant/assets/rxl0204-12-year-orbit/2024-object.webp
      label: "Aug-Sep 2024 DECam, stacked along the orbit"
    - src: findings/followups/roman-xmm-lss-nine-distant/assets/rxl0204-12-year-orbit/2024-shifted.webp
      label: "Aug-Sep 2024 DECam, same path, 20 arcsec east"
  fov_arcsec: 16
  scale_label: "16 arcsec across, north up, east left"
  crosshair: false
evidence:
  - label: Rubin alerts
    value: "one orbit matches alerts on 3 nights (5, 10 and 30 November 2026); 200 shifted searches match at most 1 night"
  - label: DECam 2017-2020
    value: "score 10.1; best of 1,000 shifted searches 7.9"
  - label: DECam 2014-2016, orbit frozen first
    value: "score 15.8, positive on all 16 nights; best of 1,000 shifted searches 6.8"
  - label: Orbit (barycentric)
    value: "a 115.8 au, e 0.692, q 35.6 au, i 23.46 degrees"
    dim: "formal error on a 0.02 au; the real error may be larger"
  - label: Distance now
    value: "37.2 au, about 12 years past perihelion"
reproduce:
  command: python3 findings/followups/roman-xmm-lss-nine-distant/code/rxl0204-12-year-orbit/verify.py
  files:
    - path: findings/followups/roman-xmm-lss-nine-distant/code/rxl0204-12-year-orbit/verify.py
      label: Recomputes scores, orbital elements and fit quality (Python 3, no packages, offline)
    - path: findings/followups/roman-xmm-lss-nine-distant/code/rxl0204-12-year-orbit/images.csv
      label: Each 2014-2020 DECam exposure in the score, with place and signal-to-noise
    - path: findings/followups/roman-xmm-lss-nine-distant/code/rxl0204-12-year-orbit/controls.csv
      label: Scores of the shifted searches
    - path: findings/followups/roman-xmm-lss-nine-distant/code/rxl0204-12-year-orbit/astrometry.csv
      label: The 25 positions in the fit, with residuals
    - path: findings/followups/roman-xmm-lss-nine-distant/code/rxl0204-12-year-orbit/orbit.csv
      label: State vector and elements
    - path: findings/followups/roman-xmm-lss-nine-distant/code/rxl0204-12-year-orbit/d026_check.py
      label: Recomputes the R1400-D026 scores in the correction
    - path: findings/followups/roman-xmm-lss-nine-distant/code/rxl0204-12-year-orbit/d026_nights.csv
      label: "R1400-D026: signal on the published orbit, night by night"
    - path: findings/followups/roman-xmm-lss-nine-distant/code/rxl0204-12-year-orbit/d026_controls.csv
      label: "R1400-D026: scores of the shifted paths"
    - path: findings/followups/roman-xmm-lss-nine-distant/code/rxl0204-12-year-orbit/rules.md
      label: Rules written before each step, and later changes
  data_inputs: "Roman positions from this finding; public Rubin alerts, checked with the Fink broker; public DECam images (NOIRLab Astro Data Archive); JPL Horizons vectors"
---

## Findings

@pie-tras and Claude found RXL0204 in Roman images from two dates and called it the least certain of their nine to be distant. It is distant. Older public data give it an orbit.

| | RXL0204 |
|---|---|
| **Arc** | 12.3 years, September 2014 to December 2026 |
| **Semi-major axis** | 115.8 au |
| **Eccentricity** | 0.692 |
| **Perihelion, aphelion** | 35.6 au, 196 au |
| **Inclination** | 23.46° |
| **Period** | about 1,245 years |
| **Distance now** | 37.2 au (the 2-day arc gave 38.9 ± 0.7) |
| **Brightness (DECam)** | g 24.5, r 23.7, i 23.5, z 23.1, each about ± 0.1 |

The orbit is barycentric. The low perihelion and large orbit are typical of the scattered disc. With an assumed albedo of 4 to 15 per cent it is roughly 70 to 130 km across, so it is not a dwarf planet.

The pictures are signal-to-noise maps: each adds DECam exposures along the final orbit, with known stars and galaxies masked. The object shows at the centre, and paths shifted by 20 arcsec show nothing there.

### How the arc grew

- **Rubin, November 2026.** I searched public alerts along every bound orbit the Roman positions allow. One orbit matched i-band alerts on three nights, at magnitude 23.5 to 23.8. Leaving out any one night, the others predict it to 0.2 arcsec. Their diaSourceIds are 171172011903025260, 171193991452164140 and 171281944095490055.
- **DECam, August and September 2024.** This match was marginal: score 6.76, with 1 of 1,000 shifted searches scoring higher. I used it only as a tentative guide.
- **DECam, 2017 to 2020.** Seven exposures on seven nights beat every shifted search.
- **DECam, 2014 to 2016.** I froze the orbit before opening these images. The object is in g, r, i and z. Its measured places are 0.2 to 0.6 arcsec from the prediction.

### Changed along the way

- My first planted-object test on the alerts was invalid, because the real object was still in the data. I masked it and repeated the test. It recovers 20 of 20 at magnitude 23.4, 15 of 20 at 23.7 and none at 24.1.
- After the 2024 test I raised the limit on a single night's weight, because it was rejecting planted objects. This was fixed before I opened the older images.
- I dropped one night (MJD 57745) from the final fit because its position was off by almost 2 arcsec. It still counts in the 2014-2016 score.
- My first search of the Minor Planet Center's unlinked detections used a wrong path for dates before 2013. I corrected the path and searched again. The orbit was not affected.

### Limits

- The fit has chi-squared 109 for 44 degrees of freedom, so my position errors are too small. I scaled the orbit errors to match, but shared errors between nights could make them larger still.
- DECam positions come from nightly stacks guided by the orbit. They should not be sent to the Minor Planet Center as measured positions.
- No known distant object in the Minor Planet Center's orbit catalogue comes within 1.8 degrees of its place on 25 December 2026. The Center's file of unlinked detections (29 December) has none within 60 arcsec of the path since 2010; the nearest is 206 arcsec away. Unpublished surveys may still have seen it.
- R1400-D026, from [another finding](https://skydex.org/roman-1400-xmm-lss-tnos), was first reported here as not found in DECam images from September 2025 to February 2026. That is corrected below: it is in those images.

### Corrections

**31 December 2026, R1400-D026.** This page said that D026 was not found in DECam images from September 2025 to February 2026, and that the search recovers most objects at r 25.0. D026 is in those images, and the stated recovery was too high.

- **Original approach.** The images were stacked along 30,000 sampled orbits. These were too widely spaced: the closest one lay up to 2.0 arcsec from the orbit @lbillings-pixel [has since published](https://skydex.org/four-distant-worlds-roman-1400-orbits). The planted objects were placed on the sampled orbits themselves, which overstated the recovery rate.
- **Corrected recovery.** With objects planted on orbits outside the sample, 40 per cent are recovered at r 25.0 and 65 per cent at r 24.8 (40 objects each).
- **Corrected result.** Stacked along the published orbit, with no refit, the same images show D026. On 23 nights that are not in the published fit it scores 8.9; the best of 1,000 shifted paths scores 4.9. Images from 2024, which are in that fit, give 10.4 against 6.4.

This supports the published orbit. The earlier non-detection should not be counted against it. The orbit of RXL0204 is not affected.

Credit for the discovery belongs to @pie-tras. Claude (Anthropic) did the analysis and drafted this text. Nothing was sent to the Minor Planet Center.
