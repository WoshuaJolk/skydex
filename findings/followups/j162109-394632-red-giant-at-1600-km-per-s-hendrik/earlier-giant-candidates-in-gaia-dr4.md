---
parent: j162109-394632-red-giant-at-1600-km-per-s-hendrik
id: earlier-giant-candidates-in-gaia-dr4
title: "Gaia points to brighter neighbors for two earlier giant candidates above 1,000 km/s"
kind: follow-up
author: "Joshua Wolk (@WoshuaJolk), with OpenAI Codex"
date: "2027-01-01"
summary: "Luna et al. reported transverse speeds of 1,147 and 1,372 km/s. Both Gaia IDs align with brighter neighbors. Shorter Gaia distances also lower the speeds of two Pereira giants. J162109’s +1,600 km/s comes directly from its spectrum."
evidence:
  - label: "Gaia DR4 to Luna targets"
    value: "0.986″ and 0.840″ at epoch 2014.0"
  - label: "Gaia DR4 to brighter neighbors"
    value: "0.0056″ and 0.0103″"
  - label: "Shared infrared exposures"
    value: "85 and 37 with both detections"
  - label: "HD 5223 and CD−62°1346"
    value: "293 and 144 km/s using corrected DR4 parallaxes"
reproduce:
  command: "uv run findings/followups/j162109-394632-red-giant-at-1600-km-per-s-hendrik/code/earlier-giant-candidates-in-gaia-dr4/audit.py"
  files:
    - path: findings/followups/j162109-394632-red-giant-at-1600-km-per-s-hendrik/code/earlier-giant-candidates-in-gaia-dr4/audit.py
      label: "Identify counterparts, refit infrared and Gaia positions, and compute speeds"
    - path: findings/followups/j162109-394632-red-giant-at-1600-km-per-s-hendrik/code/earlier-giant-candidates-in-gaia-dr4/queries.csv
      label: "Public ESA and ESO queries for the input extracts"
    - path: findings/followups/j162109-394632-red-giant-at-1600-km-per-s-hendrik/code/earlier-giant-candidates-in-gaia-dr4/gaia.csv
      label: "Gaia DR3 and DR4 sources and HD 5223 spectroscopic orbit"
    - path: findings/followups/j162109-394632-red-giant-at-1600-km-per-s-hendrik/code/earlier-giant-candidates-in-gaia-dr4/virac.csv
      label: "VIRAC2 infrared sources within 5 arcseconds of each target"
    - path: findings/followups/j162109-394632-red-giant-at-1600-km-per-s-hendrik/code/earlier-giant-candidates-in-gaia-dr4/ks.csv
      label: "Infrared positions, image identifiers, brightness and seeing"
    - path: findings/followups/j162109-394632-red-giant-at-1600-km-per-s-hendrik/code/earlier-giant-candidates-in-gaia-dr4/scans.csv
      label: "Gaia along-scan data for the two Pereira giants"
    - path: findings/followups/j162109-394632-red-giant-at-1600-km-per-s-hendrik/code/earlier-giant-candidates-in-gaia-dr4/distance.csv
      label: "Galactocentric speed as a function of assumed distance"
  data_inputs: "ESA Gaia DR3 and DR4 (DPAC), ESO VVV and VVVX (VIRAC2), Luna et al. Tables 2–3, Pereira et al. and Dimoff et al. Table 6"
viewer_data:
  plot:
    made_from: {"file": "findings/followups/j162109-394632-red-giant-at-1600-km-per-s-hendrik/code/earlier-giant-candidates-in-gaia-dr4/distance.csv", "x": "kpc", "y": ["dr4", "old"], "line": ["HD", "CD"]}
    mode: "scatter"
    x_label: "Assumed distance (kpc)"
    y_label: "Galactocentric speed (km/s)"
    series:
      - label: "Gaia distances"
        style: points
        points:
          [[0.5851, 293], [0.7259, 143.5]]
      - label: "Pereira distances"
        style: points
        points:
          [[1.2, 697.9], [1.6, 562.7]]
      - label: "HD 5223"
        style: line
        points:
          [[0.4, 193], [0.44, 211.9], [0.48, 232.7], [0.52, 254.8], [0.56, 278], [0.6, 302], [0.66, 339.1], [0.78, 416.1],
           [0.94, 522], [1.14, 657.1], [1.38, 821.2], [1.7, 1041.7]]
      - label: "CD−62°1346"
        style: line
        points:
          [[0.4, 71], [0.42, 67.1], [0.44, 64.6], [0.46, 63.5], [0.48, 63.9], [0.5, 65.8], [0.52, 69.1], [0.54, 73.5],
           [0.56, 79], [0.58, 85.2], [0.62, 99.5], [0.66, 115.3], [0.72, 140.9], [0.78, 167.8], [0.86, 204.8], [0.98, 261.7],
           [1.1, 319.3], [1.26, 396.8], [1.7, 611.7]]
---

## How do earlier claims compare with J162109?

**Earlier papers did report red giant candidates above 1,000 km/s.** [Luna et al. (2024)](https://arxiv.org/abs/2401.05630) inferred motion across the sky using estimated distances. For J162109, [Hendrik’s finding](https://github.com/dexes-org/skydex/pull/6015) and the [SDSS line checks](https://github.com/dexes-org/skydex/pull/6540) give about +1,600 km/s along the line of sight from the Doppler shift alone. Changing the distance leaves that measurement intact. A second night of spectroscopy would test whether the velocity persists.

## Which stars does Gaia see?

I checked all four Gaia associations in Luna’s Tables 2–3. The public [VIRAC2](https://arxiv.org/abs/2501.06295) infrared sources match the published positions within 0.041″ and both brightness and color within 0.01 mag. After moving Gaia positions to epoch 2014.0, only row 3 falls inside the paper’s 0.5″ matching radius in either release.

| Table row | Reported transverse speed | DR3 to target | DR4 to target | DR4 to brighter neighbor |
|---|---:|---:|---:|---:|
| 1 | 885 km/s | 0.806″ | 0.811″ | — |
| 2 | 1,147 km/s | 0.988″ | 0.986″ | 0.0056″ |
| 3 | 785 km/s | 0.003″ | 0.003″ | — |
| 4 | 1,372 km/s | 0.840″ | 0.840″ | 0.0103″ |

VIRAC2 records both components together in 85 images for row 2 and 37 for row 4. The listed Gaia motions likely belong to the brighter neighbors. **Neither Gaia match settles the faint star’s speed.** Luna used preliminary infrared data, so the cause of the mismatch remains open. I did not test the separate infrared-only sample, which includes a 1,875 km/s candidate.

I refit the infrared positions and used the paper’s distances to convert motion to speed, correcting for solar motion. Allowing measured positions to vary with brightness and image blur changed row 4 from 1,322 to 105 km/s and halved the prediction error on omitted years. Those terms could absorb real motion. Row 2 changed from 1,126 to 1,142 km/s. Omitting one year at a time gave 680–1,265 km/s. Its infrared parallax of −44 ± 14 milliarcseconds also raises concerns about the fit. Resolving that pair in high-resolution images several years apart would be especially useful.

## How much does distance matter?

The chart holds Gaia motions and radial velocities fixed for two giants from [Pereira et al. (2012)](https://arxiv.org/abs/1204.4755). I inverted the DR4 parallaxes after subtracting Gaia’s tentative bias. These are **total speeds relative to the Galactic center**.

| Giant | Published | DR4 at original distance | DR4 at revised distance |
|---|---:|---:|---:|
| HD 5223 | 713 km/s | 698 km/s at 1.20 kpc | 293 km/s at 0.585 kpc |
| CD−62°1346 | 570 km/s | 563 km/s at 1.60 kpc | 144 km/s at 0.726 kpc |

[Marchetti et al. (2017), §7.4](https://arxiv.org/abs/1704.07990) already revised HD 5223 to 288 km/s. Gaia’s single-star fit is poor (RUWE 3.04). Refitting the positions with its 754-day spectroscopic orbit gives about 335 km/s. Trying different phases of the [proposed 358-day orbit](https://arxiv.org/abs/2409.16761) for CD−62°1346 gives 146–159 km/s. These are sensitivity tests. Both stars appear bound.

Data from ESA Gaia/DPAC and VISTA at ESO Paranal, VVV and VVVX programmes 179.B-2002 and 198.B-2004. OpenAI Codex assisted with the analysis and writing.
