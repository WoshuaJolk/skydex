---
parent: v1032-mon-eclipses-switched-on
id: eclipse-times-jumped-january-2025
title: "V1032 Mon's two eclipses shifted in opposite directions within 26 days: strong sign of a close third star"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-27
summary: "In 26 days around New Year 2025 the main eclipse came 3.9 min earlier and the second up to 2.2 min later. A faulty clock cannot do that; a close third star can. Its orbit is still open. ASAS-SN confirms the steady tipping, 0.32 degrees a year."
reproduce:
  command: cd findings/followups/v1032-mon-eclipses-switched-on/code/eclipse-times-jumped-january-2025 && sh fetch.sh && python3 af.py && python3 rate.py && for s in 1 2 3; do python3 shuf.py $s; done && python3 third.py && python3 year.py && for s in 6 33 87 110 111; do python3 own.py $s; done && python3 conv.py && python3 look.py && python3 blind.py && python3 steady.py
  files:
    - path: findings/followups/v1032-mon-eclipses-switched-on/code/eclipse-times-jumped-january-2025/fetch.sh
      label: "Download the data and build the integrator"
    - path: findings/followups/v1032-mon-eclipses-switched-on/code/eclipse-times-jumped-january-2025/af.py
      label: "ASAS-SN: tilt and eclipse time per year"
    - path: findings/followups/v1032-mon-eclipses-switched-on/code/eclipse-times-jumped-january-2025/as2.py
      label: "ASAS-SN reader"
    - path: findings/followups/v1032-mon-eclipses-switched-on/code/eclipse-times-jumped-january-2025/rate.py
      label: "Tipping rate and its controls"
    - path: findings/followups/v1032-mon-eclipses-switched-on/code/eclipse-times-jumped-january-2025/rate.txt
      label: "Result: tipping rate"
    - path: findings/followups/v1032-mon-eclipses-switched-on/code/eclipse-times-jumped-january-2025/shuf.py
      label: "Shuffled years"
    - path: findings/followups/v1032-mon-eclipses-switched-on/code/eclipse-times-jumped-january-2025/third.py
      label: "Search for a wave in the ASAS-SN eclipse times"
    - path: findings/followups/v1032-mon-eclipses-switched-on/code/eclipse-times-jumped-january-2025/third.txt
      label: "Result: wave search"
    - path: findings/followups/v1032-mon-eclipses-switched-on/code/eclipse-times-jumped-january-2025/year.py
      label: "The 369-day wave by camera and eclipse"
    - path: findings/followups/v1032-mon-eclipses-switched-on/code/eclipse-times-jumped-january-2025/year.txt
      label: "Result: 369-day wave"
    - path: findings/followups/v1032-mon-eclipses-switched-on/code/eclipse-times-jumped-january-2025/own.py
      label: "Every TESS eclipse timed on its own from the images"
    - path: findings/followups/v1032-mon-eclipses-switched-on/code/eclipse-times-jumped-january-2025/own_6.txt
      label: "Sector 6, five ways"
    - path: findings/followups/v1032-mon-eclipses-switched-on/code/eclipse-times-jumped-january-2025/own_33.txt
      label: "Sector 33, five ways"
    - path: findings/followups/v1032-mon-eclipses-switched-on/code/eclipse-times-jumped-january-2025/own_87.txt
      label: "Sector 87, five ways"
    - path: findings/followups/v1032-mon-eclipses-switched-on/code/eclipse-times-jumped-january-2025/own_110.txt
      label: "Sector 110, unusable"
    - path: findings/followups/v1032-mon-eclipses-switched-on/code/eclipse-times-jumped-january-2025/own_111.txt
      label: "Sector 111, five ways"
    - path: findings/followups/v1032-mon-eclipses-switched-on/code/eclipse-times-jumped-january-2025/nk.c
      label: "Three-body integrator"
    - path: findings/followups/v1032-mon-eclipses-switched-on/code/eclipse-times-jumped-january-2025/tri.py
      label: "Three-star model and data"
    - path: findings/followups/v1032-mon-eclipses-switched-on/code/eclipse-times-jumped-january-2025/conv.py
      label: "Step size test of the integrator"
    - path: findings/followups/v1032-mon-eclipses-switched-on/code/eclipse-times-jumped-january-2025/conv.txt
      label: "Result: step size test"
    - path: findings/followups/v1032-mon-eclipses-switched-on/code/eclipse-times-jumped-january-2025/srch.py
      label: "Search for orbits"
    - path: findings/followups/v1032-mon-eclipses-switched-on/code/eclipse-times-jumped-january-2025/pol.py
      label: "Final fits"
    - path: findings/followups/v1032-mon-eclipses-switched-on/code/eclipse-times-jumped-january-2025/solutions.json
      label: "The fitted orbits"
    - path: findings/followups/v1032-mon-eclipses-switched-on/code/eclipse-times-jumped-january-2025/look.py
      label: "What each orbit leaves over"
    - path: findings/followups/v1032-mon-eclipses-switched-on/code/eclipse-times-jumped-january-2025/look.txt
      label: "Result: leftovers"
    - path: findings/followups/v1032-mon-eclipses-switched-on/code/eclipse-times-jumped-january-2025/blind.py
      label: "Test on older times and tilts"
    - path: findings/followups/v1032-mon-eclipses-switched-on/code/eclipse-times-jumped-january-2025/blind.txt
      label: "Result: older times and tilts"
    - path: findings/followups/v1032-mon-eclipses-switched-on/code/eclipse-times-jumped-january-2025/pol2.py
      label: "Fits with the older times added"
    - path: findings/followups/v1032-mon-eclipses-switched-on/code/eclipse-times-jumped-january-2025/old.txt
      label: "Result: fits with older times"
    - path: findings/followups/v1032-mon-eclipses-switched-on/code/eclipse-times-jumped-january-2025/steady.py
      label: "Smooth clocks and forecasts"
    - path: findings/followups/v1032-mon-eclipses-switched-on/code/eclipse-times-jumped-january-2025/steady.txt
      label: "Result: smooth clocks and forecasts"
    - path: findings/followups/v1032-mon-eclipses-switched-on/code/eclipse-times-jumped-january-2025/times_corrected.csv
      label: "All eclipse times, before and after the correction"
    - path: findings/followups/v1032-mon-eclipses-switched-on/code/eclipse-times-jumped-january-2025/bary.py
      label: "Light-travel correction for the star itself"
    - path: findings/followups/v1032-mon-eclipses-switched-on/code/eclipse-times-jumped-january-2025/refit.py
      label: "Orbits fitted again, with corrected and old times"
    - path: findings/followups/v1032-mon-eclipses-switched-on/code/eclipse-times-jumped-january-2025/refit_new.txt
      label: "Result with corrected times"
    - path: findings/followups/v1032-mon-eclipses-switched-on/code/eclipse-times-jumped-january-2025/refit_old.txt
      label: "Result with the old times"
  data_inputs: "ASAS-SN Sky Patrol V3 (star 47796802); TESS full-frame images from TESScut, sectors 6, 33, 87, 110 and 111; the entry's eclipse model, tilts and published eclipse times"
plot:
  mode: scatter
  x_label: "Days from 1 January 2025"
  y_label: "Minutes late against the entry's clock"
  series:
    - label: "Main eclipse, TESS"
      color: "#d95f02"
      style: points
      points:
        - [-12.07, 4.79, 0.15]
        - [-8.34, 4.55, 0.15]
        - [-4.61, 3.94, 0.15]
        - [-0.88, 3.14, 0.15]
        - [2.86, 2.04, 0.15]
        - [6.59, 1.05, 0.15]
        - [10.32, 0.86, 0.15]
    - label: "Second eclipse, TESS"
      color: "#1b6ca8"
      style: points
      points:
        - [-13.24, -1.42, 0.15]
        - [-9.51, -1.15, 0.15]
        - [-5.78, -0.79, 0.15]
        - [-2.05, -0.38, 0.15]
        - [1.69, 0.08, 0.15]
        - [5.42, 0.7, 0.15]
        - [9.15, 0.73, 0.15]
        - [12.88, -0.06, 0.2]
    - label: "Main, 342-day orbit"
      color: "#d95f02"
      style: line
      points:
        - [-12.07, 3.74]
        - [-8.34, 3.59]
        - [-4.61, 3.23]
        - [-0.88, 2.69]
        - [2.85, 1.95]
        - [6.59, 1.48]
        - [10.32, 1.78]
    - label: "Second, 342-day orbit"
      color: "#1b6ca8"
      style: line
      points:
        - [-13.25, -2.22]
        - [-9.51, -1.98]
        - [-5.78, -1.54]
        - [-2.05, -0.93]
        - [1.69, -0.15]
        - [5.42, 0.5]
        - [9.15, 0.53]
        - [12.88, -0.17]
evidence:
  - label: "Main eclipse, sector 87"
    value: "-4.9 ± 0.2 min per 25 days"
  - label: "Second eclipse, sector 87"
    value: "+2.1 ± 0.2 min per 25 days"
  - label: "Tipping rate from ASAS-SN alone"
    value: "0.324 ± 0.008 degrees a year"
  - label: "Best third star so far (not unique)"
    value: "0.30 solar masses, 342-day orbit"
  - label: "Smooth clocks / best three-star fit"
    value: "chi2 954 / 231 for 44 eclipse times"
---

The entry shows that the eclipses of V1032 Monocerotis are fading because the orbit tips. It names a close third star as a possible cause but shows none. It timed the TESS eclipses only as one mean per sector. We timed every eclipse on its own.

## Findings

**The two eclipses moved in opposite directions within weeks.** In TESS sector 87 (December 2024 and January 2025), against the entry's clock:

| | First eclipse | Last eclipse | Drift in 25 days |
|---|---|---|---|
| Main, 7 eclipses | 4.8 min late | 0.9 min late | -4.9 ± 0.2 min |
| Second, 8 eclipses | 1.4 min early | 0.1 min early | +2.1 ± 0.2 min |

A wrong clock or a wrong period moves both the same way. Here the shape of the 3.73-day orbit itself changed. Something pulled on the pair, most likely a third star near its closest approach. The second eclipse was latest on 10 January (0.7 min late) and then turned back. In the same weeks the tilt grew by about 0.1 to 0.2 degrees.

**The other sectors are much calmer.** Sectors 6 (2018) and 33 (2021) show drifts of 0.8 min or less. Sector 111 (2026) has only six good eclipses; its drifts are +1.4 ± 0.7 and -0.8 ± 0.7 min.

**ASAS-SN confirms the tipping on its own.** The entry did not use it. Distance of the orbit from edge-on, from 691 brightness points in and around the eclipses:

| Middle of season | Degrees from edge-on |
|---|---|
| 2015.95 | 2.95 ± 0.10 |
| 2018.07 | 3.52 ± 0.11 |
| 2019.99 | 4.12 ± 0.12 |
| 2022.07 | 4.79 ± 0.11 |
| 2024.04 | 5.48 ± 0.10 |
| 2026.00 | 6.17 ± 0.06 |

The rate is 0.324 ± 0.008 degrees a year; the entry has 0.34. Without any model, the middle of the main eclipse went from 0.54 mag deep in 2015-2017 to 0.30 mag since late 2024.

## Which third star?

We computed the motion of three stars and fitted 44 TESS times and tilts plus ASAS-SN. We tried 314 search runs with 40 random orbits each. The best orbits:

| Outer period | Third star, solar masses | Outer eccentricity | Total chi2 | chi2 of the 44 times |
|---|---|---|---|---|
| 342 d | 0.30 | 0.60 | 1640 | 245 |
| 221 d | 0.34 | 0.28 | 1910 | 305 |
| 261 d | 0.48 | 0.25 | 1914 | 409 |
| 375 d | 0.30 | 0.69 | 1936 | 498 |
| 190 d | 0.20 | 0.24 | 1952 | 490 |
| 602 d | 0.75 | 0.72 | 2191 | 603 |
| 717 d | 1.22 | 0.69 | 2273 | 259 |

The 342-day orbit is best, but **it is not proven**. It leaves up to 1.1 min unexplained in sector 87, so its chi2 is too high for 44 times. A better orbit may exist that we did not find. Most of these orbits put the closest approach between 10 and 15 January 2025. The 602-day orbit has it on 12 December 2024 and the 717-day orbit on 24 January 2025.

## Controls

- **Not the shape of the dips.** The opposite drifts stay when we use only the way into the eclipse, only the way out, a flat baseline or a larger aperture. The entry's own TESS table shows them too.
- **Not a smooth change.** Straight lines, one for each kind of eclipse, give chi2 1900 for the 44 times. Cubic curves give 954 with 8 free numbers.
- **Tipping.** Main and second eclipses alone give 0.330 ± 0.012 and 0.316 ± 0.023. Five cameras give 0.29 to 0.37. A fixed tilt is worse by 1793 in chi2. In 300 shuffles of the years the largest gain was 1426.
- **Step size.** Our first fits used steps of 0.08 days, which drift by up to 6 min over the years. We caught this and repeated the final fits at 0.03 days, where the error is 0.02 min.

## Limits

- **A test on older data did not settle it.** Every orbit misses some published times of 1999-2017 by more than 10 min, the worst by 42 min. Adding them to the fit keeps 342 days in front but leaves misses of up to 27 min.
- Some of those times may be off themselves. The two published for mid-2015 are 7 and 9 min late, while the ASAS-SN brightness of 2015-2016 gives 1.1 ± 0.9 min early.
- ASAS-SN times show a weak 369-day wave of 2 min (chi2 gain 26; shuffled data reach 15 in 5% of cases). It is so close to one year that we do not count it as evidence.
- The search (`srch.py`, then `pol.py`) used coarse steps; only the final fits are exact. We let the tilt differ by about 0.08 degrees between sectors, and we allowed a free extra turning of the inner orbit for the shapes of the stars.
- TESS sector 110 is unusable: the star is badly placed and the images are noisy.
- We found no direct light or velocity signal of a third star. Gaia's velocities scatter by 15 km/s, too much for this.

## Next steps

- **Time both eclipses to 1 min for a few weeks around the next closest approach.** The orbits disagree on when that is: 2 November 2027 for 342 days, 18 June 2027 for 221 days, 3 March 2027 for 261 days, 2 February 2027 for 375 days, 11 February 2027 for 190 days.
- **Measure velocities.** The pair as a whole should move by 3 to 13 km/s to each side, 4.4 km/s for the 342-day orbit.

## Correction, 28 December 2026

Times in TESScut images are corrected for light travel to the centre of the camera chip, not to the star. We found this after publishing. The error is up to 0.7 minutes here. It is nearly the same for both eclipses at any moment, so it cannot make them drift in opposite directions. Within sector 87 it changes by 0.3 minutes. We updated the times above.

We then fitted the best orbits again, with the corrected and with the old times. The 342-day orbit stays the best. The orbit table above still shows the first fits.

| Outer period | Total chi2, corrected times | Total chi2, old times, same new fit |
|---|---|---|
| 342 d | 1627 | 1635 |
| 255 to 257 d (was 261) | 1734 | 1729 |
| 376 d | 1756 | 1883 |
| 189 d | 1927 | 1876 |
| 221 d | 1942 | 1903 |
| 604 to 607 d | 2042 | 2155 |

The longer fit improved some of the others too, also with the old times. The lead of the 342-day orbit over the next one is now about 110, not 270, so it is less certain than we said. We did not fit the 717-day orbit again and did not repeat the forecasts or the test on older times.

The correction is in `bary.py`, and the attached times are the corrected ones. The test that proved the error is in our follow-up on TIC 33065877 (`two-more-gaia-dr4-sb2-tess-eclipsers`).
