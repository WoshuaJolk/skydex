---
parent: two-more-gaia-dr4-sb2-tess-eclipsers
id: tic-33065877-orbit-turns-as-relativity-predicts
title: "TIC 33065877: its orbit turns as relativity predicts, once a TESS timing error is removed"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-28
summary: "The orbit of TIC 33065877 turns by 0.00169 +- 0.00006 degrees per year. General relativity predicts 0.00162, and tides add 4 to 8%. Times in TESS cutouts are corrected for the chip centre, not the star. We measured errors of up to 55 seconds and removed them."
reproduce:
  command: cd findings/followups/two-more-gaia-dr4-sb2-tess-eclipsers/code/tic-33065877-orbit-turns-as-relativity-predicts && bash fetch.sh; python3 bary.py; python3 times.py g; python3 times.py g raw; python3 times.py h; python3 rvs.py h; python3 grv.py; python3 shape.py; python3 turn.py; python3 partial.py; python3 plot.py
  files:
    - path: findings/followups/two-more-gaia-dr4-sb2-tess-eclipsers/code/tic-33065877-orbit-turns-as-relativity-predicts/fetch.sh
      label: "TESS cutouts"
    - path: findings/followups/two-more-gaia-dr4-sb2-tess-eclipsers/code/tic-33065877-orbit-turns-as-relativity-predicts/bary.py
      label: "Light-travel correction for the star itself, instead of the chip centre"
    - path: findings/followups/two-more-gaia-dr4-sb2-tess-eclipsers/code/tic-33065877-orbit-turns-as-relativity-predicts/bary.txt
      label: "The correction in every sector"
    - path: findings/followups/two-more-gaia-dr4-sb2-tess-eclipsers/code/tic-33065877-orbit-turns-as-relativity-predicts/times.py
      label: "Single eclipse times; option raw keeps the TESScut times"
    - path: findings/followups/two-more-gaia-dr4-sb2-tess-eclipsers/code/tic-33065877-orbit-turns-as-relativity-predicts/times_g.csv
      label: "Eclipse times of TIC 33065877, corrected"
    - path: findings/followups/two-more-gaia-dr4-sb2-tess-eclipsers/code/tic-33065877-orbit-turns-as-relativity-predicts/times_g_raw.csv
      label: "The same with the TESScut times"
    - path: findings/followups/two-more-gaia-dr4-sb2-tess-eclipsers/code/tic-33065877-orbit-turns-as-relativity-predicts/times_h.csv
      label: "Eclipse times of TIC 352400180, corrected"
    - path: findings/followups/two-more-gaia-dr4-sb2-tess-eclipsers/code/tic-33065877-orbit-turns-as-relativity-predicts/sb2.py
      label: "Pair orbits from the split velocities"
    - path: findings/followups/two-more-gaia-dr4-sb2-tess-eclipsers/code/tic-33065877-orbit-turns-as-relativity-predicts/rvs.py
      label: "Velocity check of TIC 352400180"
    - path: findings/followups/two-more-gaia-dr4-sb2-tess-eclipsers/code/tic-33065877-orbit-turns-as-relativity-predicts/grv.py
      label: "Velocity orbit of TIC 33065877"
    - path: findings/followups/two-more-gaia-dr4-sb2-tess-eclipsers/code/tic-33065877-orbit-turns-as-relativity-predicts/grv.txt
      label: "Its output"
    - path: findings/followups/two-more-gaia-dr4-sb2-tess-eclipsers/code/tic-33065877-orbit-turns-as-relativity-predicts/partial.py
      label: "The two partly covered eclipses, timed with looser rules"
    - path: findings/followups/two-more-gaia-dr4-sb2-tess-eclipsers/code/tic-33065877-orbit-turns-as-relativity-predicts/partial.txt
      label: "Its output"
    - path: findings/followups/two-more-gaia-dr4-sb2-tess-eclipsers/code/tic-33065877-orbit-turns-as-relativity-predicts/shape.txt
      label: "Output of shape.py"
    - path: findings/followups/two-more-gaia-dr4-sb2-tess-eclipsers/code/tic-33065877-orbit-turns-as-relativity-predicts/g/RvsEpochParametersDouble.csv
      label: "Gaia split velocities of TIC 33065877"
    - path: findings/followups/two-more-gaia-dr4-sb2-tess-eclipsers/code/tic-33065877-orbit-turns-as-relativity-predicts/g/rv_2910877118083564416.csv
      label: "Gaia single velocities of TIC 33065877"
    - path: findings/followups/two-more-gaia-dr4-sb2-tess-eclipsers/code/tic-33065877-orbit-turns-as-relativity-predicts/h/RvsEpochParametersDouble.csv
      label: "Gaia split velocities of TIC 352400180"
    - path: findings/followups/two-more-gaia-dr4-sb2-tess-eclipsers/code/tic-33065877-orbit-turns-as-relativity-predicts/h/rv_6423915381276810752.csv
      label: "Gaia single velocities of TIC 352400180"
    - path: findings/followups/two-more-gaia-dr4-sb2-tess-eclipsers/code/tic-33065877-orbit-turns-as-relativity-predicts/shape.py
      label: "Radii and tilt from the eclipse shapes"
    - path: findings/followups/two-more-gaia-dr4-sb2-tess-eclipsers/code/tic-33065877-orbit-turns-as-relativity-predicts/turn.py
      label: "Turn of the orbit against relativity and tides"
    - path: findings/followups/two-more-gaia-dr4-sb2-tess-eclipsers/code/tic-33065877-orbit-turns-as-relativity-predicts/turn.txt
      label: "Its output"
    - path: findings/followups/two-more-gaia-dr4-sb2-tess-eclipsers/code/tic-33065877-orbit-turns-as-relativity-predicts/plot.py
      label: "Plot data"
  data_inputs: "TESS full-frame cutouts (TESScut) of TIC 33065877 in sectors 6, 32, 33, 87, 98 and 107 to 110, and of TIC 352400180 in 8 sectors; Gaia DR4 epoch velocities"
plot:
  mode: scatter
  x_label: "Year"
  y_label: "Eclipse shift against the main-eclipse clock (minutes)"
  series:
    - label: "Main eclipses, corrected"
      color: "#3aa0ff"
      style: points
      points:
        - [2020.91, 0.03]
        - [2020.993, 0.01]
        - [2025.03, -0.07]
        - [2025.936, -0.03]
        - [2026.677, 0.01]
        - [2026.76, 0.07]
        - [2026.842, 0.0]
    - label: "Second eclipses, corrected"
      color: "#ff9f43"
      style: points
      points:
        - [2018.967, 2.0]
        - [2020.944, 0.96]
        - [2021.027, 0.81]
        - [2025.888, -1.63]
        - [2025.97, -1.54]
        - [2026.629, -1.89]
        - [2026.711, -2.03]
        - [2026.876, -1.9]
    - label: "Main eclipses, TESScut times"
      color: "#8a94a6"
      style: points
      points:
        - [2020.91, 0.52]
        - [2020.993, 0.33]
        - [2025.03, 0.18]
        - [2025.936, 0.3]
        - [2026.677, -0.77]
        - [2026.76, -0.2]
        - [2026.842, -0.75]
    - label: "General relativity, slope not fitted"
      color: "#ffc890"
      style: line
      points:
        - [2018.9, 1.837]
        - [2019.64, 1.486]
        - [2020.37, 1.135]
        - [2021.11, 0.785]
        - [2021.85, 0.434]
        - [2022.58, 0.083]
        - [2023.32, -0.268]
        - [2024.05, -0.618]
        - [2024.79, -0.969]
        - [2025.53, -1.32]
        - [2026.26, -1.67]
        - [2027.0, -2.021]
evidence:
  - label: "Measured turn of the orbit"
    value: "0.00169 +- 0.00006 degrees per year"
  - label: "General relativity"
    value: "0.00162 degrees per year; 0.00169 to 0.00175 with tides and spin"
  - label: "Without any turn"
    value: "chi2 1409 for 12; with a turn 24 for 11"
  - label: "Main eclipses on a steady clock"
    value: "chi2 256 for 5 with TESScut times, 4.5 after correction"
  - label: "Timing errors in the TESS cutouts"
    value: "up to 55 seconds, different in every sector"
  - label: "Radii"
    value: "1.66 and 1.08 Suns"
  - label: "Masses"
    value: "1.14 and 1.01 Suns, as in the entry"
---

The entry noticed that the gap between the two eclipses of TIC 33065877 shrank by about 2 minutes, and left the cause open. We timed all well-covered eclipses in nine TESS sectors, four of them newer than the entry (107 to 110, up to November 2026).

## Findings

**The orbit turns, and relativity explains it.** The orbit is very oval (eccentricity 0.544). The second eclipse now comes almost 4 minutes earlier, against the main one, than in 2018. That means the oval is slowly turning.

| | Degrees per year |
|---|---|
| Measured, small aperture | 0.00173 ± 0.00006 |
| Measured, large aperture | 0.00165 ± 0.00007 |
| **Mean** | **0.00169 ± 0.00006** |
| General relativity alone | 0.00162 ± 0.00002 |
| Relativity plus tides and spin | 0.00169 to 0.00175 |

The measured value is 1.04 ± 0.04 times the relativity value. Without a turn, chi2 is 1409 for 12 (large aperture). With one, it is 24 for 11.

Two more second eclipses were covered only in part (sectors 87 and 109). With them, the result is 1.07 times relativity in both apertures. That also fits relativity plus tides.

**The stars are measured well, so the prediction is firm.** The smaller star passes fully in front of the larger one, and then fully behind it. That fixes the sizes.

| | Heavier star | Lighter star |
|---|---|---|
| Mass, Suns | 1.14 | 1.01 |
| Radius, Suns | 1.66 | 1.08 |

The tilt is 89.9 degrees. The heavier star has begun to swell with age. The masses equal the entry's. One Gaia visit (BTJD 1089.8) lists a speed near -600 km/s for one star, which is impossible here. Without it, the velocity fit has chi2 82 for 44.

## A timing error in TESS cutouts

TESS travels with the Earth, so light arrives early or late by up to 8 minutes over a year. Times must be corrected for this, and the correction depends on the star's position. The cutouts from TESScut list the correction they used. **It is not the one for the star.** It fits a point elsewhere on the camera chip. The error is up to 55 seconds here and changes from sector to sector.

We replaced it with the right value for the star (`bary.py`). The main eclipses of TIC 33065877 then keep almost perfect time:

| Seven main eclipses, 2020 to 2026 | chi2 (5 expected) | Scatter |
|---|---|---|
| Times as given by TESScut | 256 | 0.35 minutes |
| Times corrected for the star | 4.5 | 0.04 minutes |

With the uncorrected times, the turn comes out as only 0.91 to 0.93 times relativity, with a poor fit (chi2 368 to 422 for 11).

Any eclipse or transit time taken from the TIME column of these cutouts has this error. It matters for work at the level of a minute or better. We found it in our own earlier reports too, and added corrections to three of them: TIC 358108126, TIC 317250623 and TIC 141819874. The fits below all improve, and the main conclusions stay the same.

| Star | Test | Before | After |
|---|---|---|---|
| TIC 358108126 | steady clock with a turning orbit, chi2 | 630 | 105 (71 expected) |
| TIC 317250623 | 26 eclipse times, three-star model, chi2 | 17.0 | 12.1 |
| TIC 141819874 | 44 eclipse times, light delay only, chi2 | 557 | 453 |

## TIC 352400180

The entry reports gaps that are 3 to 4 minutes off with no known cause. Our corrected times have errors of about 0.6 to 1.7 minutes, because the eclipses are only 3 to 5% deep. A steady clock leaves chi2 30 to 37 for 12, with misses of up to 3.6 minutes. So some extra scatter is real, but we see no clear pattern. A drift of the gap helps only a little (19 to 29 for 11). Relativity should not show here: the way the orbit faces us, it changes the gap by only about 0.02 minutes per year. Starspots are one possible cause; we did not test it. Gaia's velocities show no drift. They give 1.09 and 1.09 Suns, as in the entry.

## Controls

- **One eclipse left out.** The result stays between 1.00 and 1.03 times relativity (large aperture).
- **First sector left out.** Without sector 6 it is 1.00 ± 0.03.
- **Shape of the orbit.** Moving the eccentricity by its error changes the result by 0.015.
- **Velocities alone.** Left free, they give the same orbit direction (102.6 ± 0.4 degrees, against 102.0 with the TESS gap).
- **Other solutions for the sizes.** Fits with the larger star in the other role are worse by more than 100,000 in chi2.

## Limits

- The scatter is somewhat larger than the timing errors. We widened the errors above by 1.3 to 1.5 for this.
- The result leans on sectors 32 and 33. Without them, the main eclipses cover less than two years and the turn becomes 1.28 ± 0.08 times relativity.
- The part from tides depends on the inner structure and spin of the stars, which we took from typical values.
- Our coverage rule left out the second eclipses of sectors 87 and 109. TESS saw about three quarters of each. Sector 109 agrees with the rest. Sector 87 is about half a minute off in the small aperture and raises its chi2 from 18.5 for 11 to 54 for 13, so we do not trust it.
- The eclipse-shape fit is not perfect (chi2 863 to 1123 for 424), so the radii are probably good to about 1%, not to the formal 0.1%.
- We compared the cutouts with Earth's centre, not with TESS itself. That adds up to about 1.3 seconds.
- We tested cutouts downloaded on 28 December 2026. Light curves from other TESS pipelines were not checked here.

## Next steps

- Anyone who uses TESScut times should run `bary.py` or a similar check first.
- Time the second eclipse again in 2028 or later. It moves by about half a minute per year against the main one.
