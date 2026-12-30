---
parent: tic-396004353-circumbinary-etv-candidate
id: gaia-2014-eclipses-49-seconds-late
title: "Gaia data from 2014 to 2016 rule out the 6.6-year planet as the only cause"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-29
summary: "The TESS eclipse times are right, but Gaia saw the eclipses about 49 seconds late in 2014 to 2016. The planet of the entry predicts 4 to 11 seconds. A planet needs another orbit, or the period of the binary itself changes."
reproduce:
  command: cd findings/followups/tic-396004353-circumbinary-etv-candidate/code/gaia-2014-eclipses-49-seconds-late && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/tic-396004353-circumbinary-etv-candidate/code/gaia-2014-eclipses-49-seconds-late/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/tic-396004353-circumbinary-etv-candidate/code/gaia-2014-eclipses-49-seconds-late/run.sh
      label: "Runs every test"
    - path: findings/followups/tic-396004353-circumbinary-etv-candidate/code/gaia-2014-eclipses-49-seconds-late/tap.py
      label: "Helper: Gaia archive"
    - path: findings/followups/tic-396004353-circumbinary-etv-candidate/code/gaia-2014-eclipses-49-seconds-late/orbitk.py
      label: "Helper: Kepler equation"
    - path: findings/followups/tic-396004353-circumbinary-etv-candidate/code/gaia-2014-eclipses-49-seconds-late/etv.py
      label: "Eclipse times from TESS"
    - path: findings/followups/tic-396004353-circumbinary-etv-candidate/code/gaia-2014-eclipses-49-seconds-late/etv_out.txt
      label: "Its output"
    - path: findings/followups/tic-396004353-circumbinary-etv-candidate/code/gaia-2014-eclipses-49-seconds-late/gaia.py
      label: "Eclipse times from Gaia"
    - path: findings/followups/tic-396004353-circumbinary-etv-candidate/code/gaia-2014-eclipses-49-seconds-late/gaia.txt
      label: "Its output"
    - path: findings/followups/tic-396004353-circumbinary-etv-candidate/code/gaia-2014-eclipses-49-seconds-late/gph.csv
      label: "Gaia DR4 brightness of the star"
    - path: findings/followups/tic-396004353-circumbinary-etv-candidate/code/gaia-2014-eclipses-49-seconds-late/ctlget.py
      label: "Fetches the clock stars"
    - path: findings/followups/tic-396004353-circumbinary-etv-candidate/code/gaia-2014-eclipses-49-seconds-late/clock.py
      label: "Gaia against TESS for the clock stars"
    - path: findings/followups/tic-396004353-circumbinary-etv-candidate/code/gaia-2014-eclipses-49-seconds-late/clock.txt
      label: "Its output"
    - path: findings/followups/tic-396004353-circumbinary-etv-candidate/code/gaia-2014-eclipses-49-seconds-late/model.py
      label: "Planet and other models for TESS and Gaia"
    - path: findings/followups/tic-396004353-circumbinary-etv-candidate/code/gaia-2014-eclipses-49-seconds-late/model.txt
      label: "Its output"
    - path: findings/followups/tic-396004353-circumbinary-etv-candidate/code/gaia-2014-eclipses-49-seconds-late/robust.py
      label: "Single points, free clock, BP, ASAS-3"
    - path: findings/followups/tic-396004353-circumbinary-etv-candidate/code/gaia-2014-eclipses-49-seconds-late/robust.txt
      label: "Its output"
    - path: findings/followups/tic-396004353-circumbinary-etv-candidate/code/gaia-2014-eclipses-49-seconds-late/asas.py
      label: "ASAS-SN 2016 to 2026"
    - path: findings/followups/tic-396004353-circumbinary-etv-candidate/code/gaia-2014-eclipses-49-seconds-late/asas.txt
      label: "Its output"
    - path: findings/followups/tic-396004353-circumbinary-etv-candidate/code/gaia-2014-eclipses-49-seconds-late/old3.py
      label: "ASAS-3, 2000 to 2009"
    - path: findings/followups/tic-396004353-circumbinary-etv-candidate/code/gaia-2014-eclipses-49-seconds-late/old3.txt
      label: "Its output"
    - path: findings/followups/tic-396004353-circumbinary-etv-candidate/code/gaia-2014-eclipses-49-seconds-late/predict.py
      label: "Times to come"
    - path: findings/followups/tic-396004353-circumbinary-etv-candidate/code/gaia-2014-eclipses-49-seconds-late/predict.txt
      label: "Its output"
    - path: findings/followups/tic-396004353-circumbinary-etv-candidate/code/gaia-2014-eclipses-49-seconds-late/pts_gaia.csv
      label: "Points of the plot, Gaia"
    - path: findings/followups/tic-396004353-circumbinary-etv-candidate/code/gaia-2014-eclipses-49-seconds-late/pts_tess.csv
      label: "Points of the plot, TESS"
    - path: findings/followups/tic-396004353-circumbinary-etv-candidate/code/gaia-2014-eclipses-49-seconds-late/pts_entry.csv
      label: "Curve of the plot, planet of the entry"
    - path: findings/followups/tic-396004353-circumbinary-etv-candidate/code/gaia-2014-eclipses-49-seconds-late/pts_parab.csv
      label: "Curve of the plot, planet and steady change"
  data_inputs: "TESS SPOC 2-minute light curves (sectors 11 to 101); Gaia DR4 epoch photometry; ASAS-SN Sky Patrol V3; ASAS-3"
plot:
  mode: scatter
  x_label: "Year"
  y_label: "Eclipses late by (seconds)"
  series:
    - label: "Gaia DR4"
      color: "#C2410C"
      style: points
      points:
        - [2015.6, 49.3]
        - [2016.9, 31.7]
        - [2018.0, 21.1]
        - [2019.4, 11.6]
    - label: "TESS"
      color: "#2855A7"
      style: points
      points:
        - [2019.355, -0.96]
        - [2019.432, -2.2]
        - [2021.366, 0.81]
        - [2021.444, 0.59]
        - [2023.38, 8.07]
        - [2023.456, 8.4]
        - [2025.461, -2.87]
        - [2026.054, -4.83]
        - [2026.129, -7.32]
        - [2026.202, -5.61]
    - label: "Planet of the entry"
      color: "#6B7280"
      style: line
      points:
        - [2014.529, 2.03]
        - [2014.598, 2.35]
        - [2014.666, 2.69]
        - [2014.735, 3.04]
        - [2014.803, 3.4]
        - [2014.872, 3.78]
        - [2014.94, 4.17]
        - [2015.008, 4.57]
        - [2015.077, 4.97]
        - [2015.145, 5.38]
        - [2015.214, 5.79]
        - [2015.282, 6.2]
        - [2015.351, 6.61]
        - [2015.419, 7.02]
        - [2015.488, 7.42]
        - [2015.556, 7.81]
        - [2015.624, 8.19]
        - [2015.693, 8.57]
        - [2015.761, 8.93]
        - [2015.83, 9.28]
        - [2015.898, 9.61]
        - [2015.967, 9.92]
        - [2016.035, 10.21]
        - [2016.104, 10.48]
        - [2016.172, 10.73]
        - [2016.24, 10.96]
        - [2016.309, 11.16]
        - [2016.377, 11.34]
        - [2016.446, 11.48]
        - [2016.514, 11.61]
        - [2016.583, 11.7]
        - [2016.651, 11.76]
        - [2016.72, 11.8]
        - [2016.788, 11.81]
        - [2016.856, 11.78]
        - [2016.925, 11.73]
        - [2016.993, 11.65]
        - [2017.062, 11.53]
        - [2017.13, 11.39]
        - [2017.199, 11.22]
        - [2017.267, 11.02]
        - [2017.336, 10.8]
        - [2017.404, 10.55]
        - [2017.473, 10.27]
        - [2017.541, 9.97]
        - [2017.609, 9.64]
        - [2017.678, 9.29]
        - [2017.746, 8.92]
        - [2017.815, 8.54]
        - [2017.883, 8.13]
        - [2017.952, 7.71]
        - [2018.02, 7.27]
        - [2018.089, 6.83]
        - [2018.157, 6.37]
        - [2018.225, 5.9]
        - [2018.294, 5.42]
        - [2018.362, 4.94]
        - [2018.431, 4.46]
        - [2018.499, 3.98]
        - [2018.568, 3.49]
        - [2018.636, 3.01]
        - [2018.705, 2.54]
        - [2018.773, 2.07]
        - [2018.841, 1.61]
        - [2018.91, 1.16]
        - [2018.978, 0.72]
        - [2019.047, 0.29]
        - [2019.115, -0.11]
        - [2019.184, -0.5]
        - [2019.252, -0.88]
        - [2019.321, -1.23]
        - [2019.389, -1.56]
        - [2019.457, -1.86]
        - [2019.526, -2.14]
        - [2019.594, -2.4]
        - [2019.663, -2.63]
        - [2019.731, -2.83]
        - [2019.8, -3.01]
        - [2019.868, -3.15]
        - [2019.937, -3.27]
        - [2020.005, -3.36]
        - [2020.073, -3.41]
        - [2020.142, -3.44]
        - [2020.21, -3.44]
        - [2020.279, -3.41]
        - [2020.347, -3.35]
        - [2020.416, -3.26]
        - [2020.484, -3.14]
        - [2020.553, -3.0]
        - [2020.621, -2.82]
        - [2020.689, -2.63]
        - [2020.758, -2.4]
        - [2020.826, -2.16]
        - [2020.895, -1.89]
        - [2020.963, -1.6]
        - [2021.032, -1.29]
        - [2021.1, -0.96]
        - [2021.169, -0.62]
        - [2021.237, -0.26]
        - [2021.306, 0.11]
        - [2021.374, 0.5]
        - [2021.442, 0.89]
        - [2021.511, 1.29]
        - [2021.579, 1.69]
        - [2021.648, 2.1]
        - [2021.716, 2.51]
        - [2021.785, 2.92]
        - [2021.853, 3.33]
        - [2021.922, 3.74]
        - [2021.99, 4.13]
        - [2022.058, 4.52]
        - [2022.127, 4.9]
        - [2022.195, 5.27]
        - [2022.264, 5.63]
        - [2022.332, 5.96]
        - [2022.401, 6.29]
        - [2022.469, 6.59]
        - [2022.538, 6.87]
        - [2022.606, 7.13]
        - [2022.674, 7.37]
        - [2022.743, 7.59]
        - [2022.811, 7.78]
        - [2022.88, 7.94]
        - [2022.948, 8.08]
        - [2023.017, 8.19]
        - [2023.085, 8.27]
        - [2023.154, 8.32]
        - [2023.222, 8.34]
        - [2023.29, 8.33]
        - [2023.359, 8.29]
        - [2023.427, 8.23]
        - [2023.496, 8.13]
        - [2023.564, 8.0]
        - [2023.633, 7.85]
        - [2023.701, 7.66]
        - [2023.77, 7.45]
        - [2023.838, 7.21]
        - [2023.906, 6.95]
        - [2023.975, 6.66]
        - [2024.043, 6.35]
        - [2024.112, 6.01]
        - [2024.18, 5.65]
        - [2024.249, 5.27]
        - [2024.317, 4.88]
        - [2024.386, 4.47]
        - [2024.454, 4.04]
        - [2024.522, 3.59]
        - [2024.591, 3.14]
        - [2024.659, 2.68]
        - [2024.728, 2.21]
        - [2024.796, 1.73]
        - [2024.865, 1.25]
        - [2024.933, 0.76]
        - [2025.002, 0.28]
        - [2025.07, -0.2]
        - [2025.138, -0.68]
        - [2025.207, -1.16]
        - [2025.275, -1.62]
        - [2025.344, -2.08]
        - [2025.412, -2.52]
        - [2025.481, -2.95]
        - [2025.549, -3.37]
        - [2025.618, -3.77]
        - [2025.686, -4.15]
        - [2025.755, -4.51]
        - [2025.823, -4.85]
        - [2025.891, -5.17]
        - [2025.96, -5.47]
        - [2026.028, -5.74]
        - [2026.097, -5.98]
        - [2026.165, -6.2]
        - [2026.234, -6.39]
        - [2026.302, -6.55]
        - [2026.371, -6.68]
        - [2026.439, -6.78]
        - [2026.507, -6.86]
        - [2026.576, -6.9]
        - [2026.644, -6.91]
        - [2026.713, -6.9]
        - [2026.781, -6.85]
        - [2026.85, -6.78]
        - [2026.918, -6.68]
        - [2026.987, -6.55]
    - label: "Planet and steady change of the period"
      color: "#0F766E"
      style: line
      points:
        - [2014.529, 52.24]
        - [2014.598, 52.04]
        - [2014.666, 51.84]
        - [2014.735, 51.63]
        - [2014.803, 51.4]
        - [2014.872, 51.16]
        - [2014.94, 50.9]
        - [2015.008, 50.63]
        - [2015.077, 50.34]
        - [2015.145, 50.03]
        - [2015.214, 49.69]
        - [2015.282, 49.34]
        - [2015.351, 48.96]
        - [2015.419, 48.55]
        - [2015.488, 48.12]
        - [2015.556, 47.66]
        - [2015.624, 47.17]
        - [2015.693, 46.66]
        - [2015.761, 46.11]
        - [2015.83, 45.54]
        - [2015.898, 44.93]
        - [2015.967, 44.3]
        - [2016.035, 43.63]
        - [2016.104, 42.94]
        - [2016.172, 42.21]
        - [2016.24, 41.46]
        - [2016.309, 40.68]
        - [2016.377, 39.87]
        - [2016.446, 39.03]
        - [2016.514, 38.16]
        - [2016.583, 37.27]
        - [2016.651, 36.36]
        - [2016.72, 35.41]
        - [2016.788, 34.45]
        - [2016.856, 33.47]
        - [2016.925, 32.46]
        - [2016.993, 31.44]
        - [2017.062, 30.4]
        - [2017.13, 29.35]
        - [2017.199, 28.28]
        - [2017.267, 27.2]
        - [2017.336, 26.11]
        - [2017.404, 25.01]
        - [2017.473, 23.91]
        - [2017.541, 22.8]
        - [2017.609, 21.7]
        - [2017.678, 20.59]
        - [2017.746, 19.48]
        - [2017.815, 18.38]
        - [2017.883, 17.29]
        - [2017.952, 16.2]
        - [2018.02, 15.13]
        - [2018.089, 14.07]
        - [2018.157, 13.02]
        - [2018.225, 11.99]
        - [2018.294, 10.98]
        - [2018.362, 9.99]
        - [2018.431, 9.02]
        - [2018.499, 8.08]
        - [2018.568, 7.16]
        - [2018.636, 6.27]
        - [2018.705, 5.42]
        - [2018.773, 4.59]
        - [2018.841, 3.79]
        - [2018.91, 3.03]
        - [2018.978, 2.31]
        - [2019.047, 1.62]
        - [2019.115, 0.96]
        - [2019.184, 0.35]
        - [2019.252, -0.23]
        - [2019.321, -0.76]
        - [2019.389, -1.26]
        - [2019.457, -1.71]
        - [2019.526, -2.12]
        - [2019.594, -2.49]
        - [2019.663, -2.82]
        - [2019.731, -3.11]
        - [2019.8, -3.36]
        - [2019.868, -3.56]
        - [2019.937, -3.73]
        - [2020.005, -3.85]
        - [2020.073, -3.94]
        - [2020.142, -3.98]
        - [2020.21, -3.99]
        - [2020.279, -3.96]
        - [2020.347, -3.9]
        - [2020.416, -3.8]
        - [2020.484, -3.66]
        - [2020.553, -3.5]
        - [2020.621, -3.3]
        - [2020.689, -3.08]
        - [2020.758, -2.82]
        - [2020.826, -2.55]
        - [2020.895, -2.24]
        - [2020.963, -1.92]
        - [2021.032, -1.57]
        - [2021.1, -1.21]
        - [2021.169, -0.83]
        - [2021.237, -0.44]
        - [2021.306, -0.03]
        - [2021.374, 0.38]
        - [2021.442, 0.81]
        - [2021.511, 1.24]
        - [2021.579, 1.67]
        - [2021.648, 2.11]
        - [2021.716, 2.54]
        - [2021.785, 2.98]
        - [2021.853, 3.4]
        - [2021.922, 3.83]
        - [2021.99, 4.24]
        - [2022.058, 4.64]
        - [2022.127, 5.03]
        - [2022.195, 5.41]
        - [2022.264, 5.77]
        - [2022.332, 6.12]
        - [2022.401, 6.44]
        - [2022.469, 6.75]
        - [2022.538, 7.03]
        - [2022.606, 7.29]
        - [2022.674, 7.53]
        - [2022.743, 7.74]
        - [2022.811, 7.92]
        - [2022.88, 8.08]
        - [2022.948, 8.21]
        - [2023.017, 8.31]
        - [2023.085, 8.38]
        - [2023.154, 8.42]
        - [2023.222, 8.44]
        - [2023.29, 8.42]
        - [2023.359, 8.37]
        - [2023.427, 8.29]
        - [2023.496, 8.19]
        - [2023.564, 8.05]
        - [2023.633, 7.88]
        - [2023.701, 7.69]
        - [2023.77, 7.47]
        - [2023.838, 7.22]
        - [2023.906, 6.94]
        - [2023.975, 6.65]
        - [2024.043, 6.32]
        - [2024.112, 5.98]
        - [2024.18, 5.61]
        - [2024.249, 5.22]
        - [2024.317, 4.82]
        - [2024.386, 4.39]
        - [2024.454, 3.96]
        - [2024.522, 3.51]
        - [2024.591, 3.04]
        - [2024.659, 2.57]
        - [2024.728, 2.09]
        - [2024.796, 1.61]
        - [2024.865, 1.12]
        - [2024.933, 0.63]
        - [2025.002, 0.14]
        - [2025.07, -0.35]
        - [2025.138, -0.83]
        - [2025.207, -1.31]
        - [2025.275, -1.78]
        - [2025.344, -2.23]
        - [2025.412, -2.68]
        - [2025.481, -3.1]
        - [2025.549, -3.52]
        - [2025.618, -3.91]
        - [2025.686, -4.28]
        - [2025.755, -4.63]
        - [2025.823, -4.95]
        - [2025.891, -5.25]
        - [2025.96, -5.52]
        - [2026.028, -5.76]
        - [2026.097, -5.97]
        - [2026.165, -6.15]
        - [2026.234, -6.29]
        - [2026.302, -6.4]
        - [2026.371, -6.47]
        - [2026.439, -6.5]
        - [2026.507, -6.5]
        - [2026.576, -6.45]
        - [2026.644, -6.37]
        - [2026.713, -6.25]
        - [2026.781, -6.08]
        - [2026.85, -5.87]
        - [2026.918, -5.63]
        - [2026.987, -5.34]
evidence:
  - label: "Eclipses late in 2014 to 2016 (Gaia)"
    value: "49 ± 5 s; planet of the entry predicts 4 to 11 s"
  - label: "Planet of the entry against 88 Gaia points"
    value: "chi2 245; the best other models 77 to 86"
  - label: "TESS eclipse times 2019 to 2026"
    value: "confirmed, −7 to +8 s"
  - label: "Clock check with AA Dor and EC 10246-2707"
    value: "Gaia and TESS agree to about 1 s"
  - label: "Size and period of a planet"
    value: "not known: 10 to 34 s and 7 to 12 years, depending on the model"
---

## Findings

**The eclipse times are measured correctly, but the planet of the entry does not fit older data.** The entry explains the shifts of 14 seconds in TESS with a planet of 2.9 Jupiter masses on a 6.6-year orbit. Gaia DR4 also measured this star, from November 2014 to 2020, mostly before TESS. In 2014 and 2015 the eclipses came about 49 seconds late. The planet of the entry predicts 4 to 11 seconds late.

| Time | Source | Eclipses late by (s) | Planet of the entry (s) |
|---|---|---|---|
| Nov 2014 to Apr 2016 | Gaia, 4 points in eclipse | 49 ± 5 | 4 to 11 |
| May 2016 to May 2017 | Gaia, 2 points | 32 ± 7 | 11 to 12 |
| May 2017 to Jul 2018 | Gaia, 5 points | 21 ± 6 | 6 to 12 |
| Aug 2018 to Jan 2020 | Gaia, 5 points | 12 ± 7 | −3 to 5 |
| 2019 to 2026 | TESS, 10 sectors | −7 to +8 | −7 to +8 |

All times use the period and zero point of the entry (0.131531246 days). The Gaia times share one extra uncertainty of a few seconds, because the eclipse has a slightly different depth in the Gaia band.

**What does fit?** We fitted TESS (10 sector times) and all 88 Gaia points together.

| Model | chi2 TESS (10 times) | chi2 Gaia (88 points) |
|---|---|---|
| Planet of the entry, fitted to TESS alone (6.7 s, 6.5 years) | 6 | 245 |
| Any planet on a circular orbit, 3 to 12 years (best 17 s, 11.1 years) | 28 | 86 |
| Any planet on an elliptical orbit, 3 to 12 years (best 34 s, 12 years, eccentricity 0.90) | 11 | 77 |
| Circular planet (10 s, 7.3 years) and a steady change of the period | 6 | 82 |
| Steady change of the period alone | 309 | 298 |

- The entry's planet alone is ruled out. A planet can survive only with a different orbit, or together with a change of the period of the binary itself.
- The size, period and mass of a planet are therefore not known. The answer changes from 10 to 34 seconds and from 7 to 12 years with the model.
- Changes that do not repeat are common in this kind of binary. The entry itself says that such planet claims often fail when more data come in. That is the simplest reading here, but we cannot prove it.

## How we did it

**TESS.** We made an average eclipse from all ten 2-minute sectors and shifted it to each sector. We get the same curve as the entry: from −2 s in 2019 to +8 s in 2023 and −7 s in 2026, with errors of 0.5 to 0.7 s. The secondary eclipses follow (errors of about 2 s). Raw (SAP) and corrected light give the same.

**Gaia.** Gaia gives 88 brightness values with their times. 16 fall inside the primary eclipse, where the light changes by up to 0.08% per second. We used the TESS shape, let its depth and width adapt to the Gaia band, and shifted it. We changed the Gaia time scale (TCB) to that of TESS (TDB). That is a correction of 18 to 21 seconds, and without it the lateness would be larger.

## Controls

**Is the Gaia clock right?** We ran the same code on five other short-period eclipsing binaries. Two of them are known as steady clocks.

| Star | Gaia against TESS, 2014 to 2020 (s) | Gaia 2014 to 2016 alone (s) |
|---|---|---|
| AA Dor (steady) | −1.1 | 1.6 ± 5.9 |
| EC 10246-2707 (steady) | +1.4 | −6 ± 21 |
| HS 0705+6700 (changes known) | −4.4 | 12 ± 8 |
| NY Vir (changes known) | +36 | 63 ± 17 |
| NSVS 14256825 (changes known) | +97 | 108 ± 10 |
| **TIC 396004353** | **+31** | **44 ± 5** |

(For this table each star has its own straight-line period from TESS. That is why the last row differs a little from 49 s.)

**Does it hang on one point?** No. Without any one of the six early points in eclipse, the entry's planet still has a chi2 of 189 to 232, against 79 to 82 for the best models. Without all four points before April 2016 the two are closer (99 against 81). So the strong evidence comes from 2014 to 2016.

**A free clock error for Gaia** would have to be 28 seconds. Even then the entry's planet fits worse (118 against 82). The Gaia blue band (BP) alone says the same (277 against 129).

**ASAS-SN, 2016 to 2026.** This ground survey follows the TESS curve but has errors of 5 to 18 seconds. In 2016 it gives 12 ± 18 s. That fits both Gaia and the entry's planet, so it does not decide.

**ASAS-3, 2000 to 2009.** The shift around 2005 is −30 s (−120 to +60). Planted shifts of 0 and 200 s come back with a scatter of about 70 s. A steady change of the period with the planet predicts +181 s, which fits worse (chi2 +5.4). The 11- and 12-year orbits predict about +80 s (chi2 +1.4). So the period probably did not change at a constant rate for 20 years.

## Limits

- The early Gaia evidence is 4 points inside the eclipse in 2014 to 2016, and 12 more later.
- The TESS shape is used for the Gaia band. Only depth and width can change.
- Our models are examples. We did not test two planets or random changes of the period.
- An eccentricity of 0.90 is at the edge of what we allowed, and we do not claim such an orbit.

## Next steps

One good eclipse time per year from the ground (error about 2 s) can separate the models:

| Start of | Entry's planet (s) | Planet and steady change (s) | Ellipse, 12 years (s) |
|---|---|---|---|
| 2027 | −6 | −5 | −14 |
| 2028 | −2 | +4 | −24 |
| 2029 | +3 | +18 | −35 |
| 2030 | +5 | +32 | −48 |

Old light curves from the Evryscope telescope (from 2016) and from the 2018 follow-up would test the Gaia result directly.
