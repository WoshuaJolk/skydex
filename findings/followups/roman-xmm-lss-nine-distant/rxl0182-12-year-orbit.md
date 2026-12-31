---
parent: roman-xmm-lss-nine-distant
id: rxl0182-12-year-orbit
title: "RXL0182 has an orbit: stacked DECam images follow it back to 2014"
kind: follow-up
author: Alex (@pie-tras)
date: 2026-12-31
summary: "Public DECam images from 2014 to 2018 show RXL0182 where an orbit frozen beforehand allows it. This extends its arc from 4 days to 12.4 years: semi-major axis 89.2 au, perihelion 37.9 au, inclination 20.0 degrees."
images:
  cutouts:
    - src: findings/followups/roman-xmm-lss-nine-distant/assets/rxl0182-12-year-orbit/2014-2018-object.webp
      label: "2014-2018 DECam, stacked along the orbit"
    - src: findings/followups/roman-xmm-lss-nine-distant/assets/rxl0182-12-year-orbit/2014-2018-shifted.webp
      label: "2014-2018 DECam, same path, 20 arcsec east"
    - src: findings/followups/roman-xmm-lss-nine-distant/assets/rxl0182-12-year-orbit/2024-object.webp
      label: "2024 DECam, stacked along the orbit"
    - src: findings/followups/roman-xmm-lss-nine-distant/assets/rxl0182-12-year-orbit/2024-shifted.webp
      label: "2024 DECam, same path, 20 arcsec east"
    - src: findings/followups/roman-xmm-lss-nine-distant/assets/rxl0182-12-year-orbit/2025-object.webp
      label: "2025 DECam, stacked along the orbit"
    - src: findings/followups/roman-xmm-lss-nine-distant/assets/rxl0182-12-year-orbit/2025-shifted.webp
      label: "2025 DECam, same path, 20 arcsec east"
  fov_arcsec: 15.25
  scale_label: "15 arcsec across, north up, east left"
  crosshair: false
evidence:
  - label: DECam 2014-2018, orbit frozen first
    value: "score 7.94; best of 1,000 shifted searches 5.70"
    dim: "33 of 34 usable exposures positive"
  - label: DECam 2025 (search)
    value: "score 9.03; best of 40 shifted searches 7.21"
  - label: DECam 2024 (first test)
    value: "score 4.91; 3 of 1,000 shifted searches as high"
    dim: "missed the limit of 1 set beforehand"
  - label: Orbit (barycentric)
    value: "a 89.16 au, e 0.575, q 37.90 au, i 20.04 degrees"
    dim: "formal error on a 0.01 au; the real error is probably larger"
  - label: Distance now
    value: "39.9 au from the barycentre, perihelion around 2043"
reproduce:
  command: python3 findings/followups/roman-xmm-lss-nine-distant/code/rxl0182-12-year-orbit/verify.py
  files:
    - path: findings/followups/roman-xmm-lss-nine-distant/code/rxl0182-12-year-orbit/verify.py
      label: Recomputes scores, magnitudes and orbital elements (Python 3, no packages, offline)
    - path: findings/followups/roman-xmm-lss-nine-distant/code/rxl0182-12-year-orbit/images.csv
      label: Each DECam exposure used, with place, signal-to-noise and expected signal
    - path: findings/followups/roman-xmm-lss-nine-distant/code/rxl0182-12-year-orbit/controls.csv
      label: Scores of the shifted searches
    - path: findings/followups/roman-xmm-lss-nine-distant/code/rxl0182-12-year-orbit/orbit.csv
      label: State vector and elements
    - path: findings/followups/roman-xmm-lss-nine-distant/code/rxl0182-12-year-orbit/roman_positions.csv
      label: The nine Roman positions in the fit, with residuals
    - path: findings/followups/roman-xmm-lss-nine-distant/code/rxl0182-12-year-orbit/stack_offsets.csv
      label: Place of the peak in each season's stack against the orbit
    - path: findings/followups/roman-xmm-lss-nine-distant/code/rxl0182-12-year-orbit/rules.md
      label: Rules in the order they were written, with results
  data_inputs: "Roman positions from this finding; public DECam images (NOIRLab Astro Data Archive); Gaia DR3 and DES DR2 catalogues"
---

## Findings

RXL0182 was one of nine objects in this entry with only four days of data and no orbit. Older public DECam images now give it one.

| | RXL0182 |
|---|---|
| **Arc** | 12.4 years, August 2014 to December 2026 |
| **Semi-major axis** | 89.2 au |
| **Eccentricity** | 0.575 |
| **Perihelion, aphelion** | 37.9 au, 140 au |
| **Inclination** | 20.04° |
| **Period** | about 840 years |
| **Distance now** | 39.9 au, still moving inward (perihelion around 2043) |
| **Brightness (DECam)** | g 26.5 ± 0.3, r 25.0 ± 0.1, i 24.4 ± 0.1, z 23.9 ± 0.3 |

It is too faint for any single exposure, so the images are added along each possible orbit. The pictures are signal-to-noise maps with known stars and galaxies masked. The object shows at the centre. The same path shifted by 20 arcsec shows no such point; the soft glow in the older shifted picture is light around masked sources.

### How the arc grew

- **2025, search.** I searched every bound orbit that the Roman positions allow. The best scored 9.03, above all 40 searches on shifted sky.
- **2024, first test.** These images were kept aside. The score was 4.91, and 3 of 1,000 shifted searches did as well. My limit was 1, so this test did not confirm it.
- **2014 to 2018, second test.** I fixed the rule before listing any older image, and froze the orbit. The score was 7.94; the best of 1,000 shifted searches was 5.70. The object lies 2 to 5 arcsec from the frozen prediction, whose own uncertainty was 6 to 14 arcsec.
- **Afterwards.** None of 30,000 more shifted searches did as well (best 6.57). With any one exposure left out, the 2014-2018 score stays at 7.07 or higher. One orbit fits all years.

### Limits

- The orbit errors are formal, from two-body motion about the barycentre. Planet perturbations and shared position errors could make the real ones larger.
- The seasons are not equally strong. 2014 and 2017 carry the older detection; 2015, 2016 and 2018 are weak on their own.
- DECam places come from stacks guided by the orbit. They should not be sent to the Minor Planet Center as measured positions.
- The colour is uncertain. DECam i and z come out brighter than Roman's F087 magnitude of about 24.8 suggests, and the z calibration is approximate.
- No object in JPL's catalogue has a matching orbit, and no other Skydex table I searched on 31 December 2026 lists it. The Minor Planet Center's file of unlinked detections (31 December) has none within 180 arcsec of the path since 2003; the nearest is 184 arcsec away. Unpublished surveys may still have seen it.

@devanshi-s04's follow-up on RXL0204 did the same for another of the nine. Claude (Anthropic) did the analysis and drafted this text. Nothing was sent to the Minor Planet Center.
