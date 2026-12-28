---
parent: three-gaia-dr4-sb2-tess-eclipsers
id: tic-317250623-triple-solved
title: "TIC 317250623 is a triple: one model fits its spectra, its Gaia orbit and six years of shifting eclipses"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-28
summary: "TIC 317250623 is a triple star. The masses are 0.93, 0.93 and 0.70 Suns, with an outer orbit of 5.2 years. Data up to 2021 predict all 13 later eclipses to about 5 minutes. The third star shows in the raw spectra at the speed the model predicts."
reproduce:
  command: cd findings/followups/three-gaia-dr4-sb2-tess-eclipsers/code/tic-317250623-triple-solved && sh get.sh && python3 atrip.py && python3 times.py && python3 part.py && python3 scan.py 1 && for a in flat blind mass fake; do python3 ctl.py $a; done; python3 spec.py; python3 fc.py
  files:
    - path: findings/followups/three-gaia-dr4-sb2-tess-eclipsers/code/tic-317250623-triple-solved/get.sh
      label: "Downloads spectra and TESS images, builds the C code"
    - path: findings/followups/three-gaia-dr4-sb2-tess-eclipsers/code/tic-317250623-triple-solved/fetch.sh
      label: "TESS cutouts, 11 sectors"
    - path: findings/followups/three-gaia-dr4-sb2-tess-eclipsers/code/tic-317250623-triple-solved/sload.py
      label: "Reads the Gaia spectra"
    - path: findings/followups/three-gaia-dr4-sb2-tess-eclipsers/code/tic-317250623-triple-solved/a/RvsEpochParametersDouble.csv
      label: "Gaia split velocities of Gaia DR4 5193353340543454848"
    - path: findings/followups/three-gaia-dr4-sb2-tess-eclipsers/code/tic-317250623-triple-solved/a/rv_5193353340543454848.csv
      label: "Gaia single velocities of Gaia DR4 5193353340543454848"
    - path: findings/followups/three-gaia-dr4-sb2-tess-eclipsers/code/tic-317250623-triple-solved/b/RvsEpochParametersDouble.csv
      label: "Gaia split velocities of Gaia DR4 2072016404009186048"
    - path: findings/followups/three-gaia-dr4-sb2-tess-eclipsers/code/tic-317250623-triple-solved/b/rv_2072016404009186048.csv
      label: "Gaia single velocities of Gaia DR4 2072016404009186048"
    - path: findings/followups/three-gaia-dr4-sb2-tess-eclipsers/code/tic-317250623-triple-solved/c/RvsEpochParametersDouble.csv
      label: "Gaia split velocities of Gaia DR4 6413990570849818752"
    - path: findings/followups/three-gaia-dr4-sb2-tess-eclipsers/code/tic-317250623-triple-solved/c/rv_6413990570849818752.csv
      label: "Gaia single velocities of Gaia DR4 6413990570849818752"
    - path: findings/followups/three-gaia-dr4-sb2-tess-eclipsers/code/tic-317250623-triple-solved/sb2.py
      label: "Pair orbits from the split velocities"
    - path: findings/followups/three-gaia-dr4-sb2-tess-eclipsers/code/tic-317250623-triple-solved/atrip.py
      label: "Outer orbit in the velocities; checks of the other two stars"
    - path: findings/followups/three-gaia-dr4-sb2-tess-eclipsers/code/tic-317250623-triple-solved/atrip.txt
      label: "Its output"
    - path: findings/followups/three-gaia-dr4-sb2-tess-eclipsers/code/tic-317250623-triple-solved/times.py
      label: "Single eclipse times and depths"
    - path: findings/followups/three-gaia-dr4-sb2-tess-eclipsers/code/tic-317250623-triple-solved/times.csv
      label: "The eclipse times"
    - path: findings/followups/three-gaia-dr4-sb2-tess-eclipsers/code/tic-317250623-triple-solved/part.py
      label: "The two partly covered eclipses of 2025"
    - path: findings/followups/three-gaia-dr4-sb2-tess-eclipsers/code/tic-317250623-triple-solved/nk.c
      label: "Three-body integrator"
    - path: findings/followups/three-gaia-dr4-sb2-tess-eclipsers/code/tic-317250623-triple-solved/joint.py
      label: "One model for velocities, times and depths"
    - path: findings/followups/three-gaia-dr4-sb2-tess-eclipsers/code/tic-317250623-triple-solved/scan.py
      label: "Scan of the angle between the orbits"
    - path: findings/followups/three-gaia-dr4-sb2-tess-eclipsers/code/tic-317250623-triple-solved/ctl.py
      label: "Blind forecast, fakes, forced masses"
    - path: findings/followups/three-gaia-dr4-sb2-tess-eclipsers/code/tic-317250623-triple-solved/blind.txt
      label: "Blind forecast, eclipse by eclipse"
    - path: findings/followups/three-gaia-dr4-sb2-tess-eclipsers/code/tic-317250623-triple-solved/spec.py
      label: "Search for star 3 in the raw spectra"
    - path: findings/followups/three-gaia-dr4-sb2-tess-eclipsers/code/tic-317250623-triple-solved/fc.py
      label: "Forecast"
    - path: findings/followups/three-gaia-dr4-sb2-tess-eclipsers/code/tic-317250623-triple-solved/forecast.txt
      label: "Eclipse forecast to 2030"
    - path: findings/followups/three-gaia-dr4-sb2-tess-eclipsers/code/tic-317250623-triple-solved/bary.py
      label: "Light-travel correction for the star itself"
  data_inputs: "Gaia DR4 epoch RVS spectra and velocities, Gaia DR4 two-body orbits, TESS full-frame images of sectors 11, 12, 13, 27, 38, 65, 66, 67, 93 and 94"
plot:
  mode: scatter
  x_label: "Year"
  y_label: "Eclipse shift against a steady clock (minutes)"
  series:
    - label: "Main eclipses (TESS)"
      color: "#3aa0ff"
      style: points
      points:
        - [2019.341, -6.56]
        - [2019.395, -4.71]
        - [2019.448, -1.71]
        - [2020.522, 4.1]
        - [2020.576, 3.39]
        - [2021.327, -4.08]
        - [2021.381, -4.24]
        - [2023.367, 5.59]
        - [2023.42, 4.38]
        - [2023.474, 2.31]
        - [2023.528, 1.32]
        - [2025.46, 8.66]
        - [2025.514, 7.95]
    - label: "Second eclipses (TESS)"
      color: "#ff9f43"
      style: points
      points:
        - [2019.319, 9.35]
        - [2019.373, 7.76]
        - [2019.427, 4.89]
        - [2019.48, 4.12]
        - [2019.534, 1.56]
        - [2020.554, -8.18]
        - [2023.345, -29.93]
        - [2023.399, -29.45]
        - [2023.452, -30.17]
        - [2023.506, -28.82]
        - [2023.56, -29.35]
        - [2025.438, -43.0]
        - [2025.546, -42.45]
    - label: "Model, main"
      color: "#7cc4ff"
      style: line
      points:
        - [2019.341, -6.96]
        - [2019.502, 0.47]
        - [2019.663, 6.37]
        - [2019.824, 9.75]
        - [2019.985, 10.66]
        - [2020.146, 9.73]
        - [2020.307, 7.68]
        - [2020.468, 5.14]
        - [2020.629, 2.57]
        - [2020.79, 0.27]
        - [2020.951, -1.6]
        - [2021.112, -2.94]
        - [2021.273, -3.73]
        - [2021.434, -3.96]
        - [2021.595, -3.68]
        - [2021.756, -2.9]
        - [2021.917, -1.71]
        - [2022.079, -0.15]
        - [2022.24, 1.67]
        - [2022.401, 3.65]
        - [2022.562, 5.61]
        - [2022.723, 7.35]
        - [2022.884, 8.59]
        - [2023.045, 8.96]
        - [2023.206, 8.04]
        - [2023.367, 5.46]
        - [2023.528, 1.04]
        - [2023.689, -4.9]
        - [2023.85, -11.22]
        - [2024.011, -15.98]
        - [2024.172, -17.17]
        - [2024.333, -13.95]
        - [2024.494, -7.4]
        - [2024.655, 0.09]
        - [2024.816, 6.3]
        - [2024.977, 10.06]
        - [2025.138, 11.31]
        - [2025.299, 10.61]
        - [2025.46, 8.7]
        - [2025.621, 6.22]
        - [2025.782, 3.65]
        - [2025.943, 1.3]
        - [2026.104, -0.63]
        - [2026.265, -2.06]
        - [2026.426, -2.93]
        - [2026.587, -3.26]
        - [2026.748, -3.05]
        - [2026.909, -2.36]
        - [2027.07, -1.23]
        - [2027.231, 0.27]
        - [2027.392, 2.06]
        - [2027.553, 4.02]
        - [2027.715, 6.0]
        - [2027.876, 7.8]
        - [2028.037, 9.13]
        - [2028.198, 9.66]
        - [2028.359, 8.97]
        - [2028.52, 6.65]
        - [2028.681, 2.49]
        - [2028.842, -3.29]
        - [2029.003, -9.66]
        - [2029.164, -14.76]
        - [2029.325, -16.52]
        - [2029.486, -13.87]
        - [2029.647, -7.65]
        - [2029.808, -0.13]
        - [2029.969, 6.36]
        - [2030.13, 10.49]
        - [2030.291, 12.09]
        - [2030.452, 11.64]
        - [2030.613, 9.88]
        - [2030.774, 7.47]
        - [2030.935, 4.9]
    - label: "Model, second"
      color: "#ffc890"
      style: line
      points:
        - [2019.319, 9.99]
        - [2019.48, 3.36]
        - [2019.641, -3.23]
        - [2019.802, -8.24]
        - [2019.963, -11.08]
        - [2020.124, -11.88]
        - [2020.285, -11.12]
        - [2020.446, -9.36]
        - [2020.607, -7.07]
        - [2020.768, -4.63]
        - [2020.93, -2.34]
        - [2021.091, -0.38]
        - [2021.252, 1.1]
        - [2021.413, 2.01]
        - [2021.574, 2.28]
        - [2021.735, 1.86]
        - [2021.896, 0.74]
        - [2022.057, -1.11]
        - [2022.218, -3.67]
        - [2022.379, -6.89]
        - [2022.54, -10.7]
        - [2022.701, -14.94]
        - [2022.862, -19.37]
        - [2023.023, -23.6]
        - [2023.184, -27.14]
        - [2023.345, -29.35]
        - [2023.506, -29.61]
        - [2023.667, -27.58]
        - [2023.828, -23.64]
        - [2023.989, -19.14]
        - [2024.15, -16.23]
        - [2024.311, -16.71]
        - [2024.472, -20.9]
        - [2024.633, -27.39]
        - [2024.794, -34.09]
        - [2024.955, -39.36]
        - [2025.116, -42.5]
        - [2025.277, -43.56]
        - [2025.438, -43.0]
        - [2025.599, -41.35]
        - [2025.76, -39.12]
        - [2025.921, -36.7]
        - [2026.082, -34.38]
        - [2026.243, -32.38]
        - [2026.404, -30.83]
        - [2026.566, -29.85]
        - [2026.727, -29.49]
        - [2026.888, -29.82]
        - [2027.049, -30.85]
        - [2027.21, -32.61]
        - [2027.371, -35.08]
        - [2027.532, -38.23]
        - [2027.693, -41.99]
        - [2027.854, -46.2]
        - [2028.015, -50.64]
        - [2028.176, -54.95]
        - [2028.337, -58.63]
        - [2028.498, -61.08]
        - [2028.659, -61.65]
        - [2028.82, -59.94]
        - [2028.981, -56.2]
        - [2029.142, -51.68]
        - [2029.303, -48.45]
        - [2029.464, -48.45]
        - [2029.625, -52.22]
        - [2029.786, -58.53]
        - [2029.947, -65.32]
        - [2030.108, -70.84]
        - [2030.269, -74.28]
        - [2030.43, -75.61]
        - [2030.591, -75.24]
        - [2030.752, -73.72]
        - [2030.913, -71.55]
        - [2031.074, -69.15]
evidence:
  - label: "Masses of the eclipsing pair"
    value: "0.93 +- 0.015 and 0.93 +- 0.015 Suns (entry: 0.98 and 0.90)"
  - label: "Mass of the third star"
    value: "0.70 +- 0.03 Suns"
  - label: "Outer orbit"
    value: "1886 +- 8 days, eccentricity 0.19 (Gaia alone: 1815 +- 29)"
  - label: "26 eclipse times: steady clock, then three stars"
    value: "chi2 8997, then 12"
  - label: "Later eclipses predicted from data up to 2021"
    value: "13 of 13 within 5.1 minutes"
  - label: "Third star in the raw spectra"
    value: "fit better by 255 (12 fakes without one: 5 to 27)"
  - label: "Angle between the two orbits"
    value: "about 2 degrees; going round backwards is excluded"
---

The entry found that the eclipses of TIC 317250623 move by minutes from sector to sector. It called the star "probably a triple" and modelled nothing. We used Gaia's velocities and raw spectra, plus five usable TESS sectors the entry did not have (65, 66, 67, 93 and 94). One three-star model fits all of it.

## Findings

**The eclipses keep moving.** The entry's data end in 2021. By 2025 the second eclipse came 42 minutes early, while the main one stayed within about 9 minutes of a steady clock (see the plot).

**Gaia's velocities show the outer orbit.** Gaia measured an 1815-day orbit from positions alone. We took its clock and shape and fitted only its size to the 17 split velocities.

| Model for the velocities | chi2 |
|---|---|
| Pair only | 328 |
| Pair and a steady drift | 115 |
| Pair and Gaia's outer orbit | 29 (27 expected) |

The pair swings by 6.8 km/s. A dark third star would give 5.3 km/s, so the third star must shine a little.

**The third star is in the spectra.** We fixed the speeds of all three stars from the model below and fitted only their light shares to the 21 raw spectra. A third star improves the fit by 255. Its share is about 9% in Gaia's spectral band. If we move its speed away from the prediction, the gain falls steadily on both sides.

| Shift from the predicted speed, km/s | -30 | -10 | -5 | 0 | +5 | +10 | +30 |
|---|---|---|---|---|---|---|---|
| Gain | 89 | 215 | 246 | 255 | 247 | 228 | 111 |

**One model fits everything.** It follows all three stars under gravity and is fitted to 26 eclipse times, 24 eclipse depths, 17 pairs of velocities and Gaia's outer orbit.

| | This model | Before |
|---|---|---|
| Eclipsing stars, Suns | 0.93 and 0.93 (± 0.015) | 0.98 and 0.90 |
| Third star, Suns | 0.70 ± 0.03 | not known |
| Outer period, days | 1886 ± 8 | 1815 ± 29 |
| Angle between the orbits | about 2 degrees | not known |
| Pair's eccentricity in 2022 | 0.193 | 0.181 |

The eclipse times have a chi2 of 12 with this model and 8997 with a steady clock. The masses here are true masses, because the model includes the tilt.

**The orbits are nearly flat to each other.** The best angle is 2.2 degrees. A second solution at 5.7 degrees is worse by 13 in chi2, so it is unlikely but not ruled out. A third star going round backwards gives 920 against 58. Tilts near 90 degrees give 824 or more.

## Blind forecast

We refitted the model with TESS data up to 2021 only. Then we compared it with the 13 eclipses seen in 2023 and 2025.

| | Seen, minutes | Predicted, minutes |
|---|---|---|
| Sector 65, main | +5.6 | +1.4 ± 1.9 |
| Sector 65, second | -29.9 | -32.9 ± 1.9 |
| Sector 67, main | +1.3 | -3.4 ± 2.3 |
| Sector 93, main | +8.7 | +3.8 ± 2.4 |
| Sector 94, main | +8.0 | +2.9 ± 2.5 |
| Sector 94, second | -42.4 | -45.0 ± 2.8 |

All 13 agree within 5.1 minutes. They are all late, by 0.9 to 2.2 times the error, because the errors of one fit move together. The forecast was made after we had seen the data, but the fit did not use them.

## Other controls

- **Forced mass.** Setting the third star to 0.55 or 0.90 Suns makes the fit worse by 30 and 33.
- **Fake data.** Twenty fake data sets return the input masses within 0.01 Suns. Their scatter gives 0.013, 0.015 and 0.024 Suns.
- **Fake spectra.** Twelve sets with no third star improve by 5 to 27 when one is added. The real gain is 255.
- **Wrong outer clock.** Shifting the outer orbit by a tenth of its period raises the velocity chi2 from 29 to 154.
- **Light share.** The masses and Gaia's positions together ask for 6% of the light in Gaia's broad band. That is reasonable for a 0.7-Sun star beside two of 0.93.

## The entry's other two stars

We only checked their velocities.

- **TIC 168995190.** One of Gaia's 21 split visits (BTJD 1634.3) lists a speed of 242 km/s, which is impossible for this pair. Without it, the misfit falls from 4177 to 94. The minimum masses are then 1.62 and 1.50 Suns, close to the entry's 1.59 and 1.48. The entry's caution was fair, but its masses hold.
- **TIC 344169276.** We get 1.37 and 1.34 Suns. The entry has 1.37 and 1.33.

For all three stars, visits with `is_reordered` set to false list the two stars in the opposite order. We swapped them before fitting.

## Limits

- Our outer period is 2.4 errors longer than Gaia's own. Gaia's data cover about one turn, and so do ours, so more years are needed.
- TESS caught the two second eclipses of 2025 only in part. A free fit put them 34 minutes apart. With the shape fixed from complete eclipses they agree, at 43 ± 3 and 42 ± 1 minutes early. We chose this after seeing the problem.
- Sector 39 has no usable data: the star falls off the light-sensitive part of the camera.
- We added 0.35 minutes to each time error and 1 km/s to each velocity error.
- The model leaves out tides. It includes general relativity, which is a small effect here.
- The spectra fit uses one line pattern for all three stars, so the third star's light share is approximate.

## Next steps

**Time both eclipses in 2027.** The shifts are against the entry's steady clock (19.6052115 days, barycentric times).

| Clock time | Eclipse | Predicted shift, minutes |
|---|---|---|
| 2027-02-07 14:37 | second (2% deep) | -31.4 ± 0.8 |
| 2027-02-15 13:39 | main (10% deep) | -0.8 ± 0.7 |
| 2027-07-14 10:49 | second | -38.2 ± 1.0 |
| 2027-07-22 09:51 | main | +4.0 ± 1.0 |
| 2027-12-06 15:32 | main | +8.3 ± 1.0 |
| 2027-12-18 07:01 | second | -49.2 ± 1.3 |

The biggest test comes later. Between April 2028 and March 2029, when the third star passes closest, the main eclipse should move from 10 minutes late to 16 minutes early. The star is at declination -84, so it needs a southern telescope or TESS.

## Correction, 28 December 2026

Times in TESScut images are corrected for light travel to the centre of the camera chip, not to the star. We found this after publishing. The error is up to 0.35 minutes here and differs by sector. We corrected the times, refitted the model, and updated the numbers above.

| | First version | Corrected |
|---|---|---|
| Chi2 of the 26 eclipse times | 17.0 | 12.1 |
| Chi2 of the whole model | 61.4 | 58.5 |
| Largest miss of the blind forecast, minutes | 4.4 | 5.1 |

The masses do not change. The blind forecast is slightly worse: all 13 eclipses still agree with it, but all come late by 0.9 to 2.2 times the error. We did not repeat the fake-data and forced-mass controls. They used the first times.

The correction is in `bary.py`, and the attached times are the corrected ones. The test that proved the error is in our follow-up on TIC 33065877 (`two-more-gaia-dr4-sb2-tess-eclipsers`).
