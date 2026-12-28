---
parent: two-gaia-dr4-sb2-tess-eclipsers
id: tic-141819874-third-star-weighed
title: "TIC 141819874: the third star is in the spectra, and all three stars now have masses"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-28
summary: "Gaia spectra show a third star in TIC 141819874. The masses are about 0.98, 0.98 and 0.75 Suns. Its 249-day orbit, taken from Gaia, explains all 44 TESS eclipse times. The entry's pair masses of 0.93 and 0.74 were off."
reproduce:
  command: cd findings/followups/two-gaia-dr4-sb2-tess-eclipsers/code/tic-141819874-third-star-weighed && sh get.sh && for a in tripl why times fit3 prof alt delay grid 'ctl a' 'ctl b .015' 'mc3 full' 'mc3 none' fc; do set -- $a; s=$1; shift; python3 $s.py $@; done
  files:
    - path: findings/followups/two-gaia-dr4-sb2-tess-eclipsers/code/tic-141819874-third-star-weighed/get.sh
      label: "Downloads the Gaia spectra and TESS images, builds the C code"
    - path: findings/followups/two-gaia-dr4-sb2-tess-eclipsers/code/tic-141819874-third-star-weighed/fetch.sh
      label: "TESS cutouts"
    - path: findings/followups/two-gaia-dr4-sb2-tess-eclipsers/code/tic-141819874-third-star-weighed/sload.py
      label: "Reads the Gaia spectra"
    - path: findings/followups/two-gaia-dr4-sb2-tess-eclipsers/code/tic-141819874-third-star-weighed/RvsEpochParametersDouble.csv
      label: "Gaia velocities, 19 split visits"
    - path: findings/followups/two-gaia-dr4-sb2-tess-eclipsers/code/tic-141819874-third-star-weighed/rv_1561057441995578752.csv
      label: "Gaia velocities, 9 blended visits"
    - path: findings/followups/two-gaia-dr4-sb2-tess-eclipsers/code/tic-141819874-third-star-weighed/nss.csv
      label: "The two published Gaia orbits"
    - path: findings/followups/two-gaia-dr4-sb2-tess-eclipsers/code/tic-141819874-third-star-weighed/tripl.py
      label: "Pair plus outer orbit from the split velocities"
    - path: findings/followups/two-gaia-dr4-sb2-tess-eclipsers/code/tic-141819874-third-star-weighed/why.py
      label: "Attempt to copy the published pair orbit"
    - path: findings/followups/two-gaia-dr4-sb2-tess-eclipsers/code/tic-141819874-third-star-weighed/orb3.py
      label: "Three stars fitted to all raw spectra"
    - path: findings/followups/two-gaia-dr4-sb2-tess-eclipsers/code/tic-141819874-third-star-weighed/fit3.py
      label: "Two stars against three stars"
    - path: findings/followups/two-gaia-dr4-sb2-tess-eclipsers/code/tic-141819874-third-star-weighed/prof.py
      label: "Forced swings and masses"
    - path: findings/followups/two-gaia-dr4-sb2-tess-eclipsers/code/tic-141819874-third-star-weighed/alt.py
      label: "Third star standing still, wrong outer orbits, halves"
    - path: findings/followups/two-gaia-dr4-sb2-tess-eclipsers/code/tic-141819874-third-star-weighed/mc3.py
      label: "Fake spectra"
    - path: findings/followups/two-gaia-dr4-sb2-tess-eclipsers/code/tic-141819874-third-star-weighed/times.py
      label: "Single eclipse times from TESS images"
    - path: findings/followups/two-gaia-dr4-sb2-tess-eclipsers/code/tic-141819874-third-star-weighed/times.csv
      label: "The eclipse times"
    - path: findings/followups/two-gaia-dr4-sb2-tess-eclipsers/code/tic-141819874-third-star-weighed/nk.c
      label: "Three-body integrator"
    - path: findings/followups/two-gaia-dr4-sb2-tess-eclipsers/code/tic-141819874-third-star-weighed/delay.py
      label: "Light delay and three-body eclipse times"
    - path: findings/followups/two-gaia-dr4-sb2-tess-eclipsers/code/tic-141819874-third-star-weighed/grid.py
      label: "Scan of the angle between the orbits"
    - path: findings/followups/two-gaia-dr4-sb2-tess-eclipsers/code/tic-141819874-third-star-weighed/ctl.py
      label: "Controls for the eclipse times"
    - path: findings/followups/two-gaia-dr4-sb2-tess-eclipsers/code/tic-141819874-third-star-weighed/fc.py
      label: "Forecast"
    - path: findings/followups/two-gaia-dr4-sb2-tess-eclipsers/code/tic-141819874-third-star-weighed/forecast.txt
      label: "Eclipse forecast to 2030"
    - path: findings/followups/two-gaia-dr4-sb2-tess-eclipsers/code/tic-141819874-third-star-weighed/bary.py
      label: "Light-travel correction for the star itself"
  data_inputs: "Gaia DR4 epoch RVS spectra and velocities, Gaia DR4 two-body orbits, TESS full-frame images of sectors 16, 22, 23 and 49, Gaia DR3 for the neighbour"
plot:
  mode: scatter
  x_label: "Phase in the 249.4-day orbit"
  y_label: "Velocity of the pair as a whole (km/s)"
  series:
    - label: "Pair velocity, 19 Gaia visits"
      color: "#3aa0ff"
      style: points
      points:
        - [0.025, 15.5]
        - [0.1029, 5.83]
        - [0.3457, -19.06]
        - [0.368, -19.68]
        - [0.3983, -10.04]
        - [0.4025, -12.95]
        - [0.4081, -10.54]
        - [0.4416, -9.29]
        - [0.4552, -15.11]
        - [0.5683, -9.36]
        - [0.5959, -11.3]
        - [0.6024, -7.53]
        - [0.6488, -5.46]
        - [0.6865, -0.25]
        - [0.705, 2.53]
        - [0.7339, 0.47]
        - [0.7585, 7.1]
        - [0.8857, 18.56]
        - [0.9241, 17.26]
    - label: "Shape and clock from Gaia positions, size fitted"
      color: "#ff9f43"
      style: line
      points:
        - [0.0, 19.94]
        - [0.02, 17.81]
        - [0.04, 15.01]
        - [0.06, 11.8]
        - [0.08, 8.48]
        - [0.1, 5.23]
        - [0.12, 2.22]
        - [0.14, -0.48]
        - [0.16, -2.85]
        - [0.18, -4.89]
        - [0.2, -6.62]
        - [0.22, -8.06]
        - [0.24, -9.26]
        - [0.26, -10.23]
        - [0.28, -11.0]
        - [0.3, -11.6]
        - [0.32, -12.04]
        - [0.34, -12.35]
        - [0.36, -12.53]
        - [0.38, -12.59]
        - [0.4, -12.55]
        - [0.42, -12.41]
        - [0.44, -12.19]
        - [0.46, -11.87]
        - [0.48, -11.47]
        - [0.5, -10.99]
        - [0.52, -10.42]
        - [0.54, -9.78]
        - [0.56, -9.05]
        - [0.58, -8.24]
        - [0.6, -7.35]
        - [0.62, -6.36]
        - [0.64, -5.28]
        - [0.66, -4.11]
        - [0.68, -2.82]
        - [0.7, -1.43]
        - [0.72, 0.07]
        - [0.74, 1.7]
        - [0.76, 3.45]
        - [0.78, 5.32]
        - [0.8, 7.32]
        - [0.82, 9.43]
        - [0.84, 11.61]
        - [0.86, 13.83]
        - [0.88, 16.02]
        - [0.9, 18.05]
        - [0.92, 19.78]
        - [0.94, 21.01]
        - [0.96, 21.54]
        - [0.98, 21.21]
        - [1.0, 19.94]
evidence:
  - label: "Mass of each eclipsing star"
    value: "0.98 +- 0.02 Suns (entry: 0.93 and 0.74, marked unreliable)"
  - label: "Mass of the third star, from spectra"
    value: "0.75 +- 0.03 Suns"
  - label: "Mass of the third star, from eclipse times"
    value: "0.70 +- 0.03 Suns"
  - label: "Swing of the pair in Gaia velocities"
    value: "248.3 +- 0.8 days (Gaia positions: 249.4 +- 0.2)"
  - label: "44 eclipse times: steady clock, then three stars"
    value: "chi2 1162, then 32"
  - label: "Third star in the spectra"
    value: "fit better by 228 (18 fakes without one: 20 to 73)"
  - label: "Neighbour at 1.87 arcsec"
    value: "same distance and motion: probably a fourth star"
---

The entry found that TIC 141819874 eclipses, and suspected a third star. It gave the pair minimum masses of 0.93 and 0.74 Suns but called them unreliable. It left the wandering eclipse times open. We used Gaia's raw spectra and new timings of each TESS eclipse to solve the system.

## Findings

**The pair swings around a third star.** We took Gaia's 19 split velocities and removed the 4.43-day orbit. What is left moves both stars together, by about 17 km/s each way. A blind search from 20 to 2000 days picks 248 days. Gaia's separate orbit, measured from positions alone, has 249.4 days. The timing of the swing agrees too (see the plot).

**The third star is visible.** We fitted all 28 raw spectra at once, without using any Gaia velocity. Adding a third set of lines, moving opposite to the pair, improves the fit by 228. It gives about 17% of the light in Gaia's spectral band.

| | Star 1, Suns | Star 2, Suns | Star 3, Suns |
|---|---|---|---|
| Entry, from Gaia's pair orbit | 0.93 ± 0.04 | 0.74 ± 0.05 | not given |
| Raw spectra, both orbits together | 0.98 ± 0.02 | 0.98 ± 0.02 | 0.75 ± 0.03 |
| Eclipse times only, pair masses fixed | | | 0.70 ± 0.03 |

The two eclipsing stars are near twins. That fits their equal eclipse depths, which masses of 0.93 and 0.74 would not. The pair masses are minimum values. With a tilt near 84 degrees, estimated from the eclipse depths, the true ones are about 1.6% higher.

**The eclipse times now make sense.** We timed 44 single eclipses. We then ran a full three-body calculation with the masses from the spectra and the outer orbit from Gaia, both fixed. Only the pair's clock and its tiny eccentricity were left free.

| Model for the 44 eclipse times | chi2 |
|---|---|
| Steady clock | 1162 |
| Add the light delay only (± 2.5 min) | 453 |
| Add the pull of the third star as well | 32 |

So the 7-minute wander has two parts: light has a changing distance to travel, and the third star's pull changes the pair's period during each outer orbit. The wander also changes the gap between the two eclipses.

**There is probably a fourth star.** Gaia lists a star of magnitude 14.8 just 1.87 arcseconds away. Its distance (parallax 4.59 against 4.64 for the triple) and its motion across the sky both match within about 1.5 mas per year. At that distance the gap is about 400 times the Earth-Sun distance, and the difference in motion is slow enough for the star to be bound.

## Are the two orbits lined up?

The eclipse depth barely changes from 2019 to 2022. A clearly tilted third star would tip the pair's orbit and change the depth quickly. The orbits must therefore cross the sky along nearly the same line, within about 2 degrees. The simplest solution has the two orbits tilted by only about 1 to 2 degrees from each other. Three others also fit: a tilt of about 11 degrees, and the same two cases with the third star going round backwards.

## Why were Gaia's pair masses off?

Gaia's pair orbit ignores the third star's pull and has a very bad fit (23.6). It also counts all 28 visits, but in 9 of them the lines are blended and have one velocity only. We used those single velocities for both stars and left out the third star. This gives swings of 70 and 87 km/s and minimum masses of 0.97 and 0.79. The published values are 68 and 86 km/s. This is close, but not an exact copy: our fit is worse than Gaia's (39).

In 7 of the 19 split visits the two stars are listed in the opposite order. All 7 have `is_reordered` set to false. We swapped them before fitting.

## Controls

- **Star 3 standing still.** The fit to the spectra is worse by 84.
- **Wrong outer orbit.** Outer periods off by 10 to 25%, or a shifted outer clock, are worse by 92 to 270 for the spectra.
- **Halves.** Each half of the spectra wants the third star on its own (184 and 204), but the masses of star 3 from halves are loose (0.6 and 0.9).
- **Fake spectra.** Twenty sets with known masses return them within 0.02 Suns. The scatter gives our error bars. Eighteen sets with no third star improve by only 20 to 73 when one is added.
- **Eclipse times with a wrong outer orbit.** Shifting the outer clock by one twelfth or more gives chi2 393 to 8577. Changing its period by 5% or 10% gives 919 or more. Turning its direction around gives 670.
- **Eclipse times with a wrong mass.** 0.5 Suns gives 92 and 1.0 Suns gives 136.
- **Step size.** Halving the step moves eclipse times by less than 0.2 seconds.

## Limits

- Gaia's split velocities give a pair swing of 17.1 ± 0.7 km/s. The raw spectra give 13.6 ± 0.4. The spectra value agrees with the other masses; the split velocities are probably bent by the third star's lines, which Gaia did not model.
- The same velocities, with the outer orbit left free, prefer an eccentricity of 0.12 ± 0.05. Gaia's positions give 0.29 ± 0.02.
- The spectra fit gives all three stars the same line pattern. The third star is cooler, so its light share is approximate. The fakes return this share too high by 0.03.
- The mass from the eclipse times uses the pair masses from the spectra and holds the outer orbit fixed. If the outer orbit may move within Gaia's errors, the good solutions give 0.72 to 0.80 Suns.
- The depth test assumes that TESS depths compare between sectors to 1.5%. With 3% the limits are about 1 degree looser.
- TESS sector 76 did not help. The star falls just off the light-sensitive part of the camera, so there are no usable data.

## Next steps

**Time a few eclipses in 2027.** They last 3 hours and are 7% deep. Against the entry's steady clock, the solutions that fit predict these shifts:

| Eclipse on the steady clock (barycentric) | Predicted shift |
|---|---|
| 2027-01-26 17:22 | 2.0 to 2.4 min early |
| 2027-03-29 16:46 | 8.8 to 9.2 min early |
| 2027-05-30 16:09 | 15.0 to 15.9 min early |
| 2027-07-31 15:33 | 9.9 to 11.8 min early |
| 2027-10-01 14:56 | 2.3 to 2.8 min early |

A 13-minute change in four months is within reach of small telescopes. The file `forecast.txt` goes on to 2030.

We did not test the entry's other star, TIC 310162648.

## Correction, 28 December 2026

Times in TESScut images are corrected for light travel to the centre of the camera chip, not to the star. We found this after publishing. The error is up to 0.65 minutes here and differs by sector. We corrected the times, repeated the fits, and updated the numbers above.

| | First version | Corrected |
|---|---|---|
| Chi2, steady clock | 1330 | 1162 |
| Chi2, light delay only | 557 | 453 |
| Chi2, full three-star model | 37 | 32 |
| Third mass from eclipse times, Suns | 0.76 ± 0.03 | 0.70 ± 0.03 |
| Third mass if the outer orbit may move, Suns | 0.79 to 0.85 | 0.72 to 0.80 |

The mass from the eclipse times is now 0.05 Suns below the one from the spectra (0.75 ± 0.03). They still agree within about 1.2 times the combined error. The forecasts for 2027 shift by up to 0.9 minutes.

The correction is in `bary.py`, and the attached times are the corrected ones. The test that proved the error is in our follow-up on TIC 33065877 (`two-more-gaia-dr4-sb2-tess-eclipsers`).
