---
parent: tic-279215008-01
id: gaia-data-exist-mass-still-open
title: "TIC 279215008.01: Gaia DR4 does have data, and the spectra leave a small star possible"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-28
summary: "The entry says Gaia DR4 has no epoch data for this star. It has 82 brightness visits (none in a dip) and 45 spectra. They give a swing of 8.0 +- 4.3 km/s. A 0.08-Sun star would give 9.9. This is a hint, not a detection, but it makes velocities worth taking."
reproduce:
  command: cd findings/followups/tic-279215008-01/code/gaia-data-exist-mass-still-open && bash fetch.sh; python3 batch.py; python3 look.py; python3 deep.py; python3 table.py; python3 hosts.py; python3 ep3.py
  files:
    - path: findings/followups/tic-279215008-01/code/gaia-data-exist-mass-still-open/fetch.sh
      label: "Fetches all Gaia data"
    - path: findings/followups/tic-279215008-01/code/gaia-data-exist-mass-still-open/dhlist.py
      label: "Reads the entries"
    - path: findings/followups/tic-279215008-01/code/gaia-data-exist-mass-still-open/src.py
      label: "Gaia source rows"
    - path: findings/followups/tic-279215008-01/code/gaia-data-exist-mass-still-open/mk.py
      label: "Star list for the fit"
    - path: findings/followups/tic-279215008-01/code/gaia-data-exist-mass-still-open/all.csv
      label: "Stars, clocks and masses used"
    - path: findings/followups/tic-279215008-01/code/gaia-data-exist-mass-still-open/pull.py
      label: "Gaia visit spectra"
    - path: findings/followups/tic-279215008-01/code/gaia-data-exist-mass-still-open/rv.py
      label: "Gaia visit times"
    - path: findings/followups/tic-279215008-01/code/gaia-data-exist-mass-still-open/ep.py
      label: "Gaia visit brightness"
    - path: findings/followups/tic-279215008-01/code/gaia-data-exist-mass-still-open/quad.py
      label: "Helper"
    - path: findings/followups/tic-279215008-01/code/gaia-data-exist-mass-still-open/kep2.py
      label: "Helper"
    - path: findings/followups/tic-279215008-01/code/gaia-data-exist-mass-still-open/pat.txt
      label: "Line patterns from bright dwarfs"
    - path: findings/followups/tic-279215008-01/code/gaia-data-exist-mass-still-open/joint.py
      label: "Fit of all visit spectra at once"
    - path: findings/followups/tic-279215008-01/code/gaia-data-exist-mass-still-open/batch.py
      label: "Runs the fit on every star"
    - path: findings/followups/tic-279215008-01/code/gaia-data-exist-mass-still-open/res.csv
      label: "Its output"
    - path: findings/followups/tic-279215008-01/code/gaia-data-exist-mass-still-open/look.py
      label: "Errors and odds"
    - path: findings/followups/tic-279215008-01/code/gaia-data-exist-mass-still-open/deep.py
      label: "Closer look at five stars"
    - path: findings/followups/tic-279215008-01/code/gaia-data-exist-mass-still-open/deep.txt
      label: "Its output"
    - path: findings/followups/tic-279215008-01/code/gaia-data-exist-mass-still-open/table.py
      label: "Final table"
    - path: findings/followups/tic-279215008-01/code/gaia-data-exist-mass-still-open/table.csv
      label: "All 28 candidates"
    - path: findings/followups/tic-279215008-01/code/gaia-data-exist-mass-still-open/table.txt
      label: "Summary"
    - path: findings/followups/tic-279215008-01/code/gaia-data-exist-mass-still-open/pop.csv
      label: "The same fit on known planet hosts (set H)"
    - path: findings/followups/tic-279215008-01/code/gaia-data-exist-mass-still-open/hosts.py
      label: "Their scatter"
    - path: findings/followups/tic-279215008-01/code/gaia-data-exist-mass-still-open/hosts.txt
      label: "Its output"
    - path: findings/followups/tic-279215008-01/code/gaia-data-exist-mass-still-open/ep3.py
      label: "Brightness at the predicted dips"
    - path: findings/followups/tic-279215008-01/code/gaia-data-exist-mass-still-open/ep3.txt
      label: "Its output"
  data_inputs: "Gaia DR4 visit spectra and visit photometry; NASA Exoplanet Archive; clocks from the Skydex entries"
plot:
  mode: scatter
  x_label: "Swing K that a 0.08-Sun star would cause (km/s)"
  y_label: "Measured swing K (km/s)"
  series:
    - label: "Known planet hosts"
      color: "#8a94a6"
      style: points
      points:
        - [11.86, 3.03]
        - [10.81, -5.37]
        - [12.43, -0.38]
        - [10.39, -8.01]
        - [16.78, -0.58]
        - [13.01, 0.41]
        - [9.77, 1.59]
        - [9.96, 19.12]
        - [10.93, 0.82]
        - [9.06, 7.46]
        - [10.19, -3.54]
        - [12.68, -0.77]
        - [12.07, -4.3]
        - [9.47, 4.68]
        - [10.28, 13.95]
        - [10.67, 0.78]
        - [8.82, 4.43]
        - [7.31, 2.8]
        - [10.04, -24.96]
        - [11.38, -7.26]
        - [10.77, -4.13]
        - [14.74, 3.31]
        - [19.84, -0.01]
        - [10.79, 4.77]
        - [9.71, 4.41]
        - [13.16, -0.89]
        - [9.72, 4.23]
        - [11.43, 0.41]
        - [18.75, 0.67]
        - [10.6, 6.46]
        - [9.39, 1.37]
        - [10.92, -3.65]
        - [11.61, -5.14]
        - [12.86, -1.93]
        - [14.62, 4.7]
        - [10.07, 0.02]
        - [17.1, 6.24]
        - [10.16, 2.62]
        - [7.64, 2.56]
        - [7.51, -2.48]
        - [15.16, -6.89]
        - [12.91, -5.8]
        - [11.66, 1.12]
        - [11.51, 1.8]
        - [9.13, 2.21]
        - [15.66, -2.09]
        - [14.11, -0.25]
        - [9.39, -2.43]
        - [13.04, -1.23]
        - [11.58, -11.44]
        - [11.97, 0.6]
        - [13.84, 11.5]
        - [13.66, 3.07]
        - [12.43, 7.06]
        - [7.37, 1.23]
        - [11.13, -0.13]
        - [13.48, 8.21]
        - [9.72, -8.16]
        - [11.77, -0.51]
        - [10.56, -1.47]
        - [7.98, -14.04]
        - [10.88, -8.36]
        - [9.44, -0.4]
        - [12.27, -2.12]
        - [17.13, 1.48]
        - [9.63, 5.14]
        - [11.5, -0.9]
        - [10.22, -2.21]
        - [10.48, -0.36]
        - [10.92, 10.37]
        - [9.0, 4.44]
        - [9.55, 1.6]
        - [16.54, -1.67]
        - [8.91, -4.48]
        - [12.13, 3.53]
        - [12.9, 6.05]
        - [9.64, -8.45]
        - [10.85, 1.35]
        - [13.42, -1.74]
        - [9.41, 0.16]
        - [14.05, 2.26]
        - [11.65, -1.14]
        - [12.37, 3.24]
        - [11.65, 0.31]
        - [13.48, 6.72]
        - [13.3, 1.16]
    - label: "Other candidates of this author"
      color: "#3aa0ff"
      style: points
      points:
        - [10.89, 0.21]
        - [14.96, 0.38]
        - [12.31, 0.21]
        - [12.04, -1.28]
        - [11.83, -5.01]
        - [16.32, -0.28]
        - [14.94, -1.79]
        - [7.42, 0.56]
        - [13.35, 2.51]
        - [11.91, -10.1]
        - [15.46, -3.94]
        - [13.16, 4.16]
        - [7.46, -0.83]
        - [12.59, 4.74]
        - [12.61, -0.94]
        - [17.77, 1.31]
        - [8.12, 1.21]
        - [16.23, 5.75]
        - [13.27, -2.02]
        - [10.6, -14.14]
        - [15.87, -14.13]
        - [10.8, 9.59]
    - label: "TIC 279215008"
      color: "#ff9f43"
      style: points
      points:
        - [9.91, 7.96]
    - label: "Where 0.08-Sun stars would lie"
      color: "#ff6b6b"
      style: line
      points:
        - [7, 7]
        - [20, 20]
evidence:
  - label: "Gaia DR4 data"
    value: "82 brightness visits, 45 spectra (entry: none)"
  - label: "Visits inside a dip"
    value: "0"
  - label: "Swing of the star, K"
    value: "8.0 +- 4.3 km/s"
  - label: "Expected for a 0.08-Sun star"
    value: "9.9 km/s"
  - label: "Odds, small star against planet"
    value: "about 3:1 from the spectra alone"
  - label: "Companion mass, 95% limit"
    value: "135 Jupiters (0.13 Suns)"
---

The entry could not test the mass, because it found no Gaia DR4 visit data for this star. The data exist.

## Findings

**The mass is still open, with a hint of a small star.** We fitted all 45 Gaia spectra together. K is 8.0 ± 4.3 km/s:

| Companion | K, km/s | Fits? |
|---|---|---|
| Planet of 1 Jupiter | 0.1 | off by 1.8 errors |
| Brown dwarf of 13 Jupiters | 1.6 | off by 1.5 errors |
| Star of 0.08 Suns | 9.9 | yes |

The spectra alone favour a small star by about 3:1. That is weak. Planets of this size are also far more common than such stars, and this ratio does not include that. Among the 23 candidates of this author that we could test, this is the one that looks most like a star.

**No help from Gaia's brightness.** None of the 82 visits falls inside a dip.

## How we did it

Gaia took a short spectrum at every visit. One spectrum of such a faint star is mostly noise, so its single velocities are of little use. We fitted all spectra of the star together on the transit clock, with line patterns from bright dwarfs. Only the swing K, the average speed and the line strength are free.

## Controls

- **Known planet hosts.** The same fit on 86 hosts of known giant planets gives K near zero for all. Their scatter is 0.97 of our final errors, and none is off by more than 3 errors.
- **Known small stars.** In our [report on the Ogiebo Survey](https://skydex.org/ogiebo-survey-giant-planets) the same code found all four published companions of 0.11 to 0.20 Suns, with K of 16 to 21 km/s.
- **Line pattern.** Five patterns and two line widths give K between 7.8 and 10.7 km/s.
- **Single visits.** Leaving out any one visit keeps K between 6.4 and 9.6.
- **Wrong clocks.** On 200 wrong clocks, 3% give a K at least as high.

## Limits

- With 23 stars tested, one value at 1.8 errors is expected by chance.
- We took 0.83 solar masses for the star and a round orbit. Oval orbits up to 0.3 change the limit from 135 to 140 Jupiters.

## Next steps

- **Two velocities with an error of 2 km/s,** a quarter orbit before and after a transit. That settles star or not. The star has G 14.8.
- **Correct the entry:** "no Gaia DR4 epoch data" is not right.
- All 28 candidates of this author that we tested are in the [report on TIC 325018789](https://skydex.org/tic-325018789-01).
