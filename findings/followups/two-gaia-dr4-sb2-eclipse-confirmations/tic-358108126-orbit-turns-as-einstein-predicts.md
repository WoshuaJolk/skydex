---
parent: two-gaia-dr4-sb2-eclipse-confirmations
id: tic-358108126-orbit-turns-as-einstein-predicts
title: "TIC 358108126: its oval orbit turns at the rate general relativity predicts"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-28
summary: "The entry suspected that the oval orbit of TIC 358108126 is slowly turning. It is: 0.0067 +- 0.0014 degrees per year, from the gap between eclipses in 18 TESS sectors. Einstein predicts 0.0065. The 5-minute shifts of TIC 298165601 are not confirmed."
reproduce:
  command: cd findings/followups/two-gaia-dr4-sb2-eclipse-confirmations/code/tic-358108126-orbit-turns-as-einstein-predicts && bash get.sh && python3 rvs.py d e; python3 blend.py; python3 times.py d; python3 times.py e; python3 apsid.py; python3 ctl.py; python3 shape.py; python3 specfit.py d; python3 other.py; python3 plot.py
  files:
    - path: findings/followups/two-gaia-dr4-sb2-eclipse-confirmations/code/tic-358108126-orbit-turns-as-einstein-predicts/get.sh
      label: "Downloads the Gaia spectra and TESS images"
    - path: findings/followups/two-gaia-dr4-sb2-eclipse-confirmations/code/tic-358108126-orbit-turns-as-einstein-predicts/fetch.sh
      label: "TESS cutouts"
    - path: findings/followups/two-gaia-dr4-sb2-eclipse-confirmations/code/tic-358108126-orbit-turns-as-einstein-predicts/sload.py
      label: "Reads the Gaia spectra"
    - path: findings/followups/two-gaia-dr4-sb2-eclipse-confirmations/code/tic-358108126-orbit-turns-as-einstein-predicts/d/RvsEpochParametersDouble.csv
      label: "Gaia split velocities of Gaia DR4 4639313691912821120"
    - path: findings/followups/two-gaia-dr4-sb2-eclipse-confirmations/code/tic-358108126-orbit-turns-as-einstein-predicts/d/rv_4639313691912821120.csv
      label: "Gaia single velocities of Gaia DR4 4639313691912821120"
    - path: findings/followups/two-gaia-dr4-sb2-eclipse-confirmations/code/tic-358108126-orbit-turns-as-einstein-predicts/e/RvsEpochParametersDouble.csv
      label: "Gaia split velocities of Gaia DR4 1607142166203524224"
    - path: findings/followups/two-gaia-dr4-sb2-eclipse-confirmations/code/tic-358108126-orbit-turns-as-einstein-predicts/e/rv_1607142166203524224.csv
      label: "Gaia single velocities of Gaia DR4 1607142166203524224"
    - path: findings/followups/two-gaia-dr4-sb2-eclipse-confirmations/code/tic-358108126-orbit-turns-as-einstein-predicts/sb2.py
      label: "Pair orbits from the split velocities"
    - path: findings/followups/two-gaia-dr4-sb2-eclipse-confirmations/code/tic-358108126-orbit-turns-as-einstein-predicts/rvs.py
      label: "Velocity checks of both stars"
    - path: findings/followups/two-gaia-dr4-sb2-eclipse-confirmations/code/tic-358108126-orbit-turns-as-einstein-predicts/blend.py
      label: "Copies the published orbit with blended visits"
    - path: findings/followups/two-gaia-dr4-sb2-eclipse-confirmations/code/tic-358108126-orbit-turns-as-einstein-predicts/times.py
      label: "Single eclipse times from TESS pixels"
    - path: findings/followups/two-gaia-dr4-sb2-eclipse-confirmations/code/tic-358108126-orbit-turns-as-einstein-predicts/times_d.csv
      label: "Eclipse times of TIC 358108126"
    - path: findings/followups/two-gaia-dr4-sb2-eclipse-confirmations/code/tic-358108126-orbit-turns-as-einstein-predicts/times_e.csv
      label: "Eclipse times of TIC 298165601"
    - path: findings/followups/two-gaia-dr4-sb2-eclipse-confirmations/code/tic-358108126-orbit-turns-as-einstein-predicts/apsid.py
      label: "Turning of the orbit, compared with relativity and tides"
    - path: findings/followups/two-gaia-dr4-sb2-eclipse-confirmations/code/tic-358108126-orbit-turns-as-einstein-predicts/apsid.txt
      label: "Its output"
    - path: findings/followups/two-gaia-dr4-sb2-eclipse-confirmations/code/tic-358108126-orbit-turns-as-einstein-predicts/ctl.py
      label: "Shuffles, resampling, sectors left out"
    - path: findings/followups/two-gaia-dr4-sb2-eclipse-confirmations/code/tic-358108126-orbit-turns-as-einstein-predicts/ctl.txt
      label: "Its output"
    - path: findings/followups/two-gaia-dr4-sb2-eclipse-confirmations/code/tic-358108126-orbit-turns-as-einstein-predicts/shape.py
      label: "Radii and tilt from the eclipse shapes"
    - path: findings/followups/two-gaia-dr4-sb2-eclipse-confirmations/code/tic-358108126-orbit-turns-as-einstein-predicts/specfit.py
      label: "Masses from the raw spectra"
    - path: findings/followups/two-gaia-dr4-sb2-eclipse-confirmations/code/tic-358108126-orbit-turns-as-einstein-predicts/other.py
      label: "Eclipse shifts of TIC 298165601"
    - path: findings/followups/two-gaia-dr4-sb2-eclipse-confirmations/code/tic-358108126-orbit-turns-as-einstein-predicts/plot.py
      label: "Plot data"
    - path: findings/followups/two-gaia-dr4-sb2-eclipse-confirmations/code/tic-358108126-orbit-turns-as-einstein-predicts/bary.py
      label: "Light-travel correction for the star itself"
  data_inputs: "Gaia DR4 epoch RVS spectra and velocities, Gaia DR3 parallax, TESS full-frame images: 18 sectors of TIC 358108126 with both eclipses, 7 sectors of TIC 298165601"
plot:
  mode: scatter
  x_label: "Year"
  y_label: "Change of the gap between the eclipses (minutes)"
  series:
    - label: "TESS sectors, small aperture"
      color: "#3aa0ff"
      style: points
      points:
        - [2018.6, 0.64]
        - [2018.683, 1.07]
        - [2019.502, 0.7]
        - [2020.541, 0.22]
        - [2020.63, 1.13]
        - [2020.693, 0.65]
        - [2021.436, -0.17]
        - [2023.154, -0.68]
        - [2023.461, 0.33]
        - [2023.522, -0.48]
        - [2023.606, -0.08]
        - [2023.691, -0.17]
        - [2025.149, -0.92]
        - [2025.453, -0.31]
        - [2025.521, -0.65]
        - [2025.588, -0.68]
        - [2025.673, -2.26]
        - [2025.937, -1.44]
    - label: "TESS sectors, large aperture"
      color: "#7bd88f"
      style: points
      points:
        - [2018.6, 0.48]
        - [2018.683, 0.78]
        - [2019.502, 0.31]
        - [2020.541, 0.5]
        - [2020.63, 0.78]
        - [2020.693, 0.17]
        - [2021.436, -0.21]
        - [2023.154, -0.55]
        - [2023.461, 0.31]
        - [2023.522, 0.01]
        - [2023.605, 0.47]
        - [2023.691, 0.03]
        - [2025.149, -1.12]
        - [2025.453, -0.41]
        - [2025.521, -0.86]
        - [2025.588, -0.74]
        - [2025.673, -0.21]
        - [2025.937, -1.12]
    - label: "General relativity, not fitted"
      color: "#ff9f43"
      style: line
      points:
        - [2018.5, 0.888]
        - [2018.9, 0.795]
        - [2019.3, 0.702]
        - [2019.7, 0.61]
        - [2020.1, 0.517]
        - [2020.5, 0.424]
        - [2020.9, 0.331]
        - [2021.3, 0.238]
        - [2021.7, 0.146]
        - [2022.1, 0.053]
        - [2022.5, -0.04]
        - [2022.9, -0.133]
        - [2023.3, -0.226]
        - [2023.7, -0.318]
        - [2024.1, -0.411]
        - [2024.5, -0.504]
        - [2024.9, -0.597]
        - [2025.3, -0.69]
        - [2025.7, -0.782]
        - [2026.1, -0.875]
evidence:
  - label: "Measured turn of the orbit"
    value: "0.0067 +- 0.0014 degrees per year (mean of two apertures)"
  - label: "Predicted by general relativity"
    value: "0.0065 degrees per year"
  - label: "Predicted extra from tides and spin"
    value: "0.001 to 0.002 degrees per year"
  - label: "Gap between eclipses"
    value: "shrinks by 0.21 +- 0.05 and 0.27 +- 0.04 min per year (two apertures)"
  - label: "Shuffled dates that match it"
    value: "1 and 0 of 20,000"
  - label: "Masses of TIC 358108126"
    value: "1.17 and 1.18 Suns (velocities); 1.20 and 1.22 (raw spectra)"
  - label: "TIC 298165601"
    value: "no sector-wide shift above 1.4 minutes"
---

An oval orbit does not stay still. General relativity makes it turn slowly, as Mercury's orbit does. Tides between the stars add to this. The entry saw hints of such a turn in TIC 358108126 but did not model it. We timed every usable eclipse again from TESS pixels and compared the result with theory.

## Findings

**The orbit turns.** The two eclipses of TIC 358108126 are not evenly spaced, because the orbit is oval. If the orbit turns, the gap between them changes. We measured the gap inside each of 18 TESS sectors from 2018 to 2025. TESS clock errors cancel, because both eclipses use the same clock.

| | Turn, degrees per year |
|---|---|
| Measured, small aperture | 0.0076 ± 0.0014 |
| Measured, large aperture | 0.0058 ± 0.0014 |
| **Mean** | **0.0067 ± 0.0014** |
| General relativity | 0.0065 |
| Tides and spin, added on top | 0.001 to 0.002 |

The measured turn is 1.0 ± 0.2 times the relativity value. A total of relativity and tides, 0.0075 to 0.0085, fits as well. Without any turn, the gaps do not fit: chi2 is 32 and 68 for 17 free values in the two apertures, against 13 and 22 with a turn.

The rate is about 54 times that of Mercury's orbit. It still takes some 55,000 years for a full turn.

**The stars are nearly equal and well apart.** This is why relativity dominates here.

| | Value |
|---|---|
| Eccentricity | 0.424 ± 0.002 |
| Tilt of the orbit | 86.1 degrees |
| Sum of the radii | 2.43 Suns |
| Masses, velocities and TESS | 1.17 and 1.18 Suns |
| Masses, all 30 raw spectra | 1.20 and 1.22 Suns (± 0.03) |
| Entry, minimum masses | 1.21 and 1.20 Suns |

The entry's masses hold within their error of 0.06.

**Why Gaia's own orbit fits badly.** Gaia lists 23 visits with split lines and 7 with blended lines. The blended ones have a single velocity. Using it for both stars gives back the published orbit.

| | K, km/s | Eccentricity | Goodness of fit |
|---|---|---|---|
| Published by Gaia | 68.6 and 69.0 | 0.440 | 19.7 |
| 23 split + 7 blended visits | 68.6 and 68.5 | 0.441 | 22.9 |
| 23 split visits only | 67.2 and 67.2 | 0.421 | 9.7 |

We found the same in TIC 181958251. As there, this is an inference from a close match.

**TIC 298165601 does not need a third star.** The entry found first-eclipse shifts of up to 5 minutes between sectors. We timed 21 first and 19 second eclipses. No sector average is off by more than 1.4 minutes, in either aperture. Single eclipses scatter by about 1 to 2 minutes, more than their errors (chi2 121 for 37). Starspots could do this, but we did not test that. Gaia's velocities show no drift, and the masses of 0.86 and 0.78 Suns are confirmed.

## Controls

- **Shuffled dates.** We gave the 18 gaps to random sectors 20,000 times. A slope as steep appeared once in the large aperture and never in the small one.
- **Sectors left out.** Dropping any one sector keeps the gap change between -0.19 and -0.29 minutes per year.
- **Split pairs.** Even and odd orbits give -0.21 and -0.18 (large aperture), -0.29 and -0.20 (small one).
- **One steady clock.** With corrected times, all main eclipses fit one steady clock within about 0.2 minutes (large aperture). Using that clock gives 1.19 ± 0.19 and 1.00 ± 0.20 times relativity.
- **Fake spectra.** Eighteen sets with known masses return them within 0.01 Suns, with a scatter of 0.03.
- **Radii.** The sum of the radii is 2.42 to 2.44 Suns for every ratio we tried.

## Limits

- This is a detection at about 4 to 5 times the error. It is not a precise test of relativity.
- The two apertures use the same images, so their mean is not more exact than either one.
- The result leans on the 2025 data. Without them the large aperture gives only 0.4 ± 0.4 times the relativity value, and the small one 1.0 ± 0.3.
- The share of tides depends on the inner structure of the stars. We assumed a typical value (0.008) and spin in step with the closest approach.
- A distant third star could also turn the orbit. We see no drift in Gaia's velocities, but Gaia's position fit is slightly poor (RUWE 1.4), so one is not excluded.
- The eclipse-shape fit is not perfect (chi2 281 for 157), and the ratio of the radii is poorly known. The error on the tilt was not worked out.

## Next steps

- Time both eclipses again in 2029. The gap should then be about 0.7 minutes shorter than in late 2025. The first eclipse is 16% deep and easy. The second is only 2% deep and sets the error.
- Oval, wide pairs of Sun-like stars among the Gaia double-lined eclipsers are good places to repeat this.

## Correction, 28 December 2026

Times in TESScut images are corrected for light travel to the centre of the camera chip, not to the star. We found this after publishing. The error is 0.1 to 0.8 minutes here and differs by sector. We corrected all times and numbers above.

| | First version | Corrected |
|---|---|---|
| Turn, degrees per year | 0.0066 ± 0.0015 | 0.0067 ± 0.0014 |
| Chi2 with one steady clock, small aperture (71 expected) | 630 | 105 |
| Chi2 with one steady clock, large aperture (70 expected) | 619 | 80 |

The first version said that eclipses come about 1 minute early in sectors 29 and 39, perhaps from a TESS clock error. **That was wrong.** It was this correction. The conclusion does not change, because both eclipses in a sector share nearly the same error.

The correction is in `bary.py`, and the attached times are the corrected ones. The test that proved the error is in our follow-up on TIC 33065877 (`two-more-gaia-dr4-sb2-tess-eclipsers`).
