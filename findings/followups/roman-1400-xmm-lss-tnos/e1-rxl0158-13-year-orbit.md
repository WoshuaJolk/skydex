---
parent: roman-1400-xmm-lss-tnos
id: e1-rxl0158-13-year-orbit
title: "R1400-E1 (our RXL0158) has an orbit: stacked DECam images follow it back to 2013"
kind: follow-up
author: Alex (@pie-tras)
date: 2027-01-01
summary: "Public DECam images from 2013 to 2023 show R1400-E1 where an orbit frozen beforehand allows it. Its arc grows from 2 days to 13.3 years: semi-major axis 45.6 au, eccentricity 0.147, inclination 23.0 degrees. It is 52 au away, near its farthest point."
images:
  cutouts:
    - src: findings/followups/roman-1400-xmm-lss-tnos/assets/e1-rxl0158-13-year-orbit/2013-2023-object.webp
      label: "2013-2023 DECam, stacked along the orbit"
    - src: findings/followups/roman-1400-xmm-lss-tnos/assets/e1-rxl0158-13-year-orbit/2013-2023-shifted.webp
      label: "2013-2023 DECam, same path, 20 arcsec east"
    - src: findings/followups/roman-1400-xmm-lss-tnos/assets/e1-rxl0158-13-year-orbit/2024-object.webp
      label: "2024 DECam, stacked along the orbit"
    - src: findings/followups/roman-1400-xmm-lss-tnos/assets/e1-rxl0158-13-year-orbit/2024-shifted.webp
      label: "2024 DECam, same path, 20 arcsec east"
    - src: findings/followups/roman-1400-xmm-lss-tnos/assets/e1-rxl0158-13-year-orbit/2025-object.webp
      label: "2025 DECam, stacked along the orbit"
    - src: findings/followups/roman-1400-xmm-lss-tnos/assets/e1-rxl0158-13-year-orbit/2025-shifted.webp
      label: "2025 DECam, same path, 20 arcsec east"
  fov_arcsec: 19.6
  scale_label: "20 arcsec across, north up, east left"
  crosshair: false
evidence:
  - label: DECam 2013-2023, orbit frozen first
    value: "score 6.28; best of 1,000 shifted searches 5.63"
    dim: "34 of 40 usable exposures positive"
  - label: DECam 2024 and 2025 (search)
    value: "score 8.25; best of 100 shifted searches 6.79"
  - label: Orbit (barycentric)
    value: "a 45.61 au, e 0.147, q 38.90 au, i 23.03 degrees"
    dim: "formal error on a 0.004 au; the real error is probably larger"
  - label: Distance now
    value: "52.1 au from the barycentre, close to aphelion at 52.3 au"
  - label: Next test
    value: "a place for 5 to 7 January 2027, about 4 arcsec from the one given for the 2-day arc"
reproduce:
  command: python3 findings/followups/roman-1400-xmm-lss-tnos/code/e1-rxl0158-13-year-orbit/verify.py
  files:
    - path: findings/followups/roman-1400-xmm-lss-tnos/code/e1-rxl0158-13-year-orbit/verify.py
      label: Recomputes scores, magnitudes and orbital elements (Python 3, no packages, offline)
    - path: findings/followups/roman-1400-xmm-lss-tnos/code/e1-rxl0158-13-year-orbit/images.csv
      label: Each DECam exposure used, with place, signal-to-noise and expected signal
    - path: findings/followups/roman-1400-xmm-lss-tnos/code/e1-rxl0158-13-year-orbit/controls.csv
      label: Scores of the shifted searches
    - path: findings/followups/roman-1400-xmm-lss-tnos/code/e1-rxl0158-13-year-orbit/orbit.csv
      label: State vector and elements
    - path: findings/followups/roman-1400-xmm-lss-tnos/code/e1-rxl0158-13-year-orbit/roman_positions.csv
      label: The nine Roman positions in the fit, with residuals
    - path: findings/followups/roman-1400-xmm-lss-tnos/code/e1-rxl0158-13-year-orbit/january.csv
      label: Predicted places for January 2027, seen from Roman
    - path: findings/followups/roman-1400-xmm-lss-tnos/code/e1-rxl0158-13-year-orbit/rules.md
      label: Rules in the order they were written, with results
  data_inputs: "Roman program 1400 catalogues (MAST); public DECam images (NOIRLab Astro Data Archive); Gaia DR3 and DES DR2 catalogues; Roman's predicted place (JPL Horizons)"
---

## Findings

@lbillings-pixel listed R1400-E1 in [this entry's edge-of-field follow-up](https://skydex.org/roman-1400-xmm-lss-tnos#followup-edge-of-field), with a distance of 48 to 66 au from two nights. We had found the same object on our own as RXL0158, but held it back when we [posted nine others](https://skydex.org/roman-xmm-lss-nine-distant), because the Roman images alone could not settle it. Older public DECam images now give it an orbit.

| | R1400-E1 = RXL0158 |
|---|---|
| **Arc** | 13.3 years, September 2013 to December 2026 |
| **Semi-major axis** | 45.6 au |
| **Eccentricity** | 0.147 |
| **Perihelion, aphelion** | 38.9 au, 52.3 au |
| **Inclination** | 23.03° |
| **Period** | about 308 years |
| **Distance now** | 52.1 au from the barycentre, near aphelion |
| **Brightness (DECam)** | g 26.5 ± 0.3, r 25.2 ± 0.1, i 25.2 ± 0.2 |

The orbit is that of an ordinary Kuiper belt object on a tilted path. It is too faint for any single exposure, so the images are added along each possible orbit. The pictures are signal-to-noise maps with known stars and galaxies masked. The object shows at the centre; the same path shifted by 20 arcsec shows nothing.

### How the arc grew

- **2024 and 2025, search.** With only two days of Roman data, one season was not enough, so I searched both together. The best orbit scored 8.25, above all 100 searches on shifted sky (best 6.79). Of 20 artificial objects of the same brightness, 16 were found.
- **2013 to 2023, test.** I froze that orbit and its errors before copying or opening any older image. The score was 6.28; the best of 1,000 shifted searches was 5.63, and my limit was 1 as high. In 2013 the final orbit lies about 4 arcsec from the middle of the frozen prediction, whose own uncertainty was 26 arcsec.
- **Afterwards.** None of 24,616 more shifted searches did as well (best 6.27). 20 of 21 nights are positive. With any one exposure left out, the score stays at 5.75 or higher. One orbit fits all years and the Roman positions.

### A test in January

Roman should return to this field from 5 January. This orbit puts the object here, J2000 as seen from Roman:

| MJD (UTC) | RA | Dec |
|---|---|---|
| 61410.74 | 33.86572 | -5.54398 |
| 61411.52 | 33.86244 | -5.54080 |
| 61412.29 | 33.85939 | -5.53758 |

That is 4 to 6 arcsec from @lbillings-pixel's places, which rest on the two days alone. Both lie on the same line, and the difference is about 1.5 times the error of the short arc. If the object is in the images, one look decides between them. The places need JPL's forecast of Roman's position, which I fetched on 1 January.

### Limits

- The pass was partly luck. Of 40 artificial objects of the expected brightness, only 6 would have passed the 2013 to 2023 test. The shifted searches show how rarely chance reaches the score.
- No single older season is enough alone. The strongest single season in the final fit is 2014, at 3.5.
- The orbit errors are formal, from two-body motion about the barycentre. Planet perturbations and shared position errors could make the real ones larger.
- DECam places come from stacks guided by the orbit. They should not be sent to the Minor Planet Center as measured positions.
- I found no matching orbit at JPL, and no orbit for this object on Skydex on 1 January 2027. The nearest entry in the Minor Planet Center's file of unlinked detections (31 December) is 128 arcsec from the path and, at magnitude 22, far too bright.

The method follows James Guillochon's [stacks along allowed orbits](https://skydex.org/four-distant-worlds-roman-1400-orbits). Claude (Anthropic) did the analysis and drafted this text. Nothing was sent to the Minor Planet Center.
