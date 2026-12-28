---
parent: tic-364590247-true-period
id: masses-confirmed-heavy-solution-excluded
title: "TIC 364590247: the two masses hold up, and the solution twice as heavy is ruled out"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-27
summary: "The entry could not exclude masses twice as large from the spectra alone. A fit straight to all 32 Gaia spectra gives 1.03 and 0.99 Suns and rejects that solution. Eclipse length and total brightness agree. No second eclipse is seen."
reproduce:
  command: cd findings/followups/tic-364590247-true-period/code/masses-confirmed-heavy-solution-excluded && sh fetch.sh && python3 srch.py && python3 mc.py common 105 && for a in rob heavy vis ecl sec asn; do python3 $a.py; done
  files:
    - path: findings/followups/tic-364590247-true-period/code/masses-confirmed-heavy-solution-excluded/fetch.sh
      label: "Download the data"
    - path: findings/followups/tic-364590247-true-period/code/masses-confirmed-heavy-solution-excluded/rv.py
      label: "Times of the Gaia visits"
    - path: findings/followups/tic-364590247-true-period/code/masses-confirmed-heavy-solution-excluded/ep.py
      label: "Helper for Gaia bulk files"
    - path: findings/followups/tic-364590247-true-period/code/masses-confirmed-heavy-solution-excluded/quad.py
      label: "Gaia sky tile of a star"
    - path: findings/followups/tic-364590247-true-period/code/masses-confirmed-heavy-solution-excluded/sload.py
      label: "Reads the spectra"
    - path: findings/followups/tic-364590247-true-period/code/masses-confirmed-heavy-solution-excluded/orb.py
      label: "Two-star model fitted straight to the spectra"
    - path: findings/followups/tic-364590247-true-period/code/masses-confirmed-heavy-solution-excluded/srch.py
      label: "Search from random starts"
    - path: findings/followups/tic-364590247-true-period/code/masses-confirmed-heavy-solution-excluded/mc.py
      label: "Uncertainties"
    - path: findings/followups/tic-364590247-true-period/code/masses-confirmed-heavy-solution-excluded/mc1.txt
      label: "Result: uncertainties"
    - path: findings/followups/tic-364590247-true-period/code/masses-confirmed-heavy-solution-excluded/rob.py
      label: "Left-out visits and fake spectra"
    - path: findings/followups/tic-364590247-true-period/code/masses-confirmed-heavy-solution-excluded/rob.txt
      label: "Result: left-out visits and fake spectra"
    - path: findings/followups/tic-364590247-true-period/code/masses-confirmed-heavy-solution-excluded/heavy.py
      label: "Fits with a forced mass"
    - path: findings/followups/tic-364590247-true-period/code/masses-confirmed-heavy-solution-excluded/heavy.txt
      label: "Result: forced masses and brightness"
    - path: findings/followups/tic-364590247-true-period/code/masses-confirmed-heavy-solution-excluded/vis.py
      label: "Velocities at each visit near the eclipse"
    - path: findings/followups/tic-364590247-true-period/code/masses-confirmed-heavy-solution-excluded/vis.txt
      label: "Result: velocities"
    - path: findings/followups/tic-364590247-true-period/code/masses-confirmed-heavy-solution-excluded/ecl.py
      label: "Eclipse shape"
    - path: findings/followups/tic-364590247-true-period/code/masses-confirmed-heavy-solution-excluded/ecl.txt
      label: "Result: eclipse shape"
    - path: findings/followups/tic-364590247-true-period/code/masses-confirmed-heavy-solution-excluded/sec.py
      label: "Search for the second eclipse"
    - path: findings/followups/tic-364590247-true-period/code/masses-confirmed-heavy-solution-excluded/sec.txt
      label: "Result: second eclipse"
    - path: findings/followups/tic-364590247-true-period/code/masses-confirmed-heavy-solution-excluded/asn.py
      label: "Eclipses in ASAS-SN"
    - path: findings/followups/tic-364590247-true-period/code/masses-confirmed-heavy-solution-excluded/asn.txt
      label: "Result: ASAS-SN"
  data_inputs: "Gaia DR4 epoch RVS spectra (DataLink) and visit times; TESS sectors 11, 31, 62, 67, 88, 93, 97 (TESScut); the entry's TESS eclipse light curves; ASAS-SN Sky Patrol V3 (star 92026529)"
plot:
  mode: scatter
  x_label: "Days from the eclipse"
  y_label: "Velocity against the pair, km/s"
  series:
    - label: "Star 1"
      color: "#d95f02"
      style: points
      points:
        - [-12.48, 31.0, 1.5]
        - [-5.26, 51.9, 1.2]
        - [-5.18, 55.2, 1.6]
        - [-3.22, 63.9, 1.7]
        - [3.96, -11.7, 1.4]
        - [6.33, -15.7, 1.4]
        - [8.77, -19.0, 2.8]
        - [11.01, -20.3, 1.2]
        - [11.01, -17.7, 1.1]
        - [13.3, -17.0, 1.1]
    - label: "Star 2"
      color: "#1b6ca8"
      style: points
      points:
        - [-12.48, -30.3, 1.6]
        - [-5.26, -55.5, 1.3]
        - [-5.18, -57.7, 1.7]
        - [-3.22, -66.5, 1.8]
        - [3.96, 10.1, 1.5]
        - [6.33, 15.5, 1.6]
        - [8.77, 17.8, 3.2]
        - [11.01, 18.1, 1.4]
        - [11.01, 19.8, 1.2]
        - [13.3, 18.7, 1.2]
    - label: "Star 1, orbit"
      color: "#d95f02"
      style: line
      points:
        - [-20.0, 16.74]
        - [-19.0, 17.83]
        - [-18.0, 19.0]
        - [-17.0, 20.27]
        - [-16.0, 21.65]
        - [-15.0, 23.16]
        - [-14.0, 24.82]
        - [-13.0, 26.66]
        - [-12.0, 28.71]
        - [-11.0, 31.02]
        - [-10.0, 33.65]
        - [-9.0, 36.68]
        - [-8.0, 40.18]
        - [-7.25, 43.19]
        - [-7.0, 44.27]
        - [-6.75, 45.4]
        - [-6.5, 46.57]
        - [-6.25, 47.79]
        - [-6.0, 49.05]
        - [-5.75, 50.36]
        - [-5.5, 51.71]
        - [-5.25, 53.09]
        - [-5.0, 54.49]
        - [-4.75, 55.92]
        - [-4.5, 57.33]
        - [-4.25, 58.72]
        - [-4.0, 60.05]
        - [-3.75, 61.26]
        - [-3.5, 62.29]
        - [-3.25, 63.07]
        - [-3.0, 63.48]
        - [-2.75, 63.42]
        - [-2.5, 62.76]
        - [-2.25, 61.38]
        - [-2.0, 59.2]
        - [-1.75, 56.18]
        - [-1.5, 52.36]
        - [-1.25, 47.89]
        - [-1.0, 42.94]
        - [-0.75, 37.76]
        - [-0.5, 32.54]
        - [-0.25, 27.49]
        - [0.0, 22.72]
        - [0.25, 18.32]
        - [0.5, 14.33]
        - [0.75, 10.74]
        - [1.0, 7.54]
        - [1.25, 4.7]
        - [1.5, 2.19]
        - [1.75, -0.03]
        - [2.0, -1.99]
        - [2.25, -3.72]
        - [2.5, -5.26]
        - [2.75, -6.62]
        - [3.0, -7.83]
        - [3.25, -8.9]
        - [3.5, -9.86]
        - [3.75, -10.71]
        - [4.0, -11.48]
        - [4.25, -12.16]
        - [5.0, -13.83]
        - [6.0, -15.38]
        - [7.0, -16.41]
        - [8.0, -17.09]
        - [9.0, -17.54]
        - [10.0, -17.83]
        - [11.0, -17.99]
        - [12.0, -18.07]
        - [13.0, -18.07]
        - [14.0, -18.03]
        - [15.0, -17.95]
        - [16.0, -17.84]
        - [17.0, -17.71]
        - [18.0, -17.56]
        - [19.0, -17.39]
        - [20.0, -17.21]
    - label: "Star 2, orbit"
      color: "#1b6ca8"
      style: line
      points:
        - [-20.0, -17.48]
        - [-19.0, -18.62]
        - [-18.0, -19.84]
        - [-17.0, -21.17]
        - [-16.0, -22.61]
        - [-15.0, -24.18]
        - [-14.0, -25.91]
        - [-13.0, -27.83]
        - [-12.0, -29.98]
        - [-11.0, -32.39]
        - [-10.0, -35.14]
        - [-9.0, -38.29]
        - [-8.0, -41.95]
        - [-7.25, -45.09]
        - [-7.0, -46.23]
        - [-6.75, -47.41]
        - [-6.5, -48.63]
        - [-6.25, -49.9]
        - [-6.0, -51.22]
        - [-5.75, -52.58]
        - [-5.5, -53.99]
        - [-5.25, -55.43]
        - [-5.0, -56.9]
        - [-4.75, -58.38]
        - [-4.5, -59.86]
        - [-4.25, -61.31]
        - [-4.0, -62.7]
        - [-3.75, -63.96]
        - [-3.5, -65.04]
        - [-3.25, -65.85]
        - [-3.0, -66.28]
        - [-2.75, -66.22]
        - [-2.5, -65.53]
        - [-2.25, -64.09]
        - [-2.0, -61.81]
        - [-1.75, -58.65]
        - [-1.5, -54.67]
        - [-1.25, -50.0]
        - [-1.0, -44.84]
        - [-0.75, -39.42]
        - [-0.5, -33.98]
        - [-0.25, -28.7]
        - [0.0, -23.72]
        - [0.25, -19.13]
        - [0.5, -14.96]
        - [0.75, -11.21]
        - [1.0, -7.87]
        - [1.25, -4.91]
        - [1.5, -2.28]
        - [1.75, 0.03]
        - [2.0, 2.08]
        - [2.25, 3.89]
        - [2.5, 5.49]
        - [2.75, 6.91]
        - [3.0, 8.17]
        - [3.25, 9.29]
        - [3.5, 10.29]
        - [3.75, 11.19]
        - [4.0, 11.98]
        - [4.25, 12.7]
        - [5.0, 14.44]
        - [6.0, 16.05]
        - [7.0, 17.13]
        - [8.0, 17.85]
        - [9.0, 18.32]
        - [10.0, 18.61]
        - [11.0, 18.79]
        - [12.0, 18.86]
        - [13.0, 18.87]
        - [14.0, 18.83]
        - [15.0, 18.74]
        - [16.0, 18.63]
        - [17.0, 18.49]
        - [18.0, 18.33]
        - [19.0, 18.16]
        - [20.0, 17.97]
evidence:
  - label: "Masses, this work"
    value: "1.03 ± 0.04 and 0.99 ± 0.04 Suns"
  - label: "Masses, entry"
    value: "1.07 (+0.09, -0.06) and 1.02 (+0.11, -0.04)"
  - label: "Forcing the heavier star to 2 Suns"
    value: "worse by 86 in chi2, and 0.9 mag too bright"
  - label: "Sum of the radii"
    value: "2.52 ± 0.06 Suns"
  - label: "Second eclipse"
    value: "none; typical dip under about 0.07%"
---

The entry calls the masses "the weak point". They rest on a few spectra, and the entry says the spectra alone allow a tail to about twice these masses. It used the star's brightness to dismiss that tail. We tested this with a different method.

## Method

The entry split the lines in each spectrum. We did not measure velocities at all for the main fit. We fitted all 32 public Gaia spectra at once with two moving copies of one unknown star spectrum. The data choose the spectrum and the orbit together. The period and the eclipse time come from TESS, as in the entry. Using one spectrum for both stars is fair, because they are near-twins.

## Findings

**The masses hold up.**

| | Entry | This work |
|---|---|---|
| Heavier star, Suns | 1.07 (+0.09, -0.06) | 1.03 ± 0.04 |
| Lighter star, Suns | 1.02 (+0.11, -0.04) | 0.99 ± 0.04 |
| Eccentricity | 0.79 (+0.02, -0.01) | 0.784 ± 0.008 |
| Velocity swings, km/s | 41.9 and 43.4 | 40.8 ± 1.0 and 42.7 ± 1.2 |

All ten random searches ended at this same orbit.

**The heavy solution is gone.** We forced the heavier star to a given mass and fitted everything else again:

| Heavier star, Suns | Fit worse by (chi2) | Expected G brightness |
|---|---|---|
| 0.90 | 13 | 10.63 |
| **1.03** | **0** | **10.53** |
| 1.15 | 8 | 10.44 |
| 1.30 | 30 | 10.26 |
| 1.50 | 55 | 9.97 |
| 2.00 | 86 | 9.60 |

Gaia measures G = 10.46. So the spectra alone now reject the heavy branch, and the brightness rejects it separately.

**Eclipse, speed and brightness fit together.** The orbit gives the speed of the stars across the sky during the eclipse, 130 ± 3 km/s. With that, the TESS eclipse shape gives radii that add up to 2.52 ± 0.06 Suns (the entry has 2.56). Two stars of that size with the Sun's surface, at Gaia's distance, would shine at G 10.53. That is within 0.07 mag of what is seen.

**There is no second eclipse.** Our orbit puts the other crossing 123.4 to 126.0 days after each eclipse. There the stars pass at 1.4 to 1.5 times the distance needed to touch. Seven TESS sectors cover this time. Their median light shows no dip deeper than 0.024%, with a scatter of 0.014%, so a repeating dip of about 0.07% should have stood out. Single sectors are noisier.

**ASAS-SN sees the same clock.** It caught the eclipse in 2024 and 2025. Four points from October 2014, 3.1 hours after the predicted middle, lie 2.5% low, as expected near the end of the eclipse. This takes the clock back almost four years before TESS. At the old 35-day dates there is no eclipse: the mean light there is within 0.7% of normal.

## Controls

- **Leaving out visits.** We removed each close passage in turn. The masses stay between 0.97 and 1.04, and between 0.93 and 1.01. Odd and even visits alone give 1.04 and 1.08 for the heavier star.
- **Fake spectra.** Twelve sets with our orbit and Gaia's noise gave back the masses with a scatter of 0.04. Three sets with stars of 2 Suns came back at 1.9 to 2.1, never near 1.
- **Heavy start.** Starting the fit from a heavy pair leads back to the light one.
- **Single velocities.** As a check we did measure both stars at ten visits near the eclipse, each with a spectrum built from the other visits. The 20 velocities match the orbit (chi2 16.7). They are the points in the plot.

## Limits

- The spectra of the two stars are assumed to have the same shape. A trial with two free spectra gave 1.12 and 1.07 Suns, but that fit had not fully settled.
- Only six visits lie within ten days of the eclipse. The three taken 3 to 5 days before it matter most.
- The eclipse fit uses the entry's own light curves and standard limb darkening. It leaves a little more scatter than noise alone (chi2 1274 for 906 points).
- The expected brightness ignores dust and assumes a surface like the Sun's.
- The single speed of the whole system cannot be measured this way, because the star spectrum is free.

## Next steps

- New spectra in the days before an eclipse are still worth taking, now to reach errors of about 1% and not to choose between two solutions.
- With such errors the pair would be a good test of how stars like the Sun age, since both have about the Sun's mass but are about 25% larger.
