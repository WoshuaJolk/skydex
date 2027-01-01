---
parent: tic-461757698
id: hidden-long-eclipses-show-lighter-twin-stars
title: "Two TESS long eclipses hidden by a quality flag show TIC 461757698 is a pair of near twins of about 1.4 solar masses"
kind: correction
author: Tharindu Jayasinghe (@tjayasinghe)
date: '2027-01-01'
summary: TESS recorded two more long eclipses, one of them complete, in frames that earlier work left out. They confirm the 33.05 day period and show near twin stars. With Gaia's parallax bias removed, each has about 1.4 solar masses, not 1.5 to 1.8.
evidence:
- label: New TESS eclipses
  value: Long in sectors 38 (complete) and 65, start of a short one in sector 103
- label: Eccentricity
  value: 0.556 (0.554 to 0.559), was 0.563
- label: Brightness per area, star 2 / star 1 (TESS)
  value: 0.98 (0.96 to 1.00), was 1.21
- label: Distance after bias correction
  value: 1352 pc, was 1475 pc
- label: Masses, if normal stars of one age
  value: 1.41 (1.29 to 1.54) and 1.40 (1.28 to 1.53) Suns
images:
  cutouts:
  - src: findings/followups/tic-461757698/assets/hidden-long-eclipses-show-lighter-twin-stars/outside.webp
    label: TESS sector 38 outside the eclipse
  - src: findings/followups/tic-461757698/assets/hidden-long-eclipses-show-lighter-twin-stars/middle.webp
    label: Same pixels at mid-eclipse, in frames flagged for stray light
  - src: findings/followups/tic-461757698/assets/hidden-long-eclipses-show-lighter-twin-stars/lost.webp
    label: The light that vanished (first image minus second)
  fov_arcsec: 210
  crosshair: true
reproduce:
  command: bash findings/followups/tic-461757698/code/hidden-long-eclipses-show-lighter-twin-stars/run.sh
  files:
  - path: findings/followups/tic-461757698/code/hidden-long-eclipses-show-lighter-twin-stars/chart.csv
    label: The numbers in the chart
  - path: findings/followups/tic-461757698/code/hidden-long-eclipses-show-lighter-twin-stars/run.sh
    label: Runs everything from the public archives
  - path: findings/followups/tic-461757698/code/hidden-long-eclipses-show-lighter-twin-stars/fetch.py
    label: Downloads TESS cutouts and Gaia DR4 rows
  - path: findings/followups/tic-461757698/code/hidden-long-eclipses-show-lighter-twin-stars/phot.py
    label: Light curves from difference images
  - path: findings/followups/tic-461757698/code/hidden-long-eclipses-show-lighter-twin-stars/tess.csv
    label: All eclipse light curves (electrons per second)
  - path: findings/followups/tic-461757698/code/hidden-long-eclipses-show-lighter-twin-stars/events.csv
    label: Star flux and position of the fading in every eclipse
  - path: findings/followups/tic-461757698/code/hidden-long-eclipses-show-lighter-twin-stars/orbit.py
    label: Orbit and eclipse model
  - path: findings/followups/tic-461757698/code/hidden-long-eclipses-show-lighter-twin-stars/fit.py
    label: Fit, 20 variants, 200 redraws, eclipse times
  - path: findings/followups/tic-461757698/code/hidden-long-eclipses-show-lighter-twin-stars/fit.txt
    label: Its output
  - path: findings/followups/tic-461757698/code/hidden-long-eclipses-show-lighter-twin-stars/mass.py
    label: Masses from light, distance and one common age
  - path: findings/followups/tic-461757698/code/hidden-long-eclipses-show-lighter-twin-stars/mass.txt
    label: Its output
  - path: findings/followups/tic-461757698/code/hidden-long-eclipses-show-lighter-twin-stars/tracks.py
    label: Makes the stellar tracks (COSMIC)
  - path: findings/followups/tic-461757698/code/hidden-long-eclipses-show-lighter-twin-stars/tracks.csv
    label: Stellar tracks
  - path: findings/followups/tic-461757698/code/hidden-long-eclipses-show-lighter-twin-stars/dwarfs.csv
    label: Colours of normal dwarfs (Pecaut & Mamajek, 2022.04.16)
  - path: findings/followups/tic-461757698/code/hidden-long-eclipses-show-lighter-twin-stars/checks.py
    label: Odd cycles, Gaia and ASAS-SN predictions, clock, control positions, next eclipses
  - path: findings/followups/tic-461757698/code/hidden-long-eclipses-show-lighter-twin-stars/checks.txt
    label: Its output
  - path: findings/followups/tic-461757698/code/hidden-long-eclipses-show-lighter-twin-stars/earlier.py
    label: Reruns the earlier follow-up, then changes one thing at a time
  - path: findings/followups/tic-461757698/code/hidden-long-eclipses-show-lighter-twin-stars/earlier.txt
    label: Its output
  - path: findings/followups/tic-461757698/code/hidden-long-eclipses-show-lighter-twin-stars/figures.py
    label: Chart numbers and cutouts
  data_inputs: TESS full-frame cutouts of sectors 12, 38, 65, 102 and 103 (MAST), Gaia DR4 (ESA), the entry's Gaia and ASAS-SN tables, 2MASS
viewer_data:
  plot:
    made_from: {"file": "findings/followups/tic-461757698/code/hidden-long-eclipses-show-lighter-twin-stars/chart.csv", "x": "hours", "y": ["sector_38", "sector_65", "sector_12", "sector_103"], "line": ["model"]}
    mode: "scatter"
    x_label: "Hours from the middle of the long eclipse"
    y_label: "Change of light (%)"
    series:
      - label: "Sector 38, complete (new)"
        style: points
        points:
          [[-12.51, 0.23], [-12.01, -0.04], [-11.51, 0.09], [-11.01, -0.49], [-10.51, -1.5], [-10.01, -3.2], [-9.51, -4.4], [-9.01, -5.71],
           [-8.51, -7.82], [-8.01, -9.78], [-7.51, -11.23], [-7.01, -13.65], [-6.51, -15.43], [-6.01, -17.68], [-5.51, -20.03], [-5.01, -22],
           [-4.51, -24.83], [-4.01, -26.66], [-3.51, -29.03], [-3.01, -31.17], [-2.51, -33.54], [-2.01, -35.64], [-1.51, -36.56], [-1.01, -38.24],
           [-0.51, -39.11], [-0.01, -39.58], [0.49, -38.97], [0.99, -38.28], [1.49, -37.4], [1.99, -35.66], [2.49, -33.73], [2.99, -31.6],
           [3.49, -29.29], [3.99, -27.54], [4.49, -25.18], [4.99, -22.2], [5.49, -20.1], [5.99, -17.63], [6.49, -15.88], [6.99, -13.27],
           [7.49, -11.66], [7.99, -9.57], [8.49, -7.64], [8.99, -5.75], [9.49, -4.38], [9.99, -2.92], [10.49, -1.63], [10.99, -0.74],
           [11.49, -0.14], [11.99, 0.45], [12.49, 0.2], [12.99, 0.11], [13.49, -0.05], [13.99, -0.16]]
      - label: "Sector 65 (new)"
        style: points
        points:
          [[-13.53, -0.28], [-13.03, -0.2], [-12.53, -0.09], [-12.03, 0.01], [-11.53, -0.3], [-11.03, -0.82], [-10.53, -1.56], [-10.03, -3.08],
           [-9.53, -4.46], [-9.03, -6.19], [-8.53, -8.03], [-8.03, -9.84], [-7.53, -11.39], [-7.03, -13.77], [-6.53, -15.8], [-6.03, -17.96],
           [-5.53, -20.09], [-5.03, -22.84], [-4.53, -24.4], [-4.03, -27.44], [-3.53, -29.1], [-3.03, -31.04], [-2.53, -33.79], [-2.03, -34.76],
           [-1.53, -36.55], [-1.03, -38.05], [-0.53, -39.86], [-0.03, -39.82], [0.47, -39.84], [0.97, -38.24], [1.47, -36.72], [1.97, -34.67],
           [2.47, -33.15], [2.97, -31.64], [3.47, -29.43], [3.97, -26.91], [4.47, -24.69], [4.97, -21.96], [5.38, -20.54]]
      - label: "Sector 12"
        style: points
        points:
          [[-8.72, -6.59], [-8.22, -8.4], [-7.72, -10.46], [-6.22, -16.77], [-5.72, -19.29], [-5.22, -21.14], [-4.72, -23.55], [-3.72, -28.53],
           [-3.22, -30.74], [-2.72, -32.6], [-2.22, -34.81], [-0.72, -38.49], [-0.22, -38.76], [0.28, -39.19], [0.78, -38.42], [1.28, -37.83],
           [2.78, -32.74], [3.28, -30.13], [3.78, -28.87], [4.28, -25.56], [4.78, -23.34], [5.28, -21.3], [5.78, -18.83], [6.28, -16.45],
           [6.78, -14.84], [7.28, -13.23], [7.78, -10.19], [8.28, -9.12], [8.78, -6.8], [9.28, -4.79], [9.78, -3.99], [10.28, -2.56],
           [10.78, -1.24], [11.28, -0.45], [11.78, 0.06], [12.28, -0.49], [12.78, -0.24], [13.28, -0.01], [13.78, 0.09]]
      - label: "Sector 103"
        style: points
        points:
          [[4.5, -25.2], [4.92, -22.77], [5.42, -20.94], [5.92, -17.83], [6.42, -15.92], [6.92, -14.04], [7.42, -12.04], [7.92, -10.02],
           [8.42, -7.59], [8.92, -6.29], [9.42, -4.25], [9.92, -3.12], [10.42, -2.47], [10.92, -1.3], [11.42, -0.13], [11.92, -0.19],
           [12.42, 0.17], [12.92, 0.19], [13.42, 0.09], [13.92, -0.07]]
      - label: "One orbit fitted to all eclipses"
        style: line
        points:
          [[-14, 0], [-12, 0], [-11.75, -0.04], [-11.5, -0.22], [-11.25, -0.5], [-11, -0.87], [-10.75, -1.32], [-10.5, -1.82],
           [-10.25, -2.39], [-10, -3.01], [-9.75, -3.69], [-9.5, -4.41], [-9.25, -5.17], [-9, -5.97], [-8.75, -6.81], [-8.5, -7.69],
           [-8, -9.54], [-7.75, -10.51], [-7.25, -12.53], [-6.75, -14.63], [-6, -17.91], [-5.25, -21.31], [-4, -27.03], [-3.25, -30.37],
           [-3, -31.45], [-2.75, -32.49], [-2.5, -33.5], [-2.25, -34.47], [-2, -35.38], [-1.75, -36.24], [-1.5, -37.02], [-1.25, -37.71],
           [-1, -38.31], [-0.75, -38.79], [-0.5, -39.14], [-0.25, -39.36], [0, -39.43], [0.25, -39.36], [0.5, -39.14], [0.75, -38.79],
           [1, -38.31], [1.25, -37.71], [1.5, -37.02], [1.75, -36.24], [2, -35.39], [2.25, -34.47], [2.5, -33.5], [3, -31.45],
           [3.25, -30.37], [4, -27.03], [5.5, -20.17], [6, -17.91], [6.75, -14.63], [7.25, -12.53], [7.75, -10.51], [8, -9.54],
           [8.5, -7.69], [9, -5.97], [9.25, -5.17], [9.5, -4.41], [9.75, -3.69], [10, -3.01], [10.25, -2.39], [10.5, -1.82],
           [10.75, -1.32], [11, -0.87], [11.25, -0.5], [11.5, -0.22], [11.75, -0.04], [12, 0], [14, 0]]
---
## Findings

**TESS recorded two long eclipses that both earlier analyses left out, and one of them is complete. They confirm the 33.05 day period and the eccentric orbit. They also show two nearly identical stars. With Gaia's own distance correction each star has about 1.4 solar masses, less than the 1.5 to 1.8 in [the earlier follow-up](https://skydex.org/tic-461757698#followup-one-stretched-orbit-explains-both-eclipses).**

### Eclipses behind a quality flag

Earlier work kept only TESS frames with quality zero. That drops frames flagged for stray light (bit 2048), even where the sky is calm. In sector 38 the flag covers a whole long eclipse. In sector 65 it covers another, usable until 5.5 hours after the middle. Sector 103 also caught the start of a fourth short eclipse, in unflagged frames.

The light vanishes at the star. In both sectors the long and short eclipses share one position within 3.1 arcsec (a pixel is 21). At 86 control positions in the same frames the signal scatters by 1.5% of the eclipse or less, and the largest is 9.7%.

### The period

The five TESS eclipses used before all fall on even cycles, so TESS alone also allowed 66.1 days. Gaia and ASAS-SN already spoke against that. The long eclipse of sector 38 and the new short one of sector 103 fall on odd cycles and have the expected depth, which settles it.

### One orbit, two near twins

| Quantity | Earlier follow-up | Here (95% range) |
|---|---|---|
| Eccentricity | 0.563 (0.558 to 0.569) | 0.556 (0.554 to 0.559) |
| Tilt | 89.4° | 89.65° (89.62 to 89.69) |
| Sum of radii / separation | 0.0528 (0.0524 to 0.0539) | 0.0522 (0.0518 to 0.0524) |
| Brightness per area, star 2 / star 1 | 1.21 (1.17 to 1.26) | 0.98 (0.96 to 1.00) |
| First to last touch, short and long | 6.9 and 23.1 h | 7.1 and 23.7 h |

These come from new code, from image subtraction to the eclipse formula. Leaving out any eclipse or changing the edge darkening, the sky model or the way pixels are summed gives an eccentricity of 0.554 to 0.559 and a brightness ratio of 0.97 to 1.05. The highest ratios come from leaving out all stray-light frames. The TESS fit also predicts the two Gaia points inside a long eclipse that it never saw: 38.5% and 32.7% of the light lost, against 37.7% and 32.2% measured.

Why the difference? The earlier scripts reproduce their published numbers here. But their fit needs 10 to 14% more light from the star than the TESS images contain. Holding that light near the measured value, with the same data and code, lowers the ratio from 1.20 to 1.06 and raises the misfit only from 1748 to 1769.

### Lighter stars

The earlier masses used the parallax as listed, 0.678 mas. For this star Gaia DR4 also lists a bias of −0.062 mas, which [has to be subtracted](https://doi.org/10.1051/0004-6361/202661211). That gives 0.740 mas, or 1352 pc instead of 1475.

- Changing only this number in the earlier script lowers its total for two normal dwarfs from 3.32 to 2.77 solar masses. Star 1 cools from 7120 to 6510 K, closer to the 6330 K that Gaia finds from its low-resolution spectra.
- My own fit, with both stars at one age on standard tracks, gives 1.41 (1.29 to 1.54) and 1.40 (1.28 to 1.53) solar masses, radii of 1.62 and 1.59 Suns and about 6650 K.

### The clock

TESS file times are corrected for the middle of the camera chip. For this star that is off by −28 to +17 seconds, so an agreement "within 0.3 minutes" is close to the limit of the uncorrected times. With the star's own correction, the long eclipses drift against the short ones by −0.04 ± 0.06 minutes per cycle. The ellipse turns by 0.001 ± 0.002 degrees per year, which fits both no motion and the 0.002 expected from relativity.

## Limits

- The masses still rest on light, distance and stellar models. They are not a direct weighing. Other compositions move the total only from 2.78 to 2.85.
- The long eclipse of sector 65 lacks its end and comes 3.1 ± 1.3 minutes early, perhaps because of the bright sky. Sector 38 alone gives the same orbit.
- I did not test the earlier analysis of the Gaia spectra again.

## Next steps

- Spectra about 2.4 days after a short eclipse should show the two sets of lines about 125 km/s apart. The next good nights are around 1 and 2 February 2027.
- Next eclipses, mid-times in the sun's frame (TDB): long on 11 January 2027 at 08:31, short on 30 January at 13:01, long on 13 February at 09:47. The errors are about 1 minute.

This audit was made with AI assistance (Claude).
