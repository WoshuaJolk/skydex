---
parent: tic-325018789-01
id: gaia-spectra-below-20-jupiters
title: "TIC 325018789.01: Gaia spectra put the companion below 20 Jupiters, and 28 sister candidates tested"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-28
summary: "All 68 Gaia spectra of the star fitted together give a swing of 0.2 +- 1.2 km/s. The companion is below 20 Jupiter masses (95%), so most brown dwarfs are excluded too. The entry had 37. Of 28 candidates by this author, 19 are unlikely to be small stars."
reproduce:
  command: cd findings/followups/tic-325018789-01/code/gaia-spectra-below-20-jupiters && bash fetch.sh; python3 batch.py; python3 look.py; python3 deep.py; python3 table.py; python3 hosts.py
  files:
    - path: findings/followups/tic-325018789-01/code/gaia-spectra-below-20-jupiters/fetch.sh
      label: "Fetches all Gaia data"
    - path: findings/followups/tic-325018789-01/code/gaia-spectra-below-20-jupiters/dhlist.py
      label: "Reads the entries"
    - path: findings/followups/tic-325018789-01/code/gaia-spectra-below-20-jupiters/src.py
      label: "Gaia source rows"
    - path: findings/followups/tic-325018789-01/code/gaia-spectra-below-20-jupiters/mk.py
      label: "Star list for the fit"
    - path: findings/followups/tic-325018789-01/code/gaia-spectra-below-20-jupiters/all.csv
      label: "Stars, clocks and masses used"
    - path: findings/followups/tic-325018789-01/code/gaia-spectra-below-20-jupiters/pull.py
      label: "Gaia visit spectra"
    - path: findings/followups/tic-325018789-01/code/gaia-spectra-below-20-jupiters/rv.py
      label: "Gaia visit times"
    - path: findings/followups/tic-325018789-01/code/gaia-spectra-below-20-jupiters/ep.py
      label: "Gaia visit brightness"
    - path: findings/followups/tic-325018789-01/code/gaia-spectra-below-20-jupiters/quad.py
      label: "Helper"
    - path: findings/followups/tic-325018789-01/code/gaia-spectra-below-20-jupiters/kep2.py
      label: "Helper"
    - path: findings/followups/tic-325018789-01/code/gaia-spectra-below-20-jupiters/pat.txt
      label: "Line patterns from bright dwarfs"
    - path: findings/followups/tic-325018789-01/code/gaia-spectra-below-20-jupiters/joint.py
      label: "Fit of all visit spectra at once"
    - path: findings/followups/tic-325018789-01/code/gaia-spectra-below-20-jupiters/batch.py
      label: "Runs the fit on every star"
    - path: findings/followups/tic-325018789-01/code/gaia-spectra-below-20-jupiters/res.csv
      label: "Its output"
    - path: findings/followups/tic-325018789-01/code/gaia-spectra-below-20-jupiters/look.py
      label: "Errors and odds"
    - path: findings/followups/tic-325018789-01/code/gaia-spectra-below-20-jupiters/deep.py
      label: "Closer look at five stars"
    - path: findings/followups/tic-325018789-01/code/gaia-spectra-below-20-jupiters/deep.txt
      label: "Its output"
    - path: findings/followups/tic-325018789-01/code/gaia-spectra-below-20-jupiters/table.py
      label: "Final table"
    - path: findings/followups/tic-325018789-01/code/gaia-spectra-below-20-jupiters/table.csv
      label: "All 28 candidates"
    - path: findings/followups/tic-325018789-01/code/gaia-spectra-below-20-jupiters/table.txt
      label: "Summary"
    - path: findings/followups/tic-325018789-01/code/gaia-spectra-below-20-jupiters/pop.csv
      label: "The same fit on known planet hosts (set H)"
    - path: findings/followups/tic-325018789-01/code/gaia-spectra-below-20-jupiters/hosts.py
      label: "Their scatter"
    - path: findings/followups/tic-325018789-01/code/gaia-spectra-below-20-jupiters/hosts.txt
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
        - [9.91, 7.96]
        - [10.6, -14.14]
        - [15.87, -14.13]
        - [10.8, 9.59]
    - label: "TIC 325018789"
      color: "#ff9f43"
      style: points
      points:
        - [10.89, 0.21]
    - label: "Where 0.08-Sun stars would lie"
      color: "#ff6b6b"
      style: line
      points:
        - [7, 7]
        - [20, 20]
evidence:
  - label: "Swing of the star, K"
    value: "0.2 +- 1.2 km/s"
  - label: "Expected for a 0.08-Sun star"
    value: "10.9 km/s"
  - label: "Companion mass, 95% limit"
    value: "18 Jupiters (round orbit), 20 (oval up to 0.3)"
  - label: "Companion mass, 99.7% limit"
    value: "27 and 30 Jupiters; entry: about 37"
  - label: "Sister candidates tested"
    value: "28; spectra usable for 23"
  - label: "Small star disfavoured 20:1 or more"
    value: "19 of 23"
---

The entry shows 52 transits of a body somewhat smaller than Jupiter. A brown dwarf or a tiny star can have that size too. Only the swing K of the bright star tells them apart.

## Findings

**TIC 325018789 has no star and no heavy brown dwarf.** K is 0.2 ± 1.2 km/s. A star of 0.08 Suns would give 10.9 km/s.

| Orbit | Mass limit, 95% | Mass limit, 99.7% |
|---|---|---|
| Round | 18 Jupiters | 27 Jupiters |
| Oval up to 0.3 allowed | 20 | 30 |

The entry has about 37 Jupiters (3 sigma, round orbit) from the single velocities. A planet has less than about 13 Jupiters, so only a light brown dwarf is left as the other option.

## All 28 candidates of this author

The author lists many similar candidates. Most entries say that Gaia's velocities are too noisy to use. We tested the 28 of them that had no follow-up of their own. For 23 the spectra are good enough:

| TIC | Spectra | K, km/s | K for a 0.08-Sun star | Mass limit, 95%, Jupiters |
|---|---|---|---|---|
| 325018789 | 68 | 0.2 ± 1.2 | 10.9 | 18 |
| 285094190 | 74 | 0.4 ± 1.8 | 15.0 | 20 |
| 72765965 | 47 | 0.2 ± 2.1 | 12.3 | 27 |
| 392385763 | 43 | -1.3 ± 2.6 | 12.0 | 35 |
| 459868484 | 47 | -5.0 ± 2.6 | 11.8 | 35 |
| 129864050 | 34 | -0.3 ± 4.0 | 16.3 | 39 |
| 154488592 | 64 | -1.8 ± 3.7 | 14.9 | 40 |
| 339398136 | 42 | 0.6 ± 1.7 | 7.4 | 42 |
| 184653008 | 37 | 2.5 ± 3.0 | 13.4 | 48 |
| 308544372 | 51 | -10.1 ± 3.8 | 11.9 | 51 |
| 244210624 | 31 | -3.9 ± 5.2 | 15.5 | 54 |
| 269175775 | 43 | 4.2 ± 2.9 | 13.2 | 57 |
| 397138827 | 44 | -0.8 ± 2.7 | 7.5 | 59 |
| 161663730 | 68 | 4.7 ± 3.2 | 12.6 | 67 |
| 309964948 | 49 | -0.9 ± 5.3 | 12.6 | 70 |
| 308025598 | 44 | 1.3 ± 7.4 | 17.8 | 73 |
| 377783607 | 46 | 1.2 ± 3.2 | 8.1 | 74 |
| 405610537 | 40 | 5.8 ± 5.7 | 16.2 | 82 |
| 285004850 | 25 | -2.0 ± 6.7 | 13.3 | 85 |
| 279215008 | 45 | 8.0 ± 4.3 | 9.9 | 135 |
| 115551601 | 29 | -14.1 ± 8.3 | 10.6 | 137 |
| 77226882 | 35 | -14.1 ± 14.2 | 15.9 | 160 |
| 405406938 | 29 | 9.6 ± 7.4 | 10.8 | 186 |

- **19 of the 23** disfavour a small star 20:1 or more. That is every star in the table except the four in the next line.
- **Undecided:** TIC 405610537, 279215008, 77226882 and 405406938.
- **Too faint or too weak lines:** TIC 302959238, 271902973, 229715396, 311464712 and 149600955.
- **No clear impostor.** The highest odds for a small star are about 3:1, for TIC 279215008.

Negative values of K count as zero in the limits. The limits are for round orbits. 84 Jupiters is the lower edge of real stars.

## How we did it

Gaia took a short spectrum at every visit. One spectrum of such a faint star is mostly noise, so its single velocities are of little use. We fitted all spectra of the star together on the transit clock, with line patterns from bright dwarfs. Only the swing K, the average speed and the line strength are free.

## Controls

- **Known planet hosts.** The same fit on 86 hosts of known giant planets gives K near zero for all. Their scatter is 0.97 of our final errors, and none is off by more than 3 errors.
- **Known small stars.** In our [report on the Ogiebo Survey](https://skydex.org/ogiebo-survey-giant-planets) the same code found all four published companions of 0.11 to 0.20 Suns, with K of 16 to 21 km/s.
- **Line pattern.** For TIC 325018789, five patterns and two line widths give K between 0.2 and 0.6 km/s.
- **Single visits.** Leaving out any one visit keeps K between -0.1 and 0.5 km/s.
- **Wrong clocks.** On 200 wrong clocks K scatters by 0.9 km/s.

## Limits

- The test only sees a companion that circles the bright star. A faint eclipsing pair hidden in the same light would pass it. The entry gives about 8% for false positives of that kind.
- We took 0.79 solar masses for the star, from Gaia's temperature.
- For 23 stars one expects about one value beyond 2 errors. There are one at -2.7 (TIC 308544372) and one at -1.9.

## Next steps

- **A few precise velocities** of TIC 325018789 (G 13.8). At 13 Jupiters K is 1.8 km/s, and at 1 Jupiter 0.14 km/s.
