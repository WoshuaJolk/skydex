---
parent: gaia-dr4-tic134100174-disappearing-eclipses-quadruple
id: eclipse-season-2015-2023
title: "TIC 134100174: ASAS-SN sees five more deep eclipses, as Gaia's orbit forecasts; the lost 2019 eclipse fell in the TESS gap"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-27
summary: "The entry has three eclipses from TESS. ASAS-SN adds five clear ones from 2018 to 2021. A three-body model from Gaia and TESS alone forecasts them. The season began about 2015, the missing eclipse of April 2019 was in the data gap, and the next season starts about 2072."
reproduce:
  command: cd findings/followups/gaia-dr4-tic134100174-disappearing-eclipses-quadruple/code/eclipse-season-2015-2023 && audit.py
  files:
    - path: findings/followups/gaia-dr4-tic134100174-disappearing-eclipses-quadruple/code/eclipse-season-2015-2023/orbit.c
      label: "Three-body orbit and eclipse depth"
    - path: findings/followups/gaia-dr4-tic134100174-disappearing-eclipses-quadruple/code/eclipse-season-2015-2023/tri.py
      label: "Reader and helpers"
    - path: findings/followups/gaia-dr4-tic134100174-disappearing-eclipses-quadruple/code/eclipse-season-2015-2023/fit3.py
      label: "Fit, blind or with ASAS-SN"
    - path: findings/followups/gaia-dr4-tic134100174-disappearing-eclipses-quadruple/code/eclipse-season-2015-2023/blind.txt
      label: "Output of fit3.py blind"
    - path: findings/followups/gaia-dr4-tic134100174-disappearing-eclipses-quadruple/code/eclipse-season-2015-2023/full.txt
      label: "Output of fit3.py full"
    - path: findings/followups/gaia-dr4-tic134100174-disappearing-eclipses-quadruple/code/eclipse-season-2015-2023/mc3.py
      label: "Errors"
    - path: findings/followups/gaia-dr4-tic134100174-disappearing-eclipses-quadruple/code/eclipse-season-2015-2023/derive3.py
      label: "Dates and forecasts from the fit"
    - path: findings/followups/gaia-dr4-tic134100174-disappearing-eclipses-quadruple/code/eclipse-season-2015-2023/derive_blind.txt
      label: "Output, blind"
    - path: findings/followups/gaia-dr4-tic134100174-disappearing-eclipses-quadruple/code/eclipse-season-2015-2023/derive_full.txt
      label: "Output, all data"
    - path: findings/followups/gaia-dr4-tic134100174-disappearing-eclipses-quadruple/code/eclipse-season-2015-2023/ctl.py
      label: "Controls"
    - path: findings/followups/gaia-dr4-tic134100174-disappearing-eclipses-quadruple/code/eclipse-season-2015-2023/ctl.txt
      label: "Output of ctl.py"
    - path: findings/followups/gaia-dr4-tic134100174-disappearing-eclipses-quadruple/code/eclipse-season-2015-2023/gaia.py
      label: "Check against Gaia brightness epochs (not run, server error)"
    - path: findings/followups/gaia-dr4-tic134100174-disappearing-eclipses-quadruple/code/eclipse-season-2015-2023/gaia_epochs.csv
      label: "Gaia DR4 brightness visits"
    - path: findings/followups/gaia-dr4-tic134100174-disappearing-eclipses-quadruple/code/eclipse-season-2015-2023/gaia.txt
      label: "Output of gaia.py"
    - path: findings/followups/gaia-dr4-tic134100174-disappearing-eclipses-quadruple/code/eclipse-season-2015-2023/plot3.py
      label: "Plot data"
    - path: findings/followups/gaia-dr4-tic134100174-disappearing-eclipses-quadruple/code/eclipse-season-2015-2023/nss_multiple_orbits.csv
      label: "Gaia DR4 orbits"
    - path: findings/followups/gaia-dr4-tic134100174-disappearing-eclipses-quadruple/code/eclipse-season-2015-2023/nss_masses.csv
      label: "Gaia DR4 masses"
    - path: findings/followups/gaia-dr4-tic134100174-disappearing-eclipses-quadruple/code/eclipse-season-2015-2023/asassn.csv
      label: "ASAS-SN readings"
    - path: findings/followups/gaia-dr4-tic134100174-disappearing-eclipses-quadruple/code/eclipse-season-2015-2023/asas3.csv
      label: "ASAS-3 readings"
    - path: findings/followups/gaia-dr4-tic134100174-disappearing-eclipses-quadruple/code/eclipse-season-2015-2023/pred_blind.csv
      label: "Forecast and reading per night"
    - path: findings/followups/gaia-dr4-tic134100174-disappearing-eclipses-quadruple/code/eclipse-season-2015-2023/pred_full.csv
      label: "Fit and reading per night"
  data_inputs: "Gaia DR4 nss_multiple_orbits and nss_masses; TESS eclipse times and distances of the entry; ASAS-SN Sky Patrol V3 (Shappee et al. 2014; Kochanek et al. 2017); ASAS-3 (Pojmanski 2002)"
plot:
  mode: scatter
  x_label: "Year"
  y_label: "TIC 134100174: dimming (mag)"
  series:
    - label: "ASAS-SN readings (new), at any moment of the eclipse"
      color: "#2563eb"
      style: points
      points:
        - [2017.767, 0.06]
        - [2018.21, 0.432]
        - [2018.985, 0.473]
        - [2019.428, 0.054]
        - [2019.982, 0.047]
        - [2020.203, 0.186]
        - [2021.309, 0.254]
        - [2021.53, 0.124]
    - label: "Blind forecast for the same moments"
      color: "#f59e0b"
      style: points
      points:
        - [2018.21, 0.423]
        - [2018.985, 0.529]
        - [2019.428, 0.077]
        - [2019.982, 0.081]
        - [2020.203, 0.217]
        - [2021.309, 0.28]
        - [2021.53, 0.12]
    - label: "Main eclipse at its middle, final fit"
      color: "#111827"
      style: line
      points:
        - [2014.002, -0.0]
        - [2014.113, -0.0]
        - [2014.224, -0.0]
        - [2014.334, -0.0]
        - [2014.445, -0.0]
        - [2014.556, -0.0]
        - [2014.666, -0.0]
        - [2014.777, -0.0]
        - [2014.888, -0.0]
        - [2014.999, -0.0]
        - [2015.109, -0.0]
        - [2015.22, -0.0]
        - [2015.331, -0.0]
        - [2015.441, -0.0]
        - [2015.552, -0.0]
        - [2015.662, -0.0]
        - [2015.773, -0.0]
        - [2015.884, 0.0]
        - [2015.994, 0.007]
        - [2016.105, 0.022]
        - [2016.216, 0.043]
        - [2016.326, 0.064]
        - [2016.437, 0.075]
        - [2016.548, 0.064]
        - [2016.659, 0.039]
        - [2016.769, 0.033]
        - [2016.88, 0.091]
        - [2016.99, 0.251]
        - [2017.101, 0.409]
        - [2017.212, 0.475]
        - [2017.323, 0.465]
        - [2017.434, 0.43]
        - [2017.544, 0.403]
        - [2017.655, 0.392]
        - [2017.765, 0.397]
        - [2017.876, 0.417]
        - [2017.987, 0.457]
        - [2018.097, 0.502]
        - [2018.208, 0.567]
        - [2018.319, 0.639]
        - [2018.429, 0.712]
        - [2018.54, 0.769]
        - [2018.651, 0.787]
        - [2018.762, 0.79]
        - [2018.872, 0.778]
        - [2018.983, 0.736]
        - [2019.094, 0.73]
        - [2019.204, 0.797]
        - [2019.315, 0.698]
        - [2019.426, 0.508]
        - [2019.536, 0.462]
        - [2019.647, 0.48]
        - [2019.758, 0.52]
        - [2019.868, 0.544]
        - [2019.979, 0.555]
        - [2020.09, 0.546]
        - [2020.2, 0.523]
        - [2020.311, 0.481]
        - [2020.422, 0.431]
        - [2020.532, 0.375]
        - [2020.643, 0.322]
        - [2020.754, 0.264]
        - [2020.864, 0.219]
        - [2020.975, 0.19]
        - [2021.086, 0.187]
        - [2021.197, 0.218]
        - [2021.307, 0.27]
        - [2021.418, 0.264]
        - [2021.528, 0.14]
        - [2021.639, 0.029]
        - [2021.75, 0.001]
        - [2021.861, -0.0]
        - [2021.971, 0.001]
        - [2022.082, 0.004]
        - [2022.193, 0.008]
        - [2022.303, 0.009]
        - [2022.414, 0.007]
        - [2022.525, 0.004]
        - [2022.635, 0.0]
        - [2022.746, -0.0]
        - [2022.857, -0.0]
        - [2022.967, -0.0]
        - [2023.078, -0.0]
        - [2023.189, -0.0]
        - [2023.299, -0.0]
        - [2023.41, -0.0]
        - [2023.521, -0.0]
        - [2023.632, -0.0]
        - [2023.742, -0.0]
        - [2023.853, -0.0]
        - [2023.963, -0.0]
        - [2024.074, -0.0]
        - [2024.185, -0.0]
        - [2024.296, -0.0]
        - [2024.406, -0.0]
        - [2024.517, -0.0]
        - [2024.628, -0.0]
        - [2024.738, -0.0]
        - [2024.849, -0.0]
        - [2024.96, -0.0]
        - [2025.07, -0.0]
        - [2025.181, -0.0]
        - [2025.292, -0.0]
        - [2025.402, -0.0]
        - [2025.513, -0.0]
        - [2025.624, -0.0]
        - [2025.735, -0.0]
        - [2025.845, -0.0]
        - [2025.956, -0.0]
        - [2026.066, -0.0]
        - [2026.177, -0.0]
        - [2026.288, -0.0]
        - [2026.399, -0.0]
        - [2026.509, -0.0]
        - [2026.62, -0.0]
        - [2026.731, -0.0]
        - [2026.842, -0.0]
        - [2026.952, -0.0]
        - [2027.063, -0.0]
    - label: "TESS, March 2019 (entry)"
      color: "#dc2626"
      style: points
      points:
        - [2019.21, 0.651]
evidence:
  - label: "New eclipses in ASAS-SN"
    value: "March 2018 to July 2021, 0.12 to 0.47 mag"
  - label: "Blind forecast, March 2018"
    value: "0.42 +- 0.04 mag; measured 0.43"
  - label: "Second eclipse of April 2019"
    value: "BTJD 1582.02 +- 0.01, inside the TESS gap (1581.76 to 1584.74)"
  - label: "Eclipse season"
    value: "About 2015 to 2023"
  - label: "Next season"
    value: "Starts about 2072 (2070 to 2075)"
  - label: "Tilt of the pair's orbit in mid-2017"
    value: "89.49 +- 0.03 degrees (Gaia alone: 87.7 +- 1.2)"
---

The entry shows a triple star whose eclipses fade and stop. It uses three eclipses from TESS (March 2019, March 2021, April 2023) and asks for older data. I looked in ASAS-SN (2016 to 2026) and ASAS-3 (2000 to 2009). I also wrote my own three-body program, which starts from the Gaia orbit.

## Findings

**ASAS-SN has five more clear eclipses, and three weak ones.** I first fitted the three-body model to Gaia and to the three TESS eclipses only. Then I computed the brightness at the times of the ASAS-SN images. This forecast did not use ASAS-SN at all.

| Date | ASAS-SN (mag) | Blind forecast (mag) | Fit with ASAS-SN (mag) |
|---|---|---|---|
| October 2017 | 0.060 | below 0.02 | 0.060 |
| March 2018 | 0.432 | 0.42 +- 0.04 | 0.433 |
| December 2018 (one image) | 0.47 | 0.53 +- 0.04 | 0.49 |
| June 2019 | 0.054 | 0.08 +- 0.03 | 0.051 |
| December 2019 | 0.047 | 0.08 +- 0.01 | 0.060 |
| March 2020 | 0.186 | 0.22 +- 0.01 | 0.201 |
| April 2021 | 0.254 | 0.28 +- 0.02 | 0.267 |
| July 2021 | 0.124 | 0.12 +- 0.02 | 0.121 |

These are depths at the moment of each image, not at the middle of the eclipse. So the entry's main claim holds: Gaia's orbit alone, tied to three eclipses, gives the right history.

**The eclipse of April 2019 was hidden in the data gap.** The entry could not tell why TESS Sector 10 shows no second eclipse. Its three estimates of the middle were 1581.25, 1581.55 and 1581.98 (BTJD). With all data I get 1582.02 (95%: 2.00 to 2.04). The eclipse lasts about 8 hours, so it lies fully inside the gap from 1581.76 to 1584.74. The blind fit says the same (1582.07, 95%: 2.00 to 2.13).

**The season.** In the fit, main eclipses begin between late 2014 and early 2016 and end in 2022. The second eclipses begin in 2014 and end in late 2023. The next season starts about 2072 (95%: 2070 to 2075). The model has no other season after 1894.

**The fading is not steady.** The entry gives a drift of 0.44 degrees per year. In the three-body model the tilt moves in steps, because the third star pulls differently along its 847-day orbit. The time of the main eclipse also wanders, by up to 5 hours against a fixed period in 2017 and 2018. One example: at the fixed period, an ASAS-SN image of March 2017 falls 1.8 hours before the middle of an eclipse, but it shows nothing. The model puts that eclipse 4.4 hours later, so the image was taken before it began. I first read this night as "no eclipses yet". That was wrong.

**A sharper orbit.**

| | Gaia | With the eclipses |
|---|---|---|
| Tilt of the pair's orbit in mid-2017 (degrees) | 87.7 +- 1.2 | 89.49 +- 0.03 |
| Direction of the pair's closest point (degrees) | 292 +- 6 | 302.0 +- 1.2 |
| Mass of the third star (suns) | 0.50 +- 0.06 | 0.478 +- 0.016 |
| Angle between the two orbits in mid-2017 (degrees) | 44.4 | 46.1 +- 0.6 |

The entry had to choose 89.50 degrees by hand to meet the TESS eclipses. The fit finds the same value.

## Controls

- **Wrong times.** I shifted the final model by 1 to 20 days. Every shifted model fits ASAS-SN worse than no eclipses at all (by 355 or more). The real one is better by 874.
- **Other solutions.** Ten starts of the fit, with different tilts, lead to one good solution. The best other one has a misfit of 1,553 against 806.
- **False dips.** ASAS-SN has 2,317 good images. All dips deeper than 0.16 mag are the forecast eclipses. Six other nights show 0.10 to 0.15 mag at other times. Five of these are one or two images of a single camera (bo) in 2023 and 2024. I take them as bad images.
- **ASAS-3.** Its 679 good images show no eclipse at the forecast phase, and the model has none then. Five nights are 0.1 to 0.3 mag faint, at five different phases, and the measured dimming changes with the aperture. I take them as bad images too.
- **Gaia brightness visits.** Gaia DR4 has 114 visits from August 2014 to January 2020. In the final model none of them falls into an eclipse, and no visit shows a real one. Two visits of 8 August 2014 look 0.07 and 0.05 mag faint in G. But their errors are 50 to 100 times larger than normal, and the blue and red light of the same visits is normal. They are measuring errors.
- **Program.** A step three times smaller changes the positions by less than 0.003 solar radii.

## Limits

- The star is bright for ASAS-SN (magnitude 9.7), so it is near saturation. I gave the four cameras errors of 0.012 to 0.028 mag, from their scatter.
- December 2018 rests on one image. October 2017, June 2019 and December 2019 are only 0.05 to 0.06 mag deep.
- The begin of the season comes from the model. No image shows it directly.
- The sizes of the stars and the distances in the three TESS eclipses are from the entry. I did not measure the TESS data again.
- The date of the next season assumes three point masses. The candidate fourth star is too far away to matter by then.
- Gaia's visits are a weak test. The star is in eclipse only about 2% of the time in the season, so 114 visits (many of them close together) can easily miss all eclipses.

## Next steps

- Replace the steady drift in the entry by the three-body curve, and close the question of Sector 10.
- Fit the TESS images, the Gaia epochs and ASAS-SN together.

## Corrections

- 2026-12-27: I added the check of the Gaia brightness visits. The archive server gave errors when I first wrote this report. The other results did not change.
